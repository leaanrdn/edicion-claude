# -*- coding: utf-8 -*-
"""clasificar_texto.py — clasifica TODO el texto quemado de una referencia en subtítulo / cartel / texto del insert / texto de la
placa / texto de la imagen (sin Claude ni Gemini). Lo usa `analizar_referencias.py --sin-gemini` (etapa A, vía `sin_gemini.py`).

Por qué existe (03-10): el modo sin Gemini encontraba 0 de 17 y 0 de 11 carteles en los controles: los tomaba como subtítulo porque
el subtítulo se elegía por familia de letra (`texto_en_video.elegir_subtitulo`). Para Leandro los carteles son FUNDAMENTALES
(recall 100 %): acá un texto es subtítulo sólo si TRANSCRIBE LA VOZ; los falsos se bajan CLASIFICANDO, nunca con un umbral que
pierda un cartel real.

Regla de la casa (reglas/SUBS-CARTELES-OVERLAYS.md, reglas/PROMPTS-E-IMAGENES.md § CÓMO SE NOMBRA):
  SUBTÍTULO  >= MIN_VOZ (60 %) de sus letras aparecen en `words[]` de Whisper dentro de +-VENTANA_VOZ s (1,5) de su aparición, y es
             de la familia (alto de letra) que va cambiando frase a frase.
  SIN VOZ    `words[]` sin >= MIN_PALABRAS_VOZ palabras distintas de las alucinaciones de Whisper (lista de qa_final_video.RELLENO +
             qa_musica.RUIDO) -> todo texto quemado es cartel (no hay subtítulo).
  CARTEL     texto que NO transcribe la voz, >= MIN_CARTEL_S (0,8 s), aunque cambie por plano o cruce cortes (un cartel que
             persiste a través de varios planos es UN cartel) -> `overlays[]` (tipo cartel / globo / sello).
  INSERT     caja dentro de un elemento parcial (insert / pip) y vive dentro de su vida (+-TOL_INSERT) -> `planos[].texto_insert`.
  PLACA      dentro de un plano `placa` (endcard) -> va en el plano (`texto_placa`), no en overlays.
  IMAGEN     se mueve con el fondo / aparece y desaparece (no persiste quieto) / letra diminuta / bloque de página (muchos
             textos a la vez) / marca de agua -> `texto_imagen` (no es overlay). Ante DUDA queda como cartel `dudoso` (recall
             primero); Gemma sólo puede CONFIRMAR un dudoso (`gemma_overlays`), nunca descartarlo.
Entrada: líneas de OCR (`texto_en_video` / `eventos_video.ocr_cuadros`: t, txt, sc, x0, y0, x1, y1, con) de un barrido DENSO (2 fps:
todo texto >= 0,8 s cae en >= 1 cuadro), `words[]` de la transcripción, `eventos_video` (elementos, subtitulo) y los planos.

Uso (CLI de medición; SÓLO `.venv-voz/Scripts/python.exe`, PYTHONUTF8=1):
    python scripts/verificar/clasificar_texto.py <TANDA_DIR> [--solo jj3] [--ocr-dir DIR] [--sistema DIR] [--out DIR] [--sin-estilo]
  lee <TANDA>/_referencias/_analisis/<ref>.json (o --sistema), _work_sin_gemini/<ref>/eventos.json, edit/transcripts/<ref>.json y el
  OCR denso (--ocr-dir, `_work_sin_gemini/<ref>/ocr_denso.json` o `_work/_paso-A/_ocr/<ref>.json`); imprime la tabla de textos y, con
  --out, escribe <out>/<ref>.json = el sistema con overlays/subtitulo/texto_insert de este módulo (para `sistema_vs_auditoria.py`).
"""
import ast
import difflib
import json
import os
import re
import sys
import threading
import time
import unicodedata
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
for _p in (str(AQUI), str(RAIZ / "scripts" / "analisis"), str(RAIZ)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import texto_en_video as tev  # noqa: E402

VENTANA_VOZ = 1.5        # +-s alrededor de la aparición del texto donde se buscan sus palabras en `words[]`
MIN_VOZ = 0.60           # fracción de las letras del texto que la voz dice -> transcribe la voz
MIN_PALABRAS_VOZ = 8     # palabras distintas (sin alucinaciones) para que haya VOZ REAL
MIN_CARTEL_S = 0.8       # un cartel dura al menos esto (con un barrido de 2 fps, uno visto en 2 cuadros ya lo cumple)
TOL_INSERT = 0.3         # el texto del insert entra y sale con él (+- esto, más el paso del muestreo)
H_TOL_SUB = 0.35         # misma familia de letra que el subtítulo si el alto difiere <= 35 %
MOV_IMAGEN = 0.02        # desvío mediano (MAD) del centro entre cuadros: más = el texto se mueve con el fondo
H_DIMINUTA = 0.014       # alto de letra (fracción del cuadro) por debajo del cual es texto de la imagen (etiqueta)
PAGINA_N = 7             # textos válidos a la vez en el cuadro: más = página / pantalla / lámina (texto de la imagen)
UNIR_GAP = 1.2           # dos tramos del MISMO texto en el mismo lugar separados <= esto son UN cartel (el OCR falló un cuadro)
INTERMITENTE = 0.45      # visto en menos de esta fracción de los cuadros de su vida (vida >= 2 s) = no persiste quieto
MARCA_AGUA_FRAC = 0.5    # texto chico en un borde durante >= esta fracción del video = marca de agua
LEGIBLE_CON = 180        # contraste local (p90-p10 de luminancia en su caja, `texto_en_video`) del texto de EDICIÓN (caja, contorno o
                         # sombra: 245-255 en R68); por encima, una señal DÉBIL de «texto de la imagen» no lo descarta (queda dudoso)
TIPOS_INSERT = ("insert", "pip")
ALUC_EXTRA = ("no es el momento para la musica", "subtitulos realizados por", "subtitulos por la comunidad", "gracias por ver",
              "suscribete al canal", "dale like", "hasta la proxima")


# ------------------------------------------------------------------------------------------------ normalización
_U = ("cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciseis diecisiete dieciocho "
      "diecinueve veinte").split()
_D = {3: "treinta", 4: "cuarenta", 5: "cincuenta", 6: "sesenta", 7: "setenta", 8: "ochenta", 9: "noventa"}
_C = {1: "ciento", 5: "quinientos", 7: "setecientos", 9: "novecientos"}


def num_es(n):
    """Entero 0-999 en letras (sin espacios: la comparación es por letras corridas). «30» del cartel = «treinta» de Whisper."""
    if n <= 20:
        return _U[n]
    if n < 30:
        return "veinti" + _U[n - 20]
    if n < 100:
        d, u = divmod(n, 10)
        return _D[d] + ("" if u == 0 else "y" + _U[u])
    if n == 100:
        return "cien"
    if n < 1000:
        c, r = divmod(n, 100)
        return _C.get(c, _U[c] + "cientos") + ("" if r == 0 else num_es(r))
    if n < 1000000:
        m, r = divmod(n, 1000)
        return ("mil" if m == 1 else num_es(m) + "mil") + ("" if r == 0 else num_es(r))
    return str(n)


def plano(s):
    """Letras corridas: sin tildes ni puntuación ni espacios, minúsculas, cifras en letras (el OCR pega palabras: «ELTINNITUSNO»)."""
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub(r"(?<=\d)[.,](?=\d{3}(?!\d))", "", s)            # 1.500 -> 1500 (Whisper escribe los miles con punto)
    s = s.replace("%", " por ciento ").replace("$", " dolares ")
    s = re.sub(r"\d{1,6}", lambda m: num_es(int(m.group())), s)
    return re.sub(r"[^a-z0-9]+", "", s)


def _con_espacios(s):
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


# ------------------------------------------------------------------------------------------------ texto literal separado (03-10)
# RapidOCR pega palabras («IELTINNITUSNO TIENECURA!»). Se separa con un LÉXICO = palabras de la transcripción de la referencia +
# este diccionario chico de español (función + frecuentes del rubro). SÓLO se insertan espacios: nunca se cambia ni agrega una letra.
LEXICO_ES = set("""a y o e u de la el lo los las un una unos unas al del en con sin por para que se no si ya es son era fue ser
estar esta este esto estos estas ese esa eso hay mas menos muy tan todo toda todos todas nada algo mi mis tu tus su sus me te le
les nos os yo vos usted ustedes ella ellos ellas nosotros como cuando donde quien cual porque pero ni sino tambien solo asi aca
aqui alli ahi hoy dia dias noche anos ano mes meses semana semanas vez veces primero primera numero uno dos tres cuatro cinco seis
siete ocho nueve diez cien mil tiene tienen tengo tenes tenia hace hacer hago puede pueden podes puedo dice dicen deci decir sabe
saber se sabia ver veo mira mire miren mirá escucha escuchar oido oidos oir cura curar sano sana salud medico medica medicos doctor
doctora remedio remedios pastilla pastillas gotas gotero gotitas lengua sangre cerebro nervio nervios ruido ruidos pitido zumbido
tinnitus acufeno acufenos silencio dormir sueno estres cuerpo vida mundo gente persona personas mujer hombre nuevo nueva mejor peor
bien mal real verdad mentira error errores falla fallida fallido solucion soluciones problema causa causas resultado resultados
natural naturales formula producto oferta gratis envio link abajo compra comprar ahora antes despues nunca siempre otra otro otros
otras mismo misma cada vez parte paso pasos secreto truco clave importante atencion atentamente ojo cuidado alerta stop basta
funciona funcionan sirve sirven nadie cualquier cualquiera ningun ninguna minuto minutos segundos horas tiempo""".split())
_SUELTAS = {"a", "y", "o", "e", "u"}
MIN_PEGADO = 8           # sólo se separan tokens de >= 8 letras (las palabras pegadas por el OCR; «esos» no se parte en «es os»)
TORCIDO = 0.30           # ancho por letra / alto de la caja (fracciones del cuadro vertical 9:16): texto horizontal 0,5-0,7; debajo =
                         # caja casi cuadrada para muchas letras = texto vertical o girado = impreso en un objeto (etiqueta de caja)


def _plano_paralelo(s):
    """Minúsculas sin tildes, UN carácter por carácter (los índices quedan alineados con `s`)."""
    out = []
    for c in s:
        b = "".join(x for x in unicodedata.normalize("NFKD", c) if not unicodedata.combining(x)).lower()
        out.append(b[:1] if b else c)
    return "".join(out)


def lexico_de(words):
    lx = set(LEXICO_ES)
    for w in words or []:
        for t in _con_espacios(str(w.get("text", ""))).split():
            if t and not t.isdigit():
                lx.add(t)
    return lx


def separar_literal(texto, lexico, max_desconocidas=1):
    """«IELTINNITUSNO TIENECURA!» -> «I EL TINNITUS NO TIENE CURA!». Por token (sin espacios): DP que cubre las letras con palabras
    del léxico (las de 1 letra sólo a/y/o/e/u) dejando a lo sumo `max_desconocidas` letras sueltas desconocidas en el BORDE del
    token; si no cierra, el token queda como vino. Sólo inserta espacios (nunca cambia ni agrega una letra)."""
    if not texto or not lexico:
        return texto
    salida = []
    for tok in texto.split(" "):
        m = re.match(r"^([^0-9A-Za-zÀ-ÿ]*)(.*?)([^0-9A-Za-zÀ-ÿ]*)$", tok)
        pre, cuerpo, pos = m.groups() if m else ("", tok, "")
        base = _plano_paralelo(cuerpo)
        if len(base) < MIN_PEGADO or not base.isalpha() or base in lexico:
            salida.append(tok)
            continue
        n = len(base)
        INF = 10 ** 9
        best = [(INF, None)] * (n + 1)          # (costo, corte anterior); costo = n.º de piezas + 5 por letra desconocida
        best[0] = (0, None)
        for i in range(n):
            if best[i][0] >= INF:
                continue
            for j in range(i + 1, n + 1):
                w = base[i:j]
                if len(w) >= 2 and w in lexico:
                    c = best[i][0] + 1
                elif w in _SUELTAS:
                    c = best[i][0] + 2            # «a/y/o» sueltas cuestan más (no partir «ademas» en «a de mas»)
                elif j - i == 1 and (i == 0 or j == n):
                    c = best[i][0] + 5            # letra suelta desconocida, sólo en el borde (p. ej. «¡» leída como «I»)
                else:
                    continue
                if c < best[j][0]:
                    best[j] = (c, i)
        if best[n][0] >= INF:
            salida.append(tok)
            continue
        cortes, j = [], n
        while j > 0:
            cortes.append(j)
            j = best[j][1]
        cortes = sorted(cortes)
        piezas, i = [], 0
        for j in cortes:
            piezas.append(cuerpo[i:j])
            i = j
        desconocidas = sum(1 for p in piezas if len(p) == 1 and _plano_paralelo(p) not in _SUELTAS)
        conocidas = sum(1 for p in piezas if len(p) >= 2)
        if desconocidas > max_desconocidas or conocidas < 2:
            salida.append(tok)
            continue
        salida.append(pre + " ".join(piezas) + pos)
    return " ".join(salida)


# ------------------------------------------------------------------------------------------------ voz real
def _literal(path, nombre):
    """Valor literal de una asignación de módulo SIN importarlo (qa_final_video / qa_musica corren cosas al importar)."""
    try:
        for n in ast.parse(Path(path).read_text(encoding="utf-8")).body:
            if isinstance(n, ast.Assign) and any(getattr(t, "id", None) == nombre for t in n.targets):
                return ast.literal_eval(n.value)
    except Exception:  # noqa: BLE001
        return None
    return None


def alucinaciones():
    """(frases, regex): las alucinaciones de Whisper que ya filtran `scripts/watcher/qa_final_video.py` (RELLENO) y `qa_musica.py`
    (RUIDO, música instrumental) + ALUC_EXTRA («No es el momento para la música»…)."""
    fr = [_con_espacios(x) for x in (_literal(RAIZ / "scripts" / "watcher" / "qa_final_video.py", "RELLENO") or [])]
    fr += [_con_espacios(x) for x in ALUC_EXTRA]
    rx = _literal(RAIZ / "qa_musica.py", "RUIDO")
    return sorted(set(f for f in fr if f)), (re.compile(rx, re.I) if isinstance(rx, str) else None)


def voz_real(words):
    """-> (hay_voz, palabras sin alucinaciones, n palabras distintas). Una palabra de una frase alucinada no cuenta."""
    ws = [w for w in words or [] if w.get("type", "word") == "word" and str(w.get("text", "")).strip()]
    if not ws:
        return False, [], 0
    frases, rx = alucinaciones()
    toks = [_con_espacios(w["text"]) for w in ws]
    txt, pos = "", []
    for i, t in enumerate(toks):
        a = len(txt)
        txt += t + " "
        pos.append((a, a + len(t)))
    mala = [False] * len(ws)

    def marcar(a, b):
        for i, (x, y) in enumerate(pos):
            if x < b and y > a:
                mala[i] = True
    for f in frases:
        for m in re.finditer(r"\b" + re.escape(f) + r"\b", txt):
            marcar(m.start(), m.end())
    if rx is not None:
        crudo = " ".join(str(w["text"]) for w in ws)
        if rx.search(crudo):
            # el regex está escrito para el texto CRUDO (con tildes): se marca la palabra que contiene cada coincidencia
            acc = 0
            for i, w in enumerate(ws):
                s = str(w["text"])
                if rx.search(s):
                    mala[i] = True
                acc += len(s) + 1
    for i, w in enumerate(ws):
        letras = [c for c in str(w["text"]) if c.isalpha()]
        if letras and sum(ord(c) < 0x250 for c in letras) / len(letras) < 0.9:
            mala[i] = True          # otro alfabeto = alucinación sobre música
    buenas = [w for w, m in zip(ws, mala) if not m]
    n = len({plano(w["text"]) for w in buenas if len(plano(w["text"])) >= 2})
    return n >= MIN_PALABRAS_VOZ, buenas, n


def cobertura_voz(texto, t0, t1, words, ventana=VENTANA_VOZ):
    """Fracción de las letras del texto que la voz dice en [t0 - ventana, t1 + ventana] (bloques en orden, >= 3 letras)."""
    s = plano(texto)
    if len(s) < 2:
        return 0.0
    v = "".join(plano(w["text"]) for w in words if w["end"] >= t0 - ventana and w["start"] <= t1 + ventana)
    if not v:
        return 0.0
    k = 3 if len(s) > 5 else 2
    m = difflib.SequenceMatcher(None, s, v, autojunk=False)
    return sum(b.size for b in m.get_matching_blocks() if b.size >= k) / len(s)


# ------------------------------------------------------------------------------------------------ tracks
def _paso(lineas):
    ts = sorted({round(l["t"], 3) for l in lineas})
    if len(ts) < 3:
        return 0.5
    return float(np.clip(np.median(np.diff(ts)), 0.1, 2.0))


def valido(s):
    """Texto legible (no ruido del OCR): >= 2 letras latinas y >= 3 caracteres alfanuméricos («DÍA 30» vale; «16151» no)."""
    letras = [c for c in s if c.isalpha()]
    if len(letras) < 2 or sum(ord(c) < 0x250 for c in letras) / len(letras) < 0.9:
        return False
    return sum(c.isalnum() for c in s) >= 3 and (len(letras) >= 4 or any(c.isdigit() for c in s))


def tracks_de(lineas, paso):
    """Bloques por cuadro (`tev.a_bloques`) -> tracks (`tev.a_tracks`) + las observaciones de cada track con su caja (para medir
    movimiento) + unión de tramos del MISMO texto en el mismo lugar separados <= UNIR_GAP (el OCR falló uno o dos cuadros)."""
    bl = [b for b in tev.a_bloques(lineas) if valido(b["txt"])]
    por_t = {}
    for b in bl:
        por_t.setdefault(round(b["t"], 3), []).append(b)
    trs = tev.a_tracks(bl, paso)
    for tr in trs:
        obs = []
        for t, yc in tr["ys_t"]:
            c = [b for b in por_t.get(round(t, 3), []) if abs((b["y0"] + b["y1"]) / 2 - yc) < 1e-6]
            if c:
                obs.append(c[0])
        tr["_obs"] = obs
    trs = [s for tr in trs for s in _partir_si_cambia(tr, paso)]
    trs.sort(key=lambda t: t["t0"])
    out = []
    for tr in trs:
        par = None
        for o in out:
            if (0 <= tr["t0"] - o["t1"] <= UNIR_GAP and abs(tr["y"] - o["y"]) <= 0.05
                    and abs((tr["x0"] + tr["x1"]) / 2 - (o["x0"] + o["x1"]) / 2) <= 0.15
                    and difflib.SequenceMatcher(None, tr["nb"], o["nb"]).ratio() >= 0.75):
                par = o
        if par is None:
            out.append(tr)
            continue
        par["t1"] = max(par["t1"], tr["t1"])
        par["n"] += tr["n"]
        par["ys_t"] = par["ys_t"] + tr["ys_t"]
        par["_obs"] = par["_obs"] + tr["_obs"]
    for tr in out:
        tr["_ntxt"] = {round(b["t"], 3) for b in tr["_obs"]}
    return out, por_t


def _track_de_obs(obs, paso):
    txts = [b["txt"] for b in obs]
    txt = max(set(txts), key=lambda s: (txts.count(s), len(s)))
    med = lambda k: float(np.median([b[k] for b in obs]))  # noqa: E731
    return {"t0": max(0.0, obs[0]["t"] - paso / 2), "t1": obs[-1]["t"] + paso / 2, "n": len(obs), "texto": txt, "nb": tev.norm(txt),
            "y": float(np.median([(b["y0"] + b["y1"]) / 2 for b in obs])), "h": med("h"), "x0": med("x0"), "x1": med("x1"),
            "y0": med("y0"), "y1": med("y1"), "con": med("con"), "lineas": int(np.median([b["n"] for b in obs])),
            "ys_t": [(b["t"], (b["y0"] + b["y1"]) / 2) for b in obs], "_obs": obs}


def _partir_si_cambia(tr, paso):
    """`tev.a_tracks` une «DIA 1» y «DIA 30» en el mismo lugar (parecido >= 0,6): un cartel cuyo texto CAMBIA (y el nuevo texto
    persiste >= 2 cuadros) son DOS carteles (cartel por plano)."""
    obs = sorted(tr.get("_obs") or [], key=lambda b: b["t"])
    if len(obs) < 3:
        return [tr]
    pl = [plano(b["txt"]) for b in obs]
    cortes, ref = [], pl[0]
    for i in range(1, len(obs)):
        if (difflib.SequenceMatcher(None, pl[i], ref).ratio() < 0.85 and i + 1 < len(obs)
                and difflib.SequenceMatcher(None, pl[i], pl[i + 1]).ratio() >= 0.85):
            cortes.append(i)
            ref = pl[i]
    if not cortes:
        return [tr]
    segs = [obs[a:b] for a, b in zip([0] + cortes, cortes + [len(obs)])]
    return [_track_de_obs(s, paso) for s in segs if s]


def _mad(xs):
    xs = np.asarray(xs, float)
    return float(np.median(np.abs(xs - np.median(xs)))) if len(xs) else 0.0


def _dentro(c, caja, m=0.02):
    xc, yc = (c[0] + c[2]) / 2, (c[1] + c[3]) / 2
    return caja[0] - m <= xc <= caja[2] + m and caja[1] - m <= yc <= caja[3] + m


def _parciales(elementos_eventos, planos):
    """Elementos parciales (insert / pip) con caja: de `eventos_video.elementos` y de los planos con composición insert/pip."""
    out = []
    for e in (elementos_eventos or {}).get("elementos") or []:
        if e.get("tipo") in TIPOS_INSERT and e.get("caja"):
            out.append({"t0": float(e["t0"]), "t1": float(e["t1"]), "caja": e["caja"], "fuente": "eventos"})
    for p in planos or []:
        if p.get("composicion") in TIPOS_INSERT and p.get("caja"):
            out.append({"t0": float(p["t0"]), "t1": float(p["t1"]), "caja": p["caja"], "fuente": "plano"})
    return out


def _tipo(tr):
    """Tipo del esquema (`esquema_referencia.OVERLAY_TIPO`): globo si exclama y es ancho (tev.tipo_de), sello si es chico y de poco
    contraste, cartel en el resto (MAPEO_OVERLAY: «texto» -> «cartel»)."""
    t = tev.tipo_de({"con": tr["con"], "x0": tr["x0"], "x1": tr["x1"], "texto": tr["texto"]})
    return "cartel" if t == "rotulo" else t


def _familia_sub(trs, hay_voz, ev):
    """(alto de letra, [bandas y0-y1]) del subtítulo. Prior: `eventos_video` (banda con varios textos distintos, h_letra: 6/6 en
    R68); si no lo trae, los textos CENTRADOS que transcriben la voz (alto y banda ponderados por tiempo)."""
    if not hay_voz:
        return None, []
    es = (ev or {}).get("subtitulo") or {}
    bandas = [(b["y0"], b["y1"]) for b in (ev or {}).get("bandas_subtitulo") or []
              if b.get("y0") is not None and (b.get("textos_distintos") or 0) >= 3]
    if es.get("hay") and es.get("y0") is not None and (es["y0"], es["y1"]) not in bandas:
        bandas.append((es["y0"], es["y1"]))
    cand = [t for t in trs if t["voz"] >= MIN_VOZ and abs((t["x0"] + t["x1"]) / 2 - 0.5) <= tev.CENTRO_TOL]
    if es.get("hay") and es.get("h_letra"):
        return float(es["h_letra"]), bandas
    if not cand:
        return None, bandas
    p = [max(1, int(round(t["dur"] * 2))) for t in cand]
    h = float(np.median(np.repeat([t["h"] for t in cand], p)))
    ys = np.repeat([t["y"] for t in cand if abs(t["h"] - h) / h <= H_TOL_SUB] or [0.5], 1)
    if not bandas and len(ys):
        y = float(np.median(ys))
        bandas = [(y - 0.04, y + 0.04)]
    return h, bandas


# ------------------------------------------------------------------------------------------------ clasificación
def _solapa_frac(a, b):
    """Fracción de la vida de `a` que comparte con `b`."""
    return max(0.0, min(a["t1"], b["t1"]) - max(a["t0"], b["t0"])) / max(a["t1"] - a["t0"], 1e-3)


def _dist(a, b):
    """Distancia entre las cajas (0 si se tocan), en fracción del cuadro."""
    dx = max(0.0, max(a["x0"], b["x0"]) - min(a["x1"], b["x1"]))
    dy = max(0.0, max(a["y0"], b["y0"]) - min(a["y1"], b["y1"]))
    return max(dx, dy)


def _motivo_imagen(tr, planos, paso, dur):
    """-> None | ("fuerte"|"debil", motivo): ¿el texto es de la IMAGEN (no puesto en edición)? Sólo geometría y contraste."""
    if tr["reaparece"] is not None:
        return "fuerte", f"objeto filmado: el mismo texto reaparece en otro lugar/tamaño ({tr['reaparece']} s)"
    if tr["mov"] > MOV_IMAGEN:
        return "fuerte", f"se mueve con el fondo (MAD {tr['mov']})"
    if tr["h"] < H_DIMINUTA:
        return "fuerte", f"letra diminuta (h {tr['h']:.3f})"
    if tr["n_cuadro"] >= PAGINA_N:
        return "fuerte", f"página/lámina ({tr['n_cuadro']} textos a la vez)"
    letras = sum(1 for c in str(tr.get("texto") or "") if c.isalnum())
    if letras >= 4 and tr["h"] > 0 and (tr["x1"] - tr["x0"]) / letras / tr["h"] < TORCIDO:
        return "debil", (f"texto vertical/girado (ancho por letra / alto {(tr['x1'] - tr['x0']) / letras / tr['h']:.2f} < {TORCIDO}):"
                         " impreso en un objeto que gira con él (etiqueta de caja)")
    chico = tr["h"] < 0.035
    centrado = abs((tr["x0"] + tr["x1"]) / 2 - 0.5) <= tev.CENTRO_TOL
    borde = tr["x0"] < 0.08 or tr["x1"] > 0.92 or tr["y0"] < 0.08 or tr["y1"] > 0.92
    if tr["con"] < 60 and chico:
        return "debil", f"letra chica y sin contraste (con {tr['con']:.0f}): impresa en un objeto"
    un_plano = next((p for p in planos or [] if tr["t0"] >= p["t0"] - paso and tr["t1"] <= p["t1"] + paso), None)
    if un_plano is not None and tr["con"] < LEGIBLE_CON and (chico or not centrado):
        return "debil", (f"vive dentro de un plano ({un_plano['t0']:.1f}-{un_plano['t1']:.1f}) sin contraste de edición "
                         f"(con {tr['con']:.0f}) y {'chico' if chico else 'descentrado'}")
    if borde and chico and not centrado and tr["con"] < 120:
        return "debil", "logo/marca chica en una esquina"
    if tr["dur"] >= 2.0 and tr["presencia"] < INTERMITENTE:
        return "debil", f"no persiste quieto (visto en {tr['presencia']:.0%} de su vida)"
    if borde and tr["h"] < 0.04 and tr["dur"] >= MARCA_AGUA_FRAC * dur:
        return "debil", "marca de agua (chico, en un borde, casi todo el video)"
    return None


def _sondear(tr, ocr_fn):
    """Texto visto en UN cuadro del barrido: OCR a 8 fps alrededor (+-0,375 s) -> duración estimada (s) o None si el sondeo no
    lo vuelve a encontrar ni en su propio cuadro (entonces no se decide: queda dudoso). Fija tr['_t_sondeo']."""
    t = tr["_obs"][0]["t"] if tr.get("_obs") else (tr["t0"] + tr["t1"]) / 2
    ts = [round(t + k * 0.125, 3) for k in (-3, -2, -1, 1, 2, 3) if t + k * 0.125 >= 0]
    try:
        lin = ocr_fn(ts)
    except Exception:  # noqa: BLE001
        return None
    vistos = [t]
    for l in lin:
        yc = (l["y0"] + l["y1"]) / 2
        if abs(yc - tr["y"]) <= 0.06 and difflib.SequenceMatcher(None, tev.norm(l["txt"]), tr["nb"]).ratio() >= 0.6:
            vistos.append(l["t"])
    a, b = min(vistos) - 0.0625, max(vistos) + 0.0625
    tr["_t_sondeo"] = (round(max(0.0, a), 2), round(b, 2))
    return b - a


def clasificar(textos_ocr, transcript_words, elementos_eventos=None, planos=None, dur=None, gemma_overlays=None, ocr_fn=None):
    """-> {subtitulo, overlays, texto_insert, texto_placa, texto_imagen, _voz, _tracks}.
    `textos_ocr`: líneas de OCR de un barrido denso · `transcript_words`: words[] {text, start, end} · `elementos_eventos`: salida de
    `eventos_video.analizar_completo` (usa `elementos` y `subtitulo`) · `planos`: [{t0, t1, quien, composicion, caja}] ·
    `gemma_overlays`: overlays que Gemma confirmó como edición (sólo desempatan un dudoso hacia cartel)."""
    if isinstance(elementos_eventos, list):          # el `eventos` del .json final es la lista de elementos
        elementos_eventos = {"elementos": elementos_eventos}
    lineas = [l for l in textos_ocr or [] if len(str(l.get("txt", "")).strip()) >= 2]
    paso = _paso(lineas)
    if dur is None:
        dur = max([l["t"] for l in lineas] + [p["t1"] for p in planos or []] + [0.1])
    hay_voz, words, n_pal = voz_real(transcript_words)
    trs, por_t = tracks_de(lineas, paso)
    parciales = _parciales(elementos_eventos, planos)
    placas = [p for p in planos or [] if p.get("quien") == "placa"]
    tol_ins = TOL_INSERT + paso
    # textos válidos por cuadro (página / lámina = muchos a la vez)
    n_por_t = {t: len(bs) for t, bs in por_t.items()}
    for tr in trs:
        o = tr["_obs"] or []
        caja = [tr["x0"], tr["y0"], tr["x1"], tr["y1"]]
        tr["caja"] = [round(v, 3) for v in caja]
        tr["dur"] = round(tr["t1"] - tr["t0"], 2)
        variantes = sorted({b["txt"] for b in o} | {tr["texto"]}, key=len, reverse=True)[:3]
        tr["voz"] = round(max([cobertura_voz(v, tr["t0"], tr["t1"], words) for v in variantes] + [0.0]), 2) if hay_voz else 0.0
        tr["hay_palabras"] = bool(hay_voz and any(w["end"] >= tr["t0"] - VENTANA_VOZ and w["start"] <= tr["t1"] + VENTANA_VOZ
                                                   for w in words))
        xs = [(b["x0"] + b["x1"]) / 2 for b in o]
        ys = [(b["y0"] + b["y1"]) / 2 for b in o]
        tr["mov"] = round(max(_mad(xs), _mad(ys)), 3) if len(o) >= 3 else 0.0
        vida = tr["t1"] - tr["t0"]
        esperados = max(1.0, vida / paso)
        tr["presencia"] = round(min(1.0, len(tr["_ntxt"]) / esperados), 2)
        tr["n_cuadro"] = int(np.median([n_por_t.get(round(b["t"], 3), 1) for b in o])) if o else 1
    # el MISMO texto que reaparece en otro lugar o con otro tamaño = un objeto filmado (etiqueta, caja del producto, lámina)
    for tr in trs:
        tr["reaparece"] = None
        if len(tr["nb"]) < 4:
            continue
        for o in trs:
            if o is tr or (o["t0"] < tr["t1"] + 1.5 and tr["t0"] < o["t1"] + 1.5):
                continue
            if difflib.SequenceMatcher(None, tr["nb"], o["nb"]).ratio() < 0.8:
                continue
            dxy = max(abs(tr["y"] - o["y"]), abs((tr["x0"] + tr["x1"]) / 2 - (o["x0"] + o["x1"]) / 2))
            rh = max(tr["h"], o["h"]) / max(min(tr["h"], o["h"]), 1e-4)
            if dxy > 0.06 or rh > 1.3:
                tr["reaparece"] = round(o["t0"], 2)
                break
    h_sub, bandas = _familia_sub(trs, hay_voz, elementos_eventos)
    sub, overlays, ins, plc, img, resto = [], [], [], [], [], []
    trs.sort(key=lambda t: -t["voz"])        # los que transcriben la voz primero (la 2ª línea se pega a un subtítulo ya elegido)
    for tr in trs:
        motivo, dudas = None, []
        caja = tr["caja"]
        fam = h_sub is not None and abs(tr["h"] - h_sub) / h_sub <= H_TOL_SUB
        en_banda = any(a - 0.05 <= tr["y"] <= b + 0.05 for a, b in bandas)
        centrado = abs((tr["x0"] + tr["x1"]) / 2 - 0.5) <= tev.CENTRO_TOL
        # 1 subtítulo: transcribe la voz, es de su familia de letra (o está en su banda: palabra resaltada más grande) y centrado
        # (sin exigir la banda: un subtítulo que cambia de altura —jj4 0,50 / 0,78— sigue siendo subtítulo)
        # (en un cuadro con página —muchos textos a la vez— sólo dentro de su banda: la página leída en voz alta NO es subtítulo, jj6)
        pagina = tr["n_cuadro"] >= PAGINA_N
        if (hay_voz and tr["voz"] >= MIN_VOZ and centrado
                and (fam and (en_banda or not pagina or not bandas) or en_banda and tr["h"] <= 2 * (h_sub or 1))):
            sub.append(tr)
            continue
        # 2 placa: vive dentro de un plano placa (no entra antes: un cartel que cruza hacia la placa sigue siendo cartel)
        pl = next((p for p in placas if tr["t0"] >= p["t0"] - tol_ins and tr["t1"] <= p["t1"] + tol_ins), None)
        if pl is not None:
            plc.append(_salida(tr, "placa", plano_t=(pl["t0"], pl["t1"])))
            continue
        # 3 insert / pip: la caja del texto está en la del elemento y vive dentro de su vida
        el = next((e for e in parciales if _dentro(caja, e["caja"]) and tr["t0"] >= e["t0"] - tol_ins and tr["t1"] <= e["t1"] + tol_ins), None)
        if el is not None:
            ins.append(_salida(tr, "insert", plano_t=(el["t0"], el["t1"])))
            continue
        # 3b segunda línea del subtítulo: misma banda y letra, al mismo tiempo que un subtítulo y pegada a él (el OCR la separó)
        if hay_voz and fam and en_banda and any(_solapa_frac(tr, s) >= 0.5 and abs(tr["y"] - s["y"]) <= 2.5 * max(tr["h"], s["h"])
                                                  for s in sub):
            sub.append(tr)
            continue
        resto.append((tr, fam))
    # 4 texto de la imagen por geometría. FUERTE (vale siempre): reaparece en otro lugar/tamaño, se mueve, página, diminuta.
    # DÉBIL (sólo si NO es texto de edición legible = contraste >= LEGIBLE_CON y letra >= 0,02): poco contraste y chico, vive en un
    # solo plano sin contraste de edición siendo chico o descentrado, logo de esquina, intermitente, marca de agua. Un débil sobre
    # texto legible NO lo descarta: queda cartel `dudoso` (recall primero).
    for tr, fam in resto:
        tr["_img"] = _motivo_imagen(tr, planos, paso, dur)
    for tr, fam in resto:           # parte del MISMO objeto que un texto de la imagen (caja del producto: marca + bajada + «12 piezas»)
        if tr["_img"] is None and tr["con"] < LEGIBLE_CON:
            o = next((x for x, _ in resto if x is not tr and x["_img"] and x["_img"][0] == "fuerte" and _solapa_frac(tr, x) >= 0.5
                      and _dist(tr, x) <= 0.3), None)
            if o is not None:
                tr["_img"] = ("debil", f"parte del mismo objeto que «{o['texto'][:20]}» (sin contraste de edición)")
    for tr, fam in resto:
        motivo, dudas = None, []
        legible = tr["con"] >= LEGIBLE_CON and tr["h"] >= 0.02
        if tr["_img"]:
            fuerza, motivo = tr["_img"]
            if fuerza == "fuerte" or not legible:
                img.append(_salida(tr, "imagen", motivo=motivo))
                continue
            dudas.append(f"¿texto de la imagen? {motivo}")
        # 5 cartel (lo que queda). Las dudas no lo descartan: se marcan.
        if tr["dur"] < MIN_CARTEL_S:
            if tr["n"] >= 2:
                dudas.append(f"dura {tr['dur']:.2f} s (< {MIN_CARTEL_S})")
            else:
                est = _sondear(tr, ocr_fn) if ocr_fn else None
                if est is not None and est < MIN_CARTEL_S - 0.15:
                    img.append(_salida(tr, "imagen", motivo=f"destello: visto {est:.2f} s (< {MIN_CARTEL_S} s, sondeo a 8 fps)"))
                    continue
                if est is None:
                    dudas.append(f"visto en 1 cuadro del barrido ({paso:.2f} s): sin sondeo, la duración no se sabe")
                else:
                    tr["t0"], tr["t1"] = tr["_t_sondeo"]
        if hay_voz and tr["voz"] >= MIN_VOZ:
            dudas.append(f"repite la voz ({tr['voz']:.0%}) con otra letra o lugar (h {tr['h']:.3f} vs subtítulo {h_sub or 0:.3f})")
        elif hay_voz and fam and not tr["hay_palabras"]:
            dudas.append("letra del subtítulo y Whisper sin palabras alrededor (¿subtítulo de una voz no transcripta?)")
        elif hay_voz and fam and tr["voz"] >= 0.4:
            dudas.append(f"letra del subtítulo y la voz dice {tr['voz']:.0%} (¿OCR malo?)")
        if gemma_overlays and dudas and any(_solapa(tr, g) for g in gemma_overlays):
            dudas = []          # Gemma confirma que flota (desempata hacia cartel; nunca descarta)
        o = _salida(tr, "cartel")
        o["tipo"] = _tipo(tr)
        if dudas:
            o["dudoso"] = True
            o["_dudas"] = dudas
        overlays.append(o)
    overlays = _unir_simultaneos(overlays)
    lx = lexico_de(transcript_words)        # texto literal separado (RapidOCR pega palabras); sólo espacios, nunca letras
    for o in overlays + ins + plc + img:
        sep = separar_literal(o.get("texto") or "", lx)
        if sep and sep != o.get("texto"):
            o["_texto_ocr"], o["texto"] = o["texto"], sep
    subt = _subtitulo(sub, hay_voz, elementos_eventos, paso)
    return {"subtitulo": subt, "overlays": overlays, "texto_insert": ins, "texto_placa": plc, "texto_imagen": img,
            "_voz": {"hay": hay_voz, "palabras_distintas": n_pal, "min": MIN_PALABRAS_VOZ},
            "_paso_ocr": round(paso, 3),
            "_tracks": [{k: tr.get(k) for k in ("t0", "t1", "texto", "caja", "h", "voz", "mov", "presencia", "n_cuadro", "n")}
                        for tr in trs],
            "_sub_tracks": [_salida(t, "subtitulo") for t in sub]}


def _solapa(a, b):
    return min(a["t1"], b["t1"]) - max(a["t0"], b["t0"]) > 0


def _salida(tr, clase, plano_t=None, motivo=None):
    o = {"t0": round(tr["t0"], 2), "t1": round(tr["t1"], 2), "texto": tr["texto"], "caja": tr["caja"], "clase": clase,
         "h_letra": round(tr["h"], 4), "contraste": tr["con"], "_voz": tr.get("voz"), "_n_obs": tr["n"],
         "fuente": "clasificar_texto"}
    if plano_t:
        o["_plano"] = [round(plano_t[0], 2), round(plano_t[1], 2)]
    if motivo:
        o["_motivo"] = motivo
    o["_track"] = tr          # se quita al serializar (`limpiar`)
    return o


def _iou(a, b):
    ix = max(0.0, min(a[2], b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[3], b[3]) - max(a[1], b[1]))
    u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - ix * iy
    return ix * iy / u if u > 0 else 0.0


def _unir_simultaneos(ovs):
    """Líneas apiladas de UN cartel que el OCR separó en dos bloques (distinto alto de letra: título + bajada) -> un cartel."""
    ovs = sorted(ovs, key=lambda o: (-(o["t1"] - o["t0"]), o["t0"]))
    out = []
    for o in ovs:          # el MISMO cartel leído dos veces (variante del OCR en el mismo lugar y al mismo tiempo): se absorbe
        dup = next((p for p in out if _solapa_frac(o, p) >= 0.5 and _iou(o["caja"], p["caja"]) >= 0.5), None)
        if dup is None:
            out.append(o)
    ovs = sorted(out, key=lambda o: (o["t0"], o["caja"][1]))
    out = []
    for o in ovs:
        par = next((p for p in out if abs(p["t0"] - o["t0"]) <= 0.35 and abs(p["t1"] - o["t1"]) <= 0.35
                    and min(p["caja"][2], o["caja"][2]) - max(p["caja"][0], o["caja"][0]) > 0
                    and -0.01 <= o["caja"][1] - p["caja"][3] <= 0.06), None)
        if par is None:
            out.append(o)
            continue
        par["texto"] = f"{par['texto']} / {o['texto']}"
        par["caja"] = [round(min(par["caja"][0], o["caja"][0]), 3), par["caja"][1], round(max(par["caja"][2], o["caja"][2]), 3),
                       o["caja"][3]]
        par.setdefault("_partes", []).append(o.pop("_track", None))
        if o.get("dudoso") and not par.get("dudoso"):
            pass
        elif not o.get("dudoso"):
            par.pop("dudoso", None)
            par.pop("_dudas", None)
        if o["tipo"] == "globo":
            par["tipo"] = "globo"
    return out


def _subtitulo(sub, hay_voz, ev, paso):
    """Posición/tramos del subtítulo desde los textos que transcriben la voz; y_centro / altura_fija de `eventos_video` cuando los
    trae (medidos sobre más cuadros: 6/6 y 7/7 en R68) y no contradicen a la voz."""
    es = (ev or {}).get("subtitulo") or {}
    if not hay_voz or len(sub) < 2:
        return {"hay": False, "estilo": None, "color_caja": None, "mayusculas": None, "karaoke": None, "y_centro": None,
                "altura_fija": None, "fuente_pos": "clasificar_texto",
                "_motivo": "sin voz real: todo texto quemado es cartel" if not hay_voz else "ningún texto transcribe la voz"}
    pesos = [max(1, int(round((t["t1"] - t["t0"]) / paso))) for t in sub]
    ys = np.repeat([t["y"] for t in sub], pesos)
    hs = np.repeat([t["h"] for t in sub], pesos)
    y_med = float(np.median(ys))
    fija = float(np.mean(np.abs(ys - y_med) <= tev.FIJA_TOL)) >= 0.9
    tramos = []
    for t in sorted(sub, key=lambda t: t["t0"]):
        if tramos and abs(t["y"] - tramos[-1]["y"]) <= tev.FIJA_TOL and t["t0"] - tramos[-1]["t1"] <= 3.0:
            tramos[-1]["t1"] = round(t["t1"], 2)
        else:
            tramos.append({"t0": round(t["t0"], 2), "t1": round(t["t1"], 2), "y": round(t["y"], 3)})
    letras = [c for t in sub for c in t["texto"] if c.isalpha()]
    mayus = sum(c.isupper() for c in letras) / max(1, len(letras)) >= 0.8
    usar_ev = bool(es.get("hay") and es.get("y_centro") is not None)    # eventos_video: 6/6 y 7/7 en R68 (más cuadros, banda medida)
    return {"hay": True, "estilo": None, "color_caja": None, "mayusculas": mayus, "karaoke": None,
            "y_centro": es["y_centro"] if usar_ev else round(y_med, 3),
            "altura_fija": es.get("altura_fija") if usar_ev and es.get("altura_fija") is not None else fija,
            "h_letra": round(float(np.median(hs)), 4), "n_obs": int(sum(t["n"] for t in sub)), "tramos": tramos,
            "fuente_pos": "eventos_video" if usar_ev else "clasificar_texto",
            "_y_voz": round(y_med, 3), "_fija_voz": fija, "_n_textos": len(sub)}


# ------------------------------------------------------------------------------------------------ estilo (banco_a_04_estilo)
_LOCK_ESTILO = threading.Lock()


def medir_estilos(video, res, max_sub=60):
    """Estilo del subtítulo y de cada cartel con `banco_a_04_estilo.estilo_de_lineas` (las MISMAS medidas y el mismo mapa: caja,
    color, contorno, karaoke, mayúsculas) sobre los tracks de esta clasificación. UNA pasada por el video y sólo FRANJAS
    horizontales recortadas (no cuadros enteros: 70 cuadros 1080p eran ~420 MB en una máquina compartida)."""
    import banco_a_04_estilo as E
    import eventos_video as EV
    grupos = []
    if res["subtitulo"].get("hay"):
        st = [o["_track"] for o in res["_sub_tracks"] if o.get("_track")]
        if len(st) > max_sub:
            st = [st[i] for i in np.linspace(0, len(st) - 1, max_sub).astype(int)]
        grupos.append(("sub", None, st))
    for o in res["overlays"]:
        trs = [o.get("_track")] + [p for p in o.get("_partes") or [] if p]
        grupos.append(("ov", o, [t for t in trs if t]))
    prep, need = [], {}
    for gi, (k, o, trs) in enumerate(grupos):
        if not trs:
            prep.append(None)
            continue
        ya = max(0.0, min(t["y0"] for t in trs) - 0.03)
        yb = min(1.0, max(t["y1"] for t in trs) + 0.03)
        f = 1.0 / max(yb - ya, 1e-3)
        tt = []
        for t in trs:
            c = dict(t)
            c["y0"], c["y1"], c["h"] = (t["y0"] - ya) * f, (t["y1"] - ya) * f, t["h"] * f
            c["ys_t"] = [(tm, (y - ya) * f) for tm, y in t["ys_t"]]
            tt.append(c)
        obs = E.muestras_de(tt)
        prep.append((ya, yb, tt))
        for tm, _, _ in obs:
            need.setdefault(round(tm, 3), []).append(gi)
    crops = [dict() for _ in grupos]
    for tm, fr in EV.iter_cuadros(video, sorted(need)):
        H = fr.shape[0]
        for gi in need.get(round(tm, 3), []):
            ya, yb, _ = prep[gi]
            crops[gi][round(tm, 3)] = fr[int(ya * H):max(int(ya * H) + 8, int(yb * H))].copy()
    out = []
    for gi, (k, o, trs) in enumerate(grupos):
        if prep[gi] is None:
            out.append(None)
            continue
        tt = prep[gi][2]
        with _LOCK_ESTILO:
            viejo = (E.elegir_carteles, E.leer_cuadros)
            try:
                E.elegir_carteles = lambda lineas, dur, _tt=tt, _k=k: (_tt, "subtitulo_voz" if _k == "sub" else "cartel")
                E.leer_cuadros = lambda v, ts, _c=crops[gi]: _c
                est = E.estilo_de_lineas([], video)
            finally:
                E.elegir_carteles, E.leer_cuadros = viejo
        out.append(est)
        if k == "sub":
            for c in ("estilo", "color_caja", "karaoke", "mayusculas"):
                if est.get(c) is not None:
                    res["subtitulo"][c] = est[c]
            res["subtitulo"]["_estilo_medidas"] = {kk: est.get(kk) for kk in ("origen", "n_muestras", "medidas")}
        else:
            o["estilo"] = {"estilo": est.get("estilo"), "color_caja": est.get("color_caja"), "mayusculas": est.get("mayusculas"),
                           "karaoke": est.get("karaoke"), "contorno": (est.get("medidas") or {}).get("contorno_cerca_oscuro"),
                           "color_anillo": (est.get("medidas") or {}).get("color_anillo"),
                           "posicion": {"x_centro": round((o["caja"][0] + o["caja"][2]) / 2, 3),
                                        "y_centro": round((o["caja"][1] + o["caja"][3]) / 2, 3)}}
    return res


# ------------------------------------------------------------------------------------------------ salida al esquema
def limpiar(res):
    """Copia serializable (sin los tracks internos)."""
    def sin(o):
        return {k: v for k, v in o.items() if k not in ("_track", "_partes")}
    r = dict(res)
    for k in ("overlays", "texto_insert", "texto_placa", "texto_imagen", "_sub_tracks"):
        r[k] = [sin(o) for o in res.get(k) or []]
    return r


def aplicar(doc, texto, formas_previas=None):
    """Escribe en `doc` (esquema de la verdad): overlays = carteles de este módulo + las formas sin texto (flecha / círculo) que
    ya traía `formas_previas` (Gemma) · subtitulo = el de este módulo · planos[].texto_insert / texto_placa por tiempo."""
    ovs = []
    for o in texto.get("overlays") or []:
        ovs.append({k: v for k, v in o.items() if k not in ("clase", "_track", "_partes")})
    for f in formas_previas or []:
        if f.get("tipo") in ("flecha", "circulo") and not f.get("texto"):
            ovs.append(f)
    doc["overlays"] = sorted(ovs, key=lambda o: o["t0"])
    sub = dict(texto.get("subtitulo") or {})
    doc["subtitulo"] = sub
    for clave, lst in (("texto_insert", texto.get("texto_insert")), ("texto_placa", texto.get("texto_placa"))):
        for p in doc.get("planos") or []:
            p.pop(clave, None)
        for o in lst or []:
            a, b = o.get("_plano") or (o["t0"], o["t1"])
            mejor = max(doc.get("planos") or [], key=lambda p: min(p["t1"], o["t1"]) - max(p["t0"], o["t0"]), default=None)
            if mejor is None:
                continue
            mejor.setdefault(clave, []).append({"texto": o["texto"], "t0": o["t0"], "t1": o["t1"], "caja": o["caja"]})
    doc.setdefault("_meta", {})["texto"] = {"fuente": "clasificar_texto", "voz": texto.get("_voz"),
                                            "n_carteles": len(texto.get("overlays") or []),
                                            "n_dudosos": sum(1 for o in texto.get("overlays") or [] if o.get("dudoso")),
                                            "n_imagen": len(texto.get("texto_imagen") or [])}
    return doc


# ------------------------------------------------------------------------------------------------ OCR denso con caché
def ocr_denso(video, dur, cache, fps=2.0, previas=(), log=None):
    """Líneas de OCR a `fps` (2: todo texto >= 0,8 s cae en >= 1 cuadro). Reusa `cache` o una caché previa del MISMO video
    (`previas`, p. ej. `_work/_paso-A/_ocr/<ref>.json` del modo Gemini: mismo formato) si dura lo mismo (+-1 s) y es más nueva
    que el video. Si no, OCR con `eventos_video.ocr_cuadros` (GPU sólo dentro de `gpu_lock` y si está libre; si no, CPU)."""
    vm = Path(video).stat().st_mtime
    for c in [cache, *previas]:
        if c and Path(c).exists() and Path(c).stat().st_mtime >= vm:
            try:
                d = json.loads(Path(c).read_text(encoding="utf-8"))
                if abs(float(d.get("dur", dur)) - dur) <= 1.0 and d.get("lineas") is not None:
                    return d["lineas"], str(c)
            except Exception:  # noqa: BLE001
                pass
    import eventos_video as EV
    t = time.time()
    ts = [round(i / fps, 3) for i in range(int(dur * fps))]
    lin = EV.ocr_cuadros(EV.iter_cuadros(video, ts))
    Path(cache).parent.mkdir(parents=True, exist_ok=True)
    Path(cache).write_text(json.dumps({"lineas": lin, "dur": dur, "fps": fps, "seg": round(time.time() - t, 1)}, ensure_ascii=False),
                           encoding="utf-8")
    if log:
        log(f"[texto {Path(video).stem}] OCR denso {len(ts)} cuadros en {time.time() - t:.0f} s")
    return lin, None


# ------------------------------------------------------------------------------------------------ CLI de medición
def _cargar(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tanda")
    ap.add_argument("--solo")
    ap.add_argument("--ocr-dir")
    ap.add_argument("--sistema")
    ap.add_argument("--out")
    ap.add_argument("--sin-estilo", action="store_true")
    ap.add_argument("--sin-sondeo", action="store_true", help="no sondea a 8 fps los textos vistos en un solo cuadro (quedan dudosos)")
    ap.add_argument("--todo", action="store_true", help="imprime también subtítulos e imagen")
    a = ap.parse_args(argv)
    refs = Path(a.tanda) / "_referencias"
    an = refs / "_analisis"
    sis_dir = Path(a.sistema) if a.sistema else an
    for v in sorted(refs.glob("*.mp4")):
        r = v.stem
        if a.solo and r not in a.solo.split(","):
            continue
        ps = sis_dir / f"{r}.json"
        if not ps.exists():
            print(f"{r}: sin sistema ({ps})")
            continue
        doc = _cargar(ps)
        pe = an / "_work_sin_gemini" / r / "eventos.json"
        ev = _cargar(pe) if pe.exists() else (doc.get("eventos") or {})
        tr = refs / "edit" / "transcripts" / f"{r}.json"
        words = _cargar(tr).get("words", []) if tr.exists() else []
        cands = ([Path(a.ocr_dir) / f"{r}.json"] if a.ocr_dir else []) + [an / "_work_sin_gemini" / r / "ocr_denso.json",
                                                                         an / "_work" / "_paso-A" / "_ocr" / f"{r}.json"]
        lin = None
        for c in cands:
            if c.exists():
                lin = _cargar(c)["lineas"]
                break
        if lin is None:
            print(f"{r}: sin OCR denso en caché ({', '.join(str(c) for c in cands)})")
            continue
        t = time.time()
        ocr_fn = None
        if not a.sin_sondeo:
            import eventos_video as EV
            ocr_fn = lambda ts, _v=v: EV.ocr_cuadros(EV.iter_cuadros(_v, ts))  # noqa: E731
        res = clasificar(lin, words, ev, doc.get("planos"), doc.get("dur_s"), ocr_fn=ocr_fn)
        if not a.sin_estilo:
            medir_estilos(v, res)
        s = res["subtitulo"]
        print(f"== {r}: voz={res['_voz']} · sub hay={s.get('hay')} estilo={s.get('estilo')} y={s.get('y_centro')} fija={s.get('altura_fija')} "
              f"({s.get('_n_textos')} textos) · carteles {len(res['overlays'])} · insert {len(res['texto_insert'])} · placa "
              f"{len(res['texto_placa'])} · imagen {len(res['texto_imagen'])} · {time.time() - t:.1f} s")
        for o in res["overlays"]:
            tk = o.get("_track") or {}
            print(f"   CARTEL {o['t0']:7.2f}-{o['t1']:7.2f} {o['tipo']:6s} voz={o['_voz']} h={o['h_letra']} con={o['contraste']:.0f} "
                  f"mov={tk.get('mov')} pres={tk.get('presencia')} ncu={tk.get('n_cuadro')} {o['caja']} «{o['texto'][:50]}»"
                  + (f" DUDOSO {o['_dudas']}" if o.get("dudoso") else "") + (f" {o['estilo']['estilo']}" if o.get("estilo") else ""))
        for k in (("texto_insert", "texto_placa", "texto_imagen", "_sub_tracks") if a.todo else ("texto_insert",)):
            for o in res[k]:
                print(f"   {k[:12]:12s} {o['t0']:7.2f}-{o['t1']:7.2f} voz={o['_voz']} h={o['h_letra']} «{o['texto'][:40]}» {o.get('_motivo') or ''}")
        if a.out:
            out = Path(a.out)
            out.mkdir(parents=True, exist_ok=True)
            d2 = aplicar(json.loads(json.dumps(doc)), limpiar(res), [o for o in doc.get("overlays") or []])
            (out / f"{r}.json").write_text(json.dumps(d2, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
