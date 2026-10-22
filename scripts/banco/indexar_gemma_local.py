# -*- coding: utf-8 -*-
"""indexar_gemma_local.py — completa `_INDICE_GEMINI.json` con Gemma-4-E4B en la GPU LOCAL (0 tokens de Claude, 0 de
Gemini): los clips del banco SIN descripción (o con `_error`/`_crudo`) reciben una entrada compatible con la de
`indexar_gemini.py` (descripcion · estilo · personas · texto_visible · frasco_mentra · sirve_para · tags…) y además
los campos que pedía la elección por frase (Leandro 07-10, «los b-rolls no pegan»):
  accion       qué PASA en el clip (no sólo el objeto; IMPREVISTOS: «el automático no mira la ACCIÓN»)
  real_o_3d    real | 3d | animado-2d (el ginkgo 3D pasó por real)
  hay_persona  para la regla ≥ 70 % sin persona
  es_endcard   placa con texto de oferta (la endcard `r69-c2_frascos-sobre-musgo` pasó como b-roll)

    "C:/Program Files/Python312/python.exe" scripts/banco/indexar_gemma_local.py            # todo lo pendiente
    … --limite 3        # sólo N (prueba)          … --rehacer-local   # re-hace lo que ya hizo este script

Sin parar (Leandro 07-10, noche): un clip que falla se anota (`_intentos_local`) y se sigue; 2 fallos = se saltea.
Se guarda DESPUÉS DE CADA CLIP releyendo el JSON (otra sesión puede haberlo tocado). Primero los clips sin persona
según `_INDICE_LOCAL.json` (los que más faltan). Toma el candado de GPU (`scripts/comun/gpu_lock.py`) toda la corrida.
Log: una línea por clip. Velocidad medida: ver la línea final («s/clip»).
"""
import gc
import json
import os
import re
import subprocess
import sys
import time
import traceback
from io import BytesIO
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[2]
for p in (str(RAIZ), str(RAIZ / "scripts"), str(RAIZ / "scripts" / "analisis")):
    if p not in sys.path:
        sys.path.insert(0, p)
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402  (09-10: ninguna ventana de consola visible)

BANCO = Path.home() / "Downloads" / "BANCO CLIPS MENTRA LABS"
SALIDA = BANCO / "_INDICE_GEMINI.json"
LOCAL = BANCO / "_INDICE_LOCAL.json"
SALTEAR = ("_DESCARTADOS", "_DUPLICADOS")
MODELO = "gemma-4-E4B-it local"
CUADROS, ANCHO = 4, 512
MAX_NUEVOS = 420    # pregunta corta: ~260-280 tokens de salida. Con 300, ~3,5 % salía CORTADO en "tags" (JSON roto que
                    # al reintentar se corta igual; medido 07-10 con llama, que además formatea con sangría).
SOFT = 280          # tokens por imagen (70/140/280/560). 4 cuadros × 280 llenaba la VRAM (7,45/8,2 GB) y Windows
                    # desbordaba a RAM → GPU al 0 % y 273 s/clip (07-10).
MOSAICO = True      # default medido 07-10: 1 mosaico 2×2 a 280 = 720 tok de entrada, pico 6,27 GB, 75-104 s/clip
                    # (4 cuadros a 140: 68-227 s; fp8: 65-184 s, sin ventaja). `--cuadros-sueltos` vuelve a 4 imágenes.

