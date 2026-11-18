# -*- coding: utf-8 -*-
"""sin_gemini.py — adaptadores del análisis de referencias SIN Gemini: herramientas LOCALES que escriben el esquema de
`analisis/verdad-referencias/README.md` (planos / transiciones / overlays / subtitulo / estructura). Los usa
`scripts/verificar/analizar_referencias.py --sin-gemini`; cada función recibe EXPLÍCITAMENTE el video, la duración y las carpetas
(nada de verdad, de `REFS` de R68, de topes en segundos ni de rutas atadas a una tanda: eso era lo que tenían los bancos).

Capacidad -> herramienta (ganadora medida sobre R68 en los bancos A/B/C del 02-10):
  límites de plano        `limites_plano.detectar` (03-10; fusión tv + ventana gemela + bordes + grilla + TransNetV2 CPU)
                          — `--cortes-viejo`: `transiciones_video.detectar`                      -> `cortes()`
  transiciones            `transiciones_video` (luz / barra / apertura / zoom, deterministas, P 100 %) + disolvencias por Gemma
                          SÓLO sobre los límites no secos o de confianza < U_CONF_TRANS (3 cuadros) -> `trans_gemma()`
  quien / composición / costura / caja / habla-vs-VO
                          banco B: YOLOv8n-pose + mediapipe (cara, boca) + geometría contra el a-roll limpio, sobre los CORTES
                          DETECTADOS (no los de la verdad)                                        -> `extraer_b()` `clasificar_b()`
  placa (texto de la imagen) OCR por MUESTRAS en los planos sin persona (un cuadro; si ya tiene >= 5 líneas, cuatro más)
                                                                                                  -> `ocr_placas()`
  subtítulo y_centro / altura_fija   `eventos_video.analizar_completo` (OCR de pocos cuadros)    -> `texto_eventos()`
  subtítulo estilo        `banco_a_04_estilo.estilo_de_lineas` con OCR sólo en 5 ventanas de ±1,5 s alrededor del subtítulo
                          (7/7 igual que con el OCR completo a 2 fps)                             -> `estilo_subtitulo()`
  medio foto/video        `paso_c.mov_mediano` con UNA frontera en 0,6 (`paso_c.medio_sin_gemini`) -> `medio_y_bn()`
  bn                      saturación HSV media por plano (`banco_a_05_bn`: < 12)                  -> `medio_y_bn()`
  tipo_imagen / persona (mirada, postura, orientación sin «diagonal», ánimo, sexo) / disolvencias / overlays
                          Gemma-4-E4B local int8 (`banco_c_aplicar.analizar_planos`), UNA carga para todas las referencias -> `gemma()`
  carteles / subtítulo / texto del insert / de la placa / de la imagen (03-10): `scripts/verificar/clasificar_texto.py` sobre OCR
                          DENSO (2 fps): subtítulo = lo que TRANSCRIBE LA VOZ; sin voz real todo texto es cartel -> `texto_clasificado()`
                          `aplicar_texto()` (`--texto-viejo` en analizar_referencias = el camino anterior, para comparar)
  flechas y círculos: SIN ganador local todavía -> la mejor medición local (Gemma), marcados `dudoso`.
Todo uso de GPU va dentro de `with gpu(...)` y FALLA en voz alta si no (`gpu_lock.exigir`). `HF_HUB_OFFLINE=1` se fija al importar.
"""
import os

os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")

