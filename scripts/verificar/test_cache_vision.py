# -*- coding: utf-8 -*-
"""test_cache_vision.py — caché de máscaras de rembg por cuadro idéntico (04-11, HERRAMIENTA «caché de visión»):
`scripts/comun/rembg_cache.py`, que usan `texto_vs_cara_final` y `capa_vs_persona`.
Lo que se prueba: la misma imagen = acierto con la salida IDÉNTICA (tipo, modo, tamaño, bytes) y rembg una sola vez; un píxel
distinto, otro modelo, otro .onnx (mismo nombre, otro contenido), otros proveedores u otro parámetro = fallo; tocar el mtime del
.onnx sin cambiar su contenido NO cambia la clave; una entrada corrupta / truncada / de otra forma / con píxeles cambiados se
recalcula y se pisa; VISION_SIN_CACHE=1 no lee ni escribe; hilos en paralelo = mismas máscaras, sin temporales sueltos; vencidas
(> CACHE_DIAS) se borran; una entrada no-PIL va directo; la línea de resumen no la toma ningún filtro (IMPORTA de editar.py,
PROBLEMA/CONTEXTO/VERDE de cierre_pieza). Al final, rembg REAL (isnet) sobre una imagen sintética: igual que `remove` en frío y
en caliente (se saltea con --rapido o si falta rembg/el modelo).
Aislado: rembg FALSO y caché en una carpeta temporal (VISION_CACHE_DIR); no toca la caché real ni ninguna pieza.
Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_cache_vision.py [--rapido]"""
import ast
import os
import re
import shutil
import sys
import tempfile
import threading
import time
import types
from pathlib import Path

import numpy as np
from PIL import Image

AQUI = Path(__file__).resolve().parent
REPO = AQUI.parents[1]
sys.path.insert(0, str(AQUI.parent / "comun"))
sys.stdout.reconfigure(encoding="utf-8")
RES = []


def chk(n, ok, d=""):
    RES.append((n, "PASA" if ok else "FALLA", d))


TMP = Path(tempfile.mkdtemp(prefix="test_cache_vision_"))
os.environ.pop("VISION_SIN_CACHE", None)
os.environ["VISION_CACHE_DIR"] = str(TMP / "cache")
import rembg_cache as RC  # noqa: E402

CACHE = RC.carpeta()
chk("la caché del test es la temporal (no la real)", CACHE == TMP / "cache" and CACHE != RC.CACHE_DIR, str(CACHE))

# ── rembg FALSO: máscara determinista que depende de la imagen y de post_process_mask; cuenta las llamadas ─────────────────
LLAMADAS = []
_LK = threading.Lock()


def _remove_falso(img, session=None, only_mask=False, post_process_mask=False, **kw):
    with _LK:
        LLAMADAS.append(getattr(session, "model_name", None))
    pil = img if isinstance(img, Image.Image) else Image.fromarray(np.asarray(img))   # el real también acepta ndarray
    a = np.asarray(pil.convert("L"), dtype=np.uint16)
    m = ((a * 7 + 13 + (50 if post_process_mask else 0)) % 256).astype(np.uint8)
    time.sleep(0.002)          # que los hilos se pisen de verdad
    return Image.fromarray(m, "L") if isinstance(img, Image.Image) else np.asarray(Image.fromarray(m, "L"))


falso = types.ModuleType("rembg")
falso.remove = _remove_falso
_rembg_real = sys.modules.pop("rembg", None)
sys.modules["rembg"] = falso


class _Inner:
    def __init__(self, ruta, prov):
        self._model_path, self._prov = str(ruta), list(prov)

    def get_providers(self):
        return list(self._prov)

    def get_session_options(self):
        return types.SimpleNamespace(intra_op_num_threads=0, inter_op_num_threads=0)


class _Ses:
    def __init__(self, ruta, nombre="isnet-general-use", prov=("CPUExecutionProvider",)):
        self.model_name, self.inner_session = nombre, _Inner(ruta, prov)


