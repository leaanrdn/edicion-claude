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
  python scripts/flow/puente_flow.py elegir bf-01-mujer-cocina 2   # SÓLO con «Claude elige» prendido (estándar: no)
  python scripts/flow/puente_flow.py claude-elige si|no   # 0.7.2.16 (Leandro 12-11 «claude hace todo»): lo prende o apaga Claude (queda en el registro)
  python scripts/flow/puente_flow.py elegir bf-01-mujer-cocina 2 --de-leandro   # 27-10 v2j: la elección de LEANDRO dicha en el chat («P02 la 2») = el número del panel
  python scripts/flow/puente_flow.py reintentar ID [ID…] | --fallados  [--todo = también la imagen] [--de-nuevo = un «listo en Flow», sólo si Leandro lo pide] [--no-salio = dudoso tras F5 que VISTE que no salió, 0.7.2.34]   # un RECHAZADO por Flow, no: lo reintenta Leandro en el panel · un DUDOSO: sólo si al mirar Flow no salió nada
  python scripts/flow/puente_flow.py ver ID [N]                    # 13-11: centra en Flow las candidatas de ID (la del medio o la N; sin clic) → después `captura`
  python scripts/flow/puente_flow.py alternar ID                   # como la fila del panel: pendiente ↔ saltear · un DUDOSO = saltear · el que espera la mano = saltear + mano resuelta (0.7.2.20)
  python scripts/flow/puente_flow.py alternar ID --lo-pidio-leandro   # 0.7.2.20: un RECHAZADO por Flow, sólo si Leandro lo pidió en el chat
  python scripts/flow/puente_flow.py vaciar --lo-pidio-leandro     # 0.7.2.20: el «Vaciar lista» del panel (corrida frenada; lo bajado queda en el disco)
  python scripts/flow/puente_flow.py seguir --lo-pidio-leandro     # 0.7.2.20: levanta una PAUSA SÓLO PANEL (también empezar); un FRENO DE CUENTA, nunca
  python scripts/flow/puente_flow.py ajustes --a-la-vez 3 [--pausa-envio 8-25] [--pausa-accion 1.2-3.5] [--avisos si|no]
  python scripts/flow/puente_flow.py ajustes --bajar-videos si|no   # 0.7.1: PRENDIDO por defecto (regla 03-11: los baja la extensión); con la corrida viva, sólo el panel
  python scripts/flow/puente_flow.py ajustes --bajar-videos si|no --lo-pidio-leandro   # 0.7.2.20: con la corrida viva, si Leandro lo pidió en el chat
  python scripts/flow/puente_flow.py ajustes --cuentas a@gmail.com,b@gmail.com [--resolucion-minima 360p|720p] [--olvidar-proyecto a@gmail.com]   # 0.7.1 parte B
  python scripts/flow/puente_flow.py ajustes --ventana-fija si|no   # 0.7.2.23/24 (Leandro 20-11): la ventana PROPIA de Flow arriba de todo, a la derecha 1/3 + 100 px, + la franja, SÓLO durante las corridas de Cola Flow (sí por defecto; no = nunca; ventana_flow.py)
  python scripts/flow/puente_flow.py rebajar-1080   # SIN USO desde 0.7.2.42 (Leandro 26-11 «BAJAR en 720p, siempre»): sólo dice por qué
  python scripts/flow/puente_flow.py regenerar p05 [--tanda T]   # 0.7.2.35 F: rehace la pieza: sus imágenes (madre → derivada) y después sus videos; reabre su PIEZA COMPLETA
  # 0.7.2.35 (autonomia_flow.py, selectores «autonomia»): con el puente prendido, solo: PIEZA COMPLETA pNN → _flow/piezas_completas.jsonl + `estado` (I) ·
  #   GPU de Brave colgada → mata SÓLO brave.exe --type=gpu-process + F5 (D) · FRENO del inusual sin desafío ni costo → Seguir a los 10 min (C)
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
409: `elegir` con «Claude elige» apagado (APAGADO por defecto; 0.7.2.16: lo prende Claude con `claude-elige si`) salvo
`--de-leandro` (la elección de Leandro que Claude pasa del chat). La extensión también los rechaza: el puente es la 2.ª llave.
27-10 v2m: un DUDOSO (su clic pudo salir y no se vieron sus tarjetas) lo resuelve también Claude: `alternar ID` = SALTEAR
(el 1.er toque del panel; queda «Dudoso ID salteado (Claude, puente)») · `reintentar ID` = REENVIAR (el 2.º toque) SÓLO si
la extensión mira Flow en ese momento y dice «no salió nada»; «no sé» → ✗ con ese motivo. Con un freno de cuenta
(desafío / costo) → 409. Un salteado que fue dudoso se reenvía sólo con `reintentar` (otra vez con la mirada).
0.6.1 G3: lo que escribe o manda (cola/broll/ugc, ajustes, alternar, reintentar, elegir, empezar, seguir, subir, recargar)
→ 409 mientras la extensión no mandó su 1.ª foto (puente recién prendido; la CLI la espera hasta 40 s y reintenta una vez)
y, salvo `recargar`, también con Chrome en OTRA versión que el disco («primero `recargar`»). pausa, frenar y leer, siempre.
0.7.1 parte B (punto 7): UNA Cola Flow dueña. Cada instalación manda su id de instancia (cabecera X-Cola-Instancia) al
emparejar y en cada latido (pendientes, estado, resultado, archivo); a otra le contesta 409 «Hay otra Cola Flow conectada
(otro perfil de Chrome): apagá una», sin clave, ítems ni acciones. La otra toma el lugar recién con la dueña callada
DUENA_S (120 s) y nunca si su última foto muestra una corrida viva (corriendo / espera). Se detecta SÓLO por el puente.
0.7.1 ronda 2 (§12.8, Leandro «reco aceptada»): la que NO manda id (una Cola Flow anterior a la 0.7.1) nunca es dueña: 409
«… actualizá la extensión a 0.7.1» en los mismos pedidos (sin clave, ítems ni acciones), y `estado` lo avisa.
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
from datetime import datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib import error as urlerr
from urllib import request as urlreq

AQUI = Path(__file__).resolve().parent              # scripts/flow
RAIZ = AQUI.parents[1]                               # EdicionClaude
DOWNLOADS = Path(os.environ.get("COLA_FLOW_DOWNLOADS") or RAIZ.parent)   # C:\Users\user\Downloads (la variable: sólo pruebas)
EXT2 = AQUI / "extension-v2"
VERSION = "0.7.2.20"   # (0.7.2.20) acceso completo por el puente · (0.7.2 hotfix H1: estaba en 0.7.1; sólo se muestra: la traba compara la foto con manifest.json) · (0.7.1 parte B) + id de instancia (punto 7)
PUERTO = int(os.environ.get("COLA_FLOW_PUERTO", "8790"))
CASA = Path(os.environ.get("COLA_FLOW_HOME") or (Path.home() / ".cola-flow"))
CLAVE_P = CASA / "clave.txt"
LOG_P = CASA / "puente.log"
VENCE_S = float(os.environ.get("COLA_FLOW_VENCE_S", "120"))   # tarea que nadie tomó / nadie contestó
# (0.7.2.20, deadlock real 15-11) una tarea sin contestar hace más de esto sale en `estado` como «⚠ tarea trabada» (cuál, desde cuándo)
TRABADA_S = float(os.environ.get("COLA_FLOW_TRABADA_S", "20"))
# (0.7.1 parte B, punto 7) la dueña que calla tanto pierde el lugar (si no tiene una corrida viva). 120 s = lo que vence una
# tarea (VENCE_S): la dueña consulta cada ~3 s (el tic de la pestaña) y empuja la foto cada ≤ 10 s; un F5, una recarga de la
# extensión o el puente/Chrome reiniciándose callan mucho menos. Más corto, una dueña que recarga perdería el lugar; más largo,
# la otra esperaría de más tras cerrar de verdad la primera
DUENA_S = float(os.environ.get("COLA_FLOW_DUENA_S", "120"))
OTRA_COLA = "Hay otra Cola Flow conectada (otro perfil de Chrome): apagá una"
# (0.7.1 ronda 2, §12.8) la extensión sin id de instancia = una Cola Flow anterior a la 0.7.1 (la 0.7.1 siempre lo manda)
SIN_ID = "Una Cola Flow sin id de instancia (anterior a la 0.7.1) quiso conectarse: actualizá la extensión a 0.7.1"
ACCIONES = {"cargar_cola", "cargar_broll", "cargar_ugc", "ajustes", "reintentar", "alternar",
            "empezar", "seguir", "pausa", "frenar", "elegir", "claude_elige",   # claude_elige: 0.7.2.16, también el puente
            "ver",                                                               # 13-11: centra las candidatas (sólo la vista)
            "vaciar",                                                            # 0.7.2.20: el «Vaciar lista» del panel (--lo-pidio-leandro)
            "reelegir",                                                          # 0.7.2.36: cambia una elección ya hecha (--de-leandro)
            "recargar", "subir"}                                                 # 27-10 v2g: sólo sin nada en vuelo
