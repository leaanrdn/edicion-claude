"""prueba_abrir.py (17-11, HERRAMIENTA I: Leandro «que cola flow (mcp) pueda abrir directamente la pestaña (ventana también si
es necesario)») — `abrir` sin url, --ventana, --cerrar-huerfanas, el puente apagado y el LANZADOR del navegador (opción A de
Leandro, 17-11: lo fijado a mano en navegador_flow.json), SIN Chrome, sin Brave y sin Flow. Copia de prueba_control.py (mismo
puente de prueba + «extensión» falsa en un hilo, que además manda su foto como la de verdad).

  · conectada: abrir sin url → la tarea va SIN url (la extensión pone «Mentra Labs»); --ventana / --cerrar-huerfanas llegan y
    se dicen; url vacía o de otro host → ✗ (también con --ventana).
  · la extensión contesta → no se lanza nada (tampoco con --seco: «no lanzo nada»).
  · navegador_flow.preparar: arma EXACTO [exe] + args de la config; config que falta, vacía, sin args, con un nombre prohibido,
    otro navegador, otro exe, exe que no está o args que no son banderas → ✗, no lanza. La config viva se lee bien.
  · la extensión SIN consultar (navegador cerrado): sin config → ✗ claro, no lanza ni encarga · --seco imprime el comando exacto
    y no lanza · lanza (COLA_FLOW_LANZAR_ANOTAR: se anota, no se lanza nada) y abre cuando la extensión se conecta · si no se
    conecta en el tope → ✗, no relanza · FRENO DE CUENTA o «actividad inusual» en la foto → ✗, no lanza.
  · el puente APAGADO → `abrir` lo prende, espera la 1.ª consulta (gracia) y abre; sin consulta y con el freno de la última
    foto (CASA/freno.json) → ✗, no lanza; sin consulta y sin freno → lanza y abre; si la extensión tiene FRENO DE CUENTA → ✗,
    nada (lo frena el puente si su foto llegó antes, o la extensión: su traba es la 1.ª llave, como control.js).
  · puente_control.py no lanza procesos: el único Popen vive en navegador_flow.lanzar.
  python -I -X utf8 scripts/flow/_pruebas/prueba_abrir.py
"""
import base64
import hashlib
import http.client
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FLOW = AQUI.parent
PUENTE = FLOW / "puente_flow.py"
EXT2 = FLOW / "extension-v2"
PUERTO = int(os.environ.get("COLA_FLOW_PRUEBA_PUERTO", "8798")) + 14   # control +10 · instancias +12
TMP = Path(tempfile.mkdtemp(prefix="colaflow-abrir-"))
CASA, DL = TMP / "casa", TMP / "dl"
CASA.mkdir()
DL.mkdir()
fallas = []
chequeos = [0]


def ok(cond, que):
    chequeos[0] += 1
    if not cond:
        fallas.append(que)


sys.path.insert(0, str(AQUI.parents[1] / "sistema"))
from sin_ventana import kwargs_sin_ventana  # noqa: E402

NAV_CFG, ANOTA = TMP / "navegador.json", TMP / "lanzados.jsonl"     # la config (falsa) del lanzador y lo que «lanzó»
EXE = TMP / "Brave Falso" / "brave.exe"                              # no es un programa: el lanzador sólo lo anota
EXE.parent.mkdir()
EXE.write_bytes(b"")
ARGS = ["--x-prueba=uno dos", "--y-prueba"]
ENV = {**os.environ, "COLA_FLOW_PUERTO": str(PUERTO), "COLA_FLOW_HOME": str(CASA), "COLA_FLOW_VENCE_S": "8", "COLA_FLOW_DOWNLOADS": str(DL),
       "COLA_FLOW_VISTA_MAX_S": "2", "COLA_FLOW_ESPERA_FOTO_S": "15", "COLA_FLOW_NAVEGADOR_CFG": str(NAV_CFG),
       "COLA_FLOW_LANZAR_ANOTAR": str(ANOTA), "COLA_FLOW_GRACIA_S": "4", "COLA_FLOW_ESPERA_NAVEGADOR_S": "6"}
manif = json.loads((EXT2 / "manifest.json").read_text(encoding="utf-8"))
EXT_ID = "".join(chr(97 + int(c, 16)) for c in hashlib.sha256(base64.b64decode(manif["key"])).hexdigest()[:32])
ORIGEN = "chrome-extension://" + EXT_ID
K = {"X-Cola-Instancia": "eeeeeeee-0000-4000-8000-00000000000e"}


