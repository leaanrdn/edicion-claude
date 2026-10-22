#!/usr/bin/env python
"""segunda_lectura.py - SEGUNDA LECTURA con un modelo de IMAGENES (sin Claude) de lo que los pasos deterministas dudan.

Uso (PYTHONUTF8=1, con el python de `.venv-voz`: trae cv2/truststore/google-genai; el del sistema NO):
    .venv-voz/Scripts/python.exe scripts/verificar/segunda_lectura.py [--base analisis/verdad-referencias]
        [--entrada _paso-ABC] [--out _paso-ABC2] [--videos referencias/verdad] [--solo R68-jj3]
        [--modelos gemma-4-31b-it,gemini-3.8-flash] [--sin-cache]

Por cada `<entrada>/<ref>.json` (la fusion de los pasos A+B+C, `fusionar_pasos.py`) hace UNA llamada con imagenes
(las preguntas cerradas de la referencia van juntas) y escribe `<out>/<ref>.json`:
  (a) TRANSICIONES: candidatos = lo que `transiciones_video.candidatos` ve con umbrales bajos y los umbrales normales
      descartan + cambios de plano sin impulso de diferencia entre cuadros. Cada uno = una TIRA de cuadros alrededor con
      el tiempo quemado. Pregunta cerrada: corte_seco / disolvencia / luz / desenfoque / zoom / ninguna.
      Se agregan al JSON las que NO son corte_seco ni ninguna (desenfoque -> `apertura`).
  (b) OVERLAYS: candidatos = los `overlays` de la entrada (OCR + formas), agrupados (lineas de un mismo cartel).
      Un cuadro por candidato con su caja marcada en rojo. Pregunta cerrada: edicion (texto/grafico PUESTO por la
      edicion encima del video) / imagen (parte de la imagen: lamina, etiqueta, placa, pantalla, producto) / subtitulo.
      Se conservan los de clase `edicion`.
Cache por referencia en `<out>/_cache/<ref>.json` (clave = prompt + modelos + bytes de las imagenes): re-puntuar no
llama de nuevo. Nada por nombre de archivo, video ni tiempo.
"""
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[0] / "comun"))
import transiciones_video as TV  # noqa: E402

FUENTE = "C\\:/Windows/Fonts/arialbd.ttf"
TIPOS_TRANS = ["corte_seco", "disolvencia", "luz", "desenfoque", "zoom", "ninguna"]
CLASES_OV = ["edicion", "imagen", "subtitulo"]
A_TIPO = {"disolvencia": "disolvencia", "luz": "luz", "desenfoque": "apertura", "zoom": "zoom"}
N_CUADROS = 6
PICO_LUZ_MIN = 10   # una «luz» necesita subir >= 10 niveles de luminancia media sobre antes Y despues (mitad del umbral BAJO)
# Modelo por defecto = la cadena Gemini (gemini-3.8-flash primero). Gemma 4 (--modelos gemma-4-31b-it) responde en JSON
# y no gasta cuota de video, pero MEDIDO en R68 lee peor las tiras: no ve las disolvencias y descarta overlays reales.

ESQUEMA = {"type": "object", "properties": {
    "transiciones": {"type": "array", "items": {"type": "object", "properties": {
        "id": {"type": "integer"}, "tipo": {"type": "string", "enum": TIPOS_TRANS}}, "required": ["id", "tipo"]}},
    "overlays": {"type": "array", "items": {"type": "object", "properties": {
        "id": {"type": "integer"}, "clase": {"type": "string", "enum": CLASES_OV}}, "required": ["id", "clase"]}}},
    "required": ["transiciones", "overlays"]}

PROMPT_T = """PARTE 1 - TRANSICIONES. Cada tira T<n> son {nc} cuadros consecutivos de un video vertical (de izquierda a derecha),
cada uno con su tiempo en segundos arriba a la izquierda. Decidi como se pasa de un plano al otro en esa tira:
 corte_seco  = un cuadro es el plano A y el siguiente ya es el plano B, sin ningun cuadro intermedio.
 disolvencia = hay cuadros INTERMEDIOS donde se ven las dos imagenes mezcladas, una semitransparente sobre la otra.
 luz         = un destello o fogonazo (blanco o calido) cubre el cuadro, o una barra de luz lo barre.
 desenfoque  = el plano nuevo entra borroso y se aclara.
 zoom        = el plano nuevo entra con un acercamiento o alejamiento rapido (cambia la escala de golpe).
 ninguna     = no hay cambio de plano: es el mismo plano con movimiento.
Responde UNA etiqueta por tira. Si dudas entre corte_seco y otra, elegi la que SE VE en los cuadros."""

