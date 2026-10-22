"""comparar_capas_objeto.py — «RVM con capas» (RVM ∪ capa objeto SAM 2.1 + binary_fill_holes) contra el recorte actual.

Leandro 09-10, PARTE 2 opción C del plan `analisis/_comparar-rvm/_PLAN-RVM-RAPIDO-Y-CAPAS.md`. Sobre UN tramo del crudo:
  1. corta `tramo.mp4` (sin audio, crf 14);
  2. REFERENCIA = `matte_matanyone.py` tal cual (subproceso, con su gate) → `tramo_alfa.mp4` (se puede reusar con
     --reusar-actual);
  3. CAPAS (subproceso interno, para medir VRAM/RAM pico): placa+control de `analizar`, RVM solo, `seguir_objeto`
     (SAM 2.1 tiny), unión + `binary_fill_holes`.
Mide, SIN mirar cuadros (todo en números): objeto en mano cubierto % (criterio del `control_final`: ≥ 75 % en cada
muestra), fondo colado % (medio/máx. del control y contra la referencia), huecos dentro del recorte (el ANILLO del
frasco) antes y después del relleno, IoU contra la referencia, ms/cuadro, VRAM y RAM pico. Última línea `OK: …` / `!! …`.

    .venv-matanyone/env/Scripts/python scripts/verificar/comparar_capas_objeto.py <crudo> [--desde-s 8.5] [--dur 6]
        [--out DIR] [--reusar-actual] [--cpu] [--sin-redetectar]
Sale en DIR (default `analisis/_comparar-rvm/capas-<crudo>`): tramo.mp4, tramo_alfa.mp4 (actual), capas_*.npy/json,
tramo_capas_alfa.mp4 (RVM ∪ SAM relleno) y `_CAPAS-RESULTADO.md`. Los tiempos con la GPU compartida (llama-server /
otro MatAnyone) son orientativos: se re-miden solos.
"""
import argparse
import json
import pickle
import subprocess
import sys
import threading
import time
from pathlib import Path

if "--cpu" in sys.argv:  # antes de importar torch
    import os
    os.environ["CUDA_VISIBLE_DEVICES"] = "-1"

import numpy as np

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(RAIZ / "scripts" / "componer"))
PY = RAIZ / ".venv-matanyone" / "env" / "Scripts" / "python.exe"

import comparar_rvm_matanyone as crm  # noqa: E402  (probe, PicoGPU, pico_ram, leer_alfas, rvm_solo, borde)

COLADO_MAX = 2.0     # % del cuadro: mancha de fondo colado (mismo tope que `FONDO_COLADO_MAX` de matte_matanyone)
HUECO_MAX = 0.10     # % del cuadro: huecos que quedan tras el relleno (promedio)
CUBIERTO_MIN = 0.75  # `OBJ_MIN_CUBIERTO`


def interno(a):
    """Corre RVM + capa objeto sobre `tramo.mp4` y guarda lo medido (se llama como subproceso)."""
    import torch
    import matte_matanyone as mm
    import capa_objeto as co
    out = Path(a.out)
    tramo = out / "tramo.mp4"
    W, H, fps = mm.probe(tramo)
    pw, ph = co.dims(W, H, 720)
    t = time.perf_counter()
    m0, fondo, _, control = mm.analizar(tramo, 0, pw, ph, False)
    t_analisis = time.perf_counter() - t
    rvm, al_r = crm.rvm_solo(tramo, pw, ph, W, H, fps, out / "tramo_rvm_alfa.mp4")
    t = time.perf_counter()
    co.predictor("cuda" if torch.cuda.is_available() else "cpu")
    t_carga = time.perf_counter() - t
    # objeto del 1er cuadro = lo de la máscara de arranque que NO es persona de RVM
    obj0 = (m0 > 0) & ~(al_r[0] > 127)
    from scipy import ndimage
    obj0 = ndimage.binary_opening(obj0, iterations=2)
    if torch.cuda.is_available():
        torch.cuda.reset_peak_memory_stats()
    t = time.perf_counter()
    obj = co.seguir_objeto(tramo, 0, None, obj0 if obj0.any() else None, 720, fondo, not a.sin_redetectar)
    t_sam = time.perf_counter() - t
    n = min(len(obj), len(al_r))
    np.save(out / "capas_rvm.npy", al_r[:n])
    np.save(out / "capas_obj.npy", obj[:n])
    pickle.dump(control, open(out / "capas_control.pkl", "wb"))
    json.dump({"stats": co.STATS, "pw": pw, "ph": ph, "n": n, "analisis_s": t_analisis, "rvm_s": rvm["total_s"],
               "rvm_modelo_s": rvm["modelo_s"], "sam_s": t_sam, "sam_carga_s": t_carga,
               "sam_vram_torch_mb": round(torch.cuda.max_memory_allocated() / 2**20) if torch.cuda.is_available() else 0,
               "obj0_pct": float(100 * obj0.mean())}, open(out / "capas_tiempos.json", "w"))
    print(f"OK interno: {n} cuadros, SAM {t_sam:.1f} s", flush=True)


