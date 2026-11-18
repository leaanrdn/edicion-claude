# -*- coding: utf-8 -*-
"""coherencia.py — LECTURA DE COHERENCIA del entregable, LOCAL (Whisper medium, sin tokens de Claude ni de Gemini).

    python scripts/verificar/coherencia.py R68 ad3
    python scripts/verificar/coherencia.py R68 ad3 --video "<otro .mp4 / .mp3 / .wav>"
    python scripts/verificar/coherencia.py R68 ad1 --json          # además, el resultado en JSON (última línea)

⛔ POR QUÉ (Leandro 30-09 + 04-10): la «lectura de coherencia» la hacía Claude (transcribir el entregable y leerlo frase
por frase contra el guión como el público). R2-GON ad2 salió «…con gotas.» sin «sublinguales» y la VO de R68-c3 llegó
cortada en «…al oído.» con todos los gates en verde. Esto lo hace solo y sale con un rc.

QUÉ COMPARA
  · LO QUE SE OYE: el entregable (`Downloads/FINAL CLAUDE/<T>-<p>.mp4`, o `--video`, que acepta audio) transcripto con
    `transcribir.transcribir` (el MISMO de editar: medium + 2.º pase si Whisper abandona la cola). Se cachea en
    %TEMP%/edicionclaude_coherencia/ por nombre+tamaño+fecha del archivo (re-correr es instantáneo).
  · LO QUE DEBERÍA DECIR (el que mejor coincide de):
      - el guión `.md` de la tanda (`_edicion.json` → `guion`, sección `## n ·`), en el ORDEN de los takes del job
        (a-roll; `subs_vs_guion.guion_de_pieza`) o todos los bloques en orden (VO sobre b-roll, `storyboard.json`);
      - el `GUION n` del doc madre del cliente (`vo_vs_madre.guiones_madre`), para VO leída del doc madre.
  · Oración = hasta el punto / ? / ! o hasta el fin del bloque (un bloque es un take: su final se tiene que oír).

QUÉ MARCA (cada duda se RE-TRANSCRIBE AISLADA antes de marcarla — regla FOUNDER §3: un hueco no se juzga con el pase
largo; si el tramo aislado dice las palabras, era Whisper y no cuenta)
  · ⚠ falta la ÚLTIMA oración del guión (lo primero que se imprime);
  · ⚠ oración que no termina (le faltan la última palabra o más);
  · ⚠ palabra cortada / que no existe (sin diccionario: se parece a la del guión pero no es; ni a ninguna otra del guión);
  · ⚠ faltan / sobran > 2 palabras seguidas (sobrante que coincide con el RELLENO del spec → «se oye el RELLENO»).

SALIDA (la engancha `cierre_pieza.py`): rc 0 «coherencia OK n/n oraciones» · rc 1 líneas «⚠ …» (≤ 10) + resumen ·
rc 2 no aplica (pieza `"sin_voz": true` o el audio no tiene voz).
GPU: un proceso a la vez (`scripts/comun/gpu_lock.py`); con el candado tomado por otro o < 3 GB libres → CPU (fp16=False).
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from difflib import SequenceMatcher
from pathlib import Path

AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
for _p in (str(AQUI), str(EDIC)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import subs_vs_guion as SVG  # noqa: E402  (pelar, palabras, bloques_md, guion_de_pieza, spec_rellenos)
from _ruta import edit as _edit, entregable as _entregable, tanda as _tanda, entregable_proy as _entregable_proy  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")

PAREJA = 0.70          # parecido mínimo para dar por dicha una palabra del guión («mientras» ↔ «mentra» = 0,86)
RARA_MIN = 0.45        # palabra oída que se parece (≥ esto y < PAREJA) a la del guión y a ninguna otra → cortada/rara
RARA_LETRAS = 4
RACHA = 2              # faltan / sobran MÁS de esto seguidas → aviso
MAX_LINEAS = 10
CACHE = Path(tempfile.gettempdir()) / "edicionclaude_coherencia"
ALUCINA = ("suscribete", "suscribirte", "suscribe", "amara", "gracias por ver", "subtitulos realizados",
           "subtitulado por", "comunidad de amara",
           # 16-11 (H70-LEAN ad5): la frase ENTERA; con sólo los trozos de arriba quedaban «por la .org» = «sobran 3»
           "subtitulos realizados por la comunidad de amara org", "subtitulos por la comunidad de amara org",
           "por la comunidad de amara org", "amara org")
CONTEXTO_MIN = 2.0     # 16-11 (H77 ad6): la re-transcripción AISLADA dura ≥ esto (0,64 s de hueco → Whisper devolvía «»)
FIN = re.compile(r"[.?!…][\"'”’»)]*$")


# ───────────────────────────────────────────────────────────── normalización

_UNI = ["cero", "uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once", "doce",
        "trece", "catorce", "quince", "dieciseis", "diecisiete", "dieciocho", "diecinueve", "veinte", "veintiuno",
        "veintidos", "veintitres", "veinticuatro", "veinticinco", "veintiseis", "veintisiete", "veintiocho", "veintinueve"]
_DEC = ["", "", "", "treinta", "cuarenta", "cincuenta", "sesenta", "setenta", "ochenta", "noventa"]
_CEN = ["", "ciento", "doscientos", "trescientos", "cuatrocientos", "quinientos", "seiscientos", "setecientos",
        "ochocientos", "novecientos"]


def num_a_palabras(n):
    """12-10: 35 -> «treinta y cinco» (los numerales cuentan como palabras: Whisper escribe dígitos, el guión letras, o al revés)."""
    if n < 30:
        return _UNI[n]
    if n < 100:
        d, u = divmod(n, 10)
        return _DEC[d] + (f" y {_UNI[u]}" if u else "")
    if n == 100:
        return "cien"
    if n < 1000:
        c, r = divmod(n, 100)
        return _CEN[c] + (f" {num_a_palabras(r)}" if r else "")
    if n < 1_000_000:
        m, r = divmod(n, 1000)
        cab = "mil" if m == 1 else f"{num_a_palabras(m)} mil"
        return cab + (f" {num_a_palabras(r)}" if r else "")
    return str(n)


def numerales_a_letras(w):
    """«35» -> «treinta y cinco» · «1.500» -> «mil quinientos» · «2,5» -> «dos coma cinco» (dentro de una palabra cruda)."""
    def sub(m):
        s = m.group(0)
        if re.fullmatch(r"\d{1,3}(\.\d{3})+", s):
            s = s.replace(".", "")
        if re.fullmatch(r"\d+[.,]\d+", s):
            a, b = re.split(r"[.,]", s)
            return f" {num_a_palabras(int(a))} coma {' '.join(num_a_palabras(int(c)) for c in b)} "
        return f" {num_a_palabras(int(s))} " if s.isdigit() and len(s) <= 7 else s
    return re.sub(r"\d{1,3}(?:\.\d{3})+|\d+[.,]\d+(?!\d)|\d+", sub, w)


def norm_tokens(raw):
    """Palabra cruda -> 1+ tokens normalizados (pelar de subs_vs_guion; «2x1» -> dos por uno; «60%» -> sesenta por ciento;
    12-10: todo numeral pasa a letras — «35» = «treinta y cinco»)."""
    w = raw.replace("%", " por ciento")
    w = re.sub(r"(\d)\s*[xX]\s*(\d)", r"\1 por \2", w)
    w = numerales_a_letras(w)
    out = []
    for p in w.split():
        q = SVG.pelar(p)
        if q:
            out.append(q)
    return out


def fonetica(w):
    """Clave de cómo SUENA en rioplatense (Whisper escribe los nombres de oído: «ginkgo» -> «Xinco»)."""
    w = re.sub(r"g(?=[ei])", "j", w)
    w = re.sub(r"qu(?=[ei])|c(?=[aou])|k|q", "k", w)
    w = re.sub(r"c(?=[ei])|z", "s", w)
    w = w.replace("x", "j").replace("v", "b").replace("ll", "y").replace("h", "").replace("kg", "k")
    return re.sub(r"(.)\1+", r"\1", w)


_EQUIV = {}


def equivalencias():
    """19-10: palabras que Whisper OYE MAL en la voz de Gonza (zumbido -> «video», tenés -> «tienes», podés -> «puedes»,
    pitío -> «pitido») y NO son un error de la edición. Se editan en `coherencia_equivalencias.json` (clave = palabra del GUIÓN,
    normalizada sin tilde; valor = lo que Whisper suele escribir). Sin el archivo, no hay equivalencias."""
    if not _EQUIV:
        _EQUIV["ok"] = {}
        try:
            d = json.loads((Path(__file__).with_name("coherencia_equivalencias.json")).read_text(encoding="utf-8"))
            for k, vs in d.items():
                if k.startswith("_"):
                    continue
                _EQUIV["ok"][SVG.pelar(k)] = {SVG.pelar(v) for v in vs if SVG.pelar(v)}
        except (OSError, ValueError):
            pass
    return _EQUIV["ok"]


def parecido(a, b):
    if b in equivalencias().get(a, ()):
        return 1.0
    return max(SequenceMatcher(None, a, b).ratio(), SequenceMatcher(None, fonetica(a), fonetica(b)).ratio())


# ───────────────────────────────────────────────────────────── el texto esperado

def esperado_md(T, p, cfg):
    """[(token_norm, crudo, id_oracion)] y [texto de cada oración] desde el guión .md (o None)."""
    c, d = cfg.get(p, {}), cfg.get("_default", {})
    g = c.get("guion") or d.get("guion")
    if not g:
        return None, "sin `guion` en _edicion.json"
    gp = Path(g) if Path(g).is_absolute() else EDIC / g
    if not gp.exists():
        return None, f"no existe {gp}"
    n = c.get("n") or int(re.search(r"\d+", p).group())
    md_bl, orden = SVG.bloques_md(gp.read_text(encoding="utf-8"), n)
    if not md_bl:
        return None, f"el guión no tiene `## {n} ·`"
    E = _edit(T, p)
    vo = (_tanda(T) / p / "storyboard.json").exists()
    if vo:
        seq = [(w, sec) for sec in orden for w in SVG.palabras(md_bl[sec])]
    else:
        seq, _ = SVG.guion_de_pieza(E, md_bl, orden)
    return oraciones(seq), f"guión {gp.name} §{n}" + (" (VO: todos los bloques)" if vo else " (orden de los takes)")


def esperado_madre(T, p, cfg):
    try:
        import vo_vs_madre as VM
        n = cfg.get(p, {}).get("n") or int(re.search(r"\d+", p).group())
        txt = VM.guiones_madre(Path(T).name).get(int(n))
    except Exception:  # noqa: BLE001
        return None, ""
    if not txt:
        return None, ""
    return oraciones([(w, "madre") for w in txt.split()]), f"doc madre GUION {n}"


def oraciones(seq):
    """seq [(crudo, bloque)] -> {"tok": [(norm, id_or)], "or": [texto]} cortando en . ? ! y en el fin de cada bloque."""
    toks, ors, cur, prev_b = [], [], [], None
    for k, (raw, b) in enumerate(seq):
        if cur and b != prev_b:
            ors.append(" ".join(cur)); cur = []
        prev_b = b
        for t in norm_tokens(raw):
            toks.append((t, len(ors)))
        cur.append(raw)
        if FIN.search(raw.strip()):
            ors.append(" ".join(cur)); cur = []
    if cur:
        ors.append(" ".join(cur))
    # oraciones sin ningún token (p. ej. sólo «—») se van
    vivas = sorted({i for _, i in toks})
    ren = {o: k for k, o in enumerate(vivas)}
    return {"tok": [(t, ren[i]) for t, i in toks], "or": [ors[i] for i in vivas]}


# ───────────────────────────────────────────────────────────── lo que se oye

def a_wav(src, ini=None, fin=None):
    fd, wav = tempfile.mkstemp(suffix=".wav", prefix="coher_"); os.close(fd)
    cmd = ["ffmpeg", "-y", "-v", "error"]
    if ini is not None:
        cmd += ["-ss", f"{max(0.0, ini):.3f}"]
    if fin is not None:
        cmd += ["-t", f"{max(0.05, fin - (ini or 0)):.3f}"]
    cmd += ["-i", str(src), "-vn", "-ac", "1", "-ar", "16000", wav]
    subprocess.run(cmd, check=True)
    return wav


_MODELO = {}


def modelo():
    """Whisper medium con el TURNO de Whisper del sistema (07-10: antes, con el candado tomado cargaba OTRO Whisper en
    CPU — ~3 GB de RAM cada uno, 94 % de memoria con 3 agentes; ahora ESPERA su turno)."""
    if "m" in _MODELO:
        return _MODELO["m"], _MODELO["dev"]
    sys.path.insert(0, str(EDIC))
    from scripts.comun import gpu_lock
    import transcribir as TR
    # 19-10 (H39/H40, RAM justa con 3-4 agentes): `MemoryError` al cargar Whisper -> esperar y reintentar (la RAM se libera cuando
    # termina otro render) en vez de caerse con un traceback. Hasta ~3 min en total; si sigue, sale con mensaje claro.
    import gc
    import time
    for intento in range(1, 10):
        try:
            m = TR.cargar_modelo()
            break
        except (MemoryError, RuntimeError, OSError) as ex:
            if not isinstance(ex, MemoryError) and "memory" not in str(ex).lower() and "memoria" not in str(ex).lower():
                raise
            if intento == 9:
                raise SystemExit(f"!! coherencia: sin RAM para cargar Whisper tras {intento} intentos ({type(ex).__name__}); "
                                 f"reintentá cuando termine otro render (estado: gpu_lock.py --estado)")
            espera = 10 + 5 * intento
            print(f"   ~ sin RAM para cargar Whisper (intento {intento}/9): espero {espera} s", file=sys.stderr)
            gc.collect()
            time.sleep(espera)
    dev = gpu_lock.dispositivo_whisper() or "cpu"
    _MODELO.update(m=m, dev=dev)
    return m, dev


def a_cpu():
    """04-10: con la GPU/RAM apretadas cuDNN tiró «fatal: Memory allocation failure» + «GET was unable to find an engine»
    en la 2.ª corrida seguida; se reintenta UNA vez en CPU en vez de caerse."""
    import torch
    import whisper
    import transcribir as TR
    _MODELO.pop("m", None)
    TR._MODEL = None
    sys.path.insert(0, str(EDIC))
    from scripts.comun import gpu_lock
    gpu_lock.whisper_a_cpu()  # suelta la GPU, CONSERVA el turno: el reintento en CPU sigue siendo el único Whisper
    torch.cuda.empty_cache()
    m = whisper.load_model(TR.MODELO, device="cpu")
    TR._MODEL = m
    _MODELO.update(m=m, dev="cpu")
    print("   ~ GPU falló al transcribir → reintento en CPU", file=sys.stderr)
    return m


def soltar_gpu():
    """Suelta GPU y turno de Whisper (el modelo ya no se usa)."""
    _MODELO.pop("m", None)
    try:
        import transcribir as TR
        TR._MODEL = None
    except ImportError:
        pass
    sys.path.insert(0, str(EDIC))
    from scripts.comun import gpu_lock
    gpu_lock.soltar_whisper()


CACHE_VER = "o2-1"      # sube si cambia cómo se transcribe (modelo, 2.º pase): invalida la caché por audio
_HASH = {}              # ruta → hash del audio (una vez por corrida)


def hash_audio(src):
    """24-10 (O2): sha256 de los PAQUETES de la 1.ª pista de audio, sin decodificar (≈0,1-0,3 s). Un re-quemado de subs/cartel/fx
    o un re-build que no toca la voz deja los paquetes idénticos (el AAC de ffmpeg es determinista, medido) → misma transcripción.
    La caché vieja (ruta + tamaño + fecha) re-transcribía: 172 de 275 transcripciones del 22 al 24-10 eran repetidas. None si falla."""
    try:
        r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(src), "-map", "0:a:0", "-c", "copy", "-f", "hash",
                            "-hash", "sha256", "-"], capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=120)
        h = r.stdout.strip().rsplit("=", 1)[-1]
        return h if r.returncode == 0 and re.fullmatch(r"[0-9a-f]{64}", h) else None
    except Exception:
        return None


def _hash(src):
    k = str(src)
    if k not in _HASH:
        _HASH[k] = hash_audio(src)
    return _HASH[k]


def transcribir_entregable(src):
    CACHE.mkdir(exist_ok=True)
    ha = _hash(src)
    if ha:
        cf = CACHE / f"audio-{hashlib.md5(f'{ha}|{CACHE_VER}'.encode()).hexdigest()[:20]}.json"
    else:
        st = Path(src).stat()
        clave = hashlib.md5(f"{Path(src).resolve()}|{st.st_size}|{st.st_mtime:.0f}".encode()).hexdigest()[:16]
        cf = CACHE / f"{Path(src).stem[:40]}-{clave}.json"
    if cf.exists():
        d = json.loads(cf.read_text(encoding="utf-8"))
        return d["words"], d["dur"], "caché" + (" (mismo audio)" if ha else "")
    import transcribir as TR
    m, dev = modelo()
    wav = a_wav(src)
    try:
        t0 = time.time()
        try:
            _, words, _ = TR.transcribir(wav, m)
        except RuntimeError:
            if dev != "cuda":
                raise
            m, dev = a_cpu(), "cpu"
            _, words, _ = TR.transcribir(wav, m)
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav],
                                   capture_output=True, text=True).stdout.strip() or 0)
        how = f"whisper medium {dev} {time.time() - t0:.0f} s"
    finally:
        os.unlink(wav)
    words = [{"text": w["text"], "start": w["start"], "end": w["end"]} for w in words]
    _tmp = cf.with_suffix(f".{os.getpid()}.tmp")       # dos cierres con el mismo audio: escritura atómica
    try:
        _tmp.write_text(json.dumps({"src": str(src), "dur": dur, "words": words, "audio": ha}, ensure_ascii=False), encoding="utf-8")
        os.replace(_tmp, cf)
    except OSError:       # Windows: un lector con el archivo abierto hace fallar el replace; la caché es optativa
        _tmp.unlink(missing_ok=True)
    return words, dur, how


def oido(words):
    """[(norm, start, end, crudo)] sin alucinaciones de Whisper."""
    out = []
    full = " ".join(SVG.pelar(w["text"]) for w in words)
    mala = [a for a in ALUCINA if a in full]
    for w in words:
        for t in norm_tokens(w["text"]):
            out.append((t, w["start"], w["end"], w["text"].strip()))
    if mala:   # se quitan las palabras de la frase alucinada (todas sus apariciones)
        quitar = set()
        toks = [o[0] for o in out]
        for a in mala:
            aa = a.split()
            for i in range(len(toks) - len(aa) + 1):
                if toks[i:i + len(aa)] == aa or (len(aa) == 1 and toks[i].startswith(aa[0])):
                    quitar.update(range(i, i + len(aa)))
        out = [o for i, o in enumerate(out) if i not in quitar]
    return out


# ───────────────────────────────────────────────────────────── alineación

def alinear(g, t):
    """g [norm], t [norm] -> (gm: {i_g: j_t}, raras: [(j_t, i_g)], extras: [j_t])."""
    gm, raras, extras = {}, [], []
    sm = SequenceMatcher(None, g, t, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for k in range(i2 - i1):
                gm[i1 + k] = j1 + k
        elif op == "replace":
            jg, jt = "".join(g[i1:i2]), "".join(t[j1:j2])
            if parecido(jg, jt) >= 0.8:                       # PEGADA / PARTIDA / número escrito distinto
                for k in range(i1, i2):
                    gm[k] = j1 + min(k - i1, j2 - j1 - 1)
                continue
            usados = set()
            for i in range(i1, i2):                           # pareo palabra a palabra, en orden
                best, bj = 0.0, None
                for j in range(j1, j2):
                    if j in usados or (usados and j < max(usados)):
                        continue
                    r = parecido(g[i], t[j])
                    if r > best:
                        best, bj = r, j
                if bj is not None and best >= PAREJA:
                    gm[i] = bj; usados.add(bj)
                elif bj is not None and best >= RARA_MIN and len(t[bj]) >= RARA_LETRAS:
                    raras.append((bj, i)); usados.add(bj)
            extras += [j for j in range(j1, j2) if j not in usados]
        elif op == "insert":
            extras += list(range(j1, j2))
    return gm, raras, extras


def rachas(idx):
    out, cur = [], []
    for i in sorted(idx):
        if cur and i != cur[-1] + 1:
            out.append(cur); cur = []
        cur.append(i)
    if cur:
        out.append(cur)
    return out


def ventana(gm, oi, i_desde, i_hasta, dur):
    """Tramo de audio entre la última palabra oída antes de i_desde y la primera oída después de i_hasta."""
    antes = [gm[i] for i in gm if i < i_desde]
    despues = [gm[i] for i in gm if i > i_hasta]
    ini = oi[max(antes)][2] if antes else 0.0
    fin = oi[min(despues)][1] if despues else dur
    return ini, fin


def dicho_aislado(src, ini, fin, buscadas):
    """Re-transcribe el tramo AISLADO (±0,25 s y, desde 16-11, ≥ CONTEXTO_MIN de audio); ¿aparecen ≥ 70 % de las buscadas?"""
    if fin - ini < 0.12:
        return False                                          # no hay lugar en el audio para esas palabras
    texto, _, _ = texto_aislado(src, ini, fin)
    oidas = norm_tokens(texto)
    if not buscadas:
        return True
    hit = sum(1 for b in buscadas if any(parecido(b, o) >= PAREJA for o in oidas))
    return hit / len(buscadas) >= 0.7


def texto_aislado(src, ini, fin):
    """(texto, ini, fin) del tramo re-transcripto AISLADO, con el relleno de contexto ya aplicado (ini/fin = lo que se oyó).
    18-11: separado de `dicho_aislado` para `audio_vs_sub.py` (cuenta CUÁNTAS veces se oye una palabra; el «≥ 70 % de las
    buscadas» con `parecido` ≥ 0,70 da por oída «respondimos» cuando se dice «respondo»). Misma caché por ventana."""
    # 16-11 (H77 ad6): el hueco ±0,25 s eran 0,64 s y Whisper devolvió «» con «lado» dicho → ≥ CONTEXTO_MIN de audio
    pad = max(0.25, (CONTEXTO_MIN - (fin - ini)) / 2)
    ini, fin = max(0.0, ini - pad), fin + pad
    fin = max(fin, ini + CONTEXTO_MIN)
    # 24-10 (O2): la misma ventana del mismo audio se re-transcribía en cada re-cierre (cargando Whisper y pidiendo el turno)
    ha = _hash(src)
    cf = CACHE / f"ventana-{hashlib.md5(f'{ha}|{ini:.3f}|{fin:.3f}|ctx|{CACHE_VER}'.encode()).hexdigest()[:20]}.json" if ha else None
    if cf and cf.exists():
        texto = json.loads(cf.read_text(encoding="utf-8"))["text"]
    else:
        m, dev = modelo()
        wav = a_wav(src, ini, fin)
        try:
            try:
                r = m.transcribe(wav, language="es", fp16=False, condition_on_previous_text=False)
            except RuntimeError:
                if dev != "cuda":
                    raise
                r = a_cpu().transcribe(wav, language="es", fp16=False, condition_on_previous_text=False)
        finally:
            os.unlink(wav)
        texto = r.get("text", "")
        if cf:
            try:
                CACHE.mkdir(exist_ok=True)
                cf.write_text(json.dumps({"text": texto}, ensure_ascii=False), encoding="utf-8")
            except OSError:
                pass
    return texto, ini, fin


# ───────────────────────────────────────────────────────────── main

def revisar(T, p, video=None):
    Tdir = _tanda(T)
    cfg = {}
    if (Tdir / "_edicion.json").exists():
        cfg = json.loads((Tdir / "_edicion.json").read_text(encoding="utf-8"))
    c = cfg.get(p, {})
    from scripts.comun.tipo_pieza import sin_voz as _sin_voz   # 12-11: UNA condición (declarado → si no, guión MUDO)
    if _sin_voz(cfg, p):
        return 2, [f"coherencia NO APLICA {T} {p}: pieza `sin_voz`"], {}
    # (07-10) el nombre del entregable sale de "pieza" (lo que usa editar.py, p. ej. "ad3-single"); "nombre" = alias viejo
    nom = c.get("pieza") or c.get("nombre")
    # 24-10 (X10): un solo resolvedor, `editar.entregable` (vía _ruta.entregable_proy; sabe de «entrega» y del PROVISORIO de réplica).
    # Si ése no existe y el alias viejo «nombre» sí, se usa el viejo.
    src = Path(video) if video else _entregable_proy(Tdir, p)
    if not video and not src.exists() and nom and not c.get("pieza"):
        _viejo = _entregable(Path(T).name, p, f"{Path(T).name}-{nom}")
        src = _viejo if _viejo.exists() else src
    if not src.exists():
        return 1, [f"⚠ no existe el entregable {src}"], {}
    cands = []
    md, fuente_md = esperado_md(T, p, cfg)
    if md:
        cands.append((md, fuente_md))
    ma, fuente_ma = esperado_madre(T, p, cfg)
    if ma:
        cands.append((ma, fuente_ma))
    if not cands:
        return 1, [f"⚠ sin texto esperado: {fuente_md}"], {}
    words, dur, how = transcribir_entregable(src)
    oi = oido(words)
    if len(oi) < 3:
        return 2, [f"coherencia NO APLICA {T} {p}: el audio no tiene voz ({len(oi)} palabras)"], {}
    t = [o[0] for o in oi]
    # el texto esperado que mejor coincide (el .md salvo que el madre gane por > 0,03)
    best = None
    for k, (E, f) in enumerate(cands):
        r = SequenceMatcher(None, [x for x, _ in E["tok"]], t, autojunk=False).ratio() - (0.03 if k else 0)
        if best is None or r > best[0]:
            best = (r, E, f)
    _, E, fuente = best
    g = [x for x, _ in E["tok"]]
    o_de = [o for _, o in E["tok"]]
    n_or = len(E["or"])
    gm, raras, extras = alinear(g, t)
    avisos, resueltas, malas = [], 0, set()
    rell = [r for _, r in SVG.spec_rellenos(Path(T).name, c.get("n") or int(re.search(r"\d+", p).group()))]

    def cita(ix):
        return " ".join(g[i] for i in ix)

    # 0) el audio se CORTA: las últimas oraciones no se oyen nada (VO de R68-c3 cortada en «…al oído.») → UNA línea
    ult_falta, k_cola = False, n_or
    while k_cola > 0 and not any(i in gm for i in range(len(g)) if o_de[i] == k_cola - 1):
        k_cola -= 1
    if k_cola < n_or:
        ix = [i for i in range(len(g)) if o_de[i] >= k_cola]
        ini, fin = ventana(gm, oi, ix[0], ix[-1], dur)
        if dicho_aislado(src, ini, fin, [g[i] for i in ix][:12]):
            resueltas += 1
            k_cola = n_or
        else:
            ult_falta = True
            malas.update(range(k_cola, n_or))
            avisos.append(f"⚠ falta la ÚLTIMA oración del guión — el audio termina a ~{ini:.1f} s y no se oyen "
                          + (f"las oraciones {k_cola + 1}-{n_or} de {n_or}" if n_or - k_cola > 1 else "la última")
                          + f": «{E['or'][k_cola][:60]}» … «{E['or'][-1][-40:]}»")
    # 1) por oración: no termina / faltan > RACHA
    for o in range(k_cola):
        ix = [i for i in range(len(g)) if o_de[i] == o]
        falt = [i for i in ix if i not in gm]
        if not falt:
            continue
        txt = E["or"][o]
        if len(falt) >= 0.5 * len(ix) and o == n_or - 1:
            ini, fin = ventana(gm, oi, ix[0], ix[-1], dur)
            if dicho_aislado(src, ini, fin, [g[i] for i in falt]):
                resueltas += 1
                continue
            avisos.insert(0, f"⚠ falta la ÚLTIMA oración del guión: «{txt[:90]}»")
            malas.add(o); ult_falta = True
            continue
        cola = []
        for i in reversed(ix):
            if i in gm:
                break
            cola.insert(0, i)
        for r in rachas(falt):
            es_cola = cola and r[-1] == cola[-1]
            if not es_cola and len(r) <= RACHA:
                continue
            ini, fin = ventana(gm, oi, r[0], r[-1], dur)
            if dicho_aislado(src, ini, fin, [g[i] for i in r]):
                resueltas += 1
                continue
            malas.add(o)
            if len(r) == len(ix):
                avisos.append(f"⚠ falta la oración {o + 1}/{n_or} entera (~{ini:.1f} s): «{txt[:80]}»")
            elif es_cola:
                avisos.append(f"⚠ oración {o + 1}/{n_or} no termina (~{ini:.1f} s): falta «{cita(r)}» — «…{txt[-60:]}»")
            else:
                avisos.append(f"⚠ faltan {len(r)} palabras (~{ini:.1f} s): «{cita(r)}» — oración {o + 1}/{n_or}")
    # 2) palabras raras / cortadas (se parecen a la del guión y no son ninguna del guión)
    vocab = set(g)
    for j, i in raras:
        if any(parecido(t[j], v) >= PAREJA for v in vocab):
            continue
        ini, fin = oi[j][1], oi[j][2]
        if dicho_aislado(src, ini, fin, [g[i]]):
            resueltas += 1
            continue
        malas.add(o_de[i])
        avisos.append(f"⚠ palabra cortada / que no existe (~{ini:.1f} s): se oye «{oi[j][3]}» donde el guión dice «{g[i]}»")
    # 3) sobran > RACHA seguidas (relleno audible aparte)
    for r in rachas(extras):
        if len(r) <= RACHA:
            continue
        s = [t[j] for j in r]
        ini = oi[r[0]][1]
        if SVG.es_relleno(s, [("r", x) for x in rell]) or any(parecido(" ".join(s), " ".join(x)) >= 0.75 for x in rell):
            avisos.append(f"⚠ se oye el RELLENO (~{ini:.1f} s): «{' '.join(oi[j][3] for j in r)[:80]}»")
        else:
            avisos.append(f"⚠ sobran {len(r)} palabras (~{ini:.1f} s): «{' '.join(oi[j][3] for j in r)[:80]}»")
    info = {"tanda": Path(T).name, "pieza": p, "video": str(src), "fuente": fuente, "transcripcion": how,
            "duracion_s": round(dur, 2), "oraciones": n_or, "oraciones_ok": n_or - len(malas),
            "avisos": avisos, "dudas_resueltas_aisladas": resueltas, "falta_ultima": ult_falta}
    pie = f"{fuente} · {dur:.1f} s · {how}" + (f" · {resueltas} duda(s) resuelta(s) re-transcribiendo el tramo" if resueltas else "")
    if not avisos:
        return 0, [f"coherencia OK {n_or}/{n_or} oraciones — {T} {p} · {pie}"], info
    lin = avisos[:MAX_LINEAS] + ([f"  … y {len(avisos) - MAX_LINEAS} más"] if len(avisos) > MAX_LINEAS else [])
    lin.append(f"coherencia ROJO {n_or - len(malas)}/{n_or} oraciones bien, {len(avisos)} aviso(s) — {T} {p} · {pie}")
    return 1, lin, info


def main(a):
    if len(a) < 2 or a[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    video, js = None, "--json" in a
    a = [x for x in a if x != "--json"]
    if "--video" in a:
        i = a.index("--video"); video = a[i + 1]; del a[i:i + 2]
    try:
        rc, lineas, info = revisar(a[0], a[1], video)
    finally:
        soltar_gpu()
    for l in lineas:
        print(l)
    if js:
        print(json.dumps({"rc": rc, **info}, ensure_ascii=False))
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
