# -*- coding: utf-8 -*-
"""BANCO C.3b - Gemma-4-E4B LOCAL, preguntas CERRADAS en una sola pasada (sin generar): ~0,25-0,5 s por llamada en vez de 1,5-5 s.

    PYTHONUTF8=1 .venv-voz/Scripts/python.exe scripts/analisis/banco_c_gemma_v2.py [tipo1 tipo3 persona overlays mezcla formas actividad] [--rehacer]

`banco_c_gemma_modelo.elegir` compara los logits de las letras de respuesta (A, B, C...) en una pasada: el costo de Gemma por llamada
es la pasada del prefijo (imagen) + 0,1 s por token generado, así que la respuesta es UNA letra. Guarda las probabilidades por opción
(se puede fijar un umbral único después). Salidas: _banco/C/gemma2_<tarea>.json. Puntuar con banco_c_eval2.py.
"""
import json
import sys
import time

sys.path.insert(0, __import__("os").path.dirname(__file__))
from banco_c_comun import REFS, SALIDA, cuadro, cuadros_plano, gpu, guardar, hasta_de, planos_verdad  # noqa: E402

TIPO_V = {
    "v1": """Es un cuadro de un plano de un anuncio en video vertical. ¿Qué tipo de imagen es? Respondé SOLO con una letra:
A = render 3D (cuerpo o cabeza translúcida, órganos, partículas luminosas, personaje pixar, caja del producto generada en 3D)
B = ilustración 2D / dibujo animado plano
C = selfie: una persona se filma a sí misma con el celular y mira a cámara
D = selfie frente a un espejo: se ve el celular en la mano
E = POV en primera persona: manos sosteniendo un objeto (sobre, frasco, celular, hojas)
F = producto: envase, caja, frasco o sobre solo en primer plano sobre fondo liso
G = placa gráfica de diseño con titular, botón y lista (endcard)
H = foto o video real de una persona o un médico, filmada por otra persona (no es selfie)
I = otra cosa (ilustración pictórica, collage, foto fusionada con 3D)""",
}
TIPO_OPC = ["A", "B", "C", "D", "E", "F", "G", "H", "I"]
TIPO_A_VERDAD = {"A": "3d", "B": "2d", "C": "selfie", "D": "selfie_espejo", "E": "pov", "F": "producto", "G": "endcard",
                 "H": "persona", "I": "otro"}

PERSONA_Q = {
    "mirada": ("¿La persona principal de este cuadro mira directamente al lente de la cámara? Respondé SOLO una letra:\n"
               "A = sí, mira a cámara\nB = no (mira a otro lado, de perfil, de espaldas o cabeza baja)\nC = no hay persona", ["A", "B", "C"]),
    "postura": ("¿Cómo está la persona principal? Respondé SOLO una letra:\nA = sentada\nB = de pie\nC = acostada\nD = no se ve el cuerpo / no hay persona",
                ["A", "B", "C", "D"]),
    "orient": ("¿Cómo está orientado el cuerpo/cara de la persona principal respecto de la cámara? Respondé SOLO una letra:\n"
               "A = de frente\nB = diagonal (tres cuartos)\nC = de perfil\nD = de espaldas\nE = no hay persona", ["A", "B", "C", "D", "E"]),
    "animo": ("¿Qué ánimo muestra la persona principal? Respondé SOLO una letra:\nA = serio\nB = preocupado o con dolor\nC = sonriente o alegre\n"
              "D = neutro\nE = no hay persona", ["A", "B", "C", "D", "E"]),
}
PERSONA_MAP = {"mirada": {"A": True, "B": False, "C": None}, "postura": {"A": "sentado", "B": "de_pie", "C": "acostado", "D": None},
               "orient": {"A": "frente", "B": "diagonal", "C": "perfil", "D": "espalda", "E": None},
               "animo": {"A": "serio", "B": "preocupado", "C": "sonriente", "D": "neutro", "E": None}}

# variante 2 de la orientación: sin «diagonal» (el modelo la elige para todo lo que no es frente: 7 de 7 perfiles de la verdad)
PERSONA_Q2 = {
    "orient": ("¿Cómo está la cabeza de la persona principal respecto de la cámara? Respondé SOLO una letra:\n"
               "A = de frente: se ven los dos ojos y la cara mira al lente\n"
               "B = de perfil o casi: se ve un solo lado de la cara, la cara apunta hacia un costado del cuadro\n"
               "C = de espaldas o nuca\nD = no hay persona", ["A", "B", "C", "D"]),
}
PERSONA_MAP2 = {"orient": {"A": "frente", "B": "perfil", "C": "espalda", "D": None}}

