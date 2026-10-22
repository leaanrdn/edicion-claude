# -*- coding: utf-8 -*-
"""estilo_texto_referencia.py — Gemini describe el SISTEMA de texto animado de un video (motion graphics sobre una
persona que habla: Remotion, CapCut, videomm…) y lista cada texto con tiempos, entrada, salida, posición y estilo.
Sin tokens de Claude: Claude lee sólo el JSON.

    .venv-voz/Scripts/python.exe scripts/verificar/estilo_texto_referencia.py <video> [--out <json>] [--fps 6]
    .venv-voz/Scripts/python.exe scripts/verificar/estilo_texto_referencia.py <video> --animacion --tramos 1.1-2.0,5.3-7.2
    (el python del sistema NO trae truststore ni google-genai: ModuleNotFoundError)

`--animacion` (02-10, Leandro: «los textos y subtítulos del video también tienen sus animaciones. ¿las viste?» — la
pasada general a 6 fps sólo dijo «palabra por palabra»): corta cada tramo (`<video>_tramos/aaa-bbb.mp4`) y pregunta
por la MECÁNICA de cada entrada/salida a `--fps` 24 (tipo, duración, desde qué escala/posición, color de la palabra
activa, cómo se distingue la GRANDE). Las curvas exactas (escala, subida, opacidad) se miden aparte con OCR a 30 fps
sobre los mismos tramos (`texto_en_video.py <tramo> --fps 30 --cache …`).

Origen (02-10): Leandro pasó un ejemplo hecho con Remotion para rehacer ugc-dinámico con Remotion
(`analisis/UGC-DINAMICO-REMOTION.md`). Los TIEMPOS de Gemini son aproximados (muestrea a `--fps`): la duración real
de cada texto en pantalla se mide con OCR (`texto_en_video.py --fps 10`); de acá sale el LOOK (cómo entra, qué
tipografía, qué recursos), no la lectura.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import gemini  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")

PREGUNTA = """Sos un editor de motion graphics. En este video vertical hay texto animado sobre una persona que habla.
Respondé SOLO JSON en español:
{"general": {"formato": "cómo está compuesto el cuadro (persona, fondo, b-roll, zooms)",
  "tipografias": "familias/pesos que se ven", "paleta": "colores del texto, acentos, cajas",
  "sistema": "cómo se organiza el texto en pantalla a lo largo del video (zonas, jerarquía, cuántas cosas a la vez)",
  "recursos_graficos": "íconos, emojis, flechas, barras, contadores, fondos de caja, partículas, etc."},
 "eventos": [{"t0": seg, "t1": seg, "texto": "exacto", "posicion": "arriba/centro/abajo + relación con la cabeza",
   "entrada": "cómo entra (pop de escala, sube, fade, palabra por palabra, máquina de escribir, máscara, etc.) y cuánto dura",
   "salida": "cómo sale", "estilo": "tamaño relativo, color, caja/contorno/sombra",
   "sincronia": "entra con la palabra dicha / antes / después",
   "otro": "cualquier detalle de movimiento (rebote, resaltado que barre, contador, etc.)"}],
 "ritmo": "qué tan rápido cambian los textos y si se alcanzan a leer"}
