# -*- coding: utf-8 -*-
"""test_oracion_por_clip.py — 30-10: la oración del PDF de prompts de Flow NO se corta en el punto de los miles
(«5.000» salía «…a más de 5.» + «000 argentinos…», H69 R2 / H67 R2) ni en una abreviatura («Dr.»)."""
import sys
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "pdf"))
import oracion_por_clip as O  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
fallas = []


def chk(n, ok):
    print(("PASA " if ok else "FALLA"), n)
    if not ok:
        fallas.append(n)


def plano(h):
    return h.replace("<b style='color:#B8860B'>", "").replace("</b>", "")


T = ("Este es el suplemento más vendido para el zumbido en el oído en la Argentina. "
     "Esto es lo que le llega a más de 5.000 argentinos con zumbido en el oído. "
     "Lo recomienda el Dr. Pérez a 1.500 pacientes, con 3,5 gotas. ¿Lo probaste?")
o1 = "Esto es lo que le llega a más de 5.000 argentinos con zumbido en el oído."
chk("cita antes de 5.000 → oración entera", plano(O.oracion(T, 30, "Esto es lo que le llega", 5)) == o1)
chk("cita después de 5.000 → oración entera", plano(O.oracion(T, 30, "con zumbido en el oído", 9)) == o1)
chk("cita con 5.000 adentro → oración entera", plano(O.oracion(T, 30, "más de 5.000 argentinos", 7)) == o1)
o2 = "Lo recomienda el Dr. Pérez a 1.500 pacientes, con 3,5 gotas."
chk("Dr. y 1.500 no cortan", plano(O.oracion(T, 30, "Pérez", 20)) == o2)
chk("? corta", plano(O.oracion(T, 30, "lo probaste", 29)) == "¿Lo probaste?")
chk("punto final de oración sigue cortando", plano(O.oracion(T, 30, "suplemento más vendido", 1)).endswith("Argentina."))
chk("mentra.com no corta", len(O.cortes("Entrá a mentra.com hoy. Listo.")) == 2)
chk("abreviatura al final no rompe", O.cortes("Lo dijo el Dr.") == [])

print("TODO PASA" if not fallas else f"{len(fallas)} FALLA(S): {fallas}")
sys.exit(1 if fallas else 0)
