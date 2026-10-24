# -*- coding: utf-8 -*-
"""Interpretación VISUAL delegada: un modelo de Google (API Gemini) lee cuadros y devuelve JSON.
Sin tokens de Claude — Claude lee sólo el JSON.

    python scripts/verificar/leer_frames.py <img|carpeta> [...] [--modelo gemini-flash-latest]

Clave: ~/.gemini_key (nivel gratis de AI Studio: sin costo, con tope de pedidos; en el nivel
gratis Google usa lo enviado para mejorar sus productos). Windows: `truststore` para el SSL
(sin eso: CERTIFICATE_VERIFY_FAILED).
Qué contesta: las preguntas que en R64-c4 costaron hojas de contacto — noche, exterior, texto
quemado, personas (género, edad, mira a cámara, boca abierta), qué hace, punto focal.
⚠ PROTOTIPO. Validado 2026-09-24 contra 5 cuadros de control de R64-c4 (`gemini-3.5-flash` y `gemma-4-26b-a4b-it`):
  ✅ HECHOS — confiables en los dos: noche por la lámpara encendida (la mujer en la cama, que yo no vi
     en la miniatura) · texto quemado («LOUD» en NEW24, «Noviembre 2024» en el calendario) · boca
     abierta · de espaldas · género y edad · qué muestra de verdad. Flash además no confunde un render
     3D oscuro con noche (Gemma sí) → **default Flash**. ~8 s/cuadro (hasta 45 con cola); Gemma ~30.
  ✅ PUNTO FOCAL — los dos dijeron «claro» en la señora frente a la tele, y Leandro, pensado en frío
     (24-09), confirma: *«el punto focal sí es bastante claro, el plano/ángulo también me parecía
     atractivo; el color y en especial la DURACIÓN fue lo que más castigó»*. Primero lo anoté como
     error de Gemini: el error era mío, que confundí punto focal con OCUPACIÓN del cuadro.
  ⚠ «ocupacion_sujeto_pct» sale inconsistente (0 % en una mujer que llena la cama): no usarlo;
     la ocupación la mide `retencion_plano.py` con máscara.

`--local` (04-10, Leandro: «lo repetitivo a LOCAL, sin tokens de Claude NI de Gemini»): el MISMO contrato (JSON por
cuadro, `--pregunta`, `_leer_frames.json`) pero contesta Gemma-4-E4B-it en la GPU de la casa (`banco_c_gemma_modelo`,
int8 ~5,7 GB, dentro de `gpu_lock`). Si no está descargada o no entra en la GPU lo DICE y sale 2: nunca cae a la API.
Menos fina que Flash (confunde render 3D oscuro con noche); sirve para preguntas simples (¿hay persona? ¿texto?).
"""
import json
import os
import sys
import time
from pathlib import Path

if __name__ == "__main__" and "--local" not in sys.argv:
    # 05-10 (R72): con el `python` de Git Bash caía «No module named 'truststore'» → se relanza con el que lo tiene
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
    from interprete import asegurar  # noqa: E402
    asegurar("truststore", "google.genai")
elif __name__ == "__main__" and "--local" in sys.argv and not any(x in ("-h", "--help") for x in sys.argv[1:2]):
    # 12-10 (R74): `--local` con el `python` del PATH (sin torch) caía en «No module named 'torch'» → se relanza solo
    # con Python312 (mismo idioma que estado_reno: «no tiene X → los pasos corren con Python312»)
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
    import importlib.util as _iu
    if not _iu.find_spec("torch"):
        print("   (este Python no tiene torch → --local corre con Python312)", file=sys.stderr)
    from interprete import asegurar  # noqa: E402
    asegurar("torch", motor=True)

genai = types = gemini = None   # la API se importa sólo si se usa (con `--local` no hace falta ni google-genai ni red)


def _api():
    global genai, types, gemini
    if genai is None:
        import truststore
        truststore.inject_into_ssl()
        from google import genai as _g
        from google.genai import types as _t
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
        import gemini as _gm  # (registra el uso diario de cada pedido: ~/.gemini_uso, `uso_gemini.py`; + claves muertas del día)
        genai, types, gemini = _g, _t, _gm