# (0.6.1 G3) lo que ESCRIBE el storage de la extensión o MANDA (a Flow / a Chrome): sin foto todavía → 409 «sin_foto» (la CLI
# espera la 1.ª foto y reintenta); con la extensión de Chrome en otra versión que la del disco → 409 «primero recargar»
# (`recargar` no: es la salida). Nunca se traban: pausa / frenar (frenan) ni lo que sólo lee (estado, mirar, captura, pestanas)
NECESITAN_FOTO = {"cargar_cola", "cargar_broll", "cargar_ugc", "ajustes", "reintentar", "alternar",
                  "empezar", "seguir", "elegir", "subir", "recargar", "claude_elige", "vaciar", "reelegir"}
TRABA_VERSION = NECESITAN_FOTO - {"recargar"}
SIN_FOTO = ("La extensión todavía no mandó su foto a este puente (recién prendido o Chrome sin Flow / el panel abierto): "
            "no sé qué versión corre ni qué hay en vuelo, no encargo nada que escriba o mande")
ESPERA_FOTO_S = float(os.environ.get("COLA_FLOW_ESPERA_FOTO_S", "40"))   # la CLI espera la 1.ª foto (la vieja reintenta a los 15 s)
MAX_CUERPO = 30 * 1024 * 1024
# 27-10 v2g: imágenes que el puente puede dar a la extensión (POST /api/archivo) — LISTA BLANCA chica, nunca otra ruta
IMAGENES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}
MAX_IMAGEN = 15 * 1000 * 1000
TANDA_RX = re.compile(r"^[^\W_][\w\- ]{0,40}$")   # «H29», «R71-LUNES»: sin barras ni puntos (ni «..»)


def _al_lado(nombre: str):   # un módulo AL LADO (con -I la carpeta no está en sys.path); si falta o falla, el puente anda igual
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location(nombre, AQUI / f"{nombre}.py")
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return m
    except Exception:
        return None


def _control():   # 0.6.0 (v2l): mirar · captura · pestanas · f5 · enfocar · abrir · huellas · modelo de video fijo
    m = _al_lado("puente_control")
    try:
        if m:
            m.configurar(DOWNLOADS, EXT2)
        return m
    except Exception:
        return None


PC = _control()
if PC:
    ACCIONES |= PC.ACCIONES
# (0.7.2.23, Leandro 20-11) la ventana de Flow arriba, a la derecha (1/3 + 100 px): la ubica y la fija un hilo del servidor
# (user32, sin activarla nunca); la extensión sólo dice cuál es (foto.ventana_corrida). `ajustes --ventana-fija no` la suelta.
# (20-11 tarde, «que sea SOLO cuando debas generar en google flow con colaflow») fija + franja SÓLO con una corrida viva
# (ventana_flow.corrida); sin corrida o con el puente apagado, las dos sueltas.
# (0.7.2.24, «NUNCA agarrar una ventana ya abierta») sólo la ventana PROPIA de Cola Flow (la crea `abrir`; 1 pestaña): /api/pendientes
# le pasa a la extensión dónde nacer (ventana_objetivo, DIP)
VF = _al_lado("ventana_flow")
# (0.7.2.35, Leandro 23-11 «Cola Flow AUTÓNOMA») el hilo «autonomia»: PIEZA COMPLETA (I), GPU de Brave colgada → matar el proceso de
# GPU + F5 (D), la sonda; y `rebajar-1080` (E) / `regenerar` (F). Si el módulo falta, el puente anda igual (sin eso)
AU = _al_lado("autonomia_flow")


def retoma_sola() -> bool:
    """(0.7.2.35 C) ¿el puente levanta solo el FRENO TOTAL del inusual? (selectores.json autonomia.inusual_retoma, por defecto sí)."""
    try:
        return bool(AU and AU.config(AQUI / "selectores.json")["inusual_retoma"])
    except Exception:
        return False


def encolar_interna(E, accion: str, datos: dict) -> str:
    """Una tarea que encarga el PROPIO puente (sin HTTP ni clave): la misma forma que POST /api/<acción>."""
    with E.lock:
        tid = uuid.uuid4().hex[:12]
        E.tareas[tid] = {"task_id": tid, "accion": accion, "datos": datos, "estado": "en_cola", "creada": time.time(),
                         "entregada": None, "terminada": None, "error": None, "resultado": None, "interna": True}
    if not datos.get("sonda"):
        escribir_log(f"tarea {tid} {accion} (el puente, solo)")
    return tid


def vigia_autonomia(srv, parar: threading.Event) -> None:
    v = AU.Vigia(DOWNLOADS, escribir_log, lambda a, d: encolar_interna(srv.E, a, d), cfg=AU.config(AQUI / "selectores.json"))
    while not parar.wait(2.0):
        try:
            with srv.E.lock:
                foto = srv.E.foto
            v.tic(foto)
        except Exception as e:
            escribir_log(f"autonomía: {e!r}"[:200])


def raices_subir(foto: dict | None) -> list[Path]:
    """Downloads/AVATARS/ y Downloads/COLA-FLOW/_entre-cuentas/ siempre + Downloads/<tanda> de la cola de tanda cargada (según la última foto)."""
    r = [DOWNLOADS / "AVATARS", DOWNLOADS / "COLA-FLOW" / "_entre-cuentas"]   # (0.7.1 parte B) la imagen que va a otra cuenta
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
    fuera = "fuera de la lista blanca (sólo Downloads/AVATARS/, Downloads/COLA-FLOW/_entre-cuentas/ y Downloads/<tanda de la cola cargada>/): " + ruta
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
# (0.7.2.18, 13-11) AVISO SONORO: cuando la extensión pide la mano o frena (freno de cuenta / actividad inusual con freno), el
# puente deja escrito QUÉ tiene que hacer Leandro (E.alerta → GET /api/estado y `estado`; y CASA/alerta.txt) y DESPUÉS suena el
# doble aviso (memoria «Sonido cuando le toca»: primero el texto, después el sonido). Sin causas ni recomendaciones.
# COLA_FLOW_SONAR: "0" = mudo · JSON con el argv de otro sonido (pruebas). Sin definir: sonar.py de verdad, salvo con COLA_FLOW_HOME
# (las pruebas, que no suenan).
SONAR_PY = Path.home() / ".claude" / "sonidos" / "sonar.py"
SEGUIR_PANEL = "Cola Flow frenó: mirá la pestaña de Flow y, para seguir, tocá Seguir en el panel de Cola Flow."


def que_hacer(foto) -> tuple[str, str] | None:
    """(clave, qué hacer) de lo que espera a Leandro en esta foto, o None. La clave cambia con cada aviso nuevo."""
    if not isinstance(foto, dict):
        return None
    fc = foto.get("freno_cuenta")
    if isinstance(fc, dict) and fc:
        return "freno " + str(fc.get("t")), SEGUIR_PANEL
    inu = foto.get("inusual")
    # (0.7.2.35 C/G, Leandro 23-11 «RETOMA SIEMPRE TÚ») el FRENO TOTAL del inusual sin desafío ni costo lo levanta el puente solo
    # (autonomia_flow.Vigia): no es de Leandro, no suena. La pausa «no cambio de cuenta sola» sí sigue siendo suya
    if isinstance(inu, dict) and inu.get("espera") and not (inu.get("espera") == "freno" and retoma_sola()):
        return "inusual " + str(inu.get("t")), SEGUIR_PANEL
    m = foto.get("necesita_mano")
    if isinstance(m, str) and m.strip():
        return "mano " + m, m.strip()
    return None


def sonar_cmd() -> list[str] | None:
    v = os.environ.get("COLA_FLOW_SONAR")
    if v is not None:
        try:
            c = json.loads(v) if v.strip() not in ("", "0") else None
        except ValueError:
            c = None
        return [str(x) for x in c] if isinstance(c, list) and c else None
    if os.environ.get("COLA_FLOW_HOME"):
        return None
    return [sys.executable, "-P", str(SONAR_PY)] if SONAR_PY.exists() else None


def alerta_nueva(E, foto) -> bool:
    """Con E.lock tomado (E = el Estado del servidor): anota la alerta de esta foto (si es nueva) y la escribe en CASA/alerta.txt. True = hay que sonar."""
    q = que_hacer(foto)
    if not q:
        E.alerta = None
        return False
    if E.alerta and E.alerta.get("clave") == q[0]:
        return False
    E.alerta = {"clave": q[0], "que_hacer": q[1], "t": time.strftime("%Y-%m-%d %H:%M:%S")}
    try:
        CASA.mkdir(parents=True, exist_ok=True)
        (CASA / "alerta.txt").write_text(q[1], encoding="utf-8")
    except OSError:
        pass
    escribir_log("aviso a Leandro: " + q[1])
    return True


# (17-11, HERRAMIENTA I) el último FRENO visto (freno de cuenta · «actividad inusual» esperando: lo que levanta sólo Leandro) queda en
# CASA/freno.json — {"freno": <clave> | null, "t"} — y vuelve a null con la 1.ª foto sin él. La foto vive en memoria: con el puente
# apagado o recién prendido, `abrir` lee esto y NO lanza el navegador (puente_control.asegurar_navegador)
FRENO_P = CASA / "freno.json"


