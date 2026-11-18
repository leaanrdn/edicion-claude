# -*- coding: utf-8 -*-
"""keywords_auto.py — P2a KEYWORDS-CLAVE (XCEPTION 17-11): pinta de COLOR en el subtítulo SÓLO las palabras CLAVE del
mensaje (el dolor nombrado, el producto, la cifra que importa, el remate) que eligió QUIEN LEYÓ EL GUIÓN (anclas), con
`palabras_estilo` de subs.py (lo que ya existe; subs.py no se toca). Es SUBTÍTULO BÁSICO (REFORMA 17-11).

Regla: reglas/SUBS-CARTELES-OVERLAYS.md § «⛔⛔ PALABRA DE COLOR EN EL SUB = sólo palabras CLAVE» (Leandro 17-11: «También
spameas en la muestra de keywords. Se colorea palabras clave, no una por bloque»): NUNCA por densidad ni cuota; la cantidad
sale del guión; una misma palabra no se colorea cada vez que aparece. Mismo criterio que § ZOOM = LO QUE SE DICE. La versión
«1 por bloque en ≈60 %» quedó RECHAZADA: scripts/plan/_viejos/keywords_auto.rechazado-1711.py.

    python -P scripts/plan/keywords_auto.py <T> <adN> --palabra Mentra --palabra "pitido@nace en unas venitas" [--escribir]
    python -P scripts/plan/keywords_auto.py <T> <adN> --sugerir                 (imprime candidatas con su oración; nunca escribe)
    python -P scripts/plan/keywords_auto.py <T> <adN> --segun-edicion --escribir (anclas de _edicion.json[adN].keywords)
    python -P scripts/plan/keywords_auto.py <T> <adN> --quitar                  (saca sólo las entradas propias)
    ... [--color amarillo] [--muestra [MP4] [--tramo S E]]

- ANCLAS: `--palabra X` (repetible; «X@fragmento de la oración» desambigua) o `_edicion.json[adN].keywords` =
  {"palabras": ["Mentra", {"por": "pitido", "en": "nace en unas venitas"}, …], "color": "amarillo"}. La CLI manda sobre el
  _edicion.json. Sin anclas → AVISO y no escribe nada (no hay elección automática).
- BÚSQUEDA en el timeline del sub (normalizada: sin tildes/mayúsculas/puntuación; «Ginkgo Biloba» = las dos palabras
  seguidas): no está → ERROR rc 2 con candidatas parecidas; aparece varias veces → SÓLO la 1.ª visible (o la de la oración
  que contiene `en`), nunca todas; `en` que no coincide → ERROR con las oraciones donde sí está. Palabra a la que Whisper le
  dio el mismo inicio que la anterior (subs.py pintaría la otra) → ERROR. Ocurrencia en tramo oculto/preset → AVISO, se omite.
- FRENO anti-spam (no objetivo): más de ~1 palabra de color cada `freno_oraciones_por_ancla` oraciones → AVISO, escribe igual.
- BLOQUES/PALABRAS = los de subs.py MISMO: se ejecuta subs.py (SUBS_SIN_QUEMAR=1) sobre una copia del edit/ en %TEMP% y se
  leen sus globales (`chunks`, `words`, `disp`, `_SE`, `_PID`, `_OCU`): mismo `s` y misma vara de enganche (la palabra más
  cercana, tolerancia 0,06) que usa subs.py para `palabras_estilo`. No se reimplementa el partido.
- ESCRIBE (sólo con --escribir) `palabras_estilo: [{"s", "color", "_palabra", "_ancla", "_origen": "keywords_auto"}]` en
  edit/job.json (subs.py ignora las claves «_»; mismo fin de línea). Las entradas que ya estaban (`palabras_estilo`/`colores`
  sin `_origen`) NO se pisan ni se duplican. Re-correr = idempotente; --quitar saca sólo las propias. Los `s` cambian con cada
  build: correrlo DESPUÉS del sync de editar.py y ANTES de subs.py (si `_edicion.json[adN]` trae `palabras_estilo`, el sync
  las vuelve a pisar).
- NO APLICA (AVISO, rc 0, no escribe): k-bold (estilos 4/5, `karaoke_caja`: no admite acento en el sub). Karaoke → AVISO (la
  palabra activa manda) pero escribe. Palabra por encuadre: aplica (la palabra clave sale sola y en color).
- PALETA (SUBS § PALETA: 1 base + ≤2 acentos, uno domina): `#hex` del cartel en `_edicion.json[adN]` + colores que ya estaban +
  karaoke + el nuevo. Más de `max_acentos` → ROJO rc 1, no escribe.
- --sugerir: candidatas por clase (producto · dolor/tema · cifra · remate = últimas 2 oraciones · peso; dentro de la clase,
  el orden de las regex de keywords.json), cada una con cuántas veces aparece y su oración. Sólo imprime y NO propone una
  lista: las anclas las elige quien lee el guión.
- --muestra [MP4]: el tramo (--tramo S E; default ~11 s desde la 1.ª ancla) ANTES y DESPUÉS en secuencia, subs quemados por
  subs.py real sobre av_nosubs.mp4 con su audio, etiqueta Poppins abajo, h264 main 4.0 yuv420p 720×1280 +faststart, aac.

Forma copiada de: scripts/plan/variedad_tanda.py (DEC = scripts/comun/decisiones/*.json, `familia_hex`/`bgr_a_hex`
importados, códigos de salida), scripts/artifact/aplicar_editor.py `colores_job` (entrada {s, color, _palabra}), editar.py
`es_kbold` y la escritura del job (json indent 1), muestra_subs.py (subs.py sin quemar + ffmpeg `subtitles=` con fontsdir).
Códigos de salida: 0 plan/escrito/aviso/no aplica/no pedido/sugerir · 1 ROJO (paleta) · 2 falta tanda/pieza/archivo, subs.py
no corrió, color ilegible o ancla no encontrada/ambigua.
Test: scripts/verificar/test_keywords_auto.py
"""
import argparse
import difflib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass

EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
DEC = EDIC / "scripts" / "comun" / "decisiones"
KW = json.loads((DEC / "keywords.json").read_text(encoding="utf-8"))
SKILL = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll")
SUBS = SKILL / "subs.py"
ORIGEN = "keywords_auto"
KBOLD_ESTILOS = ("4", "5")                      # = editar.KBOLD_ESTILOS
MUESTRA_DEF = DL / "MUESTRA-XC-P2a-keywords-clave.mp4"
POPPINS = EDIC / "fonts" / "Poppins" / "Poppins-SemiBold.ttf"
sys.path.insert(0, str(EDIC / "scripts" / "plan"))
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
from variedad_tanda import bgr_a_hex, familia_hex  # noqa: E402

STOP = {w.lower() for w in KW["stopwords"]}
DEBIL = {w.lower() for w in KW["debiles"]}
PREF = [re.compile(p) for p in KW["preferidas"]]
PROD = [re.compile(p) for p in KW.get("producto", [])]
PUNT = ".,¿?¡!:;\"“”«»…()[]'"
FIN_ORACION = (".", "?", "!", "…")
CLASES = ("producto", "dolor/tema", "cifra", "remate", "peso")


# ------------------------------------------------------------------ texto
def limpio(t):
    return str(t or "").strip().strip(PUNT).strip().lower()


def norm(t):
    s = unicodedata.normalize("NFD", limpio(t)).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", s)


def visto(t):
    """la palabra como se ve (sin la puntuación de los bordes)."""
    return str(t or "").strip().strip(PUNT).strip()


def preferida(t):
    w = limpio(t)
    return bool(w) and any(p.search(w) for p in PREF)


def de_producto(t):
    w = limpio(t)
    return bool(w) and any(p.search(w) for p in PROD)


def es_candidata(t):
    """palabra de peso (no stopword/débil/-mente, ≥ min_letras) o preferida; nunca con cifra."""
    w = limpio(t)
    if not w or any(ch.isdigit() for ch in w) or " " in w:
        return False
    if preferida(w):
        return True
    if w in STOP or w in DEBIL or w.endswith("mente"):
        return False
    return sum(ch.isalpha() for ch in w) >= int(KW.get("min_letras", 4))


def puntaje(t):
    w = limpio(t)
    if preferida(w):
        return 3.0 + min(len(w), 12) / 100
    return 1.0 + min(len(w), 12) / 24


# ------------------------------------------------------------------ job
def es_kbold(jj):
    """k-bold = estilo «4»/«5»/«*bold*» o `karaoke_caja` en el job (copiada de editar.es_kbold)."""
    est = str(jj.get("estilo"))
    return est in KBOLD_ESTILOS or "bold" in est.lower() or bool(jj.get("karaoke_caja"))


def leer_job(jp):
    raw = Path(jp).read_bytes()
    return raw, json.loads(raw)


def escribir_job(jp, jj, raw_antes):
    """json indent 1 como editar.py, con el fin de línea y el cierre que ya tenía el archivo (CRLF se respeta)."""
    eol = "\r\n" if b"\r\n" in raw_antes else "\n"
    txt = json.dumps(jj, ensure_ascii=False, indent=1).replace("\n", eol)
    if raw_antes.endswith(b"\n"):
        txt += eol
    Path(jp).write_bytes(txt.encode("utf-8"))


def propias(e):
    return isinstance(e, dict) and e.get("_origen") == ORIGEN


def sin_propias(jj):
    out = dict(jj)
    quedan = [e for e in (jj.get("palabras_estilo") or []) if not propias(e)]
    if quedan:
        out["palabras_estilo"] = quedan
    else:
        out.pop("palabras_estilo", None)
    return out


