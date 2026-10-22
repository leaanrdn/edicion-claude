# -*- coding: utf-8 -*-
"""Config del PDF de los DIEZ creativos de R33, ya editados y entregados.

Se arma desde el config de la tanda completa, pero con los datos REALES del render: duración
medida sobre el archivo entregado, nombre de archivo real, y el hook **tal como se escucha en el
video** (cuatro se generaron antes de la corrección de hooks y dicen el texto viejo).
"""
import json, subprocess, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
D = Path(__file__).resolve().parent
DOM = Path(r"C:\Users\user\Downloads\DOM2 MENTRA")
FINAL = Path(r"C:\Users\user\Downloads\FINAL CLAUDE")

CARPETA = {n: f"ad{n}" for n in range(1, 11)}
ARCHIVO = {1: "mentra_th-cuestionario_r33-c1_mujer48",
           2: "mentra_faceless-cronologica_r33-c2_mujer50",
           3: "mentra_dualcast-enumerativa_r33-c3_doctora48",
           4: "mentra_faceless-prohibicion_r33-c4_sinavatar",
           5: "mentra_th-unboxing_r33-c5_mujer49",
           6: "mentra_th-urgencia_r33-c6_docente51",
           7: "mentra_faceless-simulacion_r33-c7_enfermera48",
           8: "mentra_animado-personificacion_r33-c8_gotero",
           9: "mentra_animado-qa_r33-c9_mujer55",
           10: "mentra_th-comparativa_r33-c10_yoga50"}
# los que se generaron ANTES de clavar los hooks
VIEJO = {1: "HOOK y OFERTA", 3: "HOOK", 6: "HOOK", 10: "HOOK · EL PROBLEMA · LO QUE MIRO"}
# de dónde se lee el hook tal como se dice: el 1er clip a-roll, o el VO entero si es faceless
PRIMERO = {1: "Woman_answering_questions_directly", 2: "vo-c2",
           3: "Woman_telling_patient_side_effects", 4: "vo-c4-norm",
           5: "Woman_showing_purchased_item", 6: "Woman_speaking_about_promotion",
           7: "vo-sofia-fix", 8: "Mentra_Labs_cuatro_cosas_adentro",
           9: "Woman_55_years_old_confused", 10: "Woman_explaining_Ginkgo_presenta"}


def dur(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True).stdout.strip()
    return float(o) if o else 0.0


def hook_dicho(ad, frag):
    tdir = DOM / ad / "edit" / "transcripts"
    c = [p for p in tdir.glob("*.json") if p.stem.startswith(frag[:30])]
    if not c:
        return ""
    j = json.loads(sorted(c)[0].read_text(encoding="utf-8"))
    import re
    t = " ".join(w["text"] for w in j["words"])
    # el ancla se cuela con cualquier puntuación y hasta transcrita de oído («corto?», «¡Corte!»)
    t = re.sub(r"[¡¿]?\s*\b(corte|corta|corto|cortó)\b\s*[.,!?]*", " ", t, flags=re.I)
    t = re.sub(r"\s{2,}", " ", t).strip()
    for mal, bien in (("jingo", "Ginkgo"), ("jinggo", "Ginkgo"), ("gingo", "Ginkgo"),
                      ("shingo", "Ginkgo"), ("Shingo", "Ginkgo"), ("mientras", "Mentra"),
                      ("mentholabs", "Mentra Labs"), ("Mentral Apps", "Mentra Labs"),
                      ("mental apps", "Mentra Labs"), ("esperidina", "Hesperidina"),
                      ("Probable", "Probalo")):
        t = t.replace(mal, bien)
    t = t[:1].upper() + t[1:]
    # la primera frase alcanza para la ficha: corta en el cierre que aparezca ANTES, no en el
    # primero de la lista (si no, una pregunta seguida de punto se lleva las dos oraciones)
    pos = [(t.find(s), s) for s in (". ", "? ", "! ") if 0 <= t.find(s) < 130]
    if pos:
        i, s = min(pos)
        t = t[:i] + s.strip()
    return t.strip()[:120]


base = json.loads((D / "_pdf-r33-domingo.json").read_text(encoding="utf-8"))
creativos = []
for c in base["creativos"]:
    n = c["n"]
    c = dict(c)
    c["archivo"] = ARCHIVO[n]
    c["dur"] = "%.1f s" % dur(FINAL / f"{ARCHIVO[n]}.mp4")
    c["hook"] = hook_dicho(CARPETA[n], PRIMERO[n]) or c["hook"]
    if n in VIEJO:
        c["formato"] = (c["formato"] + " · ⚠ <b>el video dice el guión anterior en " + VIEJO[n]
                        + "</b> — los bloques de abajo son el guión ya corregido")
    creativos.append(c)

cfg = dict(base)
cfg["md"] = "guiones/R33-DOMINGO/mentra-r33-domingo-10.md"
cfg["out"] = "guiones/R33-DOMINGO/R33-DOMINGO-editados.pdf"
cfg["titulo"] = "MENTRA LABS — R33 · DOMINGO · los 10 editados"
cfg["subtitulo"] = (
  "<b>La tanda completa: 10 de 10 editados y entregados</b> (32,5 a 82,8 s). "
  "Público del día: <b>mujeres de 55 a 64 años</b> — 21 % de las ventas y el gancho validado con "
  "mejor costo por venta.<br/><b>10 réplicas estructurales</b> de los 11 anuncios de la competencia "
  "analizados el 2 de agosto (Forte Max · LIPO · MenLab · Aqualo).")
cfg["intro_titulo"] = "Qué se entrega"
cfg["intro"] = (
  "Los diez pasaron el pipeline completo: <b>trim VAD con ancla</b>, b-roll anticipado 0,4 s a la "
  "palabra clave, <b>subs u7</b> Poppins con sombra nube, <b>light-leak alternando dos variantes</b> "
  "y apertura con zoom-out y whoosh. Todos a 1080×1920 y a <b>−15 LUFS</b>.<br/><br/>"
  "<b>Tres formatos distintos de montaje.</b> Seis son talking-head o dualcast con b-roll de apoyo. "
  "El <b>2, el 4 y el 7</b> son <b>faceless</b>: voz en off de ElevenLabs sobre b-roll mudo, sin un "
  "solo cuadro del clip que trajo la voz. El <b>8 y el 9</b> son animados — y en el 9 la mujer real "
  "y el personaje 3D <b>nunca comparten cuadro</b>, se contestan por montaje.<br/><br/>"
  "<b>El cierre del 7 es la tienda real</b>, grabada de la landing y montada en scroll: el que "
  "entra al link ve exactamente esa pantalla.<br/><br/>"
  "<b>Lo que hay que saber antes de mirarlos:</b> siete clips de cuatro piezas se generaron el 2 de "
  "agosto, <b>antes</b> de la corrección de hooks, y dicen el texto anterior — están marcados en "
  "cada ficha. El montaje ya está hecho: cuando llegue el clip nuevo se pisa el archivo y se "
  "re-corren los tres comandos.")
cfg["creativos"] = creativos

out = D / "_pdf-r33-editados.json"
out.write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding="utf-8")
print("->", out.name)
for c in creativos:
    print(f"  c{c['n']:<3}{c['dur']:>8}  {c['archivo']}")
    print(f"        hook: {c['hook'][:92]}")