OV_PROMPT = """La imagen 1 es un cuadro de un video con un recuadro ROJO alrededor de un texto detectado («{txt}»). La imagen 2 es un recorte ampliado de ese recuadro con contexto.
¿El texto está escrito SOBRE un objeto de la escena (caja o envase de producto, etiqueta, frasco, lámina, póster, pizarra, pantalla de celular o computadora, libro, cartel del mundo real) o FLOTA sobre la imagen sin soporte físico, como un título agregado después por el editor del video? Respondé SOLO una letra:
A = flota: título, rótulo, globo o sello agregado por la edición
B = está sobre un objeto o una lámina de la escena
C = es un subtítulo del habla (frase corta al pie del cuadro)"""

MEZCLA_PROMPT = """Es un cuadro suelto de un video vertical. ¿Se ven DOS escenas distintas a la vez, una semitransparente encima de la otra (doble exposición, fundido entre dos imágenes)? Una sola escena con partículas, brillos o movimiento NO cuenta. Respondé SOLO una letra:
A = sí, dos escenas superpuestas
B = no"""

FORMA_PROMPT = """Es un cuadro de un video vertical de un anuncio. ¿Hay encima de la imagen un GRÁFICO DIBUJADO por la edición: una flecha, un círculo u óvalo trazado, un subrayado o un marco de resaltado de color? (no cuenta lo que es parte de la escena, ni el texto suelto). Respondé SOLO una letra:
A = sí
B = no"""

ACT_PROMPT = """Son {n} cuadros del mismo plano de un anuncio de video. Describí en español, en MÁXIMO 10 palabras, qué hace la persona o el objeto principal y dónde (ej.: «hombre se toca la oreja en un baño»). Sin adornos."""


def imagen(ruta):
    from PIL import Image
    return Image.open(ruta).convert("RGB")


def t_tipo(modelo, proc, M, n, var="v1", con_region=False):
    from banco_c_comun import recorte, region_de
    filas = []
    for ref in REFS:
        t_ref = 0.0
        for pl in planos_verdad(ref):
            rutas = [cuadro(ref, t) for t in cuadros_plano(ref, pl, n)]
            caja = region_de(ref, pl["t0"]) if con_region else None
            if caja:
                rutas = [recorte(r, caja) for r in rutas]
            ims = [imagen(r) for r in rutas]
            t0 = time.perf_counter()
            op, pr = M.elegir(modelo, proc, ims, TIPO_V[var], TIPO_OPC, max_soft_tokens=280 if n == 1 else 140)
            dt = time.perf_counter() - t0
            t_ref += dt
            filas.append({"ref": ref, "t0": pl["t0"], "t1": pl["t1"], "op": op, "tipo": TIPO_A_VERDAD[op], "pr": pr, "s": round(dt, 2)})
        print(f"  tipo n={n} {var} {ref}: {t_ref:.1f}s", flush=True)
    return filas


def t_persona(modelo, proc, M, qs=None, mapa=None):
    qs, mapa = qs or PERSONA_Q, mapa or PERSONA_MAP
    filas = []
    for ref in REFS:
        t_ref = 0.0
        for k, pl in enumerate(planos_verdad(ref)):
            ims = [imagen(cuadro(ref, cuadros_plano(ref, pl, 1)[0]))]
            r = {"ref": ref, "k": k, "t0": pl["t0"], "t1": pl["t1"]}
            t0 = time.perf_counter()
            for campo, (q, opc) in qs.items():
                op, pr = M.elegir(modelo, proc, ims, q, opc, max_soft_tokens=140)
                r[campo] = mapa[campo][op]
                r[campo + "_pr"] = pr
            r["s"] = round(time.perf_counter() - t0, 2)
            t_ref += r["s"]
            filas.append(r)
        print(f"  persona {ref}: {t_ref:.1f}s", flush=True)
    return filas


SEXO_PROMPT = """¿Quién es la persona principal de esta imagen (real, 3D o dibujada)? Respondé SOLO una letra:
A = un hombre
B = una mujer
C = no hay ninguna persona"""


def t_sexo(modelo, proc, M):
    from banco_c_comun import recorte, region_de
    filas = []
    for ref in REFS:
        t_ref = 0.0
        for pl in planos_verdad(ref):
            ruta = cuadro(ref, cuadros_plano(ref, pl, 1)[0])
            caja = region_de(ref, pl["t0"])
            if caja:
                ruta = recorte(ruta, caja)
            t0 = time.perf_counter()
            op, pr = M.elegir(modelo, proc, [imagen(ruta)], SEXO_PROMPT, ["A", "B", "C"], max_soft_tokens=140)
            dt = time.perf_counter() - t0
            t_ref += dt
            filas.append({"ref": ref, "t0": pl["t0"], "t1": pl["t1"], "sexo": {"A": "hombre", "B": "mujer", "C": None}[op], "pr": pr,
                          "s": round(dt, 2)})
        print(f"  sexo {ref}: {t_ref:.1f}s", flush=True)
    return filas


