"""prueba_instancias.py (0.7.1 parte B, puntos 7 y regla 03-11 e) — dos Cola Flow (dos perfiles de Chrome) contra UN puente,
en 127.0.0.1, SIN Chrome ni Flow. 0 tokens.

1. La guarda de dos instancias (puente_flow.py · Estado.instancia_ok): cada instalación manda su id en X-Cola-Instancia.
   La 1.ª que empareja es la DUEÑA; la otra recibe 409 «Hay otra Cola Flow conectada (otro perfil de Chrome): apagá una»
   (sin clave, ni pendientes, ni foto, ni resultado, ni archivo). La otra entra recién con la dueña callada DUENA_S (acá 2 s)
   y NUNCA mientras la última foto de la dueña muestra una corrida viva (corriendo / espera, sin «cortado»). Al tomar el
   lugar, la foto vieja se descarta. La CLI (GET /api/estado) no lleva id y ve las dos cosas.
2. Regla 03-11 e, con un escaneo de TEXTO (no abre nada): el manifest sin el permiso de manejar extensiones ni la clave para recibir mensajes de otras, el código
   sin mensajes a otras extensiones ni ids ajenos, y ningún acceso a rutas de perfiles de Chrome en el código de Cola Flow
   (extension-v2, el puente) ni en estas pruebas. Las palabras van armadas por partes: nunca enteras en una línea.
   Lee SÓLO archivos de esta carpeta scripts/flow; no lista perfiles, ni extensiones, ni carpetas de Chrome.

  python -I -X utf8 scripts/flow/_pruebas/prueba_instancias.py
Puerto: COLA_FLOW_PRUEBA_PUERTO + 12 (prueba_puente usa +0 y prueba_control +10), default 8797 suelta.
"""
import base64
import hashlib
import http.client
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FLOW = AQUI.parent
PUENTE = FLOW / "puente_flow.py"
PP = os.environ.get("COLA_FLOW_PRUEBA_PUERTO")
PUERTO = int(PP) + 12 if PP else 8797
DUENA_S = 2.0
CASA = tempfile.mkdtemp(prefix="colaflow-inst-")
DL = Path(tempfile.mkdtemp(prefix="colaflow-inst-dl-"))
ENV = {**os.environ, "COLA_FLOW_PUERTO": str(PUERTO), "COLA_FLOW_HOME": CASA, "COLA_FLOW_VENCE_S": "30",
       "COLA_FLOW_DOWNLOADS": str(DL), "COLA_FLOW_DUENA_S": str(DUENA_S)}
sys.path.insert(0, str(AQUI.parents[1] / "sistema"))
from sin_ventana import kwargs_sin_ventana  # noqa: E402

manif = json.loads((FLOW / "extension-v2" / "manifest.json").read_text(encoding="utf-8"))
EXT_ID = "".join(chr(97 + int(c, 16)) for c in hashlib.sha256(base64.b64decode(manif["key"])).hexdigest()[:32])
ORIGEN = "chrome-extension://" + EXT_ID
OTRA_COLA = "Hay otra Cola Flow conectada (otro perfil de Chrome): apagá una"
SIN_ID = "Una Cola Flow sin id de instancia (anterior a la 0.7.1) quiso conectarse: actualizá la extensión a 0.7.1"   # (ronda 2, §12.8)
A = "aaaaaaaa-0000-4000-8000-00000000000a"   # la instalación del perfil «leo»
B = "bbbbbbbb-0000-4000-8000-00000000000b"   # la misma extensión cargada en OTRO perfil (otro storage = otro id)
fallas = []
chequeos = [0]
notas = []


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
    return r.status, d


def cli(*a):
    return subprocess.run([sys.executable, "-I", "-X", "utf8", str(PUENTE), *a], env=ENV, capture_output=True, text=True,
                          encoding="utf-8", timeout=60, **kwargs_sin_ventana())


def es_409(st, d):
    return st == 409 and d.get("error") == OTRA_COLA and d.get("otra_instancia") is True and "clave" not in d


def es_409_sin_id(st, d):   # (0.7.1 ronda 2, §12.8) la que no manda id (< 0.7.1): nunca dueña, sin clave ni tareas
    return st == 409 and d.get("error") == SIN_ID and d.get("sin_id") is True and "clave" not in d and "tareas" not in d


