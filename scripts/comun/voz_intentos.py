# -*- coding: utf-8 -*-
"""voz_intentos.py — NÚCLEO del detector de INTENTOS REPETIDOS sobre la voz (08-10, v2).

    python scripts/comun/voz_intentos.py <clip|audio> [--guion guion.md] [--t0 S] [--t1 S]

Lo usan `verificar/voz_escondida.py` (control final, sobre los clips de cada toma o sobre el entregable) y la batería
`verificar/test_voz_escondida.py`. Parte de `voz_pedacitos.py` (la voz partida por energía, cada pedacito transcripto AISLADO).

⛔ POR QUÉ v2 (08-10, pedido de Leandro «¿es preciso y sin fallas?»): la v1 sólo miraba lo que el timeline marcaba como
SOSPECHA (oración larga, palabra estirada, hueco con voz); un intento que Whisper no estiró no se miraba, uno PEGADO a la
frase (pausa < 0,15 s) vivía en el mismo pedacito, uno CORTO («Y a…») se descartaba como ruido y una pieza sin timeline
salía «no aplica» en silencio. v2 mira SIEMPRE toda la voz y suma cuatro detectores:
  1. CADENA: un pedacito repite el arranque del siguiente (adyacentes, o con un golpe ≤ 0,6 s en el medio; también entre el
     FINAL de una toma y el principio de la siguiente). H2: acepta un intento de 1-2 palabras que es PREFIJO difuso de la frase
     que lo corrige («la ter-» → «la terapia»), con filtros anti-ruido (nivel de voz, no_speech, guión).
  2. TEXTO: dentro de UN pedacito la transcripción aislada repite un n-grama («y a los y a los 3 meses…»).
  3. PARTIDO (H1, intento PEGADO): si un pedacito dura bastante más que su texto a la cadencia de la persona, o trae una
     palabra estirada, se parte en los valles de energía (10 ms) y se re-transcribe cada parte; si las partes forman cadena, se usan.
  4. CONTEO: un 4-grama (5 sin guión) que aparece en el audio MÁS veces de las que está en el GUIÓN.
Veto del guión: una repetición que el guión ESCRIBE (dos veces seguidas a propósito) no es error.
API: `detectar(segs, guion=None, m=None)` con segs = [{"src","t0","t1","removed":[[a,b]]}] en orden de SALIDA →
     {"intentos":[{seg, sacar:[a0,a1], intentos:[(a,b,txt)], queda:(a,b,txt)|None, via}], "avisos":[str], "peds":[...], "cad":fon/s}
"""
import re
import statistics
import sys
from difflib import SequenceMatcher
from pathlib import Path

