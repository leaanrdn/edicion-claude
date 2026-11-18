# -*- coding: utf-8 -*-
"""analizar_referencias.py — UN comando que analiza TODAS las referencias de una renovada SIN Claude.

    python scripts/verificar/analizar_referencias.py <Downloads/RNN> [--rehacer] [--solo jj1,jj4] [--verbose]
           [--hilos 0] [--ocr-hilos 2] [--ocr-fps 2] [--sin-musica] [--media-res LOW] [--g-fps N]
           [--sin-gemini [--con-formas]]

`--sin-gemini` (02-10): MISMAS salidas, CERO llamadas a Gemini (no se importa `gemini`, `analizar_referencia.py` ni
`segunda_lectura.py`; la línea TOTAL dice «Gemini 0 video + 0 imágenes» y el log declara los módulos Gemini cargados). Las etapas
G/A/F/S se reemplazan por herramientas locales (`scripts/analisis/sin_gemini.py`; qué herramienta hace qué y su medida sobre R68
en ese docstring): T Whisper · cortes (limites_plano desde 03-10; `--cortes-viejo` = transiciones_video) · Q quien/composición/costura/caja/habla (YOLO+mediapipe, GPU) ·
A subtítulo y texto (eventos_video + OCR por muestras) · C medio/bn · V Gemma-4-E4B local (tipo_imagen, persona, disolvencias,
overlays, flechas/círculos, GPU) · F fusión · M música. UN proceso de GPU a la vez (candado `gpu_lock`): T, luego B (Q) y al final
C/V (Gemma). Overlays de edición, flechas y círculos no tienen ganador local: salen con la mejor medición local y como DUDOSOS.
⛔ La búsqueda de flechas/círculos está APAGADA por default (Leandro 02-10: «quitá la búsqueda de flechas y círculos»; en R70
era la parte más lenta de V y la que más carteles falsos metía); `--con-formas` la prende. Los carteles de TEXTO no se tocan. `--rehacer` rehace T y todas las
etapas (la música sólo con `--sin-musica` ausente). HF_HUB_OFFLINE=1 siempre. Cachés en `_analisis/_work_sin_gemini/` (no pisa las del modo Gemini).

Por cada video de `<RNN>/_referencias/` (silencioso; el log completo va a `<RNN>/_logs/analizar_referencias.log`):
  T  transcribe (Whisper `medium`, el de `transcribir.py`) -> `_referencias/edit/transcripts/<ref>.json` si falta
  G  Gemini estructurado, UNA llamada con el video (`analizar_referencia.py`)
  A  OCR (`texto_en_video.py` + `fusionar_ocr.py`) · B transiciones (`transiciones_video.py`) · C medio/caja/costura
     (`scripts/analisis/paso_c.py`) — las tres a la vez
  F  fusión (`fusionar_pasos.py`) · S segunda lectura con imágenes, UNA llamada (`segunda_lectura.py`)
  M  música de todas EN SERIE al final (`scripts/musica/musica_referencias.py`, GPU) si falta `_musica.json`
Cada etapa tiene caché por referencia (archivo de salida más nuevo que su entrada): re-correr no repite lo hecho,
salvo `--rehacer` (también re-transcribe, rehace la música y vuelve a llamar a Gemini).

Salidas (`<RNN>/_referencias/`):
  _analisis/<ref>.json   esquema de `analisis/verdad-referencias/README.md` (+ estructura.tramos, musica)
  _analisis/<ref>.md     <= 40 líneas: estructura, planos con la frase que se dice, overlays, subtítulo,
                         transiciones, endcard, música y DUDOSOS (donde Gemini y la medición no coinciden)
  _ESTRUCTURA.md         <= 2 líneas por referencia — lo único que el hilo principal lee siempre
  _analisis/_work/       caché de cada etapa (no se lee) · _analisis/_corrida.json = segundos por etapa
Stdout: una línea por referencia + total + reloj (<= 15 líneas). Exit 1 si alguna referencia falló.
Sin casos por nombre de archivo, video ni tiempo. Se re-ejecuta solo con el Python de `.venv-voz` si falta cv2/whisper.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import traceback
import warnings
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
VIDEOS = (".mp4", ".mov", ".webm", ".m4v")
MD_MAX = 40


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


# (15-11 H77) TODO lo que el pipeline importa, también lo que se importa tarde: transnetv2_pytorch (limites_plano, etapa
# «cortes»). Con sólo cv2/truststore/whisper, Python312 pasaba el chequeo y las refs caían todas en cortes (IMPREVISTOS 24-10).
REQUISITOS = ("cv2", "truststore", "whisper", "transnetv2_pytorch")


def _reejecutar_si_falta():
    import importlib.util
    if all(importlib.util.find_spec(m) is not None for m in REQUISITOS):
        return
    for py in (RAIZ / ".venv-voz" / "Scripts" / "python.exe", Path(r"C:\Program Files\Python312\python.exe")):
        if py.exists() and str(py).lower() != str(Path(sys.executable)).lower():
            r = subprocess.run([str(py), str(Path(__file__).resolve()), *sys.argv[1:]],
                               env={**os.environ, "PYTHONUTF8": "1"})
            sys.exit(r.returncode)
    sys.exit(f"ningún Python con {' + '.join(REQUISITOS)} (usar .venv-voz/Scripts/python.exe)")


if __name__ == "__main__":
    _reejecutar_si_falta()

warnings.filterwarnings("ignore")
import logging  # noqa: E402
logging.getLogger("google_genai").setLevel(logging.ERROR)   # «Direct use of automatic function calling…» ensucia stdout
logging.getLogger("google_genai.models").setLevel(logging.ERROR)
try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass
sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
import ref_cache  # noqa: E402 — caché global de referencias por contenido (05-10)

PY = sys.executable
ENV = {**os.environ, "PYTHONUTF8": "1"}


# ---------------------------------------------------------------- utilidades
class Log:
    def __init__(self, path, verbose):
        self.f = path
        self.verbose = verbose
        self.lock = threading.Lock()
        path.parent.mkdir(parents=True, exist_ok=True)

    def __call__(self, msg):
        linea = f"{time.strftime('%H:%M:%S')} {msg}"
        with self.lock:
            with open(self.f, "a", encoding="utf-8") as fh:
                fh.write(linea + "\n")
            if self.verbose:
                print(linea, file=sys.stderr, flush=True)


def fresh(out, *ins):
    out = Path(out)
    if not out.exists() or out.stat().st_size < 2:
        return False
    t = out.stat().st_mtime
    return all(Path(i).exists() and Path(i).stat().st_mtime <= t for i in ins)


def jload(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def jsave(p, d):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def ffprobe_dur(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


class Falla(RuntimeError):
    pass


MEMORIA = ("MemoryError", "Insufficient memory", "Unable to allocate", "OutOfMemory", "out of memory", "Cannot allocate",
           "bad allocation")      # «bad allocation» = RapidOCR/onnxruntime sin RAM (02-10: jj1 en A con 0,3 GB libres)


def correr(cmd, log, rotulo, timeout=1800, intentos=3, cola=500):
    """Subproceso con tope de tiempo y REINTENTO si murió por falta de memoria (la máquina la comparte con otras
    sesiones y el navegador: en la 1ª corrida real, 02-10, tres etapas cayeron por `MemoryError` y una quedó
    colgada para siempre porque ffmpeg bloqueó su pipe)."""
    for n in range(1, intentos + 1):
        t = time.time()
        try:
            r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8", errors="replace",
                               env=ENV, timeout=timeout)
        except subprocess.TimeoutExpired:
            log(f"[{rotulo}] TIMEOUT {timeout}s intento {n}")
            if n < intentos and timeout <= 600:    # etapas cortas colgadas por memoria: matar y reintentar
                continue
            raise Falla(f"{rotulo}: más de {timeout} s")
        out = ((r.stdout or "") + (r.stderr or "")).strip()
        err_lineas = [l for l in (r.stderr or "").splitlines() if l.strip().startswith("!")]   # rechazos de Gemini
        log(f"[{rotulo}] rc={r.returncode} {time.time() - t:.0f}s intento {n} :: {(r.stdout or '').strip()[-cola:]}"
            + (f"\n    rechazos: {' | '.join(l.strip()[:110] for l in err_lineas[:8])}" if err_lineas else "")
            + (f"\n    stderr: {(r.stderr or '').strip()[-300:]}" if r.returncode else ""))
        if not r.returncode:
            return out
        if n < intentos and any(m in out for m in MEMORIA):
            time.sleep(20 * n)
            continue
        raise Falla(f"{rotulo}: {out[-200:]}")


# ---------------------------------------------------------------- Whisper (un modelo, un hilo a la vez)
_W = {"model": None, "lock": threading.Lock(), "libre": threading.Event()}


def hilo_whisper(refs, forzar, evt, err, log, candado=False):
    """UN hilo aparte transcribe todo lo que falta (el modelo Whisper no se comparte entre hilos) y avisa por
    referencia (`evt[stem]`); al terminar suelta el modelo (~1,5 GB de RAM + VRAM: la RAM la necesitan después el
    OCR, B y C — éstas esperan `libre` — y la VRAM la música). Si lo hiciera cada trabajador del pool, los 4
    primeros esperarían a `libre` ocupando el pool mientras las demás referencias no arrancan: bloqueo.
    `candado=True` (modo --sin-gemini): la GPU de Whisper va dentro de `with gpu(...)`, tomado recién cuando hay algo para
    transcribir (con todo en caché no se pide) y soltado DESPUÉS de liberar el modelo."""
    import contextlib
    pila = contextlib.ExitStack()
    tomado = False
    try:
        for r in refs:
            try:
                if not forzar and fresh(r.tr, r.video):
                    r.t["T"], r.estado["T"] = 0.0, "caché"
                    continue
                if candado and not tomado:
                    sys.path.insert(0, str(RAIZ))
                    from scripts.comun.gpu_lock import gpu
                    t_c = time.time()
                    pila.enter_context(gpu("analizar_referencias whisper"))
                    tomado = True
                    log(f"[T] candado GPU tomado tras esperar {time.time() - t_c:.0f} s")
                t = time.time()
                log(f"[T {r.stem}] …")
                n = transcribir(r.video, r.tr, log, forzar)
                r.t["T"], r.estado["T"] = round(time.time() - t, 1), "ok"
                log(f"[T {r.stem}] {n} palabras · {r.t['T']} s")
            except Exception as e:  # noqa: BLE001
                err[r.stem] = str(e)[:150] or e.__class__.__name__
                log(f"[T {r.stem}] FALLO {err[r.stem]}")
            finally:
                evt[r.stem].set()
    finally:
        with _W["lock"]:
            if _W["model"] is not None:
                import gc
                _W["model"] = None
                # 03-10: `transcribir.py` guarda el modelo en su global `_MODEL`; sin soltarlo ahí, Whisper (~3 GB fp32) quedaba en la
                # GPU y Gemma cargaba con 8,79 GB en una placa de 8 GB (desborde a memoria compartida: V ~3× más lenta)
                if "transcribir" in sys.modules:
                    sys.modules["transcribir"]._MODEL = None
                gc.collect()
                try:
                    import torch
                    torch.cuda.empty_cache()
                except Exception:  # noqa: BLE001
                    pass
                log("[T] modelo Whisper liberado")
        pila.close()
        _W["libre"].set()


def transcribir(video, destino, log, forzar=False):
    """03-10 (Leandro: «para la etapa de la voz/transcripción debés usar lo mismo que usás para la transcripción al editar»):
    1) voz AISLADA con el motor de edición (`scripts/audio/aislar_voz.aislar`, MOTOR_VOZ) -> `<an>/_work/_voz/<ref>.wav` (caché);
    2) `transcribir.transcribir` (Whisper medium + guarda de cola por VAD) sobre ESA pista — la copia que vivía acá se borró;
    3) la envolvente RMS de la voz aislada (20 fps) -> `<ref>_rms.json` (la usan Q —boca contra la voz— y A-texto —voz real—).
    Sin el motor (falla de separación) se transcribe la mezcla y se avisa (`_voz: mezcla`)."""
    with _W["lock"]:
        for p in (RAIZ, RAIZ / "scripts" / "audio", RAIZ / "scripts" / "analisis"):
            if str(p) not in sys.path:
                sys.path.insert(0, str(p))
        import transcribir as TR
        import banco_b_boca as BB
        voz = voz_de(destino, video)
        if forzar and voz.exists():          # --rehacer = en frío: también la separación
            voz.unlink()
        fuente = "mezcla"
        try:
            if not voz.exists():
                aislar_en_subproceso(video, voz)
            fuente = MOTOR_VOZ
        except Exception as e:  # noqa: BLE001
            log(f"[T {video.stem}] SIN voz aislada ({str(e)[:100]}): se transcribe la mezcla")
        with tempfile.TemporaryDirectory() as tmp:
            src = voz if fuente != "mezcla" else Path(tmp) / "a.wav"
            if fuente == "mezcla":   # wav ASCII temporal (un nombre con emoji rompe a Whisper)
                r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vn", "-ac", "1", "-ar", "16000", str(src)],
                                   capture_output=True)
                if r.returncode:
                    raise Falla("ffmpeg no extrajo el audio: " + r.stderr.decode("utf8", "replace")[-200:])
            if _W["model"] is None:
                _W["model"] = TR.cargar_modelo()
            texto, words, aviso = TR.transcribir(str(src), _W["model"])
            if aviso:
                log(f"[T {video.stem}] {aviso.strip()}")
            rms = BB.rms_audio(src, 10 ** 6)
    jsave(destino, {"language": "es", "text": texto, "words": words, "_voz": fuente})
    jsave(voz.with_name(voz.stem + "_rms.json"), {"fps": BB.FPS_B, "fuente": fuente, "rms": rms})
    return len(words)


MOTOR_VOZ = "voz-llena"   # motor de `aislar_voz` para la etapa T. Medido en R68 (03-10, `scripts/analisis/medir_voz_aislada.py`):
                          # voz y voz-llena dan las MISMAS palabras (jj1 928, jj3 477…) y alucinaciones (1, jj2) y el mismo `quien`;
                          # voz-llena deja pasar menos música (jj7, sin voz: 18,1 s sobre −40 dB contra 20,7) y es el de edición FOUNDER


def aislar_en_subproceso(video, voz):
    """`aislar_voz.py` (CLI de edición, motor MOTOR_VOZ) en un PROCESO APARTE: al salir libera TODA su VRAM. En el mismo proceso el
    Mel-RoFormer quedaba retenido (~3 GB) y Gemma cargaba con 8,79 GB en una GPU de 8 GB -> desborde a memoria compartida, V 3× más
    lenta (03-10, R71). Se llama con el candado de GPU ya tomado por la etapa T."""
    voz.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run([str(PY), str(RAIZ / "scripts" / "audio" / "aislar_voz.py"), str(video), "--motor", MOTOR_VOZ, "--out", tmp],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        f = next(Path(tmp).glob(f"*_voz_{MOTOR_VOZ}.wav"), None)
        if r.returncode or f is None:
            raise Falla(f"aislar_voz rc={r.returncode}: {(r.stderr or '')[-200:]}")
        shutil.move(str(f), str(voz))


def voz_de(tr, video):
    """Pista de voz aislada de una referencia: <_analisis>/_work/_voz/<ref>.wav (tr = <_referencias>/edit/transcripts/<ref>.json)."""
    return Path(tr).parents[2] / "_analisis" / "_work" / "_voz" / f"{Path(video).stem}.wav"


def voz_rms(tr, video):
    """Envolvente RMS (20 fps) de la voz aislada, o None si no hay (transcripción sobre la mezcla)."""
    p = voz_de(tr, video)
    p = p.with_name(p.stem + "_rms.json")
    if not p.exists():
        return None
    d = jload(p)
    return d["rms"] if d.get("fuente") != "mezcla" else None


# ---------------------------------------------------------------- una referencia
class Ref:
    def __init__(self, video, an, tr_dir, tanda):
        self.video = video
        self.stem = video.stem
        self.tanda = tanda
        w = an / "_work"
        self.tr = tr_dir / f"{self.stem}.json"
        self.piloto = w / "_piloto-gemini" / f"{self.stem}.json"
        self.gcache = w / "_piloto-gemini" / "_cache"
        self.ocr_raw = w / "_paso-A" / "_ocr" / f"{self.stem}.json"
        self.ocr_txt = w / "_paso-A" / "_txt" / f"{self.stem}.json"
        self.A = w / "_paso-A" / f"{self.stem}.json"
        self.B = w / "_paso-B" / f"{self.stem}.json"
        self.C = w / "_paso-C" / f"{self.stem}.json"
        self.ABC = w / "_paso-ABC" / f"{self.stem}.json"
        self.ABC2 = w / "_paso-ABC2" / f"{self.stem}.json"
        self.s_cache = w / "_paso-ABC2" / "_cache" / f"{self.stem}.json"
        self.s_img = w / "_paso-ABC2" / "_cache" / "img" / self.stem
        self.final = an / f"{self.stem}.json"
        self.md = an / f"{self.stem}.md"
        self.dur = 0.0
        self.t = {}        # etapa -> segundos (0 = caché)
        self.estado = {}   # etapa -> 'caché' | 'ok'
        self.error = None


def etapa(r, nombre, out, ins, fn, forzar, log):
    t = time.time()
    if not forzar and out is not None and fresh(out, *ins):
        r.t[nombre], r.estado[nombre] = 0.0, "caché"
        return
    log(f"[{nombre} {r.stem}] …")
    fn()
    r.t[nombre], r.estado[nombre] = round(time.time() - t, 1), "ok"
    log(f"[{nombre} {r.stem}] listo {r.t[nombre]} s")


def pipeline(r, a, sems, log):
    forzar = a.rehacer
    v = r.video
    # T — la transcripción la hace `hilo_whisper`; acá sólo se espera la de ESTA referencia
    sems["tr_evt"][r.stem].wait()
    if r.stem in sems["tr_err"]:
        raise Falla(f"T: {sems['tr_err'][r.stem]}")

    # G — Gemini estructurado (UNA llamada con el video)
    def hacer_g():
        cmd = [PY, AQUI / "analizar_referencia.py", v, "--out", r.piloto, "--cache", r.gcache]
        if r.tr.exists():
            cmd += ["--transcript", r.tr]
        if forzar:
            cmd.append("--rehacer")
        if a.media_res:
            cmd += ["--media-res", a.media_res]
        if a.g_fps:
            cmd += ["--fps", a.g_fps]
        with sems["gemini"]:
            # una llamada normal tarda 20-80 s; una colgada (visto 02-10: 17 min sin respuesta) se corta y se repite
            correr(cmd, log, f"G {r.stem}", timeout=420, intentos=2)
    etapa(r, "G", r.piloto, [v, r.tr], hacer_g, forzar, log)
    piloto = jload(r.piloto)

    # A / B / C — a la vez (OCR es CPU: semáforo propio)
    def hacer_a():
        _W["libre"].wait()      # el modelo Whisper (~1,5 GB de RAM) se suelta antes del OCR, B y C
        if r.ocr_raw.exists() and (forzar or r.ocr_raw.stat().st_mtime < r.piloto.stat().st_mtime):
            r.ocr_raw.unlink()   # el OCR muestrea también el medio de cada plano: si el piloto cambió, se rehace
        r.ocr_raw.parent.mkdir(parents=True, exist_ok=True)
        r.ocr_txt.parent.mkdir(parents=True, exist_ok=True)
        ENV["OCR_THREADS"] = str(max(2, (os.cpu_count() or 8) // (max(1, a.ocr_hilos) + 1)))   # hilos repartidos
        with sems["ocr"]:
            correr([PY, AQUI / "texto_en_video.py", v, "--planos", r.piloto, "--out", r.ocr_txt, "--cache", r.ocr_raw,
                    "--fps", a.ocr_fps], log, f"A {r.stem}")
        sys.path.insert(0, str(AQUI))
        from fusionar_ocr import fusionar
        jsave(r.A, fusionar(piloto, jload(r.ocr_txt)))

    # B y C decodifican el video entero a numpy (cientos de MB para uno de 5 min): de a UNA por vez, en subproceso
    # (si la máquina se queda sin memoria falla limpio y se reintenta; en proceso se colgaba).
    def hacer_b():
        r.B.parent.mkdir(parents=True, exist_ok=True)
        _W["libre"].wait()
        with sems["mem"]:
            correr([PY, AQUI / "transiciones_video.py", v, "--planos", r.piloto, "--out", r.B], log, f"B {r.stem}",
                   timeout=300)

    def hacer_c():
        _W["libre"].wait()
        with sems["mem"]:
            correr([PY, RAIZ / "scripts" / "analisis" / "paso_c.py", "--uno", r.piloto, v, r.C], log, f"C {r.stem}",
                   timeout=300)

    with ThreadPoolExecutor(3) as ex:
        fs = [ex.submit(etapa, r, "A", r.A, [r.piloto], hacer_a, forzar, log),
              ex.submit(etapa, r, "B", r.B, [r.piloto], hacer_b, forzar, log),
              ex.submit(etapa, r, "C", r.C, [r.piloto], hacer_c, forzar, log)]
        for f in fs:
            f.result()

    # F — fusión
    def hacer_f():
        sys.path.insert(0, str(AQUI))
        from fusionar_pasos import fusionar_dicts
        jsave(r.ABC, fusionar_dicts(json.loads(json.dumps(piloto)),
                                    {"_paso-A": jload(r.A), "_paso-B": jload(r.B), "_paso-C": jload(r.C)}))
    etapa(r, "F", r.ABC, [r.A, r.B, r.C], hacer_f, forzar, log)

    # S — segunda lectura (UNA llamada con imágenes)
    def hacer_s():
        sys.path.insert(0, str(AQUI))
        sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
        import gemini
        import segunda_lectura
        with sems["gemini"]:
            for n in (1, 2):      # tope corto por intento (90 s) y total (200 s): rota clave/modelo; 2 rondas
                try:
                    out, linea = segunda_lectura.segunda_de(
                        jload(r.ABC), v, r.s_img, r.s_cache, [gemini.MEDIDO], usar_cache=not forzar,
                        timeout=90, presupuesto=200, log=lambda m: log(f"[S {r.stem}] {m.strip()}"))
                    break
                except gemini.SinCapacidad as e:
                    log(f"[S {r.stem}] ronda {n} sin capacidad: {str(e)[:200]}")
                    if n == 2:
                        raise Falla(f"S: Gemini sin capacidad ({str(e)[:100]})")
                    time.sleep(20)
        jsave(r.ABC2, out)
        log(f"[S {r.stem}] {linea}")
    etapa(r, "S", r.ABC2, [r.ABC], hacer_s, forzar, log)


# ---------------------------------------------------------------- derivados para los .md
def palabras_de(r):
    if not r.tr.exists():
        return []
    d = jload(r.tr)
    return [w for w in d.get("words", []) if w.get("type", "word") == "word"]


def dicho(words, t0, t1, n=70):
    s = " ".join(w["text"].strip() for w in words if t0 <= (w["start"] + w["end"]) / 2 < t1)
    return s if len(s) <= n else s[:int(n * 0.65)] + " […] " + s[-int(n * 0.3):]


def tramos_de(planos):
    out = []
    for p in planos:
        k = "persona_sola" if p["quien"] == "aroll" else ("placa" if p["quien"] == "placa" else "broll")
        if out and out[-1]["tipo"] == k:
            out[-1]["t1"] = p["t1"]
        else:
            out.append({"t0": p["t0"], "t1": p["t1"], "tipo": k})
    return out


def _analisis_mod(nombre):
    """`scripts/analisis/<nombre>.py` (habla_camara, espacios) sin depender del orden de sys.path."""
    p = str(RAIZ / "scripts" / "analisis")
    if p not in sys.path:
        sys.path.insert(0, p)
    return __import__(nombre)


def formato_de(d):
    pl, dur = d["planos"], max(d["dur_s"], 0.1)
    tt = lambda f: sum(p["t1"] - p["t0"] for p in pl if f(p))  # noqa: E731
    aroll = tt(lambda p: p["quien"] == "aroll") / dur
    hc = d.get("habla_camara")
    if hc:   # 07-11: MEDIDO (boca + mirada/yaw, habla_camara.py); «quien == aroll» perdía 189 de 298 planos que hablan
        habla = hc["pct"]["habla_a_camara"] + hc["pct"]["habla_sin_mirar"]
    else:
        habla = tt(lambda p: p["quien"] == "aroll" or p.get("tipo_imagen") == "habla_a_camara") / dur
    comp = {c: tt(lambda p, c=c: p["composicion"] == c) / dur for c in ("split_h", "split_v", "insert", "pip", "apilado")}
    tipos = {}
    for p in pl:
        if p["quien"] != "aroll":
            tipos[p.get("tipo_imagen")] = tipos.get(p.get("tipo_imagen"), 0) + p["t1"] - p["t0"]
    top = max(tipos, key=tipos.get) if tipos else "otro"
    if comp["split_h"] + comp["split_v"] >= 0.25:
        f = "pantalla dividida"
    elif comp["pip"] >= 0.25:
        f = "PIP (persona chica sobre imagen)"
    elif aroll >= 0.6:
        f = "talking-head" + (" con inserts" if comp["insert"] >= 0.1 else "")
    elif aroll >= 0.1 or habla >= 0.3:
        f = "mixto a-roll + b-roll" + (" con inserts" if comp["insert"] >= 0.1 else "")
    else:
        f = f"VO sobre b-roll ({top})"
    hv = "HABLA en cuadro" if habla >= 0.5 else (f"habla {habla:.0%} / resto VO" if habla >= 0.1 else "VO (no habla en cuadro)")
    if hc:
        hv = _analisis_mod("habla_camara").formato(hc)
    return f, hv, aroll


SUB_TXT = {"caja_blanca_texto_negro": "caja blanca/texto negro", "mayus_caja_color_por_palabra": "MAYÚS caja de color por palabra",
           "blanco_sin_caja": "blanco sin caja", "blanco_contorno_sin_caja": "blanco con contorno", "otro": "otro"}


def sub_txt(s):
    if not s or not s.get("hay"):
        return "sin subtítulo"
    x = SUB_TXT.get(s.get("estilo"), s.get("estilo") or "?")
    if s.get("color_caja") and s["color_caja"].lower() not in x.lower() and s.get("estilo") != "caja_blanca_texto_negro":
        x += f" {s['color_caja']}"
    y = s.get("y_centro")
    return f"{x} · y={y:.2f}" + (" fija" if s.get("altura_fija") else " móvil") if y is not None else x


def trans_txt(d):
    tr = d.get("transiciones") or []
    if not tr:
        return "cortes secos (sin transiciones)"
    cnt = {}
    for t in tr:
        cnt[t["tipo"]] = cnt.get(t["tipo"], 0) + 1
    return f"{len(d['planos']) - 1} cortes · transiciones: " + ", ".join(f"{n} {k}" for k, n in sorted(cnt.items()))


def pos_caja(c):
    if not c:
        return ""
    yc, xc = (c[1] + c[3]) / 2, (c[0] + c[2]) / 2
    return (("arriba" if yc < 0.33 else "centro" if yc < 0.66 else "abajo") + "-" +
            ("izq" if xc < 0.33 else "centro" if xc < 0.66 else "der") + f" y={yc:.2f}")


def ts(planos, rango=False):
    return ", ".join((f"{p['t0']:.0f}-{p['t1']:.0f}" if rango else f"{p['t0']:.0f}") for p in planos[:6])


def dudosos(piloto, d, words):
    out = []
    pp, fp = piloto["planos"], d["planos"]
    if len(pp) == len(fp):
        m = [(a, b) for a, b in zip(pp, fp) if a.get("medio") and b.get("medio") and a["medio"] != b["medio"]]
        if m:
            out.append(f"medio foto/video: Gemini y la medición no coinciden en {len(m)} planos "
                       f"({ts([b for _, b in m])}) — manda la medición")
        c = [b for a, b in zip(pp, fp) if b["composicion"] == "insert" and b.get("caja") and a.get("caja") == b["caja"]]
        if c:
            out.append(f"caja de insert sin confirmar por geometría en {len(c)} planos ({ts(c)})")
        c = [b for a, b in zip(pp, fp) if b["composicion"] in ("split_h", "split_v") and a.get("costura") is not None
             and b.get("costura") is not None and abs(a["costura"] - b["costura"]) > 0.05]
        if c:
            out.append(f"costura: Gemini y geometría difieren >0,05 en {len(c)} planos ({ts(c)})")
    if words:
        sinvoz = []
        for p in fp:
            if p["quien"] == "aroll" and p["t1"] - p["t0"] >= 1.0:
                cub = sum(min(w["end"], p["t1"]) - max(w["start"], p["t0"]) for w in words
                          if w["end"] > p["t0"] and w["start"] < p["t1"])
                if cub / (p["t1"] - p["t0"]) < 0.15:
                    sinvoz.append(p)
        if sinvoz:
            out.append(f"a-roll sin voz en {len(sinvoz)} planos ({ts(sinvoz, True)}): ¿VO?")
    gt = [t for t in piloto.get("transiciones") or []]
    ft = d.get("transiciones") or []
    solo_g = [t for t in gt if not any(abs(t["t"] - u["t"]) <= 0.5 for u in ft)]
    solo_f = [t for t in ft if not any(abs(t["t"] - u["t"]) <= 0.5 for u in gt)]
    if solo_g:
        out.append("transición que sólo vio Gemini (el detector no): " + ", ".join(f"{t['tipo']} {t['t']:.1f}" for t in solo_g[:4]))
    if solo_f:
        out.append("transición que sólo vio el detector/2ª lectura: " + ", ".join(f"{t['tipo']} {t['t']:.1f}" for t in solo_f[:4]))
    err = (piloto.get("_meta") or {}).get("errores_validacion")
    if err:
        out.append(f"la respuesta de Gemini tuvo {len(err)} errores de validación")
    sp, sf = piloto.get("subtitulo") or {}, d.get("subtitulo") or {}
    if sp.get("hay") and sf.get("fuente_pos") != "ocr":
        out.append("subtítulo visto por Gemini pero NO confirmado por OCR (posición = la de Gemini)")
    return out


def escribir_md(r, d, piloto, ocr_txt, words, dud=None):
    """`dud` = lista de DUDOSOS ya calculada (modo --sin-gemini); sin ella se comparan Gemini y la medición (`dudosos`)."""
    f, hv, aroll = formato_de(d)
    pl = d["planos"]
    st = d.get("estructura") or {}
    L = [f"# {r.stem} — {d['dur_s']:.0f} s · {f} · {hv}"]
    tr = st.get("tramos") or tramos_de(pl)
    L.append(f"estructura: b-roll hasta {st.get('broll_hasta_s', 0):.1f} s · persona sola {aroll:.0%} · "
             + " · ".join(f"{t['t0']:.1f}-{t['t1']:.1f} {'PERSONA' if t['tipo'] == 'persona_sola' else t['tipo']}" for t in tr[:8])
             + (f" · (+{len(tr) - 8} tramos)" if len(tr) > 8 else ""))
    # lo que no es la tabla
    otros = []
    ovs = d.get("overlays") or []
    for o in ovs[:5]:
        otros.append(f"overlay {o['t0']:.1f}-{o['t1']:.1f} {o.get('tipo')} " + (f"«{(o.get('texto') or '')[:50]}» " if o.get("texto") else "")
                     + f"({pos_caja(o.get('caja'))})")
    if len(ovs) > 5:
        otros.append(f"overlays: +{len(ovs) - 5} más (ver .json)")
    if not ovs:
        otros.append("overlays: ninguno")
    otros.append("subtítulo: " + sub_txt(d.get("subtitulo")))
    otros.append(trans_txt(d) + (" · en " + ", ".join(f"{t['t']:.1f}" for t in d['transiciones'][:8])
                                 if d.get("transiciones") else ""))
    for p in pl:
        if p.get("tipo_imagen") == "endcard" or p["quien"] == "placa":
            txt = []
            for e in (ocr_txt.get("texto_de_imagen") or []) + (ocr_txt.get("overlays") or []):
                if e["t0"] < p["t1"] and e["t1"] > p["t0"] and e.get("texto") and e["texto"] not in txt:
                    txt.append(e["texto"])
            otros.append(f"endcard {p['t0']:.1f}-{p['t1']:.1f}: {p.get('desc', '')[:60]}" + (f" · textos «{' / '.join(txt)[:90]}»" if txt else ""))
            break
    if d.get("habla_camara"):          # 07-11: habla a cámara MEDIDO + mismo espacio entre planos
        otros.append(_analisis_mod("habla_camara").linea_md(d["habla_camara"]))
    if d.get("espacios") is not None:
        otros.append(_analisis_mod("espacios").linea_md(d["espacios"]))
    mu = d.get("_musica") or {}
    otros.append("música: " + ("SÍ" if d.get("musica") else "no" if d.get("musica") is False else "sin medir")
                 + (" (PARCIAL)" if mu.get("parcial") else "") + (f" · {mu['cancion']}" if mu.get("cancion") else ""))
    if dud is None:
        dud = dudosos(piloto, d, words)
    cola = [f"DUDOSOS ({len(dud)}): " + (dud[0] if dud else "ninguno")] + [f"  · {x}" for x in dud[1:4]]
    if len(dud) > 4:
        cola.append(f"  · +{len(dud) - 4} más (ver _corrida.json)")
    libres = MD_MAX - len(L) - len(otros) - len(cola) - 1
    filas = [(p["t0"], p["t1"], p) for p in pl]
    if len(filas) > max(libres, 6):   # demasiados planos: se agrupan los consecutivos iguales
        g = []
        for t0, t1, p in filas:
            k = (p["quien"], p["composicion"], p.get("tipo_imagen"))
            if g and g[-1][2] == k:
                g[-1][1] = t1
                g[-1][4] += 1
            else:
                g.append([t0, t1, k, p, 1])
        filas = [(x[0], x[1], x[3], x[4]) for x in g]
    else:
        filas = [(t0, t1, p, 1) for t0, t1, p in filas]
    L.append("planos (t · quien·composición·imagen·medio · frase):")
    cupo = max(MD_MAX - len(L) - len(otros) - len(cola) - 1, 3)
    for t0, t1, p, n in filas[:cupo]:
        sig = {"habla_a_camara": "HC", "habla_sin_mirar": "HP", "mira_sin_hablar": "MC"}.get(
            (p.get("habla_camara") or {}).get("modo")) if n == 1 else None
        L.append(f"{t0:6.1f}-{t1:6.1f} {p['quien']}·{p['composicion']}·{p.get('tipo_imagen')}·{p.get('medio') or '?'}"
                 + (f" ×{n}" if n > 1 else "") + (" B/N" if p.get("bn") else "")
                 + (f" ·{sig}" if sig else "") + (f" ·{p['espacio']}" if n == 1 and p.get("espacio") else "")
                 + f" «{dicho(words, t0, t1, 60)}»")
    if len(filas) > cupo:
        L[-1] += f"   (+{len(filas) - cupo} filas más en el .json)"
    L += otros + cola
    r.md.write_text("\n".join(L[:MD_MAX]) + "\n", encoding="utf-8")
    return len(dud), dud


def escribir_estructura(an, refs_dir, tanda, sin_gemini=False):
    L = [f"# Estructura de las referencias de {tanda.name}", "",
         "> `scripts/verificar/analizar_referencias.py` (sin Claude). Detalle de cada una: `_analisis/<ref>.md`; "
         + ("**modo --sin-gemini (0 llamadas a Gemini)**: los DUDOSOS son lo que no tiene ganador local o cae en la zona de duda de su "
            "umbral (overlays, flechas/círculos, medio foto/video, tipo_imagen poco seguro)." if sin_gemini else
            "los DUDOSOS (Gemini y medición no coinciden) se resuelven con `leer_frames.py`, no mirando cuadros."), ""]
    for jf in sorted(an.glob("*.json")):
        if jf.name.startswith("_"):
            continue
        d = jload(jf)
        f, hv, aroll = formato_de(d)
        st = d.get("estructura") or {}
        mu = d.get("musica")
        dud = (d.get("_meta") or {}).get("n_dudosos", "?")
        L.append(f"- **{jf.stem}** ({d['dur_s']:.0f} s): {f} · {hv} · b-roll hasta {st.get('broll_hasta_s', 0):.0f} s "
                 f"(persona sola {aroll:.0%})")
        L.append(f"  {trans_txt(d)} · sub: {sub_txt(d.get('subtitulo'))} · música: "
                 f"{'SÍ' if mu else 'no' if mu is False else '?'} · {dud} dudosos")
    (refs_dir / "_ESTRUCTURA.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def conservar_musica_previa(mj, previo, log):
    """`musica_referencias.py` REESCRIBE `_musica.json` sólo con las referencias que pudo separar esta vez: si una falla
    (jj1, 333 s de audio, sin memoria: 02-10, R68) desaparece de `referencias` y de `mapa`/`piezas`, y `editar.py` deja
    de ver la música de esa pieza. Lo que ya estaba medido y ahora falta se vuelve a poner."""
    if not previo or not mj.exists():
        return
    nuevo = jload(mj)
    perdidas = [s for s in (previo.get("referencias") or {}) if s not in (nuevo.get("referencias") or {})]
    if not perdidas:
        return
    for s in perdidas:
        nuevo.setdefault("referencias", {})[s] = previo["referencias"][s]
    for p, rr in (previo.get("mapa") or {}).items():
        if rr in perdidas:
            nuevo.setdefault("mapa", {})[p] = rr
            if (previo.get("piezas") or {}).get(p):
                nuevo.setdefault("piezas", {})[p] = previo["piezas"][p]
            else:
                nuevo["sin_musica"] = sorted(set(nuevo.get("sin_musica") or []) | {p})
    jsave(mj, nuevo)
    log(f"[M] _musica.json: se CONSERVÓ lo medido antes de {', '.join(perdidas)} (esta vez no se pudo separar)")


def hacer_musica(a, tanda, refs_dir, refs, log):
    """M — música en serie (GPU), si falta. -> (segundos, nota, {ref: medida})."""
    t_m, nota_m = 0.0, ""
    mj = refs_dir / "_musica.json"
    if not a.sin_musica:
        previo = jload(mj) if mj.exists() else {}
        medidas = previo.get("referencias", {})
        if a.rehacer or any(r.stem not in medidas for r in refs):
            t = time.time()
            try:
                cmd = [PY, RAIZ / "scripts" / "musica" / "musica_referencias.py", tanda]
                if a.rehacer:
                    cmd.append("--rehacer")
                sal = correr(cmd, log, "M", timeout=3600, cola=1500)
                if "!!" in sal:
                    nota_m = "música: alguna referencia NO se pudo separar (ver log)"
            except Falla as e:
                nota_m = f"música FALLÓ: {str(e)[:120]}"
            t_m = time.time() - t
            conservar_musica_previa(mj, previo, log)
        else:
            nota_m = "música: ya medida"
    medidas = jload(mj).get("referencias", {}) if mj.exists() else {}
    return t_m, nota_m, medidas


# ---------------------------------------------------------------- modo --sin-gemini
def construir_subtitulo(s, est, dur):
    """`subtitulo` del esquema: posición y altura fija de `eventos_video`, estilo/color/karaoke/mayúsculas de `banco_a_04_estilo`."""
    s = s or {}
    if not s.get("hay"):
        return {"hay": False, "estilo": None, "color_caja": None, "mayusculas": None, "karaoke": None, "y_centro": None,
                "altura_fija": None, "fuente_pos": "eventos_video"}
    est = est or {}
    return {"hay": True, "estilo": est.get("estilo"), "color_caja": est.get("color_caja"),
            "mayusculas": est.get("mayusculas", s.get("mayusculas")), "karaoke": est.get("karaoke"),
            "y_centro": s.get("y_centro"), "altura_fija": s.get("altura_fija"), "h_letra": s.get("h_letra"),
            "fuente_pos": "eventos_video", "n_obs": s.get("n_obs"),
            "tramos": [{"t0": 0.0, "t1": round(dur, 2), "y": s.get("y_centro")}]}


def planos_para_espacios(SG, d):
    """Planos de `b_clasif.json` con el `tipo_imagen` de Gemma (`espacios.sin_lugar()`: placa fuera; 3D/ilustración
    fuera sólo si son anatómicos — 07-11 v2, una escena animada con lugar se compara)."""
    clasif = SG.jload(d / "b_clasif.json")["clasif"]
    gp = (SG.jload(d / "gemma.json").get("planos") or []) if (d / "gemma.json").exists() else []
    return [dict(t0=round(c["t0"], 3), t1=round(c["t1"], 3), quien=c["quien"],
                 tipo_imagen=(gp[i] if i < len(gp) else {}).get("tipo_imagen")) for i, c in enumerate(clasif)]


def aplicar_habla_y_espacios(SG, dd, d, video, dur, words, log, ref=""):
    """07-11 (Leandro: «que el sistema identifique cuando la persona hable a cámara» + «misma escenografía entre
    planos»): `habla_camara` por plano + resumen (`habla_camara.py`, CPU, caché b_boca/b_clasif) y `espacio` por plano
    + `espacios` (`espacios.py`, de la caché de la etapa E). Sin caché → sin el campo (el .md no lo inventa)."""
    try:
        HC = _analisis_mod("habla_camara")
        cuadros, combos = HC.cargar_cache(d)
        if cuadros is not None:
            HC.aplicar(dd["planos"], cuadros, words, combos if combos and len(combos) == len(dd["planos"]) else None)
            dd["habla_camara"] = HC.resumen(dd["planos"], dd["dur_s"])
            for p in dd["planos"]:
                if p.get("_desc_derivada"):
                    p["desc"] = SG.descripcion(p)
    except Exception as e:  # noqa: BLE001
        log(f"[{ref}] habla_camara FALLO: {str(e)[:200]}")
    try:
        ES = _analisis_mod("espacios")
        res = ES.calcular(video, d / "ocr_denso.json", dd["planos"], dur, d)
        if res is not None:
            ES.aplicar(dd["planos"], res)
            dd["espacios"] = res
    except Exception as e:  # noqa: BLE001
        log(f"[{ref}] espacios FALLO: {str(e)[:200]}")
    return dd


def run_sin_gemini(a, tanda, refs_dir, an, refs, log, t_ini):
    """Modo --sin-gemini: las MISMAS salidas con herramientas locales (`scripts/analisis/sin_gemini.py`). Ver el docstring del módulo."""
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    ENV["HF_HUB_OFFLINE"] = "1"
    ENV["TRANSFORMERS_OFFLINE"] = "1"
    for p in (str(RAIZ / "scripts" / "analisis"), str(AQUI), str(RAIZ)):
        if p not in sys.path:
            sys.path.insert(0, p)
    import sin_gemini as SG
    from fusionar_eventos import fusionar as fusionar_ev
    log(f"[sin-gemini] HF_HUB_OFFLINE=1 · 0 llamadas a Gemini (no se importa gemini, analizar_referencia ni segunda_lectura) · "
        f"formas={'no' if a.sin_formas else 'sí'}")
    w = an / "_work_sin_gemini"
    forzar = a.rehacer
    sems = {"mem": threading.Semaphore(1), "tr_evt": {r.stem: threading.Event() for r in refs}, "tr_err": {}}
    threading.Thread(target=hilo_whisper, args=(refs, forzar, sems["tr_evt"], sems["tr_err"], log, True), daemon=True).start()

    def pipe(r):
        d = w / r.stem
        v = r.video
        p_cz, p_q, p_a, p_c = d / "cortes.json", d / "b_clasif.json", d / "eventos.json", d / "medio_bn.json"

        def hacer_cortes():   # 03-10: límites de limites_plano (`--cortes-viejo` = transiciones_video)
            with sems["mem"]:
                SG.jsave(p_cz, SG.cortes(v, r.dur, viejo=a.cortes_viejo))

        def cortes_de_otro_detector():   # caché de cortes hecha con el OTRO detector -> se rehace (y con ella Q, A, C, V)
            quiere = "transiciones_video" if a.cortes_viejo else SG.CORTES_DETECTOR
            return p_cz.exists() and SG.jload(p_cz).get("detector", "transiciones_video") != quiere

        def hacer_q():
            ff, boca = SG.extraer_b(v, r.dur, d, forzar, log)       # GPU: candado propio (gpu_lock) dentro
            cz = SG.jload(p_cz)
            sems["tr_evt"][r.stem].wait()          # 03-10: la boca se compara contra la energía de la VOZ AISLADA (etapa T)
            rv = voz_rms(r.tr, v)
            if rv is not None:
                boca = dict(boca, rms=rv)
            with sems["mem"]:
                clasif, pm = SG.clasificar_b(v, r.dur, cz["planos"], ff, boca)
            clasif, unidos = SG.unir_placas(clasif)   # 03-10: lo que entra en una endcard es animación, no un límite
            SG.jsave(p_q, {"clasif": clasif, "n_planos": len(clasif), "boca_contra": "voz_aislada" if rv is not None else "mezcla",
                           "placas_unidas": unidos})

        def hacer_a():
            clasif = SG.jload(p_q)["clasif"]
            planos = [{k: c[k] for k in ("t0", "t1", "quien", "composicion", "costura", "caja")} for c in clasif]
            with sems["mem"]:
                res = SG.texto_eventos(v, planos, d / "eventos_cache")
            est, n_est = SG.estilo_subtitulo(v, r.dur, res.get("subtitulo"), res.get("_lineas_ocr") or [])
            SG.jsave(d / "estilo.json", {"estilo": est, "cuadros_ocr_estilo": n_est,
                                         "textos_placas": SG.textos_placas(v, planos)})
            SG.jsave(p_a, res)

        def hacer_c():
            planos = SG.jload(p_q)["clasif"]
            with sems["mem"]:
                medios, amb, bn, movs = SG.medio_y_bn(v, planos)
            SG.jsave(p_c, {"medios": medios, "ambiguos": amb, "bn": bn, "movs": movs})

        etapa(r, "cortes", p_cz, [v], hacer_cortes, forzar or cortes_de_otro_detector(), log)
        etapa(r, "Q", p_q, [p_cz], hacer_q, forzar, log)
        etapa(r, "A", p_a, [p_q], hacer_a, forzar, log)

        def hacer_texto():      # A-texto (03-10): carteles / subtítulo / texto del insert con `clasificar_texto` (ver sin_gemini)
            sems["tr_evt"][r.stem].wait()          # la clasificación necesita la voz (words[] de Whisper)
            planos = [{k: c[k] for k in ("t0", "t1", "quien", "composicion", "costura", "caja")} for c in SG.jload(p_q)["clasif"]]
            with sems["mem"]:
                # 03-10: voz real también por la energía de la voz aislada (palabras sin voz debajo = alucinación)
                ws = SG.palabras_con_voz(palabras_de(r), voz_rms(r.tr, v))
                SG.jsave(d / "texto.json", SG.texto_clasificado(v, r.dur, planos, SG.jload(p_a), ws, d,
                                                               previas=[r.ocr_raw], log=log))
        if not a.texto_viejo:
            etapa(r, "At", d / "texto.json", [p_a, p_q] + ([r.tr] if r.tr.exists() else []), hacer_texto, forzar, log)
        etapa(r, "C", p_c, [p_q], hacer_c, forzar, log)

    def uno(r):
        import gc
        for n in (1, 2, 3):
            try:
                pipe(r)
                return
            except Exception as e:  # noqa: BLE001
                # la máquina se comparte (02-10: quedaban 0,3 GB libres): MemoryError -> las etapas hechas están en caché, se
                # reintenta lo que faltó (hasta 3 veces) en vez de dejar la referencia caída
                if (isinstance(e, MemoryError) or any(m in str(e) for m in MEMORIA)) and n < 3:
                    log(f"[{r.stem}] memoria insuficiente (intento {n}): se reintenta en {20 * n} s")
                    gc.collect()
                    time.sleep(20 * n)
                    continue
                r.error = str(e)[:200] or e.__class__.__name__
                log(f"[{r.stem}] FALLO: {r.error}\n{traceback.format_exc()[-900:]}")
                return

    t_pool = time.time()
    with ThreadPoolExecutor(max(1, a.hilos or 2)) as ex:
        list(ex.map(uno, refs))
    seg_pool = time.time() - t_pool

    # V — Gemma local: UNA carga para todas las referencias que lleguen sanas hasta acá (después de B: «B antes que C»)
    t_v, entradas = 0.0, []
    for r in refs:
        if r.error:
            continue
        d = w / r.stem
        p_g = d / "gemma.json"
        if not forzar and fresh(p_g, d / "b_clasif.json", d / "eventos.json", d / "cortes.json"):
            r.t["V"], r.estado["V"] = 0.0, "caché"
            continue
        clasif = SG.jload(d / "b_clasif.json")["clasif"]
        cz, res = SG.jload(d / "cortes.json"), SG.jload(d / "eventos.json")
        entradas.append({"ref": r.stem, "video": r.video, "dur": r.dur, "cache": str(d / "gemma_cache"),
                         "planos": [{k: c[k] for k in ("t0", "t1", "quien", "composicion", "costura", "caja")} for c in clasif],
                         "transiciones": cz["transiciones"], "cortes_falsos_scene": cz["cortes_falsos_scene"],
                         # 03-10: Gemma mira transiciones SÓLO en límites no secos/dudosos (sin los quitados dentro de una endcard)
                         "limites": None if cz.get("limites") is None else [
                             x for x in cz["limites"] if not any(abs(x["t"] - u) < 0.05
                                                                 for u in SG.jload(d / "b_clasif.json").get("placas_unidas") or [])],
                         "overlays": SG.overlays_candidatos(res)})
    if entradas:
        t = time.time()
        solo = [s for s in SG.SOLO_GEMMA if not (a.sin_formas and s == "formas")]
        log(f"[V] Gemma local sobre {len(entradas)} referencias · pasos {','.join(solo)}")
        hechas = set()   # 03-10: cada referencia se GUARDA al terminar (una falla a mitad de V ya no tira lo hecho: R68 perdió 50 min)

        def guardar_v(ref, o):
            SG.jsave(w / ref / "gemma.json", o)
            hechas.add(ref)
        try:
            SG.gemma(entradas, solo, None, lambda m: log(m), guardar=guardar_v)
        except Exception as e:  # noqa: BLE001
            log(f"[V] FALLO: {str(e)[:200]}\n{traceback.format_exc()[-900:]}")
            # 07-10 (R74): una falla puntual (ffmpeg no leyó NINGÚN cuadro de t2 y 30 min después sí) tiraba
            # las 6 referencias que faltaban. Se reintenta DE A UNA: la que vuelve a fallar queda sola en error.
            for x in [x for x in entradas if x["ref"] not in hechas]:
                try:
                    log(f"[V] reintento sola: {x['ref']}")
                    SG.gemma([x], solo, None, lambda m: log(m), guardar=guardar_v)
                except Exception as e2:  # noqa: BLE001
                    log(f"[V] FALLO {x['ref']} (sola): {str(e2)[:200]}")
                    e = e2
            for r in refs:
                if any(x["ref"] == r.stem for x in entradas) and r.stem not in hechas:
                    r.error = f"V: {str(e)[:150]}"
        t_v = time.time() - t
        for r in refs:
            if any(x["ref"] == r.stem for x in entradas) and not r.error:
                r.t["V"], r.estado["V"] = round(SG.jload(w / r.stem / "gemma.json")["_meta_banco_c"]["segundos_total_ref"], 1), "ok"

    # E — ESPACIOS (07-11): el FONDO de cada par de planos (sin persona ni textos) → mismo lugar. GPU (YOLO + SigLIP),
    # UNA carga para las refs sin caché. Una falla NO tira la ref: sigue sin `espacios` (el .md no lo inventa).
    t_e = time.time()
    try:
        ES = _analisis_mod("espacios")
        pend = []
        for r in refs:
            if r.error:
                continue
            d = w / r.stem
            if forzar:
                (d / "espacios_pares.npz").unlink(missing_ok=True)
            if ES.calcular(r.video, d / "ocr_denso.json", planos_para_espacios(SG, d), r.dur, d) is None:
                pend.append(r)
        if pend:
            from scripts.comun.gpu_lock import gpu
            with gpu("espacios " + ",".join(r.stem for r in pend)):
                modelos = ES.cargar_modelos()
                for r in pend:
                    t1 = time.time()
                    d = w / r.stem
                    ES.calcular(r.video, d / "ocr_denso.json", planos_para_espacios(SG, d), r.dur, d, modelos, r.stem)
                    r.t["E"], r.estado["E"] = round(time.time() - t1, 1), "ok"
                del modelos
                import torch
                torch.cuda.empty_cache()
        log(f"[E] espacios: {len(pend)} refs calculadas en {time.time() - t_e:.0f}s")
    except Exception as e:  # noqa: BLE001
        log(f"[E] FALLO (sigue sin espacios): {str(e)[:200]}\n{traceback.format_exc()[-600:]}")

    for r in refs:                 # los .md necesitan la transcripción (T corre en su hilo)
        sems["tr_evt"][r.stem].wait()
    t_m, nota_m, medidas = hacer_musica(a, tanda, refs_dir, refs, log)

    # F — esquema final + .md
    lineas, fallas, t_f = [], 0, time.time()
    for r in refs:
        if r.error:
            fallas += 1
            lineas.append(f"{r.stem}: FALLÓ — {r.error}")
            continue
        d = w / r.stem
        cz, res = SG.jload(d / "cortes.json"), SG.jload(d / "eventos.json")
        clasif = SG.jload(d / "b_clasif.json")["clasif"]
        est, mb = SG.jload(d / "estilo.json"), SG.jload(d / "medio_bn.json")
        gm = SG.jload(d / "gemma.json")
        sub = construir_subtitulo(res.get("subtitulo"), est.get("estilo"), r.dur)
        ovs = [dict(o, dudoso=True) for o in gm.get("overlays") or []]
        dd = SG.armar(f"{tanda.name}-{r.stem}", r.dur, cz, clasif, mb["medios"], mb["ambiguos"], mb["bn"], mb["movs"], gm, sub, ovs,
                      {k: v for k, v in (est.get("estilo") or {}).items() if k in ("origen", "n_muestras", "medidas")})
        dd = fusionar_ev(dd, res)          # eventos_video: y_centro/altura_fija, movimiento/apertura/salida por plano, elementos
        if not a.texto_viejo and (d / "texto.json").exists():    # A-texto: carteles/subtítulo/texto_insert de clasificar_texto
            dd = SG.aplicar_texto(dd, SG.jload(d / "texto.json"), gm.get("overlays") or [])
        for p, m in zip(dd["planos"], mb["medios"]):
            if m is not None:              # el medio foto/video es el de paso_c (ganador), no el de movimiento_plano
                p["medio"] = m
        (dd.get("eventos") or {}).pop("_lineas_ocr", None)
        dd["estructura"]["tramos"] = tramos_de(dd["planos"])
        mu = medidas.get(r.stem)
        dd["musica"] = bool(mu["musica"]) if mu else None
        if mu:
            dd["_musica"] = {k: mu.get(k) for k in ("parcial", "cancion", "fraccion_con_musica") if k in mu}
        aplicar_habla_y_espacios(SG, dd, d, r.video, r.dur, palabras_de(r), log, r.stem)
        dud = SG.dudosos(dd)
        dd["_meta"]["n_dudosos"], dd["_meta"]["dudosos"] = len(dud), dud
        dd["_meta"]["gemini"] = {"llamadas_video": 0, "llamadas_imagenes": 0}
        escribir_md(r, dd, None, {"texto_de_imagen": est.get("textos_placas") or []}, palabras_de(r), dud=dud)
        jsave(r.final, dd)
        r.t["F"] = round(r.t.get("F", 0.0) + time.time() - t_f, 1)
        t_f = time.time()
        seg = sum(r.t.values())
        lineas.append(f"{r.stem}: {dd['dur_s']:.0f}s {len(dd['planos'])}pl {len(dd['transiciones'])}tr {len(dd['overlays'])}ov "
                      f"{len(dud)}dud · " + " ".join(f"{k}{v:.0f}" for k, v in r.t.items() if v) + f" = {seg:.0f}s")
    escribir_estructura(an, refs_dir, tanda, sin_gemini=True)
    mod_g = SG.modulos_gemini_cargados()
    log(f"[sin-gemini] módulos de Gemini cargados en este proceso: {', '.join(mod_g) if mod_g else 'ninguno'} · "
        f"Gemini 0 video + 0 imágenes")
    total = time.time() - t_ini
    etapas = {}
    for r in refs:
        for k, x in r.t.items():
            etapas[k] = round(etapas.get(k, 0.0) + x, 1)
    jsave(an / "_corrida.json", {"fecha": time.strftime("%Y-%m-%d %H:%M"), "modo": "sin_gemini", "rehacer": a.rehacer,
                                 "reloj_total_s": round(total, 1), "reloj_pool_s": round(seg_pool, 1), "reloj_gemma_s": round(t_v, 1),
                                 "reloj_musica_s": round(t_m, 1), "etapas_suma_por_referencia_s": etapas,
                                 "llamadas_gemini_video": 0, "llamadas_gemini_imagenes": 0, "modulos_gemini_cargados": mod_g,
                                 "formas": not a.sin_formas, "hilos": a.hilos or 2,
                                 "refs": {r.stem: {"dur_s": round(r.dur, 1), "etapas_s": r.t, "estado": r.estado, "error": r.error}
                                          for r in refs}})
    for l in lineas:
        print(l)
    print(f"TOTAL {len(refs)} refs · Gemini 0 video + 0 imágenes · 0 rechazos · espera cuota 0 s + sobrecarga 0 s · "
          f"pool {seg_pool / 60:.1f} min + Gemma local {t_v / 60:.1f} min + música {t_m / 60:.1f} min"
          + (f" · {nota_m}" if nota_m else "") + (f" · {fallas} FALLARON" if fallas else "")
          + (f" · ⛔ MÓDULOS GEMINI CARGADOS: {', '.join(mod_g)}" if mod_g else ""))
    print(f"RELOJ {total / 60:.1f} min · {an / '..' / '_ESTRUCTURA.md'}".replace("\\..\\", "\\"))
    log(f"=== fin {total:.0f} s ===")
    return 1 if (fallas or mod_g) else 0


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tanda")
    ap.add_argument("--rehacer", action="store_true")
    ap.add_argument("--solo")
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--hilos", type=int, default=0, help="referencias en vuelo a la vez (0 = todas: lo pesado lo limitan semáforos)")
    ap.add_argument("--ocr-hilos", type=int, default=2, help="procesos de OCR a la vez (con GPU rinden más de a uno y no se frenan)")
    ap.add_argument("--media-res", default=None, help="LOW|MEDIUM|HIGH para la llamada con video (prueba de velocidad; no es el default medido)")
    ap.add_argument("--g-fps", type=float, default=None, help="fps del video en la llamada de Gemini (default 4, el medido)")
    ap.add_argument("--ocr-fps", type=float, default=2.0)
    ap.add_argument("--sin-musica", action="store_true")
    ap.add_argument("--sin-gemini", action="store_true",
                    help="CERO llamadas a Gemini: herramientas locales (scripts/analisis/sin_gemini.py); overlays/flechas/círculos = DUDOSO")
    ap.add_argument("--sin-formas", action="store_true", help="(default desde 02-10; se acepta por compatibilidad)")
    ap.add_argument("--texto-viejo", action="store_true",
                    help="--sin-gemini: overlays/subtítulo por el camino anterior (Gemma + eventos) en vez de clasificar_texto (para comparar)")
    ap.add_argument("--cortes-viejo", action="store_true",
                    help="con --sin-gemini: límites de plano de transiciones_video (antes del 03-10) en vez de limites_plano, "
                         "y la lectura de transiciones de Gemma sobre los candidatos de umbral bajo (6 cuadros)")
    ap.add_argument("--con-formas", action="store_true",
                    help="con --sin-gemini: SÍ buscar flechas/círculos (1 cuadro/s, lo más lento). Apagado por default (Leandro 02-10)")
    a = ap.parse_args()
    a.sin_formas = not a.con_formas  # Leandro 02-10: «quitá la búsqueda de flechas y círculos»
    t_ini = time.time()
    tanda = Path(a.tanda)
    if not tanda.is_dir():
        tanda = _dlx(a.tanda, True)
    tanda = tanda.resolve()
    refs_dir = tanda / "_referencias"
    if not refs_dir.is_dir():
        sys.exit(f"no existe {refs_dir}")
    videos = sorted(p for p in refs_dir.iterdir() if p.suffix.lower() in VIDEOS and p.is_file())
    if a.solo:
        pedidos = set(a.solo.split(","))
        videos = [v for v in videos if v.stem in pedidos]
    if not videos:
        sys.exit(f"sin videos en {refs_dir}")
    an = refs_dir / "_analisis"
    an.mkdir(exist_ok=True)
    log = Log(tanda / "_logs" / "analizar_referencias.log", a.verbose)
    log(f"=== analizar_referencias {tanda.name} · {len(videos)} videos · rehacer={a.rehacer} ===")
    # caché GLOBAL por contenido (Leandro 05-10: las referencias se repiten entre renovadas, a veces con otro nombre):
    # lo ya analizado en otra tanda se trae renombrado y NO se vuelve a analizar. `--rehacer` / `--solo` lo saltean.
    reus = {}
    if not a.rehacer:
        try:
            ref_cache.restaurar_tanda(refs_dir, videos, log)
            reus = {s: x for s, x in ref_cache.reusadas(refs_dir).items()
                    if x.get("analisis") and (an / f"{s}.json").exists() and not (a.solo and s in a.solo.split(","))}
        except Exception as e:  # noqa: BLE001 — el caché nunca frena el análisis
            log(f"[caché refs] no se pudo restaurar: {e}")
    lineas_reus = [f"{s}: REUSADA de {x['origen']} ({x['como']}) — 0 s" for s, x in sorted(reus.items())]
    videos = [v for v in videos if v.stem not in reus]
    if not videos:
        escribir_estructura(an, refs_dir, tanda)
        for l in lineas_reus:
            print(l)
        print(f"TOTAL {len(reus)} refs · todas REUSADAS del caché ({ref_cache.STORE.name}) · 0 llamadas")
        return 0
    refs = [Ref(v, an, refs_dir / "edit" / "transcripts", tanda) for v in videos]
    for r in refs:
        r.dur = ffprobe_dur(r.video)
    refs.sort(key=lambda r: -r.dur)     # los largos primero: el reloj lo manda el más largo
    for l in lineas_reus:
        print(l)
    if a.sin_gemini:
        rc = run_sin_gemini(a, tanda, refs_dir, an, refs, log, t_ini)
        guardar_cache(refs_dir, log)
        return rc
    sems = {"gemini": threading.Semaphore(4), "ocr": threading.Semaphore(max(1, a.ocr_hilos)),
            "mem": threading.Semaphore(1), "tr_evt": {r.stem: threading.Event() for r in refs}, "tr_err": {}}
    threading.Thread(target=hilo_whisper, args=(refs, a.rehacer, sems["tr_evt"], sems["tr_err"], log),
                     daemon=True).start()

    def uno(r):
        try:
            pipeline(r, a, sems, log)
        except Exception as e:  # noqa: BLE001
            r.error = str(e)[:200] or e.__class__.__name__
            log(f"[{r.stem}] FALLO: {r.error}\n{traceback.format_exc()[-800:]}")

    t_pool = time.time()
    # TODAS las referencias en vuelo desde t=0 (cada una espera sólo SU transcripción, <= ~45 s la más larga): G no
    # queda en cola detrás del OCR de otra referencia. Lo pesado lo limitan los semáforos (Gemini 4 · OCR 2 · B/C 1).
    with ThreadPoolExecutor(max(1, a.hilos or len(refs))) as ex:
        list(ex.map(uno, refs))
    seg_pool = time.time() - t_pool

    t_m, nota_m, medidas = hacer_musica(a, tanda, refs_dir, refs, log)

    # salidas finales por referencia
    lineas, llam_v, llam_i, fallas = [], 0, 0, 0
    esp_cuota = esp_sobre = 0.0
    rechazos = 0
    porque = {}
    for r in refs:
        if r.error or not r.ABC2.exists():
            fallas += 1
            lineas.append(f"{r.stem}: FALLÓ — {r.error or 'sin salida'}")
            continue
        d = jload(r.ABC2)
        piloto = jload(r.piloto)
        d["ref"] = f"{tanda.name}-{r.stem}"
        d["estructura"] = dict(d.get("estructura") or {}, tramos=tramos_de(d["planos"]))
        m = medidas.get(r.stem)
        d["musica"] = bool(m["musica"]) if m else None
        if m:
            d["_musica"] = {k: m.get(k) for k in ("parcial", "cancion", "fraccion_con_musica") if k in m}
        ocr_txt = jload(r.ocr_txt) if r.ocr_txt.exists() else {}
        n_dud, dud = escribir_md(r, d, piloto, ocr_txt, palabras_de(r))
        d.setdefault("_meta", {})["n_dudosos"] = n_dud
        d["_meta"]["dudosos"] = dud
        jsave(r.final, d)
        # llamadas de ESTA corrida (una etapa en caché no llamó) y por qué tardaron
        gm, sm = piloto.get("_meta") or {}, d.get("_meta_segunda_lectura") or {}
        lv = (gm.get("llamadas", 0) or 0) if r.estado.get("G") == "ok" else 0
        li = (0 if sm.get("cache") else (sm.get("llamadas_con_imagenes") or 0)) if r.estado.get("S") == "ok" else 0
        llam_v, llam_i = llam_v + lv, llam_i + li
        for t in (gm.get("tiempos") or {}, sm.get("tiempos") or {}):
            esp_cuota += t.get("espera_cuota", 0) or 0
            esp_sobre += t.get("espera_sobrecarga", 0) or 0
            rechazos += sum((t.get("rechazos") or {}).values())
        porque[r.stem] = {"G": gm.get("porque") if lv else None, "S": sm.get("porque") if li else None}
        seg = sum(r.t.values())
        lineas.append(f"{r.stem}: {d['dur_s']:.0f}s {len(d['planos'])}pl {len(d['transiciones'])}tr {len(d['overlays'])}ov "
                      f"{n_dud}dud · " + " ".join(f"{k}{v:.0f}" for k, v in r.t.items() if v) + f" = {seg:.0f}s")
    escribir_estructura(an, refs_dir, tanda)
    total = time.time() - t_ini
    jsave(an / "_corrida.json", {"fecha": time.strftime("%Y-%m-%d %H:%M"), "rehacer": a.rehacer, "reloj_total_s": round(total, 1),
                                 "reloj_pool_s": round(seg_pool, 1), "reloj_musica_s": round(t_m, 1),
                                 "llamadas_gemini_video": llam_v, "llamadas_gemini_imagenes": llam_i,
                                 "gemini_rechazos": rechazos, "gemini_espera_cuota_s": round(esp_cuota, 1),
                                 "gemini_espera_sobrecarga_s": round(esp_sobre, 1),
                                 "ocr_fps": a.ocr_fps, "hilos": a.hilos, "ocr_hilos": a.ocr_hilos,
                                 "refs": {r.stem: {"dur_s": round(r.dur, 1), "etapas_s": r.t, "estado": r.estado, "error": r.error,
                                                   "gemini_porque": porque.get(r.stem)} for r in refs}})
    for l in lineas:
        print(l)
    print(f"TOTAL {len(refs)} refs · Gemini {llam_v} video + {llam_i} imágenes · {rechazos} rechazos · espera cuota {esp_cuota:.0f} s "
          f"+ sobrecarga {esp_sobre:.0f} s · pool {seg_pool / 60:.1f} min + música {t_m / 60:.1f} min"
          + (f" · {nota_m}" if nota_m else "") + (f" · {fallas} FALLARON" if fallas else ""))
    print(f"RELOJ {total / 60:.1f} min · {an / '..' / '_ESTRUCTURA.md'}".replace("\\..\\", "\\"))
    log(f"=== fin {total:.0f} s ===")
    guardar_cache(refs_dir, log)
    return 1 if fallas else 0


def guardar_cache(refs_dir, log):
    try:
        ref_cache.guardar_tanda(refs_dir, log)
    except Exception as e:  # noqa: BLE001
        log(f"[caché refs] no se pudo guardar: {e}")


if __name__ == "__main__":
    sys.exit(main())