def pedir(metodo, ruta, cuerpo=None, cab=None):
    c = http.client.HTTPConnection("127.0.0.1", PUERTO, timeout=5)
    c.request(metodo, ruta, body=None if cuerpo is None else json.dumps(cuerpo), headers={"Content-Type": "application/json", **(cab or {})})
    r = c.getresponse()
    b = r.read().decode("utf-8")
    c.close()
    try:
        d = json.loads(b) if b else {}
    except ValueError:
        d = {"_crudo": b}
    return r.status, d, dict(r.getheaders())


def cli(*a, timeout=120):
    return subprocess.run([sys.executable, "-I", "-X", "utf8", str(PUENTE), *a], env=ENV, capture_output=True, text=True,
                          encoding="utf-8", timeout=timeout, **kwargs_sin_ventana())


RESP = {}
VISTAS = []
ABIERTAS = []
FOTO = [None]
PARAR = threading.Event()
SONDEA = threading.Event()   # la «extensión» consulta al puente (y le manda su foto) sólo con esto puesto (= el navegador abierto)


def ext_falsa():
    ultima = 0.0
    while not PARAR.is_set():
        if SONDEA.is_set():
            try:
                if FOTO[0] is not None and time.time() - ultima > 1:   # la de verdad la empuja cada ≤ 10 s (y a un puente nuevo)
                    pedir("POST", "/api/estado", {"estado": FOTO[0]}, {**K, "Origin": ORIGEN})
                    ultima = time.time()
                st, d, _ = pedir("GET", "/api/pendientes", cab={**K, "Origin": ORIGEN})
                for t in (d.get("tareas") or []) if st == 200 else []:
                    VISTAS.append(t)
                    f = RESP.get(t["accion"])
                    res = f(t.get("datos") or {}) if f else {"ok": True}
                    pedir("POST", "/api/resultado", {"task_id": t["task_id"], "ok": bool(res.get("ok", True)), "datos": res, "error": res.get("error")},
                          {**K, "Origin": ORIGEN})
            except OSError:
                pass
        PARAR.wait(0.15)


def apagar():   # el puente de prueba (o el que prendió `abrir`); si ya no está, nada
    try:
        pedir("POST", "/api/apagar", {}, K)
    except OSError:
        pass


def vistas(accion):
    return [t for t in VISTAS if t["accion"] == accion]


def poner(f):
    FOTO[0] = f
    return pedir("POST", "/api/estado", {"estado": f}, {**K, "Origin": ORIGEN})[0]


def abrio(d):   # como el `abrir` de control.js: con FRENO DE CUENTA, su traba (la 1.ª llave) no abre nada
    if (FOTO[0] or {}).get("freno_cuenta"):
        return {"ok": False, "error": "No abro: FRENO DE CUENTA puesto (aviso de Flow): nada que actúe pasa", "traba": True}
    ABIERTAS.append(d)
    return {"ok": True, "pestana": 101, "ruta": "https://flow.google.com/project/909da10e-2bbb-4588-99c0-b3ee45161f45", "al_frente": True,
            **({"ventana_nueva": True, "ventana": 55} if d.get("ventana") else {}), **({"cerradas": [11]} if d.get("cerrar_huerfanas") else {})}


def lanzados():
    try:
        return [json.loads(x) for x in ANOTA.read_text(encoding="utf-8").splitlines() if x.strip()]
    except OSError:
        return []


def cfg(d):
    NAV_CFG.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")


def vive_al_lanzar():   # el «navegador» arranca: en cuanto el lanzador anota el comando, la extensión empieza a consultar
    n = len(lanzados())

    def f():
        for _ in range(200):
            if len(lanzados()) > n:
                time.sleep(1)   # el arranque
                SONDEA.set()
                return
            time.sleep(0.1)
    threading.Thread(target=f, daemon=True).start()


VALIDA = {"_leandro": "prueba", "navegador": "brave", "nombre": "Perfil De Prueba", "exe": str(EXE), "args": ARGS}

# ---------------------------------------------------------------- sólo navegador_flow lanza; puente_control no
src = (FLOW / "puente_control.py").read_text(encoding="utf-8")
ok(not any(x in src for x in ("subprocess", "Popen", "os.startfile", "brave.exe", "chrome.exe")),
   "puente_control.py lanza procesos o nombra un exe (el único Popen vive en navegador_flow.lanzar)")
