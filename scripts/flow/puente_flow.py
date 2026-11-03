#!/usr/bin/env python3
"""puente_flow.py — puente LOCAL entre Claude (la terminal) y la extensión «Cola Flow v2» de Chrome.

La extensión CONSULTA al puente cada pocos segundos (el puente nunca llama a Chrome): toma las tareas pendientes,
las corre en el panel o en la pestaña de Flow y devuelve el resultado + una FOTO del estado. Patrón G-Labs:
POST /api/<acción> → 202 {task_id} → GET /api/status/<task_id>.  Sólo stdlib · sólo 127.0.0.1 · puerto 8790 (el
8765 es de servir_cors) · clave X-API-Key en ~/.cola-flow/clave.txt (FUERA de git; la extensión la pide sola con
/api/emparejar, que sólo contesta al Origin chrome-extension://<id fijo de la v2>). Con el puente apagado la
extensión anda igual desde su panel.

Uso:
  python scripts/flow/puente_flow.py prender                       # en segundo plano, sin ventana (log ~/.cola-flow/puente.log)
  python scripts/flow/puente_flow.py estado [--json]               # arriba: FRENO DE CUENTA · PAUSA (sólo panel) · DUDOSOS · RECHAZADOS; después fase, ítems, variantes, «necesita la mano»
  python scripts/flow/puente_flow.py broll bloques.txt [--carpeta H29/ad2] [--producto auto|siempre|nunca] [--modelo-imagen "Nano Banana Pro"]
  python scripts/flow/puente_flow.py ugc bloques.txt (--imagen NOMBRE_EN_FLOW | --subir foto.png) [--modo Ingredientes|Fotogramas] [--carpeta ...]
  python scripts/flow/puente_flow.py cola H29 [--pieza c6] [--estado]   # Downloads/H29/_flow/cola.json (+ estado.json)
  python scripts/flow/puente_flow.py empezar | pausa | seguir | frenar
  python scripts/flow/puente_flow.py elegir bf-01-mujer-cocina 2   # SÓLO con «Claude elige» prendido en el panel (estándar: no)
  python scripts/flow/puente_flow.py elegir bf-01-mujer-cocina 2 --de-leandro   # 27-10 v2j: la elección de LEANDRO dicha en el chat («P02 la 2») = el número del panel
  python scripts/flow/puente_flow.py reintentar ID [ID…] | --fallados  [--todo = también la imagen] [--de-nuevo = un «listo en Flow», sólo si Leandro lo pide]   # un RECHAZADO por Flow, no: lo reintenta Leandro en el panel · un DUDOSO: sólo si al mirar Flow no salió nada
  python scripts/flow/puente_flow.py alternar ID                   # como la fila del panel: pendiente ↔ saltear · un DUDOSO = saltear
  python scripts/flow/puente_flow.py ajustes --a-la-vez 3 [--pausa-envio 8-25] [--pausa-accion 1.2-3.5] [--avisos si|no]
  python scripts/flow/puente_flow.py ajustes --bajar-videos si|no   # 0.6.1: APAGADO por defecto (los videos los baja Leandro); con la corrida viva, sólo el panel
  python scripts/flow/puente_flow.py tiempos [H29 | COLA-FLOW/2026-10-26_1330 | manifiesto.json] [--pieza c6]
  python scripts/flow/puente_flow.py tarea <task_id> · clave · apagar · servidor (primer plano)
  python scripts/flow/puente_flow.py recargar [--esperar 60]   # 27-10: la extensión relee sus archivos del disco + F5 de Flow
  python scripts/flow/puente_flow.py subir Downloads/AVATARS/foto.png [--nombre X]   # 27-10: sube una imagen al proyecto abierto
  --esperar N: segundos que espera el resultado (default 30; 0 = no espera).
`recargar` y `subir` van SÓLO sin nada en vuelo (corriendo, tu mano, una elección, un envío generándose o dudoso, una
descarga, un freno de cuenta → 409 / código 1 con el motivo). Antes de recargar se chequean los archivos (JSON y
`node --check`). Tras recargar, Empezar/Seguir los toca Claude por el puente (27-10 v2j) o Leandro. `subir` sólo lee de la lista blanca:
Downloads/AVATARS/ y Downloads/<tanda de la cola cargada>/ (.png .jpg .webp, ≤ 15 MB); el archivo lo sirve el puente
(POST /api/archivo, con clave) y nunca una ruta fuera de esa lista.
27-10 v2j (Leandro): la GENERACIÓN la opera Claude — `empezar`/`seguir`/`reintentar` van en TODO estado (tras una recarga,
un cambio de página, un error nuevo, un corte, un «límite de uso» de Flow, que ya no es freno: es una espera con reintentos)
SALVO un FRENO DE CUENTA (desafío de Google: reCAPTCHA, actividad inusual, verificá que sos vos — Claude NUNCA lo resuelve
ni lo esquiva —, o costo ≠ 0 / sin texto de costo) o una PAUSA SÓLO PANEL (la Pausa que tocó Leandro, la depuración
cancelada, rechazos de políticas, un aviso que suena a cuenta): ahí 409 y sigue sólo Leandro, desde el panel. También
409: `elegir` con «Claude elige» apagado (APAGADO por defecto; el puente nunca lo prende) salvo `--de-leandro` (la
elección de Leandro que Claude pasa del chat). La extensión también los rechaza: el puente es la 2.ª llave.
27-10 v2m: un DUDOSO (su clic pudo salir y no se vieron sus tarjetas) lo resuelve también Claude: `alternar ID` = SALTEAR
(el 1.er toque del panel; queda «Dudoso ID salteado (Claude, puente)») · `reintentar ID` = REENVIAR (el 2.º toque) SÓLO si
la extensión mira Flow en ese momento y dice «no salió nada»; «no sé» → ✗ con ese motivo. Con un freno de cuenta
(desafío / costo) → 409. Un salteado que fue dudoso se reenvía sólo con `reintentar` (otra vez con la mirada).
0.6.1 G3: lo que escribe o manda (cola/broll/ugc, ajustes, alternar, reintentar, elegir, empezar, seguir, subir, recargar)
→ 409 mientras la extensión no mandó su 1.ª foto (puente recién prendido; la CLI la espera hasta 40 s y reintenta una vez)
y, salvo `recargar`, también con Chrome en OTRA versión que el disco («primero `recargar`»). pausa, frenar y leer, siempre.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import mimetypes
import os
import re
import secrets
import shutil
import subprocess
import sys
import threading
import time
import uuid
from collections import OrderedDict
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib import error as urlerr
from urllib import request as urlreq

AQUI = Path(__file__).resolve().parent              # scripts/flow
RAIZ = AQUI.parents[1]                               # EdicionClaude
DOWNLOADS = Path(os.environ.get("COLA_FLOW_DOWNLOADS") or RAIZ.parent)   # C:\Users\user\Downloads (la variable: sólo pruebas)
EXT2 = AQUI / "extension-v2"
VERSION = "0.6.1"
PUERTO = int(os.environ.get("COLA_FLOW_PUERTO", "8790"))
CASA = Path(os.environ.get("COLA_FLOW_HOME") or (Path.home() / ".cola-flow"))
CLAVE_P = CASA / "clave.txt"
LOG_P = CASA / "puente.log"
VENCE_S = float(os.environ.get("COLA_FLOW_VENCE_S", "120"))   # tarea que nadie tomó / nadie contestó
ACCIONES = {"cargar_cola", "cargar_broll", "cargar_ugc", "ajustes", "reintentar", "alternar",
            "empezar", "seguir", "pausa", "frenar", "elegir", "claude_elige",   # claude_elige: siempre 409 (sólo panel)
            "recargar", "subir"}                                                 # 27-10 v2g: sólo sin nada en vuelo
# (0.6.1 G3) lo que ESCRIBE el storage de la extensión o MANDA (a Flow / a Chrome): sin foto todavía → 409 «sin_foto» (la CLI
# espera la 1.ª foto y reintenta); con la extensión de Chrome en otra versión que la del disco → 409 «primero recargar»
# (`recargar` no: es la salida). Nunca se traban: pausa / frenar (frenan) ni lo que sólo lee (estado, mirar, captura, pestanas)
NECESITAN_FOTO = {"cargar_cola", "cargar_broll", "cargar_ugc", "ajustes", "reintentar", "alternar",
                  "empezar", "seguir", "elegir", "subir", "recargar"}
TRABA_VERSION = NECESITAN_FOTO - {"recargar"}
SIN_FOTO = ("La extensión todavía no mandó su foto a este puente (recién prendido o Chrome sin Flow / el panel abierto): "
            "no sé qué versión corre ni qué hay en vuelo, no encargo nada que escriba o mande")
ESPERA_FOTO_S = float(os.environ.get("COLA_FLOW_ESPERA_FOTO_S", "40"))   # la CLI espera la 1.ª foto (la vieja reintenta a los 15 s)
MAX_CUERPO = 30 * 1024 * 1024
# 27-10 v2g: imágenes que el puente puede dar a la extensión (POST /api/archivo) — LISTA BLANCA chica, nunca otra ruta
IMAGENES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}
MAX_IMAGEN = 15 * 1000 * 1000
TANDA_RX = re.compile(r"^[^\W_][\w\- ]{0,40}$")   # «H29», «R71-LUNES»: sin barras ni puntos (ni «..»)


def _control():   # 0.6.0 (v2l): mirar · captura · pestanas · f5 · enfocar · abrir · huellas · modelo de video fijo
    try:          # en puente_control.py, al lado (con -I la carpeta no está en sys.path); si falta, el puente anda igual
        import importlib.util
        spec = importlib.util.spec_from_file_location("puente_control", AQUI / "puente_control.py")
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        m.configurar(DOWNLOADS, EXT2)
        return m
    except Exception:
        return None


PC = _control()
if PC:
    ACCIONES |= PC.ACCIONES


def raices_subir(foto: dict | None) -> list[Path]:
    """Downloads/AVATARS/ siempre + Downloads/<tanda> de la cola de tanda cargada (según la última foto)."""
    r = [DOWNLOADS / "AVATARS"]
    li = (foto or {}).get("lista") or {}
    t = str(li.get("tanda") or "") if li.get("origen") == "cola" else ""
    if t and TANDA_RX.match(t):
        r.append(DOWNLOADS / t)
    return r


def _dentro(p: Path, raiz: Path) -> bool:
    a, b = os.path.normcase(os.path.abspath(p)), os.path.normcase(os.path.abspath(raiz)).rstrip("\\/")
    return a.startswith(b + os.sep)


def ruta_subible(ruta: str, foto: dict | None) -> tuple[Path | None, str | None, int]:
    """(archivo, None, 200) o (None, motivo, código HTTP). Primero la lista blanca por TEXTO (`..` incluido), después
    la ruta REAL (un enlace/junction que sale de la lista no pasa), y recién ahí si existe, si es imagen y si pesa ≤ 15 MB."""
    ruta = str(ruta or "").strip().strip('"')
    if not ruta or "\x00" in ruta:
        return None, "falta la ruta", 400
    p = Path(ruta)
    p = p if p.is_absolute() else DOWNLOADS / p
    raices = raices_subir(foto)
    fuera = "fuera de la lista blanca (sólo Downloads/AVATARS/ y Downloads/<tanda de la cola cargada>/): " + ruta
    if not any(_dentro(p, r) for r in raices):
        return None, fuera, 403
    try:
        real = p.resolve(strict=True)
    except (OSError, RuntimeError):
        return None, "no existe: " + ruta, 404
    if not any(_dentro(real, r.resolve()) for r in raices if r.exists()):
        return None, fuera, 403
    if not real.is_file():
        return None, "no es un archivo: " + ruta, 404
    if real.suffix.lower() not in IMAGENES:
        return None, "sólo imágenes .png .jpg .jpeg .webp: " + real.name, 415
    if real.stat().st_size > MAX_IMAGEN:
        return None, "pesa más de 15 MB: " + real.name, 413
    return real, None, 200
RUIDO = ("/api/pendientes", "/api/estado", "/api/status/", "/api/result/", "/api/health")


def id_extension() -> str:
    """El id de Chrome sale de la «key» del manifest: sha256(SPKI) → 32 hex → letras a-p."""
    key = json.loads((EXT2 / "manifest.json").read_text(encoding="utf-8"))["key"]
    h = hashlib.sha256(base64.b64decode(key)).hexdigest()[:32]
    return "".join(chr(ord("a") + int(c, 16)) for c in h)


def clave(crear: bool = True) -> str | None:
    try:
        c = CLAVE_P.read_text(encoding="utf-8").strip()
        if c:
            return c
    except FileNotFoundError:
        pass
    if not crear:
        return None
    CASA.mkdir(parents=True, exist_ok=True)
    c = secrets.token_urlsafe(24)
    fd = os.open(str(CLAVE_P), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(c)
    return c


def escribir_log(msg: str) -> None:
    try:
        CASA.mkdir(parents=True, exist_ok=True)
        with open(LOG_P, "a", encoding="utf-8") as f:
            f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}\n")
    except OSError:
        pass


# ===================================================================== SERVIDOR
class Estado:
    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.tareas: OrderedDict[str, dict] = OrderedDict()
        self.foto: dict | None = None
        self.t_foto: float | None = None
        self.t_ext: float | None = None          # última vez que la extensión consultó

    def vencer(self) -> None:
        ahora = time.time()
        for t in self.tareas.values():
            if t["estado"] == "en_cola" and ahora - t["creada"] > VENCE_S:
                t.update(estado="vencida", datos=None, terminada=ahora,
                         error=f"la extensión no la tomó en {VENCE_S:.0f} s (¿Chrome cerrado, v2 apagada o sin clave?)")
            elif t["estado"] == "entregada" and ahora - (t["entregada"] or ahora) > VENCE_S:
                t.update(estado="error", datos=None, terminada=ahora, error="la extensión la tomó y no contestó")
        while len(self.tareas) > 200:
            self.tareas.popitem(last=False)

    def hace(self, t: float | None) -> float | None:
        return None if t is None else round(time.time() - t, 1)


def traba_puente(foto: dict | None, accion: str, d: dict) -> str | None:
    """Lo que el puente NO deja pedir según la última foto (la extensión también lo rechaza: ésta es la 2.ª llave).
    Freno de cuenta / pausa sólo-panel → nadie más que Leandro, desde el panel, la levanta. Un dudoso → Leandro sólo con
    un freno de cuenta (27-10 v2m; si no, `alternar` saltea y `reintentar` reenvía tras la mirada de la extensión).
    Un clip RECHAZADO por Flow: `alternar` y `reintentar` con ids → Leandro (con --fallados lo filtra la extensión).
    «Claude elige» (APAGADO por defecto) lo cambia SÓLO Leandro en el panel; apagado, `elegir` del puente no va."""
    if accion == "claude_elige":
        return "Claude elige: sólo se cambia desde el panel (Leandro)"
    if PC and (accion in PC.ACCIONES or accion == "ajustes"):   # 0.6.0 (v2l)
        t = PC.traba(foto, accion, d)
        if t or accion in PC.ACCIONES:
            return t
    if accion == "ajustes" and "bajar_videos" in d and foto:
        # 0.6.1 (v2q): con la corrida viva «bajar videos» lo cambia SÓLO Leandro, en el panel (2.ª llave; la 1.ª, la extensión)
        run = foto.get("run") or {}
        if run.get("estado") in ("corriendo", "espera", "pausa") and not run.get("cortado"):
            return "Con la corrida en marcha bajar_videos lo cambia sólo Leandro, desde el panel (interruptor «Bajar videos»)"
    if accion == "subir":   # 27-10 v2g: la ruta se mira acá (y otra vez en /api/archivo, cuando la pide la extensión)
        _, err, _ = ruta_subible(str(d.get("ruta") or ""), foto)
        if err:
            return "No subo: " + err
    if not foto and accion in NECESITAN_FOTO:
        # (0.6.1 G3) puente recién prendido: sin foto no se sabe QUÉ versión corre en Chrome ni qué hay en vuelo, y la 0.4.0
        # corre lo pendiente ANTES de mandar su foto → nada que escriba o mande pasa hasta la 1.ª foto (la CLI la espera sola)
        return SIN_FOTO
    if accion in ("recargar", "subir") and foto:
        fc = foto.get("freno_cuenta")
        if fc:
            return f"FRENO DE CUENTA puesto («{str(fc.get('texto') or fc.get('motivo') or '')[:120]}»): ni recargo ni subo nada. Lo levanta Leandro, desde el panel"
        run = foto.get("run") or {}
        oc = [str(x) for x in foto.get("ocupado") or []]
        if not oc and run.get("estado") in ("corriendo", "espera") and not run.get("cortado"):
            oc = [f"la corrida está {run.get('estado')}" + (f": {run.get('msg')}" if run.get("msg") else "")]
        if oc:
            return f"No {'recargo' if accion == 'recargar' else 'subo'}: hay algo en vuelo — " + " · ".join(oc)[:600]
    if not foto:
        return None
    if accion == "elegir" and not foto.get("claude_elige") and d.get("de_leandro") is not True:
        return "Claude elige: apagado en el panel (si lo eligió Leandro en el chat: `elegir <id> <n> --de-leandro`)"
    if accion in ("empezar", "seguir"):
        # 27-10 v2j: sólo estos dos frenan al puente (recarga, cambio de página, error nuevo, corte y límite de uso, ya no)
        fc = foto.get("freno_cuenta")
        if fc:
            return (f"FRENO DE CUENTA ({fc.get('t') or '?'}): {fc.get('motivo') or 'aviso de Flow'} — Flow dijo "
                    f"«{str(fc.get('texto') or '')[:200]}». Desafío de Google o costo: sólo Leandro sigue, desde el panel, "
                    "después de mirar Flow (Claude nunca resuelve ni esquiva un desafío)")
        if foto.get("solo_panel"):
            return f"PAUSA SÓLO PANEL: {foto['solo_panel']}. Sólo Leandro sigue, desde el panel"
    if accion in ("alternar", "reintentar") and foto.get("freno_cuenta"):
        # 27-10 v2m: un DUDOSO lo resuelve también Claude (`alternar` = saltear · `reintentar` = reenviar si al mirar Flow no
        # salió nada: lo mira la extensión), SALVO con un freno de cuenta (desafío / costo): ahí sólo Leandro, desde el panel
        dud = {str(i.get("id")) for i in foto.get("items") or [] if isinstance(i, dict) and i.get("estado") == "dudoso"}
        pedidos = [d.get("item")] if accion == "alternar" else d.get("items") if isinstance(d.get("items"), list) else []
        malos = [x for x in pedidos if isinstance(x, str) and x in dud]
        if malos:
            fc = foto["freno_cuenta"]
            return (f"{', '.join(malos)} está DUDOSO y hay un FRENO DE CUENTA ({fc.get('motivo') or 'aviso de Flow'}): no lo toco. "
                    "Sigue Leandro, desde el panel")
    if accion in ("alternar", "reintentar"):
        # un clip RECHAZADO por Flow (políticas) lo reintenta o saltea SÓLO Leandro, desde el panel. `reintentar --fallados`
        # pasa (la extensión deja afuera los rechazados y los devuelve en `no`); con ids explícitos se rechaza el pedido
        rech = {str(i.get("id")) for i in rechazados_de({"items": [x for x in foto.get("items") or [] if isinstance(x, dict)]})}
        pedidos = [d.get("item")] if accion == "alternar" else d.get("items") if isinstance(d.get("items"), list) else []
        malos = [x for x in pedidos if isinstance(x, str) and x in rech]
        if malos:
            return f"{', '.join(malos)}: lo RECHAZÓ Flow (políticas). Lo reintenta o saltea Leandro desde el panel (mirá Flow)"
        # (0.6.1 fusión G, revisión RC F1) 2.ª llave: un «listo en Flow» (hecho; sus videos están en Flow y los baja Leandro) no lo
        # toca el puente: `alternar` nunca, `reintentar` (con o sin --todo) sólo con --de-nuevo (generarlo DE NUEVO, si Leandro lo pide)
        ef = {str(i.get("id")): i.get("en_flow") for i in foto.get("items") or [] if isinstance(i, dict) and i.get("en_flow")}
        listos = [x for x in pedidos if isinstance(x, str) and x in ef]
        if listos and (accion == "alternar" or d.get("de_nuevo") is not True):
            n = (ef[listos[0]] or {}).get("n") if isinstance(ef[listos[0]], dict) else None
            return (f"{', '.join(listos)}: listo en Flow ({n if n is not None else '?'} videos que baja Leandro): está terminado. "
                    f"Generarlo DE NUEVO, sólo si Leandro lo pide: `reintentar {listos[0]} --todo --de-nuevo`")
    if accion in TRABA_VERSION:
        # (T2-bis 28-10 → 0.6.1 G3) ventana mixta: archivos nuevos en el disco y Chrome con la extensión vieja (sin recargar). La
        # vieja no conoce las trabas nuevas (modelo de video fijo, «bajar videos»): NADA que escriba su storage o mande pasa hasta
        # `recargar` (antes sólo empezar/seguir). Una foto SIN versión (extensión más vieja) tampoco pasa. Leer y `recargar`, sí
        disco, ver = version_disco(), foto.get("version")
        if disco and str(ver or "") != str(disco):
            return (f"La extensión en Chrome es v{ver or '?'} y en el disco v{disco}: primero `puente_flow.py recargar` "
                    "(no le mando nada a la vieja)")
    return None


def publico(t: dict) -> dict:
    iso = lambda x: datetime.fromtimestamp(x).strftime("%Y-%m-%d %H:%M:%S") if x else None
    return {"task_id": t["task_id"], "accion": t["accion"], "estado": t["estado"], "creada": iso(t["creada"]),
            "terminada": iso(t["terminada"]), "error": t["error"], "resultado": t["resultado"]}


class Manejador(BaseHTTPRequestHandler):
    server_version = "ColaFlowPuente/" + VERSION
    protocol_version = "HTTP/1.1"

    # ---- registro: sin cabeceras ni query strings; las consultas periódicas no ensucian el log
    def log_request(self, code="-", size="-"):
        ruta = self.path.split("?")[0]
        if not any(ruta.startswith(r) for r in RUIDO) or str(code) not in ("200", "202"):
            escribir_log(f"{self.command} {ruta} {code}")

    def log_message(self, fmt, *args):
        pass

    # ---- respuesta
    def _json(self, code: int, obj: dict) -> None:
        b = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        o = self.headers.get("Origin")
        if o and o == self.server.origen_ext:
            self.send_header("Access-Control-Allow-Origin", o)
            self.send_header("Vary", "Origin")
        self.end_headers()
        self.wfile.write(b)

    def _vacio(self, code: int) -> None:
        self.send_response(code)
        self.send_header("Content-Length", "0")
        self.end_headers()

    # ---- guardias
    def _host_ok(self) -> bool:   # contra DNS rebinding: sólo 127.0.0.1/localhost con NUESTRO puerto
        return (self.headers.get("Host") or "").lower() in self.server.hosts

    def _origen_ok(self) -> bool:  # la terminal no manda Origin; Chrome sí: sólo vale el de la extensión
        o = self.headers.get("Origin")
        return o is None or o == self.server.origen_ext

    def _clave_ok(self) -> bool:
        k = (self.headers.get("X-API-Key") or "").encode()
        return bool(k) and hmac.compare_digest(k, self.server.clave.encode())

    def _guardia(self, con_clave: bool = True) -> bool:
        if not self._host_ok():
            self._json(403, {"error": "host no permitido"})
            return False
        if not self._origen_ok():
            self._json(403, {"error": "origen no permitido"})
            return False
        if con_clave and not self._clave_ok():
            self._json(401, {"error": "falta la clave (X-API-Key): puente_flow.py clave"})
            return False
        return True

    def _cuerpo(self) -> dict:
        if "chunked" in (self.headers.get("Transfer-Encoding") or "").lower():   # por si un cliente no manda el largo
            partes, total = [], 0
            while True:
                n = int((self.rfile.readline(65537).split(b";", 1)[0].strip() or b"0"), 16)
                if n == 0:
                    while self.rfile.readline(65537) not in (b"\r\n", b"\n", b""):
                        pass
                    break
                total += n
                if total > MAX_CUERPO:
                    self.close_connection = True
                    raise ValueError("cuerpo de más de 30 MB")
                partes.append(self.rfile.read(n))
                self.rfile.readline()
            raw = b"".join(partes)
        else:
            n = int(self.headers.get("Content-Length") or 0)
            if n > MAX_CUERPO:
                self.close_connection = True
                raise ValueError("cuerpo de más de 30 MB")
            raw = self.rfile.read(n) if n else b""
        d = json.loads(raw.decode("utf-8")) if raw else {}
        if not isinstance(d, dict):
            raise ValueError("se espera un objeto JSON")
        return d

    # ---- métodos
    def do_OPTIONS(self):
        o = self.headers.get("Origin")
        if not self._host_ok() or o != self.server.origen_ext:
            return self._vacio(403)
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", o)
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-API-Key")
        self.send_header("Access-Control-Max-Age", "600")
        self.send_header("Vary", "Origin")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_GET(self):
        ruta = self.path.split("?")[0].rstrip("/")
        E = self.server.E
        if ruta == "/api/health":
            if not self._guardia(con_clave=False):
                return
            with E.lock:
                vista = E.hace(E.t_ext)
            return self._json(200, {"ok": True, "version": VERSION, "extension_vista_s": vista})
        if not self._guardia():
            return
        if ruta == "/api/pendientes":
            with E.lock:
                E.t_ext = time.time()
                E.vencer()
                out = []
                for t in E.tareas.values():
                    if t["estado"] == "en_cola" and len(out) < 10:
                        t.update(estado="entregada", entregada=time.time())
                        out.append({"task_id": t["task_id"], "accion": t["accion"], "datos": t["datos"]})
            return self._json(200, {"tareas": out})
        if ruta == "/api/estado":
            with E.lock:
                E.vencer()
                pu = {"version": VERSION, "extension_vista_s": E.hace(E.t_ext), "foto_hace_s": E.hace(E.t_foto),
                      "tareas_en_cola": sum(t["estado"] in ("en_cola", "entregada") for t in E.tareas.values())}
                foto = dict(E.foto or {"sin_foto": True})
            foto["puente_ext"] = foto.pop("puente", None)   # 27-10: la foto trae su «puente» y pisaba éste («nunca vista»)
            return self._json(200, {"puente": pu, **foto})
        if ruta.startswith("/api/status/") or ruta.startswith("/api/result/"):
            with E.lock:
                E.vencer()
                t = E.tareas.get(ruta.rsplit("/", 1)[1])
                pub = publico(t) if t else None
            if not pub:
                return self._json(404, {"error": "no existe esa tarea (¿se reinició el puente?)"})
            listo = pub["estado"] not in ("en_cola", "entregada")
            return self._json(202 if ruta.startswith("/api/result/") and not listo else 200, pub)
        if ruta == "/api/tasks":
            with E.lock:
                E.vencer()
                lst = [publico(t) for t in E.tareas.values()][-50:]
            return self._json(200, {"tareas": lst})
        return self._json(404, {"error": "ruta desconocida"})

    def do_POST(self):
        ruta = self.path.split("?")[0].rstrip("/")
        E = self.server.E
        if ruta == "/api/emparejar":
            if not self._host_ok():
                return self._json(403, {"error": "host no permitido"})
            if self.headers.get("Origin") != self.server.origen_ext:
                return self._json(403, {"error": "la clave sólo se le da a la extensión Cola Flow v2 (a mano: puente_flow.py clave)"})
            try:
                d = self._cuerpo()
            except Exception:
                d = {}
            if d.get("extension") not in (None, self.server.id_ext):
                return self._json(403, {"error": "otra extensión"})
            escribir_log("emparejada la extensión")
            return self._json(200, {"clave": self.server.clave})
        if not self._guardia():
            return
        try:
            d = self._cuerpo()
        except Exception as e:
            return self._json(400, {"error": f"JSON inválido: {e}"})
        if ruta == "/api/archivo":   # 27-10 v2g: una imagen de la LISTA BLANCA para la extensión (con clave); nunca otra ruta
            with E.lock:
                foto = E.foto
            p, err, cod = ruta_subible(str(d.get("ruta") or ""), foto)
            if err:
                escribir_log(f"archivo rechazado ({cod}): {err[:160]}")
                return self._json(cod, {"error": err})
            b = p.read_bytes()
            escribir_log(f"archivo {p.name} ({len(b)} bytes)")
            return self._json(200, {"nombre": p.name, "mime": IMAGENES[p.suffix.lower()], "bytes": len(b),
                                    "b64": base64.b64encode(b).decode("ascii")})
        if ruta == "/api/resultado":
            with E.lock:
                t = E.tareas.get(str(d.get("task_id") or ""))
                if t and t["estado"] in ("en_cola", "entregada") and PC:
                    PC.al_resultado(t, d)   # 0.6.0 (v2l): la captura va al disco y sale del resultado
                if t and t["estado"] in ("en_cola", "entregada"):
                    t.update(estado="hecha" if d.get("ok") else "error", error=d.get("error"),
                             resultado=d.get("datos"), terminada=time.time(), datos=None)
            return self._json(200, {"ok": bool(t)})
        if ruta == "/api/estado":
            with E.lock:
                E.foto = d.get("estado") if isinstance(d.get("estado"), dict) else None
                E.t_foto = E.t_ext = time.time()
            return self._json(200, {"ok": True})
        if ruta == "/api/apagar":
            self._json(200, {"ok": True, "msg": "apagando"})
            threading.Thread(target=self.server.shutdown, daemon=True).start()
            return
        accion = ruta[len("/api/"):] if ruta.startswith("/api/") else ""
        accion = "frenar" if accion == "stop" else accion
        if accion not in ACCIONES:
            return self._json(404, {"error": "acción desconocida: " + accion})
        with E.lock:
            traba = traba_puente(E.foto, accion, d)
            edad = E.hace(E.t_foto)
        if traba:
            escribir_log(f"rechazada {accion}: {traba[:160]}")
            return self._json(409, {"error": traba + (f" (foto de hace {edad:.0f} s)" if edad is not None else ""),
                                    **({"sin_foto": True} if traba is SIN_FOTO else {})})
        with E.lock:
            tid = uuid.uuid4().hex[:12]
            E.tareas[tid] = {"task_id": tid, "accion": accion, "datos": d, "estado": "en_cola", "creada": time.time(),
                             "entregada": None, "terminada": None, "error": None, "resultado": None}
            vista = E.hace(E.t_ext)
        if accion not in ("elegir",):
            # (0.6.1 fusión G, revisión RC F4) --de-nuevo (generar DE NUEVO un «listo en Flow») queda en el log, con sus ids
            dn = f" --de-nuevo {' '.join(str(x) for x in (d.get('items') or [])[:12])}" if d.get("de_nuevo") is True else ""
            escribir_log(f"tarea {tid} {accion}{dn}")
        return self._json(202, {"task_id": tid, "estado": "en_cola", "extension_vista_s": vista})


def servidor() -> None:
    CASA.mkdir(parents=True, exist_ok=True)
    srv = ThreadingHTTPServer(("127.0.0.1", PUERTO), Manejador)
    srv.daemon_threads = True
    srv.E = Estado()
    srv.clave = clave()
    srv.id_ext = id_extension()
    srv.origen_ext = "chrome-extension://" + srv.id_ext
    srv.hosts = {f"127.0.0.1:{PUERTO}", f"localhost:{PUERTO}"}
    escribir_log(f"puente prendido en 127.0.0.1:{PUERTO} · extensión {srv.id_ext} · pid {os.getpid()}")
    try:
        srv.serve_forever(poll_interval=0.5)
    finally:
        srv.server_close()
        escribir_log("puente apagado")


# ===================================================================== CLIENTE (Claude en la terminal)
_ABRIDOR = urlreq.build_opener(urlreq.ProxyHandler({}))   # 127.0.0.1 nunca por un proxy


def llamar(metodo: str, ruta: str, cuerpo: dict | None = None, timeout: float = 10, con_clave: bool = True):
    data = None if cuerpo is None else json.dumps(cuerpo).encode("utf-8")
    req = urlreq.Request(f"http://127.0.0.1:{PUERTO}{ruta}", data=data, method=metodo)
    req.add_header("Content-Type", "application/json")
    if con_clave:
        req.add_header("X-API-Key", clave())
    try:
        with _ABRIDOR.open(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode("utf-8") or "{}")
    except urlerr.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode("utf-8") or "{}")
        except Exception:
            return e.code, {}
    except (urlerr.URLError, OSError):
        return None, {}


def apagado() -> None:
    sys.exit("El puente está apagado: python scripts/flow/puente_flow.py prender")


def encargar(accion: str, datos: dict, esperar_s: float) -> dict | None:
    st, r = llamar("POST", "/api/" + accion, datos, timeout=30)
    if st is None:
        apagado()
    if st == 409 and r.get("sin_foto"):
        # (0.6.1 G3) puente recién prendido: espero la 1.ª foto de la extensión (dice su versión y lo que hay en vuelo) y
        # reintento UNA vez; si no llega, ✗ (nunca se encarga a ciegas)
        print(f"… {accion}: la extensión todavía no mandó su foto a este puente: la espero (hasta {ESPERA_FOTO_S:.0f} s)")
        fin = time.time() + ESPERA_FOTO_S
        while time.time() < fin:
            s2, f = llamar("GET", "/api/estado")
            if s2 is None:
                apagado()
            if s2 == 200 and not f.get("sin_foto"):
                st, r = llamar("POST", "/api/" + accion, datos, timeout=30)
                if st is None:
                    apagado()
                break
            time.sleep(1)
    if st == 409:   # freno de cuenta / pausa sólo-panel / dudoso / sin foto / otra versión: no se encarga
        print(f"✗ {accion}: {r.get('error')}")
        sys.exit(1)
    if st != 202:
        sys.exit(f"El puente contestó {st}: {r.get('error')}")
    v = r.get("extension_vista_s")
    if v is None or v > 20:
        print(f"⚠ la extensión no consulta al puente ({'nunca' if v is None else f'hace {v:.0f} s'}): ¿Chrome abierto con "
              f"la v2 prendida y Flow o el panel abiertos? La tarea espera {VENCE_S:.0f} s.")
    tid = r["task_id"]
    if esperar_s <= 0:
        print("tarea", tid, "en cola")
        return None
    fin = time.time() + esperar_s
    t = r
    while time.time() < fin:
        st, t = llamar("GET", "/api/status/" + tid)
        if st is None:
            sys.exit("El puente se apagó")
        if t.get("estado") in ("hecha", "error", "vencida"):
            return t
        time.sleep(0.5)
    print(f"tarea {tid} sigue «{t.get('estado')}»: puente_flow.py tarea {tid}")
    sys.exit(3)   # 3 = todavía sin respuesta (no es un error de la extensión)


def mostrar(t: dict | None) -> None:
    if not t:
        return
    res = t.get("resultado") or {}
    ok = t.get("estado") == "hecha" and res.get("ok", True)
    corto = {k: v for k, v in res.items() if k not in ("items", "cfg")} if isinstance(res, dict) else res
    print(("✓ " if ok else "✗ ") + t.get("accion", "") + ": " + (t.get("error") or json.dumps(corto, ensure_ascii=False)))
    if not ok:
        sys.exit(1)


def kwargs_fondo() -> dict:
    try:
        sys.path.insert(0, str(RAIZ / "scripts" / "sistema"))
        from sin_ventana import kwargs_sin_ventana   # noqa: E402
        return kwargs_sin_ventana(detach=True)
    except Exception:
        return {"creationflags": 0x08000000 | 0x00000200} if os.name == "nt" else {"start_new_session": True}


def avisar_selectores() -> None:
    a, b = AQUI / "selectores.json", EXT2 / "selectores.json"
    try:
        if json.loads(a.read_text(encoding="utf-8")) != json.loads(b.read_text(encoding="utf-8")):
            print("⚠ extension-v2/selectores.json difiere del vivo (scripts/flow/selectores.json): copialo y recargá la extensión")
    except Exception as e:
        print("⚠ no pude comparar los selectores:", e)


def cmd_prender(a) -> None:
    st, _ = llamar("GET", "/api/health", con_clave=False, timeout=2)
    if st == 200:
        print(f"El puente ya está prendido (127.0.0.1:{PUERTO})")
        return avisar_selectores()
    clave()
    exe = Path(sys.executable)
    pyw = exe.with_name("pythonw.exe")
    cmd = [str(pyw if pyw.exists() else exe), "-I", "-X", "utf8", str(Path(__file__).resolve()), "servidor"]
    with open(LOG_P, "a", encoding="utf-8") as log:
        subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=log, stderr=log, cwd=str(CASA), **kwargs_fondo())
    for _ in range(40):
        time.sleep(0.25)
        st, _ = llamar("GET", "/api/health", con_clave=False, timeout=1)
        if st == 200:
            break
    if st != 200:
        sys.exit(f"No arrancó: mirá {LOG_P}")
    print(f"Puente prendido: 127.0.0.1:{PUERTO} · clave {CLAVE_P} · log {LOG_P}")
    avisar_selectores()


def hhmm(s: str | None) -> str:
    return s[11:16] if s else "  -  "


def hace_min(s: str | None) -> str:
    t = _t(s)
    return f"hace {max(0.0, (datetime.now() - t).total_seconds() / 60):.0f} min" if t else "hace ? min"


def dudosos_de(f: dict) -> list[dict]:
    """Ítems DUDOSOS (su clic pudo salir y no se vieron sus tarjetas). Tipo y hora: el campo `dudoso` de la foto; si
    una extensión vieja no lo trae, se deducen de la fase (img_*/vid_*) y de la hora de envío."""
    out = []
    for it in f.get("items") or []:
        if it.get("estado") != "dudoso":
            continue
        d = it.get("dudoso") or {}
        fase = str(it.get("fase") or "")
        tipo = d.get("tipo") or ("video" if fase.startswith("vid") else "imagen" if fase.startswith("img") else
                                 "video" if it.get("tipo") == "video_aroll" or (it.get("tipo") == "video_broll" and it.get("elegida"))
                                 else "imagen")
        out.append({"etiqueta": it.get("etiqueta") or "", "id": it.get("id") or "?", "tipo": tipo,
                    "desde": d.get("desde") or (it.get("horas") or {}).get("envio_" + tipo),
                    "motivo": d.get("motivo") or it.get("error") or "", "avisado": d.get("avisado")})
    return out


def rechazados_de(f: dict) -> list[dict]:
    """Ítems que Flow rechazó (su tarjeta dice políticas / «no se pudo generar»): la cola siguió sin ellos."""
    out = []
    for it in f.get("items") or []:
        if "rechazo" in it:
            si = bool(it["rechazo"])
        else:   # extensión sin el campo: por la fase o el texto del error
            si = it.get("estado") == "error" and (str(it.get("fase") or "").endswith(("rechazada", "rechazado"))
                                                  or str(it.get("error") or "").startswith("Flow lo rechazó"))
        if si:
            out.append(it)
    return out


def vuelo_de(it: dict) -> dict | None:
    """(27-10 v2i) Qué pasa en Flow con el ítem: el campo `vuelo` de la foto (0.4.1+); con una extensión vieja se deduce
    de estado/fase/atribución (fase «…_enviada» + atribución = sus tarjetas aparecieron; sin atribución = sin confirmar)."""
    if "vuelo" in it:
        return it.get("vuelo")
    fase, est = str(it.get("fase") or ""), it.get("estado")
    if est == "dudoso":
        d = it.get("dudoso") or {}
        return {"que": "sin_confirmar", "tipo": d.get("tipo") or "?", "n": None, "desde": d.get("desde"), "texto": "enviado, sin confirmar"}
    if est == "en curso" and fase.endswith("_enviada"):
        tipo = "imagen" if fase.startswith("img") else "video"
        h = it.get("horas") or {}
        llego = ((it.get("atribucion") or {}).get(tipo))
        return {"que": "generando" if llego else "sin_confirmar", "tipo": tipo, "n": None,
                "desde": h.get("envio_imagen" if tipo == "imagen" else "envio_video"), "texto": "generándose" if llego else "enviado, sin confirmar"}
    return None


def estado_texto(it: dict) -> str:
    """La palabra de la fila: nunca un «en curso» pelado (0.4.1+ manda `estado_texto`)."""
    if it.get("estado_texto"):
        return it["estado_texto"]
    if it.get("estado") != "en curso":
        return str(it.get("estado") or "")
    v = vuelo_de(it)
    fase = str(it.get("fase") or "")
    return v["texto"] if v else {"img_lista": "listo, falta elegir", "vid_lista": "listo, bajando", "elegida": "imagen elegida, falta el video"}.get(fase, "preparando (no salió nada)")


def en_flow(f: dict, accion: str) -> str:
    """La misma frase que el registro (CF.enFlowTexto): qué sigue/quedó generándose en Flow."""
    gen, sin = [], []
    for it in f.get("items") or []:
        v = vuelo_de(it)
        if v:
            (gen if v.get("que") == "generando" else sin).append((it["id"], v))
    partes = []
    if gen:
        lst = ", ".join(f"{i} ({v.get('tipo')}{' ×' + str(v['n']) if v.get('n') else ''}, enviad{'a' if v.get('tipo') == 'imagen' else 'o'} {hhmm(v.get('desde')).strip()})" for i, v in gen)
        varios = len(gen) > 1
        partes.append(f"en Flow se sigue{'n' if varios else ''} generando {lst}: " + (("los sigo mirando y los bajo" if varios else "lo sigo mirando y lo bajo") if accion == "pausa"
                                                                                          else ("los tomo al seguir" if varios else "lo tomo al seguir")))
    partes += [f"⚠ no sé si {i} salió (clic {hhmm(v.get('desde')).strip()}): mirá Flow" for i, v in sin]
    return " · ".join(partes) if partes else "no quedó nada generándose"


def lineas_en_flow(f: dict, sangria: str = "   ") -> list[str]:
    """«En Flow: …» + el rastro del freno de cuenta + el último VISTAZO a la grilla con la corrida frenada (0.4.1+)."""
    run = f.get("run") or {}
    out = [f"{sangria}En Flow: {en_flow(f, 'pausa' if run.get('estado') == 'pausa' and not run.get('cortado') else 'frenada')}"]
    ra = (f.get("freno_cuenta") or {}).get("rastro")
    if ra:
        out.append(f"{sangria}Rastro: {ra}")
    vz = run.get("vistazo") or {}
    for i, t in (vz.get("items") or {}).items():
        out.append(f"{sangria}Vistazo {str(vz.get('t') or '')[11:19]} (sin tocar nada): {i}: {t}")
    return out


def fin_lista(r: dict) -> str:
    """Espejo de CF.finLista: «✓ LISTA TERMINADA BIEN · N ítems · M clips» o «⚠ LISTA TERMINADA CON FALLAS · …»."""
    ids = lambda xs: ", ".join([x if isinstance(x, str) else x.get("id", "?") for x in xs][:4]) + ("…" if len(xs) > 4 else "")
    cf, rech = r.get("con_fallas") or [], r.get("rechazados") or []
    errs = [e for e in r.get("errores") or [] if e.get("id") not in rech]
    fallas = []
    if cf:
        fallas.append(f"{len(cf)} con fallas (" + " · ".join(f"{x['id']}: {x.get('motivo', '')}" for x in cf[:3]) + ("…" if len(cf) > 3 else "") + ")")
    if rech:
        fallas.append(f"{len(rech)} rechazados por Flow ({ids(rech)})")
    if errs:
        fallas.append(f"{len(errs)} con error ({ids(errs)})")
    for k, que in (("dudosos", "dudosos"), ("parados", "parados"), ("invalidos", "no sirven"), ("esperan", "esperan elección"),
                   ("en_curso", "sin terminar"), ("pendientes", "sin enviar")):
        if r.get(k):
            fallas.append(f"{len(r[k])} {que} ({ids(r[k])})")
    cola = f" · {r.get('clips', 0)} clips" + (f" · {r['minutos']} min" if r.get("minutos") else "")
    n = len(r.get("listos") or [])
    return (f"⚠ LISTA TERMINADA CON FALLAS · {n - len(cf)} bien · " + " · ".join(fallas) + cola) if fallas else f"✓ LISTA TERMINADA BIEN · {n} ítem{'' if n == 1 else 's'}{cola}"


def alertas(f: dict) -> list[str]:
    """Lo que FRENA o espera a Leandro, para imprimir ARRIBA de todo. Vacío = nada que avisar."""
    out = []
    run = f.get("run") or {}
    fc = f.get("freno_cuenta")
    if fc:
        t = fc.get("t")
        out.append(f"⛔ FRENO DE CUENTA ({t[11:19] if t else '?'}, {hace_min(t)}): {fc.get('motivo') or 'aviso de Flow'}")
        out.append(f"   Texto exacto de Flow: «{fc.get('texto') or '(sin texto)'}»" + (f" · ítem {fc['item']}" if fc.get("item") else ""))
        out.append("   Desafío de Google o costo ≠ 0: Seguir SÓLO Leandro, desde el panel (después de mirar Flow); Claude nunca"
                   " resuelve ni esquiva un desafío. `empezar`/`seguir` del puente se rechazan.")
        out += lineas_en_flow(f)   # (27-10 v2i) qué quedó en Flow
    if f.get("solo_panel"):
        out.append(f"⏸ PAUSA SÓLO PANEL: {f['solo_panel']}")
        out.append("   La puso Leandro (su Pausa, depuración cancelada) o es de políticas / suena a cuenta: Seguir SÓLO Leandro,"
                   " desde el panel. `empezar`/`seguir` del puente se rechazan.")
        if not fc:
            out += lineas_en_flow(f)
    elif run.get("estado") == "pausa" and not run.get("cortado") and not fc:
        out.append(f"⏸ PAUSA: {run.get('msg') or '(sin motivo)'}")
        out.append("   La levanta Claude con `seguir` (después de mirar `estado` y, si hace falta, Flow) o Leandro en el panel.")
        out += lineas_en_flow(f)
    li = run.get("limite") or {}
    if li and not fc:   # 27-10 v2j: el «límite de uso» de Flow = impedimento TEMPORAL (espera y reintenta sola)
        tipos = li.get("tipos") or {}   # 27-10 v2k: uno POR TIPO (imagen / video); la 0.5.0 manda uno solo, sin «tipos»
        for t in ([tipos[k] for k in ("imagen", "video") if tipos.get(k)] or [li]):
            que = {"imagen": " · IMÁGENES", "video": " · VIDEOS"}.get(t.get("tipo") or "", "")
            out.append(f"⏳ LÍMITE DE FLOW{que} (no es freno): «{t.get('texto') or t.get('s') or ''}» desde {str(t.get('desde') or '')[11:19]}"
                       f" · reintento a las {str(t.get('hasta') or '')[11:16]} (intento {t.get('k') or 1})"
                       + (f" · ítem {t['item']}" if t.get("item") else ""))
        if tipos:   # (0.6.1 G1, revisión H2 + RB M1) FRENO TOTAL: un límite de cualquier tipo frena los dos; al vencer, UNA prueba
            out.append("   No manda nada nuevo, ni imágenes ni videos (un límite de cualquier tipo frena los dos); al vencer, UN envío de prueba"
                       " y nada más hasta que termine. Lo que ya genera se mira y se baja."
                       " No hace falta tocar nada (si no se va en ~50 min, pausa normal).")
        else:
            out.append("   No manda nada nuevo; lo que ya genera se mira y se baja. No hace falta tocar nada (si no se va en ~50 min, pausa normal).")
    du = dudosos_de(f)
    if du:
        out.append(f"❓ DUDOSOS ({len(du)}): un dudoso (de imagen o de video) frena todo envío nuevo: imágenes y videos. Hasta que "
                   "se resuelve (Leandro en el panel, o Claude: `alternar <id>` = saltear · `reintentar <id>` = reenviar SÓLO si "
                   "al mirar Flow no salió nada) o sus tarjetas llegan solas; nunca por tiempo.")
        for d in du:
            out.append(f"   {d['etiqueta']:<5} {d['id'][:34]:<34} {d['tipo']:<6} {hace_min(d['desde'])} · {d['motivo'][:120]}"
                       + (f" · venció su espera, avisado {hhmm(d['avisado'])}" if d.get("avisado") else ""))
    re_ = rechazados_de(f)
    if re_:
        out.append(f"✗ RECHAZADOS por Flow ({len(re_)}): la cola siguió; no se reenvían solos. Reintentar o saltear: SÓLO Leandro, desde el panel.")
        for it in re_:
            out.append(f"   {it.get('etiqueta') or '':<5} {str(it.get('id') or '?')[:34]:<34} {str(it.get('error') or '')[:140]}")
    return out


def cmd_estado(a) -> None:
    st, f = llamar("GET", "/api/estado")
    if st is None:
        apagado()
    if st != 200:
        sys.exit(f"El puente contestó {st}: {f.get('error')}")
    if a.json:
        print(json.dumps(f, ensure_ascii=False, indent=1))
        return
    for linea in ([] if f.get("sin_foto") else alertas(f)):   # ARRIBA de todo: frenos, pausas, dudosos, rechazados
        print(linea)
    pu = f.get("puente", {})
    v = pu.get("extension_vista_s")
    print(f"Puente ✓ · extensión {'nunca vista' if v is None else f'vista hace {v:.0f} s'} · tareas en cola {pu.get('tareas_en_cola', 0)}")
    if f.get("sin_foto"):
        print("Sin foto todavía: la extensión no mandó su estado (¿Chrome abierto con la v2?)")
        return
    disco, ver = version_disco(), f.get("version")
    if disco and ver and disco != ver:   # 27-10 v2g: el código del disco cambió y Chrome sigue con el viejo
        print(f"⚠ la extensión en Chrome es v{ver} y en el disco v{disco}: puente_flow.py recargar")
    for linea in (PC.avisos_estado(f) if PC else []):   # 0.6.0 (v2l): ¿Chrome corre OTRA carpeta?
        print(linea)
    rc = f.get("recarga") or {}
    if rc.get("estado") == "hecha" and rc.get("hecha"):
        print(f"Última recarga: {str(rc['hecha'].get('hora') or '')[11:19]} (v{rc.get('de')} → v{rc['hecha'].get('version')})")
    li, run, cfg = f.get("lista") or {}, f.get("run") or {}, f.get("cfg") or {}
    if li:
        print(f"Lista: {li.get('origen')} {li.get('tanda') or li.get('corrida') or ''} · {li.get('items')} ítems"
              + (f" · pieza {li['pieza']}" if li.get("pieza") else "") + f" · a la vez {cfg.get('aLaVez') or 3}"
              + f" · bajar videos: {'sí' if cfg.get('bajarVideos') else 'no (los bajás vos)'}")   # 0.6.1 (v2q)
    msg = run.get("msg") or ""
    r0 = f.get("resumen") or {}
    if run.get("estado") == "terminado" and r0.get("final") and not msg.startswith(("✓", "⚠")):   # (27-10 v2i) extensión vieja
        msg = fin_lista(r0)
    print(f"Estado: {run.get('estado', 'inactivo')}" + (" (CORTADO: recargá la pestaña de Flow)" if run.get("cortado") else "")
          + (f" — {msg}" if msg else ""))
    # (27-10 v2i) qué pasa en Flow: siempre que algo vuela o la corrida está parada (si las alertas de arriba no lo dijeron)
    ya = bool(f.get("freno_cuenta") or f.get("solo_panel") or (run.get("estado") == "pausa" and not run.get("cortado")))
    vuela = any(vuelo_de(it) for it in f.get("items") or [])
    if not ya and (vuela or run.get("estado") in ("frenado",) or run.get("cortado")):
        for linea in lineas_en_flow(f, ""):
            print(linea)
    if f.get("necesita_mano"):
        print("⚠ NECESITA LA MANO:", f["necesita_mano"])
    ce = bool(f.get("claude_elige"))
    print(f"Claude elige: {'sí' if ce else 'no'}")
    ops = (f.get("opciones") or {}).get("items") or []
    if ops:
        print("Esperan elección: " + ", ".join(f"{o['etiqueta']} ({o['id']}, 1-{o['n']})" for o in ops)
              + (" → puente_flow.py elegir <id> <n>" if ce else " → elige Leandro (❤ en Flow o el número en el panel)"))
    for it in f.get("items") or []:
        h = it.get("horas") or {}
        env = h.get("envio_video") or h.get("envio_imagen")
        lis = h.get("videos_listos") or h.get("imagenes_listas")
        ef = it.get("en_flow") if not h.get("bajado") else None   # 0.6.1 (v2q): listo en Flow, sin bajar (los baja Leandro)
        print(f"  {it['etiqueta']:<5} {it['id'][:34]:<34} {estado_texto(it):<22} envío {hhmm(env)} listo {hhmm(lis)} "
              + (f"en Flow · {ef.get('n') or '?'} videos (los bajás vos)" if ef else f"bajado {hhmm(h.get('bajado'))} · {len(it.get('variantes') or [])} clips")
              + (f" · ⚠ {it['error']}" if it.get("error") else "") + (" · DUDOSO" if it.get("ambiguo") else ""))
    r = f.get("resumen")
    if r:
        print(f"Resumen{' final' if r.get('final') else ''}: {len(r.get('listos', []))} listos · {len(r.get('errores', []))} con error · "
              f"{len(r.get('esperan', []))} esperan · {r.get('clips', 0)} clips" + (f" · {r['minutos']} min" if r.get("minutos") else ""))
    for l in (f.get("log") or [])[-12:]:   # (27-10 v2i) 5 era poco: freno+FRENÉ+Seguir+freno+FRENÉ tapaban el «Imagen enviada» (caso 13:14)
        print("  |", l)


def _t(s: str | None) -> datetime | None:
    try:
        return datetime.strptime(s, "%Y-%m-%d %H:%M:%S") if s else None
    except ValueError:
        return None


def _min(a: datetime | None, b: datetime | None) -> float | None:
    return round((b - a).total_seconds() / 60, 1) if a and b else None


def items_de_manifiestos(p: Path, pieza: str | None) -> list[dict]:
    if p.is_file():
        archivos = [p]
    elif (p / "_flow" / "extension").is_dir():   # una tanda (cola): un manifiesto por ítem
        archivos = [x for x in sorted((p / "_flow" / "extension").glob("*.json")) if not x.name.startswith("_")]
    elif p.is_dir():                                # lista pegada: el manifiesto de la corrida más nueva
        archivos = sorted(p.glob("_cola-flow-*.json"))[-1:] or sorted(p.rglob("_cola-flow-*.json"))[-1:]
    else:
        sys.exit(f"No existe {p}")
    out = []
    for x in archivos:
        d = json.loads(x.read_text(encoding="utf-8"))
        for it in d.get("items") if isinstance(d.get("items"), list) else [d]:
            if pieza and it.get("pieza") not in (None, pieza) and not str(it.get("id", "")).startswith(pieza + "-"):
                continue
            out.append(it)
    return out


def cmd_tiempos(a) -> None:
    if a.que:
        p = Path(a.que)
        items = items_de_manifiestos(p if p.is_absolute() else Path(a.raiz or DOWNLOADS) / p, a.pieza)
    else:
        st, f = llamar("GET", "/api/estado")
        if st is None:
            apagado()
        items = f.get("items") or []
    filas, ini, fin, serie, clips = [], [], [], 0.0, 0
    for it in items:
        h = it.get("horas") or {}
        t0, tf = _t(h.get("inicio")), _t(h.get("fin") or h.get("bajado"))
        env = _t(h.get("envio_video") or h.get("envio_imagen"))
        lis = _t(h.get("videos_listos") or h.get("imagenes_listas"))
        img = _min(_t(h.get("envio_imagen")), _t(h.get("imagenes_listas")))
        eleg = _min(_t(h.get("imagenes_listas")), _t(h.get("elegida")))
        n = len(it.get("variantes") or [])
        if t0:
            ini.append(t0)
        if tf:
            fin.append(tf)
        if t0 and tf:
            serie += (tf - t0).total_seconds() / 60
        clips += n
        filas.append((it.get("id", "?")[:34], img, eleg, _min(env, lis), _min(lis, _t(h.get("bajado"))), _min(t0, tf), n))
    if not filas:
        sys.exit("No hay ítems con horas")
    print(f"{'ítem':<34} {'img→lista':>9} {'elección':>9} {'envío→listo':>11} {'listo→bajado':>12} {'total':>6} clips")
    f_ = lambda v: f"{v:.1f}" if v is not None else "-"
    for r in filas:
        print(f"{r[0]:<34} {f_(r[1]):>9} {f_(r[2]):>9} {f_(r[3]):>11} {f_(r[4]):>12} {f_(r[5]):>6} {r[6]:>5}")
    if ini and fin:
        reloj = (max(fin) - min(ini)).total_seconds() / 60
        print(f"Reloj: {reloj:.1f} min de punta a punta · {clips} clips → {reloj / clips:.2f} min por clip" if clips else f"Reloj: {reloj:.1f} min")
        print(f"En serie (suma ítem por ítem): {serie:.1f} min · minutos en min, de las horas de envío/listo/bajada del manifiesto")


def _norm_prompt(s) -> str:
    return " ".join(str(s or "").split()).casefold()


def enflow_de_manifiestos(base: Path, cp: Path, items: list, est: dict, ya: dict) -> dict:
    """(0.6.1 G2) {id: en_flow} de los manifiestos <T>/_flow/extension/<id>.json de ítems «listo en Flow» (bajar videos: no)
    que estado.json no conoce y sin archivos. El manifiesto trae los prompts con que salió: si la cola pide otro, ese video ya
    no es el pedido (no se repone). Un manifiesto SIN prompts (anterior a G2) vale sólo si es más nuevo que cola.json."""
    d = base / "_flow" / "extension"
    if not d.is_dir():
        return {}
    por_id = {str(i.get("id")): i for i in items}
    t_cola = cp.stat().st_mtime if cp.exists() else 0
    out, no = {}, []
    for f in sorted(d.glob("*.json")):
        if f.name.startswith("_"):
            continue
        try:
            m = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(m, dict):
            continue
        k = str(m.get("id") or f.stem)
        ef = m.get("en_flow")
        if not isinstance(ef, dict) or k not in por_id or k in est or k in ya or m.get("variantes"):
            continue
        it = por_id[k]
        if "prompt_video" in m or "prompt_imagen" in m:
            if (_norm_prompt(m.get("prompt_video")), _norm_prompt(m.get("prompt_imagen"))) != (_norm_prompt(it.get("prompt_video")), _norm_prompt(it.get("prompt_imagen"))):
                no.append(f"{k} (cambió el prompt)")
                continue
        elif f.stat().st_mtime < t_cola:
            no.append(f"{k} (manifiesto sin prompts, más viejo que cola.json)")
            continue
        out[k] = ef
    if no:
        print(f"· {len(no)} manifiesto(s) «listo en Flow» que NO repongo (quedan pendientes: se generan de nuevo): {', '.join(no)[:400]}")
    return out


def cmd_cola(a) -> None:
    t = Path(a.tanda)
    base = t if t.is_absolute() else DOWNLOADS / a.tanda
    cp = base / "_flow" / "cola.json"
    if not cp.exists():
        sys.exit(f"No existe {cp}")
    datos = {"cola": json.loads(cp.read_text(encoding="utf-8")), "pieza": a.pieza or "", "reemplazar": a.reemplazar}
    if a.estado:
        ep = base / "_flow" / "estado.json"
        est: dict = {}
        if ep.exists():
            e = json.loads(ep.read_text(encoding="utf-8"))
            est = e.get("items", e) if isinstance(e, dict) else {}
            est = est if isinstance(est, dict) else {}
        else:
            print(f"(sin {ep}: cargo sin estado)")
        # (T2-bis 28-10) lo que YA está en <T>/*/_variantes/ y estado.json no tiene (registrar_bajadas.py no corrió desde esa
        # bajada) se carga «en disco»: sin esto `--estado` lo dejaba pendiente y la extensión lo REGENERABA (H29 c6: 11 de 12)
        items_c = [i for i in datos["cola"].get("items") or [] if isinstance(i, dict)]
        ids = {str(i.get("id")) for i in items_c if not a.pieza or i.get("pieza") == a.pieza}
        # (0.6.1 G2) sólo lo que estado.json NO conoce (registrar_bajadas.py no corrió desde esa bajada). Un ítem que elegir.py dejó en
        # «fallo» (+ regenerar) tiene sus archivos en _variantes/ y TIENE que regenerarse: no se completa — salvo que haya archivos
        # NUEVOS (no listados en su `variantes`: ya se regeneró y no se registró), como haría registrar_bajadas.py
        faltan: dict = {}
        for f in sorted(base.glob("*/_variantes/*")):
            m = re.match(r"(.+?)__v(\d+)\.\w+$", f.name)
            if m and m.group(1) in ids:
                faltan.setdefault(m.group(1), []).append(f"Downloads/{base.name}/{f.parent.parent.name}/_variantes/{f.name}")
        sigue_fallo = []
        no_regen: dict = {}
        for k in list(faltan):
            e0 = est.get(k)
            if e0 is None:
                continue
            if isinstance(e0, dict) and e0.get("estado") not in ("bajado", "elegido") and e0.get("regenerar") is False:
                # (0.6.1 fusión G, revisión RC F2) elegir.py ya decidió NO regenerarlo (3 intentos): la extensión no lee `regenerar`,
                # así que «en disco» como en la base (si no, se generaba por 4.ª vez)
                no_regen[k] = faltan.pop(k)
                continue
            viejas = {Path(str(v)).name for v in e0.get("variantes") or []} if isinstance(e0, dict) else set()
            if not isinstance(e0, dict) or e0.get("estado") in ("bajado", "elegido") or not viejas \
                    or not {Path(v).name for v in faltan[k]} - viejas:
                if isinstance(e0, dict) and e0.get("estado") not in ("bajado", "elegido"):
                    sigue_fallo.append(k)
                del faltan[k]
        if faltan:
            print(f"⚠ {len(faltan)} ítem(s) con archivos en _variantes/ que {ep.name} no tiene: los cargo «en disco» (no se regeneran). "
                  f"Para dejarlo asentado: registrar_bajadas.py {base.name} · {', '.join(sorted(faltan))[:400]}")
            for k, vs in faltan.items():
                est[k] = {**(est.get(k) or {}), "estado": "bajado", "variantes": vs}
        if sigue_fallo:
            print(f"· {len(sigue_fallo)} ítem(s) que {ep.name} tiene en «{'/'.join(sorted({str(est[k].get('estado')) for k in sigue_fallo}))}» con sus "
                  f"archivos en _variantes/: quedan como dice {ep.name} (si piden regenerar, se regeneran) · {', '.join(sorted(sigue_fallo))[:300]}")
        if no_regen:
            print(f"· {len(no_regen)} ítem(s) en «fallo» que elegir.py ya no regenera (regenerar: no, 3 intentos): los cargo «en disco» "
                  f"(no se generan de nuevo; decide Leandro) · {', '.join(sorted(no_regen))[:300]}")
            for k, vs in no_regen.items():
                est[k] = {**(est.get(k) or {}), "estado": "bajado", "variantes": vs}
        # (0.6.1 G2) «listo en Flow» (bajar videos: no) no deja archivos: su rastro es el manifiesto <T>/_flow/extension/<id>.json
        # con `en_flow`. Sin esto, tras un `reemplazar`/Vaciar/otra máquina, `--estado` lo dejaba pendiente y se GENERABA DE NUEVO
        en_flow = enflow_de_manifiestos(base, cp, items_c, est, faltan)
        if en_flow:
            print(f"⚠ {len(en_flow)} ítem(s) LISTOS EN FLOW sin bajar (manifiesto de la extensión): no se generan de nuevo; están en "
                  f"Flow: los baja Leandro de ahí · {', '.join(sorted(en_flow))[:400]}")
            for k, ef in en_flow.items():
                est[k] = {**(est.get(k) or {}), "estado": "en flow", "en_flow": ef}
        if ep.exists() or faltan or en_flow:
            datos["estado"] = est
    mostrar(encargar("cargar_cola", datos, a.esperar))


def leer_texto(arch: str) -> str:
    return sys.stdin.read() if arch == "-" else Path(arch).read_text(encoding="utf-8")


def cmd_broll(a) -> None:
    mostrar(encargar("cargar_broll", {"texto": leer_texto(a.archivo), "carpeta": a.carpeta or "", "producto": a.producto,
                                      "modeloImagen": a.modelo_imagen, "reemplazar": a.reemplazar}, a.esperar))


def cmd_ugc(a) -> None:
    datos = {"texto": leer_texto(a.archivo), "carpeta": a.carpeta or "", "producto": a.producto, "modo": a.modo,
             "reemplazar": a.reemplazar}
    if a.subir:
        p = Path(a.subir)
        b = p.read_bytes()
        if len(b) > 15e6:
            sys.exit("La imagen pesa más de 15 MB")
        datos["subida"] = {"nombre": p.name, "mime": mimetypes.guess_type(p.name)[0] or "image/png",
                           "b64": base64.b64encode(b).decode()}
    elif a.imagen:
        datos["imagen"] = a.imagen
    mostrar(encargar("cargar_ugc", datos, a.esperar))


def rango(s: str | None):
    if not s:
        return None
    x, _, y = s.replace(",", ".").partition("-")
    return [float(x), float(y or x)]


def cmd_ajustes(a) -> None:
    d = {}
    if a.a_la_vez is not None:
        d["a_la_vez"] = a.a_la_vez
    if a.pausa_envio:
        d["pausa_envio"] = rango(a.pausa_envio)
    if a.pausa_accion:
        d["pausa_accion"] = rango(a.pausa_accion)
    for k in ("modelo_imagen", "modelo_video", "producto", "pieza"):
        if getattr(a, k) is not None:
            d[k] = getattr(a, k)
    if a.avisos is not None:
        d["avisos"] = a.avisos == "si"
    if a.bajar_videos is not None:   # 0.6.1 (v2q)
        d["bajar_videos"] = a.bajar_videos == "si"
    if not d:
        sys.exit("Nada para ajustar")
    mostrar(encargar("ajustes", d, a.esperar))


def version_disco() -> str | None:
    try:
        return json.loads((EXT2 / "manifest.json").read_text(encoding="utf-8")).get("version")
    except Exception:
        return None


def chequear_extension() -> list[str]:
    """27-10 v2g: antes de recargar, que lo del disco CARGUE (un error deja la extensión muerta en chrome://extensions)."""
    malos = []
    for n in ("manifest.json", "selectores.json", "selectores-v2.json"):
        try:
            json.loads((EXT2 / n).read_text(encoding="utf-8"))
        except Exception as e:
            malos.append(f"{n}: {e}")
    node = shutil.which("node")
    for js in sorted(EXT2.glob("*.js")):
        if not node:
            malos.append("sin node para `node --check` (instalalo o usá --sin-chequeo)")
            break
        p = subprocess.run([node, "--check", str(js)], capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=60, creationflags=0x08000000 if os.name == "nt" else 0)
        if p.returncode:
            err = [x for x in (p.stderr or p.stdout or "").strip().splitlines() if x.strip()]
            malos.append(f"{js.name}: {err[-1] if err else 'node --check falló'}")
    try:
        if json.loads((AQUI / "selectores.json").read_text(encoding="utf-8")) != json.loads((EXT2 / "selectores.json").read_text(encoding="utf-8")):
            print("⚠ extension-v2/selectores.json difiere del vivo (scripts/flow/selectores.json): se recarga igual")
    except Exception:
        pass
    return malos


def cmd_recargar(a) -> None:
    if not a.sin_chequeo:
        malos = chequear_extension()
        if malos:
            print("✗ recargar: lo del disco no cargaría (no recargo):\n  " + "\n  ".join(malos))
            sys.exit(2)
    disco = version_disco()
    t = encargar("recargar", {}, 30)
    res = (t or {}).get("resultado") or {}
    if not t or t.get("estado") != "hecha" or not res.get("ok", True):
        return mostrar(t)
    tid, de = t.get("task_id"), res.get("de")
    print(f"… recargando la extensión (v{de}); F5 en {res.get('pestanas', 0)} pestaña(s) de Flow")
    fin = time.time() + max(5.0, a.esperar)
    while time.time() < fin:
        time.sleep(1)
        st, f = llamar("GET", "/api/estado")
        if st is None:
            sys.exit("El puente se apagó")
        rc = (f or {}).get("recarga") or {}
        if rc.get("task") == tid and rc.get("estado") == "hecha" and rc.get("hecha"):
            h = rc["hecha"]
            v = (f.get("puente") or {}).get("extension_vista_s")
            print(f"✓ recargada: v{de} → v{h.get('version')} · F5 en {h.get('pestanas', 0)} pestaña(s) de Flow · "
                  f"extensión vista hace {0 if v is None else v:.0f} s")
            if disco and h.get("version") != disco:
                print(f"⚠ cargó v{h.get('version')} pero el disco dice v{disco}: ¿otra carpeta cargada en chrome://extensions?")
            print("  Empezar / Seguir: Claude (`puente_flow.py empezar|seguir`, mirando antes `estado`) o Leandro en el panel.")
            return
    print(f"✗ recargar: la extensión no volvió en {a.esperar:.0f} s. Mirá chrome://extensions (¿un error en el código?) "
          f"y `puente_flow.py estado`.")
    sys.exit(1)


def cmd_subir(a) -> None:
    p = Path(a.archivo)
    if not p.is_absolute():
        p = (Path.cwd() / p) if (Path.cwd() / p).exists() else DOWNLOADS / p
    try:
        rel = p.resolve().relative_to(DOWNLOADS.resolve()).as_posix()
    except ValueError:
        rel = str(p)
    _, err, _ = ruta_subible(rel, llamar("GET", "/api/estado")[1])
    if err and "lista blanca" not in err:   # la lista blanca la decide el puente (409), con la cola que tiene cargada
        print(f"✗ subir: {err}")
        sys.exit(1)
    nombre = a.nombre or p.name
    if not Path(nombre).suffix:
        nombre += p.suffix
    mostrar(encargar("subir", {"ruta": rel, "nombre": nombre}, a.esperar))


def main() -> None:
    # 27-10: consola cp1252 + «⚠/✗» = UnicodeEncodeError (la tarea ya quedó encargada y el «✗ … sólo el panel» no se ve)
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Puente local Claude ↔ extensión Cola Flow v2 (127.0.0.1:%d)" % PUERTO)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def con_espera(p):
        p.add_argument("--esperar", type=float, default=30, help="segundos de espera del resultado (0 = no espera)")
        return p

    sub.add_parser("servidor", help="corre el puente en primer plano")
    sub.add_parser("prender", help="prende el puente en segundo plano, sin ventana")
    sub.add_parser("apagar")
    sub.add_parser("clave", help="muestra la clave (para pegarla en Avanzado si no se empareja sola)")
    p = sub.add_parser("estado")
    p.add_argument("--json", action="store_true")
    p = con_espera(sub.add_parser("cola", help="carga Downloads/<T>/_flow/cola.json"))
    p.add_argument("tanda")
    p.add_argument("--pieza")
    p.add_argument("--estado", action="store_true", help="también <T>/_flow/estado.json (lo ya bajado no se regenera)")
    p.add_argument("--reemplazar", action="store_true")
    for nombre in ("broll", "ugc"):
        p = con_espera(sub.add_parser(nombre))
        p.add_argument("archivo", help="txt con los bloques ('-' = entrada estándar)")
        p.add_argument("--carpeta", help="p. ej. H29/ad2 (si no: COLA-FLOW/<fecha_hora>)")
        p.add_argument("--producto", choices=["auto", "siempre", "nunca"], default="auto")
        p.add_argument("--reemplazar", action="store_true", help="si hay una cola de tanda cargada")
        if nombre == "broll":
            p.add_argument("--modelo-imagen", dest="modelo_imagen")
        else:
            g = p.add_mutually_exclusive_group()
            g.add_argument("--imagen", help="nombre de la imagen del sujeto en Flow")
            g.add_argument("--subir", help="foto del sujeto: la extensión la sube a Flow")
            p.add_argument("--modo", choices=["Ingredientes", "Fotogramas"], default="Ingredientes")
    for nombre in ("empezar", "pausa", "seguir", "frenar"):
        con_espera(sub.add_parser(nombre))
    p = con_espera(sub.add_parser("elegir"))
    p.add_argument("item")
    p.add_argument("n", type=int)
    p.add_argument("--de-leandro", action="store_true",
                   help="27-10 v2j: la eligió LEANDRO (lo dijo en el chat): va con «Claude elige» apagado, como el número del panel")
    p = con_espera(sub.add_parser("alternar", help="como el clic en la fila: pendiente ↔ saltear, o volver a pendiente · un DUDOSO = saltear"))
    p.add_argument("item")
    p = con_espera(sub.add_parser("reintentar", help="un DUDOSO: la extensión mira Flow y lo reenvía SÓLO si no salió nada"))
    p.add_argument("items", nargs="*")
    p.add_argument("--fallados", action="store_true", help="todos los con error / parados / inválidos (los RECHAZADOS por Flow no: los reintenta Leandro)")
    p.add_argument("--todo", action="store_true", help="b-roll: también la imagen (si no, sólo el video)")
    p.add_argument("--de-nuevo", dest="de_nuevo", action="store_true",
                   help="0.6.1 G2: con --todo, un «listo en Flow» se genera DE NUEVO (sólo si Leandro lo pide; sin esto se niega)")
    p = con_espera(sub.add_parser("ajustes"))
    p.add_argument("--a-la-vez", dest="a_la_vez", type=int, choices=[1, 2, 3])
    p.add_argument("--pausa-envio", dest="pausa_envio", help="desde-hasta en s, p. ej. 8-25")
    p.add_argument("--pausa-accion", dest="pausa_accion", help="desde-hasta en s, p. ej. 1.2-3.5")
    p.add_argument("--modelo-imagen", dest="modelo_imagen")
    p.add_argument("--modelo-video", dest="modelo_video")
    p.add_argument("--producto", choices=["auto", "siempre", "nunca"])
    p.add_argument("--pieza")
    p.add_argument("--avisos", choices=["si", "no"])
    p.add_argument("--bajar-videos", dest="bajar_videos", choices=["si", "no"],
                   help="0.6.1: la extensión baja los videos (APAGADO por defecto: quedan en Flow y los baja Leandro)")
    p = sub.add_parser("tiempos", help="minutos por ítem y por clip (manifiestos o el estado en vivo)")
    p.add_argument("que", nargs="?", help="tanda (H29), carpeta de la lista pegada o un manifiesto .json")
    p.add_argument("--pieza")
    p.add_argument("--raiz", help="carpeta base (default: Downloads)")
    p = sub.add_parser("tarea")
    p.add_argument("task_id")
    p = sub.add_parser("recargar", help="la extensión relee sus archivos del disco + F5 de Flow (sólo sin nada en vuelo)")
    p.add_argument("--esperar", type=float, default=60, help="segundos que espera a que vuelva (default 60)")
    p.add_argument("--sin-chequeo", dest="sin_chequeo", action="store_true", help="no correr JSON + node --check antes")
    p = sub.add_parser("subir", help="sube una imagen (Downloads/AVATARS/ o la carpeta de la tanda) al proyecto abierto")
    p.add_argument("archivo")
    p.add_argument("--nombre", help="nombre con el que se sube (default: el del archivo)")
    p.add_argument("--esperar", type=float, default=120, help="segundos de espera del resultado (default 120)")
    if PC:   # 0.6.0 (v2l): mirar · captura · pestanas · f5 · enfocar · abrir
        PC.agregar(sub, con_espera)
    a = ap.parse_args()
    if PC and PC.maneja(a.cmd):
        return PC.correr(a, sys.modules[__name__])

    if a.cmd == "servidor":
        return servidor()
    if a.cmd == "prender":
        return cmd_prender(a)
    if a.cmd == "clave":
        print(clave())
        return
    if a.cmd == "apagar":
        st, r = llamar("POST", "/api/apagar", {})
        print("Puente apagado" if st == 200 else "El puente ya estaba apagado" if st is None else f"{st}: {r.get('error')}")
        return
    if a.cmd == "estado":
        return cmd_estado(a)
    if a.cmd == "tiempos":
        return cmd_tiempos(a)
    if a.cmd == "tarea":
        st, t = llamar("GET", "/api/status/" + a.task_id)
        if st is None:
            apagado()
        print(json.dumps(t, ensure_ascii=False, indent=1))
        return
    if a.cmd == "cola":
        return cmd_cola(a)
    if a.cmd == "broll":
        return cmd_broll(a)
    if a.cmd == "ugc":
        return cmd_ugc(a)
    if a.cmd == "ajustes":
        return cmd_ajustes(a)
    if a.cmd == "recargar":
        return cmd_recargar(a)
    if a.cmd == "subir":
        return cmd_subir(a)
    if a.cmd == "elegir":
        return mostrar(encargar("elegir", {"item": a.item, "n": a.n, **({"de_leandro": True} if a.de_leandro else {})}, a.esperar))
    if a.cmd == "alternar":
        return mostrar(encargar("alternar", {"item": a.item}, a.esperar))
    if a.cmd == "reintentar":
        if not a.items and not a.fallados:
            sys.exit("¿Cuáles? ids o --fallados")
        return mostrar(encargar("reintentar", {"items": a.items, "fallados": a.fallados, "todo": a.todo, "de_nuevo": a.de_nuevo}, a.esperar))
    mostrar(encargar(a.cmd, {}, a.esperar))   # empezar · pausa · seguir · frenar


if __name__ == "__main__":
    main()