import json  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
for _p in (str(RAIZ), str(RAIZ / "scripts" / "verificar"), str(AQUI)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

FR_PLACA = (0.2, 0.35, 0.5, 0.65, 0.8)   # fracciones del plano donde se lee texto para decidir una placa (0,5 va primero)
PLACA_LINEAS = 5                         # = banco_b_quien_comp.PLACA_LINEAS: líneas por cuadro para empezar a ser una placa
K_VENTANAS = 8                           # ventanas de OCR alrededor del subtítulo para medir su estilo (con 5, el contorno de jj7
                                         # —rótulos sobre fondos distintos— salía «blanco_sin_caja» por pocas muestras; con 8 acierta)
SEMILLA_VENT = 1.5                       # +-s de cada ventana (a 2 cuadros por segundo)
U_BN = 12.0                              # saturación HSV media por debajo de la cual el plano es blanco y negro
FPS_BN = 5
SOLO_GEMMA = ("tipo", "persona", "trans", "overlays", "formas")
PROHIBIDOS = ("gemini", "google.genai", "google.generativeai", "segunda_lectura", "analizar_referencia")


# ------------------------------------------------------------------------------------------------ voz AISLADA (03-10)
# Leandro 03-10: la etapa T usa lo de edición (`transcribir.transcribir`) sobre la voz aislada (`aislar_voz.aislar`). Con esa pista,
# «voz real o no» sale TAMBIÉN de su energía, y la boca se compara contra ESA energía (no contra el RMS de la mezcla con música).
VOZ_FPS = 20             # = banco_b_boca.FPS_B (la envolvente se mide igual que la de la boca)
VOZ_DB = -40.0           # dBFS de la envolvente RMS de la voz aislada: por encima = hay voz en ese cuadro (calibrado en R68)
MIN_VOZ_S = 2.0          # segundos con voz aislada por debajo de los cuales la referencia NO tiene voz real (todo texto = cartel)


def _db(x):
    return 20 * np.log10(np.maximum(np.asarray(x, np.float32), 1e-6))


def voz_segundos(rms, fps=VOZ_FPS):
    return round(float((_db(rms) > VOZ_DB).sum()) / fps, 2) if len(rms) else 0.0


def tiene_voz(w, rms, fps=VOZ_FPS, margen=0.05):
    """¿Hay energía de voz aislada dentro de la palabra (+-margen)? Una palabra de Whisper sin voz debajo = alucinación."""
    if not len(rms):
        return True
    a, b = max(0, int((w["start"] - margen) * fps)), min(len(rms), int((w["end"] + margen) * fps) + 1)
    return b > a and bool((_db(rms[a:b]) > VOZ_DB).any())


def palabras_con_voz(words, rms, fps=VOZ_FPS):
    """words[] filtradas por la energía de la voz aislada; si la pista tiene < MIN_VOZ_S de voz -> [] (sin voz real)."""
    if rms is None or not len(rms):
        return list(words or [])
    if voz_segundos(rms, fps) < MIN_VOZ_S:
        return []
    return [w for w in words or [] if tiene_voz(w, rms, fps)]


def modulos_gemini_cargados():
    """Módulos de Gemini en este proceso (debe ser []): la prueba de que NO hubo ninguna llamada."""
    return sorted(m for m in sys.modules if any(m == p or m.startswith(p + ".") for p in PROHIBIDOS))


def jload(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def jsave(p, d):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=1, default=_np), encoding="utf-8")


def _np(o):
    if hasattr(o, "item"):
        return o.item()
    if isinstance(o, (np.ndarray, tuple, set)):
        return list(o)
    return str(o)