PREGUNTA = """Sos asistente de edición de anuncios verticales de un gotero sublingual para el pitido en el oído
(tinnitus). Estas 4 imágenes son cuadros de UN clip de b-roll mudo, en orden (10 %, 37 %, 63 %, 90 % del clip).
Describí lo que se ve en el CLIP (nunca digas «mosaico», «cuadros» ni «imagen»). NO supongas que aparece el gotero,
un frasco o una persona: nombralos SÓLO si se ven (la mayoría de los clips no los tienen). Respondé SOLO un JSON válido,
en español, CORTO, con HECHOS observables:
{
 "descripcion": "una oración corta: sujeto, qué hace, dónde",
 "accion": "qué pasa a lo largo del clip, en pocas palabras (o 'nada')",
 "pasa_algo": "si|poco|no",
 "estilo": "3d-limpio-esquema|3d-dorado-cinematico|producto-real|selfie|acting|escena-sin-persona|otro",
 "real_o_3d": "real|3d|animado-2d",
 "hay_persona": false,
 "personas": [{"genero": "mujer|hombre", "edad_aprox": 0}],
 "solo_manos": false,
 "mira_a_camara": false,
 "producto_en_mano": false,
 "texto_visible": "texto SUPERPUESTO legible (NO la etiqueta de un frasco) o \\"\\"",
 "es_endcard": false,
 "frasco_mentra": {"aparece": false},
 "noche": false, "exterior": false,
 "sirve_para": ["3 frases MUY cortas de guión que este clip ilustraría"],
 "tags": ["5 palabras clave"]
}
es_endcard = true sólo si es una placa gráfica con frases de oferta (precio, 2x1, garantía, envío gratis, 'conseguí el tuyo').
mira_a_camara = true si la persona mira al lente; producto_en_mano = true si sostiene un frasco/gotero/producto."""
# 09-10 (Leandro): el b-roll de PERSONA real (no 3d) se divide en dos: 1) mira a cámara con el producto en mano ·
# 2) NO mira a cámara y/o está haciendo algo (si no mira, por lo general está transmitiendo/haciendo otra cosa).
# → `tipo_ugc` = "camara-producto" | "haciendo-algo" (`_tipo_ugc`). Lo ya descrito sin estos campos recibe sólo
# PREGUNTA_CLASE (corta) y se FUSIONA con su entrada: no se pisa la descripción (muchas son de Gemini, más ricas).
PREGUNTA_CLASE = """Estas 4 imágenes son cuadros de UN clip de b-roll, en orden. Respondé SOLO un JSON válido:
{"mira_a_camara": false, "producto_en_mano": false}
mira_a_camara = true si la persona mira al lente la mayor parte del clip; producto_en_mano = true si sostiene un
frasco/gotero/producto."""
CAMPOS_CLASE = ("mira_a_camara", "producto_en_mano")
# 07-10: la versión larga (plano, punto_focal, mira_a_camara, cantidad_personas, 10 tags) salía en ~350 tokens a ~0,25 s
# c/u; esta, ~150-200. Con el mosaico Gemma describía «Un mosaico 2x2 muestra…»: esas entradas se re-hacen solas
# (`_describe_mosaico` en `pendientes`).


_PROMPTS = None


