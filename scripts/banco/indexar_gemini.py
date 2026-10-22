# -*- coding: utf-8 -*-
"""Índice del banco de b-roll hecho por Gemini: cada clip ENTERO se le manda como video y se guarda
qué pasa, cuándo, y todas las preguntas de las reglas de la casa. Claude lee el JSON, no imágenes.

    python scripts/banco/indexar_gemini.py                  # todo el banco (retoma: salta lo ya hecho)
    python scripts/banco/indexar_gemini.py <carpeta|clip>…  # sólo eso (rutas relativas al banco o absolutas)
    python scripts/banco/indexar_gemini.py --resumen        # imprime el índice en una línea por clip
    flags: --rehacer (ignora lo guardado) · --hilos 4 · --modelo gemini-3.5-flash

Salida: `BANCO CLIPS MENTRA LABS/_INDICE_GEMINI.json`, clave = ruta relativa al banco. Cada entrada guarda
tamaño+fecha del archivo: si el clip cambia, se re-analiza solo. Se escribe cada 5 clips (se puede cortar).
Saltea `_DESCARTADOS/` y `_DUPLICADOS/`.

Por qué (Leandro, 2026-09-24): elegir b-roll mirando hojas de cuadros costó ~45k tokens en R64-c4 y
dejó pasar la lámpara que hacía «noche». Validado con 4 tramos de c4: Flash ve la secuencia («la
sentada en la cama: no pasa nada, 2,4 s sin cambios» = el veredicto de Leandro). NO juzga gusto.
⚠ Nivel gratis de AI Studio: sin costo, con tope diario por proyecto (se ve en AI Studio) y Google usa
lo enviado para mejorar sus productos. Clave en ~/.gemini_key. Windows: `truststore` para el SSL.
"""
import json
import os
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import truststore

truststore.inject_into_ssl()
from google import genai  # noqa: E402
from google.genai import types  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import gemini  # noqa: E402,F401  (registra el uso diario de cada pedido: ~/.gemini_uso, `uso_gemini.py`)

sys.stdout.reconfigure(encoding="utf-8")
BANCO = Path.home() / "Downloads" / "BANCO CLIPS MENTRA LABS"
SALIDA = BANCO / "_INDICE_GEMINI.json"
SALTEAR = ("_DESCARTADOS", "_DUPLICADOS")

PREGUNTA = """Sos asistente de edición de anuncios verticales de un gotero sublingual para el pitido en el oído
(tinnitus). Este es un clip de b-roll MUDO de un banco. Miralo entero y respondé SOLO un JSON válido, en
español, con HECHOS observables (no opiniones de gusto). Tiempos en segundos desde el inicio del clip.
{
 "descripcion": "una oración: sujeto, qué hace, dónde",
 "linea_de_tiempo": [{"t": "0-1", "que_pasa": "..."}],
 "pasa_algo": "si|poco|no",
 "tramo_sin_cambios_max_s": 0,
 "mejor_ventana_2s": {"desde": 0, "hasta": 2, "por_que": "qué acción contiene"},
 "tension_revelacion": {"hay": false, "que_se_revela": ""},
 "camara": "fija|push-in|pull-out|paneo|handheld|viaje-3d|orbita",
 "plano": "macro|primer-plano|medio|general",
 "estilo": "3d-limpio-esquema|3d-dorado-cinematico|producto-real|selfie|acting|escena-sin-persona|otro",
 "noche": false, "noche_indicio": "",
 "exterior": false, "calle": false,
 "texto_visible": "transcribí todo texto/número legible o \\"\\"",
 "personas": [{"genero": "mujer|hombre", "edad_aprox": 0, "mira_a_camara": false,
               "boca_se_mueve_como_hablando": false, "boca_abierta": false, "de_espaldas": false}],
 "cantidad_personas": 0,
 "frasco_mentra": {"aparece": false, "etiqueta_legible": false, "dice_mentra": false, "liquido_color": ""},
 "gotero_en_boca": {"aparece": false, "boca_abierta": false, "lengua_afuera": false, "gotas_cayendo": false, "cabeza_atras": false},
 "elementos_problema": ["audifono|pastillas|grotesco|logo-ajeno|interfaz-grafica|marca-de-agua"],
 "punto_focal": {"claro": true, "que": ""},
 "color": {"vivo": "apagado|medio|vivo", "temperatura": "calida|neutra|fria", "paleta": "2-3 colores"},
 "sirve_para": ["3 frases de guión que este clip podría ilustrar"],
 "tags": ["5-10 palabras clave"]
}"""

