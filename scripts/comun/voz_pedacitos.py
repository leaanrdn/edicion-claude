# -*- coding: utf-8 -*-
"""voz_pedacitos.py — la voz partida en PEDACITOS (por energía) y cada pedacito transcripto AISLADO.

    python scripts/comun/voz_pedacitos.py <video|audio> [--t0 S] [--t1 S] [--solo-energia] [--sin-prompt]

⛔ POR QUÉ (08-10, FOUNDER R4-MADRE ad2): Gonza dijo 3 veces «y a los 3 meses te preguntan…» en la toma 03 y se
entregó con los 3 intentos y todos los gates en verde. Whisper (pase largo) escribió UNA vez la frase y ESCONDIÓ los
otros dos ESTIRANDO palabras («preguntan» 19,86-21,38 s, «qué» 21,38-22,86 s). Elegir tomas en el texto,
`intentos_repetidos.py` y `coherencia.py` (que comparan TEXTO de Whisper) no lo ven. Medido a mano: la energía en
ventanas de 50 ms separa la voz (−20/−30 dBFS) del silencio (−60/−68) sin ambigüedad, y cada pedacito transcripto
aislado (medium, `condition_on_previous_text=False`) sale entero: «Y a los tibs me…» · «Y a los 3 meses te pregunten» ·
«y a los 3 meses te preguntan qué hacés de distinto».

API
  pedacitos(src, t0=None, t1=None)            → [{"a","b"}] tramos de voz (s del archivo): ventanas de 50 ms con nivel
                                                > (p90 del archivo − 22 dB) y > (piso + 10 dB); une huecos < 0,15 s;
                                                descarta pedacitos < 0,25 s.
  transcribir_pedacitos(src, t0, t1, modelo=)  → los mismos + "texto" y "words" [{text,start,end}] en TIEMPO ABSOLUTO del
                                                archivo. Caché en %TEMP%/edicionclaude_pedacitos/ (re-correr = instantáneo).
  cadenas_de_intentos(peds)                    → [{"idx":[i..j], "sacar":[t0,t1], ...}]: pedacitos seguidos donde cada uno
                                                REPITE el arranque del siguiente (intento fallido) — queda el ÚLTIMO.
  modelo()                                     → Whisper medium con el TURNO del sistema (gpu_lock.cargar_whisper); si el
                                                proceso ya tiene uno cargado (`transcribir._MODEL`, p. ej. coherencia) lo REUSA.
v2 (08-10): cada pedacito trae `rel` (su nivel respecto de la voz del archivo, dB); `transcribir_pedacitos(..., pad=)` (partes de un
pedacito con margen corto) y reintento si la GPU se queda sin memoria; `repite_el_arranque(..., corto=True)` acepta intentos de 1-2
palabras (prefijo difuso). El detector completo (cadena + texto + pegado + conteo + acústico) vive en `voz_intentos.py`.
`sacar` = [fin audible del pedacito anterior + 0,03, ataque del último intento − 0,06] en segundos del archivo
(el mismo tiempo que `removed` del job y que `quitar_tramo.py`).
"""
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

import numpy as np

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

SR = 16000
VENT = 0.050            # ventana de energía (s)
BAJO_DB = 22            # voz = más de (p90 − 22) dB … (28 dejaba la COLA de decaimiento −50 dB como voz: ad2 16,85-17,10)
SOBRE_PISO_DB = 10      # … y a más de 10 dB sobre el piso (p3) del archivo
MIN_PEDACITO = 0.25     # s
UNE_HUECOS = 0.15       # s: dos tramos separados por menos que esto son uno
PAD = 0.12              # s de margen al transcribir un pedacito
HUECO_MAX_INTENTO = 3.0  # s entre un intento y el siguiente para considerarlos de la misma frase
VOCAB = ("Mentra, ginkgo biloba, melisa, B6, B9, B12, D3, selenio, sublingual, gotas sublinguales, "
         "zumbido, pitido, tinnitus, 2x1, 5.000.")
ALUCINA = ("suscribete", "suscribirte", "amara", "subtitulos realizados", "subtitulado por", "gracias por ver")
CACHE = Path(tempfile.gettempdir()) / "edicionclaude_pedacitos"
_AUDIO = {}
_M = {}