def huecos(b):
    """% del cuadro que son huecos encerrados dentro del recorte binario (por cuadro)."""
    from scipy import ndimage
    return np.array([(ndimage.binary_fill_holes(x) & ~x).mean() * 100 for x in b])


def medidas(al, control, ref=None, pw=0, ph=0, zona_obj=None):
    """Objeto cubierto / fondo colado sobre las muestras del control (misma regla que `control_final`) y huecos."""
    from scipy import ndimage
    b = al > 127
    cub, colado = [], []
    for cuadro, obj_p, h_p in control:
        if cuadro >= len(b):
            continue
        obj = np.unpackbits(obj_p)[:pw * ph].reshape(ph, pw).astype(bool)
        h = np.unpackbits(h_p)[:pw * ph].reshape(ph, pw).astype(bool)
        if obj.sum() > 300:
            cub.append((cuadro, (b[cuadro] & obj).sum() / obj.sum()))
        z = ndimage.binary_opening(b[cuadro] & ~ndimage.binary_dilation(h | obj, iterations=4), iterations=3)
        lab, k = ndimage.label(z)
        colado.append(np.bincount(lab.ravel())[1:].max() / z.size * 100 if k else 0.0)
    d = {"cub": cub, "colado": colado, "hueco": huecos(b), "anillo": []}
    if zona_obj is not None:  # ANILLO = huecos encerrados a ≤12 px del objeto de SAM (cuadros donde hay objeto)
        for i in np.nonzero(zona_obj.reshape(len(zona_obj), -1).any(1))[0]:
            if i < len(b):
                z = ndimage.binary_dilation(zona_obj[i], iterations=12)
                d["anillo"].append((ndimage.binary_fill_holes(b[i]) & ~b[i] & z).mean() * 100)
    if ref is not None:
        r = ref > 127
        inter, union = (b & r).sum((1, 2)), (b | r).sum((1, 2))
        d["iou"] = inter / np.maximum(union, 1)
        d["sobra"] = (b & ~r).mean((1, 2)) * 100
    return d