def callar():   # la dueña no consulta más de DUENA_S
    time.sleep(DUENA_S + 0.7)


# ===================================================================== 1. la guarda de dos instancias (el puente)
srv = subprocess.Popen([sys.executable, "-I", "-X", "utf8", str(PUENTE), "servidor"], env=ENV, stdin=subprocess.DEVNULL,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **kwargs_sin_ventana(detach=True))
try:
    st = None
    for _ in range(60):
        try:
            st, d = pedir("GET", "/api/health")
            break
        except OSError:
            time.sleep(0.25)
    ok(st == 200 and d.get("ok"), "health")
    clave = Path(CASA, "clave.txt").read_text(encoding="utf-8").strip()
    K = {"X-API-Key": clave}
    KA = {**K, "X-Cola-Instancia": A}
    KB = {**K, "X-Cola-Instancia": B}
    emp = lambda iid: pedir("POST", "/api/emparejar", {"extension": EXT_ID, "instancia": iid}, {"Origin": ORIGEN, "X-Cola-Instancia": iid})

    # (ronda 2, §12.8) una Cola Flow SIN id (anterior a la 0.7.1) llega PRIMERO: 409 «actualizá…», nunca dueña
    st, d = pedir("POST", "/api/emparejar", {"extension": EXT_ID}, {"Origin": ORIGEN})
    ok(es_409_sin_id(st, d), f"sin id empareja → 409 «{SIN_ID}» sin clave ({st} {d})")
    ok(es_409_sin_id(*pedir("GET", "/api/pendientes", cab=K)), "sin id (con la clave) pendientes → 409 sin tareas")
    ok(es_409_sin_id(*pedir("POST", "/api/estado", {"estado": {"run": {"estado": "corriendo"}, "version": "0.7.0", "de": "vieja"}}, K)),
       "sin id estado → 409 (su foto no entra)")
    ok(es_409_sin_id(*pedir("POST", "/api/resultado", {"task_id": "x", "ok": True}, K)), "sin id resultado → 409")
    ok(es_409_sin_id(*pedir("POST", "/api/archivo", {"ruta": "nada.png"}, K)), "sin id archivo → 409")
    st, d = pedir("GET", "/api/estado", cab=K)
    pu = d.get("puente") or {}
    ok(st == 200 and d.get("sin_foto") is True and pu.get("instancia") is None and (pu.get("sin_id") or {}).get("hace_s") is not None,
       f"CLI: sin dueña, sin foto y el aviso sin_id ({st} {pu})")
    r = cli("estado")
    ok(SIN_ID in r.stdout, "CLI `estado` (sin foto todavía): «⚠ " + SIN_ID + "» → " + r.stdout[-400:])
    # A empareja: es la dueña (la sin id no le ganó el lugar por llegar antes)
    st, d = emp(A)
    ok(st == 200 and d.get("clave") == clave, f"A empareja → 200 con la clave ({st} {d})")
    # B (otro perfil) empareja: 409, SIN clave
    st, d = emp(B)
    ok(es_409(st, d), f"B empareja → 409 «{OTRA_COLA}» sin clave ({st} {d})")
    ok("consultó hace menos de" in str(d.get("detalle")), f"B: el detalle dice que la dueña está activa ({d.get('detalle')})")
    # B con la clave (copiada a mano en Avanzado): tampoco recibe pendientes, ni manda foto, resultado o archivo
    ok(es_409(*pedir("GET", "/api/pendientes", cab=KB)), "B pendientes → 409")
    ok(es_409(*pedir("POST", "/api/estado", {"estado": {"run": {"estado": "pausa"}, "version": "0.7.1", "de": "B"}}, KB)), "B estado → 409")
    ok(es_409(*pedir("POST", "/api/resultado", {"task_id": "x", "ok": True}, KB)), "B resultado → 409")
    ok(es_409(*pedir("POST", "/api/archivo", {"ruta": "nada.png"}, KB)), "B archivo → 409")
    # A sigue normal y manda una corrida VIVA
    st, d = pedir("GET", "/api/pendientes", cab=KA)
    ok(st == 200 and d.get("tareas") == [], f"A pendientes → 200 ({st} {d})")
    st, d = pedir("POST", "/api/estado", {"estado": {"run": {"estado": "corriendo", "cortado": False}, "version": "0.7.1", "de": "A"}}, KA)
    ok(st == 200, f"A estado (corriendo) → 200 ({st} {d})")
    # la CLI (sin id) ve la foto de A y la otra rechazada
    st, d = pedir("GET", "/api/estado", cab=K)
    pu = d.get("puente") or {}
    ok(st == 200 and d.get("de") == "A", f"CLI: la foto es la de A, no la de B ({d.get('de')})")
    ok(pu.get("instancia") == A[:8] and (pu.get("otra_instancia") or {}).get("hace_s") is not None, f"CLI: dueña {A[:8]} + otra_instancia ({pu})")
    # A se calla DUENA_S con la corrida VIVA: B sigue afuera (nunca se le saca el lugar a una corrida viva)
    callar()
    st, d = emp(B)
    ok(es_409(st, d) and "corrida viva" in str(d.get("detalle")), f"A callada con corrida VIVA → B sigue 409 «frenala allá» ({st} {d})")
    st, d = pedir("GET", "/api/estado", cab=K)
    ok(((d.get("puente") or {}).get("otra_instancia") or {}).get("viva") is True, f"CLI: otra_instancia.viva ({d.get('puente')})")
    r = cli("estado")
    ok(OTRA_COLA in r.stdout and "corrida viva" in r.stdout, "CLI `estado`: «⚠ " + OTRA_COLA + " … (la dueña tiene una corrida viva)» → " + r.stdout[-400:])
    # «espera» también es viva
    pedir("POST", "/api/estado", {"estado": {"run": {"estado": "espera", "cortado": False}, "version": "0.7.1", "de": "A"}}, KA)
    callar()
    ok(es_409(*pedir("GET", "/api/pendientes", cab=KB)), "A callada en ESPERA → B sigue 409")
    # A frena y se calla: B toma el lugar; la foto de A se descarta
    st, d = pedir("POST", "/api/estado", {"estado": {"run": {"estado": "frenado"}, "version": "0.7.1", "de": "A"}}, KA)
    ok(st == 200, "A estado (frenado) → 200")
    ok(es_409(*emp(B)), "A frenada pero activa (< DUENA_S) → B sigue 409")
    callar()
    st, d = emp(B)
    ok(st == 200 and d.get("clave") == clave, f"A frenada y callada → B empareja 200 (toma el lugar) ({st} {d})")
    st, d = pedir("GET", "/api/estado", cab=K)
    ok(d.get("sin_foto") is True and (d.get("puente") or {}).get("instancia") == B[:8], f"tras el cambio: dueña {B[:8]} y la foto de A descartada ({d})")
    # ahora A es la otra
    ok(es_409(*pedir("GET", "/api/pendientes", cab=KA)), "A (ex dueña) pendientes → 409")
    ok(es_409(*emp(A)), "A (ex dueña) empareja → 409")
    # una corrida «cortada» (la pestaña murió: corriendo pero sin latido) NO retiene el lugar
    st, d = pedir("POST", "/api/estado", {"estado": {"run": {"estado": "corriendo", "cortado": True}, "version": "0.7.1", "de": "B"}}, KB)
    ok(st == 200, "B estado (corriendo cortada) → 200")
    callar()
    st, d = pedir("GET", "/api/pendientes", cab=KA)
    ok(st == 200, f"B callada con la corrida CORTADA → A vuelve (200) ({st} {d})")
    # la CLI de Claude nunca es «otra instancia» (no manda id): sus acciones van como siempre
    st, d = pedir("POST", "/api/pausa", {}, K)
    ok(st in (202, 409) and d.get("error") not in (OTRA_COLA, SIN_ID), f"CLI pausa: nunca 409 de instancia ({st} {d})")
    # (ronda 2) con dueña, la sin id sigue afuera (y no la desplaza aunque la dueña calle)
    ok(es_409_sin_id(*pedir("GET", "/api/pendientes", cab=K)), "con dueña: sin id pendientes → 409 «actualizá»")
    st, d = pedir("GET", "/api/pendientes", cab=KA)
    ok(st == 200, f"la dueña A sigue (la sin id no le saca el lugar) ({st} {d})")
    notas.append(f"puerto {PUERTO} · DUENA_S {DUENA_S:.0f} s")
