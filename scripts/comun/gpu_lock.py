"""gpu_lock.py - un solo trabajo de GPU a la vez entre procesos (RTX 4060 Ti, 8 GB; hubo MemoryError),
y UN solo Whisper cargado en toda la máquina (07-10).

Uso:
    from scripts.comun.gpu_lock import gpu
    with gpu("ocr jj1"):
        ...  # lo que usa la GPU

    from scripts.comun.gpu_lock import cargar_whisper
    m = cargar_whisper("medium", "coherencia ad3")   # espera su turno; GPU si se libera, si no CPU (uno solo)

Candado = archivo creado con O_EXCL en el directorio temporal («pid hora quién»). Si quedó huérfano (proceso muerto,
o sin renovar más de MAX_S) se roba. Es REENTRANTE: si el dueño es este proceso o un ANCESTRO que lo tomó (variable de
entorno heredada, p. ej. `gpu_lock.py <quien> -- <cmd>`), se entra sin esperar. Antes un `with gpu()` anidado o un
hijo que pedía el candado del padre esperaba para siempre.
"""
import atexit
import os
import sys
import tempfile
import threading
import time
from contextlib import contextmanager
from pathlib import Path

LOCK = Path(tempfile.gettempdir()) / "edicionclaude_gpu.lock"
MAX_S = 1800  # un trabajo de GPU no dura más que esto sin renovar; pasado, el candado se considera huérfano

# 07-10 (FOUNDER R4-ANG, 94 % de memoria comprometida): `coherencia.py` miraba el candado y, si estaba tomado, cargaba
# Whisper en CPU (~3 GB de RAM cada uno) en vez de esperar; `transcribir.py`, `qa_final_video.py` y `leer_entregable.py`
# ni lo miraban → 3 agentes = 3 Whisper a la vez. Ahora todo Whisper toma primero el TURNO (uno en toda la máquina).
WLOCK = Path(tempfile.gettempdir()) / "edicionclaude_whisper.lock"
WMAX_S = 3 * 3600        # el turno de Whisper sólo se roba por dueño muerto o > 3 h sin renovar
ESPERA_GPU_WHISPER = int(os.environ.get("WHISPER_ESPERA_GPU", "600"))  # s: pasado, Whisper va a CPU (con el turno tomado)
def _decision(clave, defecto):
    """24-10: las decisiones viven como DATOS en scripts/comun/decisiones/gpu_lock.json (json directo, sin loader común)."""
    try:
        import json
        return json.loads((Path(__file__).resolve().parent / "decisiones" / "gpu_lock.json").read_text(encoding="utf-8")).get(clave, defecto)
    except Exception:  # noqa: BLE001
        return defecto


# 24-10 (auditoría X7): 900 s era MÁS que el tope de 600 s del Bash → el comando moría ESPERANDO el turno (H61 V1: 3 comandos a los
# 600 s, ≈30 min de reloj). Ahora 540 s (decisiones/gpu_lock.json) + rc propio RC_TURNO_OCUPADO y un mensaje de «reintentar».
ESPERA_TURNO_MAX = int(os.environ.get("WHISPER_ESPERA_TURNO") or _decision("whisper_espera_turno_s", 540))  # s: pasado, rc 75 con el dueño
RC_TURNO_OCUPADO = int(_decision("rc_turno_ocupado", 75))   # EX_TEMPFAIL: no es un fallo del video, es reintentar
VRAM_MIN_GB = 2.5        # Whisper medium necesita ~2,1 GB; con menos libre (proceso fuera del candado) espera y luego CPU

_ENV = {LOCK: "EDICION_GPU_LOCK_PID", WLOCK: "EDICION_WHISPER_LOCK_PID"}

