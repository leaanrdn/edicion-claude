"""Gate NO declarable (21-10): karaoke y k-bold JAMAS juntos; en FOUNDER H36/H45/H46/H49 ninguno de los dos.
Uso: python scripts/verificar/karaoke_vs_kbold.py <tanda> <pieza>      |  ... <ruta/job.json>
rc 1 = rojo. k-bold = estilo "4"/"5"/"*bold*" o `karaoke_caja`. karaoke = `karaoke: true` (o `karaoke_color`) en el job.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "banco"))
SIN_NINGUNO = re.compile(r"FOUNDER-H(36|45|46|49)(?!\d)", re.I)


def main(a):
    if not a:
        print(__doc__)
        return 2
    if a[0].lower().endswith(".json"):
        job, nombre = Path(a[0]), a[0]
    else:
        import broll_reuso_founder as B
        d = B.dir_proyecto(a[0])
        job, nombre = d / a[1] / "edit" / "job.json", f"{d.name} {a[1]}"
    if not job.exists():
        print(f"OK {nombre}: sin job.json (nada que medir)")
        return 0
    j = json.loads(job.read_text(encoding="utf-8"))
    est = str(j.get("estilo"))
    kb = est in ("4", "5") or "bold" in est.lower() or bool(j.get("karaoke_caja"))
    ka = bool(j.get("karaoke")) or bool(j.get("karaoke_color"))
    mal = []
    if kb and ka:
        mal.append(f"k-bold (estilo {est}) y karaoke a la vez (karaoke={j.get('karaoke')}, color={j.get('karaoke_color')})")
    if SIN_NINGUNO.search(nombre + " " + str(job)) and (kb or ka):
        mal.append("FOUNDER H36/H45/H46/H49: ni karaoke ni k-bold")
    if mal:
        print(f"!! {nombre}: " + " · ".join(mal) + " — descartar karaoke del job (editar.py --desde subs lo hace solo)")
        return 1
    print(f"OK {nombre}: estilo {est}, karaoke={ka}, k-bold={kb}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