finally:
    try:
        pedir("POST", "/api/apagar", {}, {"X-API-Key": Path(CASA, "clave.txt").read_text(encoding="utf-8").strip()})
    except Exception:
        pass
    try:
        srv.wait(timeout=10)
    except Exception:
        srv.kill()

# ===================================================================== 2. regla 03-11 e (escaneo de texto de ESTA carpeta)
perm = [str(p) for p in manif.get("permissions", []) + manif.get("optional_permissions", []) + manif.get("host_permissions", [])
        + manif.get("optional_host_permissions", [])]
ok(not any(p.lower() == "manage" + "ment" for p in perm), "manifest: pide el permiso de manejar extensiones → " + ", ".join(perm))
ok(("externally" + "_connectable") not in manif, "manifest: tiene la clave para hablar con otras extensiones")
ok(not any(re.search(r"<all_urls>|\*://\*/", p) for p in perm), "manifest: hosts abiertos → " + ", ".join(perm))
S = r"[\\/]"
RX_PERFIL = re.compile("|".join([
    "User" + r"[ _]?" + "Data", "Local " + "State", "Login " + "Data", "Web " + "Data", "Secure " + "Prefer" + "ences",
    S + "Prefer" + r"ences\b", S + "Cook" + r"ies\b", r"\bProfile " + r"\d", S + "Defa" + "ult" + S, "--profile" + "-directory",
    "--user" + "-data-dir", "LOCAL" + "APPDATA", "App" + "Data" + S + "Local", "Chrome" + S + "User", S + "Exten" + "sions" + S]), re.I)
