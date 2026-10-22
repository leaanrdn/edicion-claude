# -*- coding: utf-8 -*-
"""vistos_pendientes.py — tras un RE-RENDER, ¿qué VISTOS de `texto_vs_cara_final` ya no valen?

    .venv-voz/Scripts/python.exe scripts/verificar/vistos_pendientes.py <PROYECTO> [ad2 ad4 …]
    .venv-voz/Scripts/python.exe scripts/verificar/vistos_pendientes.py FOUNDER/FOUNDER-R4-MADRE

Para cada pieza con `<proy>/adN/edit/_texto_cara_vistos.json` recalcula la firma de cada VISTO contra el entregable
ACTUAL (`FINAL CLAUDE/<proy>-adN.mp4`, misma `firma_ventana` del gate) y lista los que YA NO valen. De esos genera
`_auditoria/vistos_<proy>-<adN>.png` (1 cuadro por ventana, rotulado t + tipo + motivo viejo) para que el coordinador
los MIRE, y e imprime el comando `--visto` listo para copiar (uno por ventana). Sólo lee: no escribe en la carpeta de
la pieza. Sale 1 si hay pendientes (0 = todos los vistos siguen valiendo o no hay vistos).
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
REPO = HERE.parents[1]
DL = HERE.parents[2]
sys.stdout.reconfigure(encoding="utf-8")


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def cuadro(video, t, w=270, h=480):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-vf",
                          f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return raw[:w * h * 3] if len(raw) >= w * h * 3 else None


def hoja(video, items, salida):
    from PIL import Image, ImageDraw
    tiles = []
    for t, rot, rot2 in items:
        raw = cuadro(video, t)
        if raw is None:
            continue
        c = Image.new("RGB", (270, 540), (20, 20, 20))
        c.paste(Image.frombytes("RGB", (270, 480), raw), (0, 60))
        d = ImageDraw.Draw(c)
        d.text((4, 4), rot[:48], fill=(255, 255, 0))
        d.text((4, 20), rot2[:44], fill=(200, 200, 200))
        d.text((4, 36), rot2[44:88], fill=(200, 200, 200))
        tiles.append(c)
    if not tiles:
        return False
    cols = min(6, len(tiles))
    filas = (len(tiles) + cols - 1) // cols
    h = Image.new("RGB", (cols * 270, filas * 540), (0, 0, 0))
    for i, c in enumerate(tiles):
        h.paste(c, ((i % cols) * 270, (i // cols) * 540))
    Path(salida).parent.mkdir(parents=True, exist_ok=True)
    h.save(salida)
    return True


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    proy = _dlx(args[0], True).resolve()
    piezas = args[1:] or sorted(p.name for p in proy.glob("ad*") if (p / "edit" / "_texto_cara_vistos.json").exists())
    from bordes_broll import leer
    from texto_vs_cara_final import firma_ventana
    pend_total = 0
    for ad in piezas:
        vf = proy / ad / "edit" / "_texto_cara_vistos.json"
        if not vf.exists():
            print(f"{proy.name}-{ad}: sin vistos")
            continue
        from _ruta import entregable_proy
        video = entregable_proy(proy, ad)
        if not video.exists():
            print(f"{proy.name}-{ad}: falta el entregable {video}")
            pend_total += 1
            continue
        vistos = json.loads(vf.read_text(encoding="utf-8"))
        V = leer(video)
        malos = [v for v in vistos if firma_ventana(V, v["t0"], v["t1"]) != v["firma"]]
        print(f"{proy.name}-{ad}: {len(vistos)} visto(s), {len(malos)} YA NO valen")
        if not malos:
            continue
        pend_total += len(malos)
        png = REPO / "_auditoria" / f"vistos_{proy.name}-{ad}.png"
        items = [((v["t0"] + v["t1"]) / 2, f"{v['t0']}-{v['t1']}s {v['tipo'][11:]}", v["motivo"]) for v in malos]
        if hoja(video, items, png):
            print(f"   cuadros para MIRAR: {png}")
        print("   si se miró y sigue siendo falso, re-anotar (un comando por ventana):")
        for v in malos:
            print(f'   .venv-voz/Scripts/python.exe scripts/verificar/texto_vs_cara_final.py {args[0]} {ad} '
                  f'--visto {v["t0"]}-{v["t1"]} "{v["motivo"]} (re-render)" --tipo "{v["tipo"]}"')
        print(f"   luego: python editar.py <TANDA> {ad} --solo cierre")
    print("verde — todos los vistos valen" if not pend_total else f"PENDIENTES — {pend_total} visto(s) a revisar")
    return 1 if pend_total else 0


if __name__ == "__main__":
    sys.exit(main())