# ------------------------------------------------------------------ bloques (subs.py mismo)
def bloques_sub(ed, job=None, dest=None):
    """Ejecuta subs.py (SUBS_SIN_QUEMAR=1) sobre una COPIA de `ed` (los *.json + fonts/) y devuelve sus bloques.
    `job` = dict que reemplaza al job.json de la copia; `dest` = carpeta de trabajo que se conserva (para la muestra)."""
    ed = Path(ed)
    jj = dict(job if job is not None else json.loads((ed / "job.json").read_bytes()))
    jj.setdefault("root", str(ed.parent))          # subs lee <root>/../_edicion.json (carteles sobre split): el de la pieza
    base = Path(dest) if dest else Path(tempfile.mkdtemp(prefix="kw_auto_"))
    te = base / "edit"
    ns = {"__name__": "__subs_keywords_auto__", "__file__": str(SUBS)}
    argv0, env0 = sys.argv[:], os.environ.get("SUBS_SIN_QUEMAR")
    buf, rc = io.StringIO(), 0
    try:
        te.mkdir(parents=True, exist_ok=True)
        for f in ed.glob("*.json"):
            shutil.copy2(f, te / f.name)
        if (ed / "fonts").is_dir():
            shutil.copytree(ed / "fonts", te / "fonts", dirs_exist_ok=True)
        (te / "job.json").write_text(json.dumps(jj, ensure_ascii=False, indent=1), encoding="utf-8")
        sys.argv = [str(SUBS), str(te / "job.json")]
        os.environ["SUBS_SIN_QUEMAR"] = "1"
        with redirect_stdout(buf), redirect_stderr(buf):
            exec(compile(SUBS.read_text(encoding="utf-8"), str(SUBS), "exec"), ns)  # noqa: S102
    except SystemExit as e:
        rc = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
        if not isinstance(e.code, (int, type(None))):
            buf.write(str(e.code))
    except Exception as e:  # noqa: BLE001
        rc = 1
        buf.write(f"\n{type(e).__name__}: {e}")
    finally:
        sys.argv = argv0
        if env0 is None:
            os.environ.pop("SUBS_SIN_QUEMAR", None)
        else:
            os.environ["SUBS_SIN_QUEMAR"] = env0
        ass = (te / "master.ass").read_text(encoding="utf-8") if (te / "master.ass").exists() else ""
        if not dest:
            shutil.rmtree(base, ignore_errors=True)
    if "chunks" not in ns or "_SE" not in ns:
        raise RuntimeError(f"subs.py no llegó a partir los bloques (rc {rc}):\n{buf.getvalue()[-800:]}")
    words, disp, SE = ns["words"], ns["disp"], ns["_SE"]
    PID, OCU = ns.get("_PID") or {}, ns.get("_OCU") or []
    bloques = []
    for n, c in enumerate(ns["chunks"]):
        t0, t1 = float(SE[n][0]), float(SE[n][1])
        tapado = sum(max(0.0, min(t1, b) - max(t0, a)) for a, b in OCU)
        texto = " ".join(str(disp[j]) for j in c)
        bloques.append({"n": n, "idx": list(c), "texto": texto, "t0": t0, "t1": t1,
                        "visible": c[0] not in PID and tapado < 0.8 * max(1e-3, t1 - t0),
                        "cifra": any(ch.isdigit() for ch in texto)})
    est = {"estilo": ns.get("_EST"), "kar": bool(ns.get("KAR")), "kcaja": ns.get("KCAJA"), "pal": bool(ns.get("PAL")),
           "kcol": ns.get("KCOL")}
    return {"bloques": bloques, "words": words, "disp": disp, "estado": est, "acol": ns["_acol"],
            "kpal": ns.get("KCAJA_PALETA") or {}, "rc": rc, "salida": buf.getvalue(), "ass": ass}


def bloque_de_s(B, s):
    """índice de palabra y bloque de un `s` (misma vara que subs.py: la más cercana, tolerancia 0,06)."""
    W = B["words"]
    if not W:
        return None, None
    j = min(range(len(W)), key=lambda k: abs(W[k]["s"] - float(s)))
    if abs(W[j]["s"] - float(s)) >= 0.06:
        return None, None
    return j, next((b for b in B["bloques"] if j in b["idx"]), None)


def pintable(B, j):
    """subs.py engancha ESTA palabra por su `s` (Whisper a veces da dos palabras con el mismo inicio: «el cuerpo»
    41,772/41,772 → subs.py pintaría «el», la primera más cercana)."""
    return bloque_de_s(B, round(float(B["words"][j]["s"]), 3))[0] == j


# ------------------------------------------------------------------ oraciones y ocurrencias
def oraciones(B):
    """[(j0, j1)] por el texto de Whisper (termina en . ? ! …); la última cierra con la última palabra."""
    W, out, j0 = B["words"], [], 0
    for j, w in enumerate(W):
        if str(w.get("text", "")).rstrip().endswith(FIN_ORACION) or j == len(W) - 1:
            out.append((j0, j))
            j0 = j + 1
    return out