# 31-10 (HERRAMIENTA, vigía ciego con 3 piezas en paralelo): quien ESPERA un candado lo dice con UNA marca por proceso,
# `ESPERANDO/<pid>.<gpu|whisper>`, mientras dura la espera (se borra al tomarlo o al rendirse). El vigía del cierre
# (`cierre_pieza._turno_ajeno`) perdona los 300 s a 0 % de CPU SÓLO a un control cuyo árbol tiene una marca así y el dueño
# de ese candado es otro proceso vivo. Antes perdonaba a CUALQUIER control quieto si otro proceso tenía el candado: H69-R2
# ad2 (31-10), `capa_vs_persona(cartel)` —no usa GPU— quedó 23 min a 0 % de CPU porque otra pieza tenía el turno.
# Un proceso matado mientras esperaba deja su marca: el vigía la ignora si el pid ya no vive o si es más vieja que el proceso.
ESPERANDO = Path(tempfile.gettempdir()) / "edicionclaude_esperando"
NOMBRE_LOCK = {LOCK: "gpu", WLOCK: "whisper"}


def _marcar_espera(lock, esperando):
    """Pone (o saca) la marca «este proceso espera `lock`». Un fallo al escribirla NUNCA toca el candado."""
    try:
        m = ESPERANDO / f"{os.getpid()}.{NOMBRE_LOCK.get(lock, 'otro')}"
        if esperando:
            ESPERANDO.mkdir(exist_ok=True)
            m.write_text(f"{time.time():.0f} {lock.name}", encoding="utf-8")
        else:
            m.unlink(missing_ok=True)
    except OSError:
        pass

# 24-10 (auditoría): cada espera real de turno/GPU queda en `analisis/_tiempos/gpu_esperas.jsonl` (antes sólo un print
# a stderr que se perdía). Un fallo al escribir NUNCA toca el candado.
GPU_ESPERAS = Path(__file__).resolve().parents[2] / "analisis" / "_tiempos" / "gpu_esperas.jsonl"


def _registrar_espera(quien, dev, espera_s, motivo):
    try:
        import json
        a = sys.argv[1:]
        fila = {"ts": time.strftime("%Y-%m-%d %H:%M:%S"), "quien": f"{quien or 'whisper'} [{Path(sys.argv[0]).name} pid {os.getpid()}]",
                "dev": dev, "espera_s": round(espera_s, 1), "motivo": motivo,
                "tanda": os.environ.get("EDICION_TANDA") or (a[0] if a and not a[0].startswith("-") else None),
                "pieza": os.environ.get("EDICION_PIEZA") or (a[1] if len(a) > 1 and not a[1].startswith("-") else None)}
        GPU_ESPERAS.parent.mkdir(parents=True, exist_ok=True)
        with open(GPU_ESPERAS, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(fila, ensure_ascii=False) + "\n")
    except Exception:  # noqa: BLE001
        pass


def _pid_vivo(pid):
    """06-10 (FOUNDER R4): un `leer_frames --local` muerto dejó el candado 16 min y todo trabajo de GPU esperaba los
    30 min de MAX_S. Si el dueño ya no existe, el candado es huérfano YA. ⛔ En Windows NO usar os.kill(pid, 0): mata."""
    try:
        pid = int(pid)
    except (TypeError, ValueError):
        return False
    if os.name == "nt":
        import ctypes
        k = ctypes.windll.kernel32
        h = k.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            return False
        code = ctypes.c_ulong()
        ok = k.GetExitCodeProcess(h, ctypes.byref(code))
        k.CloseHandle(h)
        return bool(ok) and code.value == 259  # STILL_ACTIVE
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False


def _dueno(lock=LOCK):
    """→ (pid, texto completo) del candado, o (None, '')."""
    try:
        t = lock.read_text(encoding="utf-8", errors="replace")
        return t.split()[0], t
    except (OSError, IndexError):
        return None, ""


def _dueno_muerto(lock=LOCK):
    pid, _ = _dueno(lock)
    return pid is not None and not _pid_vivo(pid)


def _es_mio(lock=LOCK):
    """Dueño = este proceso o el ancestro que lo tomó y nos lanzó (variable heredada) y sigue vivo."""
    pid, _ = _dueno(lock)
    if pid is None:
        return False
    return pid == str(os.getpid()) or (pid == os.environ.get(_ENV[lock]) and _pid_vivo(pid))


def _dur(s):
    return f"{s:.0f} s" if s < 120 else f"{s / 60:.0f} min"