def guardar_freno(E, foto) -> None:
    """Con E.lock tomado: anota en FRENO_P el freno de esta foto, si cambió (la «mano» no: ésa no frena)."""
    q = que_hacer(foto)
    fr = q[0] if q and not q[0].startswith("mano ") else None
    if getattr(E, "freno_guardado", "?") == fr:
        return
    E.freno_guardado = fr
    try:
        CASA.mkdir(parents=True, exist_ok=True)
        FRENO_P.write_text(json.dumps({"freno": fr, "t": time.strftime("%Y-%m-%d %H:%M:%S")}), encoding="utf-8")
    except OSError:
        pass


def freno_guardado() -> dict | None:
    """El freno de la última foto que vio el puente (FRENO_P), o None."""
    try:
        d = json.loads(FRENO_P.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return d if isinstance(d, dict) and d.get("freno") else None


def sonar() -> None:
    cmd = sonar_cmd()
    if cmd:
        try:
            subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **kwargs_fondo())
        except OSError as e:
            escribir_log(f"no pude sonar el aviso: {e}")


class Estado:
    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.tareas: OrderedDict[str, dict] = OrderedDict()
        self.foto: dict | None = None
        self.t_foto: float | None = None
        self.t_ext: float | None = None          # última vez que la extensión consultó
        self.duena: str | None = None            # (0.7.1 parte B) id de la instancia dueña (nunca «»: ronda 2, §12.8)
        self.t_duena: float | None = None
        self.otra: dict | None = None            # la última que se rechazó: {id, t}
        self.sin_id: float | None = None         # (0.7.1 ronda 2) la última vez que se rechazó una SIN id (< 0.7.1)
        self.alerta: dict | None = None          # (0.7.2.18) lo último que se le avisó a Leandro: {clave, que_hacer, t}

    def instancia_ok(self, iid: str) -> bool:
        """(0.7.1 parte B, punto 7) UNA dueña. Con el lock tomado. La otra entra recién con la dueña callada DUENA_S y sin
        una corrida viva en su última foto (corriendo / espera); entonces la foto vieja se descarta (era de la otra).
        (0.7.1 ronda 2, §12.8) la que no manda id (< 0.7.1) NUNCA es dueña ni desplaza a nadie: _duena_ok le contesta SIN_ID."""
        ahora = time.time()
        if not iid:
            if not self.sin_id or ahora - self.sin_id > 60:
                escribir_log("rechazada una Cola Flow sin id de instancia (< 0.7.1): actualizá la extensión a 0.7.1")
            self.sin_id = ahora
            return False
        if self.duena is None or self.duena == iid:
            if self.duena is None:
                escribir_log(f"dueña: instancia {iid[:8]}")
            self.duena, self.t_duena = iid, ahora
            return True
        run = (self.foto or {}).get("run") or {}
        viva = run.get("estado") in ("corriendo", "espera") and not run.get("cortado")
        if ahora - (self.t_duena or 0) > DUENA_S and not viva:
            escribir_log(f"dueña nueva: instancia {iid[:8]} (la {self.duena[:8]} calló {ahora - (self.t_duena or 0):.0f} s)")
            self.duena, self.t_duena, self.otra = iid, ahora, None
            self.foto, self.t_foto = None, None
            return True
        if not self.otra or self.otra.get("id") != iid or ahora - self.otra.get("t", 0) > 60:
            escribir_log(f"rechazada la instancia {iid[:8]}: la dueña es {self.duena[:8]}" + (" (corrida viva)" if viva else ""))
        self.otra = {"id": iid, "t": ahora, "viva": viva}
        return False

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
    «Claude elige» (APAGADO por defecto) lo cambian Leandro en el panel y (0.7.2.16) Claude; apagado, `elegir` del puente no va."""
    if PC and (accion in PC.ACCIONES or accion == "ajustes"):   # 0.6.0 (v2l)
        t = PC.traba(foto, accion, d)
        if t or accion in PC.ACCIONES:
            return t
    if accion == "ajustes" and "bajar_videos" in d and foto and d.get("lo_pidio_leandro") is not True:
        # 0.6.1 (v2q): con la corrida viva «bajar videos» lo cambia SÓLO Leandro, en el panel (2.ª llave; la 1.ª, la extensión)
        # (0.7.2.20, Leandro 15-11 «acceso completo») o Claude con --lo-pidio-leandro (Leandro lo pidió en el chat; queda en el registro)
        run = foto.get("run") or {}
        if run.get("estado") in ("corriendo", "espera", "pausa") and not run.get("cortado"):
            return ("Con la corrida en marcha bajar_videos lo cambia sólo Leandro, desde el panel (interruptor «Bajar videos»), "
                    "o Claude con --lo-pidio-leandro si Leandro se lo pidió en el chat")
    if accion == "vaciar":
        # (0.7.2.20) el «Vaciar lista» del panel: SÓLO si Leandro lo pidió en el chat (borra la lista, el progreso y el registro de
        # la extensión; lo bajado queda en el disco) y, como el panel, nunca con la corrida viva (la extensión también lo niega)
        if d.get("lo_pidio_leandro") is not True:
            return "Vaciar la lista lo hace Leandro desde el panel, o Claude con --lo-pidio-leandro si Leandro se lo pidió en el chat"
        run = (foto or {}).get("run") or {}
        if run.get("estado") in ("corriendo", "espera", "pausa") and not run.get("cortado"):
            return f"Frená antes de vaciar (la corrida está {run.get('estado')})"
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
    if accion == "reelegir":
        # (0.7.2.36) cambiar una elección YA HECHA es siempre de Leandro (lo dijo en el chat), con «Claude elige» prendido o no;
        # con un FRENO DE CUENTA, nada (toca la grilla de Flow)
        if d.get("de_leandro") is not True:
            return f"cambiar una elección ya hecha lo pide Leandro en el chat: `reelegir {d.get('item') or '<id>'} <n> --de-leandro`"
        fc = foto.get("freno_cuenta")
        if fc:
            return f"FRENO DE CUENTA puesto ({fc.get('motivo') or 'aviso de Flow'}): no toco la grilla. Lo levanta Leandro, desde el panel"
    if accion in ("empezar", "seguir"):
        # 27-10 v2j: sólo estos dos frenan al puente (recarga, cambio de página, error nuevo, corte y límite de uso, ya no)
        fc = foto.get("freno_cuenta")
        if fc:
            return (f"FRENO DE CUENTA ({fc.get('t') or '?'}): {fc.get('motivo') or 'aviso de Flow'} — Flow dijo "
                    f"«{str(fc.get('texto') or '')[:200]}». Desafío de Google o costo: sólo Leandro sigue, desde el panel, "
                    "después de mirar Flow (Claude nunca resuelve ni esquiva un desafío)")
        # (0.7.2.20, Leandro 15-11) la PAUSA SÓLO PANEL la levanta también Claude si Leandro lo pidió en el chat
        # (`seguir --lo-pidio-leandro`); el FRENO DE CUENTA de arriba, nunca (no hay llave para eso)
        if foto.get("solo_panel") and d.get("lo_pidio_leandro") is not True:
            return (f"PAUSA SÓLO PANEL: {foto['solo_panel']}. Sólo Leandro sigue, desde el panel "
                    f"(o Claude con `{accion} --lo-pidio-leandro`, si Leandro se lo pidió en el chat)")
        # 0.7.2.15 (Leandro 06-11 «También Claude»): el Seguir de Claude destraba el FRENO TOTAL del inusual y autoriza el cambio de
        # cuenta, pero Claude le avisa a Leandro ANTES en el chat (qué dijo Flow, en qué cuenta, que va a seguir) → `--avisado`
        inu = foto.get("inusual") or {}
        if inu.get("espera") and d.get("avisado") is not True:
            que = ("el FRENO TOTAL" if inu.get("espera") == "freno" else "la pausa «no cambio de cuenta sola»")
            return (f"ACTIVIDAD INUSUAL ({str(inu.get('t') or '?')[11:16]} en {inu.get('cuenta') or '?'}): {que} espera un Seguir. "
                    "Avisale a Leandro en el chat ANTES (qué dijo Flow, en qué cuenta, que vas a seguir) y mandá "
                    f"`{accion} --avisado`; o que siga él desde el panel")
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
        # (13-11 H76 c2-B12, Leandro «solo reintenta c2-B12 tú») `reintentar --lo-pidio-leandro`: Leandro lo pidió en el chat →
        # pasa (mismo trato que --de-nuevo / --avisado). (0.7.2.20, Leandro 15-11) también `alternar --lo-pidio-leandro` (saltear o
        # volver a pendiente un rechazado). Pruebas: test_reintento_rechazado_pedido.py, test_puente_acceso_0720.py
        if malos and d.get("lo_pidio_leandro") is not True:
            return (f"{', '.join(malos)}: lo RECHAZÓ Flow (políticas). Lo reintenta o saltea Leandro desde el panel (mirá Flow), "
                    "o Claude con --lo-pidio-leandro si Leandro se lo pidió en el chat")
        # (0.6.1 fusión G, revisión RC F1) 2.ª llave: un «listo en Flow» (hecho; sus videos están en Flow y los baja Leandro) no lo
        # toca el puente: `alternar` nunca, `reintentar` (con o sin --todo) sólo con --de-nuevo (generarlo DE NUEVO, si Leandro lo pide)
        ef = {str(i.get("id")): i.get("en_flow") for i in foto.get("items") or [] if isinstance(i, dict) and i.get("en_flow")}
        listos = [x for x in pedidos if isinstance(x, str) and x in ef]
        if listos and (accion == "alternar" or d.get("de_nuevo") is not True):
            n = (ef[listos[0]] or {}).get("n") if isinstance(ef[listos[0]], dict) else None
            img = isinstance(ef[listos[0]], dict) and ef[listos[0]].get("imagen")   # 0.7.2.13: la imagen elegida, en Flow (no se baja)
            que = "la imagen elegida, que queda en Flow: no se baja" if img else f"{n if n is not None else '?'} videos que baja Leandro"
            return (f"{', '.join(listos)}: listo en Flow ({que}): está terminado. "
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


def tarea_trabada(tareas, ahora: float | None = None) -> dict | None:
    """(0.7.2.20, deadlock real 15-11 esp11-CASA: `alternar`, `pausa` y `seguir` quedaron «en_cola» para siempre y `estado` sólo
    decía «tareas en cola 3») la tarea SIN CONTESTAR más vieja, si lleva más de TRABADA_S: qué acción, de qué ítem, si la extensión
    ya la tomó (entregada) o ni la tomó (en_cola) y desde cuándo. None si no hay ninguna así."""
    ahora = time.time() if ahora is None else ahora
    vivas = [t for t in tareas if t.get("estado") in ("en_cola", "entregada")]
    desde = lambda t: (t.get("entregada") or t.get("creada") or ahora) if t.get("estado") == "entregada" else (t.get("creada") or ahora)
    viejas = sorted((t for t in vivas if ahora - desde(t) > TRABADA_S), key=desde)
    if not viejas:
        return None
    t = viejas[0]
    d = t.get("datos") or {}
    item = d.get("item") or (", ".join(str(x) for x in d.get("items")[:4]) if isinstance(d.get("items"), list) else None)
    return {"task_id": t.get("task_id"), "accion": t.get("accion"), "item": item, "estado": t.get("estado"),
            "desde": datetime.fromtimestamp(desde(t)).strftime("%H:%M:%S"), "hace_s": round(ahora - desde(t)), "otras": len(viejas) - 1}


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

    def _instancia(self) -> str:
        return (self.headers.get("X-Cola-Instancia") or "").strip()[:64]

    def _duena_ok(self) -> bool:   # (0.7.1 parte B) pedidos de la EXTENSIÓN (emparejar, pendientes, estado, resultado, archivo)
        E = self.server.E
        iid = self._instancia()
        with E.lock:
            ok = E.instancia_ok(iid)
            viva = bool((E.otra or {}).get("viva"))
        if not ok and not iid:   # (0.7.1 ronda 2, §12.8) sin id = anterior a la 0.7.1
            self._json(409, {"error": SIN_ID, "sin_id": True, "detalle": "la 0.7.1 manda su id en X-Cola-Instancia: recargá la extensión 0.7.1"})
        elif not ok:
            self._json(409, {"error": OTRA_COLA, "otra_instancia": True,
                             "detalle": "la otra tiene una corrida viva: frenala allá" if viva else f"la otra consultó hace menos de {DUENA_S:.0f} s"})
        return ok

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
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-API-Key, X-Cola-Instancia")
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
            if not self._duena_ok():
                return
            with E.lock:
                E.t_ext = time.time()
                E.vencer()
                out = []
                for t in E.tareas.values():
                    if t["estado"] == "en_cola" and len(out) < 10:
                        t.update(estado="entregada", entregada=time.time())
                        out.append({"task_id": t["task_id"], "accion": t["accion"], "datos": t["datos"]})
            # (0.7.2.24, Leandro 20-11 «ventana particular») dónde nace la ventana PROPIA de Flow (DIP; None = --ventana-fija no)
            F = getattr(self.server, "F", None)
            return self._json(200, {"tareas": out, "ventana_objetivo": F.objetivo() if F else None})
        if ruta == "/api/estado":
            with E.lock:
                E.vencer()
                pu = {"version": VERSION, "extension_vista_s": E.hace(E.t_ext), "foto_hace_s": E.hace(E.t_foto),
                      "tareas_en_cola": sum(t["estado"] in ("en_cola", "entregada") for t in E.tareas.values()),
                      # (0.7.1 parte B) la dueña y la última OTRA instancia rechazada (si fue hace < 5 min)
                      "instancia": (E.duena or "")[:8] or None,
                      "otra_instancia": ({"hace_s": E.hace(E.otra["t"]), "viva": bool(E.otra.get("viva"))}
                                         if E.otra and time.time() - E.otra["t"] < 300 else None),
                      # (0.7.1 ronda 2) la última extensión SIN id rechazada (< 0.7.1), si fue hace < 5 min
                      "sin_id": ({"hace_s": E.hace(E.sin_id)} if E.sin_id and time.time() - E.sin_id < 300 else None),
                      "tarea_trabada": tarea_trabada(E.tareas.values()),   # (0.7.2.20)
                      "ventana": self.server.F.resumen() if getattr(self.server, "F", None) else None}   # (0.7.2.23)
                foto = dict(E.foto or {"sin_foto": True})
                foto["alerta"] = {k: E.alerta[k] for k in ("que_hacer", "t")} if E.alerta else None   # (0.7.2.18)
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
            if not self._duena_ok():   # (0.7.1 parte B) otra Cola Flow (otro perfil de Chrome) ya es la dueña: sin clave
                return
            escribir_log("emparejada la extensión")
            return self._json(200, {"clave": self.server.clave})
        if not self._guardia():
            return
        try:
            d = self._cuerpo()
        except Exception as e:
            return self._json(400, {"error": f"JSON inválido: {e}"})
        if ruta in ("/api/archivo", "/api/resultado", "/api/estado") and not self._duena_ok():
            return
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
                suena = alerta_nueva(E, E.foto)   # (0.7.2.18) primero queda escrito qué hacer…
                guardar_freno(E, E.foto)          # (17-11) y el freno, en disco (la foto vive en memoria)
            if suena:
                sonar()                        # …y después suena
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
    srv.F = None
    if VF and os.name == "nt":   # (0.7.2.23) la ventana de Flow fija: un hilo que mira cada 1,5 s y sólo toca si algo está mal
        try:   # (franja reservada, 20-11) + el proceso que reserva su columna (AppBar): Franja lo lanza / para con la ventana
            w = VF.Win32()
            srv.F = VF.Fijador(w, franja=VF.Franja(w, lanzar_franja))
        except Exception as e:
            escribir_log(f"ventana: sin user32 ({e!r})"[:200])
    parar_v = threading.Event()
    hilo_v = None
    if srv.F:
        def foto_actual():
            with srv.E.lock:
                return srv.E.foto
        hilo_v = threading.Thread(target=VF.vigilar, args=(srv.F, foto_actual, escribir_log), kwargs={"parar": parar_v},
                                  daemon=True, name="ventana-fija")
        hilo_v.start()
    parar_a = threading.Event()
    if AU:   # (0.7.2.35) pieza completa · GPU colgada · sonda
        threading.Thread(target=vigia_autonomia, args=(srv, parar_a), daemon=True, name="autonomia").start()
    try:
        srv.serve_forever(poll_interval=0.5)
    finally:
        parar_a.set()
        srv.server_close()
        if srv.F:   # (Leandro 20-11 «SOLO cuando debas generar») sin puente nadie la maneja: suelta la ventana y la franja
            parar_v.set()   # primero frena el hilo (si no, la volvería a fijar)
            if hilo_v is not None:
                hilo_v.join(VF.CADA_S + 3)
            try:
                escribir_log(VF.linea(srv.F.soltar_todo("el puente se apaga")))
            except Exception as e:
                escribir_log(f"ventana: no pude soltarla al apagar ({e!r})"[:200])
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


def lanzar_fondo(args: list) -> None:
    """Un proceso de este mismo Python en el fondo, sin ventana (pythonw), que sobrevive al que lo lanza y escribe en puente.log:
    el servidor (`prender`) y la franja reservada (lanzar_franja)."""
    CASA.mkdir(parents=True, exist_ok=True)
    exe = Path(sys.executable)
    pyw = exe.with_name("pythonw.exe")
    cmd = [str(pyw if pyw.exists() else exe), "-I", "-X", "utf8", *(str(x) for x in args)]
    with open(LOG_P, "a", encoding="utf-8") as log:
        subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=log, stderr=log, cwd=str(CASA), **kwargs_fondo())


def lanzar_franja(hwnd: int) -> None:
    """(Leandro 20-11 «que las demás ventanas ocupen el resto disponible únicamente») el proceso que reserva la columna de la
    ventana de Flow (AppBar, ventana_flow.py franja): vive atado a ESA ventana y a este puente (--puente: si el puente muere de golpe,
    suelta la reserva y el TOPMOST solo). Su registro va con --log (abre y agrega por línea): por la salida heredada pisaba las
    líneas del puente (vivo 20-11 15:41)."""
    escribir_log(f"franja: lanzo la reserva de la columna de la ventana {int(hwnd)}")
    lanzar_fondo([AQUI / "ventana_flow.py", "franja", "--guarda", int(hwnd), "--log", LOG_P, "--puente", os.getpid()])


def cmd_prender(a) -> None:
    st, _ = llamar("GET", "/api/health", con_clave=False, timeout=2)
    if st == 200:
        print(f"El puente ya está prendido (127.0.0.1:{PUERTO})")
        return avisar_selectores()
    clave()
    lanzar_fondo([Path(__file__).resolve(), "servidor"])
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
    nc = r.get("clips") or 0   # (BAJA 5) «1 clip» / «N imágenes» (una lista sólo de imágenes: unidad 'imagen')
    uni = ("imagen" if nc == 1 else "imágenes") if r.get("unidad") == "imagen" else ("clip" if nc == 1 else "clips")
    cola = f" · {nc} {uni}" + (f" · {r['minutos']} min" if r.get("minutos") else "")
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
    inu = f.get("inusual") or {}
    if inu.get("espera") and not fc:   # 0.7.2.15: el inusual con FRENO TOTAL espera un Seguir (Leandro, o Claude tras avisarle)
        que = "FRENO TOTAL (no manda nada en ninguna cuenta)" if inu.get("espera") == "freno" else "no cambia de cuenta sola"
        if inu.get("espera") == "freno" and retoma_sola():   # (0.7.2.35 C) sigue sola: una línea, sin pedirle nada a nadie
            s = AU.config(AQUI / "selectores.json")["inusual_retoma_s"]
            try:
                a_las = (datetime.strptime(str(inu.get("t")), "%Y-%m-%d %H:%M:%S") + timedelta(seconds=s)).strftime("%H:%M")
            except ValueError:
                a_las = "?"
            out.append(f"⏸ ACTIVIDAD INUSUAL ({str(inu.get('t') or '?')[11:16]} en {inu.get('cuenta') or '?'}): {que} — sin desafío ni "
                       f"costo: sigo sola a las {a_las} (espera prudente de {round(s / 60)} min)")
        else:
            out.append(f"🛑 ACTIVIDAD INUSUAL ({str(inu.get('t') or '?')[11:16]} en {inu.get('cuenta') or '?'}): {que} — espera un Seguir")
            out.append("   Sigue Leandro desde el panel, o Claude con `seguir --avisado` DESPUÉS de avisarle en el chat. Durante 2 h"
                       " desde el inusual, cada cambio de cuenta pide su Seguir.")
    cu = run.get("cupos") or {}
    if cu and not fc:   # (0.7.2 T5) CUPOS de Flow: lo que espera porque Flow acepta N generaciones a la vez en esa cuenta (el LIM de 0.7.1 ya no existe)
        que = {"imagen": "imágenes", "video": "videos"}.get(cu.get("tipo") or "", "generaciones (imágenes y videos)")
        out.append(f"▦ CUPOS DE FLOW en {cu.get('cuenta') or '?'}: {cu.get('ya')}/{cu.get('tope')} {que} en curso (el tope que aceptó Flow)"
                   + (f" · {cu.get('etiqueta') or cu.get('item')} espera un cupo" if cu.get("item") else ""))
        out.append("   No es freno ni pausa: lo que ya genera sigue y lo que espera sale apenas termine algo nuestro. No hace falta tocar nada"
                   " (el tope se olvida solo a las 6 h).")
    bq = run.get("bloqueo") or {}
    if bq and bq.get("fase") and not fc:   # (0.7.2 T3) máquina BLOQUEO: actividad inusual / límite sin nada nuestro en curso
        inus = bq.get("clase") == "inusual"
        que = "ACTIVIDAD INUSUAL" if inus else "LÍMITE DE FLOW" + {"imagen": " · IMÁGENES", "video": " · VIDEOS"}.get(bq.get("tipo") or "", "")
        try:
            a_las = datetime.fromtimestamp(float(bq["ms"]) / 1000).strftime("%H:%M") if bq.get("ms") else "?"
        except (TypeError, ValueError, OverflowError, OSError):
            a_las = "?"
        paso = ("pausa (espera a Leandro)" if bq.get("fase") == "pausa" else
                f"{'enfriada' if bq.get('fase') == 'enfriando' else 'reintento'} {bq.get('k') or 1} de {bq.get('n') or 3} a las {a_las}")
        out.append(f"⚠ BLOQUEO · {que} en {bq.get('cuenta') or '?'}: «{str(bq.get('flow') or '')[:160]}» desde {str(bq.get('t') or '')[11:19]}"
                   f" · {paso}" + (f" · ítem {bq['item']}" if bq.get("item") else "") + (f" (+{bq['otras']} más)" if bq.get("otras") else ""))
        if bq.get("fase") != "pausa":
            out.append("   No es freno: no manda nada más " + ("en esa cuenta (ni imágenes ni videos; con actividad inusual no cambia de cuenta)" if inus else
                       "de ese tipo en esa cuenta (el otro tipo sigue)") + " y reintenta SOLA con UN envío (la sonda). `seguir` del puente se"
                       " rechaza mientras reintenta (lo adelanta Leandro desde el panel). Tras 3 reintentos y 3 enfriadas: pausa sólo panel"
                       + ("." if inus else "; en una cuenta gratis con otra cuenta con saldo y sin límite, rota en vez de enfriar."))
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


def lineas_cuentas(f: dict) -> list[str]:
    """(0.7.1 parte B) «Cuenta: leaaroldan» + una fila por cuenta (en el orden de cfg.cuentas): usuario sin dominio, idioma,
    saldo y unidad (estimado = lectura − lo mandado), renovación, proyecto anotado y «no está en el perfil de Chrome»."""
    cs = f.get("cuentas") or []
    if not cs:
        return []
    cfg = f.get("cfg") or {}
    # (0.7.2.35, E) `resolucionMinima` es la de GENERACIÓN (Flow). (0.7.2.42, Leandro 26-11 «BAJAR en 720p, siempre») la BAJADA es
    # 720p «Tamaño original» (sale al instante; la 1080p reescala ~45-60 s por clip y frenaba el envío siguiente)
    # (0.7.2.45, Leandro 29-11) BAJADA ESTÁNDAR = 1080p (nunca 4K; la reescala corre en paralelo al envío siguiente)
    out = [f"Cuenta: {f.get('cuenta') or '(no la veo)'} · generación ≥ {cfg.get('resolucionMinima') or '360p'} · bajada 1080p (reescalado, nunca 4K)"]
    for c in cs:
        if c.get("no_esta"):
            det = "no está en el perfil de Chrome (la salteo)"
        else:
            sal = ("saldo sin leer" + (f" ({hhmm(c['sin_leer']).strip()})" if c.get("sin_leer") else "")) if c.get("saldo") is None \
                else f"{c['saldo']} {c.get('unidad') or 'puntos'}" + (" (estimado)" if c.get("estimado") else "") + (f" a las {hhmm(c['t_saldo']).strip()}" if c.get("t_saldo") else "")
            el = c.get("en_limite") or {}   # (0.7.2 T3) la rotación por límite: «en límite» de ese tipo hasta HH:MM
            lim = " · ".join(f"en límite de {'videos' if t == 'video' else 'imágenes'} hasta {hhmm(el[t]).strip()}" for t in ("imagen", "video") if el.get(t))
            cp = c.get("cupos") or {}   # (0.7.2 T5) los cupos de Flow aprendidos: «cupos: 3 img · 2 vid»
            cup = ("cupos: " + " · ".join(f"{cp[k]} {n}" for k, n in (("imagen", "img"), ("video", "vid"), ("total", "en total")) if cp.get(k))) if cp else ""
            # (0.7.2 T8, §2.9) la cuenta Ultra (el LP a 0 créditos): primera para los videos al cambiar de cuenta
            det = " · ".join(x for x in ("Ultra · 0 créditos" if c.get("ultra") else "", sal, f"se renuevan {c['renueva']}" if c.get("renueva") else "",
                                         f"proyecto {c['proyecto']}" if c.get("proyecto") else "sin proyecto anotado", lim, cup) if x)
        out.append(f"  {'▸' if c.get('actual') else ' '} {str(c.get('usuario') or '?'):<14} {str(c.get('idioma') or '—'):<7} {det}")
    return out


def lineas_instancia(f: dict) -> list[str]:
    """(0.7.1 parte B, punto 7) la otra Cola Flow que el puente rechazó (409) y el mismo aviso visto desde la extensión.
    (ronda 2) + la que no manda id (< 0.7.1)."""
    out = []
    s = (f.get("puente") or {}).get("sin_id")
    if s:
        out.append(f"⚠ {SIN_ID} · la rechacé hace {s.get('hace_s') or 0:.0f} s")
    o = (f.get("puente") or {}).get("otra_instancia")
    if o:
        out.append(f"⚠ {OTRA_COLA} · la rechacé hace {o.get('hace_s') or 0:.0f} s" + (" (la dueña tiene una corrida viva)" if o.get("viva") else ""))
    oe = f.get("otra_instancia")
    if oe and not o:
        out.append(f"⚠ la extensión dice: {oe.get('msg') or OTRA_COLA}")
    return out


def lineas_trabada(f: dict) -> list[str]:
    """(0.7.2.20) «⚠ tarea trabada»: la del puente (en_cola = la extensión ni la tomó · entregada = la tomó y no contestó) y lo que
    la extensión dice tener en vuelo (puente_vuelo de la foto) hace más de TRABADA_S."""
    out = []
    tt = (f.get("puente") or {}).get("tarea_trabada")
    if tt:
        que = f"{tt.get('accion')}" + (f" {tt['item']}" if tt.get("item") else "")
        out.append(f"⚠ tarea trabada: {que} ({tt.get('task_id')}) hace {tt.get('hace_s')} s, desde las {tt.get('desde')} — "
                   + ("la extensión no la tomó (¿Chrome cerrado o su sondeo parado?)" if tt.get("estado") == "en_cola"
                      else "la extensión la tomó y no contestó todavía")
                   + (f" · +{tt['otras']} más" if tt.get("otras") else "") + ". No la repitas: mirá Flow / `estado` de nuevo")
    for v in f.get("puente_vuelo") or []:
        if isinstance(v, dict) and (v.get("hace_s") or 0) > TRABADA_S:
            out.append(f"  · en la extensión: {v.get('accion')}" + (f" {v['item']}" if v.get("item") else "")
                       + f" desde las {v.get('desde')} ({v.get('hace_s')} s)")
    return out


def lineas_ventana(f: dict) -> list[str]:
    """(0.7.2.23) el renglón de la ventana fija (lo arma ventana_flow.linea con el resumen del hilo del servidor)."""
    v = (f.get("puente") or {}).get("ventana")
    if not (VF and v):
        return []
    lf = VF.linea_franja(v.get("franja")) if hasattr(VF, "linea_franja") else None   # (20-11) «franja reservada: 1180–1920 …»
    return [VF.linea(v)] + ([lf] if lf else [])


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
    for linea in lineas_trabada(f):   # (0.7.2.20) una tarea sin contestar hace más de TRABADA_S: cuál y desde cuándo
        print(linea)
    for linea in lineas_instancia(f):   # (0.7.1 parte B) otra Cola Flow (otro perfil de Chrome) o (ronda 2) una sin id
        print(linea)
    for linea in lineas_ventana(f):   # (0.7.2.23/24) «ventana: fija arriba de todo · derecha, 1/3 + 100 px · 1180,0 740×1032» o por qué no
        print(linea)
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
              + f" · bajar videos: {'sí' if cfg.get('bajarVideos', True) else 'no (los bajás vos)'}")   # 0.7.1: sí por defecto
    for linea in lineas_cuentas(f):   # (0.7.1 parte B)
        print(linea)
    for linea in (AU.lineas_piezas(AU.base_de_foto(f, DOWNLOADS)) if AU else []):   # (0.7.2.35 I) lo escucha la vigía de Claude
        print(linea)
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
    if f.get("alerta"):   # (0.7.2.18) lo que se le avisó a Leandro (con sonido)
        print(f"🔔 Aviso a Leandro ({str(f['alerta'].get('t') or '?')[11:16]}): {f['alerta'].get('que_hacer')}")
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
        cu = it.get("cuentas") or {}   # (0.7.1 parte B) en qué cuenta salió cada cosa
        dn = " · ".join(x for x in (f"img {cu['imagen']}" if cu.get("imagen") else "", f"vid {cu['video']}" if cu.get("video") else "",
                                    it.get("modelo_video") or "", "directo a destino" if it.get("directo") else "") if x)
        print(f"  {it['etiqueta']:<5} {it['id'][:34]:<34} {estado_texto(it):<22} envío {hhmm(env)} listo {hhmm(lis)} "
              + (("en Flow · imagen elegida (no se baja)" if ef.get("imagen") else f"en Flow · {ef.get('n') or '?'} videos (los bajás vos)") if ef
                 else f"bajado {hhmm(h.get('bajado'))} · {len(it.get('variantes') or [])} clips")   # 0.7.2.13: la imagen elegida queda en Flow
              + (f" · ⚠ {it['error']}" if it.get("error") else "") + (" · DUDOSO" if it.get("ambiguo") else "") + (f" · {dn}" if dn else ""))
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


def en_disco_de(base: Path, items: list, pieza: str = "") -> dict:
    """{id: [rutas «Downloads/<T>/…»]} de lo que de la cola YA está en disco: `<T>/*/_variantes/<id>__vN.*` (T2-bis 28-10), y
    (0.7.2.42, FLOW-RAPIDO 29-11: `cola --reemplazar` regeneraba lo ya bajado) `flow/<id>.*` (la bajada por ID, en la tanda o en una
    subcarpeta) y su `destino` (con {T}; «{j}»/«{-j}» → cada copia, cupos_flow.nombres_copias). Sólo los ítems de `pieza` si viene."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from cupos_flow import nombres_copias
    ids = {str(i.get("id")) for i in items if isinstance(i, dict) and (not pieza or i.get("pieza") == pieza)}
    rel = lambda f: "Downloads/" + base.name + "/" + f.relative_to(base).as_posix()
    out: dict = {}
    for f in sorted(base.glob("*/_variantes/*")):
        m = re.match(r"(.+?)__v(\d+)\.\w+$", f.name)
        if m and m.group(1) in ids:
            out.setdefault(m.group(1), []).append(rel(f))
    for f in sorted(list(base.glob("flow/*")) + list(base.glob("*/flow/*"))):
        if f.is_file() and f.stem in ids and f.suffix.lower() in (".mp4", ".jpg", ".jpeg", ".png", ".webp", ".mov"):
            out.setdefault(f.stem, []).append(rel(f))
    for i in items:
        if not isinstance(i, dict) or str(i.get("id")) not in ids:
            continue
        d = str(i.get("destino") or "").replace("{T}", base.name)
        # (29-11 tarde) «{-j}»/«{j}» se expanden con las copias del ítem (cupos_flow.nombres_copias = CF.nombresCopias): antes se
        # salteaban y `cola --reemplazar` REGENERABA el b-roll ×2 / a-roll ×3 ya bajado (IMPREVISTOS 23-11 p01, 26-11 VIDAL)
        ds = (nombres_copias(d, i.get("copias") or 1) or [d]) if d else []   # ×N sin marcador: el destino tal cual, como antes
        for d in ds:
            if "{" in d:
                continue
            p = Path(d)
            f = base.parent / Path(*p.parts[1:]) if p.parts and p.parts[0] == "Downloads" else (p if p.is_absolute() else base / p)
            if f.is_file() and rel(f) not in out.get(str(i["id"]), []):
                out.setdefault(str(i["id"]), []).append(rel(f))
    return out


