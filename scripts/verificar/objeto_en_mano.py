# -*- coding: utf-8 -*-
"""¿Qué tiene EN LA MANO el avatar que habla, y desde cuándo? — sobre un video de REFERENCIA.

    python scripts/verificar/objeto_en_mano.py <video.mp4> [--transcript <whisper.json>] [--modelo …]

Leandro, 2026-09-27: *«al ver los videos de referencia, si el avatar a-roll a partir de cierto
momento tiene algo en mano, ponerlo en prompt-avatar y desde qué bloque aparece (y si deja de
aparecer también)»*, con la menor cantidad de tokens posible.

Por eso NO se miran frames: se sube el VIDEO ENTERO a la API de Gemini en UNA llamada (sin
tokens de Claude, igual que `leer_frames.py`) y vuelve una línea de tiempo JSON de tramos
`{desde, hasta, objeto}` del que habla a cámara. Con `--transcript` (el .json de Whisper de la
referencia) cada cambio se imprime con la FRASE que se está diciendo ahí, que es lo que ubica
el BLOQUE del guión (el guión de la réplica calca el transcript).

Qué hacer con la salida: el objeto va en el prompt del avatar de la imagen que cubre ese bloque
(«…con un frasco de gotero Mentra en la mano»); si aparece a mitad de pieza es una imagen
DERIVADA desde ese bloque, y si desaparece, otra derivada sin él. Lo que es de la COMPETENCIA
(parche, caja de Tinicalm) se traduce a nuestro producto o se saca, nunca se copia.
Clave y SSL: igual que `leer_frames.py` (~/.gemini_key, truststore).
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

PREGUNTA = """Sos asistente de edición. En este anuncio vertical hay una o más personas que HABLAN a
cámara (a-roll); los planos de b-roll (sin la persona hablando) NO cuentan.
Seguí qué tiene EN LA MANO (o sostiene/muestra) la persona que habla, a lo largo de todo el video,
y qué objeto USA o tiene DELANTE con el que trabaja (portátil, taza, cuaderno, micrófono...).
Respondé SOLO un JSON válido, en español:
{"tramos": [{"desde": 0.0, "hasta": 0.0, "quien": "mujer 50 / hombre 30 ...",
             "objeto": "nada | descripción corta del objeto en la mano (frasco, caja, teléfono, parche...)",
             "delante": "nada | objeto que usa o tiene delante (portátil abierta, taza...)",
             "habla": "sí (mueve la boca en sincronía con la voz) | no (voz en off: la boca no acompaña)",
             "texto_en_objeto": "marca o texto legible del objeto, o \\"\\""}]}
