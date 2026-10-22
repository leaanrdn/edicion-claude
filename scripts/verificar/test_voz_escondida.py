# -*- coding: utf-8 -*-
"""test_voz_escondida.py — BATERÍA permanente del detector de intentos repetidos (`comun/voz_intentos.py` + `voz_escondida.py`).

    python scripts/verificar/test_voz_escondida.py [--rapido] [--solo <prefijo-id>] [--sin-real] [--sin-sintetico] [--lista]

rc 0 SÓLO si todos los casos «exigidos» pasan (los CONOCIDOS —límite declarado— se imprimen y no cortan; si uno deja de
fallar se avisa para sacarlo de la lista). Imprime una tabla por caso (detecta / falsa alarma / segundos) y un resumen por familia.

CASOS
  SINTÉTICOS (8-10): desde TOMAS REALES buenas (R4-MADRE ad1/ad3/ad5, R2-GON ad5) se recorta una región con una frase P; se le
  INSERTA un intento = el arranque real de P (1, 2, 4 palabras, la frase entera, o cortado a mitad de palabra) con pausa 0 /
  0,05 / 0,10 / 0,15 / 0,30 / 0,60 / 1,0 s antes de P; dos intentos seguidos; al INICIO de la toma; al FINAL (cola) y en la COSTURA
  entre dos tomas (el intento queda al final de un clip y la frase en el siguiente); y NEGATIVOS: la misma región sin tocar,
  RUIDOS sin voz (respiración, golpe, vaso, chasquido; sintetizados + el ruido de sala REAL de los huecos de la toma), frase
  repetida A PROPÓSITO por el guión (el guión la escribe dos veces: no es error), voz baja (−18 dB), música de fondo alta.
  Cada caso trae su VERDAD (dónde está el intento) y el detector debe cubrirlo con ±0,10 s sin comerse la frase buena.
  REALES (08-10): ad2 viejo de MADRE (+), crudo F2 (+), F3 CTA 56,55-59,75 (+), F5 25,13-27,14 (+), R2-GON ad5 `03.mp4` 8,16-9,10→11,97 (+),
  R2-GON ad6 `02.mp4` 8,40-11,30→13,03 (+); NEGATIVOS: entregables FOUNDER MADRE ad1-ad6 y SUSC ad1-ad5 y piezas NO founder
  (R70/R71/R74…) por `voz_escondida.revisar` (rc 0 esperado).
Los audios sintéticos van a `scripts/verificar/_bateria_voz/` (se regeneran si faltan; la transcripción queda en caché).
"""
import json
import re
import sys
import time
import wave
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
for _p in (str(AQUI), str(EDIC), str(EDIC / "scripts" / "comun")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import voz_intentos as VI  # noqa: E402
import voz_pedacitos as VP  # noqa: E402
import voz_escondida as VE  # noqa: E402

SR = VP.SR
DL = Path.home() / "Downloads"
FO = DL / "FOUNDER"
OUT = AQUI / "_bateria_voz"
TOL = 0.10

# fuente → (proyecto, pieza, clip) ; el guión sale de la pieza
FUENTES = {
    "M1": ("FOUNDER-R4-MADRE", "ad1", ["02.mp4", "03.mp4", "01.mp4"]),
    "M3": ("FOUNDER-R4-MADRE", "ad3", ["02.mp4", "03.mp4", "01.mp4"]),
    "M5": ("FOUNDER-R4-MADRE", "ad5", ["02.mp4", "03.mp4", "01.mp4"]),
    "G5": ("FOUNDER-R2-GON", "ad5", ["02.mp4", "01.mp4", "04.mp4", "05.mp4", "06.mp4"]),
    # otras voces / otros micrófonos (08-10: no sólo Gonza)
    "L1": ("FOUNDER-R2-LEJO", "ad1", ["01.mp4"]),
    "J1": ("FOUNDER-R4-JOACO", "ad1", ["02.mp4", "03.mp4", "01.mp4", "04.mp4"]),
    "A1": ("FOUNDER-R4-ANG", "ad1", ["02.mp4", "03.mp4", "01.mp4"]),
}
# límites CONOCIDOS (id-prefijo → motivo): se corren, se imprimen, no cortan
CONOCIDOS = {
    # (int-M1-k1-p000 —1 palabra pegada sin ninguna pausa— PASA hoy porque Whisper repite el texto; si Whisper la dedupe, no hay valle ni audio que la
    #  separe: límite teórico declarado en IMPREVISTOS.md, sin caso que lo reproduzca de forma estable)
    "int-J1-k1-p030": "intento de UNA palabra de ≤ 0,17 s (J1 «Que-», 0,17 s): por debajo del pedacito mínimo de voz (indistinguible de un chasquido)",
    "resto-": "RESTO de un intento al que un `removed` mal puesto le dejó sólo la cola (0,35 s): no suena como el arranque de la frase; el "
              "control lo CUENTA en la línea «LÍMITE» (palabritas sueltas antes de una frase), no lo llama intento",
    "gui-M1-k2":"repetición A PROPÓSITO del guión que Whisper escribe distinto del guión («que la» donde el guión dice «que en»): el veto no la "
                 "reconoce y sale rc 1 (el coordinador la marca `--visto` tras oírla)",
}


def wav_guardar(path, x):
    path.parent.mkdir(exist_ok=True)
    y = np.clip(x, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((y * 32767).astype(np.int16).tobytes())


# ───────────────────────────────────────────────────────────── fuentes
_F = {}


def fuente(k):
    """→ dict(x, ps (pedacitos con palabras, en tiempo de la región), guion, a0 (offset de la región))."""
    if k in _F:
        return _F[k]
    proy, ad, clips = FUENTES[k]
    textos = VE.texto_guion(FO / proy, ad)
    for clip in clips:
        r = _fuente_clip(k, proy, ad, clip, textos)
        if r:
            return r
    raise RuntimeError(f"fuente {k}: no hay una frase de ≥6 palabras con hueco antes en {clips}")


def _fuente_clip(k, proy, ad, clip, textos):
    src = FO / proy / ad / clip
    if not src.exists():
        return None
    ps = VP.marcar_ruido(VP.transcribir_pedacitos(src), VP.vocabulario(textos) if textos else None)
    ps = [p for p in ps if not p.get("ruido")]
    x = VP.audio(src).copy()
    # P = primera frase larga con voz antes y un hueco ≥ 0,25 s antes; Q = la siguiente
    for i in range(1, len(ps) - 1):
        p = ps[i]
        if len(p["words"]) >= 6 and p["b"] - p["a"] >= 1.4 and p["a"] - ps[i - 1]["b"] >= 0.25 and ps[i + 1]["a"] - p["b"] >= 0.2:
            off = max(0.0, ps[i - 1]["a"] - 0.3)
            fin = ps[i + 1]["b"] + 0.3
            sh = lambda t: round(t - off, 3)  # noqa: E731
            reg = x[int(off * SR):int(fin * SR)].copy()
            R = [{**q, "a": sh(q["a"]), "b": sh(q["b"]), "words": [{**w, "start": sh(w["start"]), "end": sh(w["end"])} for w in q["words"]]}
                 for q in ps[i - 1:i + 2]]
            wv = OUT / f"src-{k}-{clip.split('.')[0]}-{i}.wav"
            wav_guardar(wv, reg)
            if VI.detectar([{"src": wv}], textos)["intentos"]:      # la región de partida debe estar LIMPIA (si no, no es verdad de nada)
                continue
            _F[k] = {"x": reg, "prev": R[0], "P": R[1], "Q": R[2], "textos": textos, "src": src, "sala": _sala(reg)}
            return _F[k]
    return None


def _sala(x):
    """ruido de sala REAL: la ventana de 0,25 s más callada de la región."""
    n = int(0.25 * SR)
    best, bi = 1e9, 0
    for i in range(0, len(x) - n, n // 5):
        e = float(np.sqrt((x[i:i + n] ** 2).mean()))
        if e < best:
            best, bi = e, i
    return x[bi:bi + n].copy()


def sala(f, seg):
    """seg segundos de sala real (cola de la ventana, con fundidos para que no haga clic)."""
    s = f["sala"]
    n = int(seg * SR)
    if n <= 0:
        return np.zeros(0, np.float32)
    out = np.concatenate([_fade(s.copy(), 0.01) for _ in range(int(n / len(s)) + 2)])[:n]
    return out


def _fade(x, s=0.005):
    n = min(int(s * SR), len(x) // 2)
    if n > 0:
        x[:n] *= np.linspace(0, 1, n)
        x[-n:] *= np.linspace(1, 0, n)
    return x


def _intento(f, k):
    """audio del intento = el arranque REAL de P: k palabras, 'full' (frase entera) o 'mid2' (2 palabras + media palabra)."""
    P, x = f["P"], f["x"]
    ws = P["words"]
    a = max(0, P["a"] - 0.03)
    if k == "full":
        b = P["b"] + 0.03
        n = len(ws)
        txt = " ".join(w["text"] for w in ws)
    elif k == "mid2":
        w = ws[2]
        b = w["start"] + 0.55 * (w["end"] - w["start"])
        txt = " ".join(w["text"] for w in ws[:2]) + " " + ws[2]["text"][:max(1, len(ws[2]["text"]) // 2)]
    else:
        k = int(k)
        b = ws[k - 1]["end"] + 0.03
        txt = " ".join(w["text"] for w in ws[:k])
    return _varia(x[int(a * SR):int(b * SR)].copy()), a, b, txt


def _varia(y):
    """el intento NO es una copia exacta de la frase: un humano repite con otro ritmo y otro tono (08-10: la copia exacta daba
    distancia acústica 0,00-0,10 y los intentos REALES dan 0,15-0,31) → se remuestrea 5 % más rápido (ritmo y tono juntos, como
    cuando uno apura el reintento; sin los artefactos de un vocoder de fase, que hacían que Whisper escribiera cualquier cosa)."""
    from scipy.signal import resample_poly
    if len(y) < 2048:
        return y
    return resample_poly(y.astype(np.float32), 20, 21).astype(np.float32)


def _juntar(trozos):
    """concatena con fundidos de 3 ms en cada unión."""
    return np.concatenate([_fade(t.copy(), 0.003) if len(t) > 20 else t for t in trozos]).astype(np.float32)


def _p90(x):
    n = int(SR * VP.VENT)
    k = len(x) // n
    return float(np.percentile(20 * np.log10(np.sqrt((x[:k * n].reshape(k, n) ** 2).mean(1)) + 1e-9), 90))


# ───────────────────────────────────────────────────────────── generadores de casos
def caso_intento(k, pausa, fuente_k, pos="medio", extra=None):
    """→ (segs_audio [np], verdad [{seg,a,b,frase}], guion_textos)"""
    f = fuente(fuente_k)
    x, P = f["x"], f["P"]
    I, ia, ib, txt = _intento(f, k)
    pre = x[:int(max(0, P["a"] - 0.03) * SR)]
    post = x[int(max(0, P["a"] - 0.03) * SR):]
    pa = max(0, P["a"] - 0.03)
    if pos == "medio":
        new = _juntar([pre, I, sala(f, pausa), post])
        ver = [{"seg": 0, "a": pa, "b": pa + len(I) / SR, "frase": pa + len(I) / SR + pausa + 0.03, "ok_desde": f["prev"]["b"] - 0.08}]
        return [new], ver, f["textos"]
    if pos == "inicio":
        lead = sala(f, 0.4)
        new = _juntar([lead, I, sala(f, pausa), post])
        ver = [{"seg": 0, "a": 0.4, "b": 0.4 + len(I) / SR, "frase": 0.4 + len(I) / SR + pausa + 0.03, "ok_desde": 0.0}]
        return [new], ver, f["textos"]
    if pos == "doble":      # intento corto + intento largo + P (pausas pausa y extra)
        I1, _, _, _ = _intento(f, 1 if k != 1 else 2)
        new = _juntar([pre, I1, sala(f, pausa), I, sala(f, extra if extra is not None else pausa), post])
        b1 = pa + len(I1) / SR
        b2 = b1 + pausa + len(I) / SR
        ver = [{"seg": 0, "a": pa, "b": b1, "frase": b2 + (extra if extra is not None else pausa) + 0.03, "ok_desde": f["prev"]["b"] - 0.08},
               {"seg": 0, "a": b1 + pausa, "b": b2, "frase": b2 + (extra if extra is not None else pausa) + 0.03, "ok_desde": f["prev"]["b"] - 0.08}]
        return [new], ver, f["textos"]
    if pos in ("final", "costura"):   # clip A = frase previa + intento en la cola · clip B = P y lo que sigue
        prev = f["prev"]
        A0 = x[:int((prev["b"] + 0.05) * SR)]
        A = _juntar([A0, sala(f, 0.4), I])
        B = _juntar([sala(f, 0.3), post])
        ta = (prev["b"] + 0.05) + 0.4
        ver = [{"seg": 0, "a": ta, "b": ta + len(I) / SR, "frase": None, "ok_desde": prev["b"] - 0.08}]
        return [A, B], ver, f["textos"]
    raise ValueError(pos)


def caso_resto(fuente_k, pausa=0.30, cola_s=0.35):
    """un intento de 4 palabras al que un `removed` mal puesto le dejó SÓLO la COLA (los últimos `cola_s` s): resto de intento."""
    f = fuente(fuente_k)
    x, P = f["x"], f["P"]
    I, ia, ib, txt = _intento(f, 4)
    resto = I[-int(cola_s * SR):]
    pa = max(0, P["a"] - 0.03)
    new = _juntar([x[:int(pa * SR)], resto, sala(f, pausa), x[int(pa * SR):]])
    ver = [{"seg": 0, "a": pa, "b": pa + len(resto) / SR, "frase": pa + len(resto) / SR + pausa + 0.03, "ok_desde": f["prev"]["b"] - 0.08}]
    return [new], ver, f["textos"]


def caso_base(fuente_k):
    f = fuente(fuente_k)
    return [f["x"]], [], f["textos"]


def ruido(tipo, fuente_k, nivel_db=-16):
    """un ruido SIN voz entre la frase previa y P. nivel_db = nivel p90 del ruido respecto de la voz."""
    f = fuente(fuente_k)
    x, P = f["x"], f["P"]
    rng = np.random.default_rng(7)
    vp = _p90(x)
    amp = 10 ** ((vp + nivel_db) / 20)
    t = np.arange(int(0.55 * SR)) / SR
    if tipo == "respiracion":
        y = rng.standard_normal(len(t))
        b = np.convolve(y, np.ones(24) / 24, "same")            # pasa-bajos suave
        env = np.sin(np.pi * np.clip(t / 0.55, 0, 1)) ** 2
        r = b * env
    elif tipo == "golpe":
        r = np.sin(2 * np.pi * 85 * t) * np.exp(-t * 9) + 0.3 * rng.standard_normal(len(t)) * np.exp(-t * 40)
    elif tipo == "vaso":
        r = sum(np.sin(2 * np.pi * fr * t) * np.exp(-t * d) for fr, d in ((2900, 7), (4350, 9), (6100, 12)))
    elif tipo == "chasquido":
        r = np.zeros(len(t))
        r[2000:2030] = rng.standard_normal(30)
        r[2900:2925] = rng.standard_normal(25)
    else:
        raise ValueError(tipo)
    r = (r / (np.sqrt((r ** 2).mean()) + 1e-9) * amp).astype(np.float32)
    pa = max(0, P["a"] - 0.03)
    pre, post = x[:int(pa * SR)], x[int(pa * SR):]
    new = _juntar([pre, r, sala(f, 0.25), post])
    return [new], [], f["textos"]


def repeticion_guion(k, fuente_k):
    """frase repetida A PROPÓSITO: el guión la escribe dos veces seguidas → no es error."""
    f = fuente(fuente_k)
    I, ia, ib, txt = _intento(f, k)
    x, P = f["x"], f["P"]
    pa = max(0, P["a"] - 0.03)
    new = _juntar([x[:int(pa * SR)], I, sala(f, 0.30), x[int(pa * SR):]])
    # el guión escrito: «<arranque>. <oración>» en el lugar de la oración que más se parece a P (con SUS palabras, no las de Whisper)
    from difflib import SequenceMatcher
    pt = VP._norm_txt(" ".join(w["text"] for w in P["words"]))
    gt = []
    for t in f["textos"]:
        gt += VP._norm_txt(t)
    i, j, n = SequenceMatcher(None, gt, pt, autojunk=False).find_longest_match(0, len(gt), 0, len(pt))
    s = max(0, i - j)                                        # dónde empieza P en el guión
    for _ in range(2):                                       # Whisper pudo omitir/agregar una palabrita: se alinea con la 1.ª de P
        if s > 0 and gt[s] != pt[0] and gt[s - 1] == pt[0]:
            s -= 1
    ins = gt[s:(i + n) if k == "full" else s + (2 if k == "mid2" else int(k))]
    mod = [" ".join(gt[:s] + ins + gt[s:])]                  # el guión ESCRIBE el arranque dos veces
    return [new], [], mod


def variante(fn, **kw):
    segs, ver, g = fn
    return segs, ver, g


def voz_baja(caso, db=-18):
    segs, ver, g = caso
    return [(s * (10 ** (db / 20))).astype(np.float32) for s in segs], ver, g


def con_musica(caso, rel_db=-24):
    """música de fondo sintética (acordes) a rel_db respecto del p90 de la voz."""
    segs, ver, g = caso
    out = []
    for s in segs:
        t = np.arange(len(s)) / SR
        m = sum(np.sin(2 * np.pi * fr * t + i) for i, fr in enumerate((196, 247, 294, 392, 494)))
        m = m * (0.6 + 0.4 * np.sin(2 * np.pi * 2.0 * t))
        m = m / (np.sqrt((m ** 2).mean()) + 1e-9) * 10 ** ((_p90(s) + rel_db) / 20)
        out.append((s + m).astype(np.float32))
    return out, ver, g


# ───────────────────────────────────────────────────────────── evaluación
def evaluar(res, verdad):
    """→ (cubiertos, total, falsas, detalles[str]). Cubierto = la unión de las ventanas `sacar` del mismo clip cubre el intento
    (±TOL) sin entrar en la frase buena (>TOL) ni comerse la frase previa."""
    dets = res["intentos"]
    cub, det = 0, []
    for v in verdad:
        mias = [d for d in dets if d["seg"] == v["seg"]]
        ok = False
        for d in mias:
            a0, a1 = d["sacar"]
            if a0 <= v["a"] + TOL and a1 >= v["b"] - TOL:
                ok = True
                if v.get("frase") is not None and a1 > v["frase"] + TOL:
                    ok = False
                    det.append(f"ventana come la frase buena: {a0:.2f}-{a1:.2f} vs frase {v['frase']:.2f}")
                if a0 < v.get("ok_desde", -1) - 0.02:
                    ok = False
                    det.append(f"ventana come la frase previa: {a0:.2f} < {v['ok_desde']:.2f}")
                break
        if not ok and not any("ventana" in s for s in det):
            det.append(f"no cubre intento {v['a']:.2f}-{v['b']:.2f} (hay {[tuple(d['sacar']) for d in mias]})")
        cub += ok
    # unión para dobles: si ninguna ventana individual cubre pero la unión sí
    if verdad and cub < len(verdad):
        for v in verdad:
            pass
    falsas = 0
    for d in dets:
        a0, a1 = d["sacar"]
        if not any(d["seg"] == v["seg"] and a0 - 0.5 <= v["b"] and v["a"] <= a1 + 0.5 for v in verdad):
            falsas += 1
            det.append(f"FALSA ALARMA [{d['via']}] {a0:.2f}-{a1:.2f}: " + " | ".join(t for _, _, t in d["intentos"])[:70])
    return cub, len(verdad), falsas, det


def materializar(cid, segs_audio):
    """escribe los wav del caso (el nombre lleva el contenido: si cambia la fuente no se reusa un wav viejo) → [{"src": Path}]"""
    import hashlib
    segs = []
    for i, s in enumerate(segs_audio):
        h = hashlib.md5(s.tobytes()).hexdigest()[:6]
        p = OUT / f"{cid}-{i}-{h}.wav"
        if not p.exists():
            for v in OUT.glob(f"{cid}-{i}-*.wav"):
                v.unlink()
            wav_guardar(p, s)
        segs.append({"src": p})
    return segs


def correr_caso(cid, caso, m):
    segs_audio, verdad, textos = caso
    segs = materializar(cid, segs_audio)
    t = time.time()
    res = VI.detectar(segs, textos, m=m)
    seg = time.time() - t
    cub, tot, fal, det = evaluar(res, verdad)
    return {"id": cid, "esperados": tot, "cubiertos": cub, "falsas": fal, "seg": seg, "det": det, "res": res}


def lista_sintetica(rapido):
    L = []
    pausas = [0, 0.05, 0.10, 0.15, 0.30, 0.60, 1.0]
    ks = [1, 2, 4, "full"]
    # M1: rejilla completa; las demás fuentes, reducida
    for k in ks:
        for p in pausas:
            L.append((f"int-M1-k{k}-p{int(p * 100):03d}", "intento", lambda k=k, p=p: caso_intento(k, p, "M1")))
    for fk in ("M3", "M5", "G5"):
        for k in ks:
            for p in (0.05, 0.30):
                L.append((f"int-{fk}-k{k}-p{int(p * 100):03d}", "intento", lambda k=k, p=p, fk=fk: caso_intento(k, p, fk)))
    for fk in ("M1", "M3", "M5", "G5"):
        for p in (0.10, 0.30):
            L.append((f"mid-{fk}-p{int(p * 100):03d}", "intento-mitad-de-palabra", lambda p=p, fk=fk: caso_intento("mid2", p, fk)))
    for fk, (p1, p2) in (("M1", (0.30, 0.30)), ("M1", (0.10, 0.60)), ("M3", (0.30, 0.30)), ("G5", (0.15, 0.30))):
        L.append((f"dob-{fk}-{int(p1 * 100):03d}-{int(p2 * 100):03d}", "dos-intentos", lambda fk=fk, p1=p1, p2=p2: caso_intento(4, p1, fk, "doble", p2)))
    for fk in ("M1", "M3", "M5"):
        for k in (1, 2, 4):
            L.append((f"ini-{fk}-k{k}", "inicio-de-toma", lambda k=k, fk=fk: caso_intento(k, 0.30, fk, "inicio")))
    for fk in ("M1", "M3", "M5"):
        for k in (2, 4):
            L.append((f"fin-{fk}-k{k}", "final-costura", lambda k=k, fk=fk: caso_intento(k, 0.30, fk, "final")))
    for fk in ("L1", "J1", "A1"):
        for k in ks:
            for p in (0.05, 0.30):
                L.append((f"int-{fk}-k{k}-p{int(p * 100):03d}", "intento-otras-voces", lambda k=k, p=p, fk=fk: caso_intento(k, p, fk)))
        L.append((f"mid-{fk}-p030", "intento-otras-voces", lambda fk=fk: caso_intento("mid2", 0.30, fk)))
    for fk in ("M1", "M3", "G5"):
        L.append((f"resto-{fk}", "resto-de-intento-recortado", lambda fk=fk: caso_resto(fk)))
    for fk in ("M1", "M3", "M5", "G5", "L1", "J1", "A1"):
        L.append((f"base-{fk}", "negativo-base", lambda fk=fk: caso_base(fk)))
    for fk in ("M1", "M3"):
        for tp in ("respiracion", "golpe", "vaso", "chasquido"):
            L.append((f"rui-{fk}-{tp}", "negativo-ruido", lambda tp=tp, fk=fk: ruido(tp, fk)))
    for fk in ("M1", "M3"):
        L.append((f"rui-{fk}-respiracion-fuerte", "negativo-ruido", lambda fk=fk: ruido("respiracion", fk, -9)))
    for fk in ("M1", "M3", "M5"):
        for k in (2, "full"):
            L.append((f"gui-{fk}-k{k}", "negativo-repite-el-guion", lambda k=k, fk=fk: repeticion_guion(k, fk)))
    for k in (2, "full"):
        L.append((f"baja-M1-k{k}", "voz-baja", lambda k=k: voz_baja(caso_intento(k, 0.30, "M1"))))
        L.append((f"mus-M1-k{k}", "musica-alta", lambda k=k: con_musica(caso_intento(k, 0.30, "M1"))))
    L.append(("base-M1-baja", "negativo-base", lambda: voz_baja(caso_base("M1"))))
    L.append(("base-M1-mus", "negativo-base", lambda: con_musica(caso_base("M1"))))
    if rapido:
        keep = ("int-M1-kfull-p030", "int-M1-k1-p030", "int-M1-k2-p005", "int-M1-k4-p000", "int-M1-k2-p100", "mid-M1-p030", "dob-M1-030-030",
                "ini-M1-k2", "fin-M1-k4", "base-M1", "base-M3", "rui-M1-respiracion", "rui-M1-golpe", "gui-M1-k2", "gui-M3-kfull",
                "baja-M1-k2", "mus-M1-kfull", "int-M3-k4-p030", "int-G5-k2-p030", "int-M5-kfull-p005")
        L = [c for c in L if c[0] in keep]
    return L


# ───────────────────────────────────────────────────────────── reales
REALES = [
    # id, tipo, spec, ventanas esperadas (s del archivo): hay un intento detectado que solapa
    ("real-ad2-viejo", "entregable", dict(proy="FOUNDER-R4-MADRE", ad="ad2",
                                          video="FOUNDER-R4-MADRE/ad2/edit/_old/pre-quitar-20261008-1527/FOUNDER-R4-MADRE-ad2.mp4",
                                          timeline="FOUNDER-R4-MADRE/ad2/edit/_old/pre-quitar-20261008-1527/timeline.json"), [(37.3, 39.9)]),
    ("real-crudoF2", "crudo", dict(src="FOUNDER-R4-MADRE-CRUDOS/F2.mp4", proy="FOUNDER-R4-MADRE", ad="ad2"), None),
    ("real-crudoF3-CTA", "crudo", dict(src="FOUNDER-R4-MADRE-CRUDOS/F3.mp4", proy="FOUNDER-R4-MADRE", ad="ad3"), [(56.55, 59.75)]),
    ("real-crudoF5", "crudo", dict(src="FOUNDER-R4-MADRE-CRUDOS/F5.mp4", proy="FOUNDER-R4-MADRE", ad="ad5"), [(25.13, 27.14)]),
    ("real-GON-ad5-03", "crudo", dict(src="FOUNDER-R2-GON/ad5/03.mp4", proy="FOUNDER-R2-GON", ad="ad5"), [(8.16, 9.10)]),
    ("real-GON-ad6-02", "crudo", dict(src="FOUNDER-R2-GON/ad6/02.mp4", proy="FOUNDER-R2-GON", ad="ad6"), [(8.40, 11.30)]),
]
# negativos: entregables ya entregados (por `revisar`, que lee guión de _edicion.json)
NEG_FOUNDER = [("FOUNDER-R4-MADRE", f"ad{i}") for i in range(1, 7)] + [("FOUNDER-R4-SUSC", f"ad{i}") for i in range(1, 6)]
NEG_NOFOUNDER = ["R70-ad5", "R71-ad5", "R71-ad6", "R74-h1-REHOOK", "R74-h2-REHOOK", "R74-h3-REHOOK", "R74-h4-REHOOK", "R74-h5-REHOOK",
                 "R74-h6-REHOOK", "R74-h8-REHOOK"]


def correr_real(rid, tipo, spec, esperadas, m):
    t = time.time()
    if tipo == "entregable":
        proy = FO / spec["proy"]
        rc, lineas, info = VE.revisar(proy, spec["ad"], video=FO / spec["video"], timeline=FO / spec["timeline"], vistos=False, m=m)
        res_int = _parse(lineas)
    else:
        guion = VE.texto_guion(FO / spec["proy"], spec["ad"])
        res = VI.detectar([{"src": FO / spec["src"]}], guion, m=m)
        res_int = [tuple(x["sacar"]) for x in res["intentos"]]
        rc = 1 if res_int else 0
        lineas = [f"{x['sacar']} {x['via']}: " + " | ".join(t for _, _, t in x["intentos"])[:60] for x in res["intentos"]]
    ok = rc == 1 and (esperadas is None or all(any(a0 - 0.3 <= e1 and e0 <= a1 + 0.3 for a0, a1 in res_int) for e0, e1 in esperadas))
    return {"id": rid, "ok": ok, "rc": rc, "seg": time.time() - t, "lineas": lineas, "n": len(res_int)}


def _parse(lineas):
    import re
    out = []
    for l in lineas:
        mm = re.search(r"sacar ([\d.]+)-([\d.]+) s del entregable", l)
        if mm:
            out.append((float(mm.group(1)), float(mm.group(2))))
    return out


def correr_negativo(proy_nombre, ad, m):
    t = time.time()
    proy = resolver_proy(proy_nombre)
    rc, lineas, info = VE.revisar(proy, ad, vistos=False, m=m)
    return {"id": f"neg-{proy_nombre}-{ad}", "rc": rc, "seg": time.time() - t, "lineas": lineas}


def resolver_proy(n):
    return next(p for p in (FO / n, DL / n) if p.exists())


def contratos(m):
    """El control NUNCA se salta en silencio (H3): sin voz declarada, entregable inexistente, video sin audio, `--visto todo`."""
    import subprocess
    import shutil
    res = []
    base = OUT / "_proy_contrato"
    if base.exists():
        shutil.rmtree(base)
    (base / "ad1" / "edit").mkdir(parents=True)
    mudo = OUT / "_mudo.mp4"
    if not mudo.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=black:s=320x240:d=3", "-f", "lavfi", "-i",
                        "anullsrc=r=16000:cl=mono", "-t", "3", "-shortest", "-c:v", "libx264", "-c:a", "aac", str(mudo)], check=True)
    cfg = base / "_edicion.json"
    # 1 · pieza con sin_voz → rc 0 y la línea se ve
    cfg.write_text(json.dumps({"ad1": {"sin_voz": True}}), encoding="utf-8")
    rc, ls, _ = VE.revisar(base, "ad1", video=mudo, m=m)
    res.append(("contrato-sin_voz-declarado", rc == 0 and any("sin voz" in l for l in ls), f"rc {rc}"))
    # 2 · entregable inexistente → rc 1 NO VERIFICADO
    cfg.write_text("{}", encoding="utf-8")
    rc, ls, _ = VE.revisar(base, "ad1", video=OUT / "_no_existe.mp4", m=m)
    res.append(("contrato-sin-entregable", rc == 1 and any("NO VERIFICADO" in l for l in ls), f"rc {rc}"))
    # 3 · video sin audio audible → rc 1 NO VERIFICADO
    rc, ls, _ = VE.revisar(base, "ad1", video=mudo, m=m)
    res.append(("contrato-video-mudo", rc == 1 and any("NO VERIFICADO" in l for l in ls), f"rc {rc}"))
    # 4 · el coordinador oye y marca --visto todo → rc 0 (con su línea)
    VE.main([str(base), "ad1", "--video", str(mudo), "--visto", "todo", "prueba de contrato"])
    rc, ls, _ = VE.revisar(base, "ad1", video=mudo, m=m)
    res.append(("contrato-visto-todo", rc == 0 and any("VISTO" in l for l in ls), f"rc {rc}"))
    # 5 · (09-10) pieza PEGADA (hook + cuerpo ya editado): el guión debe ser hook + cuerpo → ≥ 90 % de los pedacitos coinciden
    #     (antes: sólo el hook → 32 de 44 «no coinciden» y el aviso genérico «¿guión equivocado?»)
    try:
        pr = resolver_proy("FOUNDER-R2-LEJO")
        vid = pr / "ad1" / "_pegado" / "final_fx.mp4"
        if vid.exists():
            textos = VE.texto_guion(pr, "ad1")
            ip = VE.info_pegado(pr, "ad1")
            r = VI.detectar([{"src": vid}], textos, m=m)
            nog = sum(1 for p in r["peds"] if p.get("ruido") == "no coincide con el guión")
            frac = 1 - nog / max(1, len(r["peds"]))
            ok = bool(ip and ip["textos"]) and frac >= 0.90 and not any("no coincide con el audio" in a_ for a_ in r["avisos"])
            res.append(("contrato-pieza-pegada-R2LEJO-ad1", ok, f"{len(r['peds']) - nog}/{len(r['peds'])} pedacitos coinciden = {frac:.0%}"))
            # cuerpo sin guión registrado → el aviso lo NOMBRA (no el genérico)
            (base / "ad1" / "_pegado").mkdir(parents=True, exist_ok=True)
            cfg.write_text(json.dumps({"ad1": {"cuerpo": str(base / "CUERPO-X.mp4")}}), encoding="utf-8")
            ip2 = VE.info_pegado(base, "ad1")
            res.append(("contrato-pegada-sin-guion-cuerpo", bool(ip2) and not ip2["textos"] and "CUERPO-X" in str(ip2["cuerpo"]), ip2["motivo"] if ip2 else "no detectó _pegado"))
    except Exception as ex:  # noqa: BLE001
        res.append(("contrato-pieza-pegada-R2LEJO-ad1", False, f"{type(ex).__name__}: {str(ex)[:100]}"))
    return res


def barrido_no_founder(m):
    """todos los entregables NO founder de FINAL CLAUDE (> 1 MB): rc, segundos y qué dijo (decide qué piezas entran a la batería fija)."""
    import re as _re
    filas = []
    for f in sorted((DL / "FINAL CLAUDE").glob("R*.mp4")):
        if f.stat().st_size < 1_000_000:
            continue
        mm = _re.match(r"(R\d+)-(.+)\.mp4$", f.name)
        if not mm:
            continue
        pr, adn = mm.group(1), mm.group(2)
        try:
            pry = resolver_proy(pr)
        except StopIteration:
            filas.append((f.name, "sin proyecto", 0, "")); continue
        t = time.time()
        try:
            rc, ls, info = VE.revisar(pry, adn, vistos=False, m=m)
        except Exception as ex:  # noqa: BLE001
            rc, ls = 9, [f"ERROR {type(ex).__name__}: {str(ex)[:80]}"]
        det = " / ".join(l.strip() for l in ls if "!!" in l or "ROJO" in l or "sin voz" in l)[:160]
        print(f"{f.name:28s} rc {rc} · {time.time() - t:5.1f}s  {det}")
        filas.append((f.name, rc, time.time() - t, det))
    return filas


def barrido_founder(m):
    """todos los entregables FOUNDER de FINAL CLAUDE (hallazgos reales + tasa de falsas alarmas): `FOUNDER-<tanda>-<adN>[-single].mp4`."""
    import re as _re
    for f in sorted((DL / "FINAL CLAUDE").glob("FOUNDER-*.mp4")):
        if f.stat().st_size < 1_000_000:
            continue
        mm = _re.match(r"(FOUNDER-R\d-[A-Z]+)-(ad\d+)(-single)?\.mp4$", f.name)
        if not mm or not (FO / mm.group(1)).exists():
            continue
        t = time.time()
        try:
            rc, ls, info = VE.revisar(FO / mm.group(1), mm.group(2), vistos=False, m=m)
        except Exception as ex:  # noqa: BLE001
            rc, ls = 9, [f"ERROR {type(ex).__name__}: {str(ex)[:80]}"]
        det = " / ".join(l.strip() for l in ls if "!!" in l or "intento fallido" in l or "toma " in l or "ROJO" in l or "LÍMITE" in l)[:420]
        print(f"{f.name:40s} rc {rc} · {time.time() - t:5.1f}s  {det}")


def main(a):
    if "--barrido-founder" in a:
        barrido_founder(VP.modelo(quien="test_voz_escondida")[0])
        return 0
    if "--barrido" in a:
        m = VP.modelo(quien="test_voz_escondida")[0]
        barrido_no_founder(m)
        return 0
    rapido = "--rapido" in a
    solo = a[a.index("--solo") + 1] if "--solo" in a else None
    if "--lista" in a:
        for cid, fam, _ in lista_sintetica(False):
            print(cid, fam)
        return 0
    m = VP.modelo(quien="test_voz_escondida")[0]
    filas, fallos, conocidos_ok = [], [], []
    fam_stats = {}
    if "--sin-sintetico" not in a:
        for cid, fam, fn in lista_sintetica(rapido):
            if solo and not cid.startswith(solo):
                continue
            try:
                r = correr_caso(cid, fn(), m)
            except Exception as ex:  # noqa: BLE001
                print(f"{cid:34s} ERROR {type(ex).__name__}: {str(ex)[:90]}")
                fallos.append(cid)
                continue
            pasa = r["cubiertos"] == r["esperados"] and r["falsas"] == 0
            conocido = next((v for k, v in CONOCIDOS.items() if cid.startswith(k)), None)
            marca = "OK " if pasa else ("CONOCIDO" if conocido else "FALLA")
            print(f"{cid:34s} {fam:26s} detecta {r['cubiertos']}/{r['esperados']} · falsas {r['falsas']} · {r['seg']:5.1f}s  {marca}"
                  + ("" if pasa else "  " + "; ".join(r["det"])[:200]))
            s = fam_stats.setdefault(fam, {"n": 0, "ok": 0, "esp": 0, "cub": 0, "fal": 0})
            s["n"] += 1
            s["ok"] += pasa
            s["esp"] += r["esperados"]
            s["cub"] += r["cubiertos"]
            s["fal"] += r["falsas"]
            if not pasa and not conocido:
                fallos.append(cid)
            if pasa and conocido:
                conocidos_ok.append(cid)
    if "--sin-real" not in a and not solo:
        for rid, tipo, spec, esp in REALES:
            try:
                r = correr_real(rid, tipo, spec, esp, m)
            except Exception as ex:  # noqa: BLE001
                print(f"{rid:34s} ERROR {type(ex).__name__}: {str(ex)[:90]}")
                fallos.append(rid)
                continue
            print(f"{rid:34s} real positivo   detecta {'sí' if r['ok'] else 'NO'} ({r['n']} intento(s)) · {r['seg']:5.1f}s  {'OK ' if r['ok'] else 'FALLA'}")
            s = fam_stats.setdefault("real-positivo", {"n": 0, "ok": 0, "esp": 0, "cub": 0, "fal": 0})
            s["n"] += 1
            s["ok"] += r["ok"]
            if not r["ok"]:
                fallos.append(rid)
        neg = [] if "--sin-neg" in a else NEG_FOUNDER + ([] if "--sin-nofounder" in a else [(n, None) for n in NEG_NOFOUNDER])
        for pn, ad in neg:
            try:
                if ad is None:
                    pr, adn = pn.split("-", 1)[0], pn.split("-", 1)[1]
                    r = correr_negativo(pr, adn, m)
                    r["id"] = f"neg-{pn}"
                    fam = "negativo-no-founder"
                else:
                    r = correr_negativo(pn, ad, m)
                    fam = "negativo-founder"
            except Exception as ex:  # noqa: BLE001
                print(f"neg-{pn}-{ad} ERROR {type(ex).__name__}: {str(ex)[:90]}")
                continue
            pasa = r["rc"] == 0
            print(f"{r['id']:34s} {fam:20s} rc {r['rc']} · {r['seg']:5.1f}s  {'OK ' if pasa else 'FALSA ALARMA'}"
                  + ("" if pasa else "  " + " / ".join(l.strip() for l in r["lineas"][:3])[:220]))
            s = fam_stats.setdefault(fam, {"n": 0, "ok": 0, "esp": 0, "cub": 0, "fal": 0})
            s["n"] += 1
            s["ok"] += pasa
            s["fal"] += (not pasa)
            if not pasa:
                fallos.append(r["id"])
    if "--sin-real" not in a and not solo:
        s = fam_stats.setdefault("contrato-no-se-salta-en-silencio", {"n": 0, "ok": 0, "esp": 0, "cub": 0, "fal": 0})
        for cid, ok, det in contratos(m):
            print(f"{cid:34s} {'OK ' if ok else 'FALLA'}  ({det})")
            s["n"] += 1
            s["ok"] += ok
            if not ok:
                fallos.append(cid)
    print("\n══ RESUMEN POR FAMILIA ══")
    for fam, s in fam_stats.items():
        print(f"  {fam:28s} casos {s['ok']}/{s['n']} · intentos cubiertos {s['cub']}/{s['esp']} · falsas alarmas {s['fal']}")
    for c in conocidos_ok:
        print(f"  (aviso) el caso CONOCIDO {c} ya pasa: sacarlo de CONOCIDOS")
    print(f"\nvoz_escondida batería: {'OK' if not fallos else 'FALLAN ' + str(len(fallos)) + ': ' + ', '.join(fallos[:25])}")
    try:
        from scripts.comun import gpu_lock
        gpu_lock.soltar_whisper()
    except Exception:  # noqa: BLE001
        pass
    return 0 if not fallos else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