_lock = threading.Lock()


def _firma(p):
    s = p.stat()
    return f"{s.st_size}-{int(s.st_mtime)}"


def _sin_audio(p):
    """El b-roll es mudo pero muchos clips traen PISTA de audio, y Gemma la rechaza («Audio input
    modality is not enabled for this model»). Se manda sólo el video, sin re-encodear."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-an", "-c:v", "copy", "-f", "mp4",
                        "-movflags", "frag_keyframe+empty_moov", "pipe:1"], capture_output=True)
    return r.stdout if r.returncode == 0 and r.stdout else p.read_bytes()


def leer_json(txt):
    """⚠ 23 de 180 respuestas (13 %, 2026-09-24) traían el JSON COMPLETO + una «}» o «]}» de más al final
    («Extra data»). raw_decode lee el primer objeto y descarta la cola; sólo si ni eso parsea queda `_crudo`."""
    try:
        return json.loads(txt)
    except json.JSONDecodeError:
        try:
            obj, _ = json.JSONDecoder().raw_decode(txt.lstrip())
            return obj if isinstance(obj, dict) else {"_crudo": txt}
        except json.JSONDecodeError:
            return {"_crudo": txt}


class Rotador:
    """Varias claves (= varios proyectos = varios topes diarios del nivel gratis). Cuando una da TOPE DIARIO se
    pasa a la siguiente y se reintenta el MISMO clip; sólo si se agotan todas se corta (Leandro, 2026-09-24:
    «tope gratis día a día siempre; que una llegue al tope y sigas con la próxima»).
    Orden: GEMINI_API_KEY(S) del entorno · ~/.gemini_keys (una por línea) · ~/.gemini_key."""

    def __init__(self):
        ks = []
        for v in (os.environ.get("GEMINI_API_KEY", ""), os.environ.get("GEMINI_API_KEYS", "")):
            ks += [x.strip() for x in v.replace(";", ",").split(",")]
        for f in (Path.home() / ".gemini_keys", Path.home() / ".gemini_key"):
            if f.exists():
                ks += [x.strip().strip('"') for x in f.read_text(encoding="utf-8").splitlines()]
        self.claves = list(dict.fromkeys(k for k in ks if k and not k.startswith("#")))
        self.clis = [genai.Client(api_key=k) for k in self.claves]
        self.i, self.lock = 0, threading.Lock()

    def actual(self):
        with self.lock:
            return (self.i, self.clis[self.i]) if self.i < len(self.clis) else (None, None)

    def agotar(self, i, motivo="TOPE DIARIO"):
        with self.lock:
            if i == self.i:          # otro hilo puede haberla agotado ya
                self.i += 1
                sig = f"sigo con la {self.i + 1}" if self.i < len(self.clis) else "no quedan claves"
                print(f"!! clave {i + 1}/{len(self.clis)} (…{self.claves[i][-6:]}) {motivo} → {sig}", flush=True)


GEMMA = "gemma-4-26b-a4b-it"
CUADROS, ANCHO = 4, 512        # Gemma: POCOS cuadros chicos (Leandro 04-10: «obviamente no en cada cuadro»)
TOKENS = {"in": 0, "out": 0, "n": 0}   # seguimiento de la corrida (Leandro 04-10: «haz seguimiento de tokens»)
TOPE_TOKENS = 400_000          # `--tope-tokens N`: la corrida CORTA al pasarlo (no se gasta a ciegas)


def _dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def _cuadros(p, n=CUADROS):
    """n cuadros JPEG repartidos (10 %…90 % del clip), a ANCHO px: lo mínimo para que Gemma vea la secuencia."""
    d = _dur(p) or 4.0
    ts = [d * (0.1 + 0.8 * k / max(1, n - 1)) for k in range(n)]
    out = []
    for t in ts:
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(p), "-frames:v", "1",
                            "-vf", f"scale={ANCHO}:-2", "-q:v", "4", "-f", "image2", "-c:v", "mjpeg", "pipe:1"],
                           capture_output=True)
        if r.returncode == 0 and r.stdout:
            out.append((t, r.stdout))
    return d, out


def _contar(r):
    u = getattr(r, "usage_metadata", None)
    tin = int(getattr(u, "prompt_token_count", 0) or 0)
    tout = int(getattr(u, "candidates_token_count", 0) or 0)
    with _lock:
        TOKENS["in"] += tin; TOKENS["out"] += tout; TOKENS["n"] += 1
    return tin + tout


def analizar(rot, p, modelo):
    gemma = modelo.startswith("gemma")
    if gemma:
        dur, cuadros = _cuadros(p)
        if not cuadros:
            return {"_error": "sin cuadros (ffmpeg)"}
        intro = (f"Te paso {len(cuadros)} CUADROS en orden de un clip de b-roll MUDO de {dur:.1f} s, tomados en "
                 + ", ".join(f"t={t:.1f} s" for t, _ in cuadros)
                 + ". No ves el video entero: inferí la línea de tiempo y la acción a partir de esos cuadros.\n")
        partes = [types.Part(inline_data=types.Blob(data=b, mime_type="image/jpeg")) for _, b in cuadros]
        contenido = partes + [intro + PREGUNTA.split("\n", 2)[2]]
    else:
        datos = _sin_audio(p)
        contenido = [types.Part(inline_data=types.Blob(data=datos, mime_type="video/mp4"),
                                video_metadata=types.VideoMetadata(fps=4)), PREGUNTA]
    intento = 0
    while intento < 6:
        i, cli = rot.actual()
        if cli is None:
            return {"_error": "TOPE DIARIO"}
        try:
            t0 = time.time()
            r = cli.models.generate_content(
                model=modelo, contents=contenido,
                # Resolución NORMAL, no LOW (Leandro 24-09: «lo que genere mejor resultado»): LOW pierde el
                # texto chico quemado, que es justo uno de los descartes que más importan.
                # (Gemma no acepta response_mime_type JSON: el JSON se pide en el texto y se parsea igual.)
                config=None if gemma else types.GenerateContentConfig(response_mime_type="application/json"))
            tok = _contar(r)
            txt = (r.text or "").strip()
            if txt.startswith("```"):
                txt = txt.strip("`").split("\n", 1)[-1].rsplit("```", 1)[0]
            out = leer_json(txt)
            out["_seg"] = round(time.time() - t0, 1)
            out["_tokens"] = tok
            if gemma:
                out["_fuente"] = f"{len(cuadros)} cuadros {ANCHO}px"
            return out
        except Exception as e:  # noqa: BLE001
            s = str(e)
            # La cuota agotada del nivel gratis NO dice «per day»: dice «exceeded your current quota»
            # (R64, 24-09: el script siguió reintentando y quemó 22 clips en error).
            # 403 PERMISSION_DENIED «Your project has been denied access» / clave inválida (2026-09-24): la
            # clave está muerta, no el clip — sin esto quemaba cada clip como error con la clave 2.
            muerta = "PERMISSION_DENIED" in s or "API_KEY_INVALID" in s or "API key not valid" in s
            # Clave con SALDO PREPAGO (…X29A, US$5): al agotarse el crédito se pasa a las gratuitas
            # (Leandro 2026-09-24). El mensaje exacto no se vio todavía: se cubren las formas probables.
            # ⚠ el mensaje de TOPE del nivel gratis también dice «check your plan and billing details»: se
            # chequea el tope PRIMERO; «sin saldo» es sólo lo que no es tope (y no lleva «billing» a secas).
            tope = "RESOURCE_EXHAUSTED" in s and ("per day" in s.lower() or "exceeded your current quota" in s)
            sin_saldo = not tope and any(w in s.lower() for w in ("credit", "prepay", "balance", "saldo"))
            if muerta or tope or sin_saldo:
                rot.agotar(i, "INHABILITADA" if muerta else ("TOPE DIARIO" if tope else "SIN SALDO"))
                continue
            if intento == 5 or not any(c in s for c in ("503", "429", "500", "UNAVAILABLE", "RESOURCE_EXHAUSTED")):
                return {"_error": s[:300]}
            time.sleep(6 * 2 ** intento)
            intento += 1


def clips_de(args):
    if not args:
        base = [BANCO]
    else:
        base = [Path(a) if Path(a).is_absolute() else BANCO / a for a in args]
    out = []
    for b in base:
        todos = [b] if b.is_file() else sorted(b.rglob("*.mp4"))
        out += [p for p in todos if not any(s in p.parts for s in SALTEAR)]
    return out


def resumen(idx):
    for k, v in sorted(idx.items()):
        if "_error" in v or "_crudo" in v:
            print(f"!! {k}  {v.get('_error', 'json inválido')[:80]}")
            continue
        banderas = [b for b, c in (("NOCHE", v.get("noche")), ("EXT", v.get("exterior")),
                                   ("TEXTO", bool(v.get("texto_visible"))),
                                   ("HABLA", any(p.get("boca_se_mueve_como_hablando") for p in v.get("personas") or [])),
                                   ("PROBLEMA", bool([e for e in v.get("elementos_problema") or [] if e]))) if c]
        mv = v.get("mejor_ventana_2s") or {}
        print(f"{k[:70]:70} {v.get('pasa_algo','?'):4} {v.get('estilo','?')[:14]:14} "
              f"vent {mv.get('desde','?')}-{mv.get('hasta','?')} {' '.join(banderas)}")


def main():
    a = sys.argv[1:]
    modelo, hilos = "gemini-3.5-flash", 4
    rehacer = "--rehacer" in a
    global SALIDA
    if "--salida" in a:
        i = a.index("--salida"); SALIDA = Path(a[i + 1]); del a[i:i + 2]
    if "--modelo" in a:
        i = a.index("--modelo"); modelo = a[i + 1]; del a[i:i + 2]
    if "--hilos" in a:
        i = a.index("--hilos"); hilos = int(a[i + 1]); del a[i:i + 2]
    global TOPE_TOKENS
    if "--tope-tokens" in a:
        i = a.index("--tope-tokens"); TOPE_TOKENS = int(a[i + 1]); del a[i:i + 2]
    if "--gemma" in a:
        a.remove("--gemma"); modelo = GEMMA
    a = [x for x in a if x != "--rehacer"]
    idx = json.loads(SALIDA.read_text(encoding="utf-8")) if SALIDA.exists() else {}
    if "--resumen" in a:
        return resumen(idx)
    pend = []
    for p in clips_de(a):
        k = p.relative_to(BANCO).as_posix()
        v = idx.get(k)
        # `_crudo` = Gemini devolvió JSON roto (2 de 19 el 2026-09-24): se reintenta igual que un error
        if rehacer or not v or v.get("_firma") != _firma(p) or "_error" in v or "_crudo" in v:
            pend.append((k, p))
    print(f"banco: {len(idx)} ya indexados · {len(pend)} por analizar · modelo {modelo} · {hilos} hilos", flush=True)
    rot = Rotador()
    print(f"claves: {len(rot.claves)}", flush=True)
    hechos, t0 = 0, time.time()
    with ThreadPoolExecutor(hilos) as ex:
        futs = {ex.submit(analizar, rot, p, modelo): (k, p) for k, p in pend}
        for f in as_completed(futs):
            k, p = futs[f]
            r = f.result()
            r["_firma"], r["_modelo"] = _firma(p), modelo
            with _lock:
                idx[k] = r
                hechos += 1
                if hechos % 5 == 0 or hechos == len(pend):
                    tmp = SALIDA.with_suffix(".tmp")
                    tmp.write_text(json.dumps(idx, ensure_ascii=False, indent=1), encoding="utf-8")
                    os.replace(tmp, SALIDA)
            estado = r.get("_error", "")[:60] or f"{r.get('pasa_algo','?')} · {r.get('descripcion','')[:60]}"
            tot = TOKENS["in"] + TOKENS["out"]
            print(f"[{hechos}/{len(pend)} · {time.time()-t0:5.0f}s · {r.get('_tokens', 0):>5} tok · Σ {tot:,}] "
                  f"{k[:50]}  {estado}", flush=True)
            if r.get("_error") == "TOPE DIARIO":
                print(f"!! TOPE DIARIO en las {len(rot.claves)} claves: se retoma mañana con el mismo comando.",
                      flush=True)
                ex.shutdown(cancel_futures=True)
                break
            if tot >= TOPE_TOKENS:
                print(f"!! TOPE DE TOKENS de la corrida ({tot:,} ≥ {TOPE_TOKENS:,}): corto. Subirlo con "
                      "`--tope-tokens N` sólo a propósito.", flush=True)
                ex.shutdown(cancel_futures=True)
                break
    tmp = SALIDA.with_suffix(".tmp")
    tmp.write_text(json.dumps(idx, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, SALIDA)
    n = max(1, TOKENS["n"])
    print(f"TOKENS {modelo}: {TOKENS['in'] + TOKENS['out']:,} en {TOKENS['n']} pedidos (entrada {TOKENS['in']:,} · "
          f"salida {TOKENS['out']:,}) · {(TOKENS['in'] + TOKENS['out']) / n:,.0f} por clip · "
          f"quedan en ~/.gemini_uso (`uso_gemini.py`, tarea «banco de b-roll»)", flush=True)


if __name__ == "__main__":
    main()