def _pista(k):
    """Leandro 07-10: «los nombres de los clips pueden dar info extra, no lo dejes de lado». Nombre + carpeta (+ el
    prompt de Veo con que se generó, si está en `_PROMPT_ORIGEN.json`) van como PISTA; los nombres a veces mienten
    (IMPREVISTOS), por eso manda lo que se ve."""
    global _PROMPTS
    if _PROMPTS is None:
        try:
            _PROMPTS = json.loads((BANCO / "_PROMPT_ORIGEN.json").read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            _PROMPTS = {}
    carpeta, _, nombre = k.rpartition("/")
    nombre = re.sub(r"[_\-]+", " ", re.sub(r"_?\d{8,}.*$", "", nombre.rsplit(".", 1)[0])).strip()
    s = f"\nPISTA (puede estar equivocada; si no coincide con lo que se ve, manda lo que se ve): carpeta «{carpeta}», nombre «{nombre}»"
    po = _PROMPTS.get(k)
    po = (" ".join(str(po.get(c, "")) for c in ("prompt_imagen", "prompt_veo", "prompt") if po.get(c))
          if isinstance(po, dict) else (po or ""))
    if po:
        s += f", prompt con que se generó: «{str(po)[:300]}»"
    return s + "."


def _firma(p):
    s = p.stat()
    return f"{s.st_size}-{int(s.st_mtime)}"


def _dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True, **kwargs_sin_ventana())
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def _cuadros(p):
    from PIL import Image
    d = _dur(p) or 4.0
    out = []
    for k in range(CUADROS):
        t = d * (0.1 + 0.8 * k / (CUADROS - 1))
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(p), "-frames:v", "1",
                            "-vf", f"scale={ANCHO}:-2", "-q:v", "4", "-f", "image2", "-c:v", "mjpeg", "pipe:1"],
                           capture_output=True, **kwargs_sin_ventana())
        if r.returncode == 0 and r.stdout:
            out.append(Image.open(BytesIO(r.stdout)).convert("RGB"))
    if MOSAICO and len(out) >= 2:
        w, h = out[0].size
        m = Image.new("RGB", (w * 2, h * ((len(out) + 1) // 2)))
        for i, im in enumerate(out):
            m.paste(im.resize((w, h)), ((i % 2) * w, (i // 2) * h))
        out = [m]
    return d, out


def _cortado(txt):
    """La salida llegó al tope de tokens a mitad del JSON (07-10: ~3-5 % «JSON ROTO», cortados en "tags")."""
    t = (txt or "").strip().rstrip("`").strip()
    return bool(t) and "{" in t and not t.endswith("}")


def _json(txt):
    t = txt.strip()
    if t.startswith("```"):
        t = t.strip("`").split("\n", 1)[-1].rsplit("```", 1)[0]
    i, j = t.find("{"), t.rfind("}")
    return json.loads(t[i:j + 1])


def _leer(path):
    for _ in range(5):
        try:
            return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        except (json.JSONDecodeError, OSError):
            time.sleep(1)
    raise RuntimeError(f"no pude leer {path}")


def _guardar(k, v):
    idx = _leer(SALIDA)          # releer: otra sesión puede haber escrito
    idx[k] = v
    tmp = SALIDA.with_suffix(".gemma.tmp")
    with tmp.open("w", encoding="utf-8") as f:   # fsync: un apagón no deja el índice entero vacío (09-10)
        f.write(json.dumps(idx, ensure_ascii=False, indent=1))
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, SALIDA)


def _sin_persona(loc, k):
    v = loc.get(k) or {}
    try:
        return (v.get("pose") or {}).get("frac_con_persona", 1) == 0 and (v.get("cara") or {}).get("frac_con_cara", 1) == 0
    except AttributeError:
        return False


def _describe_mosaico(v):
    """Entrada local que describe la GRILLA y no el clip («Un mosaico 2x2 muestra…», «cuatro tomas…»): se re-hace."""
    if not v or not str(v.get("_modelo", "")).endswith("local") or v.get("_intentos_mosaico", 0) >= 1:
        return False
    d = str(v.get("descripcion", "")).lower()
    return any(w in d for w in ("mosaico", "cuadrícula", "cuatro tomas", "cuatro cuadros", "4 cuadros", "2x2", "2×2"))


def _es_persona_real(v, k=""):
    estilo = str(v.get("estilo", "")).lower()
    return bool(v.get("hay_persona") or v.get("personas")) and not v.get("solo_manos") \
        and str(v.get("real_o_3d", "real")) == "real" and "/3d/" not in f"/{k}" \
        and not any(w in estilo for w in ("3d", "animad", "sin-persona"))


def _sin_pista(v):
    return bool(v) and "local" in str(v.get("_fuente", "")) and "pista" not in str(v.get("_fuente", "")) \
        and "descripcion" in v


def _solo_clase(v, k=""):
    """Descrito y bien, persona real, pero sin la clase de 09-10 → sólo PREGUNTA_CLASE (2 fallos = se deja)."""
    return bool(v) and bool(v.get("descripcion")) and "_error" not in v and "_crudo" not in v and not _sin_pista(v) \
        and _es_persona_real(v, k) and "mira_a_camara" not in v and v.get("_intentos_clase", 0) < 2


def _tipo_ugc(v, k=""):
    if "mira_a_camara" not in v or not _es_persona_real(v, k):
        return None
    return "camara-producto" if v.get("mira_a_camara") and v.get("producto_en_mano") else "haciendo-algo"


def _pregunta_para(k, previo):
    """→ (pregunta, es_clase)."""
    clase = _solo_clase(previo, k)
    base = PREGUNTA_CLASE if clase else PREGUNTA + _pista(k)
    if MOSAICO:
        base = base.replace("Estas 4 imágenes son cuadros", "Esta imagen es un mosaico 2×2 (izq→der, arriba→abajo) con 4 cuadros")
    return base, clase


def _cerrar_entrada(k, p, previo, out, clase, fuente):
    """Arma la entrada a guardar → (entrada | None si no hay que guardar, ok)."""
    ok = "_error" not in out and "_crudo" not in out
    if clase:
        if not ok or not all(c in out for c in CAMPOS_CLASE):
            return {**previo, "_intentos_clase": previo.get("_intentos_clase", 0) + 1}, False
        e = {**previo, **{c: bool(out[c]) for c in CAMPOS_CLASE}, "_clase_modelo": MODELO}
        e["tipo_ugc"] = _tipo_ugc(e, k)
        return e, True
    out["_modelo"], out["_firma"] = MODELO, _firma(p)
    out["_fuente"] = fuente
    if _describe_mosaico(previo):
        out["_intentos_mosaico"] = previo.get("_intentos_mosaico", 0) + 1   # una sola re-hecha, sin bucle
    if not ok:
        out["_intentos_local"] = previo.get("_intentos_local", 0) + 1
    t = _tipo_ugc(out, k)
    if t:
        out["tipo_ugc"] = t
    return out, ok


def pendientes(rehacer_local=False):
    idx = _leer(SALIDA)
    loc = _leer(LOCAL) if LOCAL.exists() else {}
    pend = []
    for p in sorted(BANCO.rglob("*.mp4")):
        if any(s in p.parts for s in SALTEAR):
            continue
        k = p.relative_to(BANCO).as_posix()
        v = idx.get(k)
        if v and v.get("_intentos_local", 0) >= 2 and ("_error" in v or "_crudo" in v) \
                and not _es_transitorio(v.get("_error", "")):   # un OOM viejo no condena al clip
            continue
        falta = not v or "_error" in v or "_crudo" in v or not v.get("descripcion")
        # 07-10: lo descrito en local ANTES de la pista del nombre/prompt se re-hace una vez (va al final de la cola)
        if _sin_pista(v) and not falta:
            pend.append((2, k, p))
            continue
        if falta or (rehacer_local and v.get("_modelo") == MODELO) or _describe_mosaico(v):
            pend.append((0 if _sin_persona(loc, k) else 1, k, p))
        elif _solo_clase(v, k):        # 09-10: sólo la clase cámara/producto, al final de la cola
            pend.append((3, k, p))
    pend.sort(key=lambda x: (x[0], x[1]))
    return [(k, p) for _, k, p in pend]


LLAMA = Path(r"C:/Users/user/AppData/Local/Microsoft/WinGet/Packages/ggml.llamacpp_Microsoft.Winget.Source_8wekyb3d8bbwe/llama-server.exe")
SNAP = Path(os.path.expanduser("~/.cache/huggingface/hub/models--unsloth--gemma-4-E4B-it-GGUF/snapshots"))
PUERTO = 8098
MODELO_LLAMA = "gemma-4-E4B-it llama.cpp Q4_K_M"
MOTOR_DEFAULT = "auto"   # 07-10: llama.cpp Q4_K_M = 5-10 s/clip con el modelo ENTERO en memoria DEDICADA de la GPU, pero
                         # el driver Vulkan a veces lo deja en 2 GB dedicada + 3,9 GB COMPARTIDA → 52-58 s/clip (peor que hf
                         # CUDA, 26-30 s). «auto» arranca llama, MIDE la memoria dedicada del proceso y, si no está entera
                         # (< LLAMA_DEDICADA_MIN), lo cierra y sigue con hf. Nadie tiene que mirar el log para decidir.
LLAMA_DEDICADA_MIN = 4000   # MiB: modelo 4,7 GB → con < 4000 dedicada está repartido en memoria compartida
TRANSITORIOS = ("out of memory", "CUDA OOM", "CUDA error", "URLError", "Connection", "timed out", "WinError 10061")
TRANSITORIOS_SEGUIDOS_MAX = 3   # tantos errores de GPU/servidor seguidos = la GPU la tiene otro: salir con código 3


def _es_transitorio(err):
    """Un error de GPU/servidor NO es culpa del clip: no suma `_intentos_local` (antes: OOM por otra sesión en la GPU
    → 2 «fallos» → clip salteado para siempre, 07-10)."""
    return any(t.lower() in str(err).lower() for t in TRANSITORIOS)


def _ded_mib(pid):
    """Memoria DEDICADA de la GPU de un proceso (Windows; `nvidia-smi` dice [N/A] por proceso)."""
    r = subprocess.run(["powershell", "-NoProfile", "-Command",
                        f"(Get-Counter '\\GPU Process Memory(pid_{pid}_*)\\Dedicated Usage' -ErrorAction SilentlyContinue)"
                        ".CounterSamples | Measure-Object CookedValue -Sum | % { [int64]$_.Sum }"],   # entero: el
                       # Windows en español imprime «945541120,00» con coma y float() devolvía 0 (07-10)
                       capture_output=True, text=True, **kwargs_sin_ventana())
    try:
        return float(r.stdout.strip() or 0) / 2 ** 20
    except ValueError:
        return 0.0


def _matar_llama_huerfanos():
    """Matar el python que corría el indexado NO mata `llama-server.exe`: queda ocupando la VRAM (07-10)."""
    subprocess.run(["taskkill", "/F", "/IM", "llama-server.exe"], capture_output=True, **kwargs_sin_ventana())


def _vram_mib():
    r = subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
                       capture_output=True, text=True, **kwargs_sin_ventana())
    try:
        return float(r.stdout.strip().splitlines()[0])
    except (ValueError, IndexError):
        return 0.0


def _lanzar_llama():
    """llama-server (Vulkan) UNA vez para toda la corrida. Devuelve (proceso, log). Lecciones C2 (IMPREVISTOS):
    --image-min/max-tokens valen para todo el servidor · --reasoning off · cerrar sólo nuestro PID."""
    import urllib.request
    ggufs = list(SNAP.glob("*/gemma-4-E4B-it-Q4_K_M.gguf"))
    if not ggufs:
        raise RuntimeError("falta unsloth/gemma-4-E4B-it-GGUF (Q4_K_M + mmproj-F16) en el caché de HF")
    gguf = ggufs[0]
    _matar_llama_huerfanos()
    cmd = [str(LLAMA), "-m", str(gguf), "--mmproj", str(gguf.parent / "mmproj-F16.gguf"), "-ngl", "99", "-c", "4096",
           "-np", "1", "--image-min-tokens", str(SOFT), "--image-max-tokens", str(SOFT), "--reasoning", "off",
           "-fa", "on", "--port", str(PUERTO), "--host", "127.0.0.1", "--no-warmup"]
    log = open(RAIZ / "analisis" / "auditoria-broll" / "_llama_server.log", "w", encoding="utf8")
    pr = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT, **kwargs_sin_ventana())
    for _ in range(600):
        if pr.poll() is not None:
            raise RuntimeError("llama-server murió; ver analisis/auditoria-broll/_llama_server.log")
        try:
            if urllib.request.urlopen(f"http://127.0.0.1:{PUERTO}/health", timeout=2).status == 200:
                return pr
        except Exception:  # noqa: BLE001
            time.sleep(1)
    pr.terminate()
    raise RuntimeError("llama-server no quedó listo en 10 min")


def _preguntar_llama(ims, pregunta, max_nuevos):
    import base64
    import urllib.request
    cont = []
    for im in ims:
        b = BytesIO()
        im.save(b, format="JPEG", quality=92)
        cont.append({"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()}})
    cont.append({"type": "text", "text": pregunta})
    cuerpo = {"messages": [{"role": "user", "content": cont}], "temperature": 0, "max_tokens": max_nuevos,
              "response_format": {"type": "json_object"}}
    rq = urllib.request.Request(f"http://127.0.0.1:{PUERTO}/v1/chat/completions", json.dumps(cuerpo).encode(),
                                {"Content-Type": "application/json"})
    r = json.loads(urllib.request.urlopen(rq, timeout=600).read())
    return (r["choices"][0]["message"]["content"] or "").strip(), r["usage"]["prompt_tokens"], r["usage"]["completion_tokens"]


def _main_llama(pend, perfil, auto=False):
    """→ código de salida, o None si `auto` y llama quedó en memoria compartida (el que llama sigue con hf)."""
    from scripts.comun import gpu_lock
    global MODELO
    t_ini = time.time()
    hechos = fallos = seguidos = 0
    with gpu_lock.gpu("indexar_gemma_local llama (banco, noche)"):
        pr = _lanzar_llama()
        ded = _ded_mib(pr.pid)
        print(f"llama-server listo (pid {pr.pid}) · dedicada {ded:.0f} MiB · GPU total {_vram_mib():.0f} MiB", flush=True)
        if auto and ded < LLAMA_DEDICADA_MIN:
            print(f"   llama en memoria COMPARTIDA ({ded:.0f} < {LLAMA_DEDICADA_MIN} MiB dedicada): lo cierro y sigo con hf",
                  flush=True)
            pr.terminate()
            _matar_llama_huerfanos()
            return None
        MODELO = MODELO_LLAMA
        try:
            for n, (k, p) in enumerate(pend, 1):
                t0 = time.time()
                previo = _leer(SALIDA).get(k) or {}
                pregunta, clase = _pregunta_para(k, previo)
                try:
                    dur, ims = _cuadros(p)
                    if not ims:
                        raise RuntimeError("ffmpeg no sacó cuadros")
                    t_ff = time.time() - t0
                    txt, n_in, n_out = _preguntar_llama(ims, pregunta, MAX_NUEVOS)
                    if _cortado(txt):     # salida cortada por el tope de tokens → otra vez con el doble
                        txt, n_in, n_out = _preguntar_llama(ims, pregunta, MAX_NUEVOS * 2)
                    if perfil:
                        print(f"   perfil: ffmpeg {t_ff:.1f}s · gemma {time.time() - t0 - t_ff:.1f}s · entrada {n_in} tok · "
                              f"salida {n_out} tok · VRAM {_vram_mib() / 1024:.2f} GB (toda la GPU)", flush=True)
                    try:
                        out = _json(txt)
                    except (json.JSONDecodeError, ValueError):
                        out = {"_crudo": txt[:1500]}
                    out["_tokens"] = n_in
                except Exception as e:  # noqa: BLE001 — sin parar
                    out = {"_error": f"{type(e).__name__}: {str(e)[:250]}"}
                if "_error" in out and _es_transitorio(out["_error"]):
                    seguidos += 1
                    print(f"[{n}/{len(pend)}] {k[:55]}  TRANSITORIO ({out['_error'][:60]}): no cuenta como fallo", flush=True)
                    if seguidos >= TRANSITORIOS_SEGUIDOS_MAX:
                        print("GPU OCUPADA (errores transitorios seguidos): salgo con código 3", flush=True)
                        return 3
                    continue
                seguidos = 0
                out["_seg"] = round(time.time() - t0, 1)
                fuente = (f"{CUADROS} cuadros {ANCHO}px local llama.cpp" + (" mosaico" if MOSAICO else "") +
                          f" soft{SOFT} pista")
                crudo = out
                out, ok = _cerrar_entrada(k, p, previo, out, clase, fuente)
                hechos, fallos = hechos + ok, fallos + (not ok)
                _guardar(k, out)
                est = (crudo.get("_error") or ("JSON ROTO" if "_crudo" in crudo else
                       (f"clase → {out.get('tipo_ugc')}" if clase else
                        f"{out.get('real_o_3d', '?')} · pers {out.get('hay_persona')} · {out.get('tipo_ugc') or ''} · "
                        f"{str(out.get('descripcion', ''))[:70]}")))
                print(f"[{n}/{len(pend)} · {out['_seg']:5.1f}s · {time.time() - t_ini:6.0f}s] {k[:55]}  {est}", flush=True)
        finally:
            pr.terminate()
            try:
                pr.wait(30)
            except subprocess.TimeoutExpired:
                pr.kill()
            _matar_llama_huerfanos()
    tot = time.time() - t_ini
    print(f"FIN: {hechos} ok · {fallos} fallos · {tot / 60:.0f} min · {tot / max(1, hechos + fallos):.0f} s/clip", flush=True)
    return 0


def main():
    a = sys.argv[1:]
    if "-h" in a or "--help" in a:   # 09-10: sin esto, --help lanzaba el supervisor entero
        print(__doc__)
        return
    global SOFT, MOSAICO, MAX_NUEVOS, MODELO
    if "--soft" in a:
        SOFT = int(a[a.index("--soft") + 1])
    if "--max-nuevos" in a:
        MAX_NUEVOS = int(a[a.index("--max-nuevos") + 1])
    MOSAICO = "--cuadros-sueltos" not in a
    perfil = "--perfil" in a
    limite = int(a[a.index("--limite") + 1]) if "--limite" in a else None
    motor = a[a.index("--motor") + 1] if "--motor" in a else MOTOR_DEFAULT
    pend = pendientes("--rehacer-local" in a)
    if "--solo" in a:      # `--solo clave1,clave2`: re-hace esos clips (claves del banco), estén o no hechos
        claves = a[a.index("--solo") + 1].split(",")
        pend = [(k, BANCO / k) for k in claves if (BANCO / k).exists()]
    if limite:
        pend = pend[:limite]
    print(f"pendientes: {len(pend)} · modelo {MODELO}", flush=True)
    if not pend:
        print("NADA PENDIENTE", flush=True)
        return 0
    # 07-10: «que corra toda la noche» se lanzó como prueba en primer plano, la sesión se cerró y a la mañana había 0
    # clips. Una corrida LARGA (sin --limite/--solo) arranca SOLA el supervisor como proceso INDEPENDIENTE de la
    # sesión y sale; el supervisor llama a este script con INDEXAR_SUPERVISADO=1.
    if not os.environ.get("INDEXAR_SUPERVISADO") and not limite and "--solo" not in a and "--aca" not in a \
            and len(pend) > 20:
        return _lanzar_supervisor_independiente(a)
    if motor in ("llama", "auto"):
        r = _main_llama(pend, perfil, auto=(motor == "auto"))
        if r is not None:
            return r
    return _main_hf(pend, perfil)


def _lanzar_supervisor_independiente(a):
    log = RAIZ / "analisis" / "auditoria-broll" / "_gemma_local.log"
    cmd = [sys.executable, str(RAIZ / "scripts" / "banco" / "supervisor_indexado.py")]
    if "--motor" in a:
        cmd += ["--motor", a[a.index("--motor") + 1]]
    f = log.open("a", encoding="utf-8")
    # CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP. NO DETACHED_PROCESS: sin consola, cada hijo de consola
    # (nvidia-smi, ffmpeg, llama-server, el indexador) abre su PROPIA ventana visible. Con NO_WINDOW la consola
    # es oculta y la heredan todos (09-10, Leandro: «no quiero que me aparezcan en pantalla»).
    base = 0x08000000 | 0x00000200
    for flags in (base | 0x01000000, base):  # + CREATE_BREAKAWAY_FROM_JOB (si el job de la sesión lo permite)
        try:
            p = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT, cwd=str(RAIZ), creationflags=flags,
                                 env={**os.environ, "PYTHONUTF8": "1"}, close_fds=True,
                                 startupinfo=kwargs_sin_ventana().get("startupinfo"))
            print(f"corrida larga → supervisor INDEPENDIENTE de la sesión (pid {p.pid}); log {log}. "
                  "Pausar: crear analisis/auditoria-broll/_PAUSA. Para correr acá mismo: --aca", flush=True)
            return 0
        except OSError:
            continue
    print("!! no pude lanzar el supervisor independiente: correr scripts/banco/supervisor_indexado.py en background",
          flush=True)
    return 2


def _main_hf(pend, perfil):
    import torch
    from scripts.comun import gpu_lock
    import banco_c_gemma_modelo as M
    global MODELO
    MODELO = "gemma-4-E4B-it local"
    t_ini = time.time()
    hechos = fallos = seguidos = 0
    with gpu_lock.gpu("indexar_gemma_local (banco, noche)"):
        modelo, proc, info = M.cargar(verbose=False)
        print(f"gemma cargado {info}", flush=True)
        for n, (k, p) in enumerate(pend, 1):
            t0 = time.time()
            # 07-10: sin liberar, el 2.º clip idéntico tardó 227 s contra 68 s (la caché de torch crece, la VRAM
            # desborda a RAM compartida de Windows y la GPU queda al 0 %). Y `empty_cache` también puede tirar
            # «CUDA error: out of memory» si otra sesión llenó la GPU: eso es transitorio, no una caída.
            gc.collect()
            try:
                torch.cuda.empty_cache()
            except RuntimeError as e:
                seguidos += 1
                print(f"[{n}/{len(pend)}] TRANSITORIO al liberar ({str(e)[:50]})", flush=True)
                if seguidos >= TRANSITORIOS_SEGUIDOS_MAX:
                    print("GPU OCUPADA (errores transitorios seguidos): salgo con código 3", flush=True)
                    return 3
                time.sleep(20)
                continue
            previo = _leer(SALIDA).get(k) or {}
            pregunta, clase = _pregunta_para(k, previo)
            try:
                dur, ims = _cuadros(p)
                if not ims:
                    raise RuntimeError("ffmpeg no sacó cuadros")
                t_ff = time.time() - t0
                torch.cuda.reset_peak_memory_stats()
                txt, n_in = M.preguntar(modelo, proc, ims, pregunta, max_nuevos=MAX_NUEVOS, max_soft_tokens=SOFT)
                if _cortado(txt):     # salida cortada por el tope de tokens → otra vez con el doble
                    txt, n_in = M.preguntar(modelo, proc, ims, pregunta, max_nuevos=MAX_NUEVOS * 2, max_soft_tokens=SOFT)
                if perfil:
                    print(f"   perfil: ffmpeg {t_ff:.1f}s · gemma {time.time() - t0 - t_ff:.1f}s · entrada {n_in} tok · "
                          f"salida {len(proc.tokenizer(txt).input_ids)} tok · VRAM pico "
                          f"{torch.cuda.max_memory_allocated() / 1e9:.2f} GB", flush=True)
                try:
                    out = _json(txt)
                except (json.JSONDecodeError, ValueError):
                    out = {"_crudo": txt[:1500]}
                out["_tokens"] = n_in
            except torch.cuda.OutOfMemoryError:
                torch.cuda.empty_cache()
                out = {"_error": "CUDA OOM"}
            except Exception as e:  # noqa: BLE001 — sin parar: se anota y se sigue
                out = {"_error": f"{type(e).__name__}: {str(e)[:250]}"}
                traceback.print_exc(limit=1)
            if "_error" in out and _es_transitorio(out["_error"]):
                seguidos += 1
                print(f"[{n}/{len(pend)}] {k[:55]}  TRANSITORIO ({out['_error'][:60]}): no cuenta como fallo", flush=True)
                if seguidos >= TRANSITORIOS_SEGUIDOS_MAX:
                    print("GPU OCUPADA (errores transitorios seguidos): salgo con código 3", flush=True)
                    return 3
                continue
            seguidos = 0
            out["_seg"] = round(time.time() - t0, 1)
            fuente = f"{CUADROS} cuadros {ANCHO}px local" + (" mosaico" if MOSAICO else "") + f" soft{SOFT} pista"
            crudo = out
            out, ok = _cerrar_entrada(k, p, previo, out, clase, fuente)
            hechos, fallos = hechos + ok, fallos + (not ok)
            _guardar(k, out)
            est = (crudo.get("_error") or ("JSON ROTO" if "_crudo" in crudo else
                   (f"clase → {out.get('tipo_ugc')}" if clase else
                    f"{out.get('real_o_3d', '?')} · pers {out.get('hay_persona')} · {out.get('tipo_ugc') or ''} · "
                    f"{str(out.get('descripcion', ''))[:70]}")))
            print(f"[{n}/{len(pend)} · {out['_seg']:5.1f}s · {time.time() - t_ini:6.0f}s] {k[:55]}  {est}", flush=True)
    tot = time.time() - t_ini
    print(f"FIN: {hechos} ok · {fallos} fallos · {tot / 60:.0f} min · {tot / max(1, hechos + fallos):.0f} s/clip", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
