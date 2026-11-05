# -*- coding: utf-8 -*-
"""rembg_cache.py — caché de MÁSCARAS de rembg por cuadro IDÉNTICO byte a byte (04-11, HERRAMIENTA «caché de visión»).

    from rembg_cache import mascara, resumen
    alfa = np.array(mascara(Image.fromarray(cuadro), ses, "isnet-general-use"))   # = remove(img, session=ses, only_mask=True)
    print(resumen())                                                               # UNA línea al final del control

POR QUÉ: `texto_vs_cara_final` y `capa_vs_persona` pasan rembg sobre el video BASE (`av_nosubs.mp4` / `final.mp4` sin el
cartel). En la vuelta típica (corregir el cartel o el texto) ese video no cambia, y la silueta de cada cuadro se recalculaba
igual en cada vuelta, en la etapa texto y otra vez en el cierre. Medido 04-11: rembg isnet a 540×960 cuesta ~0,46 s por cuadro
en CPU (el Python del sistema, onnxruntime 1.27: así corre `capa_vs_persona` desde el cierre) y ~0,10 s en CUDA (el `.venv-voz`,
onnxruntime-gpu: `texto_vs_cara_final`).

QUÉ SE REUSA: SÓLO la máscara de una imagen cuya CLAVE ya se calculó. Ningún control se saltea ni se afloja: todos corren
enteros, siempre. Mismo patrón que la caché de Whisper de `gpu_lock.py` (11-10): «un byte distinto = otra clave».
La clave es el sha1 de:
  · los bytes EXACTOS de la imagen que recibe rembg + su modo, tamaño y orientación EXIF;
  · el modelo (nombre pedido + el de la sesión + su clase) y el sha1 del `.onnx` que cargó la sesión;
  · las versiones de rembg, onnxruntime, Pillow y numpy, los PROVEEDORES reales de la sesión (CPU y CUDA dan máscaras
    DISTINTAS para el mismo cuadro: medido 04-11) y sus hilos;
  · los parámetros de `remove` (only_mask siempre y los `**op`), más CACHE_VER.
Nada de la clave sale de un mtime (IMPREVISTOS 31-10: memos por mtime = tests inestables).

DÓNDE: `%TEMP%/edicionclaude_vision_cache/<clave>.png` (PNG sin pérdida, máscara L de 8 bits, con el sha1 de sus píxeles y su
clave adentro; escritura atómica tmp + os.replace). Vence a los CACHE_DIAS días (se limpia una vez por proceso).
Una entrada ilegible, corrupta o de otra forma → se recalcula y se pisa. Cualquier error de la caché cae a calcular: la caché
NUNCA rompe ni cambia un control.

APAGAR: `VISION_SIN_CACHE=1` (no lee ni escribe nada; rembg directo). `VISION_CACHE_DIR=<carpeta>` cambia la carpeta (tests).
Copia previa y cómo volver: `_backup-motor/2026-11-04-cache-vision/LEEME.md`.

SESIÓN EN UN HILO APARTE (05-11, HERRAMIENTA «sesion-rembg-0511»): `ses = sesion_en_fondo("isnet-general-use")` arranca
`from rembg import new_session` + `new_session(...)` (~1,4-1,5 s medidos, en el camino crítico de los dos controles) en otro
hilo y vuelve al toque; `ses.result()` devuelve ESA sesión (o levanta SU excepción). `mascara` acepta también ese objeto (o
cualquier futuro / callable sin argumentos que devuelva la sesión): lo resuelve ANTES de la clave, así que la clave sale de la
sesión REAL (proveedores e hilos reales, nada predicho). Copia previa: `_backup-motor/2026-11-05-sesion-rembg/LEEME.md`.
"""
import hashlib
import os
import tempfile
import threading
import time
from pathlib import Path

CACHE_VER = 1
CACHE_DIAS = 3
CACHE_DIR = Path(tempfile.gettempdir()) / "edicionclaude_vision_cache"
_SIMPLES = (str, int, float, bool, type(None))

_LK = threading.Lock()
_N = {"calc": 0, "cache": 0, "directo": 0, "rotas": 0, "sin_guardar": 0}
_MEMO = {}                 # versiones y sha1 de cada .onnx: UNA vez por proceso
_LIMPIA = set()            # carpetas ya limpiadas en este proceso


def apagada():
    """`VISION_SIN_CACHE` con cualquier valor salvo vacío o «0» → caché apagada."""
    return os.environ.get("VISION_SIN_CACHE", "").strip() not in ("", "0")


def carpeta():
    d = os.environ.get("VISION_CACHE_DIR", "").strip()
    return Path(d) if d else CACHE_DIR


def _contar(k, n=1):
    with _LK:
        _N[k] += n


def contadores():
    with _LK:
        return dict(_N)


