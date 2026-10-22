# -*- coding: utf-8 -*-
"""analizar_referencia.py — analiza UN video de referencia SIN Claude (ffmpeg + UNA llamada a Gemini) y deja
el JSON en el esquema de la verdad (`analisis/verdad-referencias/README.md`), listo para
`scripts/verificar/sistema_vs_auditoria.py`.

Uso:
  python scripts/verificar/analizar_referencia.py <video> --out <json> [--transcript <json>] [--cache <dir>]
         [--modelo M] [--rehacer] [--max-llamadas 2] [--umbral 0.12] [--prompt-extra <txt>]

Pasos: (a) ffprobe + cortes candidatos por scene score por cuadro (racimos de >=3 marcas en 0,6 s = «posible
transición o clip animado», no 3 cortes) · (b) UNA llamada con el video entero + cortes como PISTA + transcripción
(`words[].text`) si existe · (c) respuesta ESTRUCTURADA (response_schema) validada; si falla la validación, UN
reintento con el error (cuenta como llamada) · (d) post-proceso determinista: límites de plano al corte candidato
más cercano si está a <=0,35 s, planos contiguos, `medio` por movimiento (planos_gemma.movimiento) si Gemini no lo
da, `estructura` calculada si falta, `musica` = null (la mide otra herramienta) · (e) stdout: UNA línea.
La respuesta cruda de cada llamada queda en `--cache` (por video + hash del prompt): re-correr no vuelve a llamar.
"""
import argparse
import os
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[0] / "comun"))
import gemini  # noqa: E402

SNAP = 0.35
RACIMO_N, RACIMO_S = 3, 0.6

QUIEN = ["aroll", "broll", "placa"]
COMPOSICION = ["full", "split_h", "split_v", "insert", "pip", "apilado"]
TIPO_IMAGEN = ["habla_a_camara", "persona_muda", "selfie", "selfie_espejo", "pov", "producto", "3d", "2d",
               "endcard", "otro"]
TRANS = ["luz", "disolvencia", "barra_luz", "apertura", "zoom"]
OVERLAY = ["cartel", "rotulo", "flecha", "circulo", "sello", "globo", "boton"]
SUB_ESTILO = ["caja_blanca_texto_negro", "mayus_caja_color_por_palabra", "blanco_sin_caja",
              "blanco_contorno_sin_caja", "otro"]

CAJA = {"type": "array", "items": {"type": "number"}, "nullable": True}
ESQUEMA = {
    "type": "object",
    "properties": {
        "planos": {"type": "array", "items": {"type": "object", "properties": {
            "t0": {"type": "number"}, "t1": {"type": "number"},
            "quien": {"type": "string", "enum": QUIEN},
            "composicion": {"type": "string", "enum": COMPOSICION},
            "costura": {"type": "number", "nullable": True},
            "caja": CAJA,
            "medio": {"type": "string", "enum": ["video", "foto"], "nullable": True},
            "bn": {"type": "boolean"},
            "tipo_imagen": {"type": "string", "enum": TIPO_IMAGEN},
            "desc": {"type": "string"}},
            "required": ["t0", "t1", "quien", "composicion", "bn", "tipo_imagen", "desc"]}},
        "transiciones": {"type": "array", "items": {"type": "object", "properties": {
            "t": {"type": "number"}, "tipo": {"type": "string", "enum": TRANS}}, "required": ["t", "tipo"]}},
        "overlays": {"type": "array", "items": {"type": "object", "properties": {
            "t0": {"type": "number"}, "t1": {"type": "number"},
            "tipo": {"type": "string", "enum": OVERLAY},
            "texto": {"type": "string", "nullable": True}, "caja": CAJA},
            "required": ["t0", "t1", "tipo"]}},
        "subtitulo": {"type": "object", "properties": {
            "hay": {"type": "boolean"}, "estilo": {"type": "string", "enum": SUB_ESTILO, "nullable": True},
            "color_caja": {"type": "string", "nullable": True}, "mayusculas": {"type": "boolean", "nullable": True},
            "karaoke": {"type": "boolean", "nullable": True}, "y_centro": {"type": "number", "nullable": True},
            "altura_fija": {"type": "boolean", "nullable": True}}, "required": ["hay"]},
        "estructura": {"type": "object", "properties": {
            "broll_hasta_s": {"type": "number"}, "pct_persona_sola": {"type": "number"}},
            "required": ["broll_hasta_s", "pct_persona_sola"]},
    },
    "required": ["planos", "transiciones", "overlays", "subtitulo", "estructura"],
}