sys.stdout.reconfigure(encoding="utf-8")

PREGUNTA = """Sos un asistente de edición de video. Mirá este cuadro de un clip de b-roll vertical y
respondé SOLO un JSON válido, en español, con estas claves:
{
 "descripcion": "qué se ve, en una oración concreta (sujeto, qué hace, dónde)",
 "noche": true/false,  "noche_por_que": "qué indicio de luz lo decide (lámpara encendida, ventana oscura, luz de día...)",
 "exterior": true/false,
 "texto_visible": "transcribí TODO texto o número legible en el cuadro, o \\"\\" si no hay",
 "personas": [{"genero": "mujer|hombre", "edad_aprox": 0, "mira_a_camara": true/false,
               "boca_abierta": true/false, "de_espaldas": true/false, "que_hace": "..."}],
 "punto_focal": "claro|difuso",  "punto_focal_que": "qué atrae la mirada primero",
 "ocupacion_sujeto_pct": 0,
 "espacio_vacio": "poco|medio|mucho"
}"""


def _claves():
    """Todas las claves, la más rápida primera (`~/.gemini_keys`, una por línea) y `~/.gemini_key` al final.
    01-10: este script leía UNA sola clave y con «429 RESOURCE_EXHAUSTED» caía derecho a Gemma (más lenta y
    menos fina) teniendo otras 4 claves con cuota — así se leyó mal el hook de jj1."""
    ks = []
    for f in (Path.home() / ".gemini_keys", Path.home() / ".gemini_key"):
        if f.exists():
            ks += [l.strip() for l in f.read_text().splitlines() if l.strip() and not l.startswith("#")]
    return list(dict.fromkeys(ks))


_CLIENTES = {}


def _cliente(i=0):
    # Cacheado: un `genai.Client` temporal se cierra al soltarse y la llamada muere con «Cannot send a
    # request, as the client has been closed» (03-10, al recorrer claves).
    _api()
    if i not in _CLIENTES:
        _CLIENTES[i] = genai.Client(api_key=_claves()[i])
    return _CLIENTES[i]


# ⛔ RESPALDO AUTOMÁTICO (28-09): con Gemini Flash saturado («503 high demand», medido ese día en flash y en
# flash-latest) cada cuadro esperaba hasta 155 s en reintentos MUDOS y el análisis parecía colgado. Tras 2
# fallas de saturación se pasa a Gemma 4, validada el 24-09 en los mismos hechos (texto quemado, personas,
# boca, qué muestra); su punto flojo conocido: confunde render 3D oscuro con noche. Cada resultado dice
# qué modelo contestó (`_modelo`).
RESPALDO = "gemma-4-26b-a4b-it"


def leer(cli, img, modelo, pregunta=None):
    _api()
    t0 = time.time()
    pregunta = pregunta or PREGUNTA
    # 429/402 (cuota o crédito de ESA clave) y 503 → TODAS las claves con el mismo modelo; recién después Gemma,
    # también por todas las claves. 03-10: con las claves 0 y 1 en «402 prepayment credits are depleted» el
    # respaldo a Gemma usaba sólo la clave 0 y el script moría teniendo la 2 sana (G11/G12 de R71).
    ultimo = None
    ks = _claves()
    for m in dict.fromkeys((modelo, RESPALDO)):
        # 24-10: las claves con cuota DIARIA agotada hoy para este modelo (las anota `gemini`, compartido entre procesos)
        # se saltean de entrada: el 77 % de los pedidos del 20-23/10 era «cuota_dia» redescubierta una y otra vez
        if not any(not gemini.clave_muerta(c, m) for c in ks):
            print(f"   ⚠ {m}: todas las claves con cuota diaria agotada hoy → se salta", file=sys.stderr)
            ultimo = ultimo or RuntimeError(f"todas las claves de Gemini con cuota diaria agotada hoy ({m})")
            continue
        for intento in range(3):
            for k in range(len(ks)):
                if gemini.clave_muerta(ks[k], m):
                    continue
                try:
                    r = (cli if k == 0 else _cliente(k)).models.generate_content(
                        model=m,
                        contents=[types.Part.from_bytes(data=Path(img).read_bytes(), mime_type="image/jpeg"), pregunta])
                    return _salida(r, m, t0)
                except Exception as e:  # noqa: BLE001
                    ultimo = e
                    if not any(c in str(e) for c in ("503", "429", "402", "UNAVAILABLE", "RESOURCE_EXHAUSTED")):
                        break   # otro error (p. ej. 404: el modelo no existe en esa clave) → la clave siguiente
            if all(gemini.clave_muerta(c, m) for c in ks):
                break           # se murieron todas durante este pedido: no esperar en vano
            time.sleep(5 * 2 ** intento)
        if m != RESPALDO:
            print(f"   ⚠ {m} sin respuesta en ninguna clave ({str(ultimo)[:40]}…) → respaldo {RESPALDO}", file=sys.stderr)
    raise ultimo