import numpy as np

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
for _p in (str(AQUI), str(EDIC), str(EDIC / "scripts" / "verificar")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import voz_pedacitos as VP  # noqa: E402
from fonemas import fonemas  # noqa: E402

SR = VP.SR
REL_MIN_CORTO = -13.0     # un «intento» de ≤ 2 palabras sólo cuenta con voz PLENA (p90 a ≤ 13 dB de la voz del archivo)
RATIO_DUR = 1.35          # pedacito más largo que su texto × esto + EXTRA → sospechoso de llevar un intento pegado
EXTRA_DUR = 0.45
PALABRA_ESTIRADA = 0.9
VALLE_DB = 9.0            # un valle = energía de 10 ms a más de 9 dB bajo el nivel (p80) del pedacito
VALLE_MIN = 0.02          # s de valle
PARTE_MIN = 0.22          # s mínimos de cada parte al partir
CAD_DEFECTO = 13.0        # fon/s si no hay datos para medir la cadencia
BLIP = 0.6
# CALIBRADO 08-10 (distancia acústica DTW/MFCC entre un pedacito y el arranque del siguiente): intentos REALES 0,15-0,31 (crudos F2/F3/F5,
# R2-GON ad5/ad6, ad2 viejo) · intentos sintéticos con ritmo/tono variados 0,14-0,32 · pares de voz real que NO se repiten (78 pares
# cortos de 28 entregables FOUNDER) ≥ 0,335 (p1 = 0,34, p50 = 0,43). El umbral 0,30 deja 0,035 de margen sobre el peor no-repetido.
SIM_MAX = 0.30
SIM_SEGURO = 0.15        # tan parecido que se confía en el audio aunque Whisper haya escrito cualquier cosa (si no, el texto no puede contradecirlo)
SIM_RUIDO = 0.30        # … si el pedacito anterior lo había descartado Whisper (sin palabras / alucinación)
ACU_MIN_S = 0.30
SIM_MICRO = 0.30
SIM_PARTIDO = 0.27       # corte DENTRO de un pedacito aceptado sólo por audio (sin que el texto lo confirme): más estricto
PARTIDO_AUDIO_MIN_S = 0.5
PROF_PAUSA = 25.0        # dB bajo el nivel del pedacito: pausa real (medido: sala 27-60 dB; cierre de consonante 10-16 dB)
SIM_CORTO_TXT = 0.34    # intento de ≤ 2 palabras o < 0,6 s que sólo la TRANSCRIPCIÓN dice repetido: además debe sonar parecido
MIN_PARTE_IZQ = 0.14     # la parte izquierda de un corte (el pedacito se mide en ventanas de 50 ms: un intento de 0,20 s sale de 0,15-0,17)
MIN_PED = 0.17          # s: pedacito mínimo (el de la v1, 0,25, tiraba intentos de 1 palabra); lo corto sólo cuenta si pasa los filtros
MAX_CANDIDATOS = 8     # valles probados como corte de un pedacito sospechoso (los más profundos)


def _tapado(removed, a, b, tol=0.0):
    cub = 0.0
    for x, y in removed or []:
        cub += max(0.0, min(b, y + tol) - max(a, x - tol))
    return min(1.0, cub / max(b - a, 1e-6))


# ───────────────────────────────────────────────────────────── guión
def guion_info(textos):
    """textos: str o lista de str del guión → {"toks": [...], "vocab": set, "str": ' a b c '}"""
    if isinstance(textos, str):
        textos = [textos]
    toks = []
    for t in textos:
        toks += VP._norm_txt(t)
    return {"toks": toks, "vocab": set(toks), "str": " " + " ".join(toks) + " ", "_c": {}}


def canon(tokens, G):
    """cada token → su par difuso del guión (Whisper escribe «preguntan» donde el guión dice «preguntes»)."""
    if not G:
        return list(tokens)
    out = []
    for t in tokens:
        if t in G["vocab"]:
            out.append(t)
            continue
        if t not in G["_c"]:
            G["_c"][t] = next((v for v in G["vocab"] if len(t) >= 4 and len(v) >= 4 and SequenceMatcher(None, t, v).ratio() >= 0.8), t)
        out.append(G["_c"][t])
    return out


def en_guion(tokens, G):
    """¿esa secuencia de palabras está ESCRITA, seguida, en el guión? (veto de la repetición a propósito)"""
    if not G or not tokens:
        return False
    c = canon(tokens, G)
    return (" " + " ".join(c) + " ") in G["str"]


def repetido_en_guion(ti, tj, G):
    """¿el guión escribe `ti` justo antes de lo que empieza como `tj`? (Whisper pudo transcribir las dos repeticiones distinto:
    «que en la mesa» / «que la mesa»): se busca el arranque de `tj` en el guión y se compara lo que tiene antes con `ti`."""
    if not G or not ti or not tj:
        return False
    ci = canon(ti, G)
    gt = G["toks"]
    sci = " ".join(ci)
    for w in (len(ci) - 1, len(ci), len(ci) + 1):
        if w < 1:
            continue
        for s in range(len(gt) - 2 * w + 1):          # el guión tiene `ti` DOS veces seguidas (la 2.ª puede seguir de más texto)
            if (SequenceMatcher(None, sci, " ".join(gt[s:s + w])).ratio() >= 0.75
                    and SequenceMatcher(None, sci, " ".join(gt[s + w:s + 2 * w])).ratio() >= 0.75):
                return True
    return False


# ───────────────────────────────────────────────────────────── cadencia, repetición interna, valles
def cadencia(ps):
    d = []
    for p in ps:
        n = len(VP._tk(p))
        dur = p["b"] - p["a"]
        if n >= 5 and dur >= 1.2 and not p.get("ruido"):
            d.append(fonemas(p["texto"]) / dur)
    return statistics.median(d) if len(d) >= 3 else None


def repeticion_interna(ws):
    """→ (i, L, [inicios de cada aparición]) sobre índices de PALABRAS, o None. El n-grama más largo que se repite
    (pegado o con ≤ 2 palabras en el medio): «y a los | tibs me | y a los 3 meses» → L=3."""
    tk = []
    for w in ws:
        t = VP._norm_txt(w["text"])
        tk.append(t[0] if t else "")
    n = len(tk)
    for L in range(min(6, n // 2), 0, -1):
        for i in range(n - L + 1):
            if not all(tk[i + k] for k in range(L)):
                continue
            occ = [i]
            j = i + L
            while j <= n - L:
                hit = next((s for s in range(j, min(j + (1 if L == 1 else 3), n - L + 1)) if all(VP._tok_igual(tk[i + k], tk[s + k]) for k in range(L))), None)
                if hit is None:
                    break
                occ.append(hit)
                j = hit + L
            if len(occ) >= 2 and (L >= 2 or len(tk[i]) >= 5):
                return i, L, occ
    return None


def valles(src, a, b):
    """cortes candidatos [(t, profundidad_dB)] dentro de [a,b] (energía de 10 ms) y partes ≥ PARTE_MIN, dejando los más profundos."""
    x = VP.audio(src)[int(a * SR):int(b * SR)]
    n = int(SR * 0.010)
    k = len(x) // n
    if k < 8:
        return []
    db = 20 * np.log10(np.sqrt((x[:k * n].reshape(k, n) ** 2).mean(1)) + 1e-9)
    sm = np.convolve(db, np.ones(3) / 3, "same")
    nivel = float(np.percentile(sm, 80))
    bajo = sm < nivel - VALLE_DB
    cand, i = [], 0
    while i < k:
        if bajo[i]:
            j = i
            while j < k and bajo[j]:
                j += 1
            if (j - i) * 0.010 >= VALLE_MIN:
                cand.append((a + i * 0.010, a + j * 0.010, nivel - float(sm[i:j].min())))
            i = j
        else:
            i += 1
    elegidos = []
    for t0, t1, prof in sorted(cand, key=lambda z: -z[2]):
        c = (t0 + t1) / 2
        if c - a >= MIN_PARTE_IZQ and b - c >= PARTE_MIN and all(abs(c - (e[0] + e[1]) / 2) >= 0.12 for e in elegidos):
            elegidos.append((t0, t1, prof))
    return sorted(elegidos)[:MAX_CANDIDATOS] if len(elegidos) <= MAX_CANDIDATOS else sorted(sorted(elegidos, key=lambda z: -z[2])[:MAX_CANDIDATOS])


def partir(src, p, m, G, prof=0, con_texto=False):
    """H1 (intento PEGADO): prueba cada valle de energía como punto de corte. Por defecto sólo el AUDIO (¿la izquierda suena
    como el arranque de la derecha? DTW/MFCC, sin Whisper: barato, vale para todo pedacito ≥ 0,8 s); `con_texto=True` (pedacito
    sospechoso por duración o palabra estirada) transcribe además izquierda y derecha aisladas y acepta una repetición de TEXTO.
    Si encuentra el corte, transcribe las partes (veto del guión). → [izq, der...] o None (recursivo en la derecha)."""
    if prof >= 3:
        return None
    cands = []
    for t0, t1, pr in sorted(valles(src, p["a"], p["b"]), key=lambda z: -z[2]):
        izq = {"a": p["a"], "b": round(t0 + 0.01, 3), "rel": p.get("rel", 0), "src": src}
        der = {"a": round(t1 - 0.01, 3), "b": p["b"], "rel": p.get("rel", 0), "src": src}
        if izq["b"] - izq["a"] < MIN_PARTE_IZQ or der["b"] - der["a"] < PARTE_MIN:
            continue
        s = sim_arranque(izq, der) if _acustico_ok(izq, der, 99) else 9.0     # el corte REAL es el que más se parece (0,00-0,05), no el más hondo
        cands.append((s, -pr, izq, der, pr))
    cands.sort(key=lambda z: (z[0] > SIM_MAX, z[0] if z[0] <= SIM_MAX else z[1]))
    for s, _, izq, der, pr in cands:
        ac = s <= SIM_MAX
        if not ac and not con_texto:
            continue
        ps = VP.transcribir_pedacitos(src, peds=[izq, der], m=m, pad=0.02)
        VP.marcar_ruido(ps, G["vocab"] if G else None)
        for q in ps:
            q["src"] = src
        ti = VP._tk(ps[0])
        txt = (not any(q.get("ruido") for q in ps) and _repite(ps[0], ps[1]) and _admite_corto(ps[0], ti, G)
               and _texto_compatible(ps[0], ps[1]))      # «Cápsulas de magnesio | cápsula de vitamina D» (lista del guión, ANG ad7) no es un intento
        solo_audio = ac and (_texto_compatible(ps[0], ps[1]) or s <= SIM_SEGURO) and ((pr >= PROF_PAUSA and s <= SIM_MAX) or (ps[0]["b"] - ps[0]["a"] >= PARTIDO_AUDIO_MIN_S and s <= SIM_PARTIDO))
        if not txt and not solo_audio:
            continue                 # sólo el AUDIO, dentro de un pedacito: una PAUSA real (valle ≥ 25 dB: la sala) o, si el valle es de
            #                          consonante (MADRE ad3: «Sin ca-» ≈ «sin azúcar», valle 14 dB), ≥ 0,5 s y casi igual
        toks = VP._tk(ps[0]) + VP._tk(ps[1])
        if all(VP._tk(q) for q in ps) and _limpia_cola(ps[0], G) and (
                en_guion(_limpia_cola(ps[0], G) + VP._tk(ps[1]), G) or repetido_en_guion(_limpia_cola(ps[0], G), VP._tk(ps[1]), G)):
            continue                 # el guión escribe esa repetición
        ps[0]["sim_corte"], ps[0]["por_texto"] = round(s, 3), bool(txt)
        rec = partir(src, ps[1], m, G, prof + 1, con_texto) if ps[1]["b"] - ps[1]["a"] > 1.0 else None
        return [ps[0]] + (rec if rec else [ps[1]])
    return None


def _limpia_cola(p, G):
    """tokens de un pedacito sin su ÚLTIMO token si es un trozo de palabra cortada (no está en el guión)."""
    t = VP._tk(p)
    if G and t and t[-1] not in G["vocab"] and canon([t[-1]], G)[0] == t[-1]:
        t = t[:-1]
    return t


def _repite(pi, pj):
    """izquierda repite la derecha (para probar un corte DENTRO de un pedacito, donde un error mueve la ventana): las palabras de
    la izquierda son, una por una, las primeras de la derecha (la última puede venir cortada)."""
    ti, tj = VP._tk(pi), VP._tk(pj)
    if not ti or len(ti) > len(tj) + 1:
        return False
    k = sum(1 for x in range(min(len(ti), len(tj))) if VP._tok_igual(ti[x], tj[x]) or (x == len(ti) - 1 and len(ti[x]) >= 3 and tj[x].startswith(ti[x])))
    return k >= max(1, int(0.8 * len(ti) + 0.5))


# ───────────────────────────────────────────────────────────── repetición ACÚSTICA (no depende de lo que Whisper escriba)
_MF = {}


def _mfcc(src, a, b):
    import librosa
    x = VP.audio(src)[int(max(0, a) * SR):int(b * SR)]
    k = (str(src), round(a, 3), round(b, 3))
    if k not in _MF:
        M = librosa.feature.mfcc(y=x.astype(np.float32), sr=SR, n_mfcc=14, n_fft=400, hop_length=160, n_mels=40, fmin=60, fmax=5000)[1:]
        M = (M - M.mean(1, keepdims=True)) / (M.std(1, keepdims=True) + 1e-6)
        if len(_MF) > 400:
            _MF.clear()
        _MF[k] = M
    return _MF[k]


def sim_arranque(pi, pj):
    """distancia ACÚSTICA (DTW sobre MFCC, coseno, normalizada; menor = más parecido) entre TODO el pedacito `pi` y el ARRANQUE
    de `pj`. Un intento repetido da ~0,2-0,4; palabras distintas ~0,5-0,8 (calibrado con la batería)."""
    import librosa
    A = _mfcc(pi["src"], pi["a"], pi["b"])
    dur = pi["b"] - pi["a"]
    B = _mfcc(pj["src"], pj["a"], min(pj["b"], pj["a"] + dur * 1.7 + 0.3))
    if A.shape[1] < 8 or B.shape[1] < 8:
        return 9.0
    D, _ = librosa.sequence.dtw(X=A, Y=B, metric="cosine", subseq=False)
    n = A.shape[1]
    lo, hi = int(n * 0.6), min(B.shape[1], int(n * 1.6))
    if hi <= lo:
        return 9.0
    return float(min(D[-1, j] / (n + j) for j in range(lo, hi)))


def voz_plena(pi):
    """fracción de cuadros de 30 ms con altura tonal (autocorrelación 80-400 Hz) y centroide 250-3000 Hz: voz, no respiración/golpe/vaso."""
    import librosa
    x = VP.audio(pi["src"])[int(pi["a"] * SR):int(pi["b"] * SR)].astype(np.float32)
    if len(x) < 800:
        return 0.0
    n, h = 480, 240
    ok = tot = 0
    for s in range(0, len(x) - n, h):
        f = x[s:s + n] - x[s:s + n].mean()
        e = float((f ** 2).mean())
        if e < 1e-7:
            continue
        ac = np.correlate(f, f, "full")[n - 1:]
        ac = ac / (ac[0] + 1e-12)
        pico = float(ac[40:200].max())              # lag 2,5-12,5 ms
        sp = np.abs(np.fft.rfft(f * np.hanning(n)))
        fr = np.fft.rfftfreq(n, 1 / SR)
        cen = float((sp * fr).sum() / (sp.sum() + 1e-9))
        tot += 1
        ok += (pico > 0.45 and 250 <= cen <= 3000)
    return ok / tot if tot else 0.0


# ───────────────────────────────────────────────────────────── el detector
def _admite_corto(p, ti, G):
    """un intento de ≤ 2 palabras no es un golpe ni una respiración: voz plena, y con guión sin que el guión lo escriba aislado."""
    if len(ti) > 2:
        return True
    if p.get("rel", 0) < REL_MIN_CORTO:
        return False
    if G is None and len("".join(ti)) < 4:
        return False          # sin guión no se distingue «y»/«a» de un ruido: ver `avisos`
    return True


def _texto_compatible(pi, pj):
    """el AUDIO dice «se repite»: el TEXTO no lo contradice. Un pedacito sin texto (o que Whisper había descartado: `rescatado`) pasa;
    si tiene texto, al menos la mitad de sus palabras tienen que ser las primeras de `pj` (con variantes de Whisper). Evita llamar intento a
    una lista («Melisa» / «Vitaminas B12»: R2-LEJO ad1) o a frases en paralelo («15 gotas a la mañana» / «y 15 gotas a la noche»)."""
    ti, tj = VP._tk(pi), VP._tk(pj)
    if not ti or pi.get("rescatado"):
        return True
    ven = tj[:len(ti) + 3]
    esta = lambda t: any(VP._tok_igual(t, v) for v in ven)          # noqa: E731
    ini = ti[:-1]
    if ini and sum(esta(t) for t in ini) < 0.5 * len(ini):
        return False
    u = ti[-1]            # la ÚLTIMA palabra del intento: la misma, o cortada a medias, o corta; una palabra entera DISTINTA = otra frase
    return len(u) <= 3 or esta(u) or any(len(v) >= 3 and v.startswith(u[:3]) for v in ven)


def _acustico_ok(pi, pj, umbral=None):
    """¿el AUDIO de `pi` es una repetición del arranque de `pj`? (Whisper puede haber escrito cualquier cosa o nada)."""
    di, dj = pi["b"] - pi["a"], pj["b"] - pj["a"]
    if di < MIN_PARTE_IZQ or di > dj * 1.15 + 0.3 or "src" not in pi or "src" not in pj:
        return False
    if di < 1.0 and pi.get("rel", 0) < REL_MIN_CORTO:
        return False
    if di < 0.6 and dj < 0.8:
        return False                      # un intento corto se corrige con una FRASE, no con otra palabrita
    um = umbral or SIM_MAX
    if di < ACU_MIN_S:
        um = min(um, SIM_MICRO)            # un «Que-» de 0,2 s: sólo si suena casi igual
    return sim_arranque(pi, pj) <= um


def _cadenas(L, G, corto=True, acustico=True):
    """enlaces i→j (j = i+1, o i+2 con un golpe ≤ 0,6 s en el medio). Entre tomas distintas sólo adyacentes."""
    enlace = {}
    for i in range(len(L) - 1):
        for j in (i + 1, i + 2):
            if j >= len(L):
                continue
            if j == i + 2 and (L[i + 1]["b"] - L[i + 1]["a"] > BLIP or L[i + 1]["seg"] != L[i]["seg"] or L[j]["seg"] != L[i]["seg"]):
                continue
            if L[i]["seg"] == L[j]["seg"] and L[j]["a"] - L[i]["b"] > VP.HUECO_MAX_INTENTO:
                continue
            ti = VP._tk(L[i])
            txt_ok = VP.repite_el_arranque(L[i], L[j], corto)
            if txt_ok and corto and len(ti) <= 2 and not _admite_corto(L[i], ti, G):
                txt_ok = False
            if txt_ok and "src" in L[i] and "src" in L[j] and acustico:
                # el TEXTO no alcanza: tiene que SONAR como el arranque del siguiente. «Sí.» / «Si tu mamá…» (homófonos) y las frases en
                # PARALELO del guión («A la semana uno… / A la semana dos…», R74-h3) tienen texto parecido y audio distinto (≥ 0,36).
                if sim_arranque(L[i], L[j]) > SIM_CORTO_TXT:
                    txt_ok = False
            if not txt_ok and not (acustico and _acustico_ok(L[i], L[j])
                                   and (_texto_compatible(L[i], L[j]) or sim_arranque(L[i], L[j]) <= SIM_SEGURO)):
                continue
            if "src" in L[i] and "src" in L[j] and "sim_corte" not in L[i]:
                L[i]["sim_next"] = round(sim_arranque(L[i], L[j]), 3)
            enlace[i] = j
            break
    out, vistos = [], set()
    for i in sorted(enlace):
        if i in vistos:
            continue
        ch, k = [i], i
        while k in enlace:
            k = enlace[k]
            ch.append(k)
        vistos.update(ch)
        out.append(ch)
    return out


def _ventana(L, ch, k_seg, prev_en_seg):
    """[a0,a1] a sacar en el clip `k_seg` para los intentos de la cadena que viven en ese clip."""
    mios = [c for c in ch[:-1] if L[c]["seg"] == k_seg]       # el último de la cadena es el que QUEDA
    prim, ult = mios[0], mios[-1]
    a0 = (prev_en_seg + 0.03) if prev_en_seg is not None else max(0.0, L[prim]["a"] - 0.3)
    a0 = max(a0, L[prim]["a"] - 0.8)         # nunca más de 0,8 s de aire antes del intento: la ventana no se come frases buenas
    sig = ch[ch.index(ult) + 1]
    if L[sig]["seg"] == k_seg:
        a1 = L[sig]["a"] - 0.06
    else:
        a1 = L[ult]["b"] + 0.03
    return [round(a0, 2), round(a1, 2)]


def detectar(segs, guion=None, m=None, conteo=True, partir_pegados=True):
    G = guion_info(guion) if guion else None
    vocab = G["vocab"] if G else None
    avisos, todos = [], []
    for si, sg in enumerate(segs):
        ps = VP.transcribir_pedacitos(sg["src"], m=m, peds=VP.pedacitos(sg["src"], sg.get("t0"), sg.get("t1"), min_s=MIN_PED))
        VP.marcar_ruido(ps, vocab)
        for p in ps:
            p["seg"] = si
            p["src"] = sg["src"]
            if _tapado(sg.get("removed"), p["a"], p["b"]) >= 0.8:
                p["oculto"] = True          # el job ya lo saca: no se oye
        todos += ps
    # — ¿el guión es el de ESTE audio? Si más del 30 % de los pedacitos «no coinciden con el guión», el guión es otro (pieza mal mapeada,
    #   texto ad-lib): sirve para nada y filtraría voz verdadera como ruido (R2-LEJO ad1: 33 de 44 pedacitos) → se mide sin guión.
    if G and len(todos) >= 6:
        nog = sum(1 for p in todos if p.get("ruido") == "no coincide con el guión")
        if nog / len(todos) > 0.30:
            avisos.append(f"el guión no coincide con el audio ({nog} de {len(todos)} pedacitos): se midió sólo con Whisper + repeticiones "
                          f"(¿guión/n de la pieza equivocado?)")
            G, vocab = None, None
            VP.marcar_ruido(todos, None)
    # — RESCATE: un pedacito que Whisper descartó (sin palabras / alucinó / no coincide con el guión) pero cuyo AUDIO repite el
    #   arranque del siguiente pedacito de voz es un intento fallido («Que la-» que Whisper no escribe), no ruido.
    for k, r in enumerate(todos):
        if not r.get("ruido") or r.get("oculto") or r["b"] - r["a"] < MIN_PED:
            continue
        q = next((x for x in todos[k + 1:] if x["seg"] == r["seg"] and not x.get("oculto") and not x.get("ruido")), None)
        if q is None or q["a"] - r["b"] > 1.5:
            continue
        if _acustico_ok(r, q, SIM_RUIDO):
            r["rescatado"], r["ruido"] = r["ruido"], None
    vivos = [p for p in todos if not p.get("ruido") and not p.get("oculto")]
    cad = cadencia(vivos)
    c_ef = cad or CAD_DEFECTO

    # — H1: pedacitos sospechosos de llevar un intento PEGADO → partir en valles; si las partes forman cadena, reemplazan
    reemplazo = {}
    sin_resolver = []
    if partir_pegados:
        for p in vivos:
            ws = p["words"]
            dur = p["b"] - p["a"]
            if dur < 0.8:
                continue
            esp = fonemas(p["texto"]) / c_ef if p["texto"] else 0
            motivo = None
            if dur > RATIO_DUR * esp + EXTRA_DUR and dur > 1.2:
                motivo = f"dura {dur:.2f} s y su texto pide {esp:.2f} s"
            elif any(w["end"] - w["start"] > PALABRA_ESTIRADA for w in ws):
                w = max(ws, key=lambda w: w["end"] - w["start"])
                motivo = f"palabra «{w['text']}» de {w['end'] - w['start']:.2f} s"
            partes = partir(p["src"], p, m, G, con_texto=bool(motivo))
            if partes:
                for q in partes:
                    q["seg"], q["src"], q["parte"] = p["seg"], p["src"], True
                reemplazo[id(p)] = partes
                continue
            if motivo:
                sin_resolver.append((p, motivo))
    L = []
    for p in vivos:
        L += reemplazo.get(id(p), [p])

    intentos, usados = [], set()

    def _prev_fin(idx):
        """fin de la voz anterior en el mismo clip (cualquier pedacito, aun el que Whisper descartó: una respiración antes del intento
        no es una frase que cuidar, pero tampoco hay que arrancar la ventana 15 s antes — R2-LEJO ad1 salió 37,5-53,4 s)."""
        p = L[idx]
        previos = [q["b"] for q in todos if q is not p and q["seg"] == p["seg"] and not q.get("oculto") and q["b"] <= p["a"] + 1e-6
                   and id(q) not in {id(L[u]) for u in usados}]
        return max(previos) if previos else None

    # — 1. CADENAS (con el veto del guión)
    for ch in _cadenas(L, G):
        toks = []
        for c in ch[:-1]:
            toks += _limpia_cola(L[c], G)
        toks += VP._tk(L[ch[-1]])
        if all(VP._tk(L[c]) and _limpia_cola(L[c], G) for c in ch) and (en_guion(toks, G) or all(
                repetido_en_guion(_limpia_cola(L[a], G), VP._tk(L[b]), G) for a, b in zip(ch[:-1], ch[1:]))):
            continue            # el guión lo ESCRIBE así (repetición a propósito)
        for c in ch:
            usados.add(c)
        for k_seg in sorted({L[c]["seg"] for c in ch[:-1]}):
            mios = [c for c in ch[:-1] if L[c]["seg"] == k_seg]
            if not mios:
                continue
            a0, a1 = _ventana(L, ch, k_seg, _prev_fin(mios[0]))
            if a1 <= a0:
                continue
            q = L[ch[-1]]
            intentos.append({"seg": k_seg, "sacar": [a0, a1], "via": "cadena" + (" (partido)" if any(L[c].get("parte") for c in ch) else ""),
                             "intentos": [(L[c]["a"], L[c]["b"], L[c]["texto"]) for c in mios],
                             "sim": [L[c].get("sim_corte", L[c].get("sim_next")) for c in mios],
                             "queda": (q["a"], q["b"], q["texto"]) if q["seg"] == k_seg else None})

    # — 2. TEXTO: el pedacito (transcripción aislada) repite un n-grama
    for idx, p in enumerate(L):
        if idx in usados or p.get("parte"):
            continue
        r = repeticion_interna(p["words"])
        if not r:
            continue
        i0, Ln, occ = r
        ws = p["words"]
        ult = occ[-1]
        toks = [t for w in ws[i0:ult + Ln] for t in VP._norm_txt(w["text"])]
        if en_guion(toks, G) or (G is None and Ln < 3):      # sin guión no hay veto: sólo un n-grama de ≥ 3 palabras («en la» / «los audífonos» se repiten solos)
            continue
        a_ini = ws[i0]["start"]
        if "src" in p:
            # el texto repite; ¿el AUDIO también? (frases en paralelo del guión: «2 gotas debajo de la lengua y 2 gotas debajo de la nariz»;
            # R74-h3: las marcas de tiempo de Whisper no cierran —la «última» palabra arranca después del fin del pedacito—: sin audio
            # medible no se llama intento)
            a2 = ws[ult]["start"]
            if not (a2 - a_ini > 0.3 and p["b"] - a2 > 0.3):
                continue
            if sim_arranque({"src": p["src"], "a": a_ini, "b": a2 - 0.02}, {"src": p["src"], "a": a2, "b": p["b"]}) > SIM_CORTO_TXT:
                continue
        prev = ws[i0 - 1]["end"] + 0.02 if i0 > 0 else ((_prev_fin(idx) + 0.03) if _prev_fin(idx) is not None else max(0.0, p["a"] - 0.3))
        a0 = round(prev, 2)
        a1 = round(ws[ult]["start"] - 0.06, 2)
        if a1 <= a0:
            continue
        usados.add(idx)
        intentos.append({"seg": p["seg"], "sacar": [a0, a1], "via": "texto",
                         "intentos": [(round(a_ini, 2), round(ws[ult - 1]["end"], 2), " ".join(w["text"] for w in ws[i0:ult]))],
                         "queda": (round(ws[ult]["start"], 2), p["b"], " ".join(w["text"] for w in ws[ult:]))})

    # — 4. CONTEO: 4-grama que está más veces en el audio que en el guión
    if conteo and G:                         # sin guión no hay con qué comparar (R74-h3: «2 gotas debajo de la lengua / …de la nariz» en paralelo)
        n = 4
        flujo = []                           # (token canónico, idx de L, start, end)
        for idx, p in enumerate(L):
            for w in p["words"]:
                for t in VP._norm_txt(w["text"]):
                    flujo.append((canon([t], G)[0], idx, w["start"], w["end"]))
        toks = [f[0] for f in flujo]
        gt = G["toks"] if G else []
        vistos_g = {}
        for i in range(len(toks) - n + 1):
            g = tuple(toks[i:i + n])
            vistos_g.setdefault(g, []).append(i)
        for g, pos in vistos_g.items():
            if len(pos) < 2:
                continue
            cg = sum(1 for i in range(len(gt) - n + 1) if tuple(gt[i:i + n]) == g) if G else 1
            if G and cg == 0:
                continue            # el guión no tiene ese 4-grama: es una variante de Whisper o una morcilla, no un intento
            sobran = len(pos) - cg
            if sobran <= 0:
                continue
            for i in pos[:sobran]:
                idx = flujo[i][1]
                if idx in usados or any(intentos_solapa(x, L[idx], flujo[i][2], flujo[i + n - 1][3]) for x in intentos):
                    continue
                nxt = next((q for q in pos if q > i), None)
                a0 = round(flujo[i][2] - 0.02, 2)
                a1 = round((flujo[nxt][2] - 0.06) if (nxt is not None and L[flujo[nxt][1]]["seg"] == L[idx]["seg"]) else flujo[i + n - 1][3] + 0.03, 2)
                intentos.append({"seg": L[idx]["seg"], "sacar": [a0, a1], "via": f"conteo ({n}-grama «{' '.join(g)}» ×{len(pos)} en el audio, ×{cg} en el guión)",
                                 "aprox": True, "intentos": [(a0, a1, " ".join(g))], "queda": None})
                usados.add(idx)

    for p, motivo in sin_resolver:
        if not any(x["seg"] == p["seg"] and x["sacar"][0] - 0.3 <= p["b"] and p["a"] <= x["sacar"][1] + 0.3 for x in intentos):
            avisos.append(f"pedacito {p['a']:.2f}-{p['b']:.2f} s (clip {p['seg']}) {motivo}: partido en valles, sin intento repetido «{p['texto'][:50]}»")
    # LÍMITE NOMBRADO: una palabrita suelta (0,2-0,9 s) justo antes de una frase que NO suena como su arranque (p. ej. el RESTO de un
    # intento al que un `removed` le dejó sólo la cola) no se puede llamar intento sin falsas alarmas («Sí.» legítimos): se cuentan.
    cortos = []
    for idx in range(len(L) - 1):
        p, q = L[idx], L[idx + 1]
        if (p["seg"] == q["seg"] and MIN_PED <= p["b"] - p["a"] < 0.9 and p.get("rel", 0) >= REL_MIN_CORTO and 0 < q["a"] - p["b"] <= 1.5
                and q["b"] - q["a"] >= 0.8 and not (p["texto"] or "").strip().endswith((".", "?", "!", "…"))     # una oración completa no es un resto
                and not any(intentos_solapa(x, p, p["a"], p["b"]) for x in intentos)):
            cortos.append((p["seg"], round(p["a"], 2), (p["texto"] or "").strip()[:18]))
    if cad is None:
        avisos.append("cadencia no medible (pocas frases largas): se usó 13 fon/s para el criterio de duración")
    return {"intentos": sorted(intentos, key=lambda x: (x["seg"], x["sacar"][0])), "avisos": avisos, "peds": todos, "cad": cad, "cortos": cortos,
            "n_ruido": sum(1 for p in todos if p.get("ruido")), "n_vivos": len(vivos)}


def intentos_solapa(x, p, a, b):
    return x["seg"] == p["seg"] and x["sacar"][0] - 0.2 <= b and a <= x["sacar"][1] + 0.2


def main():
    a = sys.argv[1:]
    if not a or a[0].startswith("--"):
        print(__doc__)
        return 2

    def val(f):
        return a[a.index(f) + 1] if f in a else None
    g = Path(val("--guion")).read_text(encoding="utf-8") if val("--guion") else None
    t0, t1 = val("--t0"), val("--t1")
    r = detectar([{"src": a[0], "t0": float(t0) if t0 else None, "t1": float(t1) if t1 else None}], g)
    for x in r["intentos"]:
        print(f"INTENTO [{x['via']}] sim {x.get('sim')} sacar {x['sacar'][0]:.2f}-{x['sacar'][1]:.2f}: " + " | ".join(t for _, _, t in x["intentos"])
              + (f"  → queda «{x['queda'][2][:50]}»" if x["queda"] else ""))
    for v in r["avisos"]:
        print("aviso:", v)
    print(f"{len(r['intentos'])} intento(s) · cadencia {r['cad']} · {r['n_vivos']} pedacitos, {r['n_ruido']} de ruido")
    return 1 if r["intentos"] else 0


if __name__ == "__main__":
    sys.exit(main())