def quien_lo_tiene(lock):
    """«lo tiene pid N desde hace M min: <quién | comando>» (o «libre»)."""
    pid, txt = _dueno(lock)
    if pid is None:
        return "libre"
    p = txt.split(None, 2)
    try:
        hace = _dur(time.time() - float(p[1]))
    except (IndexError, ValueError):
        hace = "?"
    return (f"lo tiene pid {pid} desde hace {hace}{'' if _pid_vivo(pid) else ' (MUERTO: se roba solo)'}: "
            f"{(p[2] if len(p) > 2 else '').strip()[:170]}")


def _intentar(lock, quien, max_s):
    """Un intento de tomar `lock`. → True si quedó tomado por este proceso."""
    try:
        fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        # 08-10: también el comando, para que quien espera sepa A QUIÉN espera (ad7: 1 h colgado sin saberlo)
        cmd = " ".join(Path(x).name if i == 0 else x for i, x in enumerate(sys.argv))[:160]
        os.write(fd, f"{os.getpid()} {time.time():.0f} {quien} | {cmd}".encode("utf-8", "replace"))
        os.close(fd)
        os.environ[_ENV[lock]] = str(os.getpid())  # los hijos que lancemos lo heredan como propio
        return True
    except FileExistsError:
        try:
            if time.time() - lock.stat().st_mtime > max_s or _dueno_muerto(lock):
                lock.unlink(missing_ok=True)
                return _intentar(lock, quien, max_s)
        except FileNotFoundError:
            return _intentar(lock, quien, max_s)
        return False


def _tomar(lock, quien, max_s, espera=0.5, limite=None, aviso=None):
    """Espera hasta tomar `lock` (o hasta `limite` s → False). `aviso`: etiqueta para avisar por stderr cada 30 s."""
    t0 = time.time()
    ultimo = 0.0
    marcado = False
    try:
        while not _intentar(lock, quien, max_s):
            if not marcado:                       # 31-10: la marca de espera, sólo si de verdad hay que esperar
                _marcar_espera(lock, True)
                marcado = True
            dt = time.time() - t0
            if limite is not None and dt >= limite:
                return False
            if (aviso or os.environ.get("GPU_LOCK_VERBOSE")) and dt > 5 and dt - ultimo >= 30:
                print(f"[{aviso or 'gpu_lock'}] esperando ({quien}) {dt:.0f} s — {quien_lo_tiene(lock)}",
                      file=sys.stderr, flush=True)
                ultimo = dt
            time.sleep(espera)
        return True
    finally:
        if marcado:
            _marcar_espera(lock, False)


# 06-11 (PR13): HILOS del mismo proceso (analizar_por_tandas --hilos 2). El candado es POR PROCESO: un hilo que entra
# a `with gpu()` mientras otro hilo lo tiene pasa como reentrante, y cuando el dueño lo soltaba (fin de Whisper) el
# segundo seguía en la GPU sin candado → `exigir` rojo «inexistente» a mitad del banco B. Ahora se cuentan los hilos
# reentrantes y la suelta del candado de GPU se DIFIERE hasta que salga el último.
_REENTRANTES = {"n": 0, "pendiente": False}
_REENTRANTES_LK = threading.Lock()


def _soltar(lock):
    if lock == LOCK:
        with _REENTRANTES_LK:
            if _REENTRANTES["n"] > 0:
                _REENTRANTES["pendiente"] = True
                return
            _REENTRANTES["pendiente"] = False
    _soltar_ya(lock)


def _soltar_ya(lock):
    # 03-10: sólo se borra si el candado sigue siendo de ESTE proceso. Antes se borraba siempre: si otro proceso
    # lo había tomado (por huérfano, > MAX_S) al salir se le borraba el suyo y dos trabajos usaban la GPU a la vez.
    try:
        if _dueno(lock)[0] == str(os.getpid()):
            lock.unlink(missing_ok=True)
    except OSError:
        pass
    if os.environ.get(_ENV[lock]) == str(os.getpid()):
        os.environ.pop(_ENV[lock], None)


