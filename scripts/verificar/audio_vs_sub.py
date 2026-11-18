# -*- coding: utf-8 -*-
"""Gate `audio_vs_sub`: lo que DICE el audio del entregable contra lo que MUESTRA el subtítulo quemado. NO declarable.

    python -P scripts/verificar/audio_vs_sub.py <T> <pieza>                         # el entregable + edit/master.ass
    python -P scripts/verificar/audio_vs_sub.py <T> <pieza> --video <mp4> [--ass <master.ass>]   # otro final / otra versión

rc 0 = verde o no aplica (pieza `sin_voz`, sin master.ass, audio sin voz) · rc 1 = ROJO (el sub muestra palabras que el
audio no dice). Líneas rojas «!! AUDIO≠SUB t=…».

⛔ POR QUÉ EXISTE (18-11, H77 ad3 V2, Leandro: «"entonces les respondimos así" se escucha mal»): el clip OFERTA-1 decía
«les respondo. Mirá todo lo que trajimos» y el editor puso en el job el `fix` «respondo» → «respondimos así» para que el sub
dijera el GUIÓN. `subs_vs_guion` (sub contra guión) quedó verde justamente por eso; `coherencia` (audio contra guión) dio
rojo pero es declarable y quedó «aceptado». Ningún control NO declarable comparaba el AUDIO con el SUB.
El `fix` del job es para lo que Whisper ESCRIBE mal; si cambia lo que se DICE, el arreglo es otra toma (o sacar el fix).

QUÉ COMPARA (sin prompt: lo que se oye, no lo que se espera)
  · AUDIO = el entregable transcripto por `coherencia.transcribir_entregable` (Whisper medium SIN prompt, misma caché por
    audio que `coherencia`: en el cierre completo ya está transcripto) → `coherencia.oido` (sin alucinaciones) →
    `coherencia.norm_tokens` (número en cifra canónica, sin tildes ni puntuación; «5» «.000» de Whisper se juntan antes).
  · SUB = `subs_vs_guion.leer_ass(master.ass)` (lo que se quema: Sub + Preset que lo reemplaza) → los mismos tokens.
  · Alineación `SequenceMatcher`. Lo que el audio dice y el sub NO muestra NO cuenta (ocultar_sub, cartel, relleno).
    Lo que el sub muestra distinto o de más es CANDIDATO si es palabra de contenido, número, o una palabra REPETIDA
    pegada a sí misma («para para», «lados. lados»); no lo es si suena igual (misma clave `coherencia.fonetica`,
    `coherencia_equivalencias.json`, ≤ 2 letras de distancia en palabras de 5+, juntas/partidas «o slim» = «oslim»).
  · Cada candidato se CONFIRMA re-transcribiendo el tramo AISLADO (`coherencia.texto_aislado`, ≥ 2 s; regla FOUNDER §3:
    un hueco no se juzga con el pase largo). ROJO si el tramo aislado dice la palabra MENOS veces que el sub la muestra.

APAGADO: no hay clave en `_edicion.json` (es NO declarable). Pieza sin voz → `"sin_voz": true`. Para un falso rojo de
Whisper que se repite: la palabra a `coherencia_equivalencias.json` (clave = la del sub, valor = lo que Whisper escribe).

RESTAR: no se extendió `subs_vs_guion` (compara sub contra GUIÓN y no transcribe); se reusan de `coherencia.py`
`transcribir_entregable`/`oido`/`norm_tokens`/`fonetica`/`equivalencias`/`texto_aislado` (este último separado de
`dicho_aislado` el 18-11 para esto) y `subs_vs_guion.leer_ass`. ALINEAR: copié la resolución del entregable y el
`sin_voz` de `coherencia.revisar`. Consumidor: `cierre_pieza.py` (cierre completo, carril GPU). Test:
`scripts/verificar/test_audio_vs_sub.py`.
"""
import json
import re
import sys
from difflib import SequenceMatcher
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
for _p in (str(AQUI), str(EDIC)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import coherencia as CO  # noqa: E402
import subs_vs_guion as SVG  # noqa: E402
from _ruta import entregable as _entregable, entregable_proy as _entregable_proy, tanda as _tanda  # noqa: E402

# palabras que solas no cambian lo que se dice (normalizadas: sin tildes). Una de éstas sólo es candidata REPETIDA.
STOP = set("""a al ante con contra de del desde en entre hacia hasta para por sin sobre tras el la las los lo le les un una
uno unos unas y e o u ni que q se me te nos mi mis tu tus su sus es son fue ser era hay ha he han no si ya pero mas muy tan
como cuando donde eh ah mm mmm este esta esto estos estas ese esa eso esos esas yo vos pa""".split())
MAX_OP = 60            # tokens por lado de un tramo distinto que se emparejan palabra a palabra (más = se toman todos)


# ───────────────────────────────────────────────────────────── tokens

def _unir_miles(words):
    """Whisper parte los miles: «5» + «.000» → «5.000» (si no, «.000» queda «cero»)."""
    out = []
    for w in words:
        t = w["text"].strip()
        if out and re.fullmatch(r"[.,]\d{3}\b.*", t) and re.search(r"\d$", out[-1]["text"].strip()):
            out[-1] = {**out[-1], "text": out[-1]["text"].rstrip() + t, "end": w["end"]}
        else:
            out.append(dict(w))
    return out


def tokens_audio(words):
    """words de `transcribir_entregable` → [(norm, t, dur, crudo)]."""
    return [(n, s, max(0.0, e - s), raw) for n, s, e, raw in CO.oido(_unir_miles(words))]


def tokens_sub(items):
    """[(palabra, t, dur)] de `subs_vs_guion.leer_ass` → [(norm, t, dur, crudo)]."""
    return [(n, t, d, w) for w, t, d, *_ in items for n in CO.norm_tokens(w)]


def _norm_texto(texto):
    return CO.norm_tokens(re.sub(r"(\d)\s+([.,]\d{3}\b)", r"\1\2", texto or ""))


# ───────────────────────────────────────────────────────────── «suena igual»

@lru_cache(maxsize=None)
def _lev(a, b):
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


@lru_cache(maxsize=None)
def igual(a, b):
    """¿Whisper pudo escribir `a` donde se dice `b`? Números: exactos. Si no: misma fonética, equivalencia declarada, o
    ≤ 2 letras de distancia (palabras de 6+: «mientras» = «mentra»), ≤ 1 (de 4-5: «todos» ≠ «lados»). NO
    `coherencia.parecido` (ratio): «respondo» ↔ «respondimos» da 0,84."""
    if a == b:
        return True
    if any(c.isdigit() for c in a + b):
        return False
    eq = CO.equivalencias()
    if b in eq.get(a, ()) or a in eq.get(b, ()):
        return True
    fa, fb = CO.fonetica(a), CO.fonetica(b)
    if fa == fb:
        return True
    n = min(len(fa), len(fb))
    return _lev(fa, fb) <= (2 if n >= 6 else 1 if n >= 4 else 0)


def _explicados(a, s):
    """Índices de `s` (sub) que se explican con `a` (audio) en orden: 1:1, 2:1 («o slim» = «oslim») o 1:2."""
    if len(a) > MAX_OP or len(s) > MAX_OP:
        return set()

    @lru_cache(maxsize=None)
    def f(i, j):
        if i >= len(a) or j >= len(s):
            return 0, ()
        best = max(f(i + 1, j), f(i, j + 1), key=lambda x: x[0])
        if igual(a[i], s[j]):
            n, m = f(i + 1, j + 1)
            best = max(best, (n + 1, (j,) + m), key=lambda x: x[0])
        if i + 1 < len(a) and igual(a[i] + a[i + 1], s[j]):
            n, m = f(i + 2, j + 1)
            best = max(best, (n + 1, (j,) + m), key=lambda x: x[0])
        if j + 1 < len(s) and igual(a[i], s[j] + s[j + 1]):
            n, m = f(i + 1, j + 2)
            best = max(best, (n + 2, (j, j + 1) + m), key=lambda x: x[0])
        return best
    return set(f(0, 0)[1])


def _relevante(S, j):
    w = S[j][0]
    if any(c.isdigit() for c in w):
        return True
    if (j > 0 and S[j - 1][0] == w) or (j + 1 < len(S) and S[j + 1][0] == w):
        return True          # repetida pegada a sí misma: «para para» (el sub la quema dos veces)
    return len(w) >= 2 and w not in STOP


# ───────────────────────────────────────────────────────────── candidatos y confirmación

def candidatas(A, S):
    """Tramos donde el sub muestra palabras que el audio (pase largo) no dice → [{i1,i2,j1,j2,js,relevantes,t}]."""
    a, s = [x[0] for x in A], [x[0] for x in S]
    out = []
    for op, i1, i2, j1, j2 in SequenceMatcher(None, a, s, autojunk=False).get_opcodes():
        if op in ("equal", "delete"):
            continue
        ao, so = a[i1:i2], s[j1:j2]
        if ao and len(ao) <= 4 and len(so) <= 4 and igual("".join(ao), "".join(so)):
            continue                                   # «aparezcan» = «aparezca en», «gingoviloba» = «ginkgo biloba»
        exp = _explicados(tuple(ao), tuple(so)) if ao else set()
        js = [j1 + k for k in range(len(so)) if k not in exp and _relevante(S, j1 + k)]
        if js:
            out.append({"i1": i1, "i2": i2, "j1": j1, "j2": j2, "js": js, "relevantes": [S[j][0] for j in js],
                        "t": S[js[0]][1], "audio": " ".join(ao), "sub": " ".join(so)})
    return out


def _cuenta(w, toks):
    n, k = 0, 0
    while k < len(toks):
        if igual(toks[k], w):
            n, k = n + 1, k + 1
        elif k + 1 < len(toks) and igual(toks[k] + toks[k + 1], w):
            n, k = n + 1, k + 2
        else:
            k += 1
    return n


def confirmar(c, A, S, src, dur, aislado=None):
    """Re-transcribe AISLADO el hueco del audio donde va el tramo (≥ 2 s) → True (ROJO) si alguna palabra relevante se oye
    menos veces de las que el sub la muestra (cuenta en el tramo ± 1 palabra: «lados. lados» = 2)."""
    aislado = aislado or CO.texto_aislado
    i1, i2 = c["i1"], c["i2"]
    ini = A[i1 - 1][1] + A[i1 - 1][2] if i1 > 0 else 0.0
    fin = A[i2][1] if i2 < len(A) else (dur or (A[-1][1] + A[-1][2] if A else 0.0))
    ini = max(0.0, min(ini, S[c["j1"]][1]) - 0.1)
    fin = max(fin, S[c["j2"] - 1][1] + S[c["j2"] - 1][2]) + 0.1
    if dur:
        fin = min(fin, dur)
    texto, wi, wf = aislado(src, ini, fin)
    oidas = _norm_texto(texto)
    vecinas = [x[0] for x in S[max(0, c["j1"] - 1):c["j2"] + 1]]
    contexto = {x[0] for x in S[max(0, c["j1"] - 8):c["j2"] + 8]}
    rojas = []
    for w in dict.fromkeys(c["relevantes"]):
        muestra = _cuenta(w, vecinas)
        # lo oído que ES otra palabra del sub de alrededor no cuenta como ésta («todos» no es un 2.º «lados»)
        if _cuenta(w, [o for o in oidas if o == w or o not in contexto - {w}]) < muestra:
            rojas.append(w)
    c.update({"oido": (texto or "").strip(), "ventana": (round(wi, 2), round(wf, 2)), "rojas": rojas})
    return bool(rojas)


# ───────────────────────────────────────────────────────────── la pieza

def _fixes(edir):
    try:
        return json.loads((edir / "job.json").read_text(encoding="utf-8")).get("fix") or {}
    except (OSError, ValueError):
        return {}


def _pista_fix(w, fixes):
    for k, v in fixes.items():
        if any(igual(w, x) for x in CO.norm_tokens(str(v))) and not any(igual(w, x) for x in CO.norm_tokens(str(k))):
            return f"viene del `fix` «{k}» → «{v}» del job: el fix es para lo que Whisper ESCRIBE mal, no para cambiar lo que se dice"
    return ""


def revisar(T, pieza, video=None, ass=None, lineas=None):
    """→ (rc, rojos). `lineas` (lista) recibe el informe."""
    lineas = lineas if lineas is not None else []
    Tdir = _tanda(T)
    cfg = {}
    if (Tdir / "_edicion.json").exists():
        cfg = json.loads((Tdir / "_edicion.json").read_text(encoding="utf-8"))
    c = cfg.get(pieza, {})
    from scripts.comun.tipo_pieza import sin_voz as _sin_voz
    if _sin_voz(cfg, pieza):
        lineas.append(f"OK audio_vs_sub NO APLICA {Tdir.name} {pieza}: pieza `sin_voz`")
        return 0, []
    edir = Tdir / pieza / "edit"
    ass = Path(ass) if ass else edir / "master.ass"
    if not ass.exists():
        lineas.append(f"OK audio_vs_sub NO APLICA {Tdir.name} {pieza}: sin {ass.name} (sin subtítulo quemado)")
        return 0, []
    nom = c.get("pieza") or c.get("nombre")
    src = Path(video) if video else _entregable_proy(Tdir, pieza)
    if not video and not src.exists() and nom and not c.get("pieza"):
        _viejo = _entregable(Tdir.name, pieza, f"{Tdir.name}-{nom}")
        src = _viejo if _viejo.exists() else src
    if not src.exists():
        lineas.append(f"!! audio_vs_sub: no existe el entregable {src}")
        return 1, [{"t": 0.0, "relevantes": [], "falta": str(src)}]
    words, dur, how = CO.transcribir_entregable(src)
    A = tokens_audio(words)
    if len(A) < 3:
        lineas.append(f"OK audio_vs_sub NO APLICA {Tdir.name} {pieza}: el audio no tiene voz ({len(A)} palabras)")
        return 0, []
    S = tokens_sub(SVG.leer_ass(ass))
    cands = candidatas(A, S)
    rojos = [x for x in cands if confirmar(x, A, S, src, dur)]
    pie = f"{src.name} · {ass.name} · audio {len(A)} / sub {len(S)} palabras · {len(cands)} duda(s) re-oída(s) · {how}"
    if not rojos:
        lineas.append(f"OK audio_vs_sub: el sub muestra lo que se oye — {Tdir.name} {pieza} · {pie}")
        return 0, []
    fixes = _fixes(edir)
    for x in rojos:
        pista = next((p for p in (_pista_fix(w, fixes) for w in x["rojas"]) if p), "")
        lineas.append(f"!! AUDIO≠SUB t={x['t']:.2f}: el sub muestra «{x['sub']}» y el audio dice «{x['audio'] or '—'}» · "
                      f"«{' '.join(x['rojas'])}» no se oye (tramo aislado {x['ventana'][0]:.2f}-{x['ventana'][1]:.2f}: "
                      f"«{x['oido'][:90]}»)" + (f" · {pista}" if pista else ""))
    lineas.append(f"ROJO audio_vs_sub: {len(rojos)} tramo(s) donde el sub no dice lo que se oye — {Tdir.name} {pieza} · {pie}"
                  " → otra toma, o el sub/`fix` como se oye (NO declarable)")
    return 1, rojos


def soltar():
    CO.soltar_gpu()


def main(a):
    if len(a) < 2 or a[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    video = ass = None
    for flag in ("--video", "--ass"):
        if flag in a:
            i = a.index(flag)
            if flag == "--video":
                video = a[i + 1]
            else:
                ass = a[i + 1]
            a = a[:i] + a[i + 2:]
    lineas = []
    try:
        rc, _ = revisar(a[0], a[1], video=video, ass=ass, lineas=lineas)
    finally:
        soltar()
    for l in lineas:
        print(l)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