# ───────────────────────────────────────────────────────────── audio y energía
def _clave(src):
    p = Path(src)
    st = p.stat()
    return hashlib.md5(f"{p.resolve()}|{st.st_size}|{st.st_mtime:.0f}".encode()).hexdigest()[:16]


def audio(src):
    """float32 mono 16 kHz del archivo entero (se guarda en memoria por archivo)."""
    k = _clave(src)
    if k not in _AUDIO:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-vn", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                             capture_output=True).stdout
        _AUDIO.clear()                       # un archivo a la vez (RAM)
        _AUDIO[k] = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    return _AUDIO[k]


def energia_db(a):
    n = int(SR * VENT)
    k = len(a) // n
    if k == 0:
        return np.zeros(0)
    rms = np.sqrt((a[:k * n].reshape(k, n) ** 2).mean(1) + 1e-12)
    return 20 * np.log10(rms)


def umbral(db):
    return max(np.percentile(db, 90) - BAJO_DB, np.percentile(db, 3) + SOBRE_PISO_DB)


def pedacitos(src, t0=None, t1=None, min_s=MIN_PEDACITO, une=UNE_HUECOS):
    a = audio(src)
    db = energia_db(a)
    if not len(db):
        return []
    voz = db > umbral(db)
    runs, i = [], 0
    while i < len(voz):
        if voz[i]:
            j = i
            while j < len(voz) and voz[j]:
                j += 1
            runs.append([i * VENT, j * VENT])
            i = j
        else:
            i += 1
    uni = []
    for r in runs:
        if uni and r[0] - uni[-1][1] < une:
            uni[-1][1] = r[1]
        else:
            uni.append(r)
    p90 = float(np.percentile(db, 90))
    out = [{"a": round(x, 3), "b": round(y, 3),       # rel = nivel del pedacito (p90) respecto a la voz del archivo (dB)
            "rel": round(float(np.percentile(db[int(x / VENT):max(int(y / VENT), int(x / VENT) + 1)], 90)) - p90, 1)}
           for x, y in uni if y - x >= min_s]
    if t0 is not None or t1 is not None:
        lo = -1e9 if t0 is None else t0
        hi = 1e9 if t1 is None else t1
        out = [p for p in out if p["b"] > lo and p["a"] < hi]
    return out


# ───────────────────────────────────────────────────────────── whisper
def modelo(nombre="medium", quien="voz_pedacitos"):
    if "m" in _M:
        return _M["m"], _M["dev"]
    tr = sys.modules.get("transcribir")
    m = getattr(tr, "_MODEL", None) if tr else None        # reusa el Whisper que ya tiene este proceso
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from scripts.comun import gpu_lock
    if m is None:
        m = gpu_lock.cargar_whisper(nombre, quien)
    dev = gpu_lock.dispositivo_whisper() or "cpu"
    _M.update(m=m, dev=dev)
    return m, dev


def _norm_txt(t):
    t = unicodedata.normalize("NFD", t.lower())
    return re.sub(r"[^a-z0-9ñ ]+", " ", "".join(c for c in t if unicodedata.category(c) != "Mn")).split()


def _transcribir(mm, x, dev, prompt):
    """mm.transcribe con reintento si la GPU se queda sin memoria (otro proceso FUERA del candado, p. ej. un modelo local de
    otra sesión: 08-10 «CUDA out of memory» a mitad de la batería): vacía la caché, espera y reintenta; al 4.º, a CPU."""
    import time
    for intento in range(5):
        try:
            return mm.transcribe(x, language="es", word_timestamps=True, condition_on_previous_text=False,
                                 fp16=(dev == "cuda"), initial_prompt=prompt)
        except RuntimeError as e:
            if "out of memory" not in str(e).lower() or intento == 4:
                raise
            try:
                import torch
                torch.cuda.empty_cache()
            except Exception:  # noqa: BLE001
                pass
            time.sleep(15 * (intento + 1))


