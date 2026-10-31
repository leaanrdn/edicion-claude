# -*- coding: utf-8 -*-
"""test_cierre_espera_ram.py — espera por RAM del cierre UNA vez por invocación (31-10 noche, HERRAMIENTA espera-ram).
Lo que se prueba sobre `cierre_pieza._ejecutar_paralelo` con controles FALSOS (`_ejecutar` y `_commit_pct` reemplazados):
  · modo pieza (default): con la RAM siempre alta la invocación espera ≤ CIERRE_ESPERA_RAM_S EN TOTAL (no por control ni
    sumado en los carriles), deja UNA fila «pieza» con `vencida`, y los resultados son los mismos que sin espera;
  · presupuesto 0 = no espera nada · CIERRE_RAM_MAX sigue mandando (RAM 50 % con tope 85 = no espera; con tope 30 = espera);
  · control que muere por falta de RAM (MemoryError / Unable to allocate / WinError 1455 / bad allocation) se re-corre UNA vez
    en serie al final (fila «reintento»); si vuelve a morir queda su ROJO; un ROJO común NO se re-corre; un OOM de CUDA va por
    el reintento de VRAM de siempre (no dos veces);
  · CIERRE_ESPERA_RAM_POR_CONTROL=1 = lo viejo: espera POR CONTROL (filas «control») y sin reintento por RAM.
Aislado: RAM_ESPERAS a un archivo temporal; no corre ningún control real ni toca piezas.
Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_cierre_espera_ram.py"""
import json
import os
import shutil
import sys
import tempfile
import threading
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import cierre_pieza as C  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
RES = []


def chk(n, ok, d=""):
    RES.append((n, "PASA" if ok else "FALLA", d))


TMP = Path(tempfile.mkdtemp(prefix="test_espera_ram_"))
C.RAM_ESPERAS = TMP / "ram_esperas.jsonl"
for v in ("CIERRE_ESPERA_RAM_POR_CONTROL", "CIERRE_ESPERA_RAM_S", "CIERRE_RAM_MAX", "CIERRE_UN_CARRIL", "CIERRE_TIEMPOS"):
    os.environ.pop(v, None)

COMMIT = {"v": 99.0, "hasta": None}      # commit falso: v; si `hasta` (epoch) → 99 antes y 50 después
INTENTOS = {}
L = threading.Lock()


def commit_falso():
    if COMMIT["hasta"] is not None:
        return 99.0 if time.time() < COMMIT["hasta"] else 50.0
    return COMMIT["v"]


SALIDAS = {}       # label -> lista de (rc, texto) por intento (el último se repite)


def ejecutar_falso(argv, label, cwd=None):
    with L:
        i = INTENTOS.get(label, 0)
        INTENTOS[label] = i + 1
    time.sleep(0.2)
    s = SALIDAS.get(label, [(0, "OK")])
    return s[min(i, len(s) - 1)]


C._commit_pct = commit_falso
C._ejecutar = ejecutar_falso


def preparar(salidas):
    """8 controles: 2 del carril Whisper, 2 del de visión, 4 del pool."""
    C._TRABAJOS.clear()
    C._CACHE_RES.clear()
    INTENTOS.clear()
    SALIDAS.clear()
    SALIDAS.update(salidas)
    nombres = {"coherencia": "coherencia.py", "qa_final_video": "qa_final_video.py",
               "texto_vs_cara_final": "texto_vs_cara_final.py", "tamano_texto": "tamano_texto.py",
               "capa_vs_persona": "capa_vs_persona.py", "sub_vs_cabeza_pip": "sub_vs_cabeza_pip.py",
               "cartel_contraste": "cartel_contraste.py", "micro_plano": "micro_plano.py"}
    for lab, scr in nombres.items():
        C._TRABAJOS[(lab,)] = (["python", scr], lab, None)
    C.RAM_ESPERAS.unlink(missing_ok=True)


def filas():
    try:
        return [json.loads(x) for x in C.RAM_ESPERAS.read_text(encoding="utf-8").splitlines() if x.strip()]
    except OSError:
        return []


def correr(env):
    for k, v in env.items():
        if v is None:
            os.environ.pop(k, None)
        else:
            os.environ[k] = v
    t = time.time()
    C._ejecutar_paralelo(6)
    return time.time() - t


