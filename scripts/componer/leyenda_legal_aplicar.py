# -*- coding: utf-8 -*-
"""leyenda_legal_aplicar.py — quema la leyenda legal declarada en `_edicion.json[adN].leyenda_legal` sobre `edit/av_nosubs.mp4`,
IDEMPOTENTE (26-10). Lo llama `editar.py` solo antes de `subs` cuando la clave existe.

    python scripts/componer/leyenda_legal_aplicar.py <tanda> <adN> [--dry]

`leyenda_legal`: {"desde": 14.18, "hasta": 21.0, "texto"?: "...", "x"?: 540, "y"?: 1725, "fs"?: 34, "ancho"?: 860, "sombra"?: false}
Tiempos en SALIDA. Base = `av_nosubs_preley.mp4` (copia del av_nosubs SIN leyenda); marca `edit/_leyenda_legal.json` guarda la
declaración quemada y el mtime del av resultante: si el av no cambió y la declaración es la misma → no hace nada; si el build lo
rehízo → la base nueva es ese av; si cambió la declaración → rehace desde la base. No va como cartel (rompe cartel_caracteres).
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]


def main():
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    dry = "--dry" in sys.argv
    if len(args) != 2:
        sys.exit(__doc__)
    tanda, pieza = Path(args[0]), args[1]
    if not tanda.is_dir():
        tanda = Path("C:/Users/user/Downloads") / args[0]
        if not tanda.is_dir():
            cand = list(Path("C:/Users/user/Downloads").glob(f"*/{args[0]}"))
            tanda = cand[0] if cand else tanda
    ed = json.loads((tanda / "_edicion.json").read_text(encoding="utf-8")).get(pieza, {})
    L = ed.get("leyenda_legal")
    if not L:
        print("   leyenda_legal: no declarada — nada")
        return
    if "desde" not in L or "hasta" not in L:
        sys.exit("!! leyenda_legal necesita desde y hasta")
    edit = tanda / pieza / "edit"
    av, base, marca = edit / "av_nosubs.mp4", edit / "av_nosubs_preley.mp4", edit / "_leyenda_legal.json"
    if not av.exists():
        sys.exit(f"!! falta {av}")
    m = json.loads(marca.read_text(encoding="utf-8")) if marca.exists() else {}
    if m.get("decl") == L and m.get("mtime_ns") == av.stat().st_mtime_ns and base.exists():
        print("   leyenda_legal: ya quemada (mismo av, misma declaración) — nada")
        return
    if m.get("mtime_ns") != av.stat().st_mtime_ns or not base.exists():
        if not dry:
            shutil.copy2(av, base)     # av nuevo (build) o primera vez: ese es el sin-leyenda
    cmd = [sys.executable, str(EDIC / "scripts" / "componer" / "leyenda_legal.py"), str(base), str(edit / "_av_ley_tmp.mp4"),
           "--desde", str(L["desde"]), "--hasta", str(L["hasta"]), "--x", str(L.get("x", 540)), "--y", str(L.get("y", 1725)),
           "--fs", str(L.get("fs", 34)), "--ancho", str(L.get("ancho", 860))]
    if L.get("texto"):
        cmd += ["--texto", L["texto"]]
    if L.get("sombra"):
        cmd.append("--sombra")
    if dry:
        print("   [DRY]", " ".join(cmd))
        return
    subprocess.run(cmd, check=True)
    tmp = edit / "_av_ley_tmp.mp4"
    tmp.replace(av)
    marca.write_text(json.dumps({"decl": L, "mtime_ns": av.stat().st_mtime_ns}), encoding="utf-8")
    print(f"   leyenda_legal quemada en {av.name} (base {base.name})")


if __name__ == "__main__":
    main()