def resumen():
    """UNA línea para la salida del control. Probada contra IMPORTA de editar.py y PROBLEMA/CONTEXTO/VERDE de cierre_pieza
    (test_cache_vision.py): ninguno la toma, así que no sube a la consola ni cambia ningún veredicto ni resumen."""
    n = contadores()
    if apagada():
        return f"   (caché de visión apagada por VISION_SIN_CACHE · rembg: {n['calc'] + n['directo']} calculados)"
    extra = ""
    if n["directo"]:
        extra += f" · {n['directo']} sin clave"
    if n["rotas"]:
        extra += f" · {n['rotas']} entradas ilegibles recalculadas"
    if n["sin_guardar"]:
        extra += f" · {n['sin_guardar']} no se pudieron guardar"
    return f"   (caché de visión · rembg: {n['calc'] + n['directo']} calculados, {n['cache']} de caché{extra})"


def _sha1_archivo(p):
    h = hashlib.sha1()
    with open(p, "rb") as fh:
        for bloque in iter(lambda: fh.read(1 << 22), b""):
            h.update(bloque)
    return h.hexdigest()


def _version(paquete, modulo):
    try:
        import importlib.metadata as md
        return md.version(paquete)
    except Exception:  # noqa: BLE001
        import sys
        return str(getattr(sys.modules.get(modulo), "__version__", "?"))


def _entorno():
    """versiones de lo que calcula la máscara (una vez por proceso)."""
    with _LK:
        e = _MEMO.get("entorno")
    if e is None:
        import numpy
        import onnxruntime
        import PIL
        e = f"rembg {_version('rembg', 'rembg')}|ort {onnxruntime.__version__}|pil {PIL.__version__}|np {numpy.__version__}"
        with _LK:
            _MEMO["entorno"] = e
    return e


def _huella_sesion(ses):
    """modelo + sha1 del .onnx que cargó la sesión + proveedores e hilos reales, o None (→ sin caché)."""
    inner = getattr(ses, "inner_session", None)
    if inner is None:
        return None
    ruta = getattr(inner, "_model_path", None)
    if not isinstance(ruta, (str, os.PathLike)):
        nombre = getattr(ses, "model_name", None)
        try:
            ruta = os.path.join(type(ses).u2net_home(), f"{nombre}.onnx") if nombre else None
        except Exception:  # noqa: BLE001
            ruta = None
    if not ruta or not os.path.isfile(ruta):
        return None
    ruta = os.path.abspath(ruta)
    with _LK:
        sha = _MEMO.get(("onnx", ruta))
    if sha is None:
        sha = _sha1_archivo(ruta)
        with _LK:
            _MEMO[("onnx", ruta)] = sha
    prov = list(inner.get_providers())
    try:
        so = inner.get_session_options()
        hilos = f"{so.intra_op_num_threads},{so.inter_op_num_threads}"
    except Exception:  # noqa: BLE001
        hilos = "?"
    return f"{getattr(ses, 'model_name', '?')}|{type(ses).__name__}|onnx {sha}|{prov}|hilos {hilos}"


def _clave(img, ses, modelo, op):
    """sha1 de todo lo que decide la máscara, o None si algo no se sabe fijar (→ rembg directo, sin caché)."""
    from PIL import Image
    if not isinstance(img, Image.Image) or img.mode not in ("RGB", "RGBA", "L"):
        return None
    if any(not isinstance(v, _SIMPLES) for v in op.values()):
        return None
    ses_h = _huella_sesion(ses)
    if ses_h is None:
        return None
    try:
        orient = img.getexif().get(0x0112)
    except Exception:  # noqa: BLE001
        return None
    ops = repr(sorted(op.items()))
    cab = f"v{CACHE_VER}|{modelo}|{ses_h}|{_entorno()}|only_mask=True|{ops}|{img.mode}|{img.size}|exif {orient}"
    h = hashlib.sha1(cab.encode("utf-8"))
    h.update(img.tobytes())
    return h.hexdigest()


def _leer(d, clave, tam):
    """la máscara guardada (PIL «L» nueva, en memoria) o None. Ilegible/corrupta/de otra forma → None y se cuenta."""
    from PIL import Image
    f = d / f"{clave}.png"
    if not f.is_file():
        return None
    try:
        with Image.open(f) as im:
            im.load()
            texto = dict(getattr(im, "text", {}) or {})
            if im.mode != "L" or im.size != tam:
                raise ValueError("forma distinta")
            datos = im.tobytes()
        if texto.get("clave") != clave or texto.get("sha1") != hashlib.sha1(datos).hexdigest():
            raise ValueError("huella distinta")
        return Image.frombytes("L", tam, datos)
    except Exception:  # noqa: BLE001  (a medio escribir, truncada, pisada a mano → se recalcula y se pisa)
        _contar("rotas")
        return None


def _limpiar(d):
    """borra entradas (y temporales huérfanos) de más de CACHE_DIAS días; una vez por carpeta y proceso."""
    with _LK:
        if str(d) in _LIMPIA:
            return
        _LIMPIA.add(str(d))
    viejo = time.time() - CACHE_DIAS * 86400
    for g in list(d.glob("*.png")) + list(d.glob("*.tmp")):
        try:
            if g.stat().st_mtime < viejo:
                g.unlink()
        except OSError:
            pass


