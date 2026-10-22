# -*- coding: utf-8 -*-
"""La PLACA FINAL (endcard) de un video de referencia, en texto: ¿diseño gráfico o foto? + cada TEXTO.

    python scripts/verificar/endcard_referencia.py <video.mp4> [desde-hasta] [--modelo M]

Leandro, 2026-10-01 (R68-c2, clip 09): «me devuelve una endcard realista y no como el del video de
referencia. tampoco pusiste texto cuando sí debería». El prompt decía «frasco sobre musgo en una repisa
junto a una ventana» (una FOTO) y mandaba el texto «a edición»; la referencia cierra con una PLACA
DISEÑADA: producto + fondo + titular + beneficios + botón. `planos_referencia.py` sólo dice «endcard».

Una llamada a Gemini con el video entero (sin frames ni tokens de Claude). Sin tramo, mira el último plano.
Devuelve: estilo (placa diseñada / foto realista / render 3D), fondo, dónde está el producto y cómo se ve,
y CADA texto con su posición, color y tamaño relativo, más botón y sellos. Con eso el prompt del endcard:
  · replica el ESTILO de la placa (diseñada, no una foto de ambiente);
  · lleva los TEXTOS adentro (la imagen la escribe Nanobanana; Veo no escribe), adaptados: el titular y la
    oferta son los NUESTROS (texto del cliente), en español, con `TEXTO SIEMPRE EN ESPAÑOL`;
  · el producto es el frasco de gotero Mentra (nunca el de la competencia) y SIN `no text.`
Clave y SSL: igual que `objeto_en_mano.py`. Cadena de modelos: la de `planos_referencia.py`.
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from objeto_en_mano import preguntar_video  # noqa: E402
from planos_referencia import CADENA  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")

PREGUNTA = """Sos asistente de edición. Este es un anuncio vertical. Mirá SOLO {donde}: es la PLACA
FINAL (endcard) del anuncio. Describila para poder rehacerla, en español. Respondé SOLO un JSON válido:
{{"desde": 0.0, "hasta": 0.0,
  "estilo": "placa de DISEÑO GRÁFICO (composición publicitaria armada) | FOTO realista de ambiente | render 3D | mezcla (decí cuál)",
  "fondo": "qué hay de fondo (foto, color liso, degradado, ilustración) y sus colores",
  "producto": "qué producto se ve, cuántas unidades, dónde está en el cuadro, de qué tamaño, sobre qué apoya o si flota, con sombra/brillo",
  "textos": [{{"texto": "tal cual, con mayúsculas y signos", "donde": "arriba | centro | abajo | sobre el producto", "color": "", "tamano": "grande | medio | chico", "tipo": "titular | beneficio | botón | sello | precio | legal"}}],
  "boton": "texto y color del botón de llamada a la acción, o \\"\\"",
  "sellos_iconos": "tildes, sellos de garantía, íconos de envío, estrellas… o \\"\\"",
  "animacion": "qué se mueve (nada / el producto gira / los textos aparecen de a uno / brillo)",
  "composicion": "cómo se reparte el cuadro en una línea (qué va arriba, al medio y abajo)"}}
No inventes textos: si uno no se lee, poné \\"(ilegible)\\"."""


def main():
    a = sys.argv[1:]
    modelo = None
    if "--modelo" in a:
        i = a.index("--modelo"); modelo = a[i + 1]; del a[i:i + 2]
    if not a:
        sys.exit(__doc__)
    video = Path(a[0])
    donde = f"el tramo {a[1]} s" if len(a) > 1 else "el ÚLTIMO plano del video"
    preg = PREGUNTA.format(donde=donde)
    txt, m, _ = preguntar_video(video, preg, CADENA, modelo)
    txt = txt.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    try:
        d = json.loads(txt)
    except json.JSONDecodeError:
        sys.exit("!! respuesta no JSON:\n" + txt)
    print(f"== {video.name} · endcard {d.get('desde', '?')}-{d.get('hasta', '?')} s ({m})")
    for k in ("estilo", "fondo", "producto", "composicion", "boton", "sellos_iconos", "animacion"):
        if d.get(k):
            print(f"{k.upper():<14} {d[k]}")
    print("TEXTOS:")
    for t in d.get("textos", []):
        print(f"   [{t.get('tipo', '?')} · {t.get('donde', '?')} · {t.get('tamano', '?')} · {t.get('color', '?')}] «{t.get('texto', '')}»")


if __name__ == "__main__":
    main()