def duracion(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


# ------------------------------------------------------------------------------------------------ cortes y transiciones
# 03-10 (Leandro: «es muy importante que se detecte CADA plano»): los límites de plano salen de `limites_plano.detectar`
# (transiciones_video + ventana gemela + bordes + grilla + TransNetV2 en CPU; R68 121/121, P 121/125) y no de
# `transiciones_video.detectar` (118-119/121: perdía los fundidos). Las transiciones (luz / barra de luz / apertura / zoom)
# siguen siendo las DETERMINISTAS de transiciones_video (P 100 %), que limites_plano ya corre adentro (una sola decodificación).
# `viejo=True` (= `analizar_referencias.py --cortes-viejo`) vuelve al detector anterior.
CORTES_DETECTOR = "limites_plano"
PARCIAL_PARTE = True      # un límite `parcial` (insert / pip / split que entra) ¿abre plano? Medido 03-10 en R68 — ver IMPREVISTOS §5
U_CONF_TRANS = 0.75       # V: Gemma mira sólo los límites `tipo != seco` o `confianza < U_CONF_TRANS` (confirmados: >= 0,5)
NF_TRANS = 3              # V: cuadros del medio por candidato (antes 6, sobre todos los candidatos de umbral bajo)


def cortes(video, dur, viejo=False):
    """Cortes, transiciones y los planos que salen de ellos (sin verdad, sin tope de segundos). -> dict con `detector`;
    con limites_plano además `limites` [{t, tipo seco|gradual|parcial, confianza, puntos, fuentes}] (los usa la etapa V)."""
    import banco_b_quien_comp as Q
    import transiciones_video as TV
    if viejo:
        d = TV.detectar(video)
        return {"fps": d["fps"], "detector": "transiciones_video", "cortes": d["cortes"], "transiciones": d["transiciones"],
                "cortes_falsos_scene": d["cortes_falsos_scene"], "planos": Q.planos_de_cortes(d["cortes"], dur)}
    import limites_plano as LP
    t0 = time.time()
    R = LP.rasgos(video)
    L = LP.detectar(video, R=R, modo="confirmado")
    d = R["tv"]
    ts = [x["t"] for x in L if PARCIAL_PARTE or x["tipo"] != "parcial"]
    lim = [{k: x[k] for k in ("t", "tipo", "confianza", "puntos", "fuentes")} for x in L]
    return {"fps": R["fps"], "detector": CORTES_DETECTOR, "cortes": ts, "limites": lim, "parcial_parte": PARCIAL_PARTE,
            "transiciones": d["transiciones"], "cortes_falsos_scene": d["cortes_falsos_scene"],
            "planos": Q.planos_de_cortes(ts, dur),
            "_seg": {k: R.get(k) for k in ("t_dec", "t_tv", "t_gem", "t_ecr", "t_par", "t_tn")} | {"total": round(time.time() - t0, 1)}}


def candidatos_trans(limites, hasta):
    """Límites que Gemma mira para decidir si son una mezcla (disolvencia): los NO secos (gradual / parcial) y los de baja confianza.
    Un corte seco y seguro no es una transición; si no queda ninguno, V no pregunta por transiciones."""
    return [x for x in limites or [] if x["t"] < hasta and (x["tipo"] != "seco" or x["confianza"] < U_CONF_TRANS)]


def trans_gemma(M, modelo, proc, video, limites, trans_base, hasta, cache=None):
    """Disolvencias por Gemma SÓLO sobre `candidatos_trans` (3 cuadros del medio contra los extremos A y B, mismo prompt y umbral que
    `banco_c_aplicar.p_trans`). -> (nuevas, detalle, segundos{frames_trans, gemma_trans}, n_candidatos)."""
    import banco_c_aplicar as BCA
    from banco_c_gemma_v2 import MEZCLA3_PROMPT
    seg = {"frames_trans": 0.0, "gemma_trans": 0.0}
    cands = candidatos_trans(limites, hasta)
    if not cands:
        return [], [], seg, 0
    t1 = time.time()
    ventanas = []
    for c in cands:              # ventana simétrica +-0,4 s: A y B fuera de un fundido de hasta 0,6 s centrado en el límite
        a, b = max(c["t"] - 0.4, 0.0), min(c["t"] + 0.4, hasta)
        ventanas.append([round(a + (b - a) * k / (NF_TRANS + 1), 3) for k in range(NF_TRANS + 2)])
    fr = BCA.frames(Path(video).stem, video, [x for v in ventanas for x in v], ancho=360, cache=cache)
    seg["frames_trans"] = round(time.time() - t1, 1)
    t1 = time.time()
    nuevas, detalle = [], []
    for c, v in zip(cands, ventanas):
        A, B = BCA.imagen(fr[v[0]]), BCA.imagen(fr[v[-1]])
        ps = []
        for tt in v[1:-1]:
            _, pr = M.elegir(modelo, proc, [A, B, BCA.imagen(fr[tt])], MEZCLA3_PROMPT, ["A", "B"], max_soft_tokens=BCA.TOK_EVENTO)
            ps.append(round(pr["A"], 3))
        detalle.append({"t": c["t"], "origen": f"limite_{c['tipo']}", "confianza": c["confianza"], "p_mezcla": ps})
        if max(ps) >= BCA.U_MEZCLA and not any(abs(c["t"] - x["t"]) <= 0.4 for x in list(trans_base) + nuevas):
            nuevas.append({"t": c["t"], "tipo": "disolvencia", "dur": None, "fuente": "banco_c_gemma"})
    seg["gemma_trans"] = round(time.time() - t1, 1)
    return nuevas, detalle, seg, len(cands)


# ------------------------------------------------------------------------------------------------ banco B (GPU)
def extraer_b(video, dur, work, forzar=False, log=None):
    """Medidas por cuadro (YOLO-pose + mediapipe cara a 3 fps; boca y RMS a 20 fps) con caché en `work`. UN `with gpu(...)`."""
    import banco_b_boca as BB
    import banco_b_features as BF
    from scripts.comun.gpu_lock import gpu
    work = Path(work)
    fj, bj = work / "b_features.json", work / "b_boca.json"
    if not forzar and fj.exists() and bj.exists() and min(fj.stat().st_mtime, bj.stat().st_mtime) >= Path(video).stat().st_mtime:
        return jload(fj), jload(bj)
    t0 = time.time()
    with gpu(f"sin_gemini banco B {Path(video).stem}"):
        t_gpu = time.time()
        filas, _, segf = BF.extraer(video, dur, rembg_on=False)
        bfilas, rms, segb = BB.extraer(video, dur)
    jsave(fj, {"fps": BF.FPS_F, "hasta": dur, "cuadros": filas, "_seg": segf})
    boca = {"fps": BB.FPS_B, "hasta": dur, "cuadros": bfilas, "_seg": segb, "rms": rms}
    jsave(bj, boca)
    if log:
        log(f"[Q {Path(video).stem}] candado GPU esperado {t_gpu - t0:.0f}s · features {segf.get('total')}s · boca {segb.get('total')}s")
    return {"fps": BF.FPS_F, "hasta": dur, "cuadros": filas, "_seg": segf}, boca


def ocr_placas(video):
    """-> `ocr_fn(rangos)` de `banco_b_quien_comp.medir_planos`: OCR por MUESTRAS sólo en los planos sin persona. Un cuadro (el
    del medio); si tiene >= PLACA_LINEAS líneas, cuatro cuadros más repartidos (FR_PLACA). Devuelve [(lineas, tiempos_leidos)]."""
    import eventos_video as EV

    def validas(lin):
        return [l for l in lin if len(l["txt"].strip()) >= 3]

    def ocr_fn(rangos):
        if not rangos:
            return []
        mids = [round((a + b) / 2, 3) for a, b in rangos]
        lin1 = EV.ocr_cuadros(EV.leer_cuadros(video, mids))
        por1 = {}
        for l in lin1:
            por1.setdefault(l["t"], []).append(l)
        res = [None] * len(rangos)
        mas = []
        for i, ((a, b), m) in enumerate(zip(rangos, mids)):
            if len(validas(por1.get(m, []))) >= PLACA_LINEAS and b - a >= 0.7:
                mas.append((i, [round(a + f * (b - a), 3) for f in FR_PLACA if f != 0.5]))
            else:
                res[i] = (por1.get(m, []), [m])
        if mas:
            todos = sorted({t for _, ts in mas for t in ts})
            por2 = {}
            for l in EV.ocr_cuadros(EV.leer_cuadros(video, todos)):
                por2.setdefault(l["t"], []).append(l)
            for i, ts in mas:
                lin = list(por1.get(mids[i], []))
                for t in ts:
                    lin += por2.get(t, [])
                res[i] = (lin, sorted(ts + [mids[i]]))
        return res
    return ocr_fn


def textos_placas(video, planos):
    """Textos de cada placa (plano con quien == placa): OCR de dos cuadros (35 % y 70 %) -> [{t0, t1, texto}] para el .md."""
    import eventos_video as EV
    pl = [p for p in planos if p["quien"] == "placa"]
    if not pl:
        return []
    ts = {id(p): [round(p["t0"] + f * (p["t1"] - p["t0"]), 3) for f in (0.35, 0.7)] for p in pl}
    por = {}
    for l in EV.ocr_cuadros(EV.leer_cuadros(video, sorted({t for v in ts.values() for t in v}))):
        por.setdefault(l["t"], []).append(l)
    out = []
    for p in pl:
        vistos = []
        for t in ts[id(p)]:
            for l in sorted(por.get(t, []), key=lambda l: (l["y0"], l["x0"])):
                tx = l["txt"].strip()
                if len(tx) >= 3 and tx.lower() not in [v.lower() for v in vistos]:
                    vistos.append(tx)
        out += [{"t0": p["t0"], "t1": p["t1"], "texto": tx} for tx in vistos]
    return out


def unir_placas(clasif):
    """03-10: dentro de una placa / endcard lo que ENTRA (textos, producto, botón) es animación, no un límite de plano. Planos
    seguidos clasificados `placa` se unen en UNO (el primero se estira hasta el fin del último). -> (clasif, límites quitados)."""
    out, quitados = [], []
    for c in clasif:
        if out and c.get("quien") == "placa" and out[-1].get("quien") == "placa" and abs(c["t0"] - out[-1]["t1"]) < 0.05:
            quitados.append(round(c["t0"], 3))
            out[-1] = dict(out[-1], t1=c["t1"])
            continue
        out.append(dict(c))
    return out, quitados


def clasificar_b(video, dur, planos, ff, boca, words=None):
    """quien / composición / costura / caja por plano desde las medidas en memoria. -> (lista por plano, medidas pm)."""
    import banco_b_habla as H
    import banco_b_quien_comp as Q
    from banco_b_agregar import FPS_G
    from caja_sobre_aroll import decodificar
    gris = decodificar(video, FPS_G, None)
    S = H.series_de({"cuadros": boca["cuadros"], "_seg": {"fps": boca["_seg"]["fps"]}}, boca["rms"], words or [])
    pm = Q.medir_planos(planos, ff["cuadros"], None, gris, S, lineas=None, ocr_fn=ocr_placas(video), costuras=False)
    return Q.clasificar(pm, gris), pm


# ------------------------------------------------------------------------------------------------ medio / bn
def medio_y_bn(video, planos):
    """medio foto/video (paso_c.mov_mediano, una frontera en 0,6; en insert se mide DENTRO de la caja y en pip FUERA) y bn (saturación
    HSV media < U_BN) por plano. -> (medios, ambiguos, bn, movs): listas paralelas a `planos`."""
    import paso_c as PC
    from caja_sobre_aroll import decodificar
    fr10 = decodificar(video, PC.FPS_MEDIO)
    medios, amb, movs = [], [], []
    for p in planos:
        comp = p.get("composicion")
        caja = p.get("caja") if comp in ("insert", "pip") else None
        mov = None if p.get("quien") == "aroll" else PC.mov_mediano(fr10, p["t0"], min(p["t1"], p["t0"] + 60.0), caja, afuera=(comp == "pip"))
        m, a = PC.medio_sin_gemini(p, mov)
        medios.append(m)
        amb.append(a)
        movs.append(None if mov is None else round(mov, 3))
    del fr10
    sat = _saturacion_por_cuadro(video)
    bn = []
    for p in planos:
        a = int(round((p["t0"] + 0.1) * FPS_BN))
        b = max(a + 1, int(round((p["t1"] - 0.1) * FPS_BN)))
        seg = sat[a:b] if len(sat[a:b]) else sat[max(0, min(a, len(sat) - 1)):][:1]
        bn.append(bool(len(seg) and float(np.median(seg)) < U_BN))
    return medios, amb, bn, movs


def _saturacion_por_cuadro(video, fps=FPS_BN, w=160, h=90):
    """Saturación HSV media por cuadro (0-255) a `fps`, en tramos (un video de 5 min no entra entero en int16)."""
    cmd = ["ffmpeg", "-v", "error", "-i", str(video), "-an", "-vf", f"fps={fps},scale={w}:{h}:flags=area,format=rgb24", "-f", "rawvideo", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.uint8)
    n = len(x) // (w * h * 3)
    rgb = x[:n * w * h * 3].reshape(n, h, w, 3)
    out = np.zeros(n, np.float32)
    for a in range(0, n, 400):
        f = rgb[a:a + 400].astype(np.int16)
        mx, mn = f.max(3), f.min(3)
        out[a:a + 400] = np.where(mx > 0, (mx - mn) * 255.0 / np.maximum(mx, 1), 0).reshape(len(f), -1).mean(1)
    return out


# ------------------------------------------------------------------------------------------------ texto (eventos + estilo)
def texto_eventos(video, planos, cache_dir):
    """`eventos_video.analizar_completo`: subtítulo (y_centro, altura_fija), elementos con texto, movimiento por plano, OCR de pocos cuadros."""
    import eventos_video as EV
    return EV.analizar_completo(video, planos, str(cache_dir))


def estilo_subtitulo(video, dur, sub, lineas_dispersas):
    """Estilo del subtítulo con OCR sólo en K_VENTANAS ventanas de +-SEMILLA_VENT s (2 cuadros/s) alrededor de los cuadros donde el OCR
    de pocos cuadros vio el subtítulo. -> (dict de banco_a_04_estilo | None, cuadros leídos)."""
    import banco_a_04_estilo as E
    import eventos_video as EV
    import texto_en_video as tev
    if not (sub or {}).get("hay"):
        return None, 0
    y0, y1 = sub.get("y0"), sub.get("y1")

    def candidatos(banda):
        c = []
        for b in tev.a_bloques(lineas_dispersas):
            yc = (b["y0"] + b["y1"]) / 2
            if (abs((b["x0"] + b["x1"]) / 2 - 0.5) <= tev.CENTRO_TOL and b["h"] <= tev.MAX_H_SUB and tev.texto_valido(b["txt"])
                    and (not banda or y0 is None or y0 - 0.06 <= yc <= y1 + 0.06)):
                c.append(round(b["t"], 2))
        return sorted(set(c))
    tt = candidatos(True) or candidatos(False)
    if not tt:
        return None, 0
    if len(tt) > K_VENTANAS:
        tt = [tt[i] for i in np.linspace(0, len(tt) - 1, K_VENTANAS).astype(int)]
    ts = sorted({round(min(max(t + k * 0.5, 0.0), max(dur - 0.05, 0.0)), 3) for t in tt for k in range(-3, 4)})
    lin = EV.ocr_cuadros(EV.leer_cuadros(video, ts))
    return E.estilo_de_lineas(lin, video), len(ts)


def overlays_candidatos(res):
    """Textos de los elementos de `eventos_video` (insert / pip / overlay con texto leído dentro de su caja) como overlays candidatos
    para que Gemma local decida cuáles FLOTAN (edición). Mismo formato que los de `texto_en_video`."""
    import texto_en_video as tev
    out = []
    for e in res.get("elementos") or []:
        for tx in e.get("textos") or []:
            c = tx["caja"]
            out.append({"t0": e["t0"], "t1": e["t1"], "texto": tx["texto"], "caja": c, "contraste": tx.get("contraste", 100.0),
                        "tipo": tev.tipo_de({"con": tx.get("contraste", 100.0), "x0": c[0], "x1": c[2], "texto": tx["texto"]}),
                        "fuente": "eventos"})
    return out


def texto_clasificado(video, dur, planos, res, words, work, previas=(), log=None):
    """Etapa A (texto, 03-10): TODO el texto quemado clasificado con `clasificar_texto` -> {subtitulo, overlays (carteles),
    texto_insert, texto_placa, texto_imagen}. OCR DENSO a 2 fps con caché (`<work>/ocr_denso.json`, o la del modo Gemini en
    `previas`: mismo formato), sondeo a 8 fps de los textos vistos en un solo cuadro y estilo (`banco_a_04_estilo`) del subtítulo
    y de cada cartel. `res` = salida de `eventos_video` (elementos, banda y altura del subtítulo)."""
    import clasificar_texto as CT
    import eventos_video as EV
    lin, fuente = CT.ocr_denso(video, dur, Path(work) / "ocr_denso.json", previas=previas, log=log)
    r = CT.clasificar(lin, words, res, planos, dur, ocr_fn=lambda ts: EV.ocr_cuadros(EV.iter_cuadros(video, ts)))
    CT.medir_estilos(video, r)
    out = CT.limpiar(r)
    out["_ocr_fuente"] = fuente or "ocr_denso nuevo"
    return out


def aplicar_texto(dd, texto, formas_previas=None):
    """overlays = carteles de `clasificar_texto` + las formas sin texto (flecha / círculo) de Gemma; subtitulo y
    planos[].texto_insert / texto_placa desde la clasificación (`clasificar_texto.aplicar`)."""
    import clasificar_texto as CT
    return CT.aplicar(dd, texto, formas_previas)


# ------------------------------------------------------------------------------------------------ Gemma local (GPU)
def _latido_candado(cada=60):
    """Mantiene VIVO el candado de GPU mientras V trabaja: `gpu_lock` da por huérfano un candado de > MAX_S (30 min) y otro proceso
    lo roba (03-10, R68: V de 7 referencias duró > 30 min, a jj5 le saltó «GPU sin candado» y se perdió todo V). Toca el mtime sólo
    si el candado es de ESTE proceso. -> Event: `.set()` lo apaga."""
    import threading
    from scripts.comun import gpu_lock
    fin = threading.Event()

    def latir():
        while not fin.wait(cada):
            try:
                if gpu_lock.LOCK.read_text(encoding="utf-8", errors="replace").split()[0] == str(os.getpid()):
                    os.utime(gpu_lock.LOCK)
            except (OSError, IndexError):
                pass
    threading.Thread(target=latir, daemon=True).start()
    return fin


def gemma(entradas, solo, cache_dir=None, log=None, guardar=None):
    """UNA carga de Gemma para todas las referencias. `entradas` = [{ref, video, dur, planos, transiciones, cortes_falsos_scene,
    overlays, cache, limites}] (`cache` = carpeta de cuadros de ESA referencia) -> {ref: dict de banco_c_aplicar.analizar_planos}.
    Todo dentro de UN `with gpu(...)` con latido (`_latido_candado`); `guardar(ref, dict)` se llama al terminar CADA referencia."""
    import banco_c_aplicar as BCA
    import banco_c_gemma_modelo as M
    import torch
    from scripts.comun.gpu_lock import gpu
    out = {}
    t0 = time.time()
    with gpu("sin_gemini gemma-4-E4B " + ",".join(e["ref"] for e in entradas)):
        latido = _latido_candado()
        t_gpu = time.time()
        modelo, proc, info = M.cargar(verbose=False)
        if log:
            log(f"[V] candado GPU esperado {t_gpu - t0:.0f}s · Gemma cargado en {info['segundos_carga']}s ({info['modo']}, {info['vram_gb']} GB)")
        for e in entradas:
            t1 = time.time()
            # 03-10: con `limites` (limites_plano) la lectura de transiciones va SÓLO sobre los límites no secos o dudosos
            # (`trans_gemma`); sin ellos (--cortes-viejo) queda la de banco_c_aplicar (umbral bajo de transiciones_video, 6 cuadros)
            gated = "trans" in solo and e.get("limites") is not None
            solo_e = [s for s in solo if not (gated and s == "trans")]
            o = BCA.analizar_planos(M, modelo, proc, e["ref"], e["video"], e["planos"], e["transiciones"], e["overlays"],
                                    e["dur"], solo_e, cache=e.get("cache") or cache_dir,
                                    cortes_falsos=e.get("cortes_falsos_scene"), con_bn=False)
            if gated:
                nuevas, det, seg, n_c = trans_gemma(M, modelo, proc, e["video"], e["limites"], o["transiciones"], e["dur"],
                                                     cache=e.get("cache") or cache_dir)
                o["transiciones"] = sorted(o["transiciones"] + nuevas, key=lambda x: x["t"])
                mb = o["_meta_banco_c"]
                mb["pasos"] = sorted(set(mb.get("pasos") or []) | {"trans"})
                mb["trans_detalle"], mb["trans_candidatos"] = det, f"limites_plano: {n_c} de {len(e['limites'])} (no secos o confianza < {U_CONF_TRANS})"
                mb["segundos"] = dict(mb.get("segundos") or {}, candidatos_transicion=0.0, **seg)
                mb["segundos_gemma_y_frames"] = round(sum(mb["segundos"].values()), 1)
            out[e["ref"]] = o
            out[e["ref"]]["_meta_banco_c"]["segundos_total_ref"] = round(time.time() - t1, 1)
            if log:
                log(f"[V {e['ref']}] {time.time() - t1:.0f}s {out[e['ref']]['_meta_banco_c']['segundos']}")
            if guardar:
                guardar(e["ref"], o)
        latido.set()
        del modelo
        torch.cuda.empty_cache()
    return out


# ------------------------------------------------------------------------------------------------ esquema final
def broll_hasta(planos, dur, hueco=1.0, frac_min=0.25):
    """Segundo hasta el que hay b-roll: inicio de la tirada de a-roll más larga (planos a-roll separados <= `hueco` s forman una tirada);
    sin a-roll (o con menos de `frac_min` de la duración) = toda la duración. Misma definición que la verdad de R68."""
    runs = []
    for p in planos:
        if p["quien"] != "aroll":
            continue
        if runs and p["t0"] - runs[-1]["fin"] <= hueco:
            runs[-1]["fin"] = p["t1"]
            runs[-1]["aroll"] += p["t1"] - p["t0"]
        else:
            runs.append({"t0": p["t0"], "fin": p["t1"], "aroll": p["t1"] - p["t0"]})
    if not runs:
        return dur
    r = max(runs, key=lambda r: r["aroll"])
    return round(r["t0"], 2) if r["aroll"] >= frac_min * dur else dur


def descripcion(p):
    """Frase corta DERIVADA de las medidas (no es una lectura del plano: `desc` libre sólo la daba Gemini)."""
    pe = p.get("persona") or {}
    partes = []
    hc = p.get("habla_camara") or {}
    # 07-11: «habla a cámara» MEDIDO (habla_camara.py: boca + mirada/yaw), ya no supuesto por `quien == "aroll"`
    frase_hc = {"habla_a_camara": "persona habla a cámara", "habla_sin_mirar": "persona habla sin mirar a cámara",
                "mira_sin_hablar": "persona mira a cámara SIN hablar"}.get(hc.get("modo"))
    if frase_hc:
        partes.append(frase_hc + ("" if hc.get("seguro") else " (dudoso)"))
    elif hc and p.get("quien") == "aroll":
        partes.append("persona en cuadro (no se mide que hable)")
    elif p.get("quien") == "aroll":
        partes.append("persona habla a cámara")
    elif p.get("quien") == "placa":
        partes.append("placa gráfica")
    else:
        partes.append(f"{p.get('tipo_imagen') or 'b-roll'} {p.get('composicion')}")
    for k in ("postura", "orient"):
        if pe.get(k):
            partes.append(str(pe[k]).replace("_", " "))
    if not frase_hc and pe.get("mirada") is True:
        partes.append("mira a cámara")
    elif not frase_hc and pe.get("mirada") is False:
        partes.append("no mira a cámara")
    if pe.get("sexo"):
        partes.append(pe["sexo"])
    return " · ".join(partes)[:90]


def armar(ref, dur, cz, clasif, medios, amb, bn, movs, gm, sub, overlays, estilo_meta):
    """Junta todo en el esquema de la verdad. `gm` = salida de `gemma()` (o None si falló), `clasif` = `clasificar_b`."""
    planos = []
    gp = (gm or {}).get("planos") or []
    for i, c in enumerate(clasif):
        p = {k: c[k] for k in ("t0", "t1", "quien", "composicion", "costura", "caja")}
        p["t0"], p["t1"] = round(p["t0"], 3), round(p["t1"], 3)
        p["medio"], p["bn"] = medios[i], bn[i]
        g = gp[i] if i < len(gp) else {}
        p["tipo_imagen"] = g.get("tipo_imagen")
        for k in ("toma", "estilo", "orientacion"):     # banco C v2 (03-10): Gemma los trae por plano
            if g.get(k) is not None:
                p[k] = g[k]
        if p["tipo_imagen"] == "placa" and g.get("medio") in ("animada", "foto"):
            p["medio"] = g["medio"]                     # placa: el movimiento entre cuadros de Gemma pisa al del paso C
        if g.get("persona") is not None:
            p["persona"] = g["persona"]
        p["desc"] = g.get("desc") or descripcion(dict(p))
        p["_desc_derivada"] = not g.get("desc")         # 07-11: se rehace con `habla_camara` (analizar_referencias)
        p["_hablando"] = bool(c.get("_hablando"))
        p["_combo"] = c.get("_combo")                   # puntaje de la boca: la zona de duda de `habla_camara`
        p["_razon"] = c.get("_razon")
        p["_mov"] = movs[i]
        p["_medio_ambiguo"] = bool(amb[i])
        if g.get("_pr_tipo") is not None:
            p["_pr_tipo"] = round(float(g["_pr_tipo"]), 3)
        planos.append(p)
    trans = (gm or {}).get("transiciones") if gm else None
    d = {"ref": ref, "dur_s": round(dur, 2), "auditado_hasta_s": None, "planos": planos,
         "transiciones": trans if trans is not None else cz["transiciones"],
         "cortes_falsos_scene": cz["cortes_falsos_scene"], "overlays": overlays, "subtitulo": sub,
         "estructura": {"broll_hasta_s": broll_hasta(planos, dur),
                        "pct_persona_sola": round(sum(p["t1"] - p["t0"] for p in planos if p["quien"] == "aroll") / max(dur, 0.1), 2)},
         "no_determinado": ["overlays de edición, flechas y círculos: sin ganador local (medición local, DUDOSO)",
                            "desc: frase derivada de las medidas, no una lectura del plano"],
         "_meta": {"modo": "sin_gemini", "estilo_subtitulo": estilo_meta,
                   "gemma": ((gm or {}).get("_meta_banco_c") or {}).get("segundos_total_ref")}}
    return d


def dudosos(d, gm_meta=None):
    """DUDOSOS del modo sin Gemini: lo que NO tiene ganador local o cae en la zona de duda de su umbral. -> lista de frases."""
    out = []
    pl = d["planos"]
    ts = lambda ps: ", ".join(f"{p['t0']:.0f}" for p in ps[:6])  # noqa: E731
    ov = [o for o in d.get("overlays") or [] if o.get("tipo") not in ("flecha", "circulo")]
    fm = [o for o in d.get("overlays") or [] if o.get("tipo") in ("flecha", "circulo")]
    if ov and any(o.get("fuente") == "clasificar_texto" for o in ov):
        dd_ = [o for o in ov if o.get("dudoso")]
        if dd_:
            out.append(f"carteles dudosos ({len(dd_)} de {len(ov)}; clasificar_texto, recall primero): "
                       + "; ".join(f"{o['t0']:.0f} «{str(o.get('texto'))[:18]}» {(o.get('_dudas') or [''])[0][:40]}" for o in dd_[:3]))
    elif ov:
        out.append(f"overlays de edición ({len(ov)}): medición local sin ganador (Gemma sobre el texto de los elementos) — DUDOSO")
    if fm:
        out.append(f"flechas/círculos ({len(fm)}): medición local ruidosa (racha de 2 s a 1 cuadro/s) — DUDOSO: "
                   + ", ".join(f"{o['tipo']} {o['t0']:.0f}-{o['t1']:.0f}" for o in fm[:3]))
    am = [p for p in pl if p.get("_medio_ambiguo")]
    if am:
        out.append(f"medio foto/video en zona de duda (movimiento 0,6-1,5) en {len(am)} planos ({ts(am)})")
    bj = [p for p in pl if p.get("_pr_tipo") is not None and p["_pr_tipo"] < 0.5]
    if bj:
        out.append(f"tipo_imagen con confianza < 0,5 en {len(bj)} planos ({ts(bj)})")
    sa = [p for p in pl if p["composicion"] in ("split_h", "split_v") and "sin a-roll" in (p.get("_razon") or "")]
    if sa:
        out.append(f"split por costura dura SIN a-roll de referencia en {len(sa)} planos ({ts(sa)})")
    sv = [p for p in pl if p["quien"] == "broll" and p.get("persona") and p["persona"].get("mirada") is None and p.get("tipo_imagen") == "persona"]
    if sv:
        out.append(f"persona sin mirada medible en {len(sv)} planos ({ts(sv)})")
    # 07-10 (R74-t1, t3, R75-t8): «broll» con la BOCA en sincronía con la voz = casi siempre a-roll de ENTREVISTA
    # (persona sentada de perfil, chica en cuadro o cortada abajo: no pasa `es_aroll_limpio` y sin otro a-roll con qué
    # comparar todo cae en broll). «Mira a cámara ≠ habla» vale al revés también: no mirar a cámara ≠ no hablar.
    hb = [p for p in pl if p["quien"] == "broll" and p.get("_hablando")]
    if hb:
        dur = sum(p["t1"] - p["t0"] for p in hb)
        out.append(f"b-roll con la BOCA hablando en sincronía en {len(hb)} planos ({dur:.0f} s: {ts(hb)}) — "
                   "probable A-ROLL de entrevista/perfil: verificar HABLA antes del guión")
    # 07-11: «habla a cámara» medido (habla_camara.py) con señales que chocan → el agente mira ESOS cuadros
    hd = [(k, p) for k, p in enumerate(pl, 1) if p.get("habla_camara") and not p["habla_camara"]["seguro"]]
    if hd:
        out.append(f"habla a cámara DUDOSO en {len(hd)} planos (mirar el cuadro: "
                   + ", ".join(f"P{k} {p['habla_camara']['modo'].replace('_', ' ')}" for k, p in hd[:5])
                   + (" …" if len(hd) > 5 else "") + ")")
    ed = (d.get("espacios") or {}).get("dudosos") or []
    if ed:
        out.append(f"mismo espacio DUDOSO en {len(ed)} pares de planos (mirar: "
                   + ", ".join(f"P{x['planos'][0]}~P{x['planos'][1]}" for x in ed[:5]) + (" …" if len(ed) > 5 else "") + ")")
    if (d.get("subtitulo") or {}).get("hay") and not (d["subtitulo"].get("estilo")):
        out.append("subtítulo visto pero sin estilo medido (pocas ventanas de OCR)")
    return out
