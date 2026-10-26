# -*- coding: utf-8 -*-
"""iconos_aplicar.py — aplica `<adN>/edit/iconos_tachados.json` sobre final_txt.mp4 (26-10, H49 ad4). IDEMPOTENTE.

    python scripts/componer/iconos_aplicar.py <tanda> <adN> [--dry]

`edit/iconos_tachados.json` = los parámetros del CLI de iconos_tachados.py: {"items": "parlante@10.1,audifono@11.1", "y": 70,
"size": 160, "hasta": 12.87, "gap"?, "x0"?, "cruz_delay"?, "pop"?, "cruz_color"?}. Sin el archivo NO hace nada.
Lo llama `editar.py` al final del paso `cartel` (antes de fx). Base = el final_txt que dejó el cartel (o final.mp4 si no hay
cartel); copia previa `edit/_final_txt_sin_iconos.mp4`; marca `edit/_iconos_tachados_marca.json` (mtime del resultado) para no
apilar los íconos al re-correr. Los pops de sonido siguen en `edit/sfx_retoques.json`.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry = "--dry" in sys.argv
    if len(args) != 2:
        sys.exit(__doc__)
    tanda = Path(args[0])
    if not tanda.is_dir():
        sys.path.insert(0, str(EDIC / "scripts" / "comun"))
        import tanda_nombre as _TN
        tanda = _TN.dl_dir(args[0])
    if not tanda.is_dir():
        sys.exit(f"!! no encuentro la tanda {args[0]}")
    edit = tanda / args[1] / "edit"
    cfg_p = edit / "iconos_tachados.json"
    if not cfg_p.exists():
        return 0
    cfg = json.loads(cfg_p.read_text(encoding="utf-8"))
    if not cfg.get("items"):
        print("   !! iconos_aplicar: iconos_tachados.json sin `items` (formato: {\"items\": \"parlante@10.1,…\", \"y\": 70, \"size\": 160, \"hasta\": 12.87})")
        return 1
    ft, fm, sin, marca = edit / "final_txt.mp4", edit / "final.mp4", edit / "_final_txt_sin_iconos.mp4", edit / "_iconos_tachados_marca.json"
    if not fm.exists():
        print(f"   !! iconos_aplicar: falta {fm}")
        return 1
    m = json.loads(marca.read_text(encoding="utf-8")) if marca.exists() else {}
    propio = ft.exists() and m.get("mtime_ns") == ft.stat().st_mtime_ns and sin.exists()
    if propio:
        base = sin if sin.stat().st_mtime_ns >= fm.stat().st_mtime_ns else fm
    else:
        base = ft if (ft.exists() and ft.stat().st_mtime_ns >= fm.stat().st_mtime_ns) else fm
    print(f"   re-aplicado: iconos_tachados ({cfg['items']}) sobre {base.name}" + ("  [DRY]" if dry else ""))
    if dry:
        return 0
    if base != sin:
        shutil.copy2(base, sin)
    cmd = [sys.executable, str(EDIC / "scripts" / "componer" / "iconos_tachados.py"), "--video", str(sin), "--out-video", str(ft),
           "--items", str(cfg["items"])]
    for k in ("y", "size", "gap", "x0", "cruz_delay", "pop", "cruz_color", "hasta"):
        if cfg.get(k) is not None:
            cmd += ["--" + k.replace("_", "-"), str(cfg[k])]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        print((r.stdout or "")[-800:] + (r.stderr or "")[-800:])
        print(f"   !! iconos_aplicar: iconos_tachados falló (rc {r.returncode})")
        return r.returncode
    marca.write_text(json.dumps({"mtime_ns": ft.stat().st_mtime_ns}), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