@contextmanager
def gpu(quien="", espera=0.5):
    t0 = time.time()
    with _REENTRANTES_LK:  # chequeo y cuenta juntos: ningún otro hilo lo suelta en el medio
        reentrante = _es_mio(LOCK)  # ya es nuestro (otro hilo de este proceso, o quien nos lanzó)
        if reentrante:
            _REENTRANTES["n"] += 1
    if reentrante:
        try:
            yield 0.0
        finally:
            with _REENTRANTES_LK:
                _REENTRANTES["n"] -= 1
                soltar = _REENTRANTES["n"] == 0 and _REENTRANTES["pendiente"]
                if soltar:
                    _REENTRANTES["pendiente"] = False
            if soltar:
                _soltar_ya(LOCK)
        return
    _tomar(LOCK, quien, MAX_S, espera)
    if time.time() - t0 > 2:
        _registrar_espera(quien, "cuda", time.time() - t0, "gpu")
    try:
        yield time.time() - t0
    finally:
        _soltar(LOCK)


def renovar():
    """Renueva los candados de ESTE proceso (toca su mtime) para que un trabajo de más de MAX_S no se dé por
    huérfano. Llamar periódicamente dentro de `with gpu(...)` (p. ej. al terminar cada referencia)."""
    for lk in (LOCK, WLOCK):
        try:
            if _dueno(lk)[0] == str(os.getpid()):
                os.utime(lk, None)
        except OSError:
            pass


def exigir(quien=""):
    """Falla EN VOZ ALTA si ESTE proceso no tiene el candado (02-10: los bancos importaban `gpu` con un `except: yield`
    que dejaba usar la GPU sin candado y sin avisar). Se llama al empezar toda función que carga un modelo en la GPU."""
    if not _es_mio(LOCK):
        pid = _dueno(LOCK)[0]
        raise RuntimeError(f"GPU sin candado ({quien or 'sin nombre'}): llamar dentro de `with gpu(...)` de scripts/comun/gpu_lock.py "
                           f"(candado {LOCK}: {'de otro proceso, pid ' + pid if pid else 'inexistente'})")


# ─────────────────────────────────────────────────────────── Whisper: uno a la vez

_W = {}  # estado del turno de este proceso: dev, gpu_propio, w_propio


def whisper_dispositivo(quien="whisper"):
    """Toma el TURNO de Whisper (espera lo que haga falta: uno solo en la máquina) y la GPU (hasta ESPERA_GPU_WHISPER s).
    → 'cuda' | 'cpu'. Los candados quedan tomados hasta `soltar_whisper()` o el fin del proceso (atexit; si el proceso
    muere, el siguiente los roba por pid muerto). CPU sólo si: no hay CUDA (o CUDA_VISIBLE_DEVICES=-1), la GPU siguió
    ocupada ESPERA_GPU_WHISPER s, o la VRAM libre no llega a VRAM_MIN_GB — y aun así, con el turno tomado: nunca dos
    Whisper en CPU (3 GB de RAM cada uno)."""
    if "dev" in _W:
        return _W["dev"]
    t0 = time.time()
    if not _es_mio(WLOCK):
        if not _tomar(WLOCK, quien, WMAX_S, aviso="whisper", limite=ESPERA_TURNO_MAX):
            # 08-10 (R4-ANG ad7: `qa_final_video` 1 h colgado): ROJO con el dueño, en vez de esperar para siempre
            # 24-10 (X7): rc propio (75) y mensaje «turno ocupado: reintentar» — no es un fallo del video ni se toca nada
            print(f"!! turno ocupado: reintentar. Esperé {_dur(ESPERA_TURNO_MAX)} el turno de Whisper ({quien}) — "
                  f"{quien_lo_tiene(WLOCK)}. Re-correr el MISMO comando cuando ese proceso termine (o ver "
                  f"`python scripts/comun/gpu_lock.py --estado`); no matarlo si es de otro agente. "
                  f"Pasos largos: Bash con run_in_background (el tope de 600 s mata el comando).", file=sys.stderr, flush=True)
            raise SystemExit(RC_TURNO_OCUPADO)
        _W["w_propio"] = True
    t_turno = time.time() - t0
    try:
        import torch
        cuda = torch.cuda.is_available()
    except ImportError:
        cuda = False
    dev = "cpu"
    if cuda:
        propio = False
        if _es_mio(LOCK) or (propio := _tomar(LOCK, quien, MAX_S, limite=ESPERA_GPU_WHISPER, aviso="whisper·gpu")):
            libre = torch.cuda.mem_get_info()[0] / 1e9
            t1 = time.time()
            while libre < VRAM_MIN_GB and time.time() - t1 < 60:
                time.sleep(2)
                libre = torch.cuda.mem_get_info()[0] / 1e9
            if libre >= VRAM_MIN_GB:
                dev = "cuda"
                _W["gpu_propio"] = propio
            else:
                print(f"[whisper] VRAM libre {libre:.1f} GB < {VRAM_MIN_GB} (algo fuera del candado la usa) → CPU", file=sys.stderr)
                if propio:
                    _soltar(LOCK)
        else:
            print(f"[whisper] GPU ocupada {ESPERA_GPU_WHISPER} s ({_dueno(LOCK)[1].strip()[:60]}) → CPU con el turno tomado",
                  file=sys.stderr)
    dt = time.time() - t0
    if dt > 2:
        print(f"[whisper] esperé {dt:.0f} s el turno → {dev}", file=sys.stderr, flush=True)
        if t_turno > 2:
            _registrar_espera(quien, dev, t_turno, "turno")
        if dt - t_turno > 2:
            _registrar_espera(quien, dev, dt - t_turno, "gpu")
    _W["dev"] = dev
    return dev


