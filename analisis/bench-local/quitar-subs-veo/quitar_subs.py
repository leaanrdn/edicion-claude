"""quitar_subs.py (PRUEBA) — saca subtítulos inventados de un clip de Veo con OCR (máscara) + ProPainter (relleno).

1) RapidOCR en cada cuadro -> cajas de texto con forma de subtítulo (centradas, alto 1,5-9 % del cuadro).
2) Máscara = cajas agrandadas + ±3 cuadros (entradas/salidas del texto que el OCR no ve).
3) Se recorta SÓLO la franja con texto (ancho completo + contexto) y ProPainter la rellena a resolución nativa
   (entra en 8 GB de VRAM); el resto del cuadro no se toca.
4) Se pega la franja rellenada sólo dentro de la máscara (borde suavizado) y se re-encoda con el audio original.

    python quitar_subs.py <clip.mp4> <salida.mp4> [--pad 14] [--margen 96]
Corre con .venv-voz (OCR) para la máscara y .venv-bench (torch) para ProPainter.
"""
import argparse, json, shutil, subprocess, sys, tempfile, time
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

RAIZ = Path(r"C:\Users\user\Downloads\EdicionClaude")
PROP = RAIZ / ".venv-inpaint" / "ProPainter"
PY_BENCH = RAIZ / ".venv-bench" / "Scripts" / "python.exe"
import re
ETIQUETA = re.compile(r"MENTR|NENTR|HENTR|60 ?ML|DESCAN|EQUILI|EOUILI|INDUSTR|ARGENTIN|ALIMENT|SUPLEMENT|LABS")


def probe(src):
    i = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate", "-of", "json", src]))["streams"][0]
    return i["width"], i["height"], i["r_frame_rate"]


def leer(src, W, H):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)


def mascaras(frames, pad):
    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR()
    n, H, W, _ = frames.shape
    m = np.zeros((n, H, W), bool)
    textos = []
    for i, f in enumerate(frames):
        r, _ = ocr(f[:, :, ::-1])
        cajas = []
        for caja, txt, sc in (r or []):
            xs = [p[0] for p in caja]; ys = [p[1] for p in caja]
            x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
            if sc < 0.5 or not (0.015 <= (y1 - y0) / H <= 0.09) or y0 < H * 0.35 or ETIQUETA.search(txt.upper()):
                continue
            cajas.append((x0, x1, y0, y1, txt))
        # renglón de subtítulo = ANCHO (>= 25 % del cuadro) y centrado; las etiquetas del frasco miden <= 14 %
        # (medido en R74-ad3: la 1.ª versión, sin ancho, borraba las etiquetas de los dos frascos)
        semillas = [c for c in cajas if (c[1] - c[0]) / W >= 0.25 and abs((c[0] + c[1]) / 2 / W - 0.5) <= 0.15]
        for c in cajas:
            # una palabra suelta entra sólo si está a la altura de un renglón ancho del mismo cuadro
            if c in semillas or any(min(c[3], s[3]) - max(c[2], s[2]) > 0.5 * (c[3] - c[2]) for s in semillas):
                x0, x1, y0, y1, txt = c
                m[i, max(0, int(y0) - pad):int(y1) + pad, max(0, int(x0) - pad):int(x1) + pad] = True
                textos.append((i, txt))
    # ±3 cuadros: el texto que entra/sale con fundido y el OCR no lee
    mt = m.copy()
    for d in (1, 2, 3):
        mt[d:] |= m[:-d]; mt[:-d] |= m[d:]
    return mt, textos


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("dst")
    ap.add_argument("--pad", type=int, default=14)
    ap.add_argument("--margen", type=int, default=64)
    ap.add_argument("--min-cuadros", type=int, default=8)
    ap.add_argument("--sub", type=int, default=30, help="subvideo_length de ProPainter (menos = menos VRAM)")
    a = ap.parse_args()
    W, H, fps = probe(a.src)
    frames = leer(a.src, W, H).copy()
    t0 = time.time()
    m, textos = mascaras(frames, a.pad)
    print(f"OCR: {len(textos)} lecturas en {len(set(i for i, _ in textos))}/{len(frames)} cuadros "
          f"({time.time() - t0:.0f} s) · ej: {sorted(set(t for _, t in textos))[:6]}", flush=True)
    # grupos de renglones contiguos; uno que vive < MIN_CUADROS es una lectura falsa del OCR
    filas = np.where(m.any(axis=(0, 2)))[0]
    if not len(filas):
        sys.exit("!! el OCR no encontró subtítulos")
    grupos = []
    for g in np.split(filas, np.where(np.diff(filas) > 1)[0] + 1):
        vive = int(m[:, g[0]:g[-1] + 1].any(axis=(1, 2)).sum())
        if vive < a.min_cuadros:
            print(f"descartado: renglones {g[0]}-{g[-1]} ({vive} cuadros)", flush=True)
            m[:, g[0]:g[-1] + 1] = False
            continue
        grupos.append((int(g[0]), int(g[-1]), vive))

    tmp = Path(tempfile.mkdtemp(prefix="qsubs_"))
    for k, (r0, r1, vive) in enumerate(grupos):
        # franja = el grupo + contexto, alto múltiplo de 8 (ProPainter); cada grupo por separado entra en 8 GB
        y0 = max(0, r0 - a.margen); y1 = min(H, r1 + 1 + a.margen)
        y1 = y0 + ((y1 - y0) // 8) * 8
        mk = np.zeros_like(m); mk[:, r0:r1 + 1] = m[:, r0:r1 + 1]
        d = tmp / f"b{k}"; (d / "f").mkdir(parents=True); (d / "m").mkdir()
        for i, f in enumerate(frames):
            Image.fromarray(f[y0:y1]).save(d / "f" / f"{i:05d}.png")
            Image.fromarray((mk[i, y0:y1] * 255).astype(np.uint8)).save(d / "m" / f"{i:05d}.png")
        t0 = time.time()
        subprocess.run([str(PY_BENCH), "inference_propainter.py", "-i", str(d / "f"), "-m", str(d / "m"),
                        "-o", str(d / "out"), "--fp16", "--subvideo_length", str(a.sub), "--neighbor_length", "10",
                        "--ref_stride", "10", "--save_frames", "--width", str(W), "--height", str(y1 - y0)],
                       cwd=PROP, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        outf = sorted((d / "out").rglob("frames/*.png"))
        if len(outf) != len(frames):
            sys.exit(f"!! ProPainter devolvió {len(outf)} cuadros de {len(frames)}")
        for i, f in enumerate(frames):
            rell = np.asarray(Image.open(outf[i]).convert("RGB"), dtype=np.float32)
            peso = Image.fromarray((mk[i, y0:y1] * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)) \
                        .filter(ImageFilter.GaussianBlur(3))
            w = (np.asarray(peso, dtype=np.float32) / 255.0)[..., None]
            f[y0:y1] = np.clip(np.round(f[y0:y1] * (1 - w) + rell * w), 0, 255).astype(np.uint8)
        print(f"franja {k + 1}/{len(grupos)}: y {y0}-{y1} (texto {r0}-{r1}, {vive} cuadros) "
              f"ProPainter {time.time() - t0:.0f} s", flush=True)

    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
        "-r", fps, "-i", "-", "-i", a.src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14",
        "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", a.dst], stdin=subprocess.PIPE)
    enc.stdin.write(frames.tobytes()); enc.stdin.close(); enc.wait()
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"ok -> {a.dst}")


if __name__ == "__main__":
    main()