PROMPT_O = """PARTE 2 - TEXTOS Y GRAFICOS. Cada imagen O<n> es un cuadro del video con un recuadro ROJO alrededor de un texto o
grafico (el texto detectado va en la leyenda). Decidi que es lo del recuadro:
 edicion   = texto o grafico PUESTO POR LA EDICION encima del video (cartel, titulo, rotulo, globo de dialogo, sello,
             flecha, circulo, resaltado). No existe en la escena: se agrego despues.
 imagen    = es PARTE de la imagen filmada o generada: texto de una lamina, etiqueta o envase de un producto, placa, pantalla
             de celular o de computadora, libro, cartel del mundo real, dibujo o diagrama con sus propios rotulos.
 subtitulo = son los subtitulos del habla: frases cortas que acompanan la voz, en la parte baja o central, que cambian palabra a palabra o frase a frase.
Responde UNA clase por imagen."""

PROMPT_FIN = "Responde SOLO un JSON con las claves transiciones y overlays: [{id, tipo}] y [{id, clase}], un item por cada tira/imagen."


def run(cmd):
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode:
        raise RuntimeError(r.stderr.decode("utf8", "replace")[-300:])


def tira(video, c, fps, destino):
    """Tira de N_CUADROS cuadros alrededor del candidato, con el tiempo del cuadro quemado. El drawtext va ANTES de
    `fps` (si va despues, el %{pts} sale ~0,25 s adelantado) y con -copyts para conservar el tiempo del video."""
    dur = max(c.get("dur") or 0.3, 0.1)
    mid = c["t"] + dur / 2
    paso = min(max((dur + 0.3) / (N_CUADROS - 1), 0.067), 0.15)
    ini = max(mid - paso * (N_CUADROS - 1) / 2 - 0.02, 0)
    vf = (f"drawtext=fontfile='{FUENTE}':text='%{{pts\\:flt}}':x=6:y=6:fontsize=26:fontcolor=yellow:"
          f"box=1:boxcolor=black@0.7,fps={1 / paso:.4f},scale=270:-2,tile={N_CUADROS}x1")
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ini:.3f}", "-t", f"{paso * N_CUADROS + 0.2:.3f}", "-copyts",
         "-i", str(video), "-vf", vf, "-frames:v", "1", "-q:v", "4", str(destino)])


def cuadro_caja(video, t, caja, destino):
    x0, y0, x1, y1 = caja
    vf = (f"drawbox=x=iw*{x0:.4f}-4:y=ih*{y0:.4f}-4:w=iw*{x1 - x0:.4f}+8:h=ih*{y1 - y0:.4f}+8:color=red:t=4,"
          f"scale=-2:640")
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(video), "-vf", vf, "-frames:v", "1",
         "-q:v", "4", str(destino)])


def agrupar(overlays):
    """Une los overlays que son el mismo cartel visto como varias lineas: mismo tiempo (solape >= 60 % del mas corto),
    ambos con texto o ambos sin, y cajas pegadas (hueco vertical <= 0,04 y solape horizontal). -> lista de grupos."""
    grupos = []
    for o in sorted(overlays, key=lambda o: (o["t0"], (o.get("caja") or [0, 0])[1])):
        for g in grupos:
            sol = min(g["t1"], o["t1"]) - max(g["t0"], o["t0"])
            if sol <= 0.6 * min(g["t1"] - g["t0"], o["t1"] - o["t0"]) or bool(g["texto"]) != bool(o.get("texto")):
                continue
            a, b = g["caja"], o["caja"]
            hueco = max(a[1], b[1]) - min(a[3], b[3])
            if hueco <= 0.04 and min(a[2], b[2]) - max(a[0], b[0]) > 0:
                g["caja"] = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]
                g["t0"], g["t1"] = min(g["t0"], o["t0"]), max(g["t1"], o["t1"])
                g["texto"] = (g["texto"] + " / " + o["texto"]) if o.get("texto") else g["texto"]
                g["miembros"].append(o)
                break
        else:
            grupos.append({"t0": o["t0"], "t1": o["t1"], "caja": list(o["caja"]), "texto": o.get("texto") or "",
                           "tipo": o.get("tipo"), "miembros": [o]})
    return grupos


