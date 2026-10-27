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
    r = cli("estado")
    ln = r.stdout.splitlines()
    ok(ln and ln[0].startswith("⛔ FRENO DE CUENTA") and hace5[11:19] in ln[0] and "hace 5 min" in ln[0],
       "estado: FRENO DE CUENTA arriba de todo, con hora: " + r.stdout[:300] + r.stderr[-200:])
    ok(f"«{texto_flow}»" in r.stdout and "SÓLO desde el panel" in r.stdout, "estado: texto EXACTO de Flow + «SÓLO desde el panel»")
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
    ok(st == 409 and "DUDOSO" in d.get("error", ""), f"alternar de un dudoso → 409 (lo resuelve Leandro en el panel): {st} {d}")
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

    # (26-10 v2d) «Claude elige»: APAGADO por defecto; `elegir` del puente → 409; prendido (desde el panel) → 202; el
    # puente NUNCA lo prende (POST /api/claude_elige → 409 con o sin foto)
    st, d, _ = pedir("POST", "/api/elegir", {"item": "bf-01-x", "n": 2}, K)
    ok(st == 409 and "Claude elige: apagado en el panel" in d.get("error", ""), f"elegir con el botón apagado → 409: {st} {d}")
    r = cli("elegir", "bf-01-x", "2", "--esperar", "0")
    ok(r.returncode == 1 and "✗ elegir: Claude elige: apagado en el panel" in r.stdout, "CLI elegir apagado → ✗ y código 1: " + r.stdout[-200:] + r.stderr[-200:])
    st, d, _ = pedir("POST", "/api/claude_elige", {"si": True}, K)
    ok(st == 409 and "panel" in d.get("error", ""), f"el puente quiere prender «Claude elige» → 409: {st} {d}")
    ok(poner({**foto, "claude_elige": True}) == 200, "foto con «Claude elige» prendido")
    r = cli("estado")
    ok("Claude elige: sí" in r.stdout and "→ puente_flow.py elegir <id> <n>" in r.stdout, "estado con el botón prendido: " + r.stdout[-300:])
    ok(pedir("POST", "/api/elegir", {"item": "bf-01-x", "n": 2}, K)[0] == 202, "elegir con el botón prendido → 202")
    ok(pedir("POST", "/api/claude_elige", {"si": False}, K)[0] == 409, "el puente tampoco lo apaga (sólo el panel) → 409")
    ok(poner(foto) == 200 and pedir("POST", "/api/elegir", {"item": "bf-01-x", "n": 2}, K)[0] == 409, "apagado de nuevo → elegir 409")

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
    ok(hilo.returncode == 0 and f"✓ recargada: v0.3.9 → v{ver}" in so and "F5 en 1 pestaña" in so and "vista hace" in so and "SÓLO Leandro" in so,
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
