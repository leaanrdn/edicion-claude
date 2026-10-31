# -*- coding: utf-8 -*-
"""reaplicar_tras_build.py — re-aplica SOLO lo declarado que un build pisa en `edit/av_nosubs.mp4` (26-10, H49 ad1/ad8/ad10).

    python scripts/componer/reaplicar_tras_build.py <tanda> <adN> [--dry]

Lo llama `editar.py` al final del paso `build` (después de recomponer_verdes/FV4/split). Sin `<adN>/cards/cards.json`,
`edit/inserts_detras.json` ni `edit/zooms.json` NO hace nada (piezas viejas intactas). Orden: 1) invalida los caches que se
reusaban VIEJOS (av_nosubs_precards/_preinsdetras/_sin_zoom/_zoom/_preley.mp4, _inserts_detras_sello.json, _cabeza_cuello.json,
_rasgos_cara.json) 2) cards_detras.py (si hay cards.json) 3) inserts_detras.py (si hay edit/inserts_detras.json; 30-10)
4) zoom_tramos.py --aplicar (si hay zooms.json) 5) borra _cabeza_cuello/_rasgos_cara (la cabeza cambió). La leyenda legal la
rehace `subs` (leyenda_legal_aplicar: si el av cambió, su base nueva es ese av), y los verdes ya vienen del build. Una línea por paso.
"""
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
CACHES = ("av_nosubs_precards.mp4", "av_nosubs_sin_zoom.mp4", "av_nosubs_zoom.mp4", "av_nosubs_preley.mp4",
          "av_nosubs_preinsdetras.mp4", "_inserts_detras_sello.json",          # 30-10: inserts_detras.py
          "_cabeza_cuello.json", "_rasgos_cara.json")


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
    d = tanda / args[1]
    edit = d / "edit"
    cards, zooms = d / "cards" / "cards.json", edit / "zooms.json"
    detras = edit / "inserts_detras.json"
    if not (cards.exists() or zooms.exists() or detras.exists()):
        return 0
    if not (edit / "av_nosubs.mp4").exists():
        print(f"   !! reaplicar_tras_build: falta {edit / 'av_nosubs.mp4'}")
        return 1
    print(f"   re-aplicado tras build: caches viejos invalidados ({', '.join(c for c in CACHES if (edit / c).exists()) or 'ninguno'})")
    if not dry:
        for c in CACHES:
            (edit / c).unlink(missing_ok=True)
    pasos = []
    if cards.exists():
        pasos.append(("cards_detras", [sys.executable, str(EDIC / "scripts" / "componer" / "cards_detras.py"), str(edit), str(cards)]))
    if detras.exists():     # 30-10: después de las cards (quedan debajo de la persona igual) y ANTES del zoom (recorte sin zoom)
        pasos.append(("inserts_detras", [sys.executable, str(EDIC / "scripts" / "componer" / "inserts_detras.py"), str(edit),
                                         str(detras)]))
    if zooms.exists():
        pasos.append(("zoom_tramos --aplicar", [sys.executable, str(EDIC / "scripts" / "componer" / "zoom_tramos.py"),
                                                str(edit), str(zooms), "--aplicar"]))
    for nom, cmd in pasos:
        print(f"   re-aplicado tras build: {nom}" + ("  [DRY]" if dry else ""))
        if dry:
            continue
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            print((r.stdout or "")[-800:] + (r.stderr or "")[-800:])
            print(f"   !! reaplicar_tras_build: {nom} falló (rc {r.returncode})")
            return r.returncode
    if not dry:
        for c in ("_cabeza_cuello.json", "_rasgos_cara.json"):
            (edit / c).unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
