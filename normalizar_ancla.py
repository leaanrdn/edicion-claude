# -*- coding: utf-8 -*-
"""Trunca cada transcript en el ancla «Corte».

    python normalizar_ancla.py "<carpeta del proyecto>"


GOTCHA nuevo: el motor a veces sigue hablando DESPUÉS del ancla (ad1-OFERTA: «…pocas unidades.
Corte. Dale, mandale mecha.»). `build.py` sólo aplica la lógica del ancla cuando «corte» es la
ÚLTIMA palabra transcrita — con un ad-lib detrás, `corte_s` queda en None, el VAD analiza el clip
entero y el improvisado se cuela en el corte final.

12-11 (H74 ad3): QUÉ es ancla lo decide `scripts/comun/ancla.py` (una regla para todos). La lista vieja de acá
contaba «corta»/«cortó» en cualquier lado y truncaba «…la zona se queda corta y te avisa con ese ruido» en «corta».

Arreglo: recortar el transcript en el ancla. Así `build.py` vuelve a ver «corte» como última
palabra, corta en el hueco previo y el ad-lib queda afuera. No se toca el video.
"""
import json, re, sys, unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
_SCRIPTS = Path(__file__).resolve().parent / "scripts"
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))
from comun.ancla import indices_ancla  # noqa: E402  (12-11: UNA regla del ancla)
RAIZ = Path(sys.argv[1] if len(sys.argv) > 1 else ".")


# acepta la carpeta del PROYECTO (la que tiene los adN) o un adN suelto. Pasarle el adN y que
# no encuentre nada en silencio es peor que un error: parece que no había ad-libs.
objetivos = sorted(RAIZ.glob("ad*/edit/transcripts/*.json")) or \
            sorted(RAIZ.glob("edit/transcripts/*.json"))
if not objetivos:
    print(f"no encuentro transcripts bajo {RAIZ}"); sys.exit(2)

tocados = 0
for tj in objetivos:
    j = json.loads(tj.read_text(encoding="utf-8"))
    ws = j.get("words", [])
    idx = indices_ancla(ws)
    if not idx or idx[-1] == len(ws) - 1:
        continue                                   # sin ancla, o el ancla ya cierra el clip
    corte = idx[-1]
    sobra = " ".join(w["text"] for w in ws[corte + 1:])
    j["words"] = ws[:corte + 1]
    if "text" in j:
        j["text"] = " ".join(w["text"] for w in j["words"])
    tj.write_text(json.dumps(j, ensure_ascii=False), encoding="utf-8")
    tocados += 1
    print(f"{tj.parent.parent.parent.name}/{tj.stem[:44]}  -> fuera: «{sobra[:60]}»")

print(f"\ntranscripts truncados en el ancla: {tocados}")