def indice(B):
    """mapas por palabra: bloque, visible, oración."""
    blo = {j: b for b in B["bloques"] for j in b["idx"]}
    O = oraciones(B)
    ora = {j: k for k, (a, b) in enumerate(O) for j in range(a, b + 1)}
    return blo, O, ora


def palabra_vista(B, j):
    """lo que se VE (disp: «Ginkgo» aunque Whisper diga «chingo») con la puntuación de Whisper en los bordes («¿A», «único.»)."""
    t, wt = str(B["disp"][j]), str(B["words"][j].get("text", ""))
    ini, fin = wt[:len(wt) - len(wt.lstrip(PUNT))], wt[len(wt.rstrip(PUNT)):]
    return (ini if not t.startswith(ini) else "") + t + (fin if not t.endswith(fin) else "")


def texto_oracion(B, O, k, corte=110):
    a, b = O[k]
    t = " ".join(palabra_vista(B, j) for j in range(a, b + 1)).strip()
    return t if len(t) <= corte else t[:corte - 1] + "…"


def tokens_oracion(B, O, k):
    """(lo que se ve, lo que dijo Whisper): `en` vale contra cualquiera de los dos."""
    a, b = O[k]
    return tuple([n for j in range(a, b + 1) for n in (norm(t) for t in str(src(j)).split()) if n]
                 for src in (lambda j: B["disp"][j], lambda j: B["words"][j].get("text", "")))


def contiene(seq, sub):
    return bool(sub) and any(seq[i:i + len(sub)] == sub for i in range(len(seq) - len(sub) + 1))


def ocurrencias(B, ancla):
    """[[j, …]] de cada vez que aparece el ancla (sus palabras seguidas), sobre lo que se VE (disp) y, si no, Whisper."""
    at = [n for n in (norm(t) for t in str(ancla).split()) if n]
    if not at:
        return []
    for fuente in (B["disp"], [w.get("text", "") for w in B["words"]]):
        toks = [(j, n) for j in range(len(fuente)) for n in (norm(t) for t in str(fuente[j]).split()) if n]
        occ = []
        for i in range(len(toks) - len(at) + 1):
            if [n for _, n in toks[i:i + len(at)]] == at:
                js = list(dict.fromkeys(j for j, _ in toks[i:i + len(at)]))
                if not occ or occ[-1] != js:
                    occ.append(js)
        if occ:
            return occ
    return []


def parecidas(B, ancla, n=6):
    """candidatas para el ERROR de ancla no encontrada: parecidas (difflib + mismo comienzo) y, de yapa, las preferidas."""
    D = B["disp"]
    voc = {}
    for j in range(len(D)):
        k = norm(D[j])
        if k and k not in voc:
            voc[k] = visto(D[j])
    a = norm(ancla)
    out = [voc[k] for k in difflib.get_close_matches(a, list(voc), n=n, cutoff=0.6)]
    out += [v for k, v in voc.items() if len(a) >= 4 and k[:4] == a[:4] and v not in out]
    pref = [v for k, v in voc.items() if preferida(v) and v not in out]
    return out[:n], pref[:n]


def leer_anclas(lista):
    """str «X» / «X@fragmento» / {"por": X, "en": fragmento} → [{"por", "en"}] (+ errores de forma)."""
    out, err = [], []
    for x in lista or []:
        if isinstance(x, dict) and str(x.get("por", "")).strip():
            out.append({"por": str(x["por"]).strip(), "en": str(x.get("en") or "").strip() or None})
        elif isinstance(x, str) and x.strip():
            por, _, en = x.partition("@")
            if por.strip():
                out.append({"por": por.strip(), "en": en.strip() or None})
            else:
                err.append(f"ancla sin palabra: «{x}»")
        else:
            err.append(f"ancla ilegible: {x!r} (va «palabra» o {{\"por\": …, \"en\": …}})")
    return out, err