Un tramo nuevo cada vez que el objeto aparece, cambia o desaparece. Segundos con un decimal.
Omití los tramos de b-roll."""


def _claves():
    """Todas las claves, en orden de uso — el mismo que `indexar_gemini.Rotador`: GEMINI_API_KEY(S) del
    entorno · `~/.gemini_keys` (una por línea, la PRIMERA es la principal) · `~/.gemini_key`.
    Leandro 01-10: «primero los más rápidos y de calidad» → la clave más rápida va primera en `~/.gemini_keys`."""
    import os
    ks = []
    for v in (os.environ.get("GEMINI_API_KEY", ""), os.environ.get("GEMINI_API_KEYS", "")):
        ks += [x.strip() for x in v.replace(";", ",").split(",")]
    for f in (Path.home() / ".gemini_keys", Path.home() / ".gemini_key"):
        if f.exists():
            ks += [x.strip().strip('"') for x in f.read_text(encoding="utf-8").splitlines()]
    return list(dict.fromkeys(k for k in ks if k and not k.startswith("#")))


def _cliente(i=0):
    return genai.Client(api_key=_claves()[i])


def preguntar_video(video, pregunta, cadena, modelo=None):
    """Sube el video y hace UNA pregunta, recorriendo MODELO × CLAVE: primero el mejor modelo en todas las
    claves (la más rápida primero), y recién después el modelo siguiente. → (texto, modelo, nº de clave).

    Por qué (01-10): con una sola clave, la cuota diaria del modelo bueno se agotaba a mitad de tanda y se
    caía a modelos peores o el video quedaba «FALLÓ» (jj4). El archivo subido es de UNA clave: se sube una
    vez por clave, sólo cuando hace falta. Cuota diaria (429 PerDay), 404 y 503 pasan a la combinación
    siguiente sin esperar; si TODAS fallan, se levanta el último error."""
    claves = _claves()
    clis, subidos, muertos, ultimo = {}, {}, set(), None
    orden = [modelo] + [m for m in cadena if m != modelo] if modelo else list(cadena)
    try:
        for m in orden:
            for i, k in enumerate(claves):
                if (m, None) in muertos:
                    break
                try:
                    cli = clis.setdefault(i, genai.Client(api_key=k))
                    if i not in subidos:
                        f = _reintentar(lambda: cli.files.upload(file=str(video)))
                        while getattr(f.state, "name", str(f.state)) == "PROCESSING":
                            time.sleep(2)
                            f = cli.files.get(name=f.name)
                        subidos[i] = f
                    r = cli.models.generate_content(model=m, contents=[subidos[i], pregunta])
                    return r.text or "", m, i + 1
                except Exception as e:  # noqa: BLE001
                    ultimo = e
                    if "404" in str(e):
                        muertos.add((m, None))          # el modelo no existe: no probarlo con otra clave
                    print(f"   ⚠ {m} · clave {i + 1}/{len(claves)}: {str(e)[:70]}", file=sys.stderr)
        raise ultimo or RuntimeError("sin claves en ~/.gemini_keys ni ~/.gemini_key")
    finally:
        for i, f in subidos.items():
            try:
                clis[i].files.delete(name=f.name)
            except Exception:  # noqa: BLE001
                pass


def _reintentar(f):
    # Nivel gratis: 503 «high demand» y 429 (tope) son normales → espera creciente.
    for intento in range(6):
        try:
            return f()
        except Exception as e:  # noqa: BLE001
            if intento == 5 or not any(c in str(e) for c in ("503", "429", "UNAVAILABLE", "RESOURCE_EXHAUSTED")):
                raise
            time.sleep(5 * 2 ** intento)


def tramos(video, modelo):
    cli = _cliente()
    f = _reintentar(lambda: cli.files.upload(file=str(video)))
    while getattr(f.state, "name", str(f.state)) == "PROCESSING":
        time.sleep(3)
        f = cli.files.get(name=f.name)
    r = _reintentar(lambda: cli.models.generate_content(model=modelo, contents=[f, PREGUNTA]))
    try:
        cli.files.delete(name=f.name)
    except Exception:  # noqa: BLE001
        pass
    txt = r.text.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    try:
        return json.loads(txt).get("tramos", [])
    except json.JSONDecodeError:
        print("!! respuesta no JSON:\n" + txt)
        return []


def frase_en(words, t, ancho=2.5):
    # `transcribir.py` escribe words[].text; el Whisper crudo (segments[].words[]) usa "word" (02-10)
    return " ".join(w.get("text", w.get("word", "")).strip() for w in words if t - ancho <= w["start"] <= t + ancho)


def main():
    a = sys.argv[1:]
    modelo = "gemini-3.5-flash"
    if "--modelo" in a:
        i = a.index("--modelo"); modelo = a[i + 1]; del a[i:i + 2]
    words = []
    if "--transcript" in a:
        i = a.index("--transcript")
        d = json.loads(Path(a[i + 1]).read_text(encoding="utf-8")); del a[i:i + 2]
        words = d.get("words") or [w for s in d.get("segments", []) for w in s.get("words", [])]
    video = Path(a[0])
    ts = tramos(video, modelo)
    print(f"== {video.name} · {len(ts)} tramos a-roll ({modelo})")
    prev = None
    for t in ts:
        # 27-09 (R66-c5): la portátil de n5 no estaba EN LA MANO y el prompt la perdió → «delante»
        obj = t.get("objeto", "?")
        # 27-09 (R67-c1): la mujer de j1 «mira a cámara» pero NO habla → era b-roll + VO, no a-roll
        if str(t.get("habla", "")).lower().startswith("no"):
            obj += " · ⚠ NO HABLA (voz en off → b-roll, no a-roll)"
        if t.get("delante") and t["delante"] != "nada":
            obj += f" · delante: {t['delante']}"
        marca = f" [{t['texto_en_objeto']}]" if t.get("texto_en_objeto") else ""
        cambio = "" if obj == prev else "  ← CAMBIA"
        print(f"{t.get('desde', 0):6.1f}-{t.get('hasta', 0):6.1f}  {t.get('quien', ''):<14} {obj}{marca}{cambio}")
        if words and cambio and prev is not None:
            print(f"        dice: «{frase_en(words, float(t.get('desde', 0)))}»")
        prev = obj


if __name__ == "__main__":
    main()
