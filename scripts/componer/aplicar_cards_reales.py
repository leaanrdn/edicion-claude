"""aplicar_cards_reales.py — superpone cards de comentarios REALES (capturas ya
guardadas en Downloads/, no generadas) sobre un hook `pip/final.mp4` ya con subs.

Creado 2026-09-25 (FOUNDER ALEJO, cambio de Leandro sobre la tarea "cards lejo1"): las
cards dejaron de generarse con `make_cards_founder.py` — se usan PNG reales de
respuestas a comentarios (Instagram/TikTok), ya transparentes (alpha 0 fuera del card,
255 dentro; sin blur/sombra en el borde — verificado con perfil de alpha). Este script
lee un `cards.json` (ver spec/ejemplo en `FOUNDER/ALEJO-EDIT/adh1/pip/cards.json`) y:
  1. recorta cada fuente a su bbox de contenido (`crop`),
  2. escala al ancho declarado (`render_size[0]`, alto proporcional con `-2`),
  3. cachea el resultado en `render` (no rehace si ya existe y es más nuevo que la fuente),
  4. arma UNA cadena de overlay en secuencia (una card visible por vez, corte seco,
     `enable='between(t,t0,t1)'`) sobre el `final.mp4` de entrada.

⛔ Correr esto SIEMPRE DESPUÉS del último re-quemado de subs (`subs.py` /
`aplicar_zonas_pip.py` reescriben `final.mp4` desde `av_nosubs.mp4`, que no lleva
cards — ver IMPREVISTOS.md §7). El orden correcto de la pieza es:
    hook_pip_founder.py → subs.py → aplicar_zonas_pip.py → aplicar_cards_reales.py
      → concat con el cuerpo → música → fx_pass.py

Uso:
    python scripts/componer/aplicar_cards_reales.py <pip_dir> [--cards cards.json]
        [--in final.mp4] [--out final.mp4]

<pip_dir> es la carpeta tipo `adh1/pip` (contiene `cards.json` y `final.mp4` por
default). Escribe sobre `--out` (por default pisa `final.mp4` — hace un `.bak` antes
si no existe uno para ese nombre exacto en esta corrida).
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path


def run(cmd):
    print("+", " ".join(str(c) for c in cmd))
    subprocess.run(cmd, check=True)


def ensure_render(card, pip_dir):
    render = pip_dir / card["render"] if not Path(card["render"]).is_absolute() else Path(card["render"])
    render = Path(card["render"])
    if not render.is_absolute():
        render = pip_dir / render
    src = Path(card["fuente_original"])
    # 20-10: las capturas de Downloads/comments/ se usan SIEMPRE desde su versión sin fondo (sin damero ni contorno)
    limpia = False
    try:
        sys.path.insert(0, str(Path(__file__).parent))
        from limpiar_comentarios import ruta_limpia
        nuevo = ruta_limpia(src) if src.exists() else src
        limpia = nuevo != src
        src = nuevo
    except Exception as e:  # sin la limpia: cae al original + crop (viejo)
        print(f"  ⚠ sin versión limpia ({e})")
    if render.exists() and src.exists() and render.stat().st_mtime >= src.stat().st_mtime:
        print(f"  (cache) {render}")
        return render
    render.parent.mkdir(parents=True, exist_ok=True)
    c = card["crop"]
    w, h = card["render_size"]
    vf = f"scale={w}:-2" if limpia else f"crop={c['w']}:{c['h']}:{c['x']}:{c['y']},scale={w}:-2"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-vf", vf, str(render)])
    return render


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("pip_dir", type=Path)
    ap.add_argument("--cards", default="cards.json")
    ap.add_argument("--in", dest="inp", default="final.mp4")
    ap.add_argument("--out", default="final.mp4")
    a = ap.parse_args(argv)

    pip_dir = a.pip_dir
    spec_path = pip_dir / a.cards if not Path(a.cards).is_absolute() else Path(a.cards)
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    in_video = pip_dir / a.inp if not Path(a.inp).is_absolute() else Path(a.inp)
    out_video = pip_dir / a.out if not Path(a.out).is_absolute() else Path(a.out)

    pos = spec["overlay_pos"]
    x, y = pos["x"], pos["y"]

    renders = [ensure_render(c, pip_dir) for c in spec["cards"]]

    inputs = ["-i", str(in_video)]
    for r in renders:
        inputs += ["-i", str(r)]

    fc_parts = []
    label = "0:v"
    for i, c in enumerate(spec["cards"], start=1):
        out_label = f"v{i}"
        fc_parts.append(
            f"[{label}][{i}:v]overlay={x}:{y}:enable='between(t,{c['t0']},{c['t1']})'[{out_label}]"
        )
        label = out_label
    fc = ";".join(fc_parts)

    tmp_out = out_video.with_suffix(".tmp_cards.mp4")
    cmd = ["ffmpeg", "-y", "-v", "error"] + inputs + [
        "-filter_complex", fc,
        "-map", f"[{label}]", "-map", "0:a",
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-c:a", "copy",
        str(tmp_out),
    ]
    run(cmd)

    if out_video.exists() and out_video.resolve() == in_video.resolve():
        bak = in_video.with_suffix(".PRE-CARDS-REALES.mp4.bak")
        if not bak.exists():
            import shutil
            shutil.copy2(in_video, bak)
            print(f"  backup: {bak}")

    import shutil
    shutil.move(str(tmp_out), str(out_video))
    print(f"OK -> {out_video}")


if __name__ == "__main__":
    main(sys.argv[1:])