def _guardar(d, clave, m):
    from PIL.PngImagePlugin import PngInfo
    tmp = d / f"{clave}.{os.getpid()}.{threading.get_ident()}.tmp"
    try:
        d.mkdir(parents=True, exist_ok=True)
        info = PngInfo()
        info.add_text("clave", clave)
        info.add_text("sha1", hashlib.sha1(m.tobytes()).hexdigest())
        m.save(tmp, format="PNG", pnginfo=info, compress_level=1)
        os.replace(tmp, d / f"{clave}.png")
    except Exception:  # noqa: BLE001  (la caché nunca rompe un control: otro proceso la tenía abierta, disco lleno…)
        _contar("sin_guardar")
        try:
            tmp.unlink()
        except OSError:
            pass
    _limpiar(d)


class SesionEnFondo:
    """`rembg.new_session(modelo)` armada en un HILO APARTE (05-11); se crea con `sesion_en_fondo`.

    Es la MISMA llamada que antes (mismas opciones: rembg arma `SessionOptions`, lee OMP_NUM_THREADS y elige los proveedores),
    sólo que en otro hilo. `.result()` (o llamarlo: `ses()`) espera y devuelve ESA sesión, siempre la misma; si la creación
    falló, levanta LA MISMA excepción en quien la pide (también SystemExit: `rembg.bg` hace `sys.exit(1)` sin onnxruntime).
    Nunca cae a otra sesión ni a CPU por su cuenta. El hilo NO es daemon: un proceso que termina sin pedirla igual la espera
    (como antes, que la creaba entera antes de seguir)."""

    def __init__(self, modelo, lock=None):
        import sys
        from concurrent.futures import Future
        # `rembg.bg` al importarse hace `ort.set_default_logger_severity(3)` (global de ORT). Antes ese import pasaba ACÁ, en el
        # hilo principal: si onnxruntime ya está cargado (tvc: lo trajo RapidOCR) se hace ahora, en el MISMO punto, así las
        # sesiones de ORT que se crean mientras el hilo importa (los RapidOCR de los otros hilos) callan sus avisos igual que antes.
        ort = sys.modules.get("onnxruntime")
        if ort is not None and hasattr(ort, "set_default_logger_severity"):
            ort.set_default_logger_severity(3)
        self.modelo = modelo
        self._lock = lock
        self._fut = Future()
        self._hilo = threading.Thread(target=self._armar, name=f"rembg-sesion-{modelo}")
        self._hilo.start()

    def _armar(self):
        try:
            from rembg import new_session        # lo caro del import (pymatting/numba, scipy, skimage) va SIN el lock
            if self._lock is None:
                s = new_session(self.modelo)
            else:
                with self._lock:                 # tvc: el lock de la creación de los RapidOCR (CUDA nunca en paralelo)
                    s = new_session(self.modelo)
        except BaseException as e:  # noqa: BLE001  (se guarda y se levanta en quien la pida)
            self._fut.set_exception(e)
        else:
            self._fut.set_result(s)

    def result(self):
        return self._fut.result()

    __call__ = result


def sesion_en_fondo(modelo, lock=None):
    """`SesionEnFondo(modelo, lock)`: arranca YA la creación de la sesión de rembg en otro hilo; `.result()` la devuelve.
    `lock` (opcional): `new_session` corre con ese lock tomado (no el import)."""
    return SesionEnFondo(modelo, lock)


def _sesion_real(ses):
    """la sesión de rembg detrás de `ses`: la sesión misma, un futuro (`.result()`: `SesionEnFondo`, `concurrent.futures`) o
    un callable sin argumentos (debe devolver SIEMPRE la misma sesión). Se resuelve antes de la clave: clave exacta."""
    if hasattr(ses, "inner_session"):
        return ses
    r = getattr(ses, "result", None)
    if callable(r):
        return r()
    if callable(ses):
        return ses()
    return ses


def _calcular(img, ses, op):
    from rembg import remove                     # 05-11: sólo si hay que calcular (un acierto no toca rembg)
    return remove(img, session=ses, only_mask=True, **op)


def mascara(img, ses, modelo=None, **op):
    """Lo MISMO que `rembg.remove(img, session=ses, only_mask=True, **op)` (mismo tipo, modo, tamaño y bytes), pasando por
    la caché. `img` = PIL.Image (RGB/RGBA/L); cualquier otra entrada va directo a rembg, sin caché. `ses` = la sesión o algo
    que la devuelve (`sesion_en_fondo`, un futuro, un callable): se espera ACÁ, antes de la clave."""
    ses = _sesion_real(ses)
    if apagada():
        _contar("calc")
        return _calcular(img, ses, op)
    try:
        clave = _clave(img, ses, modelo, op)
    except Exception:  # noqa: BLE001
        clave = None
    if clave is None:
        _contar("directo")
        return _calcular(img, ses, op)
    d = carpeta()
    r = _leer(d, clave, img.size)
    if r is not None:
        _contar("cache")
        return r
    m = _calcular(img, ses, op)
    _contar("calc")
    from PIL import Image
    if isinstance(m, Image.Image) and m.mode == "L" and m.size == img.size:
        _guardar(d, clave, m)
    return m