def resolver_anclas(B, anclas):
    """→ (elegidas [{ancla, js, k_oracion, veces}], errores [str], avisos [str])."""
    blo, O, ora = indice(B)
    W = B["words"]
    vis = lambda j: bool(blo.get(j)) and blo[j]["visible"]  # noqa: E731
    elegidas, errores, avisos = [], [], []
    for an in anclas:
        occ = ocurrencias(B, an["por"])
        nombre = an["por"] + (f"@{an['en']}" if an["en"] else "")
        if not occ:
            par, pref = parecidas(B, an["por"])
            errores.append(f"ERROR ancla «{an['por']}» no está en lo que se dice — candidatas: "
                           + (", ".join(par) if par else "(ninguna parecida)")
                           + (f" · palabras de peso del guión: {', '.join(pref)}" if pref else ""))
            continue
        if an["en"]:
            frag = [n for n in (norm(t) for t in an["en"].split()) if n]
            occ_en = [js for js in occ if any(contiene(t, frag) for t in tokens_oracion(B, O, ora[js[0]]))]
            if not occ_en:
                errores.append(f"ERROR ancla «{nombre}»: ninguna oración con «{an['por']}» contiene «{an['en']}» — está en: "
                               + " | ".join(f"{W[js[0]]['s']:.2f}s «{texto_oracion(B, O, ora[js[0]], 80)}»" for js in occ))
                continue
            pool = occ_en
        else:
            pool = occ
        visibles = [js for js in pool if all(vis(j) for j in js)]
        if not visibles:
            avisos.append(f"AVISO ancla «{nombre}»: sólo aparece en tramo oculto/preset ({W[pool[0][0]]['s']:.2f}s): no se ve, "
                          f"se omite")
            continue
        js = visibles[0]
        malas = [j for j in js if not pintable(B, j)]
        if malas:
            j = malas[0]
            otro = bloque_de_s(B, round(float(W[j]["s"]), 3))[0]
            errores.append(f"ERROR ancla «{nombre}»: «{visto(B['disp'][j])}» ({W[j]['s']:.3f}s) tiene el mismo inicio que "
                           f"«{visto(B['disp'][otro])}» en Whisper → subs.py pintaría la otra (elegí otra ancla o usá `en`)")
            continue
        if not any(es_candidata(B["disp"][j]) or any(ch.isdigit() for ch in str(B["disp"][j])) for j in js):
            avisos.append(f"AVISO ancla «{nombre}»: no es palabra de peso (stopword/débil): ¿es CLAVE?")
        elegidas.append({"ancla": an, "nombre": nombre, "js": js, "k": ora[js[0]], "veces": len(occ)})
    return elegidas, errores, avisos


def limite_freno(n_oraciones):
    return max(2, round(n_oraciones / max(1, int(KW.get("freno_oraciones_por_ancla", 3)))))


# ------------------------------------------------------------------ sugerir (nunca escribe)
def prioridad(t, regs):
    """posición de la 1.ª regex que la toma (el orden de keywords.json: la marca antes que los activos, el dolor antes
    que el tema); las que no entran, al final."""
    w = limpio(t)
    return next((i for i, p in enumerate(regs) if p.search(w)), len(regs))


def sugerir(B, color):
    blo, O, ora = indice(B)
    W, D = B["words"], B["disp"]
    ult = len(O) - 2
    agg = {}
    for j in range(len(D)):
        b = blo.get(j)
        if not b or not b["visible"] or not pintable(B, j):
            continue
        w = visto(D[j])
        if any(ch.isdigit() for ch in w):
            sig = j + 1 if j + 1 < len(D) and ora.get(j + 1) == ora.get(j) and es_candidata(D[j + 1]) else None
            frase, clase = (f"{w} {visto(D[sig])}" if sig is not None else w), "cifra"
        elif de_producto(w):
            frase, clase = w, "producto"
        elif es_candidata(w) and ora.get(j, 0) >= ult:
            frase, clase = w, "remate"
        elif preferida(w):
            frase, clase = w, "dolor/tema"
        elif es_candidata(w):
            frase, clase = w, "peso"
        else:
            continue
        k = norm(frase)
        if k in agg:
            agg[k]["veces"] += 1
            continue
        agg[k] = {"frase": frase, "clase": clase, "j": j, "veces": 1, "p": puntaje(w),
                  "r": prioridad(w, PROD if clase == "producto" else PREF)}
    orden = sorted(agg.values(), key=lambda c: (CLASES.index(c["clase"]), c["r"], -c["p"], W[c["j"]]["s"]))
    lim = limite_freno(len(O))
    print(f"SUGERIR keywords_auto · {len(O)} oraciones · tope anti-spam ~{lim} palabras de color · sólo imprime: las anclas "
          f"las elige quien LEE el guión (dolor nombrado, producto, cifra que importa, remate)")
    peso = 0
    for c in orden:
        if c["clase"] == "peso":
            peso += 1
            if peso > 6:
                continue
        print(f"  {c['clase']:<10} {c['frase']:<16} {W[c['j']]['s']:6.2f}s  ×{c['veces']}  "
              f"«{texto_oracion(B, O, ora[c['j']], 90)}»")
    print(f"  → las que sean CLAVE, a _edicion.json[adN]: \"keywords\": {{\"palabras\": [\"…\", {{\"por\": \"…\", "
          f"\"en\": \"<fragmento de la oración>\"}}], \"color\": \"{color}\"}} o --palabra X (no hay propuesta automática: "
          f"la cantidad sale del guión, nunca de un cupo)")
    print("  (--sugerir nunca escribe)")


# ------------------------------------------------------------------ muestra MP4 (para el celular)
def _esc(p):
    return Path(p).as_posix().replace(":", "\\:")