def whisper_a_cpu():
    """La GPU falló a mitad (cuDNN, OOM): suelta la GPU pero CONSERVA el turno → el reintento en CPU sigue siendo el único."""
    if _W.pop("gpu_propio", False):
        _soltar(LOCK)
    _W["dev"] = "cpu"


def soltar_whisper():
    """Suelta GPU y turno (llamar después de liberar el modelo; si no, lo hace atexit)."""
    if _W.pop("gpu_propio", False):
        _soltar(LOCK)
    if _W.pop("w_propio", False):
        _soltar(WLOCK)
    _W.pop("dev", None)


atexit.register(soltar_whisper)


def _load_directo(nombre, dev):
    """07-10, medido: `whisper.load_model("medium", "cuda")` arma el modelo en CPU (3 GB fp32) y lo copia a la GPU →
    10,9 GB COMPROMETIDOS (pico 11,7) por proceso, un tercio del tope de la máquina (32,9 GB). Armarlo directo en el
    dispositivo y cargarle los pesos: pico 6,9 GB, RAM 1,4 GB (era 3,1), mismas palabras y tiempos. Falla → load_model."""
    import torch
    import whisper as W
    if nombre not in W._MODELS:
        return W.load_model(nombre, device=dev)
    raiz = os.path.join(os.getenv("XDG_CACHE_HOME", os.path.join(os.path.expanduser("~"), ".cache")), "whisper")
    ck = torch.load(W._download(W._MODELS[nombre], raiz, False), map_location=dev, weights_only=True)
    with torch.device(dev):
        m = W.model.Whisper(W.model.ModelDimensions(**ck["dims"]))
    m.load_state_dict(ck["model_state_dict"])
    m.set_alignment_heads(W._ALIGNMENT_HEADS[nombre])
    del ck
    import gc
    gc.collect()
    if dev == "cuda":
        torch.cuda.empty_cache()
    return m