ONNX = TMP / "modelo_a.onnx"
ONNX.write_bytes(b"pesos A" * 1000)
ONNX_B = TMP / "modelo_b.onnx"
ONNX_B.write_bytes(b"pesos B" * 1000)
ses = _Ses(ONNX)
rng = np.random.default_rng(4)
IMG = Image.fromarray(rng.integers(0, 256, (96, 54, 3), dtype=np.uint8))        # PIL RGB, como Image.fromarray(cuadro)


def reset():
    LLAMADAS.clear()
    with RC._LK:
        for k in RC._N:
            RC._N[k] = 0


def igual(a, b):
    return (type(a) is type(b) and getattr(a, "mode", None) == getattr(b, "mode", None) and getattr(a, "size", None) == getattr(b, "size", None)
            and np.array_equal(np.array(a), np.array(b)) and np.array(a).dtype == np.array(b).dtype)


def pngs():
    return sorted(CACHE.glob("*.png")) if CACHE.exists() else []


# 1) misma imagen → acierto, salida idéntica, rembg una vez
reset()
esperado = _remove_falso(IMG, session=ses, only_mask=True)
LLAMADAS.clear()
m1 = RC.mascara(IMG, ses, "isnet-general-use")
m2 = RC.mascara(IMG.copy(), ses, "isnet-general-use")
chk("frío: igual que remove() (tipo, modo, tamaño, bytes)", igual(m1, esperado), f"{type(m1)} {getattr(m1, 'mode', '')}")
chk("caliente: igual que remove() y rembg corrió UNA sola vez", igual(m2, esperado) and len(LLAMADAS) == 1, f"llamadas={len(LLAMADAS)}")
chk("contadores: 1 calculado, 1 de caché", RC.contadores()["calc"] == 1 and RC.contadores()["cache"] == 1, str(RC.contadores()))
chk("una entrada .png en la caché", len(pngs()) == 1, str(pngs()))
a2 = np.array(m2)
a2[:] = 0                                                   # el control escribe sobre el alfa (capa_vs_persona borra cajas)
m3 = RC.mascara(IMG, ses, "isnet-general-use")
chk("np.array del acierto es escribible y no ensucia la caché", a2.flags.writeable and igual(m3, esperado))

# 2) un píxel distinto → fallo
reset()
px = np.array(IMG)
px[10, 10, 0] ^= 1
RC.mascara(Image.fromarray(px), ses, "isnet-general-use")
chk("un píxel distinto (1 bit) → otra clave, rembg corre", len(LLAMADAS) == 1 and RC.contadores()["calc"] == 1, str(RC.contadores()))
reset()
RC.mascara(IMG.convert("RGBA"), ses, "isnet-general-use")
chk("mismos píxeles en otro modo (RGBA) → otra clave", len(LLAMADAS) == 1)

# 3) otro modelo / otro .onnx / otros proveedores / otro parámetro → fallo
reset()
RC.mascara(IMG, _Ses(ONNX, nombre="u2net_human_seg"), "u2net_human_seg")
chk("otro modelo (nombre) → fallo", len(LLAMADAS) == 1)
reset()
RC.mascara(IMG, _Ses(ONNX_B), "isnet-general-use")
chk("mismo nombre, otro .onnx (otro sha1) → fallo", len(LLAMADAS) == 1)
reset()
RC.mascara(IMG, _Ses(ONNX, prov=("CUDAExecutionProvider", "CPUExecutionProvider")), "isnet-general-use")
chk("otros proveedores (CUDA vs CPU dan máscaras distintas) → fallo", len(LLAMADAS) == 1)
reset()
mp = RC.mascara(IMG, ses, "isnet-general-use", post_process_mask=True)
chk("otro parámetro (post_process_mask) → fallo y su propia máscara", len(LLAMADAS) == 1
    and igual(mp, _remove_falso(IMG, session=ses, only_mask=True, post_process_mask=True)))
