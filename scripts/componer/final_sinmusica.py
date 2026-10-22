# -*- coding: utf-8 -*-
"""final_sinmusica.py — genera `<pieza>/edit/final_sinmusica.mp4` (entregable con la VOZ FV4 sola, sin música).

    python scripts/componer/final_sinmusica.py <TANDA> <pieza> [--out <entregable.mp4>] [--seco] [--forzar]

Lo corre SOLO `editar.py ... cierre` en piezas FOUNDER (las que tienen `edit/spine_fv4.wav`); en el resto no hace nada.
Receta (antes a mano en cada editor, `_RECETAS.md`): video del entregable en copia + `spine_fv4.wav` con
`volume=4.6dB,alimiter=limit=0.95`, aac 192k 48k, -shortest. Voz FV4 sola ≈ −13,5 LUFS; sin SFX de apertura.
Es un REMUX (no re-renderiza video): segundos. Idempotente: si el mp4 ya es más nuevo que el entregable y el wav, no
toca nada (sirve para piezas ya entregadas). `--seco` = dice qué haría sin escribir.
Entregable por default: `Downloads/FINAL CLAUDE/<T>-<nombre>.mp4` (nombre = `_edicion.json[pieza].pieza` o la pieza).
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DL = Path.home() / "Downloads"


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def tanda_dir(t):
    p = Path(t)
    if p.is_dir():
        return p.resolve()
    for c in (DL / t, DL / "FOUNDER" / t, _dlx(t)):
        if c.is_dir():
            return c
    sys.exit(f"!! no existe la tanda {t}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--out", help="entregable (default: FINAL CLAUDE/<T>-<nombre>.mp4)")
    ap.add_argument("--seco", action="store_true")
    ap.add_argument("--forzar", action="store_true")
    a = ap.parse_args()
    tdir = tanda_dir(a.tanda)
    edit = tdir / a.pieza / "edit"
    wav = edit / "spine_fv4.wav"
    if not wav.exists():
        return 0                      # no es FOUNDER (o no hay FV4): nada que hacer
    if a.out:
        src = Path(a.out)
    else:
        try:
            ed = json.load(open(tdir / "_edicion.json", encoding="utf-8")).get(a.pieza) or {}
        except Exception:
            ed = {}
        nombre = ed.get("pieza") if isinstance(ed, dict) and ed.get("pieza") else a.pieza
        src = DL / "FINAL CLAUDE" / f"{tdir.name}-{nombre}.mp4"
    if not src.exists():
        print(f"   ~ final_sinmusica: no existe el entregable {src} (se genera después de fx)")
        return 0
    dst = edit / "final_sinmusica.mp4"
    if dst.exists() and not a.forzar and dst.stat().st_mtime >= max(src.stat().st_mtime, wav.stat().st_mtime):
        print(f"   = final_sinmusica.mp4 al día ({a.pieza})")
        return 0
    if a.seco:
        print(f"   [seco] haría: {src.name} + {wav.name} -> {dst}")
        return 0
    tmp = edit / "_final_sinmusica.tmp.mp4"
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-i", str(wav), "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-af", "volume=4.6dB,alimiter=limit=0.95", "-c:a", "aac", "-b:a", "192k",
                        "-ar", "48000", "-shortest", str(tmp)], capture_output=True, text=True, errors="replace")
    if r.returncode:
        print(f"   !! final_sinmusica: ffmpeg falló: {r.stderr[-300:]}")
        tmp.unlink(missing_ok=True)
        return 1
    tmp.replace(dst)
    print(f"   + final_sinmusica.mp4 generado ({a.pieza})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