RX_OTRA = re.compile("|".join([r"chrome\.manage" + "ment", "externally" + "_connectable", "onMessage" + "External", "onConnect" + "External",
                               r"\b[a-p]{32}\b"]))
# muestras_panel.js (26-10, herramienta de capturas del panel, fuera de las suites): Chrome headless de puppeteer con un
# perfil TEMPORAL nuevo (una carpeta de %TEMP%), nunca un perfil de Leandro. Se anota en el informe y no se escanea
APARTE = {"muestras_panel.js"}
# (17-11, opción A de Leandro) navegador_flow.py, el lanzador, también se escanea: sólo arma el comando con su config. La config
# (navegador_flow.json) es el dato que Leandro fijó A MANO (navegador, exe, args): no es código y no se escanea (regla 03-11 e, punto 7)
codigo = sorted((FLOW / "extension-v2").glob("*.js")) + [FLOW / "extension-v2" / "manifest.json", FLOW / "puente_flow.py", FLOW / "puente_control.py",
                                                         FLOW / "navegador_flow.py"]
pruebas = [a for a in sorted(AQUI.rglob("*")) if a.suffix in (".js", ".py") and "__pycache__" not in a.parts and a.name not in APARTE]
hallados = []
for a in codigo + pruebas:
    t = a.read_text(encoding="utf-8", errors="replace")
    for rx in (RX_PERFIL, RX_OTRA):
        for m in rx.finditer(t):
            if m.group(0) == EXT_ID:   # el id PROPIO de Cola Flow v2 (prueba_puente lo verifica): no es otra extensión
                continue
            hallados.append(f"{a.relative_to(FLOW)}:{t.count(chr(10), 0, m.start()) + 1} «{m.group(0)}»")
ok(not hallados, "03-11 e: rutas de perfiles de Chrome / otras extensiones en el código o las pruebas → " + " · ".join(hallados[:12]))
ok(len(codigo) >= 8 and all(c.is_file() for c in codigo) and len(pruebas) >= 10, f"03-11 e: escaneó pocos archivos ({len(codigo)} de código, {len(pruebas)} de pruebas)")
notas.append(f"03-11 e: {len(codigo)} archivos de código + {len(pruebas)} de pruebas sin rutas de perfiles ni otras extensiones")

print("VEREDICTO instancias", ("FALLA\n  - " + "\n  - ".join(fallas)) if fallas else f"OK ({chequeos[0]} chequeos · " + " · ".join(notas) + ")")
sys.exit(1 if fallas else 0)