try:
    # 1) modo pieza, RAM siempre alta, presupuesto 2 s: reloj ≤ 2 s + serie de los carriles (2 × 0,2 s) + margen
    COMMIT.update(v=99.0, hasta=None)
    preparar({})
    dt = correr({"CIERRE_ESPERA_RAM_S": "2", "CIERRE_RAM_MAX": None, "CIERRE_ESPERA_RAM_POR_CONTROL": None})
    fs = filas()
    chk("pieza + RAM alta: la invocación espera ≤ presupuesto EN TOTAL (2 s, no 2 s × control ni sumado en carriles)",
        2.0 <= dt < 3.6, f"{dt:.2f} s")
    chk("pieza + RAM alta: UNA sola fila «pieza», vencida, con presupuesto y los controles que esperaron",
        len(fs) == 1 and fs[0].get("modo") == "pieza" and fs[0].get("vencida") is True and fs[0].get("presupuesto_s") == 2.0
        and fs[0].get("control") == "(pieza)" and 1.5 <= fs[0]["espera_s"] <= 2.6 and fs[0].get("n_controles", 0) >= 6,
        json.dumps(fs)[:300])
    chk("pieza: todos los controles corrieron UNA vez y con su resultado", all(INTENTOS.get(l) == 1 for _, l, _ in
                                                                                 C._TRABAJOS.values())
        and all(C._CACHE_RES[k] == (0, "OK") for k in C._TRABAJOS), str(INTENTOS))

    # 2) presupuesto 0 → nada de espera, ninguna fila
    preparar({})
    dt = correr({"CIERRE_ESPERA_RAM_S": "0"})
    chk("presupuesto 0: no espera (< 1 s) y no deja fila", dt < 1.0 and filas() == [], f"{dt:.2f} s {filas()}")

    # 3) CIERRE_RAM_MAX manda: commit 50 % con tope 85 = no espera; con tope 30 = espera el presupuesto
    COMMIT.update(v=50.0)
    preparar({})
    dt = correr({"CIERRE_ESPERA_RAM_S": "1.5", "CIERRE_RAM_MAX": None})
    chk("RAM 50 % y tope 85 (default): no espera", dt < 1.0 and filas() == [], f"{dt:.2f}")
    preparar({})
    dt = correr({"CIERRE_ESPERA_RAM_S": "1.5", "CIERRE_RAM_MAX": "30"})
    chk("RAM 50 % y CIERRE_RAM_MAX=30: espera el presupuesto (1,5 s) y lo anota con tope 30",
        1.5 <= dt < 3.0 and len(filas()) == 1 and filas()[0]["tope"] == 30.0, f"{dt:.2f} {filas()}")

    # 4) la RAM baja a los 1,2 s: se espera sólo hasta la bajada, no todo el presupuesto
    COMMIT.update(hasta=time.time() + 1.2)
    preparar({})
    dt = correr({"CIERRE_ESPERA_RAM_S": "5", "CIERRE_RAM_MAX": None})
    fs = filas()
    chk("la RAM baja a 1,2 s: espera ≈ hasta la bajada (no los 5 s), fila no vencida",
        1.0 <= dt < 3.0 and len(fs) == 1 and fs[0].get("vencida") is False, f"{dt:.2f} {fs}")
    COMMIT.update(v=99.0, hasta=None)

    # 5) reintento por falta de RAM: muere 1 vez con cada firma real → se re-corre en serie y queda el resultado bueno
    mem = {"capa_vs_persona": [(1, "numpy._core._exceptions._ArrayMemoryError: Unable to allocate 24.0 MiB for an array"),
                               (0, "OK capa")],
           "texto_vs_cara_final": [(1, "onnxruntime...Fail: Load model from isnet-general-use.onnx failed:bad allocation"),
                                   (0, "OK cara")],
           "sub_vs_cabeza_pip": [(1, "ImportError: DLL load failed while importing cv2: El archivo de paginación es demasiado"
                                     " pequeño para completar la operación"), (1, "!! sub sobre la cabeza")],
           "cartel_contraste": [(1, "!! contraste 3,1 < 4,5")],                       # ROJO común: NO se re-corre
           "coherencia": [(1, "torch.OutOfMemoryError: CUDA out of memory. Tried to allocate"), (0, "OK coh")],
           "micro_plano": [(1, "MemoryError"), (1, "MemoryError")]}                   # vuelve a morir: queda ROJO
    preparar(mem)
    correr({"CIERRE_ESPERA_RAM_S": "0.5", "CIERRE_RAM_MAX": None})
    R = {l: C._CACHE_RES[(l,)] for l in mem}
    chk("falta de RAM (numpy / onnx bad allocation) → reintento en serie con el resultado bueno",
        R["capa_vs_persona"] == (0, "OK capa") and R["texto_vs_cara_final"] == (0, "OK cara")
        and INTENTOS["capa_vs_persona"] == 2 and INTENTOS["texto_vs_cara_final"] == 2, str(R))
    chk("WinError 1455 (paginación) → reintento; su 2.º veredicto (un ROJO real) es el que queda",
        R["sub_vs_cabeza_pip"] == (1, "!! sub sobre la cabeza") and INTENTOS["sub_vs_cabeza_pip"] == 2, str(R))
    chk("ROJO común (sin firma de memoria) NO se re-corre", INTENTOS["cartel_contraste"] == 1
        and R["cartel_contraste"][0] == 1, str(INTENTOS))
    chk("OOM de CUDA: un solo reintento (el de VRAM de siempre), no también el de RAM",
        INTENTOS["coherencia"] == 2 and R["coherencia"] == (0, "OK coh"), str(INTENTOS))
    chk("vuelve a morir por RAM: 2 intentos y queda el ROJO con su MemoryError (como hoy)",
        INTENTOS["micro_plano"] == 2 and R["micro_plano"] == (1, "MemoryError"), str(R))
    rei = [f for f in filas() if f.get("modo") == "reintento"]
    chk("cada reintento deja su fila «reintento» con rc antes/después y si volvió a faltar RAM",
        sorted(f["control"] for f in rei) == ["capa_vs_persona", "micro_plano", "sub_vs_cabeza_pip", "texto_vs_cara_final"]
        and {f["control"]: f["sin_ram_otra_vez"] for f in rei} == {"capa_vs_persona": False, "micro_plano": True,
                                                                  "sub_vs_cabeza_pip": False, "texto_vs_cara_final": False}
        and all(f["rc_antes"] == 1 for f in rei), json.dumps(rei)[:400])

    # 6) modo VIEJO (CIERRE_ESPERA_RAM_POR_CONTROL=1): RAM alta 1,5 s → cada control espera POR SU CUENTA (filas «control»),
    #    y una falta de RAM NO se re-corre
    COMMIT.update(hasta=time.time() + 4.0)
    preparar({"capa_vs_persona": [(1, "MemoryError"), (0, "OK")]})
    dt = correr({"CIERRE_ESPERA_RAM_POR_CONTROL": "1", "CIERRE_ESPERA_RAM_S": "0"})
    fs = filas()
    chk("modo viejo: espera por control (ignora el presupuesto), una fila «control» por cada control que esperó ≥ 3 s",
        dt >= 4.0 and len(fs) >= 6 and all(f.get("modo") == "control" for f in fs), f"{dt:.2f} {len(fs)} {fs[:1]}")
    chk("modo viejo: la falta de RAM NO se re-corre (queda el ROJO, como antes)",
        INTENTOS["capa_vs_persona"] == 1 and C._CACHE_RES[("capa_vs_persona",)] == (1, "MemoryError"), str(INTENTOS))
    COMMIT.update(v=99.0, hasta=None)

    # 7) las firmas: casan las líneas REALES de los logs 24-30/10 y no un rojo común
    reales = ["numpy._core._exceptions._ArrayMemoryError: Unable to allocate 11.9 MiB for an array with shape (1920, 1080, 3)",
              "MemoryError  (¿declarado en la cola? no encontrado en _edicion.json/_SIGUIENTE-SESION.md)",
              "voz_escondida ROJO — NO VERIFICADO: no se pudo medir la voz (MemoryError: ): oír la pieza",
              "ImportError: DLL load failed while importing cv2: El archivo de paginación es demasiado pequeño",
              "[WinError 1455] El archivo de paginación es demasiado pequeño para completar la operación",
              "Status Message: bfc_arena.cc:358 onnxruntime::BFCArena::AllocateRawInternal Failed to allocate memory",
              "Load model from C:\\Users\\user\\.u2net\\isnet-general-use.onnx failed:bad allocation",
              "OpenBLAS : Memory allocation failed"]
    chk("firmas: las 8 líneas reales de falta de RAM casan", all(C._es_oom_ram(1, x) for x in reales),
        str([x for x in reales if not C._es_oom_ram(1, x)]))
    chk("firmas: un rojo común o rc 0 no casan", not C._es_oom_ram(1, "!! 2 cortes muerden la palabra")
        and not C._es_oom_ram(0, "MemoryError atrapado y resuelto"), "")
    chk("presupuesto: default 30, inválido → 30, negativo → 0",
        [(os.environ.pop("CIERRE_ESPERA_RAM_S", None), C._presupuesto_ram())[1]] == [30.0]
        and (os.environ.__setitem__("CIERRE_ESPERA_RAM_S", "x"), C._presupuesto_ram())[1] == 30.0
        and (os.environ.__setitem__("CIERRE_ESPERA_RAM_S", "-5"), C._presupuesto_ram())[1] == 0.0, "")
finally:
    for v in ("CIERRE_ESPERA_RAM_POR_CONTROL", "CIERRE_ESPERA_RAM_S", "CIERRE_RAM_MAX"):
        os.environ.pop(v, None)
    shutil.rmtree(TMP, ignore_errors=True)

for n, e, x in RES:
    print(f"{e:6} {n}" + (f"  [{x}]" if e == "FALLA" else ""))
sys.exit(1 if any(e == "FALLA" for _, e, _ in RES) else 0)