def t_overlays(modelo, proc, M):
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
            op, pr = M.elegir(modelo, proc, [im, rec], OV_PROMPT.format(txt=g["texto"] or "sin texto: gráfico"), ["A", "B", "C"],
                              max_soft_tokens=280)
            dt = time.perf_counter() - t0
            t_ref += dt
            filas.append({"ref": ref, "i": i, "t0": g["t0"], "t1": g["t1"], "texto": g["texto"], "verdad": g["verdad"], "op": op,
                          "pr": pr, "s": round(dt, 2)})
        print(f"  overlays {ref}: {t_ref:.1f}s", flush=True)
    return filas


def t_mezcla(modelo, proc, M, nf_tokens=140):
    cand = json.loads((SALIDA / "candidatos.json").read_text(encoding="utf8"))
    filas = []
    for ref in REFS:
        t_ref = 0.0
        for i, e in enumerate(cand[ref]["eventos"]):
            ps = []
            t0 = time.perf_counter()
            for c in e["cuadros"]:
                op, pr = M.elegir(modelo, proc, [imagen(c)], MEZCLA_PROMPT, ["A", "B"], max_soft_tokens=nf_tokens)
                ps.append(pr["A"])
            dt = time.perf_counter() - t0
            t_ref += dt
            filas.append({"ref": ref, "i": i, "t": e["t"], "origen": e["origen"], "verdad": e["verdad"], "pA": ps, "s": round(dt, 2)})
        print(f"  mezcla {ref}: {t_ref:.1f}s", flush=True)
    return filas


MEZCLA3_PROMPT = """Las imágenes 1 y 2 son dos planos distintos de un video (antes y después de un cambio de plano). La imagen 3 es un cuadro tomado en el medio del cambio.
¿La imagen 3 es una MEZCLA de las imágenes 1 y 2, con elementos de las dos a la vez, semitransparentes y superpuestos (fundido encadenado)? Si la imagen 3 es sólo una de las dos escenas (aunque con movimiento o brillo), la respuesta es B. Respondé SOLO una letra:
A = sí, mezcla de 1 y 2
B = no"""


def t_mezcla3(modelo, proc, M, nf_tokens=140):
    cand = json.loads((SALIDA / "candidatos.json").read_text(encoding="utf8"))
    filas = []
    for ref in REFS:
        t_ref = 0.0
        for i, e in enumerate(cand[ref]["eventos"]):
            ps = []
            t0 = time.perf_counter()
            A, B = imagen(e["cuadros"][0]), imagen(e["cuadros"][-1])
            for c in e["cuadros"][1:-1]:
                op, pr = M.elegir(modelo, proc, [A, B, imagen(c)], MEZCLA3_PROMPT, ["A", "B"], max_soft_tokens=nf_tokens)
                ps.append(pr["A"])
            dt = time.perf_counter() - t0
            t_ref += dt
            filas.append({"ref": ref, "i": i, "t": e["t"], "origen": e["origen"], "verdad": e["verdad"], "pA": [None] + ps + [None],
                          "s": round(dt, 2)})
        print(f"  mezcla3 {ref}: {t_ref:.1f}s", flush=True)
    return filas


FLECHA_PROMPT = """Es un cuadro de un video vertical de un anuncio. ¿Hay una FLECHA dibujada encima de la imagen por la edición (un trazo con punta de flecha de color, agregado después, que señala algo)? No cuenta lo que es parte de la escena. Respondé SOLO una letra:
A = sí
B = no"""

CIRCULO_PROMPT = """Es un cuadro de un video vertical de un anuncio. ¿Hay un CÍRCULO u ÓVALO trazado a mano o con línea de color encima de la imagen por la edición, rodeando algo para resaltarlo? No cuenta lo que es parte de la escena. Respondé SOLO una letra:
A = sí
B = no"""