def muestra_mp4(ed, jj_antes, jj_despues, mp4, tramo, etiqueta):
    """ANTES y DESPUÉS del mismo tramo en secuencia: subs.py real (sin quemar) → ffmpeg `subtitles=` sobre av_nosubs.mp4
    con su audio; etiqueta Poppins en caja oscura abajo (no tapa el sub). Todo el trabajo en %TEMP%."""
    video = Path(ed) / "av_nosubs.mp4"
    if not video.exists():
        print(f"  ~ muestra: falta {video} (sin video no hay muestra)")
        return None
    s, e = float(tramo[0]), float(tramo[1])
    tmp = Path(tempfile.mkdtemp(prefix="kw_muestra_"))
    try:
        lados = {}
        for lado, jj in (("antes", jj_antes), ("despues", jj_despues)):
            d = tmp / lado
            bloques_sub(ed, job=jj, dest=d)
            lados[lado] = (_esc(d / "edit" / "master.ass"), _esc(d / "edit" / "fonts"))
        fuente = tmp / "Poppins-SemiBold.ttf"
        shutil.copy2(POPPINS, fuente)
        con_audio = bool(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                                         "-of", "csv=p=0", str(video)], capture_output=True, text=True).stdout.strip())

        def rama(src, lado, texto, out):
            ass, fd = lados[lado]
            return (f"[{src}]subtitles='{ass}':fontsdir='{fd}',drawtext=fontfile='{_esc(fuente)}':text='{texto}':"
                    f"fontsize=46:fontcolor=white:box=1:boxcolor=black@0.55:boxborderw=22:x=(w-text_w)/2:y=1590,"
                    f"trim={s:.3f}:{e:.3f},setpts=PTS-STARTPTS,scale=720:1280:flags=lanczos,setsar=1[{out}]")
        fc = ["[0:v]split=2[va][vb]", rama("va", "antes", "ANTES", "v1"), rama("vb", "despues", etiqueta, "v2")]
        if con_audio:
            fc += ["[0:a]asplit=2[a1][a2]", f"[a1]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS[x1]",
                   f"[a2]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS[x2]", "[v1][x1][v2][x2]concat=n=2:v=1:a=1[v][a]"]
            mapa = ["-map", "[v]", "-map", "[a]", "-c:a", "aac", "-b:a", "128k", "-ar", "48000"]
        else:
            fc += ["[v1][v2]concat=n=2:v=1:a=0[v]"]
            mapa = ["-map", "[v]"]
        sal = tmp / "muestra.mp4"
        r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-filter_complex", ";".join(fc), *mapa,
                            "-c:v", "libx264", "-profile:v", "main", "-level", "4.0", "-pix_fmt", "yuv420p", "-crf", "20",
                            "-preset", "medium", "-r", "30", "-movflags", "+faststart", str(sal)],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0 or not sal.exists():
            print(f"  ~ muestra: ffmpeg falló: {(r.stderr or '')[-600:]}")
            return None
        Path(mp4).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(sal, mp4)
        return Path(mp4)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ------------------------------------------------------------------ main
