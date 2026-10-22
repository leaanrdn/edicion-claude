# -*- coding: utf-8 -*-
"""BANCO C.3 - Gemma-4-E4B LOCAL (int8, ver banco_c_gemma_modelo) sobre la verdad de R68. Sin Gemini.

    PYTHONUTF8=1 .venv-voz/Scripts/python.exe scripts/analisis/banco_c_gemma_tareas.py [tipo1 tipo3 trans overlays persona actividad] [--rehacer]

Una sola carga del modelo para todas las tareas (12 s) dentro de `with gpu(...)`. Cada tarea escribe
_banco/C/gemma_<tarea>.json con la respuesta CRUDA, la respuesta interpretada y los segundos por llamada; puntuar con banco_c_eval.py.
  tipo1      tipo_imagen + bn por plano, UN cuadro del medio (280 tokens)
  tipo3      lo mismo con TRES cuadros del plano (140 tokens c/u)
  trans      eventos de transición (candidatos.json): 8 cuadros sueltos por evento -> corte_seco/disolvencia/luz/desenfoque/zoom/ninguna
  overlays   grupos de overlay del OCR (candidatos.json): cuadro con la caja en rojo -> edicion/imagen/subtitulo
  persona    por plano: hay persona, mirada a cámara, postura, orientación, ánimo (JSON cerrado)
  actividad  por plano: una oración corta de qué se ve y qué hace (texto libre; se puntúa por palabras clave)
"""
import json
import re
import sys
import time

sys.path.insert(0, __import__("os").path.dirname(__file__))
from banco_c_comun import REFS, SALIDA, cuadro, cuadros_plano, gpu, guardar, planos_verdad  # noqa: E402

TIPO_PROMPT = """Es {n} de un plano de un anuncio de video vertical. Clasificá el ESTILO de la imagen con UNA etiqueta:
3d = render 3D (realista, médico/anatómico o estilo pixar), también si lleva una persona 3D
2d = ilustración o dibujo animado plano
selfie = una persona se filma a sí misma con el celular, cara cerca de cámara, mira a cámara
selfie_espejo = selfie frente a un espejo, se ve el celular en la mano
pov = primera persona: manos sosteniendo un objeto (sobre, frasco, celular) sobre una mesa
producto = el envase/caja/sobre del producto solo, en primer plano, sobre fondo liso o degradé
endcard = placa gráfica de diseño con titular, botón y lista de beneficios
persona = foto o video real de una persona (o un médico) filmada por otro, no es selfie
otro = ilustración pictórica, collage, foto fusionada con 3D, u otra cosa
Además bn = true si la imagen está en blanco y negro (sin colores), false si tiene color.
Respondé SOLO un JSON: {{"tipo": "<etiqueta>", "bn": false}}"""

TRANS_PROMPT = """Son 8 cuadros consecutivos (separados por 1/30 s) alrededor de un cambio de plano de un video vertical.
Decidí cómo se pasa de un plano al otro:
 corte_seco  = un cuadro es el plano A y el siguiente ya es el plano B, sin ningún cuadro intermedio.
 disolvencia = hay cuadros INTERMEDIOS donde se ven las dos imágenes mezcladas, una semitransparente sobre la otra.
 luz         = un destello o fogonazo (blanco o cálido) cubre el cuadro, o una barra de luz lo barre.
 desenfoque  = el plano nuevo entra borroso y se aclara.
 zoom        = el plano nuevo entra con un acercamiento o alejamiento rápido.
 ninguna     = no hay cambio de plano: es el mismo plano con movimiento.
Respondé SOLO un JSON: {"tipo": "<etiqueta>"}"""