src_nv = (FLOW / "navegador_flow.py").read_text(encoding="utf-8")
ok(src_nv.count("Popen(") == 1 and "os.startfile" not in src_nv, "navegador_flow.py: un solo Popen (en lanzar)")

# ---------------------------------------------------------------- navegador_flow.preparar: sólo la config, exacta
spec = importlib.util.spec_from_file_location("navegador_flow", FLOW / "navegador_flow.py")
NV = importlib.util.module_from_spec(spec)
spec.loader.exec_module(NV)
argv, nombre, err = NV.preparar(TMP / "no-existe.json")
ok(argv is None and "falta la config" in (err or ""), f"preparar sin config → ✗: {err}")
(TMP / "chrome.exe").write_bytes(b"")
for i, (malo, dice) in enumerate([
        ({}, "falta la config"), ([], "falta la config"), ({**VALIDA, "args": []}, "le falta args"),
        ({k: v for k, v in VALIDA.items() if k != "exe"}, "le falta exe"), ({**VALIDA, "nombre": "a"}, "nunca toca"),
        ({**VALIDA, "nombre": " Almir "}, "nunca toca"), ({**VALIDA, "navegador": "chrome"}, "sólo lanzo Brave"),
        ({**VALIDA, "exe": str(TMP / "chrome.exe")}, "sólo lanzo brave.exe"),
        ({**VALIDA, "exe": str(TMP / "otra" / "brave.exe")}, "no encuentro brave.exe"),
        ({**VALIDA, "args": ["https://flow.google.com/"]}, "banderas"), ({**VALIDA, "args": "--y-prueba"}, "banderas"),
        ({**VALIDA, "args": ["--"]}, "banderas")]):
    f = TMP / f"malo{i}.json"
    f.write_text(json.dumps(malo), encoding="utf-8")
    argv, nombre, err = NV.preparar(f)
    ok(argv is None and dice in (err or ""), f"preparar config mala {i} → ✗ «{dice}»: {err}")
cfg(VALIDA)
argv, nombre, err = NV.preparar(NAV_CFG)
ok(err is None and argv == [str(EXE)] + ARGS and nombre == "Perfil De Prueba", f"preparar arma el comando EXACTO: {argv} {err}")
MOSTRADO = f'"{EXE}" --x-prueba="uno dos" --y-prueba'
ok(NV.mostrar(argv or []) == MOSTRADO, f"mostrar: {NV.mostrar(argv or [])}")
vivo = NV.leer_cfg(FLOW / "navegador_flow.json") or {}
argv, nombre, err = NV.preparar(FLOW / "navegador_flow.json")
ok(err is None and argv and argv[1:] == vivo.get("args") and Path(argv[0]).name.lower() == "brave.exe"
   and nombre == "Google Chrome Lea" and "17-11" in str(vivo.get("_leandro")),
   f"la config viva (fijada a mano por Leandro 17-11) se lee bien: {nombre} {err}")
NAV_CFG.unlink()

