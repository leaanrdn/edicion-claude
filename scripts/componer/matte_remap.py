"""matte_remap.py — re-ubica un MATTE ya hecho (MatAnyone) sobre un video_concat NUEVO más corto, sin rehacer el matte.

Cuando una corrección saca tramos de la voz (build nuevo, video_concat más corto) el matte del video entero sigue
valiendo cuadro a cuadro: cada cuadro nuevo ES un cuadro viejo. Esto alinea por PIXELES (monótono; prefiere el
cuadro siguiente, así los tramos conservados salen como rangos continuos) y recompone cada capa del matte con los
mismos cuadros (ffmpeg trim+concat, crf 10).

    python scripts/componer/matte_remap.py <vc_viejo.mp4> <vc_nuevo.mp4> <salida_dir> <capa1.mp4> [<capa2.mp4> ...]

Cada capa (frente, alfa_fix, alfa_esquina…, del MISMO largo que vc_viejo) sale en <salida_dir>/<mismo nombre>.
Imprime el mapa (rangos viejo→nuevo, MSE máximo) y verifica que cada capa nueva tenga los cuadros de vc_nuevo.
"""
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np


def leer(p):
    cap = cv2.VideoCapture(str(p))
    fr = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        fr.append(cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (108, 192), interpolation=cv2.INTER_AREA).astype(np.float32))
    return fr


def main():
    vo, vn, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    args = sys.argv[4:]
    mapa_txt = None
    if "--mapa" in args:   # mapa EXPLÍCITO «i0-i1:j0,…» (cuadros viejos i0..i1 → nuevos j0..; un cuadro repetido = varios rangos de 1)
        k = args.index("--mapa"); mapa_txt = args[k + 1]; del args[k:k + 2]
    capas = [Path(c) for c in args]
    O, N = leer(vo), leer(vn)
    print(f"viejo {len(O)} cuadros · nuevo {len(N)}")
    mapa, prev, peor = [], -1, 0.0
    if mapa_txt:
        tr = {}
        for p in mapa_txt.split(","):
            a, j0 = p.split(":"); i0, i1 = (int(x) for x in a.split("-"))
            for q in range(i1 - i0 + 1):
                tr[int(j0) + q] = i0 + q
        mapa = [tr[j] for j in range(len(N))]   # KeyError = el mapa no cubre un cuadro nuevo
        peor = max(float(np.mean((O[mapa[j]] - N[j]) ** 2)) for j in range(len(N)) if j in tr)
        N_iter = []
    else:
        N_iter = list(enumerate(N))
    for j, fn in N_iter:
        cand = list(range(max(prev, 0), min(len(O), max(prev, 0) + 45)))
        if not cand:
            cand = [len(O) - 1]
        d = {i: float(np.mean((O[i] - fn) ** 2)) for i in cand}
        mn = min(d.values())
        seq = prev + 1
        if seq in d and d[seq] <= mn + 0.6:
            i = seq
        else:
            # el más temprano entre los casi-mínimos (no saltar de más)
            i = min(k for k, v in d.items() if v <= mn + 0.6)
            if i < prev:
                i = prev
        mapa.append(i)
        peor = max(peor, d[i])
        prev = i
    rangos, a = [], 0
    for j in range(1, len(mapa) + 1):
        if j == len(mapa) or mapa[j] != mapa[j - 1] + 1:
            rangos.append((mapa[a], mapa[j - 1], a, j - 1))
            a = j
    print(f"MSE máx {peor:.2f} · {len(rangos)} rangos (viejo_i0-i1 → nuevo_j0-j1):")
    for r in rangos:
        print(f"  {r[0]}-{r[1]} → {r[2]}-{r[3]}  ({r[0]/30:.3f}-{(r[1]+1)/30:.3f} s → {r[2]/30:.3f}-{(r[3]+1)/30:.3f} s)")
    out.mkdir(parents=True, exist_ok=True)
    for c in capas:
        partes = "".join(f"[0:v]trim=start_frame={r[0]}:end_frame={r[1]+1},setpts=PTS-STARTPTS[s{k}];" for k, r in enumerate(rangos))
        cat = "".join(f"[s{k}]" for k in range(len(rangos))) + f"concat=n={len(rangos)}:v=1:a=0[v]"
        fcs = out / (c.stem + "_fc.txt")
        fcs.write_text(partes + cat, encoding="utf-8")
        dst = out / c.name
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(c), "-filter_complex_script", str(fcs), "-map", "[v]", "-r", "30",
                        "-c:v", "libx264", "-crf", "10", "-preset", "fast", "-pix_fmt", "yuv420p", str(dst)], check=True)
        fcs.unlink()
        n = int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                                "stream=nb_read_frames", "-of", "csv=p=0", str(dst)], capture_output=True, text=True).stdout.strip() or 0)
        print(f"{dst.name}: {n} cuadros (esperado {len(N)}) {'OK' if n == len(N) else '!! DISTINTO'}")


if __name__ == "__main__":
    main()