PROMPT = """Analizás un video vertical de un anuncio (referencia de edición) para que otra persona pueda REPLICAR su edición.
Mirá el video entero (imagen y audio) y devolvé SÓLO el JSON del esquema. Tiempos en segundos con 2 decimales; fracciones
del cuadro entre 0 y 1 (x de izquierda a derecha, y de arriba hacia abajo). Duración: {dur:.2f} s.

PLANOS (`planos`): de 0 a {dur:.2f} s, CONTIGUOS (el t1 de uno es el t0 del siguiente), uno por cada cambio de
imagen o de composición. Un plano nuevo cada vez que cambia el clip, la imagen o el modo de composición; si dentro de un
plano sólo se mueve la imagen (animación, zoom, cámara) NO es otro plano.
- `quien`: aroll = la persona principal hablando SOLA en el cuadro (hablando de cara a cámara) · broll = cualquier otra
  cosa (imagen, escena, persona que no habla a cámara, y también todo plano compuesto: split, insert, pip) · placa =
  endcard o placa de diseño gráfico (texto, botón, oferta).
- `composicion`:
  full = el cuadro completo es un solo clip o imagen.
  split_h = pantalla dividida con costura HORIZONTAL: dos imágenes/videos, una arriba y otra abajo, cada una a todo el
    ancho; (aunque no haya persona).
  split_v = costura VERTICAL: izquierda y derecha.
  insert = una imagen o video en un RECUADRO que NO llega a los bordes del cuadro, flotando sobre el video de la persona
    (que sigue visible alrededor).
  pip = una imagen o video a cuadro completo y la persona RECORTADA (sin fondo), chica, encima.
  apilado = dos b-rolls apilados y la persona no se ve.
- `costura`: sólo si es split_h (fracción del ALTO donde está la línea de unión) o split_v (fracción del ANCHO); si no, null.
- `caja`: [x0,y0,x1,y1] del recuadro (insert) o de la persona recortada (pip); si no, null.
- `quien` = aroll SÓLO si se ve la boca de la persona moviéndose en sincronía con la voz que se oye; si la persona
  aparece pero la voz es una voz en off (la boca no acompaña) es broll.
- `medio`: foto SÓLO si no se mueve NADA dentro de la imagen salvo un zoom o paneo lento sobre una imagen fija (ni
  personas, ni manos, ni objetos, ni partículas, ni animación); video si hay cualquier movimiento propio dentro del plano
  (una persona que respira o gesticula, un render 3D que se mueve, una cámara que se mueve). Ante la duda, video.
  `bn`: true si el plano está en blanco y negro.
- `tipo_imagen`: habla_a_camara (persona que habla a cámara) · persona_muda (persona filmada que no habla a cámara, actúa) ·
  selfie (persona con el teléfono en la mano, mirando a cámara) · selfie_espejo (se ve el teléfono reflejado en un espejo) ·
  pov (manos en primera persona) · producto (el producto/envase como protagonista) · 3d (cualquier render 3D) ·
  2d (ilustración animada) · endcard (placa final) · otro. En un plano compuesto, el tipo de la imagen principal.
- `desc`: una línea: qué se ve.

TRANSICIONES (`transiciones`): SÓLO lo que NO es un corte seco, con su tiempo `t`: luz (destello/flash de luz cálida entre
clips) · disolvencia (fundido cruzado) · barra_luz (barra de luz que barre) · apertura (efecto de apertura al empezar el
video) · zoom (zoom/whip de transición). Un corte directo no va.
Revisá especialmente CADA cambio de clip: si durante unos cuadros (0,1-1 s) las dos imágenes se mezclan, o la imagen
saliente se acerca/estira (zoom) antes del cambio, o pasa un destello de luz, NO es corte seco y va acá. Las
disolvencias (fundido cruzado) suelen verse como un cambio suave que el detector marca con poca fuerza o no marca.

OVERLAYS (`overlays`): lo que la EDICIÓN puso encima y NO es el subtítulo: cartel · rotulo · flecha · circulo · sello ·
globo (de diálogo) · boton; con `t0`,`t1`, `texto` literal (null si no hay) y `caja`. NO cuentan: el subtítulo hablado, el texto
que ya viene dentro de la imagen o del producto, ni las placas. Definiciones: rotulo = etiqueta o texto corto que la
edición pone sobre una parte de la imagen durante unos segundos (nombre de algo, dato, fecha) · sello = texto o marca con
aire de sello/estampa puesto sobre la imagen · flecha / circulo = marca gráfica que señala algo de la imagen · globo =
globo de diálogo o de pensamiento · cartel = título grande puesto por la edición. Recorré todo el video buscando estos
elementos, también en planos con imágenes fijas o con un solo clip largo.

SUBTITULO (`subtitulo`): el texto que transcribe la voz. `hay`; `estilo` (uno de: caja_blanca_texto_negro = caja blanca con
texto negro · mayus_caja_color_por_palabra = MAYÚSCULAS con caja de color que cambia por palabra · blanco_sin_caja = texto
blanco sin caja ni contorno marcado · blanco_contorno_sin_caja = blanco con contorno, sin caja · otro); `color_caja`;
`mayusculas`; `karaoke` (se resalta palabra por palabra); `y_centro` (fracción del ALTO TOTAL del cuadro, 0 = borde de arriba, 1 = borde de abajo, donde está el CENTRO del texto del
subtítulo; medila sobre el cuadro completo, sin descontar nada, y si hay varios renglones el centro del bloque);
`altura_fija` (true si siempre está a la misma altura).

ESTRUCTURA (`estructura`): `broll_hasta_s` = hasta qué segundo aparece b-roll (el fin del último plano que no es aroll);
`pct_persona_sola` = fracción (0-1) de la duración con la persona sola en cuadro (aroll).

PISTA de cortes: un detector automático marcó cambios fuertes de imagen en estos segundos: {cortes}. Es sólo una pista:
puede no ver cortes (disolvencias, barras de luz, cambios entre imágenes parecidas) y puede dar ráfagas falsas dentro de
un clip animado o con zoom. Racimos sospechosos de ser UN solo clip animado: {racimos}. Decidí vos mirando el video.
{transcripcion}{extra}"""


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def duracion(video):
    r = sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)])
    return round(float(r.stdout.strip()), 2)