def transcribir_pedacitos(src, t0=None, t1=None, m=None, usar_prompt=True, peds=None, pad=PAD):
    """Cada pedacito transcripto AISLADO. → lista de {"a","b","texto","words":[{text,start,end}]} (tiempo absoluto)."""
    peds = peds if peds is not None else pedacitos(src, t0, t1)
    CACHE.mkdir(exist_ok=True)
    cf = CACHE / f"{Path(src).stem[:30]}-{_clave(src)}-v2{'p' if usar_prompt else 'n'}{'' if pad == PAD else 'pad%d' % round(pad * 1000)}.json"
    cache = json.loads(cf.read_text(encoding="utf-8")) if cf.exists() else {}
    a = None
    sucio = False
    out = []
    for p in peds:
        k = f"{p['a']:.3f}-{p['b']:.3f}"
        if k not in cache:
            if a is None:
                a = audio(src)
            mm, dev = (m, "cuda" if getattr(m, "device", None) and "cuda" in str(m.device) else "cpu") if m else modelo()
            ini = max(0.0, p["a"] - pad)
            fin = p["b"] + pad
            tr = _transcribir(mm, a[int(ini * SR):int(fin * SR)], dev,
                              VOCAB if (usar_prompt and p["b"] - p["a"] >= 1.0) else None)
            ws = []
            sen = {"ns": 0.0, "lp": 0.0, "cr": 0.0}
            for s in tr["segments"]:
                sen["ns"] = max(sen["ns"], float(s.get("no_speech_prob", 0)))
                sen["lp"] = min(sen["lp"], float(s.get("avg_logprob", 0)))
                sen["cr"] = max(sen["cr"], float(s.get("compression_ratio", 0)))
                for w in s.get("words", []):
                    ws.append({"text": w["word"].strip(), "start": round(ini + w["start"], 3), "end": round(ini + w["end"], 3)})
            cache[k] = {"words": ws, **sen}
            sucio = True
        c = cache[k]
        # (08-10) el margen de transcripción puede traer media palabra del VECINO: sólo cuentan las palabras del pedacito
        mg = 0.10 if pad == PAD else 0.04       # pedacito partido (pad corto): sin palabras del hermano
        ws = [w for w in c["words"] if p["a"] - mg <= (w["start"] + w["end"]) / 2 <= p["b"] + mg]
        out.append({**p, "words": ws, "texto": " ".join(w["text"] for w in ws),
                    "señal": {"ns": c.get("ns", 0), "lp": c.get("lp", 0), "cr": c.get("cr", 0)}})
    if sucio:
        cf.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
    return out


# ───────────────────────────────────────────────────────────── intentos repetidos
def _tk(p):
    return _norm_txt(p.get("texto", ""))


def _tok_igual(x, y):
    return x == y or (len(x) >= 4 and len(y) >= 4 and SequenceMatcher(None, x, y).ratio() >= 0.8)


def _prefijo_corto(ti, tj):
    """(08-10, H2) intento de 1-2 palabras: cada palabra de `ti` = la de `tj`, y la ÚLTIMA puede venir truncada («ter» → «terapia»);
    `tj` ≥ 3 palabras (es la frase que lo corrige). Una palabra suelta de 1-2 letras («y», «a») sólo si es igual."""
    if not (1 <= len(ti) <= 2) or len(tj) < 3 or len(ti) > len(tj):
        return False
    k = len(ti) - 1
    if not all(_tok_igual(ti[x], tj[x]) for x in range(k)):
        return False
    u, v = ti[k], tj[k]
    if _tok_igual(u, v) or (len(u) >= 3 and v.startswith(u)):
        return True
    si, sj = "".join(ti), "".join(tj)          # «later» (Whisper junta «la ter-») contra «la terapia»
    return len(si) >= 4 and sj.startswith(si)


def repite_el_arranque(pi, pj, corto=False):
    """¿el pedacito `pi` es un intento fallido del arranque de lo que dice `pj`? (pi viene ANTES de pj).
    `corto=True` (08-10, H2) acepta también un intento de 1-2 palabras que es PREFIJO de `pj` (lo exige el control final;
    los callers viejos siguen sin él)."""
    ti, tj = _tk(pi), _tk(pj)
    if corto and _prefijo_corto(ti, tj):
        return True
    if len(ti) < 2 or not tj:
        return False
    k = 0
    while k < min(len(ti), len(tj)) and _tok_igual(ti[k], tj[k]):
        k += 1
    si, sj = "".join(ti), "".join(tj)
    corta = len(ti) <= len(tj) + 1            # un intento fallido no es MÁS largo que el que lo corrige
    if k >= 3 and len("".join(ti[:k])) >= 4 and corta:
        return True
    if k >= 2 and len("".join(ti[:k])) >= 7 and corta:   # «te preguntan» … «te preguntan»
        return True
    r = SequenceMatcher(None, si, sj[:len(si) + 3]).ratio()
    return len(si) >= 8 and r >= 0.78 and len(ti) >= 3 and corta


