# -*- coding: utf-8 -*-
"""cards_detras.py — cards de chat REALES sobre el a-roll que, en `t_detras`, pasan DETRÁS de la persona (13-10 H32 ad10).

    python scripts/componer/cards_detras.py <edit/> <cards.json>

cards.json: {"t_detras": 5.5, "t_fin": 6.64, "alfa": "_compose/video_concat_alfa.mp4", "frente": "_compose/video_concat_frente.mp4",
             "cards": [{"fuente": "ruta.png", "ancho": 1080, "x": 0, "y": 290, "t0": 0.0, "radio": 14}]}
Hace ANTES del zoom y de los subs, sobre `edit/av_nosubs.mp4`: copia previa `edit/av_nosubs_precards.mp4` (re-correr no apila),
overlay de cada card (corte seco, esquinas redondeadas, sombra; de t0 a t_fin) y, desde t_detras, la PERSONA (frente+alfa
del recorte, mismo largo/cuadros que el video_concat) encima de las cards. Audio copiado. Después: zoom_tramos --aplicar.
La salida tiene EXACTAMENTE los cuadros de la base (`-frames:v`, 28-10); si no da, sale rojo y av_nosubs no se toca.
Un rebuild pisa av_nosubs.mp4: volver a correrlo.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cards_escalonadas import render  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")


def frames_golpe(png, pos, W, H, fps, d, dur=0.18, s0=1.6, k=2.5, muestras=10):
    """15-10 GOLPE de la card (apertura_agresiva modo imagen): la card nace 1,6x con blur radial y aterriza en `dur` s.
    Escribe una secuencia RGBA (cuadro completo) en `d`. -> cantidad de cuadros."""
    import cv2
    import numpy as np
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from apertura_agresiva import escala, perfil_blur  # noqa: E402
    im = cv2.imdecode(np.fromfile(str(png), np.uint8), cv2.IMREAD_UNCHANGED)  # imread no abre rutas con «á»
    ih0, iw0 = im.shape[:2]
    cx, cy = pos[0] + iw0 / 2, pos[1] + ih0 / 2
    n = max(2, int(round(dur * fps)))
    d.mkdir(parents=True, exist_ok=True)
    for i in range(n):
        p = (i + 0.5) / n
        s, b = escala(p, s0, k), perfil_blur(p, 0.55, 0.05, 0.22, 0.17)
        acc = np.zeros((H, W, 3), np.float32)
        aac = np.zeros((H, W, 1), np.float32)
        for si in np.linspace(max(0.05, s - b / 2), s + b / 2, muestras):
            iw, ih = int(round(iw0 * si)), int(round(ih0 * si))
            z = cv2.resize(im, (iw, ih), interpolation=cv2.INTER_LINEAR)
            x0, y0 = int(round(cx - iw / 2)), int(round(cy - ih / 2))
            xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + iw), min(H, y0 + ih)
            if xb <= xa or yb <= ya:
                continue
            rec = z[ya - y0:yb - y0, xa - x0:xb - x0].astype(np.float32)
            a = rec[:, :, 3:4] / 255.0
            acc[ya:yb, xa:xb] += rec[:, :, :3] * a
            aac[ya:yb, xa:xb] += a
        acc /= muestras
        aac /= muestras
        col = np.where(aac > 1e-4, acc / np.maximum(aac, 1e-4), 0)
        out = np.dstack([np.clip(col, 0, 255), np.clip(aac * 255, 0, 255)]).astype(np.uint8)
        cv2.imwrite(str(d / f"g{i:04d}.png"), out)
    return n


def cuadros(video):
    """cuadros EXACTOS del video (ffprobe -count_packets, como split_aroll)."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                        "stream=nb_read_packets", "-of", "csv=p=0", str(video)], capture_output=True, text=True)
    return int(r.stdout.strip().rstrip(",") or 0)