def preparar(video, sis, tmp):
    """Arma candidatos e imagenes. -> (cands_t, grupos_o, partes_para_el_modelo)"""
    planos = sis.get("planos") or []
    cands = TV.candidatos(video, planos)["candidatos"]
    grupos = agrupar([o for o in (sis.get("overlays") or []) if o.get("caja")])
    tmp.mkdir(parents=True, exist_ok=True)
    partes = []
    if cands:
        partes.append(PROMPT_T.format(nc=N_CUADROS))
        for i, c in enumerate(cands):
            f = tmp / f"T{i}.jpg"
            tira(video, c, None, f)
            partes += [f"T{i}:", f]
    if grupos:
        partes.append(PROMPT_O)
        for i, g in enumerate(grupos):
            f = tmp / f"O{i}.jpg"
            tm = (g["t0"] + g["t1"]) / 2
            cuadro_caja(video, tm, g["caja"], f)
            partes += [f"O{i} (leyenda: «{g['texto'] or 'sin texto: grafico'}»):", f]
    partes.append(PROMPT_FIN)
    return cands, grupos, partes


def clave_cache(partes, modelos):
    h = hashlib.sha1(("|".join(modelos) + "|temperatura0").encode())
    for p in partes:
        h.update(p.read_bytes() if isinstance(p, Path) else str(p).encode("utf8"))
    return h.hexdigest()[:16]


def preguntar(partes, modelos, cache_p, usar_cache, **kw):
    """`kw` (timeout=, presupuesto=, log=) pasa a `gemini.preguntar`: tope por intento y total, y dónde se anotan los rechazos."""
    k = clave_cache(partes, modelos)
    if usar_cache and cache_p.exists():
        c = json.loads(cache_p.read_text(encoding="utf8"))
        if c.get("clave") == k:
            c["cache"] = True
            return c
    import gemini
    r = gemini.preguntar(partes, esquema=ESQUEMA, modelos=modelos, temperatura=0, **kw)
    c = {"clave": k, "json": r["json"], "modelo": r["modelo"], "seg": r["seg"], "seg_respuesta": r["seg_respuesta"],
         "intentos": [list(x) for x in r["intentos"]], "cache": False, "porque": r.get("porque"),
         "tiempos": r.get("tiempos")}
    cache_p.parent.mkdir(parents=True, exist_ok=True)
    cache_p.write_text(json.dumps(c, ensure_ascii=False, indent=1), encoding="utf8")
    return c


def aplicar(sis, cands, grupos, resp):
    out = dict(sis)
    tr = {int(x["id"]): x["tipo"] for x in resp.get("transiciones") or [] if "id" in x}
    ov = {int(x["id"]): x["clase"] for x in resp.get("overlays") or [] if "id" in x}
    trans = list(sis.get("transiciones") or [])
    nuevas = []
    for i, c in enumerate(cands):
        tp = A_TIPO.get(tr.get(i))
        if tp == "luz" and c.get("pico_luz", 99) < PICO_LUZ_MIN:
            continue    # el modelo dice luz pero la luminancia no sube sobre antes Y despues: no es un destello
        if tp and not any(abs(c["t"] - x["t"]) <= 0.4 for x in trans):
            x = {"t": c["t"], "tipo": tp, "dur": c.get("dur"), "fuente": "segunda_lectura"}
            trans.append(x)
            nuevas.append(x)
    out["transiciones"] = sorted(trans, key=lambda x: x["t"])
    # overlays: fuera los grupos que el modelo dice que son de la imagen o subtitulo; un grupo sin respuesta se descarta
    quedan = []
    for i, g in enumerate(grupos):
        if ov.get(i) == "edicion":
            if not g["texto"]:
                # formas sin texto (flecha, circulo...): cada una es un overlay propio aunque compartan cuadro
                quedan += [dict(m, fuente="segunda_lectura") for m in g["miembros"]]
                continue
            rep = max(g["miembros"], key=lambda m: m.get("contraste") or 0)
            quedan.append(dict(rep, t0=g["t0"], t1=g["t1"], caja=g["caja"], texto=g["texto"],
                               fuente="segunda_lectura"))
    out["overlays"] = sorted(quedan, key=lambda o: o["t0"])
    return out, nuevas, len(grupos) - len(quedan)