# ───────────────────────────────────────────────────────────── ruido / alucinación (Leandro 08-10)
RUIDO_NS, RUIDO_LP, RUIDO_CR = 0.6, -1.2, 2.4     # no_speech_prob alto · avg_logprob bajo · compression_ratio alto
COBERTURA_MIN = 0.5                              # fracción de las palabras del pedacito que están en el GUIÓN
_ALU = {"lista": None}


def _alucina():
    """La lista de alucinaciones conocidas del sistema (coherencia.ALUCINA) + la local; sin duplicarla."""
    if _ALU["lista"] is None:
        lst = set(ALUCINA)
        try:
            sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verificar"))
            import coherencia
            lst |= set(coherencia.ALUCINA)
        except Exception:  # noqa: BLE001
            pass
        _ALU["lista"] = tuple(lst)
    return _ALU["lista"]


def vocabulario(textos):
    """set de tokens normalizados de uno o varios textos del guión."""
    v = set()
    for t in textos:
        v.update(_norm_txt(t))
    return v


def _en_vocab(t, vocab):
    return t in vocab or (len(t) >= 4 and any(len(x) >= 4 and SequenceMatcher(None, t, x).ratio() >= 0.8 for x in vocab))


def marcar_ruido(peds, vocab=None):
    """Pone p["ruido"] = motivo | None. Un pedacito cuenta como VOZ sólo si su texto coincide con el GUIÓN (`vocab`; sin
    guión se usan sólo las señales de Whisper). Ruido = aviso, nunca rojo, no entra a las cadenas ni al texto elegido."""
    for p in peds:
        tk = _norm_txt(p.get("texto", ""))
        s = p.get("señal", {})
        full = " ".join(tk)
        if not tk:
            p["ruido"] = "sin palabras"
        elif any(x in full for x in _alucina()):
            p["ruido"] = "alucinación conocida"
        elif s.get("ns", 0) > RUIDO_NS and s.get("lp", 0) < -0.8:
            p["ruido"] = f"no_speech {s['ns']:.2f}"
        elif s.get("lp", 0) < RUIDO_LP and p["b"] - p["a"] < 1.5:
            p["ruido"] = f"logprob {s['lp']:.2f}"
        elif s.get("cr", 0) > RUIDO_CR:
            p["ruido"] = f"compresión {s['cr']:.1f}"
        elif vocab and sum(_en_vocab(t, vocab) for t in tk) / len(tk) < COBERTURA_MIN:
            p["ruido"] = "no coincide con el guión"
        else:
            p["ruido"] = None
    return peds


def cadenas_de_intentos(peds, hueco_max=HUECO_MAX_INTENTO, corto=False):
    """Como `_cadenas`, ignorando los pedacitos marcados `ruido` (no son voz del guión)."""
    ok = [i for i, p in enumerate(peds) if not p.get("ruido")]
    res = _cadenas([peds[i] for i in ok], hueco_max, corto)
    for c in res:
        c["idx"] = [ok[i] for i in c["idx"]]
    return res


def _cadenas(peds, hueco_max=HUECO_MAX_INTENTO, corto=False):
    """Cadenas de pedacitos SEGUIDOS donde cada uno repite el arranque del siguiente (o del subsiguiente, si en el medio
    hay sólo un pedacito corto de ≤ 0,6 s: un golpe/«eh»). Queda el último. → [{idx, intentos, queda, sacar}]."""
    n, enlace = len(peds), {}
    for i in range(n - 1):
        for j in (i + 1, i + 2):
            if j >= n:
                continue
            if j == i + 2 and peds[i + 1]["b"] - peds[i + 1]["a"] > 0.6:
                continue
            if peds[j]["a"] - peds[i]["b"] > hueco_max:
                continue
            if repite_el_arranque(peds[i], peds[j], corto):
                enlace[i] = j
                break
    out, vistos = [], set()
    for i in sorted(enlace):
        if i in vistos:
            continue
        cadena, k = [i], i
        while k in enlace:
            k = enlace[k]
            cadena.append(k)
        vistos.update(cadena)
        # cadena = pedacitos de intentos; el último (cadena[-1]) es el que queda
        prim, ult = cadena[0], cadena[-1]
        prev_fin = peds[prim - 1]["b"] if prim > 0 else max(0.0, peds[prim]["a"] - 0.3)
        sacar = [round(prev_fin + 0.03, 2), round(peds[ult]["a"] - 0.06, 2)]
        out.append({"idx": cadena, "intentos": [(peds[c]["a"], peds[c]["b"], peds[c]["texto"]) for c in cadena[:-1]],
                    "queda": (peds[ult]["a"], peds[ult]["b"], peds[ult]["texto"]), "sacar": sacar})
    return [c for c in out if c["sacar"][1] > c["sacar"][0]]


