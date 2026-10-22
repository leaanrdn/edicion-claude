# -*- coding: utf-8 -*-
"""Doc de los PROMPTS de los b-rolls de un rehook (para que Leandro los vea / regenere).

    python scripts/rehook/prompts_rehook.py [R72/_REHOOK-PLAN.json] [--salida Downloads/R72-R73-REHOOK-PROMPTS.md]

Lee el plan de rehook (`Downloads/R72/_REHOOK-PLAN.json`: por winner hN, cada b-roll con su tramo, lo que dice
la voz y el clip del banco) y, por cada clip, busca el prompt con que se GENERÓ en
`BANCO CLIPS MENTRA LABS/_PROMPT_ORIGEN.json` (Nanobanana Pro + Veo 3.1). Si el clip no tiene prompt de origen,
pone la descripción del índice (`_INDICE_GEMINI.json`) y lo marca «sin prompt de origen».
Salida: un .md en `Downloads/` (carpeta de acceso fácil de Leandro, 04-10).
"""
import json
import sys
from pathlib import Path

DL = Path.home() / "Downloads"
BANCO = DL / "BANCO CLIPS MENTRA LABS"


def leer(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:
        return {}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    plan_p = Path(args[0]) if args else DL / "R72" / "_REHOOK-PLAN.json"
    salida = DL / "R72-R73-REHOOK-PROMPTS-BROLL.md"
    if "--salida" in sys.argv:
        salida = Path(sys.argv[sys.argv.index("--salida") + 1])
    plan = leer(plan_p)
    origen = leer(BANCO / "_PROMPT_ORIGEN.json")
    indice = leer(BANCO / "_INDICE_GEMINI.json")

    out = ["# Rehooks R72 / R73 — prompts de los b-rolls", "",
           "Cada winner lleva 1-2 b-rolls del banco de Mentra **seguidos al inicio**, a pantalla completa y mudos; "
           "el audio del winner queda intacto y el subtítulo se repone encima. Abajo, por b-roll: el tramo, lo que dice "
           "la voz, el clip del banco y **el prompt con que se generó ese clip** (para regenerarlo o pedir uno nuevo "
           "parecido).", ""]
    sin = 0
    for pz in plan.get("piezas", []):
        out += [f"## {pz['T']} · {pz['h']}", ""]
        for i, b in enumerate(pz.get("broll", []), 1):
            clip = b["clip"]
            o = origen.get(clip) or {}
            out += [f"### b-roll {i} · {b['desde']:.2f}–{b['hasta']:.2f} s",
                    f"- **La voz dice:** «{b['dice']}»",
                    f"- **Clip del banco:** `{clip}`"]
            if o:
                out.append(f"- **Origen:** {o.get('tanda', '?')} {o.get('pieza', '')} · plano {o.get('plano', '?')}"
                           + (f" «{o['plano_titulo']}»" if o.get("plano_titulo") else ""))
                if o.get("prompt_imagen"):
                    out += ["", "**Nanobanana Pro (imagen):**", "", "```", o["prompt_imagen"].strip(), "```"]
                if o.get("prompt_video"):
                    out += ["", "**Veo 3.1 (video):**", "", "```", o["prompt_video"].strip(), "```"]
            else:
                sin += 1
                d = (indice.get(clip) or {}).get("descripcion", "")
                out.append(f"- ⚠ **sin prompt de origen** en el banco" + (f" — qué se ve: {d}" if d else ""))
            out.append("")
    salida.write_text("\n".join(out), encoding="utf-8")
    n = sum(len(p.get("broll", [])) for p in plan.get("piezas", []))
    print(f"OK -> {salida} · {len(plan.get('piezas', []))} winners · {n} b-rolls · sin prompt de origen: {sin}")


if __name__ == "__main__":
    main()
