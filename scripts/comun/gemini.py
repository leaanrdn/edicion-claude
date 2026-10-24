# -*- coding: utf-8 -*-
"""gemini.py — módulo común para preguntarle a Gemini (video + imágenes + texto) y recibir JSON.

Uso (desde otro script con `sys.path.insert(0, <raíz del repo>/scripts/comun)`):
    import gemini
    r = gemini.preguntar([Path("v.mp4"), "pregunta…"], esquema=ESQ, modelos=gemini.CADENA)
    r["json"] · r["modelo"] · r["clave"] (índice 1-based, nunca el valor) · r["seg"] · r["crudo"] · r["intentos"]
    r["porque"] (una frase: POR QUÉ tardó — rechazos por cuota/sobrecarga, esperas, subida del video, respuesta lenta)
    r["tiempos"] {total, respuesta, subida, espera, rechazos{clase: n}}

`partes`: str = texto · Path/str con extensión de video = se SUBE una vez por clave (File API) · imagen = bytes
inline · dict {"video": path, "fps": N} para fijar el muestreo. Pide `response_mime_type="application/json"` y, si
hay `esquema` (JSON-schema simple: type/properties/items/enum/nullable), `response_schema`; si el servidor
rechaza el esquema (400) repite sin él en la misma combinación.

Rotación (02-10, tras llamadas de 7-12 min por esperas a ciegas): por MODELO (en el orden dado; los que el que llama
no midió NO se agregan solos), claves en ronda. Cada error se clasifica:
  · 402 / «créditos agotados» / 429 PerDay  → esa clave está muerta para ese modelo (no se espera)
  · 429 por minuto → se LEE el `retryDelay` del error, esa clave queda en espera hasta entonces y se pasa a la
    siguiente clave libre; sólo si NINGUNA está libre se espera (hasta el retryDelay más corto) y se anota
    «ESPERA POR CUOTA» en el log y en `porque`
  · 503 / timeout (sobrecarga del MODELO, vale para todas las claves) → espera creciente corta (5, 10, 15 s… tope 6
    veces) y vuelve a rotar
  · `timeout` = tope de CADA intento HTTP · `presupuesto` = tope del TOTAL (si no, `SinCapacidad`).
Las claves salen de GEMINI_API_KEY(S) · ~/.gemini_keys · ~/.gemini_key y NUNCA se imprimen.
"""
import json
import os
import re
import sys
import time
from pathlib import Path

import truststore

truststore.inject_into_ssl()
from google import genai  # noqa: E402
from google.genai import types  # noqa: E402

CADENA = ["gemini-3.8-flash", "gemini-3.7-flash", "gemini-3.6-flash", "gemini-3.5-flash",
          "gemini-3-flash-preview", "gemini-flash-latest"]
MEDIDO = "gemini-3.8-flash"   # el único modelo con el que se MIDIÓ el análisis de referencias (R68, 02-10): otro no se usa solo
VIDEOS = (".mp4", ".mov", ".webm", ".m4v")
IMAGENES = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}
MAX_SOBRECARGAS = 6        # 503/timeouts seguidos por modelo antes de rendirse con ese modelo
RETRY_DEFECTO = 30.0       # s de espera de una clave en 429 si el error no trae `retryDelay`
RETRY_TOPE = 90.0


class SinCapacidad(RuntimeError):
    """Todas las combinaciones modelo × clave fallaron."""


# ---- USO DIARIO (03-10, Leandro: «si mides la cantidad de uso diario exacto, puedes gestionarlo de acuerdo a 6
# renovadas por día»). Cada PEDIDO a Gemini (aceptado o rechazado) deja una línea en ~/.gemini_uso/<día>.jsonl:
# clave (índice 1-based, nunca el valor), modelo, resultado, tokens, script y tanda. El día es el de la CUOTA: Google
# reinicia los topes diarios a la medianoche del Pacífico. Lo lee `scripts/analisis/uso_gemini.py`.
USO_DIR = Path.home() / ".gemini_uso"