OVERLAY_PROMPT = """Es un cuadro de un video con un recuadro ROJO alrededor de un texto o gráfico (texto detectado: «{txt}»).
Decidí qué es lo del recuadro:
 edicion   = texto o gráfico PUESTO POR LA EDICIÓN encima del video (cartel, título, rótulo, globo de diálogo, sello, flecha, círculo, resaltado). No existe en la escena: se agregó después.
 imagen    = es PARTE de la imagen filmada o generada: texto de una lámina, etiqueta o envase de un producto, placa, pantalla de celular o computadora, libro, cartel del mundo real, dibujo o diagrama con sus propios rótulos.
 subtitulo = son los subtítulos del habla: frases cortas que acompañan la voz, en la parte baja o central.
Respondé SOLO un JSON: {{"clase": "<etiqueta>"}}"""

PERSONA_PROMPT = """Es un cuadro de un plano de un anuncio de video. Respondé SOLO un JSON con esta forma exacta:
{"persona": true|false,            (hay una persona real o 3D como sujeto principal)
 "mirada_a_camara": true|false,    (la persona principal mira al lente)
 "postura": "sentado"|"de_pie"|"acostado"|"no_se_ve",
 "orientacion": "frente"|"diagonal"|"perfil"|"espalda"|"no_aplica",
 "animo": "serio"|"preocupado"|"dolor"|"sonriente"|"alegre"|"neutro"|"no_aplica"}"""

ACTIVIDAD_PROMPT = """Son {n} cuadros de un mismo plano de un anuncio de video. Describí en UNA oración corta, en español, qué se ve y qué hace la persona o el objeto principal (quién, qué hace, dónde, qué tiene en la mano). Sin interpretar ni adornar."""


FORMAS_PROMPT = """Es un cuadro de un video vertical de un anuncio. ¿Hay encima de la imagen un GRÁFICO DIBUJADO por la edición: una flecha, un círculo u óvalo trazado, un subrayado o un marco de resaltado de color? (no cuenta lo que es parte de la escena ni el texto suelto).
Respondé SOLO un JSON: {"forma": "flecha"|"circulo"|"subrayado"|"marco"|"ninguna"}"""


MEZCLA_PROMPT = """Es un cuadro suelto de un video vertical. ¿Se ven DOS escenas distintas a la vez, una semitransparente encima de la otra (doble exposición, fundido entre dos imágenes distintas)? Una sola escena con partículas, brillos o movimiento NO cuenta.
Respondé SOLO un JSON: {"mezcla": true|false}"""

TRANS2_PROMPT = """Son 8 cuadros consecutivos de un video vertical alrededor de un cambio de plano. El cuadro 1 es el plano A y el cuadro 8 es el plano B.
Respondé SOLO un JSON con estas claves:
 "a_y_b_distintos": true|false   (el cuadro 1 y el cuadro 8 son escenas distintas)
 "hay_mezcla": true|false        (algún cuadro entre el 2 y el 7 muestra a la vez la escena A y la escena B, una semitransparente sobre la otra)
 "hay_destello": true|false      (algún cuadro está cubierto por un destello o barra de luz blanca/cálida)"""


def tarea_mezcla(modelo, proc, preguntar):
    cand = json.loads((SALIDA / "candidatos.json").read_text(encoding="utf8"))
    filas = []
    for ref in REFS:
        t_ref = 0.0
        for i, e in enumerate(cand[ref]["eventos"]):
            res = []
            for c in e["cuadros"][1:-1]:
                t0 = time.perf_counter()
                txt, _ = preguntar(modelo, proc, [imagen(c)], MEZCLA_PROMPT, max_nuevos=15, max_soft_tokens=140)
                t_ref += time.perf_counter() - t0
                res.append((a_json(txt) or {}).get("mezcla"))
            filas.append({"ref": ref, "i": i, "t": e["t"], "origen": e["origen"], "verdad": e["verdad"], "mezcla": res})
        print(f"  mezcla {ref}: {t_ref:.1f}s", flush=True)
    return filas


