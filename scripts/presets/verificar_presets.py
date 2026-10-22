"""verificar_presets.py — mide EN NÚMEROS las muestras de muestra_presets.py con el MISMO método con que
se midió la referencia (analisis/REF-videomm-PLANO-A-PLANO.md, «Método»): cuadros crudos a 720x1280,
diferencia contra el cuadro SIN texto (acá: el av_nosubs recortado, mismo cuadro exacto) max|ΔRGB|>40,
máscara de color (blanco: min(RGB)>200 y max−min<45; dorado: HSV tono 28-48°, s>0,55, v>0,6), caja
por elemento (ensanchada 5 px arriba y 30 abajo por la subida).

Por elemento: aparece (1er cuadro ≥50 % de sus píxeles) − inicio de su palabra = Δ; % de píxeles en el
1er cuadro visible; ms hasta ≥90 %; px que sube (techo de la caja en el 1er cuadro ≥30 % vs. final);
caja final y alto; en la palabra fantasma, cuándo pasa a blanco pleno.
Uso: python scripts/presets/verificar_presets.py [preset …]  → tabla markdown por stdout.
"""
import json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
import cv2

TRABAJO = Path(tempfile.gettempdir()) / "muestra_presets"
W, H = 720, 1280


def frames(path):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"scale={W}:{H}:flags=area",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.wait()


def fps(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                        "-of", "csv=p=0", str(path)], capture_output=True, text=True).stdout.strip()
    a, b = r.split("/"); return float(a) / float(b)


def mascara(fr, ref, dorado):
    """`dorado`: False = blanco · True/"dorado" = tono 28-48° · "amarillo" (29-09, el del karaoke) = tono 50-70°."""
    d = np.abs(fr.astype(np.int16) - ref.astype(np.int16)).max(axis=2) > 40
    if dorado:
        hsv = cv2.cvtColor(fr, cv2.COLOR_RGB2HSV_FULL).astype(np.float32)
        h = hsv[..., 0] * 360 / 256; s = hsv[..., 1] / 255; v = hsv[..., 2] / 255
        lo, hi = (50, 70) if dorado == "amarillo" else (28, 48)
        c = (h >= lo) & (h <= hi) & (s > 0.55) & (v > 0.6)
    else:
        mn = fr.min(axis=2); mx = fr.max(axis=2)
        c = (mn > 200) & ((mx.astype(np.int16) - mn) < 45)
    return d & c


def _solapa(a, b):
    return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])


