#!/usr/bin/env python
"""cartel_chat.py — carteles TIPO CHAT de una réplica (R69-c2, 04-10): caja blanca redondeada con ✅ VERDE dibujado
(`texto_pantalla.py --estilo blanca` no trae glifos de emoji: sale un cuadrado, IMPREVISTOS) y «Sin …» en caja ROJA plana
con texto blanco en negrita. Sobre un video ya quemado (p. ej. `edit/final_txt.mp4`), sin tocar el audio.

    python scripts/componer/cartel_chat.py <entrada.mp4> <salida.mp4> <items.json> [--fs 56] [--png-dir DIR]

items.json = [{"texto": "Menos Agotado", "tipo": "check"|"sin", "desde": 13.23, "hasta": 14.7, "y": 1185}, ...]
`y` = borde SUPERIOR del cartel en px sobre 1080x1920, centrado en X. Imprime la caja de cada cartel (x0,y0,x1,y1)
para medirla contra cabeza/cuello (`capa_vs_persona.py`) y el subtítulo.
"""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path

from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
import texto_pantalla as TP  # noqa: E402  (fuente Poppins y colores de la casa)
sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
from texto_estandar import ANCHO_MAX as ANCHO_STD, INTERLINEA, fs_para  # noqa: E402  07-10 estándar fijo


def png(texto, tipo, fs):
    # ⛔ 07-10 ESTÁNDAR FIJO (scripts/comun/texto_estandar.py): fs None = ascendente 49 px; texto ≤ 784 px (más
    # renglones, nunca letra más chica); interlínea 85 px.
    fs = fs or fs_para(TP.FONTS / "Poppins" / "Poppins-Bold.ttf", 1080)
    f = TP._fuente(fs)
    lineas, act = [], ""
    for w in texto.split():
        cand = (act + " " + w).strip()
        if f.getlength(cand) <= ANCHO_STD or not act:
            act = cand
        else:
            lineas.append(act)
            act = w
    lineas.append(act)
    texto = lineas[0] if len(lineas) == 1 else "\n".join(lineas)
    bbs = [f.getbbox(l) for l in lineas]
    bb = bbs[0]
    tw = max(b[2] - b[0] for b in bbs)
    th = max(b[3] - b[1] for b in bbs)
    paso = max(INTERLINEA, th + round(fs * 0.22))
    th = th + paso * (len(lineas) - 1)
    pad_x, pad_y = round(fs * 0.55), round(fs * 0.34)
    ic = round(fs * 0.95) if tipo == "check" else 0          # lado del ✅
    gap = round(fs * 0.30) if ic else 0
    W, H = tw + 2 * pad_x + ic + gap, max(th, ic) + 2 * pad_y
    # ×3 para suavizar el borde y el check
    S = 3
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if tipo == "check":
        d.rounded_rectangle([0, 0, W * S - 1, H * S - 1], radius=TP.RADIO * S, fill=(255, 255, 255, 255))
        cx, cy, r = (pad_x + ic // 2) * S, (H // 2) * S, ic * S // 2
        d.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], radius=r // 4, fill=(76, 175, 80, 255))
        pts = [(cx - r * 0.50, cy + r * 0.02), (cx - r * 0.12, cy + r * 0.42), (cx + r * 0.52, cy - r * 0.38)]
        d.line(pts, fill=(255, 255, 255, 255), width=max(3, r // 4), joint="curve")
        letra, tx = (0, 0, 0, 255), pad_x + ic + gap
    else:                                                      # «Sin …»: caja roja plana, texto blanco
        d.rectangle([0, 0, W * S - 1, H * S - 1], fill=(214, 40, 40, 255))
        letra, tx = (255, 255, 255, 255), pad_x
    im = im.resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    for i, (l, b) in enumerate(zip(lineas, bbs)):
        d.text((tx + (tw - (b[2] - b[0])) // 2 - b[0], (H - th) // 2 - b[1] + i * paso), l, font=f, fill=letra)
    return im


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada"); ap.add_argument("salida"); ap.add_argument("items")
    ap.add_argument("--fs", type=int, default=None, help="default = ESTÁNDAR FIJO 07-10 (antes 56); pisarlo sólo si Leandro lo pide")
    ap.add_argument("--png-dir")
    a = ap.parse_args()
    items = json.load(open(a.items, encoding="utf8"))
    pd = Path(a.png_dir) if a.png_dir else Path(tempfile.mkdtemp(prefix="cartel_chat_"))
    pd.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", a.entrada]
    filt, last = [], "0:v"
    for i, it in enumerate(items):
        im = png(it["texto"], it["tipo"], it.get("fs", a.fs))
        p = pd / f"chat{i}.png"
        im.save(p)
        cmd += ["-i", str(p)]
        x0 = (1080 - im.size[0]) // 2
        y0 = int(it["y"])
        print(f"[{i}] {it['texto']!r} {it['desde']}-{it['hasta']} s · caja x{x0}-{x0 + im.size[0]} y{y0}-{y0 + im.size[1]} "
              f"({im.size[0]}x{im.size[1]})")
        out = f"v{i}"
        filt.append(f"[{last}][{i + 1}:v]overlay={x0}:{y0}:enable='between(t,{it['desde']},{it['hasta']})'[{out}]")
        last = out
    cmd += ["-filter_complex", ";".join(filt), "-map", f"[{last}]", "-map", "0:a?", "-c:v", "libx264", "-crf", "16",
            "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", a.salida]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-1500:]); sys.exit(1)
    print("OK ->", a.salida)


if __name__ == "__main__":
    main()