MODELO_LOCAL = "gemma-4-E4B-it local"
VRAM_LOCAL_GB = 6.0      # medido: Gemma cargado int8 = 5,74 GB (IMPREVISTOS) + margen para la imagen


class SinLocal(Exception):
    """Gemma local no disponible: se dice y NO se cae a la API."""


class _Txt:
    def __init__(self, t):
        self.text = t


def local_cargar():
    """-> (M, modelo, proc, info, ctx_gpu). Revisa checkpoint y VRAM ANTES de cargar; todo dentro de `gpu_lock`."""
    import glob
    os.environ.setdefault("HF_HUB_OFFLINE", "1")
    os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
    snap = glob.glob(os.path.expanduser("~/.cache/huggingface/hub/models--google--gemma-4-E4B-it/snapshots/*/model.safetensors"))
    if not snap:
        raise SinLocal("no hay Gemma local descargado (~/.cache/huggingface/hub/models--google--gemma-4-E4B-it); "
                       "bajarlo una vez con huggingface-cli o usar la API sin `--local`")
    try:
        import torch
    except ImportError as e:
        raise SinLocal(f"falta torch en este Python ({e}); usar \"C:/Program Files/Python312/python.exe\"")
    if not torch.cuda.is_available():
        raise SinLocal("este Python no ve la GPU (torch sin CUDA)")
    raiz = Path(__file__).resolve().parents[2]
    for p in (str(raiz), str(raiz / "scripts" / "analisis")):
        if p not in sys.path:
            sys.path.insert(0, p)
    from scripts.comun import gpu_lock
    if gpu_lock.LOCK.exists():
        print(f"   ~ GPU tomada por otro proceso ({gpu_lock.LOCK.read_text(errors='replace')[:60]}…): espero el candado",
              file=sys.stderr)
    ctx = gpu_lock.gpu("leer_frames --local")
    ctx.__enter__()
    try:
        libre = torch.cuda.mem_get_info()[0] / 1e9
        if libre < VRAM_LOCAL_GB:
            raise SinLocal(f"la GPU tiene {libre:.1f} GB libres y Gemma local necesita ~{VRAM_LOCAL_GB:.0f} GB "
                           "(cerrar lo que la ocupa y reintentar)")
        import banco_c_gemma_modelo as M
        modelo, proc, info = M.cargar(verbose=False)
    except BaseException:
        ctx.__exit__(None, None, None)
        raise
    return M, modelo, proc, info, ctx


def leer_local(carga, img, pregunta=None):
    from PIL import Image
    M, modelo, proc = carga[:3]
    t0 = time.time()
    with Image.open(img) as im:
        im = im.convert("RGB")
    txt, _ = M.preguntar(modelo, proc, [im], pregunta or PREGUNTA, max_nuevos=160 if pregunta else 450)
    return _salida(_Txt(txt), MODELO_LOCAL, t0)