# ─────────────────────────────────────────────── caché de transcripción (11-10)
# Medido 11-10 (R70-ad2, copia BENCH-R70): Whisper corre 7-8 veces por pieza y varias son el MISMO archivo
# (qa_final_video sobre el entregable en `qa_final` y otra vez en `cierre`; av_nosubs en varios controles). Cada
# proceso recargaba torch + modelo y esperaba el turno de GPU. Ahora `cargar_whisper` devuelve un modelo PEREZOSO:
# `.transcribe(audio, **op)` busca (modelo + contenido EXACTO del audio + opciones); si está, lo devuelve sin cargar
# nada. Un byte distinto = otra clave = transcribe de nuevo: ningún control se afloja. Apagar: WHISPER_SIN_CACHE=1.
# Copia previa y cómo volver: _backup-motor/2026-10-11-cache-whisper/LEEME.md
CACHE_DIR = Path(tempfile.gettempdir()) / "edicionclaude_whisper_cache"
CACHE_DIAS = 3
_NO_CLAVE = {"verbose"}   # opciones que no cambian el resultado


def _hay_cuda_barato():
    """¿Hay placa NVIDIA? Sin importar torch (3-5 s): sólo para PREVER el dispositivo de un modelo aún no cargado."""
    if os.name == "nt":
        try:
            import ctypes
            ctypes.WinDLL("nvcuda.dll")
            return True
        except OSError:
            return False
    return Path("/dev/nvidia0").exists()


def _huella_audio(audio):
    """sha1 del contenido exacto (archivo o arreglo), o None si no se sabe hashear (→ sin caché)."""
    import hashlib
    h = hashlib.sha1()
    if isinstance(audio, (str, os.PathLike)):
        p = Path(audio)
        if not p.is_file():
            return None
        with open(p, "rb") as fh:
            for bloque in iter(lambda: fh.read(1 << 20), b""):
                h.update(bloque)
        return "f" + h.hexdigest()
    tipo = type(audio).__module__ + "." + type(audio).__name__
    if tipo == "torch.Tensor":
        audio = audio.detach().cpu().numpy()
        tipo = "numpy.ndarray"
    if tipo == "numpy.ndarray":
        h.update(str((audio.dtype.str, audio.shape)).encode())
        h.update(audio.tobytes())
        return "a" + h.hexdigest()
    return None


def _clave(nombre, audio, op):
    import hashlib
    hu = _huella_audio(audio)
    if hu is None:
        return None
    try:
        ops = repr(sorted((k, v) for k, v in op.items() if k not in _NO_CLAVE))
    except TypeError:
        return None
    if any(not isinstance(v, (str, int, float, bool, type(None), tuple, list)) for v in op.values()):
        return None
    return hashlib.sha1(f"{nombre}|{hu}|{ops}".encode()).hexdigest()


def _cache_leer(clave):
    import pickle
    f = CACHE_DIR / f"{clave}.pkl"
    try:
        with open(f, "rb") as fh:
            return pickle.load(fh)
    except Exception:  # noqa: BLE001  (no está, o quedó a medio escribir → se transcribe)
        return None


def _cache_guardar(clave, r):
    import pickle
    try:
        CACHE_DIR.mkdir(exist_ok=True)
        tmp = CACHE_DIR / f"{clave}.{os.getpid()}.tmp"
        with open(tmp, "wb") as fh:
            pickle.dump(r, fh, protocol=pickle.HIGHEST_PROTOCOL)
        os.replace(tmp, CACHE_DIR / f"{clave}.pkl")
        viejo = time.time() - CACHE_DIAS * 86400
        for g in CACHE_DIR.glob("*.pkl"):
            if g.stat().st_mtime < viejo:
                g.unlink(missing_ok=True)
    except Exception as e:  # noqa: BLE001  (el caché nunca rompe un control)
        print(f"[whisper] caché: no pude guardar ({str(e)[:80]})", file=sys.stderr)


class _WhisperPerezoso:
    """Lo que devuelve `cargar_whisper`: carga el modelo real SÓLO si una transcripción no está en el caché.
    Cualquier otro uso (`.device`, `.dims`, `whisper.transcribe(m, …)`) carga el modelo y delega."""

    def __init__(self, nombre, quien, device):
        self._nombre, self._quien, self._device, self._m = nombre, quien, device, None

    def _real(self):
        if self._m is None:
            self._m = _cargar_whisper_real(self._nombre, self._quien, self._device)
            _W.pop("perezoso", None)
        return self._m

    def transcribe(self, audio, **op):
        clave = _clave(self._nombre, audio, op)
        if clave is not None:
            r = _cache_leer(clave)
            if r is not None:
                print(f"[whisper] caché ({self._quien}): mismo audio y opciones → sin cargar el modelo", file=sys.stderr)
                return r
        r = self._real().transcribe(audio, **op)
        if clave is not None:
            _cache_guardar(clave, r)
        return r

    def __getattr__(self, attr):
        return getattr(self._real(), attr)