def tarea_trans2(modelo, proc, preguntar):
    cand = json.loads((SALIDA / "candidatos.json").read_text(encoding="utf8"))
    filas = []
    for ref in REFS:
        t_ref = 0.0
        for i, e in enumerate(cand[ref]["eventos"]):
            ims = [imagen(c) for c in e["cuadros"]]
            t0 = time.perf_counter()
            txt, _ = preguntar(modelo, proc, ims, TRANS2_PROMPT, max_nuevos=40, max_soft_tokens=140)
            dt = time.perf_counter() - t0
            t_ref += dt
            filas.append({"ref": ref, "i": i, "t": e["t"], "origen": e["origen"], "verdad": e["verdad"], "crudo": txt,
                          "json": a_json(txt), "s": round(dt, 2)})
        print(f"  trans2 {ref}: {t_ref:.1f}s", flush=True)
    return filas


def cuadros_1fps(ref, hasta):
    """Un cuadro por segundo del video (ffmpeg una vez, jpg 540 de ancho) -> [(t, ruta)]."""
    import subprocess
    from banco_c_comun import CACHE, video
    d = CACHE / "fps1" / ref
    d.mkdir(parents=True, exist_ok=True)
    if not list(d.glob("f_*.jpg")):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", f"{hasta:.2f}", "-i", str(video(ref)), "-an", "-vf",
                        "fps=1,scale=540:-2:flags=area", "-q:v", "3", str(d / "f_%05d.jpg")], check=True)
    return [(i, p) for i, p in enumerate(sorted(d.glob("f_*.jpg")))]


def tarea_formas(modelo, proc, preguntar):
    from banco_c_comun import hasta_de
    filas = []
    for ref in REFS:
        t_ref = 0.0
        for t, ruta in cuadros_1fps(ref, hasta_de(ref)):
            t0 = time.perf_counter()
            txt, _ = preguntar(modelo, proc, [imagen(ruta)], FORMAS_PROMPT, max_nuevos=20, max_soft_tokens=280)
            dt = time.perf_counter() - t0
            t_ref += dt
            filas.append({"ref": ref, "t": t, "crudo": txt, "json": a_json(txt), "s": round(dt, 2)})
        print(f"  formas {ref}: {t_ref:.1f}s", flush=True)
    return filas