def medir(nombre):
    ed = TRABAJO / nombre / "edit"
    meta = json.load(open(ed / "meta.json", encoding="utf-8"))
    els = meta["elementos"]; f = fps(ed / "final.mp4")
    nucleo = []; cajas = []
    for e in els:
        x0, y0, x1, y1 = [v / 1.5 for v in e["caja1080"]]; cap = y1 - y0
        nucleo.append((int(x0), int(y0), int(x1), int(y1)))
        abajo = (e["anim"].get("sube", 0) if e["anim"].get("mov_ms") else 0) + 0.3 * cap + 3   # subida + descendentes
        cajas.append((max(0, int(x0 - 10)), max(0, int(y0 - 0.3 * cap)), min(W, int(x1 + 10)), min(H, int(y1 + abajo))))
    # ventana de cada elemento: desde que se va el que ocupaba su lugar (reemplazo) hasta su salida
    ini = []
    for i, e in enumerate(els):
        prev = [o["t1"] for j, o in enumerate(els) if j != i and o["t1"] <= e["t0"] + 0.02 and _solapa(cajas[i], cajas[j])]
        ini.append(max([e["t0"] - 0.3] + prev))
    reg = [[] for _ in els]   # por cuadro: (t, n_px, y_top(filas densas), y1, x0, x1, suma|ΔRGB|)
    for k, (fr, rf) in enumerate(zip(frames(ed / "final.mp4"), frames(ed / "av_nosubs.mp4"))):
        t = k / f
        for i, e in enumerate(els):
            if not (ini[i] <= t < e["t1"] - 0.01): continue
            X0, Y0, X1, Y1 = cajas[i]
            m = mascara(fr[Y0:Y1, X0:X1], rf[Y0:Y1, X0:X1], {"&H249CE0&": "dorado", "&H00FFFF&": "amarillo"}.get(e["color"], False))
            d = np.abs(fr[Y0:Y1, X0:X1].astype(np.int16) - rf[Y0:Y1, X0:X1].astype(np.int16)).sum(axis=2).astype(np.float64)
            for j, o in enumerate(els):   # los OTROS elementos visibles en este cuadro no cuentan
                if j == i or not (o["t0"] <= t < o["t1"]): continue
                a = nucleo[j]; ya, yb = max(0, a[1] - 4 - Y0), max(0, a[3] + 4 - Y0); xa, xb = max(0, a[0] - 6 - X0), max(0, a[2] + 6 - X0)
                m[ya:yb, xa:xb] = False; d[ya:yb, xa:xb] = 0
            ys, xs = np.nonzero(m)
            if len(ys):
                # GRANDE: filas densas (sin tildes: la mayúscula) · chico: caja entera, como se midió la referencia
                rows = np.bincount(ys, minlength=m.shape[0]); dens = np.nonzero(rows >= 0.25 * rows.max())[0]
                top = (dens.min() if e["fuente"] != "montserrat" else ys.min()) + Y0
                reg[i].append((t, len(ys), top, dens.max() + Y0, xs.min() + X0, xs.max() + X0, d.sum()))
            else:
                reg[i].append((t, 0, -1, -1, -1, -1, d.sum()))
    filas = []
    for e, r in zip(els, reg):
        est = [x for x in r if e["t0"] + 0.45 <= x[0] and x[1] > 0]
        if not est: est = [x for x in r if x[0] >= (e["t0"] + e["t1"]) / 2 and x[1] > 0]
        if not est:
            filas.append({"texto": e["texto"], "rol": e["rol"], "error": "sin píxeles"}); continue
        N = float(np.percentile([x[1] for x in est], 90)); D = float(np.median([x[6] for x in est]))
        y0f = int(np.median([x[2] for x in est])); y1f = int(np.median([x[3] for x in est]))
        x0f = int(np.median([x[4] for x in est])); x1f = int(np.median([x[5] for x in est]))
        vis = next((x for x in r if x[1] >= 0.02 * N), None)
        med = next((x for x in r if x[1] >= 0.5 * N), None)
        diez = next((x for x in r if x[1] >= 0.10 * N), None)
        # opacidad efectiva = Σ|ΔRGB| del cuadro / Σ del renglón quieto (texto y halo escalan con el alfa)
        # piso de ruido (la recompresión del quemado): lo que había en la caja ANTES de que entre
        pre = [x[6] for x in r if x[0] < e["t0"] - 0.02]
        S0 = float(np.median(pre)) if pre else 0.0
        ops = [(x[0], (x[6] - S0) / (D - S0) if D > S0 else 0) for x in r]
        o_vis = next(((t, o) for t, o in ops if o >= 0.10), None)
        o_90 = next(((t, o) for t, o in ops if o >= 0.9), None)
        fila = {"texto": e["texto"], "rol": e["rol"], "ancla": e["ancla"],
                "delta_plan": round(e["t0"] - e["ancla"], 3) if e["ancla"] is not None else None,
                "delta_medido": round(med[0] - e["ancla"], 3) if (med and e["ancla"] is not None) else None,
                "pct_1er": round(100 * vis[1] / N) if vis else None,
                "op_1er": round(100 * o_vis[1]) if o_vis else None,
                "ms_a_90": round(1000 * (o_90[0] - o_vis[0])) if (o_vis and o_90) else None,
                "sube_720": (diez[2] - y0f) if (diez and e["anim"].get("mov_ms") and e["anim"].get("sube")) else 0,
                "ancho_1er_pct": round(100 * (diez[5] - diez[4]) / max(1, x1f - x0f)) if diez else None,
                "caja720": [x0f, y0f, x1f, y1f], "alto720": y1f - y0f,
                "caja_plan720": [round(v / 1.5) for v in e["caja1080"]],
                "anim": e["anim"]}
        if e["rol"] == "fantasma" and e["luego"]:
            fila["a_blanco_plan"] = round(e["luego"][0][0] - e["ancla"], 3)
            fila["a_blanco_medido"] = round(med[0] - e["ancla"], 3) if med else None
        filas.append(fila)
    return meta, filas


def main():
    nombres = sys.argv[1:] or sorted(p.name for p in TRABAJO.iterdir() if (p / "edit" / "meta.json").exists())
    todo = {}
    for n in nombres:
        meta, filas = medir(n); todo[n] = filas
        print(f"\n### {n}\n")
        print("| texto | rol | Δ entra (s) plan → medido | 1er cuadro: % px · opacidad plan → medida | ms a 90 % opac. plan → medido | sube px@720 plan → medido | ancho 1er cuadro (pop) plan → medido | caja medida @720 | alto mayúsc. plan → medido |")
        print("|---|---|---|---|---|---|---|---|---|")
        for fl in filas:
            if "error" in fl: print(f"| {fl['texto']} | {fl['rol']} | {fl['error']} ||||||"); continue
            a = fl["anim"]; cp = fl["caja_plan720"]; c = fl["caja720"]
            extra = (f" · a blanco (ref +0,11) plan {fl['a_blanco_plan']:+.2f} → medido {fl['a_blanco_medido']:+.2f}"
                     if "a_blanco_plan" in fl and fl["a_blanco_medido"] is not None else "")
            dm = f"{fl['delta_medido']:+.2f}" if fl["delta_medido"] is not None else "—"
            op0 = a.get("op0", 1) if a.get("fade_ms") else 1
            pop = f"{round(100 * a.get('pop_de', 1))} → {fl['ancho_1er_pct']}" if a.get("pop_ms") else "—"
            print(f"| {fl['texto']} | {fl['rol']} | {fl['delta_plan']:+.2f} → {dm}{extra} | {fl['pct_1er']} % · {round(100 * op0)} → {fl['op_1er']} "
                  f"| {a.get('fade_ms', 0)} → {fl['ms_a_90']} | {a.get('sube', 0) if a.get('mov_ms') else 0} → {fl['sube_720']} | {pop} "
                  f"| x{c[0]}-{c[2]} · y{c[1]}-{c[3]} | {cp[3] - cp[1]} → {fl['alto720']} |")
    json.dump(todo, open(TRABAJO / "verificacion.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=int)
    print(f"\n(json: {TRABAJO / 'verificacion.json'})")


if __name__ == "__main__":
    main()
