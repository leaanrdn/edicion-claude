"""prueba_abrir.py (17-11, HERRAMIENTA I: Leandro «que cola flow (mcp) pueda abrir directamente la pestaña (ventana también si
es necesario)») — `abrir` sin url, --ventana, --cerrar-huerfanas, --seco y el LANZADOR del navegador (navegador_flow.py),
SIN Chrome, sin Brave y sin Flow. Copia de prueba_control.py (mismo puente de prueba + «extensión» falsa en un hilo).

  · navegador_flow.py contra un «User Data» de Brave FALSO (carpeta temporal): elige el perfil que tiene Cola Flow cargada
    desde extension-v2 + la cuenta en su storage; el perfil «a» NO SE LEE (ni para descartarlo); uno con la extensión del
    proveedor no es candidato; dos posibles → error claro (no elige); fijado «a» / «Almir» / un nombre que cambió → error;
    sólo brave.exe; el comando es [brave.exe, --profile-directory=<dir>] SIN url.
  · CLI (puente en COLA_FLOW_PRUEBA_PUERTO + 14): abrir sin url → la tarea va SIN url (la extensión pone «Mentra Labs»);
    --ventana / --cerrar-huerfanas llegan; url vacía → ✗; --seco con la extensión conectada → «no lanzo nada»; sin conectar
    → imprime el comando (y no lanza); sin conectar con FRENO en la foto → ✗ sin lanzar; sin conectar → lanza (anotado),
    espera el contacto y encarga.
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
CF_ID = "jpmmkaogfmegeifahdeihbokinndjcjl"
PROV = "ahjnhifdalnbkggdpanjdopdlgejknod"   # la del proveedor (de confianza; su perfil no se toca): acá sólo un id en un JSON falso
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


# ---------------------------------------------------------------- un «User Data» de Brave falso
def perfil(datos, d, nombre, ext=None, cuenta=False, proveedor=False):
    p = datos / d
    p.mkdir(parents=True, exist_ok=True)
    st = {"aaaabbbbccccddddeeeeffffgggghhhh": {"path": "C:/otra/cosa", "location": 1}}
    if ext:
        st[CF_ID] = {"path": str(ext), "location": 4, "state": 1}
    if proveedor:
        st[PROV] = {"path": PROV + "/1.3.0_0", "location": 1}
    (p / "Secure Preferences").write_text(json.dumps({"extensions": {"settings": st}}), encoding="utf-8")
    (p / "Preferences").write_text(json.dumps({"profile": {"name": nombre}}), encoding="utf-8")
    if cuenta:
        les = p / "Local Extension Settings" / CF_ID
        les.mkdir(parents=True, exist_ok=True)
        (les / "000003.log").write_bytes(b"\x00cfg\x00{\"cuentas\":[\"leaaroldan@gmail.com\"]}\x00" * 3)


def local_state(datos, nombres):
    datos.mkdir(parents=True, exist_ok=True)
    (datos / "Local State").write_text(json.dumps({"profile": {"info_cache": {d: {"name": n} for d, n in nombres.items()}, "last_used": "Profile 1"}}),
                                       encoding="utf-8")


def cargar_nv():
    p = FLOW / "navegador_flow.py"
    if not p.exists():
        return None
    spec = importlib.util.spec_from_file_location("navegador_flow_prueba", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


EXE = TMP / "bin" / "brave.exe"
EXE.parent.mkdir()
EXE.write_bytes(b"MZ")
CHROME = TMP / "bin" / "chrome.exe"
CHROME.write_bytes(b"MZ")
NV = cargar_nv()
ok(NV is not None, "falta scripts/flow/navegador_flow.py (el lanzador)")

if NV:
    LEIDOS = []
    _mirar0 = NV.mirar_perfil

    def espia(datos, d, ext2):
        LEIDOS.append(d)
        return _mirar0(datos, d, ext2)
    NV.mirar_perfil = espia

    D1 = TMP / "brave1"
    local_state(D1, {"Default": "Personal", "Profile 1": "Google Chrome Lea", "Profile 2": "a", "Profile 3": "Prov", "Profile 4": "Almir",
                     "Profile 5": "Copia"})
    perfil(D1, "Default", "Personal")
    perfil(D1, "Profile 1", "Google Chrome Lea", ext=EXT2, cuenta=True)
    perfil(D1, "Profile 2", "a", ext=EXT2, cuenta=True)                    # si se leyera, serían DOS candidatos
    perfil(D1, "Profile 3", "Prov", ext=EXT2, cuenta=True, proveedor=True)  # con la del proveedor: nunca
    perfil(D1, "Profile 4", "Almir", ext=EXT2, cuenta=True)                # otro perfil (no es éste)
    perfil(D1, "Profile 5", "Copia", ext=TMP / "copia" / "extension-v2", cuenta=True)   # cargada desde OTRA carpeta
    r, err = NV.identificar(D1, EXT2)
    ok(err is None and r and r.get("dir") == "Profile 1" and r.get("nombre") == "Google Chrome Lea", f"identificar → Profile 1: {r} {err}")
    ok("Profile 2" not in LEIDOS, "el perfil «a» se LEYÓ: " + ", ".join(LEIDOS))
    ok("Profile 4" not in LEIDOS, "el perfil «Almir» se leyó: " + ", ".join(LEIDOS))
    pr = (r or {}).get("prueba") or ""
    ok("extension-v2" in pr and "leaaroldan" in pr and "proveedor" in pr, "la prueba no dice carpeta / cuenta / sin proveedor: " + pr)
    ok(" a " not in json.dumps(r or {}) and "«a»" not in pr, "la prueba nombra al perfil «a»: " + pr)

    # empate: otro con la extensión pero SIN la cuenta → la cuenta desempata
    perfil(D1, "Profile 6", "Sin cuenta", ext=EXT2)
    local_state(D1, {"Default": "Personal", "Profile 1": "Google Chrome Lea", "Profile 2": "a", "Profile 3": "Prov", "Profile 6": "Sin cuenta"})
    r, err = NV.identificar(D1, EXT2)
    ok(err is None and r and r.get("dir") == "Profile 1", f"desempate por la cuenta: {r} {err}")
    # dos con extensión + cuenta → ambiguo: NO elige
    perfil(D1, "Profile 7", "Gemelo", ext=EXT2, cuenta=True)
    local_state(D1, {"Profile 1": "Google Chrome Lea", "Profile 2": "a", "Profile 7": "Gemelo"})
    r, err = NV.identificar(D1, EXT2)
    ok(r is None and err and "Google Chrome Lea" in err and "Gemelo" in err and "fij" in err.lower(), f"ambiguo → error: {r} {err}")
    ok(err is None or "«a»" not in err, "el error nombra al perfil «a»: " + str(err))
    # el correcto se fija a mano con --dir (sólo se lee ése); el «a» por --dir → error SIN leerlo
    del LEIDOS[:]
    c, err = NV.fijar(D1, EXT2, TMP / "dir.json", EXE, "Profile 7")
    ok(err is None and c and c.get("dir") == "Profile 7" and LEIDOS == ["Profile 7"], f"fijar --dir: {c} {err} · {LEIDOS}")
    del LEIDOS[:]
    c, err = NV.fijar(D1, EXT2, TMP / "dir.json", EXE, "Profile 2")
    ok(c is None and err and not LEIDOS, f"fijar --dir del «a» → error sin leer: {c} {err} · {LEIDOS}")
    # ninguno
    D2 = TMP / "brave2"
    local_state(D2, {"Default": "Personal"})
    perfil(D2, "Default", "Personal")
    r, err = NV.identificar(D2, EXT2)
    ok(r is None and err and "extension-v2" in err, f"ninguno → error: {r} {err}")
    r, err = NV.identificar(TMP / "no-existe", EXT2)
    ok(r is None and err, f"sin Brave → error: {r} {err}")

    # fijar + verificar (al lanzar sólo se lee el perfil FIJADO)
    local_state(D1, {"Default": "Personal", "Profile 1": "Google Chrome Lea", "Profile 2": "a", "Profile 3": "Prov"})
    CFG = TMP / "navegador_flow.json"
    c, err = NV.fijar(D1, EXT2, CFG, EXE)
    ok(err is None and CFG.exists() and c.get("dir") == "Profile 1" and c.get("prueba") and c.get("fijado"), f"fijar: {c} {err}")
    del LEIDOS[:]
    argv, pr, err = NV.preparar(D1, EXT2, CFG)
    ok(err is None and argv == [str(EXE), "--profile-directory=Profile 1"], f"preparar: {argv} {err}")
    ok(LEIDOS == ["Profile 1"], "al lanzar se leyó otro perfil además del fijado: " + ", ".join(LEIDOS))
    ok(not any("http" in x or "flow" in x.lower() for x in (argv or [])[1:]), "el comando lleva una url: " + str(argv))   # [0] = el exe (la temporal dice «colaflow»)
    # sin fijar → error que dice qué falta
    argv, pr, err = NV.preparar(D1, EXT2, TMP / "no-hay.json")
    ok(argv is None and err and "perfil --fijar" in err, f"sin fijar → error: {argv} {err}")
    # fijado «a» (a mano) → error, SIN leer su carpeta
    for nom, d in (("a", "Profile 2"), (" A ", "Profile 2"), ("Almir", "Profile 4")):
        CFG.write_text(json.dumps({"dir": d, "nombre": nom, "exe": str(EXE)}), encoding="utf-8")
        del LEIDOS[:]
        argv, pr, err = NV.preparar(D1, EXT2, CFG)
        ok(argv is None and err and not LEIDOS, f"fijado «{nom}» → error sin leer: {argv} {err} · leídos {LEIDOS}")
    # el dir fijado ahora se llama «a» en Local State → error sin leer
    CFG.write_text(json.dumps({"dir": "Profile 1", "nombre": "Google Chrome Lea", "exe": str(EXE)}), encoding="utf-8")
    local_state(D1, {"Profile 1": "a"})
    del LEIDOS[:]
    argv, pr, err = NV.preparar(D1, EXT2, CFG)
    ok(argv is None and err and not LEIDOS, f"el fijado se renombró «a» → error sin leer: {argv} {err} · {LEIDOS}")
    local_state(D1, {"Profile 1": "Otro nombre"})
    argv, pr, err = NV.preparar(D1, EXT2, CFG)
    ok(argv is None and err and "fijar" in err, f"el fijado cambió de nombre → error: {argv} {err}")
    local_state(D1, {"Default": "Personal", "Profile 1": "Google Chrome Lea", "Profile 2": "a"})
    # dir raro / exe que no es brave.exe
    for dd in ("../Profile 1", "Profile 1\\..\\x", "Profile 1 --x", ""):
        CFG.write_text(json.dumps({"dir": dd, "nombre": "Google Chrome Lea", "exe": str(EXE)}), encoding="utf-8")
        argv, pr, err = NV.preparar(D1, EXT2, CFG)
        ok(argv is None and err, f"dir raro «{dd}» → error: {argv} {err}")
    CFG.write_text(json.dumps({"dir": "Profile 1", "nombre": "Google Chrome Lea", "exe": str(CHROME)}), encoding="utf-8")
    argv, pr, err = NV.preparar(D1, EXT2, CFG)
    ok(argv is None and err and "brave.exe" in err, f"exe chrome.exe → error: {argv} {err}")
    # el fijado perdió la extensión (o ganó la del proveedor) → error
    c, err = NV.fijar(D1, EXT2, CFG, EXE)
    perfil(D1, "Profile 1", "Google Chrome Lea", ext=EXT2, cuenta=True, proveedor=True)
    argv, pr, err = NV.preparar(D1, EXT2, CFG)
    ok(argv is None and err and "proveedor" in err, f"el fijado tiene la del proveedor → error: {argv} {err}")
    perfil(D1, "Profile 1", "Google Chrome Lea", ext=TMP / "copia", cuenta=True)
    argv, pr, err = NV.preparar(D1, EXT2, CFG)
    ok(argv is None and err and "extension-v2" in err, f"el fijado carga otra carpeta → error: {argv} {err}")
    perfil(D1, "Profile 1", "Google Chrome Lea", ext=EXT2, cuenta=True)
    NV.mirar_perfil = _mirar0
    # mostrar: el comando como se pegaría en una consola
    ok(NV.mostrar([str(EXE), "--profile-directory=Profile 1"]).endswith('--profile-directory="Profile 1"'), "mostrar: " + NV.mostrar([str(EXE), "--profile-directory=Profile 1"]))

# ---------------------------------------------------------------- CLI contra un puente de prueba
sys.path.insert(0, str(AQUI.parents[1] / "sistema"))
from sin_ventana import kwargs_sin_ventana  # noqa: E402

D3 = TMP / "brave3"
local_state(D3, {"Default": "Personal", "Profile 1": "Google Chrome Lea", "Profile 2": "a"})
perfil(D3, "Default", "Personal")
perfil(D3, "Profile 1", "Google Chrome Lea", ext=EXT2, cuenta=True)
CFG3 = TMP / "cfg3.json"
ANOTA = TMP / "lanzado.jsonl"
ENV = {**os.environ, "COLA_FLOW_PUERTO": str(PUERTO), "COLA_FLOW_HOME": str(CASA), "COLA_FLOW_VENCE_S": "8", "COLA_FLOW_DOWNLOADS": str(DL),
       "COLA_FLOW_BRAVE_DATOS": str(D3), "COLA_FLOW_BRAVE_EXE": str(EXE), "COLA_FLOW_NAVEGADOR_CFG": str(CFG3),
       "COLA_FLOW_LANZAR_ANOTAR": str(ANOTA), "COLA_FLOW_VISTA_MAX_S": "2", "COLA_FLOW_ESPERA_NAVEGADOR_S": "15", "COLA_FLOW_ESPERA_FOTO_S": "10"}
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


def cli(*a, timeout=90):
    return subprocess.run([sys.executable, "-I", "-X", "utf8", str(PUENTE), *a], env=ENV, capture_output=True, text=True,
                          encoding="utf-8", timeout=timeout, **kwargs_sin_ventana())


RESP = {}
VISTAS = []
PARAR = threading.Event()
SONDEA = threading.Event()   # la «extensión» consulta al puente sólo con esto puesto (= el navegador abierto)


def ext_falsa():
    while not PARAR.is_set():
        if SONDEA.is_set():
            try:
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


def vistas(accion):
    return [t for t in VISTAS if t["accion"] == accion]


def poner(f):
    return pedir("POST", "/api/estado", {"estado": f}, {**K, "Origin": ORIGEN})[0]


def abrio(d):
    return {"ok": True, "pestana": 101, "ruta": "https://flow.google.com/project/909da10e-2bbb-4588-99c0-b3ee45161f45", "al_frente": True,
            **({"ventana_nueva": True, "ventana": 55} if d.get("ventana") else {}), **({"cerradas": [11]} if d.get("cerrar_huerfanas") else {})}


srv = None
hilo = None
if NV:
    srv = subprocess.Popen([sys.executable, "-I", "-X", "utf8", str(PUENTE), "servidor"], env=ENV, stdin=subprocess.DEVNULL,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **kwargs_sin_ventana(detach=True))
try:
    if srv:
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

        # ---- perfil: muestra / fija (contra el Brave falso)
        r = cli("perfil")
        ok(r.returncode == 0 and "Profile 1" in r.stdout and "Google Chrome Lea" in r.stdout and not CFG3.exists(), "CLI perfil (sin fijar: muestra, no escribe): " + r.stdout[-400:] + r.stderr[-300:])
        r = cli("perfil", "--fijar")
        ok(r.returncode == 0 and CFG3.exists() and "Profile 1" in r.stdout, "CLI perfil --fijar: " + r.stdout[-400:] + r.stderr[-300:])

        # ---- conectada: abrir sin url / --ventana / --cerrar-huerfanas; --seco no lanza nada
        r = cli("abrir")
        t = vistas("abrir")[-1] if vistas("abrir") else {}
        ok(r.returncode == 0 and "✓ abrí https://flow.google.com/project/909da10e" in r.stdout and "url" not in (t.get("datos") or {}),
           "CLI abrir sin url: " + r.stdout[-300:] + r.stderr[-300:] + " · " + json.dumps(t.get("datos")))
        r = cli("abrir", "--ventana", "--cerrar-huerfanas")
        t = vistas("abrir")[-1] if vistas("abrir") else {}
        dd = t.get("datos") or {}
        ok(r.returncode == 0 and dd.get("ventana") is True and dd.get("cerrar_huerfanas") is True and "ventana nueva" in r.stdout and "huérfana" in r.stdout and "11" in r.stdout,
           "CLI abrir --ventana --cerrar-huerfanas: " + r.stdout[-300:] + r.stderr[-300:] + " · " + json.dumps(dd))
        n = len(vistas("abrir"))
        st, d, _ = pedir("POST", "/api/abrir", {}, K)
        ok(st == 202, f"POST abrir SIN url → 202: {st} {d}")
        st, d, _ = pedir("POST", "/api/abrir", {"url": ""}, K)
        ok(st == 409 and "Sólo abro" in d.get("error", ""), f"POST abrir url vacía → 409: {st} {d}")
        st, d, _ = pedir("POST", "/api/abrir", {"url": "https://evil.com/x", "ventana": True}, K)
        ok(st == 409 and "Sólo abro" in d.get("error", ""), f"POST abrir url mala con ventana → 409: {st} {d}")
        r = cli("abrir", "https://evil.com/x", "--ventana", "--esperar", "2")
        ok(r.returncode == 1 and "Sólo abro" in r.stdout, "CLI abrir url mala con --ventana → ✗: " + r.stdout[-300:])
        time.sleep(1.5)
        n = len(vistas("abrir"))
        r = cli("abrir", "--seco")
        ok(r.returncode == 0 and "no lanzo nada" in r.stdout and not ANOTA.exists(), "CLI abrir --seco conectada: " + r.stdout[-300:] + r.stderr[-300:])
        time.sleep(0.5)
        ok(len(vistas("abrir")) == n, "--seco encargó un abrir")

        # ---- SIN conectar (el navegador «cerrado»): --seco imprime el comando y no lanza
        SONDEA.clear()
        time.sleep(3)
        r = cli("abrir", "--seco")
        ok(r.returncode == 0 and "lanzaría" in r.stdout and '--profile-directory="Profile 1"' in r.stdout and "brave.exe" in r.stdout and not ANOTA.exists(),
           "CLI abrir --seco sin conectar: " + r.stdout[-400:] + r.stderr[-300:])
        ok("«a»" not in r.stdout, "la salida nombra al perfil «a»: " + r.stdout[-300:])
        # con FRENO DE CUENTA en la foto → ✗ sin lanzar nada
        ok(poner({**base, "run": {"estado": "frenado", "msg": "FRENO DE CUENTA"},
                  "freno_cuenta": {"motivo": "Flow dice «actividad inusual»", "texto": "Detectamos actividad inusual en tu cuenta.", "t": time.strftime("%Y-%m-%d %H:%M:%S")}}) == 200, "foto con freno")
        time.sleep(3)
        r = cli("abrir")
        ok(r.returncode == 1 and "FRENO DE CUENTA" in r.stdout and not ANOTA.exists(), "CLI abrir sin conectar con freno → ✗ sin lanzar: " + r.stdout[-300:] + r.stderr[-300:])
        r = cli("abrir", "--seco")
        ok(r.returncode == 1 and "FRENO DE CUENTA" in r.stdout and "lanzaría" not in r.stdout, "CLI abrir --seco con freno → ✗: " + r.stdout[-300:])
        ok(len(vistas("abrir")) == n, "con freno se encargó un abrir")
        # sin freno: lanza (anotado), la «extensión» arranca, se conecta y el abrir sale
        ok(poner(base) == 200, "foto sin freno")
        time.sleep(3)

        def navegador_abre():
            fin = time.time() + 20
            while time.time() < fin and not ANOTA.exists():
                time.sleep(0.2)
            if ANOTA.exists():
                time.sleep(1)
                poner(base)
                SONDEA.set()
        threading.Thread(target=navegador_abre, daemon=True).start()
        r = cli("abrir")
        lanz = [json.loads(x) for x in ANOTA.read_text(encoding="utf-8").splitlines() if x.strip()] if ANOTA.exists() else []
        ok(len(lanz) == 1 and lanz[0] == [str(EXE), "--profile-directory=Profile 1"], "lanzado: " + json.dumps(lanz))
        ok(r.returncode == 0 and "lanzo" in r.stdout and "✓ abrí" in r.stdout and len(vistas("abrir")) == n + 1, "CLI abrir sin conectar → lanza y abre: " + r.stdout[-500:] + r.stderr[-300:])
        # lanzado y la extensión NUNCA se conecta → ✗ con el tope (no relanza)
        SONDEA.clear()
        ANOTA.unlink()
        time.sleep(3)
        r = cli("abrir", timeout=120)
        lanz = [json.loads(x) for x in ANOTA.read_text(encoding="utf-8").splitlines() if x.strip()] if ANOTA.exists() else []
        ok(r.returncode == 1 and len(lanz) == 1 and "no se conectó" in r.stdout, "lanzado sin conexión → ✗ con tope: " + r.stdout[-400:] + r.stderr[-300:])
        # perfil sin fijar → ✗ que dice qué falta, sin lanzar
        CFG3.unlink()
        ANOTA.unlink()
        r = cli("abrir")
        ok(r.returncode == 1 and "perfil --fijar" in r.stdout and not ANOTA.exists(), "sin fijar → ✗: " + r.stdout[-300:] + r.stderr[-300:])

        # ---- el puente APAGADO / recién prendido (sin foto) y la última foto que vio tenía FRENO → no lanza (CASA/freno.json)
        ok(cli("perfil", "--fijar").returncode == 0, "re-fijar")
        FRENO_J = CASA / "freno.json"
        ok(poner(base) == 200 and json.loads(FRENO_J.read_text(encoding="utf-8")).get("freno") is None if FRENO_J.exists() else False,
           "foto sin freno → freno.json sin freno")
        ok(poner({**base, "run": {"estado": "frenado", "msg": "FRENO DE CUENTA"},
                  "freno_cuenta": {"motivo": "desafío", "texto": "Verificá que sos vos", "t": time.strftime("%Y-%m-%d %H:%M:%S")}}) == 200, "foto con freno (2)")
        g = json.loads(FRENO_J.read_text(encoding="utf-8")) if FRENO_J.exists() else {}
        ok(g.get("freno") and g.get("t"), "foto con freno → freno.json lo guarda: " + json.dumps(g))
        pedir("POST", "/api/apagar", {}, K)
        srv.wait(10)
        r = cli("abrir", "--seco")
        ok(r.returncode == 1 and "FRENO" in r.stdout and "lanzaría" not in r.stdout and not ANOTA.exists(),
           "puente apagado + freno guardado, --seco → ✗: " + r.stdout[-400:] + r.stderr[-300:])
        r = cli("abrir")
        ok(r.returncode == 1 and "FRENO" in r.stdout and not ANOTA.exists(),
           "puente recién prendido (sin foto) + freno guardado → ✗ sin lanzar: " + r.stdout[-400:] + r.stderr[-300:])
finally:
    try:
        pedir("POST", "/api/apagar", {}, K)   # el que prendió `abrir` (cmd_prender) en el puerto de prueba
    except OSError:
        pass
    PARAR.set()
    if hilo:
        hilo.join(2)
    if srv and srv.poll() is None:
        srv.kill()
    time.sleep(0.3)
    shutil.rmtree(TMP, ignore_errors=True)

print("VEREDICTO abrir", "FALLA\n  - " + "\n  - ".join(fallas) if fallas else "OK (%d chequeos)" % chequeos[0])
sys.exit(1 if fallas else 0)