def a_json(txt):
    m = re.search(r"\{.*\}", txt, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except Exception:  # noqa: BLE001
        s = m.group(0).replace("True", "true").replace("False", "false").replace("'", '"')
        try:
            return json.loads(s)
        except Exception:  # noqa: BLE001
            return None


def guardar_tarea(nombre, filas, extra=None):
    guardar(f"gemma_{nombre}.json", {"filas": filas, **(extra or {})})


def imagen(ruta):
    from PIL import Image
    return Image.open(ruta).convert("RGB")


def tarea_tipo(modelo, proc, preguntar, n):
    filas = []
    for ref in REFS:
        t_ref = 0.0
        for pl in planos_verdad(ref):
            ts = cuadros_plano(ref, pl, n)
            ims = [imagen(cuadro(ref, t)) for t in ts]
            q = TIPO_PROMPT.format(n="un cuadro" if n == 1 else f"{n} cuadros")
            t0 = time.perf_counter()
            txt, ntok = preguntar(modelo, proc, ims, q, max_nuevos=40, max_soft_tokens=280 if n == 1 else 140)
            dt = time.perf_counter() - t0
            t_ref += dt
            filas.append({"ref": ref, "t0": pl["t0"], "t1": pl["t1"], "crudo": txt, "json": a_json(txt), "s": round(dt, 2),
                          "tokens_entrada": ntok})
        print(f"  tipo{n} {ref}: {t_ref:.1f}s", flush=True)
    return filas


def tarea_trans(modelo, proc, preguntar, fuente="candidatos.json", sufijo=""):
    cand = json.loads((SALIDA / fuente).read_text(encoding="utf8"))
    filas = []
    for ref in REFS:
        t_ref = 0.0
        for i, e in enumerate(cand[ref]["eventos"]):
            ims = [imagen(c) for c in e["cuadros"]]
            t0 = time.perf_counter()
            txt, ntok = preguntar(modelo, proc, ims, TRANS_PROMPT, max_nuevos=30, max_soft_tokens=70)
            dt = time.perf_counter() - t0
            t_ref += dt
            filas.append({"ref": ref, "i": i, "t": e["t"], "origen": e["origen"], "verdad": e["verdad"], "crudo": txt,
                          "json": a_json(txt), "s": round(dt, 2), "tokens_entrada": ntok})
        print(f"  trans{sufijo} {ref}: {t_ref:.1f}s", flush=True)
    return filas


def tarea_overlays(modelo, proc, preguntar):
    from PIL import ImageDraw
    cand = json.loads((SALIDA / "candidatos.json").read_text(encoding="utf8"))
    filas = []
    for ref in REFS:
        t_ref = 0.0
        for i, g in enumerate(cand[ref]["grupos"]):
            im = imagen(g["cuadro"])
            w, h = im.size
            x0, y0, x1, y1 = g["caja"]
            ImageDraw.Draw(im).rectangle([x0 * w - 4, y0 * h - 4, x1 * w + 4, y1 * h + 4], outline=(255, 0, 0), width=4)
            t0 = time.perf_counter()
            txt, ntok = preguntar(modelo, proc, [im], OVERLAY_PROMPT.format(txt=g["texto"] or "sin texto: gráfico"),
                                  max_nuevos=30, max_soft_tokens=280)
            dt = time.perf_counter() - t0
            t_ref += dt
            filas.append({"ref": ref, "i": i, "t0": g["t0"], "t1": g["t1"], "texto": g["texto"], "verdad": g["verdad"],
                          "crudo": txt, "json": a_json(txt), "s": round(dt, 2)})
        print(f"  overlays {ref}: {t_ref:.1f}s", flush=True)
    return filas


OVERLAY2_PROMPT = """La imagen 1 es un cuadro de un video con un recuadro ROJO alrededor de un texto detectado («{txt}»). La imagen 2 es un recorte ampliado de ese recuadro con algo de contexto.
Pregunta: ¿el texto está escrito SOBRE un objeto de la escena (caja o envase de producto, etiqueta, frasco, lámina, póster, pizarra, pantalla de celular o computadora, libro, cartel del mundo real) o FLOTA sobre la imagen sin ningún soporte físico, como un título o rótulo agregado después por el editor del video?
Respondé SOLO un JSON: {{"soporte": "objeto"|"flotante"|"subtitulo", "objeto": "<cuál, o ninguno>"}}"""


def tarea_overlays2(modelo, proc, preguntar):
    from PIL import ImageDraw
    cand = json.loads((SALIDA / "candidatos.json").read_text(encoding="utf8"))
    filas = []
    for ref in REFS:
        t_ref = 0.0
        for i, g in enumerate(cand[ref]["grupos"]):
            im = imagen(g["cuadro"])
            w, h = im.size
            x0, y0, x1, y1 = g["caja"]
            rec = im.crop((int(max(x0 * w - 0.10 * w, 0)), int(max(y0 * h - 0.05 * h, 0)), int(min(x1 * w + 0.10 * w, w)),
                           int(min(y1 * h + 0.05 * h, h))))
            ImageDraw.Draw(im).rectangle([x0 * w - 4, y0 * h - 4, x1 * w + 4, y1 * h + 4], outline=(255, 0, 0), width=4)
            t0 = time.perf_counter()
            txt, _ = preguntar(modelo, proc, [im, rec], OVERLAY2_PROMPT.format(txt=g["texto"] or "sin texto: gráfico"),
                               max_nuevos=40, max_soft_tokens=280)
            dt = time.perf_counter() - t0
            t_ref += dt
            filas.append({"ref": ref, "i": i, "t0": g["t0"], "t1": g["t1"], "texto": g["texto"], "verdad": g["verdad"],
                          "crudo": txt, "json": a_json(txt), "s": round(dt, 2)})
        print(f"  overlays2 {ref}: {t_ref:.1f}s", flush=True)
    return filas


def tarea_persona(modelo, proc, preguntar):
    filas = []
    for ref in REFS:
        t_ref = 0.0
        for k, pl in enumerate(planos_verdad(ref)):
            ims = [imagen(cuadro(ref, cuadros_plano(ref, pl, 1)[0]))]
            t0 = time.perf_counter()
            txt, _ = preguntar(modelo, proc, ims, PERSONA_PROMPT, max_nuevos=80, max_soft_tokens=280)
            dt = time.perf_counter() - t0
            t_ref += dt
            filas.append({"ref": ref, "k": k, "t0": pl["t0"], "t1": pl["t1"], "crudo": txt, "json": a_json(txt), "s": round(dt, 2)})
        print(f"  persona {ref}: {t_ref:.1f}s", flush=True)
    return filas


def tarea_actividad(modelo, proc, preguntar):
    filas = []
    for ref in REFS:
        t_ref = 0.0
        for k, pl in enumerate(planos_verdad(ref)):
            ts = cuadros_plano(ref, pl, 3)
            ims = [imagen(cuadro(ref, t)) for t in ts]
            t0 = time.perf_counter()
            txt, _ = preguntar(modelo, proc, ims, ACTIVIDAD_PROMPT.format(n=3), max_nuevos=70, max_soft_tokens=140)
            dt = time.perf_counter() - t0
            t_ref += dt
            filas.append({"ref": ref, "k": k, "t0": pl["t0"], "t1": pl["t1"], "texto": txt, "s": round(dt, 2)})
        print(f"  actividad {ref}: {t_ref:.1f}s", flush=True)
    return filas


def main(argv):
    quiero = [a for a in argv if not a.startswith("--")] or ["tipo1", "tipo3", "trans", "overlays", "persona", "actividad"]
    rehacer = "--rehacer" in argv
    pend = [q for q in quiero if rehacer or not (SALIDA / f"gemma_{q}.json").exists()]
    if not pend:
        print("nada pendiente")
        return 0
    from banco_c_gemma_modelo import cargar, preguntar
    import torch
    with gpu("banco_c gemma tareas " + ",".join(pend)):
        t0 = time.perf_counter()
        modelo, proc, info = cargar()
        print("carga", info, flush=True)
        for q in pend:
            t1 = time.perf_counter()
            if q == "tipo1":
                filas = tarea_tipo(modelo, proc, preguntar, 1)
            elif q == "tipo3":
                filas = tarea_tipo(modelo, proc, preguntar, 3)
            elif q == "trans":
                filas = tarea_trans(modelo, proc, preguntar)
            elif q == "trans_cortes":
                filas = tarea_trans(modelo, proc, preguntar, "candidatos_cortes.json", "_cortes")
            elif q == "overlays":
                filas = tarea_overlays(modelo, proc, preguntar)
            elif q == "overlays2":
                filas = tarea_overlays2(modelo, proc, preguntar)
            elif q == "persona":
                filas = tarea_persona(modelo, proc, preguntar)
            elif q == "actividad":
                filas = tarea_actividad(modelo, proc, preguntar)
            elif q == "formas":
                filas = tarea_formas(modelo, proc, preguntar)
            elif q == "mezcla":
                filas = tarea_mezcla(modelo, proc, preguntar)
            elif q == "trans2":
                filas = tarea_trans2(modelo, proc, preguntar)
            else:
                print("tarea desconocida", q)
                continue
            guardar_tarea(q, filas, {"segundos_total": round(time.perf_counter() - t1, 1), "info_carga": info,
                                     "vram_pico_gb": round(torch.cuda.max_memory_allocated() / 1e9, 2)})
            print(f"{q}: {len(filas)} llamadas en {time.perf_counter() - t1:.0f}s", flush=True)
        del modelo
        torch.cuda.empty_cache()
    print(f"total {time.perf_counter() - t0:.0f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