def main(argv=None):
    ap = argparse.ArgumentParser(description="color en el sub SÓLO en las palabras CLAVE elegidas leyendo el guión "
                                             "(palabras_estilo de subs.py)")
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--palabra", action="append", default=[], metavar="X[@fragmento]",
                    help="ancla (repetible); «X@fragmento de la oración» elige cuál si aparece varias veces")
    ap.add_argument("--color")
    ap.add_argument("--sugerir", action="store_true", help="imprime candidatas con su oración; nunca escribe")
    ap.add_argument("--escribir", action="store_true", help="escribe edit/job.json (sin esto sólo imprime el plan)")
    ap.add_argument("--quitar", action="store_true", help="saca sólo las entradas propias (_origen keywords_auto)")
    ap.add_argument("--segun-edicion", action="store_true",
                    help="anclas de _edicion.json[adN].keywords.palabras; sin la clave, «no pedido» (rc 0)")
    ap.add_argument("--muestra", nargs="?", const=str(MUESTRA_DEF), help=f"MP4 antes/después (default {MUESTRA_DEF})")
    ap.add_argument("--tramo", nargs=2, type=float, metavar=("S", "E"), help="tramo de la muestra en segundos")
    a = ap.parse_args(argv)

    try:
        from tanda_nombre import dl_o
        tdir = dl_o(a.tanda, estricto=True)
    except SystemExit as e:
        print(e)
        return 2
    ed = tdir / a.pieza / "edit"
    jp = ed / "job.json"
    if not jp.exists() or not (ed / "timeline.json").exists():
        print(f"!! falta {jp if not jp.exists() else ed / 'timeline.json'}")
        return 2
    raw, jj = leer_job(jp)
    try:
        edic = json.loads((tdir / "_edicion.json").read_text(encoding="utf-8")) if (tdir / "_edicion.json").exists() else {}
    except Exception:  # noqa: BLE001
        edic = {}
    ep = edic.get(a.pieza) if isinstance(edic.get(a.pieza), dict) else {}
    pedido = ep.get("keywords") if isinstance(ep.get("keywords"), dict) else None
    tag = f"{tdir.name}/{a.pieza}"

    if a.quitar:
        pe = jj.get("palabras_estilo") or []
        quedan = [e for e in pe if not propias(e)]
        if len(quedan) == len(pe):
            print(f"{tag}: no hay entradas propias de keywords_auto (nada que quitar)")
            return 0
        escribir_job(jp, sin_propias(jj), raw)
        print(f"{tag}: quitadas {len(pe) - len(quedan)} entradas de keywords_auto (quedan {len(quedan)} ajenas)")
        return 0

    lista = a.palabra
    if not lista and pedido:
        p = pedido.get("palabras")
        lista = [p] if isinstance(p, (str, dict)) else (p if isinstance(p, list) else [])
    anclas, err_forma = leer_anclas(lista)
    if err_forma:
        for x in err_forma:
            print(f"ERROR {tag}: {x}")
        return 2
    color = a.color or (pedido or {}).get("color") or KW["color"]
    if not anclas and not a.sugerir:
        if a.segun_edicion:
            print(f"{tag}: keywords no pedido en _edicion.json[{a.pieza}] (sin `keywords.palabras` no corre)")
        else:
            print(f"AVISO {tag}: sin anclas → no se pinta nada (no hay elección automática: las palabras CLAVE salen de leer "
                  f"el guión). Pedilas con --palabra X o _edicion.json[{a.pieza}].keywords.palabras; --sugerir lista "
                  f"candidatas")
        return 0
    if es_kbold(jj):
        print(f"AVISO {tag}: k-bold (estilo {jj.get('estilo')}, caja {jj.get('karaoke_caja')}) no admite acento en el sub "
              f"(SUBS § PALETA): keywords_auto no aplica, no se escribe nada")
        return 0
    try:
        B = bloques_sub(ed)
    except Exception as e:  # noqa: BLE001
        print(f"!! {tag}: {e}")
        return 2
    st = B["estado"]
    if st["kcaja"]:
        print(f"AVISO {tag}: k-bold (karaoke_caja del preset {st['estilo']}) no admite acento: no aplica, no se escribe nada")
        return 0
    if a.sugerir:
        sugerir(B, color)
        return 0
    col = resolver_color(color, B)
    if not col or not familia_hex(bgr_a_hex(col) or ""):
        print(f"!! {tag}: color «{color}» no es un acento (blanco/gris/negro o ilegible)")
        return 2

    elegidas, errores, avisos = resolver_anclas(B, anclas)
    if errores:
        for x in errores:
            print(f"{x.split(' ', 1)[0]} {tag}: {x.split(' ', 1)[1]}")
        print(f"  (no se escribe nada: {len(errores)} ancla(s) con ERROR)")
        return 2
    W, D = B["words"], B["disp"]
    _, O, _ = indice(B)
    manuales = {}
    for k in ("palabras_estilo", "colores"):
        for e in jj.get(k) or []:
            if isinstance(e, dict) and "s" in e and e.get("color") and not propias(e):
                j, b = bloque_de_s(B, e["s"])
                if j is not None:
                    manuales.setdefault(j, k)
    mias, vistos, cubiertas = [], set(), 0
    print(f"PLAN keywords_auto {tag} · estilo {st['estilo']} · color {color} ({col}) · {len(elegidas)} ancla(s) · "
          f"{len(O)} oraciones")
    for el in elegidas:
        js = [j for j in el["js"] if j not in vistos]
        vistos.update(el["js"])
        ya = [j for j in js if j in manuales]
        nuevas = [j for j in js if j not in manuales]
        if ya and not nuevas:
            cubiertas += 1
        for j in nuevas:
            e = {"s": round(float(W[j]["s"]), 3), "color": col, "_palabra": visto(D[j]), "_ancla": el["ancla"]["por"],
                 "_origen": ORIGEN}
            if el["ancla"]["en"]:
                e["_en"] = el["ancla"]["en"]
            mias.append(e)
        nota = (f"  (aparece {el['veces']} veces: va UNA, " + ("la de «" + el["ancla"]["en"] + "»" if el["ancla"]["en"]
                                                                 else "la 1.ª") + ")") if el["veces"] > 1 else ""
        nota += f"  (ya estaba a mano en `{manuales[ya[0]]}`)" if ya else ""
        print(f"  {W[el['js'][0]]['s']:7.2f}  {' '.join(visto(D[j]) for j in el['js']):<18} "
              f"«{texto_oracion(B, O, el['k'], 90)}»{nota}")
    for x in avisos:
        print(f"{x.split(' ', 1)[0]} {tag}: {x.split(' ', 1)[1]}")
    n_color = len(elegidas) + len({j for j in manuales if j not in vistos})
    lim = limite_freno(len(O))
    if n_color > lim:
        print(f"AVISO {tag}: freno anti-spam: {n_color} palabras de color en {len(O)} oraciones (más de ~1 cada "
              f"{KW.get('freno_oraciones_por_ancla', 3)}, tope ~{lim}). ¿Son todas CLAVE (dolor nombrado, producto, cifra que "
              f"importa, remate)? Se escribe igual: es freno, no objetivo")
    fams = paleta(jj, ep, col, B)
    distintas = list(dict.fromkeys(f for f, _ in fams))
    print("  paleta: " + (" + ".join(f"{f} ({'/'.join(sorted({o for g, o in fams if g == f}))})" for f in distintas)
                          or "sin acentos") + f" = {len(distintas)} acento(s), máx {KW.get('max_acentos', 2)}")
    if st["kar"]:
        print(f"AVISO {tag}: karaoke prendido ({st['estilo']}): la palabra activa ({st['kcol']}) manda; la palabra clave es el "
              f"2.º acento y se ve sólo cuando no es la activa"
              + (" — y es de la MISMA familia que el karaoke: se confunde con la palabra activa (otro --color o sin color)"
                 if familia_ass(st["kcol"] or "&H00FFFF", B) == familia_hex(bgr_a_hex(col) or "") else ""))
    if isinstance(ep.get("palabras_estilo"), list) or isinstance((edic.get("_default") or {}).get("palabras_estilo"), list):
        print(f"AVISO {tag}: _edicion.json trae palabras_estilo → el sync de editar.py las vuelve a poner en el job y pisa "
              f"las de keywords_auto (correrlo DESPUÉS del sync)")
    if len(distintas) > int(KW.get("max_acentos", 2)):
        print(f"ROJO {tag}: {len(distintas)} familias de acento > {KW.get('max_acentos', 2)} (1 base + ≤2 acentos): "
              f"no se escribe; elegí --color de una familia que ya esté ({', '.join(distintas[:-1])})")
        return 1

    base = sin_propias(jj)
    nuevo = dict(base)
    ajenas = base.get("palabras_estilo") or []
    mias.sort(key=lambda e: e["s"])
    if ajenas or mias:
        nuevo["palabras_estilo"] = ajenas + mias
    if a.muestra:
        t0 = min((e["s"] for e in mias), default=0.0)
        fin = float(W[-1]["e"]) if W else t0 + 11
        tramo = a.tramo or (max(0.0, t0 - 2.5), min(fin, max(0.0, t0 - 2.5) + 11.0))
        p = muestra_mp4(ed, base, nuevo, Path(a.muestra), tramo, "DESPUÉS · palabras clave en color")
        if p:
            print(f"-> muestra: {p}  (tramo {tramo[0]:.2f}–{tramo[1]:.2f} s, antes y después)")
    if not a.escribir:
        print("  (sin --escribir: no se escribió nada)")
        return 0
    if nuevo == jj:
        print(f"{tag}: job.json ya estaba así (idempotente)")
        return 0
    escribir_job(jp, nuevo, raw)
    print(f"{tag}: escritas {len(mias)} palabras_estilo de keywords_auto en {jp}"
          + (f" (se respetaron {len(ajenas)} que ya estaban)" if ajenas else ""))
    return 0


