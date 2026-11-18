"""Extrae del doc de bloques lo que hay que GENERAR, pieza por pieza, a un .md para el que genera.

    python scripts/pdf/bloques_pendientes.py <avatar-bloques.md> <salida.md>

Sale: el título de cada pieza, sus bloques a-roll (con la línea ⏱ del bloque corto), las notas
🎬 de edición y el b-roll a generar con sus prompts. No saca los prompts de imagen del avatar:
ésos van en el PDF de producción, con el frame de la referencia al lado.
Si <salida.md> ya existe, se conserva su encabezado (todo lo anterior al primer «## »).
"""
import re
import sys
from pathlib import Path

GUARDA = (r"^## \d+ ·", r"^▸ \*\*a-roll", r"^\*\*\[", r"^> 🎬 ")
BROLL = (r"^### B-ROLL de la pieza", r"^\*\*▸ ", r"^> \*\*estilo:\*\*", r"^`Nanobanana Pro:`",
         r"^`Veo 3\.1:`", r"^> ⚠ ", r"^> 📎 ")          # 12-11: 📎 = qué se adjunta en Flow


def main(src, out):
    out = Path(out)
    cab = "# bloques PENDIENTES\n\n"
    if out.exists():
        viejo = out.read_text(encoding="utf-8")
        cab = viejo[:viejo.index("\n## ") + 1] if "\n## " in viejo else viejo
    L, en_broll, en_raw = [], False, False
    for ln in Path(src).read_text(encoding="utf-8").splitlines():
        if re.match(r"^## \d+ ·", ln):
            en_broll = en_raw = False
        if re.match(r"^### B-ROLL de la pieza", ln):
            en_broll = True
        # FACELESS (raw del spec): los clips mudos y el VO corrido van ENTEROS — son lo que hay que
        # generar de esa pieza. Sin esto R66·c3 y R67·c6 salían sin nada (2026-09-26).
        # (27-09: «**LOS 11 CLIPS A GENERAR + 1 DEL BANCO**» de R67-c1 no matcheaba el `\*\*` pegado)
        # (03-10: el raw plano a plano abre «**LOS 7 PLANOS DE G1…**» —R69 y R70/R71— y no matcheaba:
        # las piezas sin voz salían sin un solo clip)
        if re.match(r"^\*\*LOS \d+ (CLIPS|PLANOS)\b", ln):
            en_raw = True
        if en_raw and not re.match(r"^## \d+ ·", ln):
            L.append(ln)
            continue
        if any(re.match(p, ln) for p in GUARDA) or (en_broll and any(re.match(p, ln)
                                                                     for p in BROLL)):
            if re.match(r"^(## |▸ |### )", ln):
                L.append("")
            L.append(ln)
    out.write_text(cab.rstrip("\n") + "\n\n" + "\n".join(L).strip("\n") + "\n", encoding="utf-8")
    print(f"OK -> {out} · {sum(1 for x in L if x.startswith('**['))} bloques · "
          f"{sum(1 for x in L if x.startswith('**▸ '))} b-roll")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(*sys.argv[1:3])