def marcas_escena(video, umbral):
    r = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-vf",
            f"scale=320:-2,select='gt(scene,{umbral})',metadata=print:key=lavfi.scene_score", "-an", "-f", "null", "-"])
    marcas, t = [], None
    for l in (r.stderr + r.stdout).splitlines():
        m = re.search(r"pts_time:([\d.]+)", l)
        if m:
            t = float(m.group(1))
        m = re.search(r"lavfi\.scene_score=([\d.]+)", l)
        if m and t is not None:
            marcas.append((round(t, 2), round(float(m.group(1)), 2)))
            t = None
    return marcas


def racimos(marcas):
    """→ (cortes sueltos, racimos [(t0,t1,n)]). Racimo = >=3 marcas dentro de 0,6 s encadenadas."""
    ts = [t for t, _ in marcas]
    grupos, cur = [], []
    for t in ts:
        if cur and t - cur[-1] <= RACIMO_S:
            cur.append(t)
        else:
            if cur:
                grupos.append(cur)
            cur = [t]
    if cur:
        grupos.append(cur)
    sueltos, rac = [], []
    for g in grupos:
        if len(g) >= RACIMO_N:
            rac.append((g[0], g[-1], len(g)))
        else:
            sueltos += g
    return sueltos, rac


def texto_transcripcion(path):
    if not path or not Path(path).exists():
        return ""
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    ws = d.get("words") or [w for s in d.get("segments", []) for w in s.get("words", [])]
    if not ws:
        return ""
    txt = " ".join(f"{w.get('text', w.get('word', '')).strip()}" for w in ws)
    return f"\nLO QUE SE DICE (transcripción de la voz, sirve para distinguir cuándo habla la persona): {txt[:4000]}\n"


def validar(d, dur):
    errs = []
    if not isinstance(d, dict):
        return ["la respuesta no es un objeto"]
    ps = d.get("planos")
    if not isinstance(ps, list) or not ps:
        return ["falta `planos`"]
    for i, p in enumerate(ps):
        try:
            if not (0 <= float(p["t0"]) < float(p["t1"]) <= dur + 1):
                errs.append(f"plano {i + 1}: tiempos fuera de rango/orden")
        except Exception:  # noqa: BLE001
            errs.append(f"plano {i + 1}: sin t0/t1 numéricos")
            continue
        for k, enum in (("quien", QUIEN), ("composicion", COMPOSICION), ("tipo_imagen", TIPO_IMAGEN)):
            if p.get(k) not in enum:
                errs.append(f"plano {i + 1}: {k}={p.get(k)!r} no es uno de {enum}")
        if p.get("composicion") in ("split_h", "split_v") and p.get("costura") is None:
            errs.append(f"plano {i + 1}: {p.get('composicion')} sin `costura`")
        if p.get("composicion") in ("insert", "pip") and not (isinstance(p.get("caja"), list) and len(p["caja"]) == 4):
            errs.append(f"plano {i + 1}: {p.get('composicion')} sin `caja` [x0,y0,x1,y1]")
    for k in ("transiciones", "overlays"):
        if not isinstance(d.get(k), list):
            errs.append(f"falta `{k}` (lista, puede ser vacía)")
    if not isinstance(d.get("subtitulo"), dict) or "hay" not in d["subtitulo"]:
        errs.append("falta `subtitulo.hay`")
    return errs[:12]