def cargar_whisper(nombre="medium", quien="whisper", device=None):
    """`whisper.load_model(nombre)` con el turno tomado. `device="cpu"` fuerza CPU (igual toma el turno).
    11-10: con caché, devuelve un modelo perezoso (ver arriba); el turno se toma recién si hay que transcribir."""
    if os.environ.get("WHISPER_SIN_CACHE"):
        return _cargar_whisper_real(nombre, quien, device)
    if _W.get("dev") is None:
        _W["perezoso"] = "cpu" if device == "cpu" or not _hay_cuda_barato() else "cuda"
    return _WhisperPerezoso(nombre, quien, device)


def _cargar_whisper_real(nombre="medium", quien="whisper", device=None):
    import whisper
    dev = whisper_dispositivo(quien)
    if device == "cpu" and dev == "cuda":
        whisper_a_cpu()
        dev = "cpu"
    try:
        try:
            return _load_directo(nombre, dev)
        except (AttributeError, KeyError, TypeError) as e:  # otra versión de whisper sin esos internos
            print(f"[whisper] carga directa no disponible ({e}) → load_model", file=sys.stderr)
            return whisper.load_model(nombre, device=dev)
    except (RuntimeError, MemoryError) as e:
        if dev != "cuda":
            raise
        print(f"[whisper] falló en GPU al cargar ({str(e)[:80]}) → CPU con el turno tomado", file=sys.stderr)
        whisper_a_cpu()
        try:
            import torch
            torch.cuda.empty_cache()
        except Exception:  # noqa: BLE001
            pass
        return whisper.load_model(nombre, device="cpu")


def dispositivo_whisper():
    """El dispositivo donde quedó el Whisper de este proceso ('cuda'/'cpu'), o None si no se tomó el turno.
    11-10: con un modelo perezoso aún sin cargar, el dispositivo PREVISTO (los que deciden `fp16` con esto no cambian)."""
    return _W.get("dev") or _W.get("perezoso")


if __name__ == "__main__":
    # CLI (03-10, R68-ad1): un COMANDO entero bajo el candado, para los pasos que no lo importan (rembg de los gates,
    # NVENC):  python scripts/comun/gpu_lock.py <quien> -- <comando …>
    # Los hijos heredan el candado (EDICION_GPU_LOCK_PID): si cargan Whisper o piden `gpu()`, entran sin esperar.
    # ⚠ Lo retiene hasta que el comando termina: más de MAX_S (30 min) y otro proceso lo roba por huérfano.
    #   python scripts/comun/gpu_lock.py --estado   → quién tiene cada candado
    import subprocess
    a = sys.argv[1:]
    if a[:1] == ["--estado"]:
        for nombre, lk in (("gpu", LOCK), ("whisper", WLOCK)):
            print(f"{nombre:8s} {quien_lo_tiene(lk)}")
        _esp = sorted(m.name for m in ESPERANDO.glob("*.*") if _pid_vivo(m.name.split(".")[0])) if ESPERANDO.is_dir() else []
        print(f"esperan  {', '.join(_esp) if _esp else 'nadie'}")    # 31-10: <pid>.<candado> de quien espera
        sys.exit(0)
    if "--" not in a:
        sys.exit("uso: python scripts/comun/gpu_lock.py <quien> -- <comando …>  |  --estado")
    i = a.index("--")
    with gpu(" ".join(a[:i]) or "cli") as espera:
        if espera > 1:
            print(f"[gpu_lock] esperé {espera:.0f} s la GPU", file=sys.stderr)
        rc = subprocess.call(a[i + 1:])
    sys.exit(rc)
