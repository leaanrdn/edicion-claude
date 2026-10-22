# -*- coding: utf-8 -*-
"""¿EN QUÉ SE DIFERENCIAN dos (o más) planos PARECIDOS de un video de referencia? — en texto.

    python scripts/verificar/diferencia_planos.py <video.mp4> 14.7-19.1 31.3-33.0 [más tramos…] [--modelo M]

Leandro, 2026-10-01: «Si hay un prompt casi idéntico, volver a verificar en qué se diferencian cada
plano y agregarlo a cada prompt». Dos planos de la referencia que se describen igual («hombre toma
pastillas en la cocina» dos veces) dan dos prompts casi idénticos, y el motor devuelve dos imágenes
iguales: la réplica pierde el plano. Cuando `qa_prompts_imagen.py` corta por «PROMPTS CASI IDÉNTICOS»
(o al leer el `_PREFLIGHT.md` se ven dos planos gemelos), se corre ESTO sobre los tramos de la
referencia y lo que devuelve en «solo_en_este» se agrega al prompt de CADA uno.

Una llamada a Gemini con el video entero (sin frames ni tokens de Claude). Además de la diferencia,
devuelve por plano lo que la regla del 01-10 pide verificar: mirada, orientación (⛔ diagonal → en el
prompt va «persona no mira a cámara», no «diagonal»), postura, frente a qué, ánimo y tono de la imagen.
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

PREGUNTA = """Sos asistente de edición. En este anuncio vertical hay planos que se PARECEN entre sí.
Mirá SOLO estos tramos (segundos): {tramos}.
Compará esos planos entre sí y decime, en español, en qué se DIFERENCIA cada uno de los otros.
Respondé SOLO un JSON válido:
{{"en_comun": "lo que comparten (persona, lugar, acción) en una línea",
  "planos": [{{"tramo": "14.7-19.1",
              "solo_en_este": "lo que este plano tiene y los otros NO: encuadre (close-up / plano medio / general), postura, hacia dónde mira, qué hace con las manos, qué objeto, qué se ve de fondo, ropa. Concreto, 1-2 líneas",
              "mira_camara": "sí | no",
              "orientacion": "de frente | de perfil | diagonal | de espaldas",
              "postura": "de pie | sentado | acostado | agachado | caminando",
              "frente_a": "escritorio | mesa | mesada de cocina | espejo | cama | sillón | nada",
              "animo": "ánimo/expresión en 1-3 palabras",
              "tono": "tono de la imagen y la luz en pocas palabras"}}],
  "son_el_mismo_plano": "sí (es la misma toma repetida o continuada) | no"}}
Si de verdad no hay diferencia visible, decilo en «solo_en_este» («igual al otro») en vez de inventar."""


def main():
    a = sys.argv[1:]
    modelo = None
    if "--modelo" in a:
        i = a.index("--modelo"); modelo = a[i + 1]; del a[i:i + 2]
    if len(a) < 3:
        sys.exit(__doc__)
    video, tramos = Path(a[0]), a[1:]
    preg = PREGUNTA.format(tramos=" · ".join(tramos))
    txt, m, _ = preguntar_video(video, preg, CADENA, modelo)
    txt = txt.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    try:
        d = json.loads(txt)
    except json.JSONDecodeError:
        sys.exit("!! respuesta no JSON:\n" + txt)
    print(f"== {video.name} · {len(tramos)} planos comparados ({m})")
    print(f"EN COMÚN: {d.get('en_comun', '')}")
    print(f"¿MISMO PLANO?: {d.get('son_el_mismo_plano', '?')}")
    for p in d.get("planos", []):
        ori = str(p.get("orientacion", ""))
        mira = "persona no mira a cámara" if "diagonal" in ori.lower() or str(p.get("mira_camara", "")).lower().startswith("n") else "mira a cámara"
        print(f"\n{p.get('tramo', '?')}  → AL PROMPT: {p.get('solo_en_este', '')}")
        print(f"        {mira} · {ori if 'diagonal' not in ori.lower() else 'diagonal (no se escribe)'} · {p.get('postura', '')} · "
              f"frente a: {p.get('frente_a', '')} · ánimo: {p.get('animo', '')} · tono: {p.get('tono', '')}")


if __name__ == "__main__":
    main()