# el .onnx se pisa con OTRO contenido en la misma ruta (proceso nuevo = memo vacío) → fallo
reset()
ONNX.write_bytes(b"pesos A2" * 1000)
with RC._LK:
    RC._MEMO.clear()
RC.mascara(IMG, ses, "isnet-general-use")
chk("mismo .onnx (ruta) con otro contenido → fallo", len(LLAMADAS) == 1)
# tocar sólo el mtime (mismo contenido) → la clave NO cambia (nada se calcula por mtime)
reset()
os.utime(ONNX, (time.time() - 7200, time.time() - 7200))
with RC._LK:
    RC._MEMO.clear()
RC.mascara(IMG, ses, "isnet-general-use")
chk("mtime del .onnx distinto, mismo contenido → acierto", len(LLAMADAS) == 0 and RC.contadores()["cache"] == 1, str(RC.contadores()))

# 4) entradas corruptas → se recalcula y se pisa
k = RC._clave(IMG, ses, "isnet-general-use", {})
f = CACHE / f"{k}.png"
casos = {
    "basura (no es PNG)": lambda: f.write_bytes(b"no soy un png"),
    "PNG truncado a la mitad": lambda: f.write_bytes(f.read_bytes()[: len(f.read_bytes()) // 2]),
    "PNG válido de otro tamaño": lambda: Image.new("L", (10, 10), 255).save(f, format="PNG"),
    "PNG válido sin la huella (píxeles pisados a mano)": lambda: Image.fromarray(np.zeros((96, 54), np.uint8), "L").save(f, format="PNG"),
    "archivo vacío": lambda: f.write_bytes(b""),
}
for nombre, romper in casos.items():
    RC.mascara(IMG, ses, "isnet-general-use")             # deja la entrada buena
    romper()
    reset()
    r = RC.mascara(IMG, ses, "isnet-general-use")
    reset()
    r2 = RC.mascara(IMG, ses, "isnet-general-use")
    chk(f"corrupta ({nombre}) → recalcula, misma salida, y queda sana", igual(r, esperado) and igual(r2, esperado)
        and len(LLAMADAS) == 0 and RC.contadores()["cache"] == 1)
# PNG «L» del tamaño justo con píxeles cambiados pero la huella vieja → no pasa
RC.mascara(IMG, ses, "isnet-general-use")
with Image.open(f) as im:
    im.load()
    txt = dict(im.text)
from PIL.PngImagePlugin import PngInfo  # noqa: E402
pi = PngInfo()
for kk, vv in txt.items():
    pi.add_text(kk, vv)
malo = np.array(esperado)
malo[0, 0] ^= 0xFF
Image.fromarray(malo, "L").save(f, format="PNG", pnginfo=pi)
reset()
r = RC.mascara(IMG, ses, "isnet-general-use")
chk("PNG con la huella vieja y 1 píxel cambiado → se detecta y se recalcula", igual(r, esperado) and len(LLAMADAS) == 1
    and RC.contadores()["rotas"] == 1, str(RC.contadores()))
chk("la línea de resumen avisa las entradas ilegibles", "ilegibles" in RC.resumen(), RC.resumen())

# 5) VISION_SIN_CACHE=1 → ni lee ni escribe
reset()
antes = {p.name: p.stat().st_mtime_ns for p in pngs()}
os.environ["VISION_SIN_CACHE"] = "1"
r = RC.mascara(IMG, ses, "isnet-general-use")                       # tiene entrada buena: igual NO la lee
img_nueva = Image.fromarray(rng.integers(0, 256, (96, 54, 3), dtype=np.uint8))
RC.mascara(img_nueva, ses, "isnet-general-use")                     # nueva: igual NO la escribe
despues = {p.name: p.stat().st_mtime_ns for p in pngs()}
lin_apagada = RC.resumen()
os.environ.pop("VISION_SIN_CACHE")
chk("VISION_SIN_CACHE=1: rembg corre siempre (no lee la caché)", len(LLAMADAS) == 2 and igual(r, esperado), f"llamadas={len(LLAMADAS)}")
chk("VISION_SIN_CACHE=1: no escribe ni toca nada", antes == despues, f"{len(antes)} vs {len(despues)}")
chk("VISION_SIN_CACHE=1: el resumen lo dice", "apagada" in lin_apagada and "2 calculados" in lin_apagada, lin_apagada)
os.environ["VISION_SIN_CACHE"] = "0"
chk("VISION_SIN_CACHE=0 = caché prendida", not RC.apagada())
os.environ.pop("VISION_SIN_CACHE")

# 6) hilos en paralelo (texto_vs_cara_final llama desde un ThreadPoolExecutor)
shutil.rmtree(CACHE, ignore_errors=True)
reset()
imgs = [Image.fromarray(rng.integers(0, 256, (96, 54, 3), dtype=np.uint8)) for _ in range(5)]
esper = [_remove_falso(i, session=ses, only_mask=True) for i in imgs]
LLAMADAS.clear()
errores, malas = [], []


def _hilo(j):
    try:
        for i in range(30):
            q = (i + j) % len(imgs)
            if not igual(RC.mascara(imgs[q], ses, "isnet-general-use"), esper[q]):
                malas.append((j, q))
    except Exception as e:  # noqa: BLE001
        errores.append(repr(e))


hs = [threading.Thread(target=_hilo, args=(j,)) for j in range(8)]
for h in hs:
    h.start()
for h in hs:
    h.join()
c = RC.contadores()
chk("8 hilos × 30: todas las máscaras correctas, sin excepciones", not errores and not malas, f"{errores[:2]} {malas[:3]}")
chk("8 hilos: aciertos + calculados = 240 y la caché tiene las 5", c["cache"] + c["calc"] == 240 and len(pngs()) == 5, str(c))
chk("8 hilos: sin temporales sueltos", not list(CACHE.glob("*.tmp")))

# 7) vencidas: > CACHE_DIAS se borran (una vez por proceso), las frescas quedan
vieja = CACHE / ("0" * 40 + ".png")
Image.new("L", (4, 4)).save(vieja)
tmp_viejo = CACHE / ("1" * 40 + ".123.456.tmp")
tmp_viejo.write_bytes(b"x")
t_v = time.time() - (RC.CACHE_DIAS + 1) * 86400
os.utime(vieja, (t_v, t_v))
os.utime(tmp_viejo, (t_v, t_v))
with RC._LK:
    RC._LIMPIA.clear()
RC.mascara(Image.fromarray(rng.integers(0, 256, (96, 54, 3), dtype=np.uint8)), ses, "isnet-general-use")
chk("vencidas (.png y .tmp de > CACHE_DIAS) borradas; las frescas quedan", not vieja.exists() and not tmp_viejo.exists()
    and len(pngs()) == 6, str(len(pngs())))

# 8) una entrada que no es PIL → directo (sin caché), mismo resultado que remove
reset()
arr = np.array(IMG)
r = RC.mascara(arr, ses, "isnet-general-use")
chk("entrada ndarray → rembg directo, sin escribir", isinstance(r, np.ndarray) and len(LLAMADAS) == 1
    and RC.contadores()["directo"] == 1 and len(pngs()) == 6)
reset()
RC.mascara(IMG, _Ses(TMP / "no_existe.onnx"), "isnet-general-use")
chk("sesión sin .onnx legible → directo (sin caché)", len(LLAMADAS) == 1 and RC.contadores()["directo"] == 1)


# 9) la línea de resumen no la toma ningún filtro de editar.py / cierre_pieza
def regex_de(archivo, nombre):
    arbol = ast.parse(Path(archivo).read_text(encoding="utf-8"))
    for nodo in ast.walk(arbol):
        if isinstance(nodo, ast.Assign) and any(isinstance(t, ast.Name) and t.id == nombre for t in nodo.targets):
            call = nodo.value
            fl = re.I if any("I" in ast.unparse(x).split(".")[-1] for x in call.args[1:]) else 0
            return re.compile(ast.literal_eval(call.args[0]), fl)
    raise LookupError(f"{nombre} no está en {archivo}")


filtros = {"IMPORTA (editar.py)": regex_de(REPO / "editar.py", "IMPORTA")}
for nom in ("PROBLEMA", "CONTEXTO", "VERDE"):
    filtros[f"{nom} (cierre_pieza)"] = regex_de(AQUI / "cierre_pieza.py", nom)
with RC._LK:
    for kk in RC._N:
        RC._N[kk] = 7
lineas = [RC.resumen()]
os.environ["VISION_SIN_CACHE"] = "1"
lineas.append(RC.resumen())
os.environ.pop("VISION_SIN_CACHE")
reset()
lineas.append(RC.resumen())
chk("los filtros se leyeron del código real", filtros["IMPORTA (editar.py)"].search("!! algo") is not None
    and filtros["VERDE (cierre_pieza)"].search("verde — 3 cuadros") is not None and filtros["PROBLEMA (cierre_pieza)"].search("rojo — 2 choques"))
for l in lineas:
    tomada = [n for n, rx in filtros.items() if rx.search(l)]
    chk(f"resumen invisible a los filtros: «{l.strip()}»", not tomada and not l.strip().startswith(("!!", "ROJO", "[ROJO]")), str(tomada))


# 10) rembg REAL (isnet): mascara() == remove() en frío y en caliente
def prueba_real():
    sys.modules.pop("rembg", None)
    if _rembg_real is not None:
        sys.modules["rembg"] = _rembg_real
    try:
        import onnxruntime as _ort
        if "CUDAExecutionProvider" in _ort.get_available_providers():
            import torch  # noqa: F401  (como texto_vs_cara_final vía motor_ocr: sin torch, el CUDA de ORT no halla cudnn64_9.dll)
    except Exception:  # noqa: BLE001
        pass
    try:
        from rembg import new_session, remove
    except Exception as e:  # noqa: BLE001
        return f"(salteado) sin rembg: {e!r}"[:120]
    if not (Path.home() / ".u2net" / "isnet-general-use.onnx").exists() and not os.environ.get("U2NET_HOME"):
        return "(salteado) falta ~/.u2net/isnet-general-use.onnx"
    ses_r = new_session("isnet-general-use")
    yy, xx = np.mgrid[0:960, 0:540]
    sint = np.zeros((960, 540, 3), np.uint8)
    sint[..., 1] = 90
    cab = ((xx - 270) ** 2 / 110 ** 2 + (yy - 330) ** 2 / 140 ** 2) < 1
    cuerpo = (abs(xx - 270) < 200) & (yy > 480)
    sint[cab | cuerpo] = (200, 160, 130)
    im = Image.fromarray(sint)
    ref = remove(im, session=ses_r, only_mask=True)
    reset()
    fria = RC.mascara(im, ses_r, "isnet-general-use")
    caliente = RC.mascara(Image.fromarray(sint.copy()), ses_r, "isnet-general-use")
    c_ = RC.contadores()
    chk("REAL: frío == remove() (tipo, modo, tamaño, bytes)", igual(fria, ref), f"{type(fria)} {fria.mode} {fria.size}")
    chk("REAL: caliente == remove() y sale de la caché", igual(caliente, ref) and c_["calc"] == 1 and c_["cache"] == 1, str(c_))
    return f"REAL con proveedores {ses_r.inner_session.get_providers()}"


nota = "(salteado) --rapido" if "--rapido" in sys.argv else prueba_real()

for n, e, x in RES:
    print(f"{e:6} {n}" + (f"  [{x}]" if e == "FALLA" else ""))
print(nota)
shutil.rmtree(TMP, ignore_errors=True)
sys.exit(1 if any(e == "FALLA" for _, e, _ in RES) else 0)
