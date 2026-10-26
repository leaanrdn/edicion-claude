"""prueba_puente.py — prueba el puente (scripts/flow/puente_flow.py) en 127.0.0.1, SIN Chrome ni Flow.

Levanta el servidor en un puerto de prueba (8798) con una casa temporal y verifica: guardias (clave, Host contra
DNS rebinding, Origin ajeno), emparejado sólo para la v2, CORS/preflight, tareas G-Labs (202 → pendientes →
resultado → status/result), /api/stop, vencimiento, cuerpo «chunked», la foto del estado, la CLI (estado, tiempos
en vivo y de un manifiesto, «sigue» sin colgarse) y el apagado. La prueba de punta a punta con la extensión es
la maqueta: node scripts/flow/_pruebas/maqueta_flow_v2.js todos
  python -I -X utf8 scripts/flow/_pruebas/prueba_puente.py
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
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PUENTE = AQUI.parent / "puente_flow.py"
PUERTO = 8798
CASA = tempfile.mkdtemp(prefix="colaflow-puente-")
ENV = {**os.environ, "COLA_FLOW_PUERTO": str(PUERTO), "COLA_FLOW_HOME": CASA, "COLA_FLOW_VENCE_S": "2"}
sys.path.insert(0, str(AQUI.parents[1] / "sistema"))
from sin_ventana import kwargs_sin_ventana  # noqa: E402

manif = json.loads((AQUI.parent / "extension-v2" / "manifest.json").read_text(encoding="utf-8"))
EXT_ID = "".join(chr(97 + int(c, 16)) for c in hashlib.sha256(base64.b64decode(manif["key"])).hexdigest()[:32])
ORIGEN = "chrome-extension://" + EXT_ID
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


srv = subprocess.Popen([sys.executable, "-I", "-X", "utf8", str(PUENTE), "servidor"], env=ENV, stdin=subprocess.DEVNULL,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **kwargs_sin_ventana(detach=True))
try:
    st = None
    for _ in range(60):
        try:
            st, d, _ = pedir("GET", "/api/health")
            break
        except OSError:
            time.sleep(0.25)
    ok(st == 200 and d.get("ok"), "health")
    ok(EXT_ID == "jpmmkaogfmegeifahdeihbokinndjcjl", "id de la extensión: " + EXT_ID)
    clave = Path(CASA, "clave.txt").read_text(encoding="utf-8").strip()
    K = {"X-API-Key": clave}
    ok(len(clave) >= 30, "clave corta")
    # guardias
    ok(pedir("GET", "/api/estado")[0] == 401, "sin clave → 401")
    ok(pedir("GET", "/api/estado", cab={"X-API-Key": "mala"})[0] == 401, "clave mala → 401")
    ok(pedir("GET", "/api/health", cab={"Host": f"evil.example:{PUERTO}"})[0] == 403, "Host ajeno → 403 (DNS rebinding)")
    ok(pedir("GET", "/api/estado", cab={**K, "Origin": "https://evil.example"})[0] == 403, "Origin ajeno con clave → 403")
    ok(pedir("POST", "/api/emparejar", {"extension": EXT_ID})[0] == 403, "emparejar sin Origin (terminal) → 403")
    ok(pedir("POST", "/api/emparejar", {}, {"Origin": "chrome-extension://" + "b" * 32})[0] == 403, "emparejar otra extensión → 403")
    st, d, h = pedir("POST", "/api/emparejar", {"extension": EXT_ID}, {"Origin": ORIGEN})
    ok(st == 200 and d.get("clave") == clave and h.get("Access-Control-Allow-Origin") == ORIGEN, "emparejar la v2 → clave + CORS")
    st, _, h = pedir("OPTIONS", "/api/pendientes", cab={"Origin": ORIGEN, "Access-Control-Request-Method": "GET"})
    ok(st == 204 and "X-API-Key" in h.get("Access-Control-Allow-Headers", ""), "preflight de la v2 → 204")
    ok(pedir("OPTIONS", "/api/pendientes", cab={"Origin": "https://evil.example"})[0] == 403, "preflight ajeno → 403")
    # tareas (G-Labs)
    st, d, _ = pedir("POST", "/api/empezar", {}, K)
    ok(st == 202 and d.get("task_id"), "POST empezar → 202 task_id")
    tid = d.get("task_id", "")
    ok(pedir("GET", "/api/result/" + tid, cab=K)[0] == 202, "result en cola → 202")
    st, d, _ = pedir("GET", "/api/pendientes", cab={**K, "Origin": ORIGEN})
    ok(st == 200 and [t["task_id"] for t in d.get("tareas", [])] == [tid] and d["tareas"][0]["accion"] == "empezar", "pendientes → la tarea")
    ok(pedir("GET", "/api/pendientes", cab=K)[1].get("tareas") == [], "una tarea no se entrega dos veces")
    ok(pedir("POST", "/api/resultado", {"task_id": tid, "ok": True, "datos": {"ok": True}}, {**K, "Origin": ORIGEN})[1].get("ok"), "resultado")
    st, d, _ = pedir("GET", "/api/result/" + tid, cab=K)
    ok(st == 200 and d.get("estado") == "hecha", "result hecha → 200")
    st, d, _ = pedir("POST", "/api/stop", {}, K)
    tid2 = d.get("task_id", "")
    ok(st == 202 and pedir("GET", "/api/status/" + tid2, cab=K)[1].get("accion") == "frenar", "/api/stop = frenar")
    time.sleep(2.6)
    ok(pedir("GET", "/api/status/" + tid2, cab=K)[1].get("estado") == "vencida", "tarea que nadie toma → vencida")
    ok(pedir("POST", "/api/nada", {}, K)[0] == 404, "acción desconocida → 404")
    ok(pedir("GET", "/api/status/noexiste", cab=K)[0] == 404, "tarea desconocida → 404")
    # la foto del estado (como la manda la extensión), también con cuerpo «chunked»
    foto = {"version": "0.3.0", "lista": {"origen": "pegado", "corrida": "2026-10-26_1400", "items": 1},
            "run": {"estado": "espera", "msg": "Poné la imagen", "mano": True}, "cfg": {"aLaVez": 3},
            "necesita_mano": "Poné la imagen", "opciones": {"items": [{"id": "bf-01-x", "etiqueta": "B01", "n": 3}]}, "log": ["14:00:00 Empieza"],
            "items": [{"id": "bf-01-x", "etiqueta": "B01", "estado": "hecho", "variantes": ["a__v1.mp4", "a__v2.mp4", "a__v3.mp4"],
                       "horas": {"inicio": "2026-10-26 14:00:00", "envio_imagen": "2026-10-26 14:00:05", "imagenes_listas": "2026-10-26 14:01:10",
                                 "elegida": "2026-10-26 14:01:30", "envio_video": "2026-10-26 14:01:40", "videos_listos": "2026-10-26 14:07:10",
                                 "bajado": "2026-10-26 14:07:40", "fin": "2026-10-26 14:07:40"}}]}
    c = http.client.HTTPConnection("127.0.0.1", PUERTO, timeout=5)
    c.request("POST", "/api/estado", body=iter([json.dumps({"estado": foto}).encode()]),
              headers={**K, "Origin": ORIGEN, "Content-Type": "application/json", "Transfer-Encoding": "chunked"}, encode_chunked=True)
    r = c.getresponse()
    r.read()
    c.close()
    ok(r.status == 200, "POST estado con cuerpo chunked")
    st, d, _ = pedir("GET", "/api/estado", cab=K)
    ok(st == 200 and d.get("necesita_mano") == "Poné la imagen" and d.get("puente", {}).get("foto_hace_s") is not None, "GET estado = la foto + puente")
    # CLI
    r = cli("estado")
    ok("NECESITA LA MANO" in r.stdout and "B01" in r.stdout and "elegir" in r.stdout, "CLI estado: " + r.stdout[-300:] + r.stderr[-200:])
    r = cli("tiempos")
    ok("2.56 min por clip" in r.stdout and "5.5" in r.stdout, "CLI tiempos (vivo): " + r.stdout[-400:] + r.stderr[-200:])
    man = Path(CASA, "_cola-flow-20261026-1400.json")
    man.write_text(json.dumps({"corrida": "2026-10-26_1400", "items": foto["items"]}), encoding="utf-8")
    r = cli("tiempos", str(man))
    ok("2.56 min por clip" in r.stdout, "CLI tiempos (manifiesto): " + r.stdout[-300:] + r.stderr[-200:])
    r = cli("pausa", "--esperar", "1")
    ok(r.returncode == 3 and "sigue" in r.stdout, "CLI sin extensión: avisa y no se cuelga (código 3): " + r.stdout[-200:] + r.stderr[-200:])
    r = cli("apagar")
    ok("apagado" in r.stdout.lower(), "CLI apagar: " + r.stdout)
    try:
        srv.wait(8)
    except subprocess.TimeoutExpired:
        pass
    ok(srv.poll() is not None, "el servidor no se apagó")
    r = cli("estado")
    ok("apagado" in (r.stdout + r.stderr).lower(), "CLI con el puente apagado: " + (r.stdout + r.stderr)[-200:])
finally:
    if srv.poll() is None:
        srv.kill()
    shutil.rmtree(CASA, ignore_errors=True)

print("VEREDICTO puente", "FALLA\n  - " + "\n  - ".join(fallas) if fallas else "OK (%d chequeos)" % chequeos[0])
sys.exit(1 if fallas else 0)