def main():
    edit, spec = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    S = json.loads(spec.read_text(encoding="utf-8"))
    av = edit / "av_nosubs.mp4"
    pre = edit / "av_nosubs_precards.mp4"
    if not pre.exists():
        shutil.copy2(av, pre)
        print("copia previa:", pre)
    cache = spec.parent
    rs = [render(c, cache) for c in S["cards"]]
    t_det, t_fin = S["t_detras"], S["t_fin"]
    alfa, frente = edit / S["alfa"], edit / S["frente"]
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(pre), "-i", str(frente), "-i", str(alfa)]
    for r, _, _ in rs:
        cmd += ["-i", str(r)]
    # 15-10 GOLPE: card con "golpe": true (t0 > 0; en t0=0 ya entra con la apertura del fx) -> secuencia RGBA de entrada
    gol, nxt = {}, 3 + len(rs)
    for i, (c, (r, pad, H)) in enumerate(zip(S["cards"], rs)):
        if c.get("golpe") and c["t0"] > 0:
            import cv2
            cap = cv2.VideoCapture(str(pre))
            fps, VW, VH = cap.get(cv2.CAP_PROP_FPS) or 30, int(cap.get(3)), int(cap.get(4))
            cap.release()
            d = cache / f"golpe_{i}"
            n = frames_golpe(r, (c["x"] - pad, c["y"] - pad), VW, VH, fps, d)
            cmd += ["-framerate", f"{fps}", "-i", str(d / "g%04d.png")]
            gol[i] = (nxt, n / fps)
            nxt += 1
    fc = ["[1:v]setpts=PTS-STARTPTS[fr]", "[2:v]format=gray,setpts=PTS-STARTPTS[al]", "[fr][al]alphamerge[per]"]
    lab = "0:v"
    for i, (c, (r, pad, H)) in enumerate(zip(S["cards"], rs)):
        ini = c["t0"]
        if i in gol:
            k, dg = gol[i]
            fc.append(f"[{k}:v]format=rgba,setpts=PTS-STARTPTS+{c['t0']}/TB[g{i}]")
            fc.append(f"[{lab}][g{i}]overlay=0:0:eof_action=pass:enable='between(t,{c['t0']},{c['t0'] + dg:.4f})'[g{i}o]")
            # la card fija toma el relevo UN cuadro antes del final de la secuencia (sin hueco entre ambas: 1 cuadro sin card
            # = «cuadro intruso»); el último cuadro del golpe ya está a 1,0x, la fija lo cubre igual.
            lab, ini = f"g{i}o", round(c["t0"] + dg - 1.5 / fps, 4)
            print(f"card {i + 1}: GOLPE en {c['t0']} ({dg:.2f} s)")
        fc.append(f"[{lab}][{3 + i}:v]overlay={c['x'] - pad}:{c['y'] - pad}:enable='between(t,{ini},{t_fin})'[c{i}]")
        lab = f"c{i}"
        print(f"card {i + 1}: x{c['x']}-{c['x'] + c['ancho']} y{c['y']}-{c['y'] + H} t{c['t0']}-{t_fin}")
    fc.append(f"[{lab}][per]overlay=0:0:enable='between(t,{t_det},{t_fin})'[vout]")
    tmp = av.with_suffix(".tmp_cards.mp4")
    # 28-10 (H66 cuerpo): el frente/alfa del recorte (largo del video_concat) puede durar MÁS que la base y el overlay seguía hasta
    # su fin (+0,1 s en H66 → `aire_bloques` «spine NO mapea»). La salida lleva EXACTAMENTE los cuadros de la base (no -shortest,
    # que come cuadros: split_aroll.py:299).
    n_base = cuadros(pre)
    cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "0:a", "-frames:v", str(n_base), "-c:v", "libx264",
            "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", str(tmp)]
    subprocess.run(cmd, check=True)
    n_out = cuadros(tmp)
    if n_out != n_base:
        tmp.unlink(missing_ok=True)
        sys.exit(f"!! ROJO cards_detras: salieron {n_out} cuadros y la base tiene {n_base} — av_nosubs.mp4 NO se tocó")
    shutil.move(str(tmp), str(av))
    print(f"OK -> {av} · {n_out} cuadros (= base)")


if __name__ == "__main__":
    main()