def _salida(r, modelo, t0):
    txt = r.text.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    try:
        out = json.loads(txt)
    except json.JSONDecodeError:
        out = {"_crudo": txt}
    out["_seg"] = round(time.time() - t0, 1)
    out["_modelo"] = modelo
    return out


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__ + '\n    --pregunta "…"   una pregunta puntual en vez del cuestionario completo'
              '\n    --local          Gemma-4-E4B en la GPU local (sin API); si no está o no entra, sale 2'
              '\n    --tanda <T>      (opcional) tanda a la que se anota el pedido; sin él se deduce de las rutas')
        return {}
    local = "--local" in a
    a = [x for x in a if x != "--local"]
    modelo = "gemini-3.5-flash"
    if "--modelo" in a:
        i = a.index("--modelo"); modelo = a[i + 1]; del a[i:i + 2]
    # `--pregunta "…"`: una pregunta puntual en vez del cuestionario completo (27-09, p. ej.
    # «¿es selfie EN ESPEJO?») — misma clave, mismo costo cero de tokens de imagen para Claude
    pregunta = None
    if "--pregunta" in a:
        i = a.index("--pregunta")
        pregunta = a[i + 1] + '\nRespondé SOLO un JSON: {"respuesta": "...", "por_que": "..."}'
        del a[i:i + 2]
    # `--tanda <H29|FOUNDER-H61-RENOVADA-5>` (24-10, OPCIONAL): a qué tanda se anota el pedido en ~/.gemini_uso; sin el flag
    # se deduce de las rutas de los cuadros (o queda «SIN-TANDA»). Nunca corta por no tenerlo.
    tanda = None
    if "--tanda" in a:
        i = a.index("--tanda"); tanda = a[i + 1] if i + 1 < len(a) else None; del a[i:i + 2]
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
    from tanda_nombre import fijar_tanda_pedido  # noqa: E402
    fijar_tanda_pedido(tanda, a)
    imgs = []
    # 12-10 (R74): un posicional que no existe y sin --pregunta = casi seguro la pregunta suelta → mensaje claro
    for x in a:
        if not Path(x).exists():
            print(f'!! «{x[:60]}» no es un archivo ni una carpeta que exista. ¿la pregunta? va con --pregunta "…"',
                  file=sys.stderr)
            sys.exit(2)
    for p in map(Path, a):
        imgs += sorted(p.glob("*.jpg")) + sorted(p.glob("*.png")) if p.is_dir() else [p]
    carga = None
    if local:
        t0 = time.time()
        try:
            carga = local_cargar()
        except SinLocal as e:
            print(f"!! --local: {e}. No se usa la API.")
            sys.exit(2)
        print(f"   gemma local cargado en {time.time() - t0:.0f} s ({carga[3].get('modo')}, {carga[3].get('vram_gb')} GB)",
              file=sys.stderr)
    cli = None if local else _cliente()
    res = {}
    # Se GUARDA junto a los cuadros (`_leer_frames.json`, acumulativo) y lo ya leído no se repide: el 03-10 la
    # salida de 13 cuadros (~10 min de Gemini) se perdió por un filtro de pantalla y no había copia en disco.
    guarda = imgs[0].parent / "_leer_frames.json" if imgs else None
    previo = json.loads(guarda.read_text(encoding="utf-8")) if guarda and guarda.exists() and not pregunta else {}
    try:
        for img in imgs:
            res[img.name] = previo.get(img.name) or (leer_local(carga, img, pregunta) if local
                                                     else leer(cli, img, modelo, pregunta))
            print(f"== {img.name}  ({res[img.name]['_modelo']}, {res[img.name]['_seg']} s)")
            print(json.dumps(res[img.name], ensure_ascii=False, indent=1))
            if guarda and not pregunta:
                guarda.write_text(json.dumps({**previo, **res}, ensure_ascii=False, indent=1), encoding="utf-8")
    finally:
        if carga:
            carga[4].__exit__(None, None, None)
    return res


if __name__ == "__main__":
    main()