srv = subprocess.Popen([sys.executable, "-I", "-X", "utf8", str(PUENTE), "servidor"], env=ENV, stdin=subprocess.DEVNULL,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **kwargs_sin_ventana(detach=True))
hilo = None
try:
    st = None
    for _ in range(60):
        try:
            st, d, _ = pedir("GET", "/api/health")
            break
        except OSError:
            time.sleep(0.25)
    ok(st == 200, "health")
    K["X-API-Key"] = (CASA / "clave.txt").read_text(encoding="utf-8").strip()
    ok(pedir("POST", "/api/emparejar", {"extension": EXT_ID}, {"Origin": ORIGEN, "X-Cola-Instancia": K["X-Cola-Instancia"]})[0] == 200, "emparejar")
    hilo = threading.Thread(target=ext_falsa, daemon=True)
    hilo.start()
    SONDEA.set()
    base = {"version": manif["version"], "run": {"estado": "inactivo", "msg": ""}, "cfg": {"aLaVez": 3}, "log": [], "items": [], "ocupado": []}
    ok(poner(base) == 200, "foto base")
    RESP["abrir"] = abrio
    cfg(VALIDA)

    # ---- conectada: abrir sin url / --ventana / --cerrar-huerfanas; urls malas
    r = cli("abrir")
    t = vistas("abrir")[-1] if vistas("abrir") else {}
    ok(r.returncode == 0 and "✓ abrí https://flow.google.com/project/909da10e" in r.stdout and "url" not in (t.get("datos") or {}),
       "CLI abrir sin url: " + r.stdout[-300:] + r.stderr[-300:] + " · " + json.dumps(t.get("datos")))
    r = cli("abrir", "--ventana", "--cerrar-huerfanas")
    t = vistas("abrir")[-1] if vistas("abrir") else {}
    dd = t.get("datos") or {}
    ok(r.returncode == 0 and dd.get("ventana") is True and dd.get("cerrar_huerfanas") is True and "ventana nueva" in r.stdout
       and "huérfana" in r.stdout and "11" in r.stdout,
       "CLI abrir --ventana --cerrar-huerfanas: " + r.stdout[-300:] + r.stderr[-300:] + " · " + json.dumps(dd))
    n0 = len(vistas("abrir"))
    st, d, _ = pedir("POST", "/api/abrir", {}, K)
    ok(st == 202, f"POST abrir SIN url → 202: {st} {d}")
    for _ in range(100):   # 20-11: con la máquina cargada la «extensión» lo veía DESPUÉS de contar n (abajo) → falso «--seco encargó»
        if len(vistas("abrir")) > n0:
            break
        time.sleep(0.1)
    st, d, _ = pedir("POST", "/api/abrir", {"url": ""}, K)
    ok(st == 409 and "Sólo abro" in d.get("error", ""), f"POST abrir url vacía → 409: {st} {d}")
    st, d, _ = pedir("POST", "/api/abrir", {"url": "https://evil.com/x", "ventana": True}, K)
    ok(st == 409 and "Sólo abro" in d.get("error", ""), f"POST abrir url mala con ventana → 409: {st} {d}")
    r = cli("abrir", "https://evil.com/x", "--ventana", "--esperar", "2")
    ok(r.returncode == 1 and "Sólo abro" in r.stdout, "CLI abrir url mala con --ventana → ✗: " + r.stdout[-300:])
    n = len(vistas("abrir"))
    r = cli("abrir", "--seco")
    ok(r.returncode == 0 and "no lanzo nada" in r.stdout and len(vistas("abrir")) == n,
       f"--seco con la extensión contestando → «no lanzo nada», nada encargado (código {r.returncode}, abrir vistos {n}→{len(vistas('abrir'))}): "
       + r.stdout[-300:] + r.stderr[-300:])
    ok(lanzados() == [], f"con la extensión contestando se lanzó algo: {lanzados()}")
    time.sleep(1.5)

    # ---- la extensión SIN consultar (el navegador «cerrado»)
    SONDEA.clear()
    time.sleep(3)
    n = len(vistas("abrir"))
    NAV_CFG.unlink()
    r = cli("abrir", "--ventana")
    ok(r.returncode == 1 and "no contesta" in r.stdout and "falta la config" in r.stdout and "no lanzo" in r.stdout,
       "sin config → ✗ claro: " + r.stdout[-400:] + r.stderr[-300:])
    cfg({})
    r = cli("abrir")
    ok(r.returncode == 1 and "falta la config" in r.stdout, "config vacía → ✗: " + r.stdout[-400:] + r.stderr[-300:])
    cfg(VALIDA)
    r = cli("abrir", "--seco")
    ok(r.returncode == 0 and "lanzaría " + MOSTRADO in r.stdout and "«Perfil De Prueba»" in r.stdout and "«Mentra Labs»" in r.stdout,
       "--seco imprime el comando EXACTO: " + r.stdout[-500:] + r.stderr[-300:])
    ok(lanzados() == [] and len(vistas("abrir")) == n, f"sin config / --seco se lanzó o encargó algo: {lanzados()}")
    vive_al_lanzar()
    r = cli("abrir")
    ok(r.returncode == 0 and "lanzo " + MOSTRADO in r.stdout and "se conectó" in r.stdout and "✓ abrí" in r.stdout
       and lanzados() == [[str(EXE)] + ARGS] and len(vistas("abrir")) == n + 1,
       "lanza EXACTO y abre cuando la extensión se conecta: " + r.stdout[-500:] + r.stderr[-300:] + f" · {lanzados()}")
    SONDEA.clear()
    time.sleep(3)
    n = len(vistas("abrir"))
    r = cli("abrir")
    ok(r.returncode == 1 and "no se conectó en 6 s" in r.stdout and "No lo relanzo" in r.stdout and len(lanzados()) == 2,
       "lanza y la extensión no se conecta → ✗ con tope, sin relanzar: " + r.stdout[-500:] + r.stderr[-300:] + f" · {lanzados()}")
    for nom, f in (("inusual", {**base, "inusual": {"espera": True, "t": time.strftime("%Y-%m-%d %H:%M:%S")}}),
                   ("freno", {**base, "run": {"estado": "frenado", "msg": "FRENO DE CUENTA"},
                              "freno_cuenta": {"motivo": "Flow pide «confirm it's you»", "texto": "Confirm it's you to continue",
                                               "t": time.strftime("%Y-%m-%d %H:%M:%S")}})):
        ok(poner(f) == 200, "foto con " + nom)
        time.sleep(3)
        r = cli("abrir")
        ok(r.returncode == 1 and ("FRENO DE CUENTA" if nom == "freno" else "actividad inusual") in r.stdout
           and "no lanzo el navegador" in r.stdout and len(lanzados()) == 2,
           f"extensión sin consultar + {nom} en la foto → ✗ sin lanzar: " + r.stdout[-400:] + r.stderr[-300:])
    ok(len(vistas("abrir")) == n, "sin la extensión igual se encargó un abrir")

    # ---- el puente APAGADO y la extensión sin consultar: el freno de la última foto (CASA/freno.json) frena el lanzamiento
    apagar()
    srv.wait(10)
    try:
        fj = json.loads((CASA / "freno.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        fj = {}
    ok(str(fj.get("freno") or "").startswith("freno "), f"freno.json guardó el freno: {fj}")
    r = cli("abrir")
    ok(r.returncode == 1 and "lo prendo" in r.stdout and "la última foto" in r.stdout and "no lanzo el navegador" in r.stdout
       and len(lanzados()) == 2, "puente apagado + freno guardado → ✗ sin lanzar: " + r.stdout[-500:] + r.stderr[-300:])
    FOTO[0] = base
    SONDEA.set()
    time.sleep(2.5)
    try:
        fj = json.loads((CASA / "freno.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        fj = {"freno": "?"}
    ok(fj.get("freno") is None, f"la 1.ª foto sin freno lo olvida: {fj}")

    # ---- el puente APAGADO y la extensión consultando: lo prende, la espera y abre (sin lanzar)
    apagar()
    time.sleep(1.5)
    n = len(vistas("abrir"))
    r = cli("abrir")
    ok(r.returncode == 0 and "lo prendo" in r.stdout and "consultó a los" in r.stdout and "✓ abrí" in r.stdout
       and len(vistas("abrir")) == n + 1 and len(lanzados()) == 2,
       "CLI abrir con el puente apagado → lo prende y abre: " + r.stdout[-500:] + r.stderr[-300:])
    # ---- el puente APAGADO y el navegador cerrado (el caso de la PC recién prendida): prende, lanza y abre
    apagar()
    SONDEA.clear()
    time.sleep(1.5)
    vive_al_lanzar()
    r = cli("abrir")
    ok(r.returncode == 0 and "lo prendo" in r.stdout and "lanzo " + MOSTRADO in r.stdout and "se conectó" in r.stdout
       and "✓ abrí" in r.stdout and len(lanzados()) == 3 and len(vistas("abrir")) == n + 2,
       "puente apagado + navegador cerrado → prende, lanza y abre: " + r.stdout[-500:] + r.stderr[-300:])
    # ---- apagado otra vez y la extensión llega con FRENO DE CUENTA: ✗, nada
    apagar()
    time.sleep(1.5)
    FOTO[0] = {**base, "run": {"estado": "frenado", "msg": "FRENO DE CUENTA"},
               "freno_cuenta": {"motivo": "Flow dice «actividad inusual»", "texto": "Detectamos actividad inusual en tu cuenta.",
                                "t": time.strftime("%Y-%m-%d %H:%M:%S")}}
    n = len(ABIERTAS)
    r = cli("abrir")
    ok(r.returncode == 1 and "lo prendo" in r.stdout and "FRENO DE CUENTA" in r.stdout and len(ABIERTAS) == n and len(lanzados()) == 3,
       "puente apagado + la extensión con freno → ✗ sin abrir: " + r.stdout[-500:] + r.stderr[-300:])
finally:
    apagar()   # el que prendió `abrir` (cmd_prender) en el puerto de prueba
    PARAR.set()
    if hilo:
        hilo.join(2)
    if srv.poll() is None:
        srv.kill()
    time.sleep(0.3)
    shutil.rmtree(TMP, ignore_errors=True)

print("VEREDICTO abrir", "FALLA\n  - " + "\n  - ".join(fallas) if fallas else "OK (%d chequeos)" % chequeos[0])
sys.exit(1 if fallas else 0)
