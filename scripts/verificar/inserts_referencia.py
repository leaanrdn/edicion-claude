# -*- coding: utf-8 -*-
"""¿Qué IMÁGENES INSERTADAS usa la referencia, cuándo y dónde? — para extraerlas y reusarlas.

    python scripts/verificar/inserts_referencia.py <ref.mp4> [--broll] [--modelo gemini-flash-latest]

    --broll  lista TODO lo que no es a-roll (fotos fijas Y video, recuadro o pantalla completa, con
             persona y competidor marcados) — para decidir qué b-roll hay que GENERAR (27-09, R67).

Leandro, 2026-09-27 (R66-c6): *«si se usa una imagen de insert, utilizar la misma imagen
extrayéndola»*. Una foto/imagen fija que la referencia pone encima o a pantalla completa (la foto
del oído inflamado de n6) NO se regenera: se EXTRAE del video de la referencia (el cuadro limpio,
recortando el texto/cartel que tenga encima) y se coloca en nuestra pieza en el mismo momento del
guión.

Igual que `objeto_en_mano.py`: el video entero sube a Gemini en UNA llamada y vuelve JSON; cero
tokens de imagen para Claude. Salida: tramos `desde-hasta · pantalla completa|recuadro · qué es ·
texto encima · mejor segundo para extraer (el cuadro más limpio)`.
Clave y SSL: igual que `leer_frames.py` (~/.gemini_key, truststore). Tope gratis por modelo/día.
"""
import json
import sys
import time
from pathlib import Path

import truststore

truststore.inject_into_ssl()
from google import genai  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import gemini  # noqa: E402,F401  (registra el uso diario de cada pedido: ~/.gemini_uso, `uso_gemini.py`)

sys.stdout.reconfigure(encoding="utf-8")

PREGUNTA = """Sos asistente de edición. En este anuncio vertical, listá las IMÁGENES INSERTADAS: fotos o
imágenes FIJAS (no video de la persona hablando, no b-roll en movimiento) que aparecen a pantalla
completa o en un recuadro sobre el video. Respondé SOLO un JSON válido, en español:
{"inserts": [{"desde": 0.0, "hasta": 0.0, "modo": "pantalla completa | recuadro",
              "que_es": "descripción corta de la imagen",
              "texto_encima": "texto/cartel/emoji superpuesto, o \\"\\"",
              "mejor_segundo": 0.0, "zona_limpia": "dónde está la imagen sin el texto (arriba/centro/abajo...)"}]}
Segundos con un decimal. Si no hay ninguna, {"inserts": []}."""

# --broll (Leandro 27-09, R67): «insert» = SUPERPUESTO al a-roll sin llenar el cuadro; a pantalla
# completa es b-roll. Un insert/b-roll que en la referencia es VIDEO (una persona que se mueve) va
# como VIDEO (generado o de banco), nunca foto congelada. Esta pregunta lista TODO lo que no es el
# a-roll —fotos fijas Y video— para decidir qué hay que generar. Gemini ADIVINA foto/video: el
# veredicto se confirma con diff de píxeles acotado a la caja (reglas/BROLL.md, IMPREVISTOS §11).
PREGUNTA_BROLL = """Sos asistente de edición. En este anuncio vertical listá TODOS los planos que NO son la persona
que habla a cámara (a-roll): b-roll a pantalla completa, recuadros superpuestos sobre el a-roll, fotos fijas,
renders 3D, placas. Respondé SOLO un JSON válido, en español:
{"planos": [{"desde": 0.0, "hasta": 0.0, "modo": "pantalla completa | recuadro",
             "tipo": "video (hay movimiento dentro) | foto fija",
             "que_es": "descripción corta: quién/qué, dónde, qué hace",
             "persona": "sí | no", "producto_competidor": "sí | no (caja, parche, sobre, marca en cuadro)",
             "texto_encima": "texto quemado, o \\"\\""}]}
Segundos con un decimal. Un plano nuevo en cada corte. Si no hay ninguno, {"planos": []}."""


def main():
    a = sys.argv[1:]
    modelo = "gemini-flash-latest"
    if "--modelo" in a:
        i = a.index("--modelo"); modelo = a[i + 1]; del a[i:i + 2]
    broll = "--broll" in a
    if broll:
        a.remove("--broll")
    cli = genai.Client(api_key=(Path.home() / ".gemini_key").read_text().strip())
    f = cli.files.upload(file=a[0])
    while getattr(f.state, "name", str(f.state)) == "PROCESSING":
        time.sleep(3)
        f = cli.files.get(name=f.name)
    for intento in range(6):
        try:
            r = cli.models.generate_content(model=modelo, contents=[f, PREGUNTA_BROLL if broll else PREGUNTA])
            break
        except Exception as e:  # noqa: BLE001
            if intento == 5 or not any(c in str(e) for c in ("503", "429", "UNAVAILABLE", "RESOURCE_EXHAUSTED")):
                raise
            time.sleep(5 * 2 ** intento)
    try:
        cli.files.delete(name=f.name)
    except Exception:  # noqa: BLE001
        pass
    txt = r.text.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    if broll:
        try:
            pl = json.loads(txt).get("planos", [])
        except json.JSONDecodeError:
            print("!! respuesta no JSON:\n" + txt); return
        print(f"== {Path(a[0]).name} · {len(pl)} plano(s) no a-roll ({modelo}) — foto/video: confirmar con diff")
        for t in pl:
            comp = " · ⛔ COMPETIDOR (no se replica)" if str(t.get("producto_competidor", "")).startswith("s") else ""
            per = " · PERSONA" if str(t.get("persona", "")).startswith("s") else ""
            print(f"{t.get('desde', 0):6.1f}-{t.get('hasta', 0):6.1f}  {t.get('modo', '')} · {t.get('tipo', '')}:"
                  f" {t.get('que_es', '')}{per}{comp}"
                  + (f" · texto: «{t['texto_encima']}»" if t.get("texto_encima") else ""))
        return
    try:
        ins = json.loads(txt).get("inserts", [])
    except json.JSONDecodeError:
        print("!! respuesta no JSON:\n" + txt); return
    print(f"== {Path(a[0]).name} · {len(ins)} insert(s) ({modelo})")
    for t in ins:
        print(f"{t.get('desde', 0):6.1f}-{t.get('hasta', 0):6.1f}  {t.get('modo', '')}: {t.get('que_es', '')}"
              f" · texto: «{t.get('texto_encima', '')}» · extraer en {t.get('mejor_segundo', '')} s"
              f" ({t.get('zona_limpia', '')})")


if __name__ == "__main__":
    main()
