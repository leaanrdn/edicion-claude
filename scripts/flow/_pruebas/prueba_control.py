"""prueba_control.py (0.6.0, cola-flow-v2n) — los comandos de CONTROL del puente (puente_control.py), SIN Chrome ni Flow.

Levanta el puente en un puerto de prueba (COLA_FLOW_PRUEBA_PUERTO + 10) con casa y Downloads temporales y una
«extensión» falsa (un hilo que toma /api/pendientes y contesta /api/resultado). Verifica:
  · mirar / pestanas: lo que imprime la CLI sale SIN query strings ni URLs de medios (flow-content.google → «[medio]»);
  · captura: el JPEG va a Downloads/COLA-FLOW/_capturas/flow-*.jpg y SALE del resultado (/api/status sin jpg_b64);
    algo que no es JPEG → ✗ y ningún archivo;
  · abrir: sólo https://flow.google.com (otro host, http, puerto o usuario → código 1 SIN encargar nada);
  · freno de cuenta en la foto → f5 / enfocar / abrir 409, también con --forzar (mirar y captura siguen: 202);
  · algo en vuelo en la corrida → f5 409; --forzar → 202; otra pestaña → 202;
  · estado: huellas distintas → «⚠ Chrome corre archivos distintos»; iguales (o nombres que no son de la lista) → nada;
  · ajustes --modelo-video <otro> → 409 «el modelo de video es fijo»; el exacto (o con otras mayúsculas) → 202.
  python -I -X utf8 scripts/flow/_pruebas/prueba_control.py
"""
import base64
import hashlib
import http.client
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
PUENTE = AQUI.parent / "puente_flow.py"
EXT2 = AQUI.parent / "extension-v2"
PUERTO = int(os.environ.get("COLA_FLOW_PRUEBA_PUERTO", "8798")) + 10   # al lado del de prueba_puente.py, sin chocar
CASA = tempfile.mkdtemp(prefix="colaflow-control-")
DL = Path(tempfile.mkdtemp(prefix="colaflow-control-dl-"))
ENV = {**os.environ, "COLA_FLOW_PUERTO": str(PUERTO), "COLA_FLOW_HOME": CASA, "COLA_FLOW_VENCE_S": "6", "COLA_FLOW_DOWNLOADS": str(DL)}
sys.path.insert(0, str(AQUI.parents[1] / "sistema"))
from sin_ventana import kwargs_sin_ventana  # noqa: E402

manif = json.loads((EXT2 / "manifest.json").read_text(encoding="utf-8"))
EXT_ID = "".join(chr(97 + int(c, 16)) for c in hashlib.sha256(base64.b64decode(manif["key"])).hexdigest()[:32])
ORIGEN = "chrome-extension://" + EXT_ID
MODELO = "Veo 3.1 - Lite [Lower Priority]"
JPG = b"\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00" + b"\x00" * 64 + b"\xff\xd9"
RASTROS = ("token", "SECRETO", "Signature", "SIG2", "flow-content", "authuser")
fallas = []
chequeos = [0]


def ok(cond, que):
    chequeos[0] += 1
    if not cond:
        fallas.append(que)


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


def cli(*a):
    return subprocess.run([sys.executable, "-I", "-X", "utf8", str(PUENTE), *a], env=ENV, capture_output=True, text=True,
                          encoding="utf-8", timeout=60, **kwargs_sin_ventana())


def limpio(txt, que):
    for r in RASTROS:
        ok(r not in txt, f"{que}: sale «{r}» → {txt[-600:]}")


# ---------------------------------------------------------------- la extensión falsa
RESP = {}       # accion → función(datos) → el resultado que «manda la extensión»
VISTAS = []     # las tareas que tomó
PARAR = threading.Event()
K = {"X-Cola-Instancia": "dddddddd-0000-4000-8000-00000000000d"}   # (0.7.1 ronda 2) la extensión falsa manda su id, como la 0.7.1