def main(argv):
    a = list(argv)

    def opt(n, d=None):
        if n in a:
            i = a.index(n)
            v = a[i + 1]
            del a[i:i + 2]
            return v
        return d

    base = Path(opt("--base", "analisis/verdad-referencias"))
    entrada, salida = opt("--entrada", "_paso-ABC"), opt("--out", "_paso-ABC2")
    videos = Path(opt("--videos", "referencias/verdad"))
    solo = opt("--solo")
    mods = opt("--modelos")
    import gemini
    pri = mods.split(",") if mods else []
    modelos = pri or [gemini.MEDIDO]      # sin --modelos: SÓLO el medido (02-10; antes caía por toda la cadena)
    usar_cache = "--sin-cache" not in a
    dest = base / salida
    dest.mkdir(parents=True, exist_ok=True)
    for p in sorted((base / entrada).glob("*.json")):
        ref = p.stem
        if ref.startswith("_") or (solo and ref != solo):
            continue
        sis = json.loads(p.read_text(encoding="utf8"))
        out, linea = segunda_de(sis, videos / f"{ref}.mp4", dest / "_cache" / "img" / ref,
                                dest / "_cache" / f"{ref}.json", modelos, usar_cache)
        (dest / f"{ref}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf8")
        print(f"{ref}: {linea}", flush=True)
    return 0


def segunda_de(sis, video, tmp, cache_p, modelos, usar_cache=True, **kw):
    """La segunda lectura de UNA referencia (la usan `main` y `scripts/verificar/analizar_referencias.py`).
    `sis` = JSON fusionado A+B+C · `tmp` = carpeta de las imágenes · `cache_p` = caché de la respuesta ·
    `kw` = timeout=/presupuesto=/log= para la llamada. -> (json_con_segunda_lectura, línea_resumen)."""
    t0 = time.time()
    cands, grupos, partes = preparar(video, sis, tmp)
    seg_prep = time.time() - t0
    if len(partes) > 1:
        c = preguntar(partes, modelos, cache_p, usar_cache, **kw)
        resp = c["json"]
    else:
        c, resp = {"modelo": None, "seg": 0, "intentos": [], "cache": True}, {}
    out, nuevas, quitados = aplicar(sis, cands, grupos, resp)
    out["_meta_segunda_lectura"] = {
        "modelo": c.get("modelo"), "llamadas_con_imagenes": 1 if len(partes) > 1 else 0,
        "intentos_api": len(c.get("intentos") or []), "cache": c.get("cache"), "seg_llamada": c.get("seg"),
        "seg_total_sin_cache": round(seg_prep + (c.get("seg") or 0), 1), "seg_preparar": round(seg_prep, 1),
        "candidatos_transicion": len(cands), "transiciones_nuevas": len(nuevas),
        "grupos_overlay": len(grupos), "overlays_descartados": quitados,
        "respuesta": resp}
    linea = (f"cand_trans={len(cands)} nuevas={len(nuevas)} | overlays {len(grupos)} grupos -> "
             f"{len(out['overlays'])} | modelo={c.get('modelo')} llamada={c.get('seg')}s cache={c.get('cache')} "
             f"intentos={len(c.get('intentos') or [])} total={time.time() - t0:.0f}s"
             + (f" · POR QUÉ: {c['porque']}" if c.get("porque") else ""))
    out["_meta_segunda_lectura"]["porque"] = c.get("porque")
    out["_meta_segunda_lectura"]["tiempos"] = c.get("tiempos")
    return out, linea


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