def _dia_cuota():
    from datetime import datetime, timedelta, timezone
    try:
        from zoneinfo import ZoneInfo
        return datetime.now(ZoneInfo("America/Los_Angeles")).date().isoformat()
    except Exception:  # noqa: BLE001  (Windows sin tzdata: PDT fijo, error ≤ 1 h en invierno)
        return datetime.now(timezone(timedelta(hours=-7))).date().isoformat()


def _tanda():
    # (24-10) MENTRA_TANDA manda tal cual: `leer_frames`/`elegir_broll` la deducen de sus rutas (o «SIN-TANDA») y el
    # regex de abajo no entiende FOUNDER-H61-RENOVADA-5; el 100 % de los pedidos del 20 al 23-10 quedó con tanda=null
    if os.environ.get("MENTRA_TANDA", "").strip():
        return os.environ["MENTRA_TANDA"].strip()
    txt = " ".join(sys.argv)
    # (16-10) R<NN> viejo y H<NN> nuevo: un H pegado a «R<NN>-» (R75-H19) es etiqueta, no tanda
    m = re.search(r"(?<![A-Za-z0-9])(?:R\d{2,3}|(?<!R\d\d-)(?<!R\d\d\d-)(?<!FOUNDER-)H\d{2,3})(?![0-9])", txt)
    return m.group(0).upper() if m else None


# TAREA de análisis/réplica de video que hizo el pedido (Leandro 03-10: «mide el uso de tokens en cada tarea que
# corresponda análisis/réplica de video»). Sale del primer script del repo en la pila de llamadas (no de sys.argv: el
# análisis llama a segunda_lectura, analizar_referencia… desde un solo proceso). `MENTRA_TAREA` la fuerza.
TAREAS = {
    "analizar_referencia": "análisis: lectura general del video (G)",
    "segunda_lectura": "análisis: segunda lectura (transiciones/overlays dudosos)",
    "analizar_referencias": "análisis de referencias (otro paso)",
    "leer_frames": "dudosos / cuadros sueltos",
    "estilo_texto_referencia": "réplica: animación y estilo del texto",
    "objeto_en_mano": "réplica: objeto en mano",
    "inserts_referencia": "réplica: inserts de la referencia",
    "endcard_referencia": "réplica: endcard",
    "diferencia_planos": "réplica: diferencia entre planos",
    "planos_referencia": "réplica: habla o VO",
    "preflight_referencias": "réplica: preflight",
    "indexar_gemini": "banco de b-roll (no es análisis)",
}


def _tarea():
    if os.environ.get("MENTRA_TAREA"):
        return os.environ["MENTRA_TAREA"]
    try:
        import inspect
        raiz, yo = str(Path(__file__).resolve().parents[2]).lower(), str(Path(__file__).resolve()).lower()
        for fr in inspect.stack()[2:]:
            f = str(Path(fr.filename).resolve()).lower()
            if f.startswith(raiz) and f != yo:
                st = Path(fr.filename).stem
                return TAREAS.get(st, st)
    except Exception:  # noqa: BLE001
        pass
    st = Path(sys.argv[0]).stem
    return TAREAS.get(st, st)