def transcribir_crudo(src, m=None, vocab=None):
    """Transcript de una grabación larga POR PEDACITOS. → (words, pedacitos, ruido):
    words = [{type,text,start,end}] ordenadas (sólo pedacitos que son voz del guión), pedacitos = [{a,b,i0,i1}] con los
    índices de sus palabras, ruido = [{a,b,texto,motivo}] pedacitos descartados (aviso, no entran a `words`)."""
    ps = marcar_ruido(transcribir_pedacitos(src, m=m), vocab)
    words, peds, ruido = [], [], []
    for p in ps:
        if p.get("ruido"):
            ruido.append({"a": p["a"], "b": p["b"], "texto": p["texto"], "motivo": p["ruido"]})
            continue
        i0 = len(words)
        for w in p["words"]:
            c = (w["start"] + w["end"]) / 2
            if p["a"] - 0.08 <= c <= p["b"] + 0.08:        # el margen de 0,12 s puede repetir una palabra del vecino
                words.append({"type": "word", **w})
        if len(words) > i0:
            peds.append({"a": p["a"], "b": p["b"], "i0": i0, "i1": len(words) - 1})
    return words, peds, ruido


def reintentos_en_rango(words, peds, wa, wb):
    """Cadenas de intentos fallidos entre las palabras wa..wb (índices en `words`) a partir de los pedacitos guardados."""
    sel = []
    for p in peds:       # con un pedacito de contexto antes (para medir el fin audible de la palabra anterior)
        if p["i1"] >= wa - 1 and p["i0"] <= wb:
            sel.append({"a": p["a"], "b": p["b"], "i0": p["i0"], "i1": p["i1"],
                        "texto": " ".join(w["text"] for w in words[p["i0"]:p["i1"] + 1])})
    t0 = words[wa]["start"] - 0.1
    out = []
    for c in cadenas_de_intentos(sel):
        if c["intentos"][0][0] >= t0:
            c["fallidos"] = [(sel[k]["i0"], sel[k]["i1"]) for k in c["idx"][:-1]]   # índices de palabras de cada intento fallido
            out.append(c)
    return out


def main():
    a = sys.argv[1:]
    if not a or a[0].startswith("--"):
        print(__doc__)
        return 2
    src = a[0]

    def val(f):
        return float(a[a.index(f) + 1]) if f in a else None
    t0, t1 = val("--t0"), val("--t1")
    ps = pedacitos(src, t0, t1)
    if "--solo-energia" not in a:
        ps = marcar_ruido(transcribir_pedacitos(src, usar_prompt="--sin-prompt" not in a, peds=ps),
                          vocabulario([Path(a[a.index("--guion") + 1]).read_text(encoding="utf-8")]) if "--guion" in a else None)
    for i, p in enumerate(ps):
        print(f"{i:3d} {p['a']:8.2f}-{p['b']:8.2f} ({p['b'] - p['a']:5.2f}s)  {p.get('texto', '')}"
              + (f"   [RUIDO: {p['ruido']}]" if p.get("ruido") else ""))
    if "--solo-energia" not in a:
        for c in cadenas_de_intentos(ps):
            print(f"INTENTO REPETIDO: pedacitos {c['idx']} → sacar {c['sacar'][0]:.2f}-{c['sacar'][1]:.2f}  "
                  f"(queda {c['queda'][0]:.2f}-{c['queda'][1]:.2f} «{c['queda'][2][:60]}»)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