def t_formas2(modelo, proc, M):
    from banco_c_gemma_tareas import cuadros_1fps
    filas = []
    for ref in REFS:
        t_ref = 0.0
        for t, ruta in cuadros_1fps(ref, hasta_de(ref)):
            im = imagen(ruta)
            t0 = time.perf_counter()
            _, pf = M.elegir(modelo, proc, [im], FLECHA_PROMPT, ["A", "B"], max_soft_tokens=280)
            _, pc = M.elegir(modelo, proc, [im], CIRCULO_PROMPT, ["A", "B"], max_soft_tokens=280)
            dt = time.perf_counter() - t0
            t_ref += dt
            filas.append({"ref": ref, "t": t, "pF": pf["A"], "pC": pc["A"], "s": round(dt, 2)})
        print(f"  formas2 {ref}: {t_ref:.1f}s", flush=True)
    return filas


def t_formas(modelo, proc, M):
    from banco_c_gemma_tareas import cuadros_1fps
    filas = []
    for ref in REFS:
        t_ref = 0.0
        for t, ruta in cuadros_1fps(ref, hasta_de(ref)):
            t0 = time.perf_counter()
            op, pr = M.elegir(modelo, proc, [imagen(ruta)], FORMA_PROMPT, ["A", "B"], max_soft_tokens=280)
            dt = time.perf_counter() - t0
            t_ref += dt
            filas.append({"ref": ref, "t": t, "pA": pr["A"], "s": round(dt, 2)})
        print(f"  formas {ref}: {t_ref:.1f}s", flush=True)
    return filas


def t_actividad(modelo, proc, M):
    filas = []
    for ref in REFS:
        t_ref = 0.0
        for k, pl in enumerate(planos_verdad(ref)):
            ims = [imagen(cuadro(ref, t)) for t in cuadros_plano(ref, pl, 3)]
            t0 = time.perf_counter()
            txt, _ = M.preguntar(modelo, proc, ims, ACT_PROMPT.format(n=3), max_nuevos=22, max_soft_tokens=70)
            dt = time.perf_counter() - t0
            t_ref += dt
            filas.append({"ref": ref, "k": k, "t0": pl["t0"], "t1": pl["t1"], "texto": txt, "s": round(dt, 2)})
        print(f"  actividad {ref}: {t_ref:.1f}s", flush=True)
    return filas


def main(argv):
    import banco_c_gemma_modelo as M
    import torch
    quiero = [a for a in argv if not a.startswith("--")] or ["tipo1", "tipo3", "persona", "overlays", "mezcla", "formas", "actividad"]
    rehacer = "--rehacer" in argv
    pend = [q for q in quiero if rehacer or not (SALIDA / f"gemma2_{q}.json").exists()]
    if not pend:
        print("nada pendiente")
        return 0
    with gpu("banco_c gemma v2 " + ",".join(pend)):
        t00 = time.perf_counter()
        modelo, proc, info = M.cargar()
        print("carga", info, flush=True)
        for q in pend:
            t1 = time.perf_counter()
            if q == "tipo1":
                filas = t_tipo(modelo, proc, M, 1)
            elif q == "tipo3":
                filas = t_tipo(modelo, proc, M, 3)
            elif q == "tipo1r":
                filas = t_tipo(modelo, proc, M, 1, con_region=True)
            elif q == "tipo3r":
                filas = t_tipo(modelo, proc, M, 3, con_region=True)
            elif q == "persona":
                filas = t_persona(modelo, proc, M)
            elif q == "sexo":
                filas = t_sexo(modelo, proc, M)
            elif q == "persona2":
                filas = t_persona(modelo, proc, M, PERSONA_Q2, PERSONA_MAP2)
            elif q == "overlays":
                filas = t_overlays(modelo, proc, M)
            elif q == "mezcla":
                filas = t_mezcla(modelo, proc, M)
            elif q == "mezcla3":
                filas = t_mezcla3(modelo, proc, M)
            elif q == "mezcla3_280":
                filas = t_mezcla3(modelo, proc, M, 280)
            elif q == "mezcla3_70":
                filas = t_mezcla3(modelo, proc, M, 70)
            elif q == "formas":
                filas = t_formas(modelo, proc, M)
            elif q == "formas2":
                filas = t_formas2(modelo, proc, M)
            elif q == "actividad":
                filas = t_actividad(modelo, proc, M)
            else:
                print("tarea desconocida", q)
                continue
            guardar(f"gemma2_{q}.json", {"filas": filas, "segundos_total": round(time.perf_counter() - t1, 1), "info_carga": info,
                                         "vram_pico_gb": round(torch.cuda.max_memory_allocated() / 1e9, 2)})
            print(f"{q}: {len(filas)} llamadas en {time.perf_counter() - t1:.0f}s", flush=True)
        del modelo
        torch.cuda.empty_cache()
    print(f"total {time.perf_counter() - t00:.0f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
