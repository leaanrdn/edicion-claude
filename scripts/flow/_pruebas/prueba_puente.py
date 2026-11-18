"""prueba_puente.py — prueba el puente (scripts/flow/puente_flow.py) en 127.0.0.1, SIN Chrome ni Flow.

Levanta el servidor en un puerto de prueba (8798) con una casa temporal y verifica: guardias (clave, Host contra
DNS rebinding, Origin ajeno), emparejado sólo para la v2, CORS/preflight, tareas G-Labs (202 → pendientes →
resultado → status/result), /api/stop, vencimiento, cuerpo «chunked», la foto del estado, la CLI (estado, tiempos
en vivo y de un manifiesto, «sigue» sin colgarse), los frenos que levanta SÓLO Leandro (26-10: `estado` pone ARRIBA
freno de cuenta / pausa sólo-panel / dudosos / rechazados; `empezar`/`seguir` → 409 con freno o sólo-panel;
`alternar` de un dudoso o de un RECHAZADO por Flow → 409, `reintentar` con ids rechazados → 409; pausa y frenar siguen) y el apagado. La prueba de punta a punta con la extensión es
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
PUERTO = int(os.environ.get("COLA_FLOW_PRUEBA_PUERTO", "8798"))  # copias corriendo a la vez: otro puerto por copia
CASA = tempfile.mkdtemp(prefix="colaflow-puente-")
DL = Path(tempfile.mkdtemp(prefix="colaflow-dl-"))   # (27-10 v2h) un «Downloads» falso para /api/archivo y `subir`
ENV = {**os.environ, "COLA_FLOW_PUERTO": str(PUERTO), "COLA_FLOW_HOME": CASA, "COLA_FLOW_VENCE_S": "2", "COLA_FLOW_DOWNLOADS": str(DL)}
# (0.7.2.18, 13-11) el aviso sonoro, FALSO: copia lo que el puente dejó escrito (alerta.txt) al sonar → prueba que primero escribe
SONIDOS = Path(CASA, "sonidos.log")
ENV["COLA_FLOW_SONAR"] = json.dumps([sys.executable, "-P", "-c", "import sys; open(sys.argv[2], 'a', encoding='utf-8').write("
                                     "open(sys.argv[1], encoding='utf-8').read() + chr(10))", str(Path(CASA, "alerta.txt")), str(SONIDOS)])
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
    # (0.7.1 ronda 2, §12.8) la «extensión» de esta prueba manda su id de instancia (como la 0.7.1); la que no lo manda, 409
    IID = {"X-Cola-Instancia": "cccccccc-0000-4000-8000-00000000000c"}
    K = {"X-API-Key": clave, **IID}
    ok(len(clave) >= 30, "clave corta")
    # guardias
    ok(pedir("GET", "/api/estado")[0] == 401, "sin clave → 401")
    ok(pedir("GET", "/api/estado", cab={"X-API-Key": "mala"})[0] == 401, "clave mala → 401")
    ok(pedir("GET", "/api/health", cab={"Host": f"evil.example:{PUERTO}"})[0] == 403, "Host ajeno → 403 (DNS rebinding)")
    ok(pedir("GET", "/api/estado", cab={**K, "Origin": "https://evil.example"})[0] == 403, "Origin ajeno con clave → 403")
    ok(pedir("POST", "/api/emparejar", {"extension": EXT_ID})[0] == 403, "emparejar sin Origin (terminal) → 403")
    ok(pedir("POST", "/api/emparejar", {}, {"Origin": "chrome-extension://" + "b" * 32})[0] == 403, "emparejar otra extensión → 403")
    st, d, h = pedir("POST", "/api/emparejar", {"extension": EXT_ID}, {"Origin": ORIGEN})   # sin id = anterior a la 0.7.1
    ok(st == 409 and d.get("sin_id") is True and "actualizá la extensión a 0.7.1" in str(d.get("error")) and "clave" not in d,
       f"emparejar SIN id de instancia → 409 «actualizá la extensión a 0.7.1» sin clave ({st} {d})")
    st, d, h = pedir("GET", "/api/pendientes", cab={"X-API-Key": clave, "Origin": ORIGEN})
    ok(st == 409 and d.get("sin_id") is True and "tareas" not in d, f"pendientes SIN id (con la clave) → 409 sin tareas ({st} {d})")
    st, d, h = pedir("POST", "/api/emparejar", {"extension": EXT_ID}, {"Origin": ORIGEN, **IID})
    ok(st == 200 and d.get("clave") == clave and h.get("Access-Control-Allow-Origin") == ORIGEN, "emparejar la v2 → clave + CORS")
    st, _, h = pedir("OPTIONS", "/api/pendientes", cab={"Origin": ORIGEN, "Access-Control-Request-Method": "GET"})
    ok(st == 204 and "X-API-Key" in h.get("Access-Control-Allow-Headers", ""), "preflight de la v2 → 204")
    ok(pedir("OPTIONS", "/api/pendientes", cab={"Origin": "https://evil.example"})[0] == 403, "preflight ajeno → 403")
    # (0.6.1 G3) puente recién prendido, SIN foto todavía: lo que escribe o manda → 409 «sin_foto» (la 0.4.0 corre lo pendiente
    # ANTES de mandar su foto: un `empezar` así arrancaba con la vieja); pausa / frenar sí pasan (abajo: la tarea G-Labs es una pausa)
    for acc, cuerpo in (("empezar", {}), ("seguir", {}), ("cargar_cola", {"tanda": "H29"}), ("cargar_broll", {"texto": "x"}),
                        ("cargar_ugc", {"texto": "x"}), ("ajustes", {"a_la_vez": 2}), ("ajustes", {"bajar_videos": True}),
                        ("alternar", {"item": "bf-01-x"}), ("reintentar", {"items": ["bf-01-x"]}),
                        ("elegir", {"item": "bf-01-x", "n": 2, "de_leandro": True}), ("recargar", {}),
                        ("claude_elige", {"si": True})):   # 0.7.2.16: escribe el storage de la extensión
        st, d, _ = pedir("POST", "/api/" + acc, cuerpo, K)
        ok(st == 409 and d.get("sin_foto") is True and "foto" in d.get("error", ""), f"G3: {acc} {cuerpo} SIN foto (puente recién prendido) → 409 sin_foto: {st} {d}")
    ok(not pedir("GET", "/api/pendientes", cab={**K, "Origin": ORIGEN})[1].get("tareas"), "G3: sin foto no quedó nada encargado")
    r = subprocess.run([sys.executable, "-I", "-X", "utf8", str(PUENTE), "empezar", "--esperar", "0"], env={**ENV, "COLA_FLOW_ESPERA_FOTO_S": "2"},
                       capture_output=True, text=True, encoding="utf-8", timeout=60, **kwargs_sin_ventana())
    ok(r.returncode == 1 and "la espero" in r.stdout and "✗ empezar" in r.stdout and "foto" in r.stdout,
       "G3: CLI empezar sin foto: espera y, si no llega, ✗ código 1: " + r.stdout[-300:] + r.stderr[-200:])
    # tareas (G-Labs)
    st, d, _ = pedir("POST", "/api/pausa", {}, K)
    ok(st == 202 and d.get("task_id"), "POST pausa (sin foto: frenar siempre pasa) → 202 task_id")
    tid = d.get("task_id", "")
    ok(pedir("GET", "/api/result/" + tid, cab=K)[0] == 202, "result en cola → 202")
    st, d, _ = pedir("GET", "/api/pendientes", cab={**K, "Origin": ORIGEN})
    ok(st == 200 and [t["task_id"] for t in d.get("tareas", [])] == [tid] and d["tareas"][0]["accion"] == "pausa", "pendientes → la tarea")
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
    # (0.6.1 fusión T2B-4) la foto lleva la versión DEL DISCO: con otra, Empezar/Seguir del puente pide `recargar` antes (se prueba abajo)
    foto = {"version": manif["version"], "lista": {"origen": "pegado", "corrida": "2026-10-26_1400", "items": 1},
            "run": {"estado": "espera", "msg": "Poné la imagen", "mano": True}, "cfg": {"aLaVez": 3},
            "necesita_mano": "Poné la imagen", "opciones": {"items": [{"id": "bf-01-x", "etiqueta": "B01", "n": 3}]}, "log": ["14:00:00 Empieza"],
            "items": [{"id": "bf-01-x", "etiqueta": "B01", "estado": "hecho", "variantes": ["a__v1.mp4", "a__v2.mp4", "a__v3.mp4"],
                       "horas": {"inicio": "2026-10-26 14:00:00", "envio_imagen": "2026-10-26 14:00:05", "imagenes_listas": "2026-10-26 14:01:10",
                                 "elegida": "2026-10-26 14:01:30", "envio_video": "2026-10-26 14:01:40", "videos_listos": "2026-10-26 14:07:10",
                                 "bajado": "2026-10-26 14:07:40", "fin": "2026-10-26 14:07:40"}}]}
    # (0.6.1 G3) la CLI con el puente recién prendido: espera la 1.ª foto (la que sigue, con la versión del disco) y reintenta → pasa
    espera = subprocess.Popen([sys.executable, "-I", "-X", "utf8", str(PUENTE), "ajustes", "--a-la-vez", "2", "--esperar", "0"],
                              env={**ENV, "COLA_FLOW_ESPERA_FOTO_S": "30"}, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                              encoding="utf-8", **kwargs_sin_ventana())
    time.sleep(2.5)
    ok(not [t for t in pedir("GET", "/api/pendientes", cab={**K, "Origin": ORIGEN})[1].get("tareas", []) if t.get("accion") == "ajustes"],
       "G3: la CLI no encargó nada antes de la foto")
    c = http.client.HTTPConnection("127.0.0.1", PUERTO, timeout=5)
    c.request("POST", "/api/estado", body=iter([json.dumps({"estado": foto}).encode()]),
              headers={**K, "Origin": ORIGEN, "Content-Type": "application/json", "Transfer-Encoding": "chunked"}, encode_chunked=True)
    r = c.getresponse()
    r.read()
    c.close()
    ok(r.status == 200, "POST estado con cuerpo chunked")
    try:
        so, se = espera.communicate(timeout=40)
    except subprocess.TimeoutExpired:
        espera.kill()
        so, se = espera.communicate()
    ok(espera.returncode == 0 and "la espero" in so and "en cola" in so, f"G3: CLI ajustes sin foto → espera la foto y encarga (código {espera.returncode}): " + so[-300:] + se[-200:])
    st, d, _ = pedir("GET", "/api/estado", cab=K)
    ok(st == 200 and d.get("necesita_mano") == "Poné la imagen" and d.get("puente", {}).get("foto_hace_s") is not None, "GET estado = la foto + puente")
    # (0.7.2.18, 13-11) aviso sonoro: con necesita_mano el puente escribe QUÉ hacer (alerta) y DESPUÉS suena; la misma foto no vuelve a sonar
    for _ in range(40):
        if SONIDOS.exists():
            break
        time.sleep(0.1)
    son = SONIDOS.read_text(encoding="utf-8") if SONIDOS.exists() else ""
    ok("Poné la imagen" in son, "aviso: suena DESPUÉS de escribir qué hacer (el sonar falso leyó alerta.txt): " + repr(son[-200:]))
    ok((d.get("alerta") or {}).get("que_hacer") == "Poné la imagen", "aviso: GET estado trae la alerta (qué hacer): " + repr(d.get("alerta")))
    pedir("POST", "/api/estado", {"estado": foto}, {**K, "Origin": ORIGEN})
    time.sleep(1.0)
    ok((SONIDOS.read_text(encoding="utf-8") if SONIDOS.exists() else "").count("Poné la imagen") == 1, "aviso: la misma foto no vuelve a sonar")
    # CLI
    r = cli("estado")
    ok("NECESITA LA MANO" in r.stdout and "B01" in r.stdout and "Claude elige: no" in r.stdout and "→ elige Leandro" in r.stdout,
       "CLI estado (botón apagado: elige Leandro): " + r.stdout[-300:] + r.stderr[-200:])
    r = cli("tiempos")
    ok("2.56 min por clip" in r.stdout and "5.5" in r.stdout, "CLI tiempos (vivo): " + r.stdout[-400:] + r.stderr[-200:])
    man = Path(CASA, "_cola-flow-20261026-1400.json")
    man.write_text(json.dumps({"corrida": "2026-10-26_1400", "items": foto["items"]}), encoding="utf-8")
    r = cli("tiempos", str(man))
    ok("2.56 min por clip" in r.stdout, "CLI tiempos (manifiesto): " + r.stdout[-300:] + r.stderr[-200:])
    r = cli("pausa", "--esperar", "1")
    ok(r.returncode == 3 and "sigue" in r.stdout, "CLI sin extensión: avisa y no se cuelga (código 3): " + r.stdout[-200:] + r.stderr[-200:])

    # (26-10) frenos que levanta SÓLO Leandro desde el panel
    def poner(f):
        return pedir("POST", "/api/estado", {"estado": f}, {**K, "Origin": ORIGEN})[0]

    hace5 = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time() - 300))
    h_env = {"envio_imagen": hace5, "envio_video": hace5}
    dud = {"id": "bf-02-y", "etiqueta": "B02", "tipo": "video_broll", "estado": "dudoso", "fase": "vid_enviada", "elegida": {"titulo": "x"},
           "error": "su envío salió y no se vio llegar", "horas": h_env, "rechazo": False,
           "dudoso": {"tipo": "video", "desde": hace5, "motivo": "su envío salió y no se vio llegar", "avisado": None}}
    rech = {"id": "bf-03-z", "etiqueta": "B03", "tipo": "video_broll", "estado": "error", "fase": "img_rechazada", "rechazo": True,
            "error": "Flow lo rechazó: «infringe nuestras políticas»", "horas": {"envio_imagen": hace5}, "dudoso": None}
    texto_flow = "Detectamos actividad inusual en tu cuenta. Vuelve a intentarlo más tarde."
    freno = {**foto, "run": {"estado": "frenado", "msg": "FRENO DE CUENTA: Flow dice «actividad inusual»"}, "necesita_mano": None, "opciones": None,
             "freno_cuenta": {"motivo": "Flow dice «actividad inusual»", "texto": texto_flow, "t": hace5, "item": "bf-02-y"}, "solo_panel": None,
             "items": [{**foto["items"][0], "rechazo": False, "dudoso": None}, dud, rech]}
    ok(poner(freno) == 200, "foto con freno de cuenta")
    for _ in range(40):
        if SONIDOS.exists() and "Seguir en el panel" in SONIDOS.read_text(encoding="utf-8"):
            break
        time.sleep(0.1)
    ok("Seguir en el panel" in (SONIDOS.read_text(encoding="utf-8") if SONIDOS.exists() else ""),
       "aviso: el freno de cuenta también suena, con qué hacer (sin causas): " + repr(SONIDOS.read_text(encoding="utf-8")[-200:] if SONIDOS.exists() else ""))
    r = cli("estado")
    ln = r.stdout.splitlines()
    ok(ln and ln[0].startswith("⛔ FRENO DE CUENTA") and hace5[11:19] in ln[0] and "hace 5 min" in ln[0],
       "estado: FRENO DE CUENTA arriba de todo, con hora: " + r.stdout[:300] + r.stderr[-200:])
    ok(f"«{texto_flow}»" in r.stdout and "SÓLO Leandro, desde el panel" in r.stdout, "estado: texto EXACTO de Flow + «SÓLO Leandro, desde el panel»: " + r.stdout[:400])
    i_dud = next((i for i, l in enumerate(ln) if l.startswith("❓ DUDOSOS (1)")), -1)
    ok(i_dud > 0 and "B02" in ln[i_dud + 1] and " video " in ln[i_dud + 1] and "hace 5 min" in ln[i_dud + 1] and "nunca por tiempo" in ln[i_dud],
       "estado: DUDOSOS con id, tipo y minutos: " + r.stdout[:600])
    i_rech = next((i for i, l in enumerate(ln) if l.startswith("✗ RECHAZADOS por Flow (1)")), -1)
    ok(i_rech > i_dud and "B03" in ln[i_rech + 1] and "infringe" in ln[i_rech + 1], "estado: RECHAZADOS: " + r.stdout[:700])
    ok("Reintentar o saltear: SÓLO Leandro" in ln[i_rech], "estado: los RECHAZADOS dicen que reintentar es sólo de Leandro: " + ln[i_rech])
    i_pu = next((i for i, l in enumerate(ln) if l.startswith("Puente ✓")), -1)
    ok(i_pu > i_rech and any(l.startswith("Estado: frenado") for l in ln), "estado: el resto del formato sigue igual, debajo de los avisos")
    st, d, _ = pedir("POST", "/api/seguir", {}, K)
    ok(st == 409 and "FRENO DE CUENTA" in d.get("error", "") and texto_flow[:30] in d.get("error", "") and "panel" in d.get("error", ""),
       f"seguir con freno de cuenta → 409: {st} {d}")
    ok(pedir("POST", "/api/empezar", {}, K)[0] == 409, "empezar con freno de cuenta → 409")
    r = cli("seguir", "--esperar", "0")
    ok(r.returncode == 1 and "✗ seguir" in r.stdout and "FRENO DE CUENTA" in r.stdout, "CLI seguir con freno → ✗ y código 1: " + r.stdout[-300:] + r.stderr[-200:])
    ok(pedir("POST", "/api/pausa", {}, K)[0] == 202 and pedir("POST", "/api/frenar", {}, K)[0] == 202, "pausa y frenar siguen andando con freno")
    st, d, _ = pedir("POST", "/api/alternar", {"item": "bf-02-y"}, K)
    ok(st == 409 and "DUDOSO" in d.get("error", "") and "FRENO DE CUENTA" in d.get("error", "") and "panel" in d.get("error", ""),
       f"alternar de un dudoso CON freno de cuenta → 409 (sólo Leandro, panel): {st} {d}")
    # (27-10 v2m) reintentar de un dudoso con freno de cuenta → 409; un id sano en el mismo pedido no lo salva
    st, d, _ = pedir("POST", "/api/reintentar", {"items": ["bf-02-y"]}, K)
    ok(st == 409 and "DUDOSO" in d.get("error", "") and "FRENO DE CUENTA" in d.get("error", ""), f"reintentar de un dudoso con freno de cuenta → 409: {st} {d}")
    st, d, _ = pedir("POST", "/api/reintentar", {"items": ["bf-01-x", "bf-02-y"]}, K)
    ok(st == 409 and "bf-02-y" in d.get("error", "") and "bf-01-x" not in d.get("error", ""), f"reintentar sano + dudoso con freno → 409 por el dudoso: {st} {d}")
    r = cli("alternar", "bf-02-y", "--esperar", "0")
    ok(r.returncode == 1 and "✗ alternar" in r.stdout and "FRENO DE CUENTA" in r.stdout, "CLI alternar de un dudoso con freno → ✗ y código 1: " + r.stdout[-300:] + r.stderr[-200:])
    ok(pedir("POST", "/api/alternar", {"item": "bf-01-x"}, K)[0] == 202, "alternar de un ítem que no es dudoso → 202")
    # (26-10 H6) un clip RECHAZADO por Flow (bf-03-z): alternar y reintentar con ids → 409 (lo reintenta/saltea Leandro en el panel);
    # un id sano y --fallados pasan (con --fallados la extensión deja afuera a los rechazados y los devuelve en `no`)
    st, d, _ = pedir("POST", "/api/alternar", {"item": "bf-03-z"}, K)
    ok(st == 409 and "RECHAZ" in d.get("error", "") and "panel" in d.get("error", ""), f"alternar de un rechazado → 409 (lo reintenta Leandro en el panel): {st} {d}")
    st, d, _ = pedir("POST", "/api/reintentar", {"items": ["bf-03-z"]}, K)
    ok(st == 409 and "RECHAZ" in d.get("error", "") and "bf-03-z" in d.get("error", ""), f"reintentar de un id rechazado → 409: {st} {d}")
    st, d, _ = pedir("POST", "/api/reintentar", {"items": ["bf-01-x", "bf-03-z"]}, K)
    ok(st == 409 and "bf-03-z" in d.get("error", "") and "bf-01-x" not in d.get("error", ""), f"reintentar sano + rechazado → 409 por el rechazado: {st} {d}")
    ok(pedir("POST", "/api/reintentar", {"items": ["bf-01-x"]}, K)[0] == 202, "reintentar de un id sano → 202")
    ok(pedir("POST", "/api/reintentar", {"fallados": True, "todo": False}, K)[0] == 202, "reintentar --fallados → 202 (la extensión filtra los rechazados)")
    r = cli("reintentar", "bf-03-z", "--esperar", "0")
    ok(r.returncode == 1 and "✗ reintentar" in r.stdout and "RECHAZ" in r.stdout, "CLI reintentar de un rechazado → ✗ y código 1: " + r.stdout[-300:] + r.stderr[-200:])
    r = cli("alternar", "bf-03-z", "--esperar", "0")
    ok(r.returncode == 1 and "✗ alternar" in r.stdout and "RECHAZ" in r.stdout, "CLI alternar de un rechazado → ✗ y código 1: " + r.stdout[-300:] + r.stderr[-200:])
    # pausa sólo-panel (3 rechazos de 5), sin freno de cuenta
    motivo = "3 rechazos de Flow en los últimos 5 envíos (el último: B03 «infringe»): frené lo nuevo; seguí vos desde el panel"
    ok(poner({**freno, "freno_cuenta": None, "solo_panel": motivo, "run": {"estado": "pausa", "msg": motivo, "soloPanel": motivo}}) == 200, "foto sólo-panel")
    r = cli("estado")
    ok(r.stdout.startswith("⏸ PAUSA SÓLO PANEL: 3 rechazos") and "FRENO DE CUENTA" not in r.stdout, "estado: PAUSA SÓLO PANEL arriba: " + r.stdout[:300])
    st, d, _ = pedir("POST", "/api/seguir", {}, K)
    ok(st == 409 and "PAUSA SÓLO PANEL" in d.get("error", ""), f"seguir con pausa sólo-panel → 409: {st} {d}")
    r = cli("seguir", "--esperar", "0")
    ok(r.returncode == 1 and "PAUSA SÓLO PANEL" in r.stdout, "CLI seguir con sólo-panel → código 1: " + r.stdout[-300:])
    # (27-10 v2m) DUDOSO sin freno de cuenta: el puente lo encarga (alternar = saltear; reintentar = la extensión mira Flow)
    ok(pedir("POST", "/api/alternar", {"item": "bf-02-y"}, K)[0] == 202, "alternar de un dudoso SIN freno de cuenta → 202 (saltear)")
    ok(pedir("POST", "/api/reintentar", {"items": ["bf-02-y"]}, K)[0] == 202, "reintentar de un dudoso SIN freno de cuenta → 202 (mira la extensión)")
    st, d, _ = pedir("POST", "/api/reintentar", {"items": ["bf-02-y", "bf-03-z"]}, K)
    ok(st == 409 and "bf-03-z" in d.get("error", "") and "RECHAZ" in d.get("error", ""), f"reintentar dudoso + rechazado → 409 por el rechazado: {st} {d}")
    r = cli("estado")
    ok("`reintentar <id>` = reenviar SÓLO si" in r.stdout and "nunca por tiempo" in r.stdout, "estado: el DUDOSO dice cómo lo resuelve Claude: " + r.stdout[:900])
    # pausa común (2 fallos iguales): se avisa arriba pero el puente puede seguir
    m2 = "2 seguidos fallaron igual («timeout»): ¿cambió Flow? Mirá y tocá Seguir"
    ok(poner({**foto, "run": {"estado": "pausa", "msg": m2}, "necesita_mano": None, "opciones": None, "items": [{**foto["items"][0], "rechazo": False, "dudoso": None}]}) == 200, "foto pausa común")
    r = cli("estado")
    ok(r.stdout.startswith("⏸ PAUSA: 2 seguidos fallaron igual") and pedir("POST", "/api/seguir", {}, K)[0] == 202, "pausa común: arriba y `seguir` aceptado: " + r.stdout[:200])
    # extensión sin los campos nuevos (rechazo/dudoso): se deducen de fase y error
    vieja = {**freno, "freno_cuenta": None, "run": {"estado": "corriendo", "msg": ""},
             "items": [{k: v for k, v in it.items() if k not in ("rechazo", "dudoso")} for it in freno["items"]]}
    ok(poner(vieja) == 200, "foto de una extensión vieja")
    r = cli("estado")
    ok("❓ DUDOSOS (1)" in r.stdout and " video " in r.stdout and "✗ RECHAZADOS por Flow (1)" in r.stdout, "extensión vieja: dudoso y rechazado deducidos: " + r.stdout[:500])
    st, d, _ = pedir("POST", "/api/alternar", {"item": "bf-03-z"}, K)
    ok(st == 409 and "RECHAZ" in d.get("error", ""), f"extensión vieja: alternar del rechazado (deducido por fase/error) → 409: {st} {d}")
    # sin frenos: nada arriba (el formato de siempre) y `seguir` se encarga
    ok(poner(foto) == 200 and pedir("POST", "/api/seguir", {}, K)[0] == 202, "sin frenos → seguir 202")
    r = cli("estado")
    ok(r.stdout.startswith("Puente ✓"), "sin frenos: la 1.ª línea es la de siempre: " + r.stdout[:120])

    # (26-10 v2d) «Claude elige»: APAGADO por defecto; `elegir` del puente → 409; prendido → 202. (0.7.2.16, Leandro 12-11
    # «claude hace todo») lo prende y lo apaga también el PUENTE: POST /api/claude_elige y la CLI `claude-elige si|no` → 202
    st, d, _ = pedir("POST", "/api/elegir", {"item": "bf-01-x", "n": 2}, K)
    ok(st == 409 and "Claude elige: apagado en el panel" in d.get("error", ""), f"elegir con el botón apagado → 409: {st} {d}")
    r = cli("elegir", "bf-01-x", "2", "--esperar", "0")
    ok(r.returncode == 1 and "✗ elegir: Claude elige: apagado en el panel" in r.stdout, "CLI elegir apagado → ✗ y código 1: " + r.stdout[-200:] + r.stderr[-200:])
    st, d, _ = pedir("POST", "/api/claude_elige", {"si": True}, K)
    ok(st == 202 and d.get("task_id"), f"0.7.2.16: el puente prende «Claude elige» → 202: {st} {d}")
    r = cli("claude-elige", "si", "--esperar", "0")
    ok(r.returncode == 0 and "en cola" in r.stdout, "0.7.2.16: CLI claude-elige si → encargado: " + r.stdout[-200:] + r.stderr[-200:])
    ok(poner({**foto, "claude_elige": True}) == 200, "foto con «Claude elige» prendido")
    r = cli("estado")
    ok("Claude elige: sí" in r.stdout and "→ puente_flow.py elegir <id> <n>" in r.stdout, "estado con el botón prendido: " + r.stdout[-300:])
    ok(pedir("POST", "/api/elegir", {"item": "bf-01-x", "n": 2}, K)[0] == 202, "elegir con el botón prendido → 202")
    r = cli("claude-elige", "no", "--esperar", "0")
    ok(r.returncode == 0 and "en cola" in r.stdout, "0.7.2.16: CLI claude-elige no → encargado (el puente también lo apaga): " + r.stdout[-200:] + r.stderr[-200:])
    ok(poner(foto) == 200 and pedir("POST", "/api/elegir", {"item": "bf-01-x", "n": 2}, K)[0] == 409, "apagado de nuevo → elegir 409")
    # (27-10 v2j) `elegir <id> <n> --de-leandro`: la elección de LEANDRO que Claude pasa por el chat → pasa con «Claude elige» apagado
    st, d, _ = pedir("POST", "/api/elegir", {"item": "bf-01-x", "n": 2, "de_leandro": True}, K)
    ok(st == 202, f"elegir --de-leandro con el botón apagado → 202: {st} {d}")
    st, d, _ = pedir("POST", "/api/elegir", {"item": "bf-01-x", "n": 2, "de_leandro": "si"}, K)
    ok(st == 409 and "--de-leandro" in d.get("error", ""), f"de_leandro que no es true → 409 (y el error dice --de-leandro): {st} {d}")
    r = cli("elegir", "bf-01-x", "2", "--esperar", "0")
    ok(r.returncode == 1 and "--de-leandro" in r.stdout, "CLI elegir pelado con el botón apagado → ✗ y menciona --de-leandro: " + r.stdout[-300:] + r.stderr[-200:])
    # (27-10 v2j, Leandro 13:40) la GENERACIÓN la opera Claude: el puente sigue tras una recarga / un corte / un cambio de página /
    # un error nuevo / una pausa por límite; con DESAFÍO o COSTO (freno de cuenta) → 409
    for nombre, run in (("tras recargar", {"estado": "pausa", "msg": "Se recargó la pestaña: tocá Seguir", "cortado": True}),
                        ("cambio de página", {"estado": "frenado", "msg": "Cambió la página (…/edit): frené"}),
                        ("error nuevo", {"estado": "pausa", "msg": "Flow mostró «Mantenimiento» (no lo conozco): mirá Flow y tocá Seguir"}),
                        ("límite que no se fue", {"estado": "pausa", "msg": "Flow sigue con «limite de uso» (las imágenes) hace 50 min (6 intentos): pausa normal"})):
        ok(poner({**foto, "run": run, "freno_cuenta": None, "solo_panel": None}) == 200, "foto " + nombre)
        ok(pedir("POST", "/api/seguir", {}, K)[0] == 202 and pedir("POST", "/api/empezar", {}, K)[0] == 202, f"seguir/empezar {nombre} → 202")
    for nombre, fc in (("desafío", {"motivo": "desafío de Google (reCAPTCHA) a la vista", "texto": "reCAPTCHA", "t": hace5}),
                       ("costo", {"motivo": "esta generación cuesta 20 puntos", "texto": "20 puntos", "t": hace5})):
        ok(poner({**freno, "freno_cuenta": fc}) == 200, "foto freno por " + nombre)
        st, d, _ = pedir("POST", "/api/seguir", {}, K)
        ok(st == 409 and "Leandro" in d.get("error", "") and fc["texto"] in d.get("error", ""), f"seguir con {nombre} → 409 (sólo Leandro): {st} {d}")
        ok(pedir("POST", "/api/empezar", {}, K)[0] == 409, f"empezar con {nombre} → 409")
    # (0.7.2 T5, BRIEF §2.5) los CUPOS de Flow en `estado`: «N/tope en curso · X espera un cupo», no es freno ni pausa. El LIM de
    # 0.7.1 (run.limite: espera por reloj, prueba) ya no existe: una foto vieja con run.limite no dice nada
    cu = {"cuenta": "leannnroldan", "tipo": "imagen", "ya": 3, "tope": 3, "item": "bf-05-w", "etiqueta": "B05"}
    ok(poner({**foto, "run": {"estado": "corriendo", "msg": "cupos: 3/3 imágenes en curso …", "cupos": cu}}) == 200, "foto con cupos de imágenes")
    r = cli("estado")
    ok("▦ CUPOS DE FLOW en leannnroldan: 3/3 imágenes en curso (el tope que aceptó Flow) · B05 espera un cupo" in r.stdout
       and "No es freno ni pausa" in r.stdout and "LÍMITE DE FLOW" not in r.stdout,
       "estado: los cupos de imágenes (no es freno, sin «LÍMITE DE FLOW»): " + r.stdout[:700])
    ok(poner({**foto, "run": {"estado": "corriendo", "msg": "cupos …", "cupos": {**cu, "tipo": "total", "ya": 4, "tope": 4}}}) == 200, "foto con cupos totales")
    r = cli("estado")
    ok("4/4 generaciones (imágenes y videos) en curso" in r.stdout, "estado: el tope total: " + r.stdout[:600])
    li_img = {"tipo": "imagen", "s": "has alcanzado tu limite", "texto": "Has alcanzado tu límite de uso. Inténtalo de nuevo más tarde.",
              "desde": "2026-10-27 13:46:10", "k": 3, "hasta": "2026-10-27 13:58:00", "item": "bf-04-w", "msg": "⏳ …"}
    ok(poner({**foto, "run": {"estado": "corriendo", "msg": "", "limite": {**li_img, "tipos": {"imagen": li_img}}}}) == 200, "foto vieja con run.limite (0.7.1)")
    r = cli("estado")
    ok("LÍMITE DE FLOW" not in r.stdout and "UN envío de prueba" not in r.stdout and "CUPOS" not in r.stdout, "estado: el run.limite viejo ya no se muestra: " + r.stdout[:600])
    ok(pedir("POST", "/api/seguir", {}, K)[0] == 202, "seguir con cupos → 202 (no es freno)")
    ok(poner(foto) == 200, "foto sin frenos otra vez")

    # (27-10 v2h) /api/archivo: la imagen que la extensión sube a Flow. Lista blanca Downloads/AVATARS/ + Downloads/<tanda
    # de la cola cargada>/; sólo imágenes ≤ 15 MB; `..`, enlaces y junctions no salen de la lista; siempre con clave
    PNG = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==")
    (DL / "AVATARS").mkdir()
    (DL / "AVATARS" / "productoMentra.png").write_bytes(PNG)
    (DL / "AVATARS" / "nota.txt").write_text("no soy imagen", encoding="utf-8")
    (DL / "AVATARS" / "grande.png").write_bytes(b"\x89PNG" + b"\0" * (15 * 1000 * 1000 + 10))
    (DL / "secreto.png").write_bytes(PNG)
    (DL / "H29" / "ad2").mkdir(parents=True)
    (DL / "H29" / "ad2" / "foto.png").write_bytes(PNG + b"tanda")
    (DL / "fuera").mkdir()
    (DL / "fuera" / "x.png").write_bytes(PNG)
    junction = DL / "AVATARS" / "enlace"
    try:
        import _winapi
        _winapi.CreateJunction(str(DL / "fuera"), str(junction))
    except Exception:
        junction = None
    KO = {**K, "Origin": ORIGEN}

    def archivo(ruta, cab=None):
        return pedir("POST", "/api/archivo", {"ruta": ruta}, KO if cab is None else cab)

    quieta = {**foto, "run": {"estado": "inactivo", "msg": ""}, "necesita_mano": None, "opciones": None, "freno_cuenta": None,
              "solo_panel": None, "ocupado": [], "items": [{**foto["items"][0], "rechazo": False, "dudoso": None}]}
    ok(poner(quieta) == 200, "foto quieta (lista pegada, sin nada en vuelo)")
    ok(archivo("AVATARS/productoMentra.png", {"Origin": ORIGEN})[0] == 401, "/api/archivo sin clave → 401")
    st, d, _ = archivo("AVATARS/productoMentra.png")
    ok(st == 200 and d.get("nombre") == "productoMentra.png" and d.get("mime") == "image/png" and d.get("bytes") == len(PNG)
       and base64.b64decode(d.get("b64") or "") == PNG, f"/api/archivo de AVATARS → 200 con los bytes exactos: {st} {str(d)[:200]}")
    ok(archivo(str(DL / "AVATARS" / "productoMentra.png"))[0] == 200, "/api/archivo con ruta absoluta dentro → 200")
    ok(archivo("secreto.png")[0] == 403, "/api/archivo fuera de la lista → 403")
    ok(archivo("AVATARS/../secreto.png")[0] == 403, "/api/archivo con «..» → 403")
    ok(archivo("AVATARS\\..\\secreto.png")[0] == 403, "/api/archivo con «..» y barras de Windows → 403")
    ok(archivo(str(DL / "secreto.png"))[0] == 403, "/api/archivo absoluta fuera → 403")
    ok(archivo("C:/Windows/win.ini")[0] == 403, "/api/archivo de Windows → 403")
    ok(archivo("AVATARS/nota.txt")[0] == 415, "/api/archivo de algo que no es imagen → 415")
    ok(archivo("AVATARS/grande.png")[0] == 413, "/api/archivo de más de 15 MB → 413")
    ok(archivo("AVATARS/no-existe.png")[0] == 404, "/api/archivo que no existe → 404")
    ok(archivo("")[0] == 400, "/api/archivo sin ruta → 400")
    if junction:
        ok(archivo("AVATARS/enlace/x.png")[0] == 403, "/api/archivo por una junction que sale de la lista → 403")
    ok(archivo("H29/ad2/foto.png")[0] == 403, "/api/archivo de la tanda SIN cola cargada → 403")
    ok(poner({**quieta, "lista": {"origen": "cola", "tanda": "H29", "corrida": "x", "items": 1}}) == 200, "foto con la cola de H29")
    st, d, _ = archivo("H29/ad2/foto.png")
    ok(st == 200 and base64.b64decode(d.get("b64") or "") == PNG + b"tanda", f"/api/archivo de la tanda con su cola → 200: {st}")
    ok(archivo("H30/ad2/foto.png")[0] == 403, "/api/archivo de OTRA tanda → 403")
    ok(poner({**quieta, "lista": {"origen": "cola", "tanda": "../fuera", "items": 1}}) == 200
       and archivo("fuera/x.png")[0] == 403, "una «tanda» con barras/puntos no abre nada → 403")

    # 409 de `recargar` / `subir`: con algo en vuelo o con freno de cuenta; quieta → 202
    ok(poner(quieta) == 200, "foto quieta de nuevo")
    ok(pedir("POST", "/api/recargar", {}, K)[0] == 202, "recargar quieta → 202")
    ok(pedir("POST", "/api/subir", {"ruta": "AVATARS/productoMentra.png"}, K)[0] == 202, "subir quieta → 202")
    st, d, _ = pedir("POST", "/api/subir", {"ruta": "secreto.png"}, K)
    ok(st == 409 and "lista blanca" in d.get("error", ""), f"subir fuera de la lista → 409: {st} {d}")
    corriendo = {**quieta, "run": {"estado": "corriendo", "msg": ""}, "ocupado": ["la corrida está corriendo (pausala y esperá a que termine lo que genera)"]}
    ok(poner(corriendo) == 200, "foto corriendo")
    for acc, cuerpo in (("recargar", {}), ("subir", {"ruta": "AVATARS/productoMentra.png"})):
        st, d, _ = pedir("POST", "/api/" + acc, cuerpo, K)
        ok(st == 409 and "en vuelo" in d.get("error", "") and "corriendo" in d.get("error", ""), f"{acc} corriendo → 409: {st} {d}")
    ok(poner({**quieta, "run": {"estado": "corriendo", "msg": ""}}) == 200
       and pedir("POST", "/api/recargar", {}, K)[0] == 409, "recargar corriendo con una extensión sin «ocupado» → 409 igual")
    ok(poner({**quieta, "run": {"estado": "pausa", "msg": ""}, "ocupado": ["bf-01-x: está generando"]}) == 200
       and pedir("POST", "/api/recargar", {}, K)[0] == 409, "recargar en pausa con un envío generándose → 409")
    ok(poner({**freno, "ocupado": []}) == 200, "foto con freno de cuenta (ocupado vacío)")
    for acc, cuerpo in (("recargar", {}), ("subir", {"ruta": "AVATARS/productoMentra.png"})):
        st, d, _ = pedir("POST", "/api/" + acc, cuerpo, K)
        ok(st == 409 and "FRENO DE CUENTA" in d.get("error", "") and "panel" in d.get("error", ""), f"{acc} con freno de cuenta → 409: {st} {d}")
    r = cli("recargar", "--sin-chequeo", "--esperar", "1")
    ok(r.returncode == 1 and "✗ recargar" in r.stdout and "FRENO DE CUENTA" in r.stdout, "CLI recargar con freno → ✗ y código 1: " + r.stdout[-300:] + r.stderr[-200:])
    ok(poner(quieta) == 200, "foto quieta otra vez")
    r = cli("subir", str(DL / "secreto.png"), "--esperar", "0")
    ok(r.returncode == 1 and "lista blanca" in r.stdout, "CLI subir de un archivo fuera de la lista → código 1: " + r.stdout[-300:] + r.stderr[-200:])
    r = cli("subir", str(DL / "AVATARS" / "nota.txt"), "--esperar", "0")
    ok(r.returncode == 1 and "sólo imágenes" in r.stdout, "CLI subir de algo que no es imagen → código 1: " + r.stdout[-300:] + r.stderr[-200:])
    # 0.6.1 (v2q): `ajustes --bajar-videos` con la corrida viva → 409 (lo cambia sólo Leandro, en el panel); quieta → 202
    ok(poner(corriendo) == 200, "foto corriendo (bajar videos)")
    st, d, _ = pedir("POST", "/api/ajustes", {"bajar_videos": True}, K)
    ok(st == 409 and "panel" in d.get("error", "") and "bajar_videos" in d.get("error", ""), f"ajustes bajar_videos corriendo → 409: {st} {d}")
    r = cli("ajustes", "--bajar-videos", "si", "--esperar", "2")
    ok(r.returncode == 1 and "✗ ajustes" in r.stdout and "panel" in r.stdout, "CLI ajustes --bajar-videos si corriendo → ✗: " + r.stdout[-300:] + r.stderr[-200:])
    ok(poner({**quieta, "run": {"estado": "pausa", "msg": ""}}) == 200
       and pedir("POST", "/api/ajustes", {"bajar_videos": False}, K)[0] == 409, "ajustes bajar_videos en pausa → 409")
    ok(poner(quieta) == 200 and pedir("POST", "/api/ajustes", {"bajar_videos": True}, K)[0] == 202, "ajustes bajar_videos quieta → 202")
    # `estado`: un ítem LISTO EN FLOW (sin bajar) dice «en Flow · N videos (los bajás vos)», no «bajado HH:MM»
    it0 = foto["items"][0]
    ef = {**quieta, "lista": {"origen": "pegado", "corrida": "2026-10-27_1600", "items": 1}, "cfg": {"aLaVez": 3, "bajarVideos": False},
          "items": [{**it0, "estado": "hecho", "variantes": [], "horas": {**(it0.get("horas") or {}), "bajado": None},
                     "en_flow": {"n": 3, "tarjetas": ["m:a1", "m:b2", "m:c3"], "favorito": None, "t": hace5}}]}
    ok(poner(ef) == 200, "foto con un ítem listo en Flow")
    r = cli("estado")
    ok("en Flow · 3 videos (los bajás vos)" in r.stdout and "bajar videos: no" in r.stdout
       and not any(ln.startswith("  ") and it0["id"][:34] in ln and "bajado" in ln for ln in r.stdout.splitlines()),
       "CLI estado: «en Flow» en vez de «bajado»: " + r.stdout[-500:] + r.stderr[-200:])
    ok(poner(quieta) == 200, "foto quieta (tras bajar videos)")
    time.sleep(2.6)   # las tareas de arriba vencen (nadie las tomó)

    # la CLI `subir` contra una extensión falsa: encarga {ruta relativa a Downloads, nombre}; el resultado vuelve
    hilo = subprocess.Popen([sys.executable, "-I", "-X", "utf8", str(PUENTE), "subir", str(DL / "AVATARS" / "productoMentra.png"), "--esperar", "20"],
                            env=ENV, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", **kwargs_sin_ventana())

    def tomar(accion, s=20):
        fin = time.time() + s
        while time.time() < fin:
            for t in pedir("GET", "/api/pendientes", cab=KO)[1].get("tareas", []):
                if t.get("accion") == accion:
                    return t
            time.sleep(0.3)
        return None

    t = tomar("subir")
    ok(t and t.get("datos", {}).get("ruta") == "AVATARS/productoMentra.png" and t["datos"].get("nombre") == "productoMentra.png",
       "CLI subir encarga la ruta relativa a Downloads + el nombre: " + json.dumps(t)[:200])
    if t:
        pedir("POST", "/api/resultado", {"task_id": t["task_id"], "ok": True, "datos": {"ok": True, "titulo": "productoMentra", "por_nombre": True, "segundos": 11}}, KO)
    try:
        so, se = hilo.communicate(timeout=40)
    except subprocess.TimeoutExpired:
        hilo.kill()
        so, se = hilo.communicate()
    ok(hilo.returncode == 0 and "✓ subir" in so and "productoMentra" in so, f"CLI subir con la extensión → ✓ (código {hilo.returncode}): " + so[-300:] + se[-200:])

    # la CLI `recargar` contra una extensión falsa: chequea los archivos, encarga, espera a que vuelva y lo cuenta
    ver = manif["version"]
    ok(poner({**quieta, "version": "0.3.9"}) == 200, "foto quieta con la versión vieja")
    r = cli("estado")
    ok(f"⚠ la extensión en Chrome es v0.3.9 y en el disco v{ver}" in r.stdout, "estado avisa versión de Chrome ≠ disco: " + r.stdout[-400:])
    # (0.6.1 T2B-4) ventana mixta: con Chrome en otra versión que el disco, Empezar/Seguir del puente se frenan con «primero recargar»
    for acc in ("seguir", "empezar"):
        st, d, _ = pedir("POST", "/api/" + acc, {}, K)
        ok(st == 409 and "recargar" in d.get("error", "") and "v0.3.9" in d.get("error", "") and f"v{ver}" in d.get("error", ""), f"{acc} con la extensión de Chrome en otra versión → 409 «primero recargar»: {st} {d}")
    # (0.6.1 G3) la traba de versión cubre TODO lo que escribe el storage o manda (antes sólo empezar/seguir: `cola`, `ajustes`,
    # `alternar`… le escribían a la vieja); leer, pausa/frenar y `recargar` (la salida) pasan
    for acc, cuerpo in (("cargar_cola", {"tanda": "H29"}), ("cargar_broll", {"texto": "x"}), ("cargar_ugc", {"texto": "x"}),
                        ("ajustes", {"a_la_vez": 2}), ("ajustes", {"bajar_videos": True}), ("ajustes", {"modelo_video": "Veo 3.1 - Lite [Lower Priority]"}),
                        ("alternar", {"item": "bf-01-x"}), ("reintentar", {"items": ["bf-01-x"]}), ("reintentar", {"fallados": True, "todo": False}),
                        ("elegir", {"item": "bf-01-x", "n": 2, "de_leandro": True}), ("subir", {"ruta": "AVATARS/productoMentra.png"})):
        st, d, _ = pedir("POST", "/api/" + acc, cuerpo, K)
        ok(st == 409 and "primero `puente_flow.py recargar`" in d.get("error", "") and "v0.3.9" in d.get("error", "") and not d.get("sin_foto"),
           f"G3: {acc} {cuerpo} con Chrome en otra versión → 409 «primero recargar»: {st} {d}")
    for acc in ("pausa", "frenar", "mirar", "pestanas"):
        st, d, _ = pedir("POST", "/api/" + acc, {}, K)
        ok(st == 202, f"G3: {acc} con Chrome en otra versión → 202 (frenar y leer siempre): {st} {d}")
    ok(pedir("GET", "/api/estado", cab=K)[0] == 200, "G3: estado con Chrome en otra versión → 200")
    r = cli("ajustes", "--a-la-vez", "2", "--esperar", "0")
    ok(r.returncode == 1 and "✗ ajustes" in r.stdout and "primero `puente_flow.py recargar`" in r.stdout and "la espero" not in r.stdout,
       "G3: CLI ajustes con Chrome en otra versión → ✗ «primero recargar», sin esperar: " + r.stdout[-300:] + r.stderr[-200:])
    ok(poner({k: v for k, v in quieta.items() if k != "version"}) == 200, "G3: foto SIN versión (una extensión más vieja)")
    for acc in ("empezar", "cargar_cola"):
        st, d, _ = pedir("POST", "/api/" + acc, {"tanda": "H29"} if acc == "cargar_cola" else {}, K)
        ok(st == 409 and "v?" in d.get("error", "") and "recargar" in d.get("error", ""), f"G3: {acc} con una foto sin versión → 409: {st} {d}")
    ok(poner({**quieta, "version": "0.3.9"}) == 200, "foto quieta con la versión vieja (otra vez)")
    hilo = subprocess.Popen([sys.executable, "-I", "-X", "utf8", str(PUENTE), "recargar", "--esperar", "25"],
                            env=ENV, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", **kwargs_sin_ventana())
    t = tomar("recargar", 40)
    ok(t is not None, "CLI recargar: la tarea llegó a la extensión")
    if t:
        pedir("POST", "/api/resultado", {"task_id": t["task_id"], "ok": True, "datos": {"ok": True, "recargando": True, "de": "0.3.9", "pestanas": 1}}, KO)
        time.sleep(1.5)
        poner({**quieta, "version": ver, "recarga": {"estado": "hecha", "hora": "2026-10-27 03:00:00", "de": "0.3.9", "task": t["task_id"],
                                                     "hecha": {"hora": "2026-10-27 03:00:02", "version": ver, "pestanas": 1}}})
    try:
        so, se = hilo.communicate(timeout=60)
    except subprocess.TimeoutExpired:
        hilo.kill()
        so, se = hilo.communicate()
    ok(hilo.returncode == 0 and f"✓ recargada: v0.3.9 → v{ver}" in so and "F5 en 1 pestaña" in so and "vista hace" in so and "Claude (`puente_flow.py empezar|seguir`" in so,
       f"CLI recargar con la extensión → ✓ (código {hilo.returncode}): " + so[-400:] + se[-300:])
    r = cli("estado")
    ok("Última recarga: 03:00:02 (v0.3.9 → v" + ver + ")" in r.stdout and "⚠ la extensión en Chrome" not in r.stdout, "estado: la última recarga: " + r.stdout[-400:])
    # la extensión no vuelve → código 1 (sin mentir «recargada»)
    hilo = subprocess.Popen([sys.executable, "-I", "-X", "utf8", str(PUENTE), "recargar", "--sin-chequeo", "--esperar", "3"],
                            env=ENV, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", **kwargs_sin_ventana())
    t = tomar("recargar", 20)
    if t:
        pedir("POST", "/api/resultado", {"task_id": t["task_id"], "ok": True, "datos": {"ok": True, "recargando": True, "de": ver, "pestanas": 1}}, KO)
    try:
        so, se = hilo.communicate(timeout=40)
    except subprocess.TimeoutExpired:
        hilo.kill()
        so, se = hilo.communicate()
    ok(t is not None and hilo.returncode == 1 and "no volvió" in so, f"CLI recargar sin vuelta → código 1: {hilo.returncode} " + so[-300:] + se[-200:])
    # lo del disco no carga (un .js roto) → código 2, sin encargar nada
    otra = Path(tempfile.mkdtemp(prefix="colaflow-roto-"))
    try:
        shutil.copy2(PUENTE, otra / "puente_flow.py")
        shutil.copy2(AQUI.parent / "selectores.json", otra / "selectores.json")
        shutil.copytree(AQUI.parent / "extension-v2", otra / "extension-v2")
        (otra / "extension-v2" / "content.js").write_text("function roto( {\n", encoding="utf-8")
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", str(otra / "puente_flow.py"), "recargar"], env=ENV, capture_output=True, text=True,
                           encoding="utf-8", timeout=120, **kwargs_sin_ventana())
        ok(r.returncode == 2 and "content.js" in r.stdout and "no recargo" in r.stdout, f"CLI recargar con un .js roto → código 2: {r.returncode} " + r.stdout[-300:] + r.stderr[-200:])
        time.sleep(0.3)
        ok(not [x for x in pedir("GET", "/api/pendientes", cab=KO)[1].get("tareas", []) if x.get("accion") == "recargar"], "con el .js roto no se encargó nada")
    finally:
        shutil.rmtree(otra, ignore_errors=True)

    # (0.6.1 G2) `cola --estado`: (H3) se completa «en disco» SÓLO lo que estado.json no conoce — un «fallo» + regenerar con sus 3
    # archivos se REGENERA (antes quedaba «bajado»), uno con archivos NUEVOS sin registrar no — · (H4) un «listo en Flow» (sin
    # archivos) vuelve por su manifiesto <T>/_flow/extension/<id>.json si pide lo mismo · (H5) `reintentar --todo --de-nuevo` llega
    t99 = DL / "H99"
    (t99 / "_flow" / "extension").mkdir(parents=True)
    (t99 / "ad6" / "_variantes").mkdir(parents=True)
    its99 = [{"id": f"c6-P0{k}-x", "pieza": "c6", "carpeta": "ad6", "tipo": "video_broll", "prompt_imagen": f"img {k}", "prompt_video": f"vid {k}"} for k in range(1, 9)]
    its99.append({"id": "c1-P01-x", "pieza": "c1", "carpeta": "ad1", "tipo": "video_broll", "prompt_imagen": "img c1", "prompt_video": "vid c1"})
    (t99 / "_flow" / "cola.json").write_text(json.dumps({"tanda": "H99", "items": its99}), encoding="utf-8")
    vs99 = lambda i, ks: [f"Downloads/H99/ad6/_variantes/c6-P0{i}-x__v{k}.mp4" for k in ks]
    (t99 / "_flow" / "estado.json").write_text(json.dumps({"items": {
        "c6-P02-x": {"estado": "fallo", "motivo": "ninguna sirve", "regenerar": True, "intentos": 1, "variantes": vs99(2, [1, 2, 3])},
        "c6-P03-x": {"estado": "fallo", "motivo": "ninguna sirve", "regenerar": True, "intentos": 1, "variantes": vs99(3, [1, 2, 3])},
        "c6-P04-x": {"estado": "elegido", "variantes": vs99(4, [1, 2])},
        # (fusión G, revisión RC F2) «fallo» que elegir.py ya NO regenera (3 intentos): «en disco», como en la base (no una 4.ª vez)
        "c6-P08-x": {"estado": "fallo", "motivo": "ninguna sirve", "regenerar": False, "intentos": 3, "variantes": vs99(8, [1, 2, 3])}}}), encoding="utf-8")
    for i, ks in ((1, [1, 2, 3]), (2, [1, 2, 3]), (3, [1, 2, 3, 4]), (4, [1, 2]), (8, [1, 2, 3])):
        for k in ks:
            (t99 / "ad6" / "_variantes" / f"c6-P0{i}-x__v{k}.mp4").write_bytes(b"x")
    ef99 = {"n": 3, "tarjetas": ["m:a", "m:b", "m:c"], "favorito": None, "t": "2026-10-28 09:00:00"}

    def man99(i, **kw):
        f = t99 / "_flow" / "extension" / f"c6-P0{i}-x.json"
        f.write_text(json.dumps({"id": f"c6-P0{i}-x", "tanda": "H99", "variantes": [], "en_flow": ef99, **kw}), encoding="utf-8")
        return f
    man99(5, prompt_imagen="img 5", prompt_video="vid  5")        # mismos prompts (los espacios no cuentan) → «en flow»
    man99(6, prompt_imagen="img 6", prompt_video="vid 6 OTRO")    # la cola pide OTRO prompt: ese video ya no es el pedido
    m7 = man99(7)                                                 # sin prompts (anterior a G2) y más viejo que cola.json → no
    os.utime(m7, (time.time() - 3600, time.time() - 3600))

    def cola99(*extra):
        h = subprocess.Popen([sys.executable, "-I", "-X", "utf8", str(PUENTE), "cola", "H99", "--estado", *extra, "--esperar", "20"],
                             env=ENV, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", **kwargs_sin_ventana())
        t = tomar("cargar_cola", 30)
        if t:
            pedir("POST", "/api/resultado", {"task_id": t["task_id"], "ok": True, "datos": {"ok": True, "lista": "H99", "items": 8}}, KO)
        try:
            so, se = h.communicate(timeout=40)
        except subprocess.TimeoutExpired:
            h.kill()
            so, se = h.communicate()
        return ((t or {}).get("datos") or {}).get("estado") or {}, so + se
    e99, so99 = cola99("--pieza", "c6")
    g = lambda k: e99.get(k) or {}
    ok(g("c6-P01-x").get("estado") == "bajado" and len(g("c6-P01-x").get("variantes") or []) == 3, "(G2 H3) ausente de estado.json con 3 archivos → «bajado»: " + json.dumps(g("c6-P01-x"))[:200])
    ok(g("c6-P02-x").get("estado") == "fallo" and g("c6-P02-x").get("regenerar") is True,
       "(G2 H3) «fallo» + regenerar con SUS 3 archivos quedó «" + str(g("c6-P02-x").get("estado")) + "» (se marcaría bajado y no se regeneraría)")
    ok(g("c6-P03-x").get("estado") == "bajado" and len(g("c6-P03-x").get("variantes") or []) == 4, "(G2 H3) «fallo» con un archivo NUEVO sin registrar → «bajado»: " + json.dumps(g("c6-P03-x"))[:200])
    ok(g("c6-P04-x").get("estado") == "elegido", "(G2 H3) elegido intacto: " + json.dumps(g("c6-P04-x"))[:200])
    ok(g("c6-P08-x").get("estado") == "bajado" and len(g("c6-P08-x").get("variantes") or []) == 3 and "regenerar: no" in so99,
       "(fusión G, RC F2) «fallo» con regenerar:false y sus archivos → «bajado» (no una 4.ª vez): " + json.dumps(g("c6-P08-x"))[:200])
    ok(g("c6-P05-x").get("estado") == "en flow" and (g("c6-P05-x").get("en_flow") or {}).get("n") == 3,
       "(G2 H4) «listo en Flow» por su manifiesto (sin archivos) no volvió como «en flow»: " + json.dumps(g("c6-P05-x"))[:200])
    ok("c6-P06-x" not in e99 and "c6-P07-x" not in e99, "(G2 H4) repuso un manifiesto con OTRO prompt o sin prompts y viejo: " + json.dumps({k: e99.get(k) for k in ("c6-P06-x", "c6-P07-x")})[:200])
    ok("LISTOS EN FLOW" in so99 and "c6-P05-x" in so99 and "cambió el prompt" in so99 and "más viejo que cola.json" in so99 and "c6-P02-x" in so99,
       "(G2) los avisos de `cola --estado`: " + so99[-700:])
    os.utime(m7, None)   # el mismo manifiesto sin prompts, más nuevo que cola.json → vale
    e99b, so99b = cola99("--pieza", "c6")
    ok((e99b.get("c6-P07-x") or {}).get("estado") == "en flow", "(G2 H4) manifiesto sin prompts más nuevo que cola.json: " + json.dumps(e99b.get("c6-P07-x"))[:200] + " " + so99b[-300:])
    # (0.7.2.13, G2 H4-bis) la imagen elegida «en Flow» (en_flow.imagen, no se baja) y un video «listo en Flow», juntos en una cola:
    # los DOS vuelven «en flow» (el aviso se parte en videos / imágenes, la reposición no); y una cola con SÓLO la imagen, también
    def tanda98(nombre, con_video):
        t = DL / nombre
        (t / "_flow" / "extension").mkdir(parents=True)
        its = [{"id": "c7-P02-x", "pieza": "c7", "carpeta": "ad7", "tipo": "imagen", "prompt_imagen": "img c7 2"}]
        if con_video:
            its.insert(0, {"id": "c7-P01-x", "pieza": "c7", "carpeta": "ad7", "tipo": "video_broll", "prompt_imagen": "img c7 1", "prompt_video": "vid c7 1"})
        (t / "_flow" / "cola.json").write_text(json.dumps({"tanda": nombre, "items": its}), encoding="utf-8")
        mans = [("c7-P02-x", {"prompt_imagen": "img c7 2", "en_flow": {"n": 1, "imagen": True, "tarjetas": ["m:i2"], "favorito": 1, "t": "2026-11-06 03:00:00"}})]
        if con_video:
            mans.insert(0, ("c7-P01-x", {"prompt_imagen": "img c7 1", "prompt_video": "vid c7 1", "en_flow": ef99}))
        for k, m in mans:
            (t / "_flow" / "extension" / f"{k}.json").write_text(json.dumps({"id": k, "tanda": nombre, "variantes": [], **m}), encoding="utf-8")
        h = subprocess.Popen([sys.executable, "-I", "-X", "utf8", str(PUENTE), "cola", nombre, "--estado", "--esperar", "20"],
                             env=ENV, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", **kwargs_sin_ventana())
        tk = tomar("cargar_cola", 30)
        if tk:
            pedir("POST", "/api/resultado", {"task_id": tk["task_id"], "ok": True, "datos": {"ok": True, "lista": nombre, "items": len(its)}}, KO)
        try:
            so, se = h.communicate(timeout=40)
        except subprocess.TimeoutExpired:
            h.kill()
            so, se = h.communicate()
        return ((tk or {}).get("datos") or {}).get("estado") or {}, so + se
    e98, so98 = tanda98("H98", True)
    ok((e98.get("c7-P01-x") or {}).get("estado") == "en flow" and (e98.get("c7-P02-x") or {}).get("estado") == "en flow"
       and ((e98.get("c7-P02-x") or {}).get("en_flow") or {}).get("imagen") is True,
       "(G2 H4-bis) video + imagen «listo en Flow» en una cola: no volvieron los dos «en flow»: " + json.dumps(e98)[:300] + " " + so98[-300:])
    ok("LISTOS EN FLOW" in so98 and "imagen(es) elegida(s) en Flow" in so98,
       "(G2 H4-bis) los avisos de `cola --estado` (videos e imágenes aparte): " + so98[-500:])
    e97, so97 = tanda98("H97", False)
    ok((e97.get("c7-P02-x") or {}).get("estado") == "en flow" and "LISTOS EN FLOW" not in so97,
       "(G2 H4-bis) cola con SÓLO la imagen «en Flow»: no volvió «en flow» (o se avisó como video): " + json.dumps(e97)[:300] + " " + so97[-300:])
    h = subprocess.Popen([sys.executable, "-I", "-X", "utf8", str(PUENTE), "reintentar", "c6-P05-x", "--todo", "--de-nuevo", "--esperar", "10"],
                         env=ENV, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", **kwargs_sin_ventana())
    t = tomar("reintentar", 20)
    if t:
        pedir("POST", "/api/resultado", {"task_id": t["task_id"], "ok": True, "datos": {"ok": True, "reintentar": ["c6-P05-x"], "no": []}}, KO)
    try:
        so, se = h.communicate(timeout=30)
    except subprocess.TimeoutExpired:
        h.kill()
        so, se = h.communicate()
    ok(t is not None and t.get("datos", {}).get("de_nuevo") is True and t["datos"].get("todo") is True, "(G2 H5) `reintentar --todo --de-nuevo` no llega a la extensión: " + json.dumps(t)[:200] + " " + (so + se)[-300:])
    # (fusión G 28-10, G2×G3) la traba de versión (G3) vale también para lo nuevo de G2: `reintentar --todo --de-nuevo` (generaría
    # los videos OTRA VEZ) y `cola --estado` con lo «en flow» de los manifiestos. Con Chrome en otra versión: 409, la CLI ✗ «primero
    # recargar» sin esperar la foto, y NADA encargado (la vieja no conoce `de_nuevo` ni «en flow»: lo trataría como un reintento común)
    ok(poner({**quieta, "version": "0.3.9"}) == 200, "fusión G2×G3: foto quieta con la versión vieja")
    st, d, _ = pedir("POST", "/api/reintentar", {"items": ["c6-P05-x"], "todo": True, "de_nuevo": True}, K)
    ok(st == 409 and "primero `puente_flow.py recargar`" in d.get("error", "") and "v0.3.9" in d.get("error", "") and not d.get("sin_foto"),
       f"fusión G2×G3: POST reintentar todo+de_nuevo con Chrome en otra versión → 409 «primero recargar»: {st} {d}")
    r = cli("reintentar", "c6-P05-x", "--todo", "--de-nuevo", "--esperar", "0")
    ok(r.returncode == 1 and "✗ reintentar" in r.stdout and "primero `puente_flow.py recargar`" in r.stdout and "la espero" not in r.stdout,
       "fusión G2×G3: CLI `reintentar --todo --de-nuevo` con Chrome en otra versión → ✗ «primero recargar», sin esperar: " + r.stdout[-300:] + r.stderr[-200:])
    r = cli("cola", "H99", "--pieza", "c6", "--estado", "--esperar", "0")
    ok(r.returncode == 1 and "✗ cargar_cola" in r.stdout and "primero `puente_flow.py recargar`" in r.stdout and "la espero" not in r.stdout,
       "fusión G2×G3: CLI `cola --estado` (con «en flow») con Chrome en otra versión → ✗ «primero recargar»: " + r.stdout[-300:] + r.stderr[-200:])
    time.sleep(0.3)
    ok(not [x for x in pedir("GET", "/api/pendientes", cab=KO)[1].get("tareas", []) if x.get("accion") in ("reintentar", "cargar_cola")],
       "fusión G2×G3: con Chrome en otra versión se encargó un reintentar/cargar_cola")
    ok(poner({**quieta, "version": ver}) == 200, "fusión G2×G3: foto con la versión del disco otra vez")
    # (fusión G, revisión RC F1) 2.ª llave: un «listo en Flow» en la foto → `reintentar` (con o sin --todo) sin --de-nuevo y `alternar`
    # → 409, nada encargado; con --todo --de-nuevo pasa (202) y (RC F4) el log del puente lo anota con sus ids
    ok(poner({**quieta, "version": ver, "items": [{**quieta["items"][0], "id": "c6-P05-x", "estado": "hecho", "en_flow": ef99}]}) == 200,
       "RC F1: foto con un «listo en Flow»")
    for acc, cuerpo in (("reintentar", {"items": ["c6-P05-x"]}), ("reintentar", {"items": ["c6-P05-x"], "todo": True}),
                        ("alternar", {"item": "c6-P05-x"}), ("alternar", {"item": "c6-P05-x", "de_nuevo": True})):
        st, d, _ = pedir("POST", f"/api/{acc}", cuerpo, K)
        ok(st == 409 and "listo en Flow" in d.get("error", "") and "--todo --de-nuevo" in d.get("error", ""),
           f"RC F1: {acc} {cuerpo} sobre un «listo en Flow» → 409: {st} {d}")
    time.sleep(0.3)
    ok(not [x for x in pedir("GET", "/api/pendientes", cab=KO)[1].get("tareas", []) if x.get("accion") in ("reintentar", "alternar")],
       "RC F1: se encargó un reintentar/alternar de un «listo en Flow» sin --de-nuevo")
    st, d, _ = pedir("POST", "/api/reintentar", {"items": ["c6-P05-x"], "todo": True, "de_nuevo": True}, K)
    ok(st == 202, f"RC F1: reintentar --todo --de-nuevo de un «listo en Flow» → 202: {st} {d}")
    t = tomar("reintentar", 10)
    if t:
        pedir("POST", "/api/resultado", {"task_id": t["task_id"], "ok": True, "datos": {"ok": True, "reintentar": ["c6-P05-x"], "no": []}}, KO)
    lp = Path(CASA, "puente.log")
    ok(lp.exists() and "reintentar --de-nuevo c6-P05-x" in lp.read_text(encoding="utf-8"), "RC F4: el log del puente no anota --de-nuevo: "
       + (lp.read_text(encoding="utf-8")[-300:] if lp.exists() else "sin log"))
    ok(poner({**quieta, "version": ver}) == 200, "RC F1: foto quieta otra vez")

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
    j = DL / "AVATARS" / "enlace"
    if os.path.lexists(j) or j.exists():   # la junction se saca SOLA (os.rmdir no entra a su destino) antes de borrar la carpeta
        try:
            os.rmdir(j)
        except OSError:
            pass
    shutil.rmtree(DL, ignore_errors=True)

print("VEREDICTO puente", "FALLA\n  - " + "\n  - ".join(fallas) if fallas else "OK (%d chequeos)" % chequeos[0])
sys.exit(1 if fallas else 0)