def fila(nombre, d):
    c = [v for _, v in d["cub"]]
    cub = f"{100 * np.mean(c):.0f} % / {100 * np.min(c):.0f} % (n={len(c)})" if c else "s/d"
    an = f"{np.mean(d['anillo']):.3f} % / {np.max(d['anillo']):.3f} % (n={len(d['anillo'])})" if d["anillo"] else "s/d"
    return nombre, cub, f"{np.mean(d['colado']):.2f} % / {np.max(d['colado']):.2f} %", \
        f"{d['hueco'].mean():.3f} % / {d['hueco'].max():.3f} %", an


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("crudo")
    ap.add_argument("--desde-s", type=float, default=8.5)
    ap.add_argument("--dur", type=float, default=6)
    ap.add_argument("--out")
    ap.add_argument("--reusar-actual", action="store_true")
    ap.add_argument("--cpu", action="store_true")
    ap.add_argument("--sin-redetectar", action="store_true")
    ap.add_argument("--interno", action="store_true")
    a = ap.parse_args()
    crudo = Path(a.crudo)
    a.out = a.out or str(RAIZ / "analisis" / "_comparar-rvm" / f"capas-{crudo.stem}")
    if a.interno:
        return interno(a)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    tramo = out / "tramo.mp4"
    if not tramo.exists() or not a.reusar_actual:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a.desde_s), "-i", str(crudo), "-t", str(a.dur), "-an",
                        "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", str(tramo)], check=True)
    W, H, fps = crm.probe(tramo)
    s = 720 / min(W, H)
    pw, ph = int(W * s) // 2 * 2, int(H * s) // 2 * 2
    print(f"tramo {W}x{H} @ {fps} → {pw}x{ph}", flush=True)

    # 1) recorte ACTUAL (referencia)
    actual = {}
    if a.reusar_actual and (out / "tramo_alfa.mp4").exists() and (out / "_actual.json").exists():
        actual = json.load(open(out / "_actual.json"))
    else:
        g = crm.PicoGPU()
        t0 = time.perf_counter()
        p = subprocess.Popen([str(PY), str(RAIZ / "scripts" / "componer" / "matte_matanyone.py"), str(tramo),
                              "--sin-verde", "--out", str(out)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             text=True, encoding="utf-8", errors="replace")
        ram = {}
        th = threading.Thread(target=lambda: ram.setdefault("mb", crm.pico_ram(p)), daemon=True)
        th.start()
        log = p.communicate()[0]
        th.join()
        actual = {"total_s": time.perf_counter() - t0, "vram_mb": g.fin(), "ram_mb": ram.get("mb"),
                  "ultima": [l for l in log.strip().splitlines() if l.strip()][-1] if log.strip() else "(sin salida)"}
        (out / "_log_matanyone.txt").write_text(log, encoding="utf-8")
        json.dump(actual, open(out / "_actual.json", "w"))
    print(f"actual: {actual['total_s']:.1f} s · {actual['ultima']}", flush=True)

    # 2) capas (subproceso: VRAM y RAM pico reales)
    g = crm.PicoGPU()
    t0 = time.perf_counter()
    cmd = [str(PY), str(Path(__file__).resolve()), str(crudo), "--interno", "--out", str(out)]
    cmd += ["--cpu"] if a.cpu else []
    cmd += ["--sin-redetectar"] if a.sin_redetectar else []
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                         errors="replace")
    ram = {}
    th = threading.Thread(target=lambda: ram.setdefault("mb", crm.pico_ram(p)), daemon=True)
    th.start()
    log = p.communicate()[0]
    th.join()
    capas_total, vram = time.perf_counter() - t0, g.fin()
    (out / "_log_capas.txt").write_text(log, encoding="utf-8")
    if p.returncode != 0:
        print(log[-1500:])
        print("!! la corrida de capas falló (ver _log_capas.txt)")
        return 1
    ti = json.load(open(out / "capas_tiempos.json"))
    n = ti["n"]

    # 3) unión + relleno, y medidas
    from scipy import ndimage
    import capa_objeto as co
    al_r, obj = np.load(out / "capas_rvm.npy"), np.load(out / "capas_obj.npy")
    control = pickle.load(open(out / "capas_control.pkl", "rb"))
    ref = crm.leer_alfas(out / "tramo_alfa.mp4", pw, ph)[:n]
    union = np.maximum(al_r, obj)
    pre = union > 127
    post = np.stack([ndimage.binary_fill_holes(x) for x in pre])
    total = np.where(post & ~pre, 255, union).astype(np.uint8)   # fill_holes a secas (el plan literal)
    capas = co.unir_capas(al_r, obj)                              # sólo huecos junto al objeto / chicos
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{pw}x{ph}",
                            "-r", fps, "-i", "-", "-vf", f"scale={W}:{H}:flags=bicubic", "-c:v", "libx264", "-crf", "14",
                            "-pix_fmt", "yuv420p", str(out / "tramo_capas_alfa.mp4")], stdin=subprocess.PIPE)
    enc.communicate(capas.tobytes())
    zo = obj > 127
    ms = {"actual": medidas(ref, control, None, pw, ph, zo), "rvm": medidas(al_r, control, ref, pw, ph, zo),
          "union": medidas(union, control, ref, pw, ph, zo), "total": medidas(total, control, ref, pw, ph, zo),
          "capas": medidas(capas, control, ref, pw, ph, zo)}
    cubre = [v for _, v in ms["capas"]["cub"]]
    cub_rvm = [v for _, v in ms["rvm"]["cub"]]

    filas = [fila("recorte ACTUAL (MatAnyone 2 + gate)", ms["actual"]), fila("RVM solo", ms["rvm"]),
             fila("RVM ∪ SAM (sin relleno)", ms["union"]), fila("RVM ∪ SAM + fill_holes a secas", ms["total"]),
             fila("RVM ∪ SAM + relleno junto al objeto (`unir_capas`)", ms["capas"])]
    md = [f"# RVM con capas (opción C: SAM 2.1 tiny) — {crudo.name} {a.desde_s:g}-{a.desde_s + a.dur:g} s", "",
          f"Tramo {W}x{H} @ {fps}, {n} cuadros, procesado a {pw}x{ph}. **GPU COMPARTIDA** al medir (tiempos orientativos).",
          f"Objeto en el 1er cuadro: {ti['obj0_pct']:.2f} % del cuadro (0 = entra después).", "",
          "| recorte | objeto cubierto (medio / peor) | fondo colado (medio / máx., % cuadro) | huecos internos, todo el cuadro (medio / máx.) | ANILLO: huecos a ≤12 px del objeto de SAM |",
          "|---|---|---|---|---|"]
    md += [f"| {f[0]} | {f[1]} | {f[2]} | {f[3]} | {f[4]} |" for f in filas]
    for nom, k in (("RVM solo", "rvm"), ("fill_holes a secas", "total"), ("unir_capas", "capas")):
        d = ms[k]
        md.append("")
        md.append(f"- {nom} vs actual: IoU {100 * d['iou'].mean():.1f} % medio / {100 * d['iou'].min():.1f} % peor · "
                  f"sobra {d['sobra'].mean():.2f} % medio / {d['sobra'].max():.2f} % máx. del cuadro")
    md += ["", "| costo | actual | RVM ∪ SAM |", "|---|---|---|",
           f"| tiempo total | {actual['total_s']:.1f} s ({actual['total_s'] / n * 1000:.0f} ms/cuadro) | "
           f"{capas_total:.1f} s proceso entero ({capas_total / n * 1000:.0f} ms/cuadro) |",
           f"| desglose capas | — | análisis(placa+control) {ti['analisis_s']:.1f} s · RVM {ti['rvm_s']:.1f} s · "
           f"SAM (carga {ti['sam_carga_s']:.1f} s aparte) {ti['sam_s']:.1f} s = {ti['sam_s'] / n * 1000:.0f} ms/cuadro |",
           f"| SAM por dentro | — | detectar (RVM+isnet cada 6) {ti['stats'].get('detectar_s', 0):.1f} s · propagar "
           f"{ti['stats'].get('propagar_s', 0):.1f} s ({ti['stats'].get('cuadros_propagados', 0)} cuadros propagados, "
           f"{ti['stats'].get('propagar_s', 0) / max(ti['stats'].get('cuadros_propagados', 1), 1) * 1000:.0f} ms c/u) · "
           f"{ti['stats'].get('prompts', 0)} objeto(s) sumado(s) |",
           f"| VRAM pico (nvidia-smi) | {actual['vram_mb']} MB | {vram} MB (torch SAM {ti['sam_vram_torch_mb']} MB) |",
           f"| RAM pico | {actual['ram_mb']} MB | {ram.get('mb')} MB |"]
    (out / "_CAPAS-RESULTADO.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))

    mal = []
    if cubre and min(cubre) < CUBIERTO_MIN:
        mal.append(f"objeto cubierto {100 * min(cubre):.0f} % < {100 * CUBIERTO_MIN:.0f} % en el peor cuadro")
    # el fondo colado se mide contra isnet/RVM (ruidoso): no puede ser peor que el recorte ACTUAL (+0,5 pt) ni pasar el tope
    tope = max(COLADO_MAX, max(ms["actual"]["colado"]) + 0.5)
    if max(ms["capas"]["colado"]) > tope:
        mal.append(f"fondo colado {max(ms['capas']['colado']):.1f} % > {tope:.1f} % (actual {max(ms['actual']['colado']):.1f} %)")
    if ms["capas"]["anillo"] and np.max(ms["capas"]["anillo"]) > HUECO_MAX:
        mal.append(f"anillo junto al objeto {np.max(ms['capas']['anillo']):.2f} % > {HUECO_MAX} % tras el relleno")
    if not cubre:
        mal.append("el control no encontró objeto en mano en las muestras: este tramo NO prueba la capa objeto")
    if mal:
        print("!! " + "; ".join(mal))
        return 1
    print(f"OK: RVM ∪ SAM cubre el objeto (peor {100 * min(cubre):.0f} % vs RVM solo "
          f"{100 * min(cub_rvm):.0f} % y actual {100 * min(v for _, v in ms['actual']['cub']):.0f} %), colado máx. "
          f"{max(ms['capas']['colado']):.2f} % (actual {max(ms['actual']['colado']):.2f} %), anillo "
          f"{(np.max(ms['capas']['anillo']) if ms['capas']['anillo'] else 0):.3f} %, "
          f"{ti['sam_s'] / n * 1000:.0f} ms/cuadro de SAM")
    return 0


if __name__ == "__main__":
    sys.exit(main())