# ------------------------------------------------------------------ color y paleta
def resolver_color(nombre, B):
    """amarillo/dorado (paleta de palabras_estilo de subs.py) · naranja/azul/rosa/verde/rojo (KCAJA_PALETA) · #RRGGBB ·
    &HBBGGRR → «&HBBGGRR» (ya resuelto: así variedad_tanda lo cuenta como acento)."""
    c = str(nombre or "").strip()
    a = B["acol"](c)
    if not str(a).startswith("&H") and c.lower() in B["kpal"]:
        a = B["kpal"][c.lower()]
    a = str(a).rstrip("&").upper()
    return a if re.fullmatch(r"&H[0-9A-F]{6}", a) else None


def familia_ass(col, B):
    a = resolver_color(col, B)
    h = bgr_a_hex(a) if a else None
    return familia_hex(h) if h else None


def paleta(jj, ep, nueva_col, B):
    """[(familia, origen)] de los acentos de la pieza con la palabra clave nueva."""
    out = []
    for c in (ep.get("cartel") if isinstance(ep.get("cartel"), list) else []):
        for h in re.findall(r"#[0-9a-fA-F]{6}", c.get("opts", "") if isinstance(c, dict) else ""):
            f = familia_hex(h)
            if f:
                out.append((f, "cartel"))
    for k in ("palabras_estilo", "colores"):
        for e in jj.get(k) or []:
            if isinstance(e, dict) and e.get("color") and not propias(e):
                f = familia_ass(e["color"], B)
                if f:
                    out.append((f, k))
    if B["estado"]["kar"] and not B["estado"]["kcaja"]:
        f = familia_ass(B["estado"]["kcol"] or "&H00FFFF", B)
        if f:
            out.append((f, "karaoke"))
    f = familia_hex(bgr_a_hex(nueva_col) or "")
    if f:
        out.append((f, "keywords"))
    return out


if __name__ == "__main__":
    sys.exit(main())