def registrar(modelo, clave, resultado, r=None, seg=None, tipo=None):
    """Una línea por pedido. `clave` = índice 1-based · `resultado` = 'ok' o la clase de `clasificar` ·
    `r` = respuesta de generate_content (de ahí salen los tokens). Nunca rompe al que llama."""
    try:
        um = getattr(r, "usage_metadata", None)
        fila = {"t": time.strftime("%Y-%m-%dT%H:%M:%S"), "dia": _dia_cuota(), "script": Path(sys.argv[0]).name,
                "tarea": _tarea(), "tanda": _tanda(), "modelo": modelo, "clave": clave, "res": resultado, "tipo": tipo,
                "tok_in": getattr(um, "prompt_token_count", None), "tok_out": getattr(um, "candidates_token_count", None),
                "tok": getattr(um, "total_token_count", None), "seg": None if seg is None else round(seg, 1)}
        d = Path(os.environ.get("GEMINI_USO_DIR") or USO_DIR)      # (24-10) GEMINI_USO_DIR = pruebas, sin tocar el real
        d.mkdir(parents=True, exist_ok=True)
        with open(d / f"{fila['dia']}.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(fila, ensure_ascii=False) + "\n")
    except Exception:  # noqa: BLE001
        pass


# ---- CLAVES MUERTAS DEL DÍA (24-10): el 20-23/10 el 77 % de los pedidos (621 de 812) fue «cuota_dia»: cada proceso
# redescubría, pagando una vuelta, lo que otro ya sabía. Una clave que devolvió cuota diaria (402 / 429 PerDay) para un
# modelo queda en ~/.gemini_uso/claves_muertas_<día de cuota>.json hasta que cambia el día (medianoche del Pacífico) y
# todos los que usan `gemini` la saltean de entrada. Se guarda un hash corto, nunca la clave.
def _hash_clave(k):
    import hashlib
    return hashlib.sha1(str(k).encode("utf-8")).hexdigest()[:8]


def _archivo_muertas():
    return Path(os.environ.get("GEMINI_USO_DIR") or USO_DIR) / f"claves_muertas_{_dia_cuota()}.json"


def claves_muertas():
    """{hash de clave: [modelos]} de hoy; {} si no hay archivo o está roto (nunca falla)."""
    try:
        return json.loads(_archivo_muertas().read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}


def clave_muerta(k, modelo):
    return modelo in claves_muertas().get(_hash_clave(k), [])


def marcar_muerta(k, modelo):
    """Anota que la clave `k` (valor, no se guarda) no da más hoy para `modelo`. Nunca rompe al que llama."""
    try:
        d = claves_muertas()
        ms = d.setdefault(_hash_clave(k), [])
        if modelo not in ms:
            ms.append(modelo)
            f = _archivo_muertas()
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass


def _tipo_contents(c):
    """video | imagen | texto, mirando lo que se le manda al modelo (archivo subido, Part inline o texto)."""
    tipos = set()
    for x in (c if isinstance(c, (list, tuple)) else [c]):
        mime = (getattr(x, "mime_type", None) or getattr(getattr(x, "file_data", None), "mime_type", None)
                or getattr(getattr(x, "inline_data", None), "mime_type", None) or "")
        tipos.add("video" if mime.startswith("video") else "imagen" if mime.startswith("image") else "texto")
    return "video" if "video" in tipos else "imagen" if "imagen" in tipos else "texto"


def instrumentar():
    """Envuelve `Models.generate_content` de google-genai: TODO pedido de cualquier script que importe este módulo
    queda registrado (también los que arman su propio `genai.Client`: leer_frames, objeto_en_mano,
    inserts_referencia, indexar_gemini). La clave se identifica por su posición en `claves()`, nunca por su valor."""
    from google.genai import models as _gm
    if getattr(_gm.Models.generate_content, "_uso", False):
        return
    orig, ks = _gm.Models.generate_content, claves()

    def envuelto(self, *a, **kw):
        m = kw.get("model") or (a[0] if a else None)
        k = getattr(getattr(self, "_api_client", None), "api_key", None)
        idx = ks.index(k) + 1 if k in ks else None
        tipo, t0 = _tipo_contents(kw.get("contents", a[1] if len(a) > 1 else None)), time.time()
        try:
            r = orig(self, *a, **kw)
        except Exception as e:  # noqa: BLE001
            c = clasificar(e)
            registrar(m, idx, c, None, time.time() - t0, tipo)
            if c == "cuota_dia" and k:
                marcar_muerta(k, m)      # los demás procesos la saltean hasta mañana
            raise
        registrar(m, idx, "ok", r, time.time() - t0, tipo)
        return r

    envuelto._uso = True
    _gm.Models.generate_content = envuelto


def claves():
    ks = []
    for v in (os.environ.get("GEMINI_API_KEY", ""), os.environ.get("GEMINI_API_KEYS", "")):
        ks += [x.strip() for x in v.replace(";", ",").split(",")]
    for f in (Path.home() / ".gemini_keys", Path.home() / ".gemini_key"):
        if f.exists():
            ks += [x.strip().strip('"') for x in f.read_text(encoding="utf-8").splitlines()]
    return list(dict.fromkeys(k for k in ks if k and not k.startswith("#")))


def clasificar(e):
    """→ 'cuota_dia' | 'clave' | 'modelo' | 'cuota_min' | 'sobrecarga' | 'esquema' | 'otro'."""
    s = str(e)
    u = s.upper()
    if "404" in s or "NOT_FOUND" in u:
        return "modelo"
    if "402" in s or "PREPAYMENT" in u or "CREDITS ARE DEPLETED" in u:
        return "cuota_dia"      # créditos agotados de ESA clave en ESE modelo: no vuelve en minutos (02-10: se esperaba en vano)
    if "PERDAY" in u or "PER_DAY" in u or ("429" in s and "DAILY" in u):
        return "cuota_dia"
    if "API KEY" in u or "API_KEY_INVALID" in u or "PERMISSION_DENIED" in u or "403" in s:
        return "clave"
    if "429" in s or "RESOURCE_EXHAUSTED" in u:
        return "cuota_min"
    if "503" in s or "UNAVAILABLE" in u or "500" in s or "DEADLINE" in u or "TIMEOUT" in u or "TIMED OUT" in u:
        return "sobrecarga"
    if "400" in s or "INVALID_ARGUMENT" in u:
        return "esquema" if ("SCHEMA" in u or "RESPONSE" in u) else "otro"
    return "otro"


def retry_delay(e):
    """Segundos que pide el servidor antes de reintentar un 429 (`retryDelay: '34s'` / «Please retry in 34.2s»);
    None si el error no lo trae."""
    s = str(e)
    m = re.search(r"retryDelay['\"]?\s*:\s*['\"]?(\d+(?:\.\d+)?)\s*s", s) or re.search(r"retry in (\d+(?:\.\d+)?)\s*s", s, re.I)
    return float(m.group(1)) if m else None


def _parse(txt):
    t = (txt or "").strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    try:
        return json.loads(t)
    except json.JSONDecodeError:
        obj, _ = json.JSONDecoder().raw_decode(t.lstrip())
        return obj


def _normaliza(es):
    """Pasa el tipo a MAYÚSCULAS (formato Schema de Gemini) recursivamente."""
    if isinstance(es, dict):
        o = {}
        for k, v in es.items():
            o[k] = v.upper() if k == "type" and isinstance(v, str) else _normaliza(v)
        return o
    if isinstance(es, list):
        return [_normaliza(x) for x in es]
    return es


def _porque(seg_total, seg_resp, seg_subida, seg_espera_cuota, seg_espera_sobre, rech, modelo, clave):
    """Una frase que dice POR QUÉ tardó la llamada: cuota (rechazos y espera), sobrecarga, subida del video o
    respuesta lenta del modelo."""
    partes = []
    if rech:
        d = ", ".join(f"{n}×{c}" for c, n in sorted(rech.items()))
        perdido = max(seg_total - seg_resp - seg_subida, 0)
        partes.append(f"{sum(rech.values())} rechazos ({d}) = {perdido:.0f} s perdidos hasta {modelo} clave {clave}")
    if seg_espera_cuota >= 1:
        partes.append(f"ESPERA POR CUOTA {seg_espera_cuota:.0f} s")
    if seg_espera_sobre >= 1:
        partes.append(f"espera por sobrecarga del modelo {seg_espera_sobre:.0f} s")
    if seg_subida >= 10:
        partes.append(f"subida/proceso del video {seg_subida:.0f} s")
    partes.append(f"respuesta del modelo {seg_resp:.0f} s" + (" (LENTA)" if seg_resp > 90 else ""))
    return " · ".join(partes) if len(partes) > 1 or seg_resp > 90 else f"normal: {partes[0]}"


def preguntar(partes, esquema=None, modelos=None, timeout=600, modelo=None, claves_ok=None, log=None,
              temperatura=None, presupuesto=None, media_resolution=None):
    """Una pregunta con rotación de claves por modelo (ver docstring del módulo). `modelo` fuerza el primero.
    `temperatura` (p. ej. 0 para clasificar con respuestas cerradas y repetibles). `timeout` = tope de cada intento;
    `presupuesto` = tope del total en segundos (`SinCapacidad` si se pasa). `media_resolution` = 'LOW' | 'MEDIUM' |
    'HIGH' (tokens por cuadro del video). → dict con json, modelo, clave, seg, crudo, intentos, porque, tiempos."""
    log = log or (lambda m: print(m, file=sys.stderr))
    ks = claves()
    if not ks:
        raise SinCapacidad("sin claves en ~/.gemini_keys ni ~/.gemini_key")
    cadena = list(modelos or CADENA)
    orden = ([modelo] + [m for m in cadena if m != modelo]) if modelo else cadena
    clis, subidos, malas, muertos, intentos, ultimo = {}, {}, set(), set(), [], None
    http = types.HttpOptions(timeout=int(timeout * 1000))
    t_ini = time.time()

    def contenido(i):
        cli = clis[i]
        out = []
        for p in partes:
            if isinstance(p, dict) and "video" in p:
                p, fps = p["video"], p.get("fps")
            else:
                fps = None
            if isinstance(p, (str, Path)) and Path(str(p)).suffix.lower() in VIDEOS and Path(str(p)).exists():
                key = (i, str(p))
                if key not in subidos:
                    f = cli.files.upload(file=str(p))
                    while getattr(f.state, "name", str(f.state)) == "PROCESSING":
                        time.sleep(2)
                        f = cli.files.get(name=f.name)
                    subidos[key] = f
                f = subidos[key]
                if fps:
                    out.append(types.Part(file_data=types.FileData(file_uri=f.uri, mime_type=f.mime_type),
                                          video_metadata=types.VideoMetadata(fps=fps)))
                else:
                    out.append(f)
            elif isinstance(p, (str, Path)) and Path(str(p)).suffix.lower() in IMAGENES and Path(str(p)).exists():
                out.append(types.Part.from_bytes(data=Path(str(p)).read_bytes(),
                                                 mime_type=IMAGENES[Path(str(p)).suffix.lower()]))
            else:
                out.append(str(p))
        return out

    def presupuesto_ok(extra=0.0):
        if presupuesto and time.time() - t_ini + extra > presupuesto:
            raise SinCapacidad(f"presupuesto de {presupuesto:.0f} s agotado (faltaban {extra:.0f} s de espera); "
                               f"último error: {str(ultimo)[:160]}; intentos={intentos}")

    rech, seg_subida, esp_cuota, esp_sobre = {}, 0.0, 0.0, 0.0     # para decir POR QUÉ tardó
    try:
        for m in orden:
            if m in muertos:
                continue
            libre = {i: 0.0 for i in range(len(ks))}      # cuándo se puede volver a usar cada clave (429 por minuto)
            sobre, ult_i, con_esquema = 0, -1, esquema is not None
            while True:
                presupuesto_ok()
                vivas = [i for i in range(len(ks)) if i not in malas and (m, i) not in muertos
                         and (claves_ok is None or i in claves_ok) and not clave_muerta(ks[i], m)]
                if not vivas or m in muertos or sobre >= MAX_SOBRECARGAS:
                    break                                   # este modelo no da más: el siguiente (si el que llama lo midió)
                ahora = time.time()
                listas = [i for i in vivas if libre[i] <= ahora]
                if not listas:                              # todas en 429: se espera la más pronta y se ANOTA
                    espera = max(min(libre[i] for i in vivas) - ahora, 1.0)
                    presupuesto_ok(espera)
                    log(f"   ~ ESPERA POR CUOTA {espera:.0f} s ({m}: las {len(vivas)} claves vivas en 429 por minuto)")
                    time.sleep(espera)
                    esp_cuota += espera
                    continue
                i = next((x for x in listas if x > ult_i), listas[0])      # ronda: no insistir con la misma clave
                ult_i = i
                t_a = time.time()
                try:
                    if i not in clis:
                        clis[i] = genai.Client(api_key=ks[i], http_options=http)
                    cfg = {"response_mime_type": "application/json", "http_options": http}
                    if temperatura is not None:
                        cfg["temperature"] = temperatura
                    if media_resolution:
                        cfg["media_resolution"] = f"MEDIA_RESOLUTION_{media_resolution.upper()}"
                    if con_esquema:
                        cfg["response_schema"] = _normaliza(esquema)
                    t_s = time.time()
                    cont = contenido(i)
                    seg_subida += time.time() - t_s
                    t0 = time.time()
                    r = clis[i].models.generate_content(model=m, contents=cont,
                                                        config=types.GenerateContentConfig(**cfg))
                    txt = r.text or ""
                    try:
                        js = _parse(txt)
                    except Exception as e:  # noqa: BLE001
                        intentos.append((m, i + 1, "json_invalido"))
                        rech["json_invalido"] = rech.get("json_invalido", 0) + 1
                        ultimo = e
                        libre[i] = time.time() + 1       # otra clave
                        sobre += 1
                        continue
                    seg_total, seg_resp = time.time() - t_ini, time.time() - t0
                    return {"json": js, "modelo": m, "clave": i + 1, "seg": round(seg_total, 1),
                            "seg_respuesta": round(seg_resp, 1), "crudo": txt,
                            "intentos": intentos + [(m, i + 1, "ok")], "esquema": con_esquema,
                            "tiempos": {"total": round(seg_total, 1), "respuesta": round(seg_resp, 1),
                                        "subida": round(seg_subida, 1), "espera_cuota": round(esp_cuota, 1),
                                        "espera_sobrecarga": round(esp_sobre, 1), "rechazos": dict(rech)},
                            "porque": _porque(seg_total, seg_resp, seg_subida, esp_cuota, esp_sobre, rech, m, i + 1)}
                except SinCapacidad:
                    raise
                except Exception as e:  # noqa: BLE001
                    ultimo = e
                    c = clasificar(e)
                    intentos.append((m, i + 1, c))
                    rech[c] = rech.get(c, 0) + 1
                    log(f"   ! {m} · clave {i + 1}/{len(ks)}: {c} tras {time.time() - t_a:.0f} s · {str(e)[:90]}")
                    if c == "modelo":
                        muertos.add(m)
                    elif c == "clave":
                        malas.add(i)
                    elif c == "cuota_dia":
                        muertos.add((m, i))
                    elif c == "esquema" and con_esquema:
                        con_esquema = False                  # el servidor no traga el esquema: sólo JSON mode
                    elif c == "cuota_min":
                        rd = retry_delay(e)
                        libre[i] = time.time() + min(rd if rd is not None else RETRY_DEFECTO, RETRY_TOPE)
                        log(f"   ~ clave {i + 1} en 429: retryDelay {'%.0f s' % rd if rd is not None else 'no vino (%.0f s)' % RETRY_DEFECTO}; se rota")
                    elif c == "sobrecarga":                  # el MODELO está saturado, vale para todas las claves
                        sobre += 1
                        espera = min(5.0 * sobre, 20.0)
                        presupuesto_ok(espera)
                        time.sleep(espera)
                        esp_sobre += espera
                    else:
                        libre[i] = time.time() + 1
                        sobre += 1
        raise SinCapacidad(f"todas las combinaciones fallaron; último error: {str(ultimo)[:200]}; intentos={intentos}")
    finally:
        for (i, _), f in subidos.items():
            try:
                clis[i].files.delete(name=f.name)
            except Exception:  # noqa: BLE001
                pass


instrumentar()      # al importar: todo pedido a Gemini del proceso queda en ~/.gemini_uso (uso diario medido)