def movimiento_fn():
    try:
        sp = importlib.util.spec_from_file_location("planos_gemma", AQUI / "planos_gemma.py")
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
        return m.movimiento
    except Exception:  # noqa: BLE001
        return None


def postproceso(d, video, dur, sueltos, tiene_transcript=False):
    ps = sorted((p for p in d.get("planos", []) if isinstance(p, dict)), key=lambda p: float(p["t0"]))
    # límites contiguos: punto medio entre t1 y el t0 siguiente, ajustado al corte candidato <= SNAP
    bordes = []
    for a, b in zip(ps[:-1], ps[1:]):
        x = (float(a["t1"]) + float(b["t0"])) / 2
        c = min(sueltos, key=lambda s: abs(s - x), default=None)
        if c is not None and abs(c - x) <= SNAP:
            x = c
        bordes.append(round(x, 2))
    lim = [0.0] + bordes + [dur]
    out = []
    for p, a, b in zip(ps, lim[:-1], lim[1:]):
        if b - a < 0.05:
            continue
        q = dict(p)
        q["t0"], q["t1"] = round(a, 2), round(b, 2)
        for k in ("costura", "caja", "medio"):
            q.setdefault(k, None)
        if q["composicion"] not in ("split_h", "split_v"):
            q["costura"] = None
        if q["composicion"] not in ("insert", "pip"):
            q["caja"] = None
        out.append(q)
    for i, q in enumerate(out):                      # empalma los huecos que dejó descartar planos
        if i:
            q["t0"] = out[i - 1]["t1"]
    mov = None
    tmp = Path(tempfile.mkdtemp(prefix="anaref_"))
    for i, q in enumerate(out):
        if q.get("medio") is None and q["quien"] != "placa":
            mov = mov or movimiento_fn()
            if mov:
                try:
                    v = mov(video, q["t0"], q["t1"], tmp, i)
                    q["medio"] = "foto" if v < 2.5 else "video"
                    q["medio_medido"] = round(v, 1)
                except Exception:  # noqa: BLE001
                    pass
    d["planos"] = out
    st = d.get("estructura") if isinstance(d.get("estructura"), dict) else {}
    br = [q["t1"] for q in out if q["quien"] != "aroll"]
    solo = sum(q["t1"] - q["t0"] for q in out if q["quien"] == "aroll")
    st["gemini"] = dict(st) if st else None           # lo que dijo Gemini queda; manda lo calculado de los planos
    st["broll_hasta_s"] = max(br) if br else 0.0
    st["pct_persona_sola"] = round(solo / dur, 2)
    d["estructura"] = st
    d["transiciones"] = sorted(({"t": round(float(t["t"]), 2), "tipo": t["tipo"]} for t in d.get("transiciones", [])
                                if isinstance(t, dict) and t.get("tipo") in TRANS and "t" in t), key=lambda t: t["t"])
    d["musica"] = None
    d["cortes_falsos_scene"] = []
    return d


TIMEOUT_INTENTO, PRESUPUESTO = 200, 480   # s: tope de CADA intento HTTP y del total (rota claves; espera sólo lo que pide el error)
FPS_VIDEO = 4          # muestreo del video (default medido). Probar menos = prueba de velocidad, se puntúa antes de adoptar
MEDIA_RES = None       # None = default del modelo (el medido); 'LOW' = prueba de velocidad (env ANALISIS_MEDIA_RES)


