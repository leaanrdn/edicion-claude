# -*- coding: utf-8 -*-
"""Estadistica de TODAS las transiciones palabra-a-palabra (misma linea, sin hueco) usando el
metodo de diferencia frame-a-frame (igual criterio que el measure_box.py ad hoc ya documentado
en subs.py/TOOLING.md): para cada palabra que arranca, busca el pico de diff cerca de su inicio
(pop de la caja/borde) y sigue el area/ancho/alto varios frames despues para medir cuanto tarda
en asentarse y cuanto crece.

    python kbold_transitions_stats.py <video.mp4> <words.json> --roi x0 x1 y0 y1 [--thr 25]
"""
import sys, json, cv2, numpy as np

def get_gray(cap, frame_idx, roi):
    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
    ok, frame = cap.read()
    if not ok:
        return None
    rx0,rx1,ry0,ry1 = roi
    return cv2.cvtColor(frame[ry0:ry1, rx0:rx1], cv2.COLOR_BGR2GRAY).astype(np.int16)

def diff_bbox(g0, g1, thr):
    d = np.abs(g1 - g0)
    mask = d > thr
    n = int(mask.sum())
    if n < 20:
        return n, None
    ys, xs = np.where(mask)
    return n, (int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max()))

def main():
    path, words_path = sys.argv[1], sys.argv[2]
    i = sys.argv.index("--roi")
    roi = tuple(map(int, sys.argv[i+1:i+5]))
    thr = int(sys.argv[sys.argv.index("--thr")+1]) if "--thr" in sys.argv else 25

    with open(words_path, encoding="utf-8") as f:
        words = json.load(f)["words"]
    cap = cv2.VideoCapture(path)
    fps = cap.get(cv2.CAP_PROP_FPS)

    results = []
    for i, w in enumerate(words):
        if i == 0:
            continue
        prev = words[i-1]
        gap = w["start"] - prev["end"]
        if gap > 0.30 or gap < -0.05:
            continue  # solo transiciones DENTRO de una misma tanda continua (sin corte de linea)
        fs = int(round(w["start"]*fps))
        # cachear frames en ventana [fs-4, fs+9]
        frames = {}
        for f in range(fs-4, fs+10):
            g = get_gray(cap, f, roi)
            if g is not None:
                frames[f] = g
        diffs = []
        for f in range(fs-3, fs+9):
            if f in frames and (f-1) in frames:
                n, bb = diff_bbox(frames[f-1], frames[f], thr)
                diffs.append((f, n, bb))
        if not diffs:
            continue
        # pico cerca del inicio de palabra: buscamos el area maxima en ventana [fs-2, fs+3]
        cand = [d for d in diffs if fs-2 <= d[0] <= fs+3 and d[2] is not None]
        if not cand:
            continue
        peak = max(cand, key=lambda d: d[1])
        fpeak, npeak, bbpeak = peak
        if npeak < 300:
            continue  # transicion sin señal clara (palabra muy corta / sin cambio de caja)
        w_peak = bbpeak[1]-bbpeak[0]; h_peak = bbpeak[3]-bbpeak[2]
        cx_peak = (bbpeak[0]+bbpeak[1])/2
        # frame "asentado": 4-6 frames despues del pico, tomamos el primero con area chica (<15% del pico)
        settle = None
        for f, n, bb in diffs:
            if f > fpeak+1 and bb is not None and n < 0.20*npeak:
                settle = (f, n, bb); break
        results.append({
            "word": w["text"], "idx": i, "fs": fs, "t_start": w["start"], "fpeak": fpeak,
            "onset_ms": (fpeak - fs) / fps * 1000, "area_peak": npeak,
            "w_peak": w_peak, "h_peak": h_peak, "cx_peak": cx_peak,
            "bb_peak": bbpeak, "settle": settle,
        })

    cap.release()
    print(f"# transiciones detectadas con señal clara: {len(results)}")
    print("word\tfs\tonset_ms\tarea_pk\tw_pk\th_pk\tcx_pk\tbb_pk\tsettle_frame(+n)\tw_settle\tcx_settle")
    for r in results:
        s = r["settle"]
        if s:
            fset, nset, bbset = s
            wset = bbset[1]-bbset[0]; cxset=(bbset[0]+bbset[1])/2
            extra = f"{fset-r['fpeak']:+d}f\t{wset}\t{cxset:.1f}"
        else:
            extra = "-\t-\t-"
        print(f"{r['word']}\t{r['fs']}\t{r['onset_ms']:+.0f}\t{r['area_peak']}\t{r['w_peak']}\t{r['h_peak']}\t"
              f"{r['cx_peak']:.1f}\t{r['bb_peak']}\t{extra}")

    if results:
        import statistics as st
        onsets = [r["onset_ms"] for r in results]
        heights = [r["h_peak"] for r in results]
        widths = [r["w_peak"] for r in results]
        print(f"\n# n={len(results)}")
        print(f"# onset_ms (pico de cambio - inicio whisper de la palabra): media={sum(onsets)/len(onsets):.1f} "
              f"mediana={st.median(onsets):.1f} min={min(onsets):.0f} max={max(onsets):.0f}")
        print(f"# height del pico (px), n={len(heights)}: media={sum(heights)/len(heights):.1f} min={min(heights)} max={max(heights)} mediana={st.median(heights)}")
        print(f"# width del pico (px), n={len(widths)}: media={sum(widths)/len(widths):.1f} min={min(widths)} max={max(widths)} mediana={st.median(widths)}")
        settled = [r for r in results if r["settle"]]
        if settled:
            durs = [(r["settle"][0]-r["fpeak"])/fps*1000 for r in settled]
            print(f"# duracion hasta asentar (ms desde el pico), n={len(durs)}: media={sum(durs)/len(durs):.1f} min={min(durs):.0f} max={max(durs):.0f}")

if __name__ == "__main__":
    main()