def ext_falsa():
    while not PARAR.is_set():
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
    K["X-API-Key"] = Path(CASA, "clave.txt").read_text(encoding="utf-8").strip()
    st, d, _ = pedir("POST", "/api/emparejar", {"extension": EXT_ID}, {"Origin": ORIGEN})   # (ronda 2, §12.8) sin id → 409
    ok(st == 409 and d.get("sin_id") is True and "clave" not in d, f"emparejar SIN id de instancia → 409 sin clave ({st} {d})")
    ok(pedir("POST", "/api/emparejar", {"extension": EXT_ID}, {"Origin": ORIGEN, "X-Cola-Instancia": K["X-Cola-Instancia"]})[0] == 200, "emparejar")
    hilo = threading.Thread(target=ext_falsa, daemon=True)
    hilo.start()

    def poner(f):
        return pedir("POST", "/api/estado", {"estado": f}, {**K, "Origin": ORIGEN})[0]

    # (0.6.1 G3) la versión de la foto = la del disco: con otra, `ajustes` → 409 «primero recargar»
    base = {"version": manif["version"], "run": {"estado": "inactivo", "msg": ""}, "cfg": {"aLaVez": 3}, "log": [], "items": [], "ocupado": []}
    ok(poner(base) == 200, "foto base")

    # ---- mirar: lo que imprime sale sin query ni medios
    RESP["mirar"] = lambda d: {"ok": True, "pestana": d.get("pestana", 7), "renglones": 3, "desafio": False, "costo": 0,
                               "texto": "Flow · pestaña 7 · https://flow.google.com/project/abc?token=SECRETO1&authuser=0#x · «x»\n"
                                        "Avisos: 1\n  «Mirá https://flow-content.google/video/a?Signature=SIG2&Expires=1»"}
    r = cli("mirar")
    ok(r.returncode == 0 and "flow.google.com/project/abc" in r.stdout and "[medio]" in r.stdout, "CLI mirar: " + r.stdout[-400:] + r.stderr[-300:])
    limpio(r.stdout + r.stderr, "CLI mirar")
    r = cli("mirar", "--pestana", "12")
    ok(r.returncode == 0 and vistas("mirar") and vistas("mirar")[-1]["datos"].get("pestana") == 12, "CLI mirar --pestana 12 → datos: " + json.dumps(VISTAS[-1:]))
    n = len(vistas("mirar"))
    r = cli("mirar", "--pestana", "-3")
    ok(r.returncode == 1 and "pestaña inválida" in r.stdout and len(vistas("mirar")) == n, "CLI mirar --pestana -3 → ✗ sin encargar: " + r.stdout[-300:])
    st, d, _ = pedir("POST", "/api/mirar", {"pestana": "7; borrar"}, K)
    ok(st == 409 and "pestaña inválida" in d.get("error", ""), f"mirar con pestaña rara → 409: {st} {d}")
    RESP["mirar"] = lambda d: {"ok": False, "error": "la pestaña 7 /project/abc no contestó (¿content script viejo?)"}
    r = cli("mirar")
    ok(r.returncode == 1 and "✗ mirar" in r.stdout and "no contestó" in r.stdout, "CLI mirar sin contestar → ✗: " + r.stdout[-300:])

    # ---- captura: al disco y fuera del resultado
    caps = DL / "COLA-FLOW" / "_capturas"
    RESP["captura"] = lambda d: {"ok": True, "pestana": 7, "jpg_b64": base64.b64encode(JPG).decode("ascii"), "ancho": 1280, "alto": 720}
    r = cli("captura")
    jpgs = sorted(caps.glob("flow-*.jpg")) if caps.exists() else []
    ok(r.returncode == 0 and "✓ captura de la pestaña 7" in r.stdout and "1280×720" in r.stdout, "CLI captura: " + r.stdout[-300:] + r.stderr[-300:])
    ok(len(jpgs) == 1 and jpgs[0].read_bytes() == JPG and str(jpgs[0]) in r.stdout, f"captura en el disco: {jpgs} · {r.stdout[-200:]}")
    tid = vistas("captura")[-1]["task_id"] if vistas("captura") else ""
    st, d, _ = pedir("GET", "/api/status/" + tid, cab=K)
    ok(st == 200 and "jpg_b64" not in json.dumps(d) and (d.get("resultado") or {}).get("bytes") == len(JPG), f"/api/status sin jpg_b64: {st} {json.dumps(d)[:300]}")
    st, d, _ = pedir("GET", "/api/result/" + tid, cab=K)
    ok("jpg_b64" not in json.dumps(d), "/api/result sin jpg_b64")
    for basura in (base64.b64encode(b"no es un jpeg").decode(), "!!!no-es-base64!!!", ""):
        RESP["captura"] = lambda d, b=basura: {"ok": True, "pestana": 7, "jpg_b64": b, "ancho": 1, "alto": 1}
        r = cli("captura")
        ok(r.returncode == 1 and "no es un JPEG" in r.stdout, f"captura basura «{basura[:12]}» → ✗: " + r.stdout[-300:])
    ok(len(list(caps.glob("flow-*.jpg"))) == 1, "la basura dejó archivos: " + str(list(caps.glob("*"))))

    # ---- pestanas
    RESP["pestanas"] = lambda d: {"ok": True, "pestanas": [
        {"id": 7, "titulo": "Proyecto https://flow-content.google/x?Signature=SIG2", "ruta": "https://flow.google.com/project/abc?token=SECRETO3",
         "activa": True, "ventana": 1, "proyecto": "abc", "corrida": True},
        {"id": 8, "titulo": "Flow", "ruta": "https://flow.google.com/", "activa": False, "ventana": 1, "proyecto": None, "corrida": False}]}
    r = cli("pestanas")
    ln = [x for x in r.stdout.splitlines() if x.strip()]
    ok(r.returncode == 0 and len(ln) == 2 and "▶" in ln[0] and "CORRE LA COLA" in ln[0] and "proyecto abc" in ln[0] and "[medio]" in ln[0], "CLI pestanas: " + r.stdout[-400:] + r.stderr[-200:])
    limpio(r.stdout, "CLI pestanas")

    # ---- abrir: sólo Flow (la CLI corta antes de encargar)
    n = len(vistas("abrir"))
    for u in ("https://evil.com/x", "http://flow.google.com/x", "https://flow.google.com.evil.com/x", "https://user@flow.google.com/x",
              "https://flow.google.com:444/x", "javascript:alert(1)", "flow.google.com/x"):
        r = cli("abrir", u, "--esperar", "2")
        ok(r.returncode == 1 and "✗ abrir" in r.stdout and "Sólo abro" in r.stdout, f"CLI abrir «{u}» → código 1: {r.returncode} {r.stdout[-200:]}")
        st, d, _ = pedir("POST", "/api/abrir", {"url": u}, K)
        ok(st == 409 and "Sólo abro" in d.get("error", ""), f"POST abrir «{u}» → 409: {st} {d}")
    time.sleep(0.5)
    ok(len(vistas("abrir")) == n, "se encargó un abrir malo: " + json.dumps(vistas("abrir")[n:]))
    RESP["abrir"] = lambda d: {"ok": True, "pestana": 101, "ruta": d["url"].split("?")[0], "al_frente": True}
    r = cli("abrir", "https://flow.google.com/project/nuevo?token=SECRETO4")
    ok(r.returncode == 0 and "✓ abrí https://flow.google.com/project/nuevo" in r.stdout and "al frente" in r.stdout, "CLI abrir Flow: " + r.stdout[-300:] + r.stderr[-200:])
    limpio(r.stdout, "CLI abrir")

    # ---- freno de cuenta: nada que ACTÚE pasa, ni con --forzar; mirar y captura sí
    hace = time.strftime("%Y-%m-%d %H:%M:%S")
    ok(poner({**base, "run": {"estado": "frenado", "msg": "FRENO DE CUENTA"},
              "freno_cuenta": {"motivo": "Flow dice «actividad inusual»", "texto": "Detectamos actividad inusual en tu cuenta.", "t": hace}}) == 200, "foto con freno")
    for acc, d0 in (("f5", {}), ("f5", {"forzar": True}), ("f5", {"todas": True, "forzar": True}), ("enfocar", {"pestana": 7, "forzar": True}),
                    ("abrir", {"url": "https://flow.google.com/project/x", "forzar": True})):
        st, d, _ = pedir("POST", "/api/" + acc, d0, K)
        ok(st == 409 and "FRENO DE CUENTA" in d.get("error", ""), f"{acc} {d0} con freno → 409: {st} {d}")
    for acc in ("mirar", "captura", "pestanas"):
        st, d, _ = pedir("POST", "/api/" + acc, {}, K)
        ok(st == 202, f"{acc} con freno → 202 (sólo mira): {st} {d}")
    r = cli("f5", "--forzar")
    ok(r.returncode == 1 and "✗ f5" in r.stdout and "FRENO DE CUENTA" in r.stdout, "CLI f5 --forzar con freno → ✗: " + r.stdout[-300:])
    r = cli("enfocar", "7", "--forzar")
    ok(r.returncode == 1 and "FRENO DE CUENTA" in r.stdout, "CLI enfocar con freno → ✗: " + r.stdout[-300:])

    # ---- algo en vuelo: f5 sólo con --forzar (y sólo si toca la pestaña de la corrida)
    ok(poner({**base, "run": {"estado": "corriendo", "msg": "", "tabId": 7}, "ocupado": ["B01: video enviado, esperando la tarjeta"]}) == 200, "foto en vuelo")
    for d0 in ({}, {"pestana": 7}, {"todas": True}):
        st, d, _ = pedir("POST", "/api/f5", d0, K)
        ok(st == 409 and "en vuelo" in d.get("error", "") and "B01" in d.get("error", ""), f"f5 {d0} en vuelo → 409: {st} {d}")
    st, d, _ = pedir("POST", "/api/f5", {"forzar": True}, K)
    ok(st == 202, f"f5 --forzar en vuelo → 202: {st} {d}")
    st, d, _ = pedir("POST", "/api/f5", {"pestana": 8}, K)
    ok(st == 202, f"f5 de OTRA pestaña con la corrida en la 7 → 202: {st} {d}")
    ok(poner({**base, "run": {"estado": "corriendo", "msg": "", "tabId": 7}, "ocupado": []}) == 200, "foto corriendo sin ocupado")
    st, d, _ = pedir("POST", "/api/f5", {}, K)
    ok(st == 409 and "corrida está corriendo" in d.get("error", ""), f"f5 con la corrida corriendo (sin «ocupado») → 409: {st} {d}")
    RESP["f5"] = lambda d: {"ok": True, "f5": [7], "forzado": True}
    r = cli("f5", "--forzar")
    ok(r.returncode == 0 and "✓ F5 de la(s) pestaña(s) 7" in r.stdout and "FORZADO" in r.stdout, "CLI f5 --forzar: " + r.stdout[-300:] + r.stderr[-200:])

    # ---- estado: huellas
    reales = {n: hashlib.sha256((EXT2 / n).read_bytes()).hexdigest() for n in ("background.js", "comun.js", "content.js", "control.js", "mirar.js",
                                                                             "panel.html", "panel.js", "panel.css", "selectores.json", "selectores-v2.json")
              if (EXT2 / n).exists()}
    ok(poner({**base, "control": {"archivos": reales}}) == 200, "foto con huellas iguales")
    r = cli("estado")
    ok(r.returncode == 0 and "Chrome corre archivos distintos" not in r.stdout, "estado con huellas iguales: " + r.stdout[:400] + r.stderr[-200:])
    ok(poner({**base, "control": {"archivos": {**reales, "content.js": "0" * 64, "../puente_flow.py": "1" * 64, "panel.css": None}}}) == 200, "foto con huellas distintas")
    r = cli("estado")
    av = [x for x in r.stdout.splitlines() if "Chrome corre archivos distintos" in x]
    ok(len(av) == 1 and "content.js" in av[0] and "puente_flow" not in av[0] and "panel.css" not in av[0], "estado con huellas distintas: " + r.stdout[:600] + r.stderr[-200:])
    ok(poner({**base, "control": {"archivos": {"../../x": "abc"}}}) == 200 and "Chrome corre" not in cli("estado").stdout, "un nombre que no es de la lista no se compara")
    ok(poner({**base, "control": None}) == 200 and "Chrome corre" not in cli("estado").stdout, "extensión vieja sin huellas: nada")

    # ---- modelo de video FIJO
    ok(poner(base) == 200, "foto quieta")
    for m in ("Veo 3.1 - Fast", "Veo 3.1 - Lite", "Veo 3.1 - Quality", MODELO + " x"):
        st, d, _ = pedir("POST", "/api/ajustes", {"modelo_video": m}, K)
        ok(st == 409 and "el modelo de video es fijo" in d.get("error", "") and MODELO in d.get("error", ""), f"ajustes «{m}» → 409: {st} {d}")
    n = len(vistas("ajustes"))
    r = cli("ajustes", "--modelo-video", "Veo 3.1 - Fast", "--esperar", "2")
    ok(r.returncode == 1 and "✗ ajustes" in r.stdout and "fijo" in r.stdout, "CLI ajustes --modelo-video Fast → ✗: " + r.stdout[-300:] + r.stderr[-200:])
    time.sleep(0.4)
    ok(len(vistas("ajustes")) == n, "el ajuste rechazado llegó a la extensión")
    for m in (MODELO, MODELO.lower(), ""):
        st, d, _ = pedir("POST", "/api/ajustes", {"modelo_video": m}, K)
        ok(st == 202, f"ajustes «{m}» → 202: {st} {d}")
    st, d, _ = pedir("POST", "/api/ajustes", {"a_la_vez": 2}, K)
    ok(st == 202, f"ajustes sin modelo → 202: {st} {d}")
    r = cli("ajustes", "--modelo-video", MODELO)
    ok(r.returncode == 0 and "✓ ajustes" in r.stdout, "CLI ajustes con el exacto → ✓: " + r.stdout[-300:] + r.stderr[-200:])
finally:
    PARAR.set()
    if hilo:
        hilo.join(2)
    if srv.poll() is None:
        srv.kill()
    shutil.rmtree(CASA, ignore_errors=True)
    shutil.rmtree(DL, ignore_errors=True)

print("VEREDICTO control", "FALLA\n  - " + "\n  - ".join(fallas) if fallas else "OK (%d chequeos)" % chequeos[0])
sys.exit(1 if fallas else 0)