def llamar(video, prompt, cache, modelo, rehacer):
    var = "" if (FPS_VIDEO == 4 and not MEDIA_RES) else f"|fps{FPS_VIDEO}|res{MEDIA_RES}"   # la caché no mezcla pruebas
    h = hashlib.sha1((prompt + json.dumps(ESQUEMA, sort_keys=True) + str(video.stat().st_size) + var).encode()).hexdigest()[:10]
    f = cache / f"{video.stem}.{h}.json"
    if f.exists() and not rehacer:
        c = json.loads(f.read_text(encoding="utf-8"))
        c["cache"] = True
        return c
    # SÓLO el modelo medido (gemini-3.8-flash) o el que se pidió con --modelo: caer a otro no medido cambia el
    # resultado sin que nadie lo sepa (02-10: jj3 cayó a gemini-3.5-flash). Sin capacidad -> error y se anota.
    r = gemini.preguntar([{"video": str(video), "fps": FPS_VIDEO}, prompt], esquema=ESQUEMA,
                         modelos=[modelo or gemini.MEDIDO], timeout=TIMEOUT_INTENTO, presupuesto=PRESUPUESTO,
                         media_resolution=MEDIA_RES)
    c = {"json": r["json"], "crudo": r["crudo"], "modelo": r["modelo"], "clave": r["clave"], "seg": r["seg"],
         "intentos": r["intentos"], "esquema": r["esquema"], "prompt_hash": h, "porque": r.get("porque"),
         "tiempos": r.get("tiempos")}
    f.write_text(json.dumps(c, ensure_ascii=False, indent=1), encoding="utf-8")
    c["cache"] = False
    return c


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out", required=True)
    ap.add_argument("--transcript")
    ap.add_argument("--cache")
    ap.add_argument("--modelo")
    ap.add_argument("--rehacer", action="store_true")
    ap.add_argument("--max-llamadas", type=int, default=2)
    ap.add_argument("--umbral", type=float, default=0.12)
    ap.add_argument("--prompt-extra", help="archivo de texto que se agrega al final del prompt")
    ap.add_argument("--fps", type=float, default=None, help="muestreo del video (default 4, el medido)")
    ap.add_argument("--media-res", default=os.environ.get("ANALISIS_MEDIA_RES"), help="LOW|MEDIUM|HIGH (default: el del modelo)")
    a = ap.parse_args()
    global FPS_VIDEO, MEDIA_RES
    if a.fps:
        FPS_VIDEO = a.fps
    MEDIA_RES = a.media_res or None
    video, out = Path(a.video), Path(a.out)
    cache = Path(a.cache) if a.cache else out.parent / "_cache"
    cache.mkdir(parents=True, exist_ok=True)
    out.parent.mkdir(parents=True, exist_ok=True)
    dur = duracion(video)
    marcas = marcas_escena(video, a.umbral)
    sueltos, rac = racimos(marcas)
    cortes = ", ".join(f"{t:.2f}" for t in sueltos) or "ninguno"
    racs = "; ".join(f"{x:.2f}-{y:.2f} s ({n} marcas)" for x, y, n in rac) or "ninguno"
    extra = Path(a.prompt_extra).read_text(encoding="utf-8") if a.prompt_extra else ""
    prompt = PROMPT.format(dur=dur, cortes=cortes, racimos=racs, transcripcion=texto_transcripcion(a.transcript),
                           extra=("\n" + extra) if extra else "")
    t0 = time.time()
    llamadas, c, errs = 0, None, []
    try:
        c = llamar(video, prompt, cache, a.modelo, a.rehacer)
        llamadas += 0 if c["cache"] else 1
        errs = validar(c["json"], dur)
        if errs and llamadas < a.max_llamadas:
            p2 = prompt + "\n\nTU RESPUESTA ANTERIOR TENÍA ESTOS ERRORES, corregilos y devolvé el JSON completo:\n- " + "\n- ".join(errs)
            c = llamar(video, p2, cache, a.modelo, a.rehacer)
            llamadas += 0 if c["cache"] else 1
            errs = validar(c["json"], dur)
    except gemini.SinCapacidad as e:
        print(f"{video.stem}: FALLO Gemini: {str(e)[:160]}")
        sys.exit(1)
    d = postproceso(dict(c["json"]), video, dur, sueltos)
    d.update({"ref": video.stem, "dur_s": dur, "auditado_hasta_s": None, "no_determinado": [],
              "_meta": {"modelo": c["modelo"], "clave": c["clave"], "seg_llamada": c["seg"], "llamadas": llamadas,
                        "cache": c["cache"], "errores_validacion": errs, "marcas_scene": len(marcas),
                        "racimos": [list(r) for r in rac], "prompt_hash": c["prompt_hash"],
                        "porque": c.get("porque"), "tiempos": c.get("tiempos"),
                        "intentos_api": [list(x) for x in (c.get("intentos") or [])]}})
    out.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{video.stem}: {len(d['planos'])} planos · {len(d['transiciones'])} transiciones · {len(d.get('overlays') or [])} overlays"
          f" · {c['modelo']} (clave {c['clave']}) · {c['seg']} s{' · CACHE' if c['cache'] else ''}"
          f"{' · ⚠ validación: ' + str(len(errs)) if errs else ''} · total {time.time() - t0:.0f} s"
          + (f" · POR QUÉ: {c['porque']}" if c.get("porque") else ""))


if __name__ == "__main__":
    main()