Listá TODOS los textos en pantalla, en orden, con tiempos lo más precisos posible."""


ANIMACION = """Sos un animador de motion graphics. Este clip corto (vertical) tiene subtítulos y/o textos animados.
Mirá cuadro a cuadro y describí la ANIMACIÓN de CADA texto que aparece. Respondé SOLO JSON en español:
{"textos": [{"t_aprox": seg, "texto": "exacto", "rol": "chico | GRANDE | placa | otro",
   "entrada": {"tipo": "lista de lo que pasa a la vez: fundido, desenfoque→nítido, sube, baja, desde izquierda, escala
               (desde qué % a 100 %), rebote/overshoot, máscara que revela (desde dónde), letra por letra, palabra por palabra",
               "dur_ms": número aproximado, "desplazamiento": "cuánto se mueve, en alturas de letra", "escala_inicial_pct": número o null},
   "color": "color del texto; si la palabra que se está diciendo tiene OTRO color/peso/fondo que las ya dichas, decilo",
   "destacado": "si esta palabra se distingue de las demás: tamaño, peso, color, cursiva, caja de fondo, subrayado, brillo",
   "quieto": "si se mueve mientras está en pantalla (deriva, zoom lento, respira) o queda fija",
   "salida": {"tipo": "corte seco, fundido, sube, escala, desenfoque…", "dur_ms": número, "juntos": "salen todos juntos o de a uno"},
   "estilo": "fuente (serif/sans, peso), mayúsculas, contorno, sombra, caja, alineación, interlineado"}],
 "resumen": "la REGLA general de animación de los subtítulos y de los textos en este clip, en 2-3 oraciones"}"""


INVENTARIO = """Sos director de arte de motion graphics. Hacé el INVENTARIO EXHAUSTIVO de todo lo que usa este video vertical
(subtítulos, textos, placas, gráficos, transiciones, sonidos), para replicar su estilo. Respondé SOLO JSON en español:
{"subtitulo": {"posicion": "dónde va respecto de la cabeza, en % del alto del cuadro",
   "composicion": "cuántos renglones, qué tamaño tiene cada uno, cómo se apilan (chico/GRANDE/chico), interlineado",
   "tipografia_chico": {"parecida_a": ["3 fuentes de Google Fonts más parecidas"], "peso": "100-900", "caja": "minúsculas/oración/MAYÚSCULAS", "tracking": "apretado/normal/abierto"},
   "tipografia_grande": {"parecida_a": ["…"], "peso": "…", "caja": "…", "tracking": "…"},
   "color_chico": "#hex", "color_grande": "#hex", "color_destacado": "#hex y cuándo se usa",
   "contorno": "no / grosor y color", "sombra": "no / tipo (difusa, dura), color, opacidad", "caja_fondo": "no / cómo",
   "sobre_placa": "cómo cambia el subtítulo cuando hay una placa a pantalla completa (color, lugar, tamaño)"},
 "placas": {"fondos": ["cada tipo de fondo: color #hex, degradado, textura, viñeta"],
   "tarjetas": "forma, radio de esquinas, sombra, borde, color",
   "tipografias": ["fuentes y estilos en placas (sans bold, serif cursiva, mono…) y para qué se usa cada una"],
   "numeros": "cómo se ven las cifras grandes (metálico, degradado, brillo que barre, 3D…)",
   "paleta": ["#hex de los colores que se repiten y su uso"],
   "recursos": [{"recurso": "nombre (cápsula con viñeta, badge ÷5, barra de progreso, contador, gráfico de barras, línea de tiempo, logos, íconos, flechas, tachado, resaltado de fila, VS, pila de hojas, curva, pista de carrera, check…)", "t": [segundos], "como": "cómo se ve y cómo se anima"}]},
 "transiciones": [{"entre": "cámara→placa, placa→cámara, placa→placa", "tipo": "corte, fundido, zoom, desenfoque, barrido…", "dur_ms": n, "t": [segundos]}],
 "sonido": [{"tipo": "whoosh, pop, click, tic de contador, riser…", "cuando": "con qué entra (texto, placa, transición)", "t": [segundos]}],
 "otros": ["todo lo demás que se repite y define el estilo (zoom de cámara, encuadre, viñeta, grano, final a negro…)"]}"""


def inventario(v, fps, out):
    r = gemini.preguntar([{"video": v, "fps": fps}, INVENTARIO], modelo=gemini.MEDIDO, timeout=900,
                         media_resolution="HIGH")
    j = r["json"] if isinstance(r["json"], dict) else {"crudo": r["crudo"]}
    out.write_text(json.dumps({"video": v.name, "fps": fps, "modelo": r["modelo"], "seg": round(r["seg"], 1), **j},
                              ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{out} · {r['modelo']} · {r['seg']:.0f} s")


def animacion(v, tramos, fps, out):
    import subprocess
    d = v.with_name(v.stem + "_tramos"); d.mkdir(exist_ok=True)
    res = []
    for tr in tramos.split(","):
        a, b = (float(x) for x in tr.split("-"))
        c = d / f"{a:06.2f}-{b:06.2f}.mp4"
        if not c.exists():
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{a}", "-to", f"{b}", "-i", str(v), "-an",
                            "-c:v", "libx264", "-crf", "12", str(c)], check=True)
        r = gemini.preguntar([{"video": c, "fps": fps}, ANIMACION], modelo=gemini.MEDIDO, timeout=600,
                             media_resolution="HIGH")
        j = r["json"] if isinstance(r["json"], dict) else {"crudo": r["crudo"]}
        res.append({"tramo": [a, b], "clip": c.name, "modelo": r["modelo"], "seg": round(r["seg"], 1), **j})
        print(f"   {a:.2f}-{b:.2f} s · {r['modelo']} · {r['seg']:.0f} s · {len(j.get('textos', []))} textos")
    out.write_text(json.dumps({"video": v.name, "fps": fps, "tramos": res}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{out}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out")
    ap.add_argument("--fps", type=float, default=6.0)
    ap.add_argument("--animacion", action="store_true"); ap.add_argument("--tramos")
    ap.add_argument("--inventario", action="store_true",
                    help="02-10: TODO lo que usa (tipografías, colores, contorno, placas, recursos, transiciones, sonido)")
    a = ap.parse_args()
    v = Path(a.video)
    if a.inventario:
        return inventario(v, a.fps if a.fps != 6.0 else 4.0, Path(a.out) if a.out else v.with_name(v.stem + "_inventario.json"))
    if a.animacion:
        return animacion(v, a.tramos, a.fps if a.fps != 6.0 else 24.0,
                         Path(a.out) if a.out else v.with_name(v.stem + "_animacion.json"))
    r = gemini.preguntar([{"video": v, "fps": a.fps}, PREGUNTA], modelo=gemini.MEDIDO, timeout=600,
                         media_resolution="MEDIUM")
    out = {"video": v.name, "modelo": r["modelo"], "seg": round(r["seg"], 1), "porque": r.get("porque"),
           **(r["json"] if isinstance(r["json"], dict) else {"crudo": r["crudo"]})}
    dst = Path(a.out) if a.out else v.with_name(v.stem + "_estilo_texto.json")
    dst.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{dst} · {r['modelo']} · {out['seg']} s · {len(out.get('eventos', []))} textos")


if __name__ == "__main__":
    main()