def cmd_cola(a) -> None:
    t = Path(a.tanda)
    base = t if t.is_absolute() else DOWNLOADS / a.tanda
    cp = base / "_flow" / "cola.json"
    if not cp.exists():
        sys.exit(f"No existe {cp}")
    datos = {"cola": json.loads(cp.read_text(encoding="utf-8")), "pieza": a.pieza or "", "reemplazar": a.reemplazar}
    # (0.7.2.42) lo que ya está en disco se mira SIEMPRE (también sin --estado: `cola --reemplazar` sin estado.json regeneraba lo bajado)
    ep = base / "_flow" / "estado.json"
    est: dict = {}
    if a.estado:
        if ep.exists():
            e = json.loads(ep.read_text(encoding="utf-8"))
            est = e.get("items", e) if isinstance(e, dict) else {}
            est = est if isinstance(est, dict) else {}
        else:
            print(f"(sin {ep}: cargo sin estado)")
    if True:
        # (T2-bis 28-10) lo que YA está en <T>/*/_variantes/ y estado.json no tiene (registrar_bajadas.py no corrió desde esa
        # bajada) se carga «en disco»: sin esto `--estado` lo dejaba pendiente y la extensión lo REGENERABA (H29 c6: 11 de 12)
        items_c = [i for i in datos["cola"].get("items") or [] if isinstance(i, dict)]
        # (0.6.1 G2) sólo lo que estado.json NO conoce (registrar_bajadas.py no corrió desde esa bajada). Un ítem que elegir.py dejó en
        # «fallo» (+ regenerar) tiene sus archivos en _variantes/ y TIENE que regenerarse: no se completa — salvo que haya archivos
        # NUEVOS (no listados en su `variantes`: ya se regeneró y no se registró), como haría registrar_bajadas.py
        faltan: dict = en_disco_de(base, items_c, a.pieza or "")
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
            print(f"⚠ {len(faltan)} ítem(s) con archivos en disco (_variantes/, flow/<id> o su destino) que {ep.name} no tiene: los cargo «en disco» (no se regeneran). "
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
        # 0.7.2.13: una IMAGEN elegida «en Flow» (no se baja) no es «los baja Leandro»: se dice aparte
        ef_img = sorted(k for k, ef in en_flow.items() if isinstance(ef, dict) and ef.get("imagen"))
        ef_vid = sorted(k for k in en_flow if k not in ef_img)
        if ef_vid:
            print(f"⚠ {len(ef_vid)} ítem(s) LISTOS EN FLOW sin bajar (manifiesto de la extensión): no se generan de nuevo; están en "
                  f"Flow: los baja Leandro de ahí · {', '.join(ef_vid)[:400]}")
        if ef_img:
            print(f"· {len(ef_img)} imagen(es) elegida(s) en Flow (manifiesto de la extensión; no se bajan): no se generan de nuevo; las "
                  f"derivadas y los videos las toman de ahí · {', '.join(ef_img)[:400]}")
        # (0.7.2.13, arreglo) TODOS los «listo en Flow» (videos e imágenes) vuelven «en flow»: este `for` había quedado dentro de
        # `if ef_img:` y una cola con sólo videos en Flow los dejaba pendientes (se GENERABAN DE NUEVO) — prueba_puente G2 H4 / H4-bis
        for k, ef in en_flow.items():
            est[k] = {**(est.get(k) or {}), "estado": "en flow", "en_flow": ef}
        if (a.estado and ep.exists()) or faltan or en_flow:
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
    if a.cuentas is not None:   # (0.7.1 parte B) emails en orden, separados por coma (nunca van en una dirección de Flow)
        d["cuentas"] = [x.strip().lower() for x in re.split(r"[\s,;]+", a.cuentas) if x.strip()]
    if a.resolucion_minima is not None:
        d["resolucion_minima"] = a.resolucion_minima
    if a.olvidar_proyecto is not None:
        d["olvidar_proyecto"] = a.olvidar_proyecto.strip().lower()
    if a.ventana_fija is not None:   # (0.7.2.23) lo pidió Leandro explícito: sin llave, también con la corrida viva
        d["ventana_fija"] = a.ventana_fija == "si"
    if not d:
        sys.exit("Nada para ajustar")
    if a.lo_pidio_leandro:   # (0.7.2.20) con la corrida viva pasa lo que el panel cambia en vivo (bajar videos, a la vez, ritmo); modelo / cuentas, no
        d["lo_pidio_leandro"] = True
        escribir_log(f"ajustes --lo-pidio-leandro: {', '.join(k for k in d if k != 'lo_pidio_leandro')}")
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


def _base_tanda(a_tanda: str | None) -> Path:
    if a_tanda:
        t = Path(a_tanda)
        return t if t.is_absolute() else DOWNLOADS / a_tanda
    st, f = llamar("GET", "/api/estado")
    b = AU.base_de_foto(f, DOWNLOADS) if (AU and st == 200) else None
    if not b:
        sys.exit("¿Qué tanda? Pasala (`--tanda FORMATOS-13-…`) o cargá su cola en la extensión")
    return b


def cmd_rebajar(a) -> None:
    """(0.7.2.35 E) Mide (ffprobe, sin ventana) los videos bajados de la tanda y lista los < 1080; con --aplicar los vuelve a BAJAR
    (las mismas tarjetas de Flow: no se genera nada; lo bajado antes no se pisa).
    (0.7.2.42) SIN USO: desde el 26-11 (Leandro «BAJAR en 720p, siempre») la bajada es 720p «Tamaño original»; volver a bajar en
    1080p contradice la regla y esperaría el reescalado. Queda el comando para que un `rebajar-1080` viejo diga por qué no anda."""
    sys.exit("rebajar-1080: sin uso desde el 26-11 — la bajada es 720p «Tamaño original» (Leandro: «BAJAR en 720p, siempre»). "
             "No se vuelve a bajar nada en 1080p.")


def cmd_regenerar(a) -> None:
    """(0.7.2.35 F) «regenerar p05»: rehace TODA la pieza — sus imágenes y después sus videos (orden_por_pieza + las dependencias
    hacen que un video espere a su imagen NUEVA). Es la orden de Leandro: va con --todo --de-nuevo. Reabre su PIEZA COMPLETA."""
    base = _base_tanda(a.tanda)
    if not AU:
        sys.exit("Falta scripts/flow/autonomia_flow.py")
    ids = AU.ids_regenerar(json.loads((base / "_flow" / "cola.json").read_text(encoding="utf-8")), a.pieza)
    if not ids:
        sys.exit(f"{a.pieza}: no hay ítems de esa pieza en {base / '_flow' / 'cola.json'}")
    escribir_log(f"regenerar {a.pieza}: {', '.join(ids)}")
    # (0.7.2.36) "regenerar": sus DUDOSOS entran con la prueba de --no-salio (antes quedaban afuera con «no sé» y sus dependientes, inválidos)
    t = encargar("reintentar", {"items": ids, "todo": True, "de_nuevo": True, "regenerar": True}, a.esperar)
    if t and t.get("estado") == "hecha" and (t.get("resultado") or {}).get("ok", True) and AU:
        AU.reabrir(base, a.pieza)
    mostrar(t)


def cmd_reelegir(a) -> None:
    """(0.7.2.36, Leandro 23-11 11:4x «Monje = la 1, rehacé») cambia la elección YA HECHA de una imagen: la candidata N de ESE
    envío pasa a ser la elegida en Flow (❤ y su nombre «F13 …»; la vieja pierde los dos), su copia en _flow/elegidas/ se rehace y
    los que la usan (derivadas, adjuntos, «Iniciar», videos — en cadena) vuelven a PENDIENTE de nuevo. Lo de antes va a `_old/`
    (nunca se borra): la copia vieja de la elegida ANTES de encargar (elegidaADisco no pisa: si estuviera, la nueva saldría «(1)»;
    se repone si la extensión se niega) y lo bajado de los dependientes DESPUÉS (con la orden aceptada). Reabre la pieza."""
    if not AU:
        sys.exit("Falta scripts/flow/autonomia_flow.py")
    if not a.de_leandro:
        sys.exit("✗ reelegir: cambiar una elección ya hecha lo pide Leandro en el chat → `reelegir " + a.item + " " + str(a.n) + " --de-leandro`")
    base = _base_tanda(a.tanda)
    cola = json.loads((base / "_flow" / "cola.json").read_text(encoding="utf-8"))
    it = next((i for i in cola.get("items") or [] if isinstance(i, dict) and i.get("id") == a.item), None)
    if not it:
        sys.exit(f"✗ reelegir: {a.item} no está en {base / '_flow' / 'cola.json'}")
    viejos = AU.viejos_de_reelegir(base, DOWNLOADS, cola, a.item)
    deps = [d for d in viejos if d != a.item]
    movidos: list[tuple[Path, Path]] = []
    for p in viejos.get(a.item) or []:
        q = AU.mover_a_old(p)
        if q:
            movidos.append((p, q))
    escribir_log(f"reelegir {a.item} {a.n}: dependientes {', '.join(deps) or '-'}")
    aceptada = False
    t = None
    try:
        t = encargar("reelegir", {"item": a.item, "n": a.n, "de_leandro": True}, a.esperar)
        res = (t or {}).get("resultado") or {}
        aceptada = (t is None and a.esperar <= 0) or (bool(t) and t.get("estado") == "hecha" and res.get("ok", True))
    except SystemExit as e:
        if e.code == 3:   # sin respuesta todavía: puede aplicarse (no repongo la copia: la nueva la necesita libre)
            aceptada = True
            print("… la orden sigue en la extensión: muevo lo viejo igual (si después sale ✗, lo de antes está en _old/)")
        else:
            raise
    finally:
        if not aceptada:
            for p, q in movidos:
                if q.exists() and not p.exists():
                    q.replace(p)
    if not aceptada:
        mostrar(t)   # ✗ con el motivo de la extensión (sale 1): nada movido
        sys.exit(1)
    for p, q in movidos:
        print(f"  {a.item}: {p.name} → _old/{q.name}")
    for d in deps:
        for p in viejos[d]:
            q = AU.mover_a_old(p)
            if q:
                print(f"  {d}: {p.name} → {q.parent.parent.name}/_old/{q.name}")
    if it.get("pieza"):
        AU.reabrir(base, it["pieza"], "reelegir " + a.item)
    if deps:
        print(f"  de nuevo a pendiente: {', '.join(deps)}")
    mostrar(t)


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
        p = con_espera(sub.add_parser(nombre))
        if nombre in ("empezar", "seguir"):   # 0.7.2.15: tras un inusual con freno total, Claude le avisó a Leandro antes
            p.add_argument("--avisado", action="store_true",
                           help="0.7.2.15: ya le avisaste a Leandro en el chat (actividad inusual: freno total / cambio de cuenta)")
            p.add_argument("--lo-pidio-leandro", dest="lo_pidio_leandro", action="store_true",
                           help="0.7.2.20: levanta una PAUSA SÓLO PANEL si Leandro lo pidió en el chat (un FRENO DE CUENTA, nunca)")
    p = con_espera(sub.add_parser("ver", help="13-11: centra en Flow las candidatas de ITEM (sin clic; la del medio o la N); después `captura`"))
    p.add_argument("item")
    p.add_argument("n", nargs="?", type=int)
    p = con_espera(sub.add_parser("elegir"))
    p.add_argument("item")
    p.add_argument("n", type=int)
    p.add_argument("--de-leandro", action="store_true",
                   help="27-10 v2j: la eligió LEANDRO (lo dijo en el chat): va con «Claude elige» apagado, como el número del panel")
    p = con_espera(sub.add_parser("reelegir", help="0.7.2.36: cambia la elección YA HECHA de una imagen a la candidata N de ese envío; "
                                                   "sus dependientes vuelven a pendiente y lo viejo va a _old/ (Leandro lo pidió en el chat)"))
    p.set_defaults(esperar=240)   # (la pestaña tiene 170 s: hasta 3 búsquedas bajando la grilla + 2 renombres + la copia)
    p.add_argument("item")
    p.add_argument("n", type=int)
    p.add_argument("--de-leandro", action="store_true", help="obligatorio: Leandro cambió la elección en el chat")
    p.add_argument("--tanda", help="carpeta de la tanda (por defecto, la cola cargada)")
    p = con_espera(sub.add_parser("alternar", help="como el clic en la fila: pendiente ↔ saltear, o volver a pendiente · un DUDOSO = saltear · el ítem que espera la mano = saltear y la mano queda resuelta"))
    p.add_argument("item")
    p.add_argument("--lo-pidio-leandro", dest="lo_pidio_leandro", action="store_true",
                   help="0.7.2.20: un RECHAZADO por Flow lo alterna Claude SÓLO si Leandro lo pidió en el chat (sin esto se niega)")
    p.add_argument("--forzar", action="store_true",
                   help="28-11: un ítem «generando» SIN tarjetas a la vista hace > 4 min (huérfano, p. ej. su tarjeta salió en error y "
                        "se recargó la pestaña) vuelve a PENDIENTE (lo hecho queda: la elegida de un b-roll). Sin ser huérfano se niega")
    p = con_espera(sub.add_parser("vaciar", help="0.7.2.20: el «Vaciar lista» del panel (lo bajado queda en el disco) · sólo con la corrida frenada"))
    p.add_argument("--lo-pidio-leandro", dest="lo_pidio_leandro", action="store_true",
                   help="0.7.2.20: obligatorio: Leandro pidió vaciar la lista en el chat (sin esto se niega)")
    p = con_espera(sub.add_parser("claude-elige", help="0.7.2.16 (Leandro 12-11 «claude hace todo»): prende o apaga «Claude elige» (queda en el registro)"))
    p.add_argument("si", choices=["si", "no"])
    p = con_espera(sub.add_parser("reintentar", help="un DUDOSO: la extensión mira Flow y lo reenvía SÓLO si no salió nada"))
    p.add_argument("items", nargs="*")
    p.add_argument("--fallados", action="store_true", help="todos los con error / parados / inválidos (los RECHAZADOS por Flow no: los reintenta Leandro)")
    p.add_argument("--todo", action="store_true", help="b-roll: también la imagen (si no, sólo el video)")
    p.add_argument("--de-nuevo", dest="de_nuevo", action="store_true",
                   help="0.6.1 G2: con --todo, un «listo en Flow» se genera DE NUEVO (sólo si Leandro lo pide; sin esto se niega)")
    p.add_argument("--lo-pidio-leandro", dest="lo_pidio_leandro", action="store_true",
                   help="13-11: un RECHAZADO por Flow lo reintenta Claude SÓLO si Leandro lo pidió en el chat (sin esto se niega)")
    p.add_argument("--no-salio", dest="no_salio", action="store_true",
                   help="0.7.2.34: un DUDOSO sin memoria tras un F5 que Claude VIO que no salió (el prompt seguía en la caja): la extensión "
                        "igual exige 0 tarjetas GENERANDO que puedan ser suyas (0.7.2.36: no cuentan las de ítems en vuelo ni las del "
                        "otro tipo); las TERMINADAS sin dueño se ignoran y se nombran en el registro (0.7.2.36). `regenerar` usa la misma prueba")
    p = con_espera(sub.add_parser("rebajar-1080", help="SIN USO (0.7.2.42): la bajada es 720p «Tamaño original»"))
    p.add_argument("--tanda", help="carpeta de la tanda (por defecto, la cola cargada)")
    p.add_argument("--aplicar", action="store_true", help="volver a bajarlos (las mismas tarjetas: no se genera nada)")
    p = con_espera(sub.add_parser("regenerar", help="0.7.2.35: rehace una pieza entera (imágenes y después videos) — orden de Leandro"))
    p.add_argument("pieza", help="p05")
    p.add_argument("--tanda", help="carpeta de la tanda (por defecto, la cola cargada)")
    p = con_espera(sub.add_parser("ajustes"))
    p.add_argument("--a-la-vez", dest="a_la_vez", type=int, choices=[1, 2, 3, 4])
    p.add_argument("--pausa-envio", dest="pausa_envio", help="desde-hasta en s, p. ej. 8-25")
    p.add_argument("--pausa-accion", dest="pausa_accion", help="desde-hasta en s, p. ej. 1.2-3.5")
    p.add_argument("--modelo-imagen", dest="modelo_imagen")
    p.add_argument("--modelo-video", dest="modelo_video")
    p.add_argument("--producto", choices=["auto", "siempre", "nunca"])
    p.add_argument("--pieza")
    p.add_argument("--avisos", choices=["si", "no"])
    p.add_argument("--bajar-videos", dest="bajar_videos", choices=["si", "no"],
                   help="la extensión baja los videos (0.7.1: PRENDIDO por defecto, regla 03-11; «no» = quedan en Flow y los baja Leandro)")
    p.add_argument("--cuentas", help="0.7.1: las cuentas de Google del perfil, EN ORDEN, separadas por coma")
    p.add_argument("--resolucion-minima", dest="resolucion_minima", choices=["360p", "720p"], help="0.7.1: la resolución mínima del video")
    p.add_argument("--olvidar-proyecto", dest="olvidar_proyecto", metavar="EMAIL", help="0.7.1: borra el proyecto anotado de esa cuenta")
    p.add_argument("--ventana-fija", dest="ventana_fija", choices=["si", "no"],
                   help="0.7.2.23/24 (Leandro 20-11): la ventana PROPIA de Flow arriba de todo, a la derecha 1/3 + 100 px, + la franja, SÓLO durante las corridas de Cola Flow (sí por defecto); «no» = nunca: la suelta y no la mueve más")
    p.add_argument("--lo-pidio-leandro", dest="lo_pidio_leandro", action="store_true",
                   help="0.7.2.20: con la corrida viva, --bajar-videos/--a-la-vez/--pausa-* (lo que el panel cambia en vivo) SÓLO si Leandro lo pidió en el chat")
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
    if a.cmd == "rebajar-1080":
        return cmd_rebajar(a)
    if a.cmd == "regenerar":
        return cmd_regenerar(a)
    if a.cmd == "elegir":
        return mostrar(encargar("elegir", {"item": a.item, "n": a.n, **({"de_leandro": True} if a.de_leandro else {})}, a.esperar))
    if a.cmd == "reelegir":
        return cmd_reelegir(a)
    if a.cmd == "alternar":
        if a.lo_pidio_leandro:   # (0.7.2.20) mismo patrón que `reintentar --lo-pidio-leandro`
            escribir_log(f"alternar --lo-pidio-leandro: {a.item}")
        if a.forzar:   # 28-11: suelta un huérfano «generando» (CF.huerfano, comun.js)
            escribir_log(f"alternar --forzar: {a.item}")
        return mostrar(encargar("alternar", {"item": a.item, **({"lo_pidio_leandro": True} if a.lo_pidio_leandro else {}),
                                             **({"forzar": True} if a.forzar else {})}, a.esperar))
    if a.cmd == "vaciar":
        if a.lo_pidio_leandro:
            escribir_log("vaciar --lo-pidio-leandro")
        return mostrar(encargar("vaciar", {"lo_pidio_leandro": True} if a.lo_pidio_leandro else {}, a.esperar))
    if a.cmd == "ver":
        return mostrar(encargar("ver", {"item": a.item, **({"n": a.n} if a.n else {})}, a.esperar))
    if a.cmd == "claude-elige":
        return mostrar(encargar("claude_elige", {"si": a.si == "si"}, a.esperar))
    if a.cmd == "reintentar":
        if not a.items and not a.fallados:
            sys.exit("¿Cuáles? ids o --fallados")
        if a.lo_pidio_leandro:
            escribir_log(f"reintentar --lo-pidio-leandro: {', '.join(a.items) or '(ninguno)'}")
        return mostrar(encargar("reintentar", {"items": a.items, "fallados": a.fallados, "todo": a.todo, "de_nuevo": a.de_nuevo,
                                               "lo_pidio_leandro": bool(a.lo_pidio_leandro),
                                               **({"no_salio": True} if a.no_salio else {})}, a.esperar))
    # empezar · pausa · seguir · frenar (0.7.2.20: + --lo-pidio-leandro en empezar / seguir)
    if getattr(a, "lo_pidio_leandro", False):
        escribir_log(f"{a.cmd} --lo-pidio-leandro")
    mostrar(encargar(a.cmd, {**({"avisado": True} if getattr(a, "avisado", False) else {}),
                             **({"lo_pidio_leandro": True} if getattr(a, "lo_pidio_leandro", False) else {})}, a.esperar))


if __name__ == "__main__":
    main()
