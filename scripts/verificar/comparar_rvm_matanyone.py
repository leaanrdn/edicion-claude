"""comparar_rvm_matanyone.py — mide RVM SOLO contra nuestro recorte (`matte_matanyone.py`) sobre el mismo tramo.

Leandro 09-10: «compara RVM con nuestro sistema… mide un clip crudo de FOUNDER 6 segundos».
Corta el tramo, corre los dos motores a la MISMA resolución (lado corto 720) y compara las alfas EN NÚMEROS
(sin mirar cuadros): tiempo, VRAM, RAM, coincidencia, borde y temblor.

    .venv-matanyone/env/Scripts/python scripts/verificar/comparar_rvm_matanyone.py <crudo> [--desde 10] [--dur 6] [--out DIR]

Sale en DIR: `tramo.mp4`, `tramo_alfa.mp4` (nuestro sistema), `tramo_rvm_alfa.mp4` (RVM solo) y `_COMPARACION.md`.
"""
import argparse
import json
import subprocess
import sys
import threading
import time
from pathlib import Path

import numpy as np
import torch
import truststore

truststore.inject_into_ssl()
RAIZ = Path(__file__).resolve().parents[2]
PY = RAIZ / ".venv-matanyone" / "env" / "Scripts" / "python.exe"
HUB = RAIZ / ".venv-matanyone" / "modelos" / "hub"


def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,avg_frame_rate", "-of", "json", str(p)], capture_output=True, text=True)
    s = json.loads(r.stdout)["streams"][0]
    return s["width"], s["height"], s["avg_frame_rate"]


class PicoGPU:
    """VRAM usada (nvidia-smi cada 0,2 s) por encima de la base."""
    def __init__(self):
        self.base, self.pico, self.corre = self.leer(), 0, True
        self.t = threading.Thread(target=self.bucle, daemon=True)
        self.t.start()

    @staticmethod
    def leer():
        r = subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
                           capture_output=True, text=True)
        return int(r.stdout.split()[0])

    def bucle(self):
        while self.corre:
            self.pico = max(self.pico, self.leer() - self.base)
            time.sleep(0.2)

    def fin(self):
        self.corre = False
        self.t.join()
        return self.pico


def pico_ram(proc):
    """Pico de RAM (MB) de un subproceso y sus hijos, con psutil si está."""
    try:
        import psutil
    except ImportError:
        return None
    pico = 0
    try:
        p = psutil.Process(proc.pid)
        while proc.poll() is None:
            rss = p.memory_info().rss + sum(c.memory_info().rss for c in p.children(recursive=True))
            pico = max(pico, rss)
            time.sleep(0.3)
    except psutil.Error:
        pass
    return round(pico / 2**20)


def leer_alfas(p, pw, ph):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"scale={pw}:{ph}:flags=area",
                        "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(-1, ph, pw)


def rvm_solo(src, pw, ph, W, H, fps, salida):
    torch.hub.set_dir(str(HUB))
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    t0 = time.perf_counter()
    m = torch.hub.load("PeterL1n/RobustVideoMatting", "mobilenetv3", trust_repo=True).eval().to(dev)
    carga = time.perf_counter() - t0
    torch.cuda.reset_peak_memory_stats()
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(src), "-vf", f"scale={pw}:{ph}:flags=area",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{pw}x{ph}",
                            "-r", fps, "-i", "-", "-vf", f"scale={W}:{H}:flags=bicubic", "-c:v", "libx264",
                            "-crf", "14", "-pix_fmt", "yuv420p", str(salida)], stdin=subprocess.PIPE)
    fb, rec, n, modelo_s, alfas = pw * ph * 3, [None] * 4, 0, 0.0, []
    t0 = time.perf_counter()
    with torch.no_grad():
        while True:
            b = dec.stdout.read(fb)
            if len(b) < fb:
                break
            x = torch.from_numpy(np.frombuffer(b, np.uint8).reshape(ph, pw, 3).copy()).to(dev)
            x = x.permute(2, 0, 1)[None].float() / 255
            torch.cuda.synchronize()
            tm = time.perf_counter()
            for _ in range(10 if n == 0 else 1):  # mismo calentamiento que `persona_rvm`
                _, pha, *rec = m(x, *rec, downsample_ratio=0.4)
            torch.cuda.synchronize()
            modelo_s += time.perf_counter() - tm
            a = (pha[0, 0].clamp(0, 1) * 255).byte().cpu().numpy()
            alfas.append(a)
            enc.stdin.write(a.tobytes())
            n += 1
    enc.stdin.close()
    enc.wait()
    total = time.perf_counter() - t0
    return {"cuadros": n, "carga_s": carga, "modelo_s": modelo_s, "total_s": total,
            "vram_mb": round(torch.cuda.max_memory_allocated() / 2**20)}, np.stack(alfas)


def borde(a):
    return (a > 12) & (a < 243)


def temblor(al, banda):
    """Cambio medio de la alfa entre cuadros seguidos, sólo en la banda del borde (0-255)."""
    d = np.abs(al[1:].astype(np.int16) - al[:-1].astype(np.int16))
    return float(d[banda[1:]].mean()) if banda[1:].any() else 0.0


def comparar_rapido(out, tramo, nuestro, pw, ph, motor="sam"):
    """`--rapido`: corre `matte_matanyone.py --rapido` sobre el MISMO tramo y lo mide contra el recorte actual
    (`tramo_alfa.mp4`): IoU en los cuadros SIN objeto y en los CON objeto (tramos que imprime el log), tiempo, VRAM, RAM,
    gate y control de objeto cubierto (las líneas `!!` del log). Escribe `_RAPIDO.md` + `_rapido.json` en `out`."""
    import re
    sub = out / "rapido"
    sub.mkdir(exist_ok=True)
    g = PicoGPU()
    t0 = time.perf_counter()
    p = subprocess.Popen([str(PY), str(RAIZ / "scripts" / "componer" / "matte_matanyone.py"), str(tramo), "--motor-objeto", motor,
                          "--sin-verde", "--out", str(sub)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         text=True, encoding="utf-8", errors="replace")
    ram = {}
    th = threading.Thread(target=lambda: ram.setdefault("mb", pico_ram(p)), daemon=True)
    th.start()
    log = p.communicate()[0]
    th.join()
    t = time.perf_counter() - t0
    vram = g.fin()
    (out / "_log_rapido.txt").write_text(log, encoding="utf-8")
    ult = [l for l in log.strip().splitlines() if l.strip()][-1] if log.strip() else "(sin salida)"
    al_m = leer_alfas(out / "tramo_alfa.mp4", pw, ph)
    al_q = leer_alfas(sub / "tramo_alfa.mp4", pw, ph)
    n = min(len(al_m), len(al_q))
    bm, bq = al_m[:n] > 127, al_q[:n] > 127
    iou = (bm & bq).sum((1, 2)) / np.maximum((bm | bq).sum((1, 2)), 1)
    con = np.zeros(n, bool)
    trs = [(int(i), int(f)) for i, f in re.findall(r"tramo con objeto \d+: cuadros (\d+)-(\d+)", log)]
    for i, f in trs:
        con[i:f] = True
    r = {"tiempo_s": round(t, 1), "actual_s": round(nuestro["total_s"], 1), "vram_mb": vram, "ram_mb": ram.get("mb"),
         "cuadros": n, "cuadros_con_objeto": int(con.sum()), "tramos": trs,
         "iou_sin_objeto_medio": round(float(iou[~con].mean() * 100), 2) if (~con).any() else None,
         "iou_sin_objeto_peor": round(float(iou[~con].min() * 100), 2) if (~con).any() else None,
         "iou_con_objeto_medio": round(float(iou[con].mean() * 100), 2) if con.any() else None,
         "cubierto_alertas": [l.strip() for l in log.splitlines() if "objeto en mano cubierto" in l],
         "gate_actual": nuestro["ultima"], "gate_rapido": ult,
         "frames_cambio_cuadros_alfa": len(al_m) - len(al_q)}
    import json as _j
    (out / "_rapido.json").write_text(_j.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    md = [f"# --rapido vs actual — {tramo}", "", "| medida | valor |", "|---|---|"] + [f"| {k} | {v} |" for k, v in r.items()]
    (out / "_RAPIDO.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("crudo")
    ap.add_argument("--desde", type=float, default=10)
    ap.add_argument("--dur", type=float, default=6)
    ap.add_argument("--out")
    ap.add_argument("--rapido", action="store_true", help="mide `matte_matanyone.py --rapido` contra el recorte actual")
    ap.add_argument("--motor-objeto", default="sam", choices=["sam", "matanyone"], help="con --rapido: motor de los tramos con objeto")
    ap.add_argument("--reusar", action="store_true", help="reusa el recorte actual ya hecho en --out (no lo repite)")
    a = ap.parse_args()
    crudo = Path(a.crudo)
    out = Path(a.out) if a.out else RAIZ / "analisis" / "_comparar-rvm" / crudo.stem
    out.mkdir(parents=True, exist_ok=True)
    tramo = out / "tramo.mp4"
    if not (a.reusar and tramo.exists()):  # ⛔ re-cortar cambia el tramo: el recorte «actual» ya hecho dejaría de ser de ESTE video
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a.desde), "-i", str(crudo), "-t", str(a.dur),
                        "-an", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", str(tramo)], check=True)
    W, H, fps = probe(tramo)
    s = 720 / min(W, H)
    pw, ph = int(W * s) // 2 * 2, int(H * s) // 2 * 2
    print(f"tramo {W}x{H} @ {fps} → se procesa a {pw}x{ph}", flush=True)

    if a.reusar and (out / "_nuestro.json").exists() and (out / "tramo_alfa.mp4").exists():
        nuestro = json.loads((out / "_nuestro.json").read_text(encoding="utf-8"))
        print(f"recorte actual reusado: {nuestro['total_s']:.1f} s · {nuestro['ultima']}", flush=True)
        return comparar_rapido(out, tramo, nuestro, pw, ph, a.motor_objeto) if a.rapido else None
    # 1) Nuestro sistema, tal cual se usa (subproceso, con gate y reintento).
    g = PicoGPU()
    t0 = time.perf_counter()
    p = subprocess.Popen([str(PY), str(RAIZ / "scripts" / "componer" / "matte_matanyone.py"), str(tramo),
                          "--sistema-viejo", "--sin-verde", "--out", str(out)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         text=True, encoding="utf-8", errors="replace")
    ram = {}
    th = threading.Thread(target=lambda: ram.setdefault("mb", pico_ram(p)), daemon=True)
    th.start()
    log = p.communicate()[0]
    th.join()
    nuestro = {"total_s": time.perf_counter() - t0, "vram_mb": g.fin(), "ram_mb": ram.get("mb"),
               "ultima": [l for l in log.strip().splitlines() if l.strip()][-1] if log.strip() else "(sin salida)"}
    (out / "_log_matanyone.txt").write_text(log, encoding="utf-8")
    (out / "_nuestro.json").write_text(json.dumps(nuestro), encoding="utf-8")
    print(f"nuestro sistema: {nuestro['total_s']:.1f} s · {nuestro['ultima']}", flush=True)
    if a.rapido:
        return comparar_rapido(out, tramo, nuestro, pw, ph, a.motor_objeto)

    # 2) RVM solo.
    g = PicoGPU()
    rvm, al_r = rvm_solo(tramo, pw, ph, W, H, fps, out / "tramo_rvm_alfa.mp4")
    rvm["vram_smi_mb"] = g.fin()
    print(f"RVM solo: {rvm['total_s']:.1f} s ({rvm['modelo_s'] / rvm['cuadros'] * 1000:.1f} ms/cuadro de modelo)",
          flush=True)

    # 3) Comparación de alfas a 720.
    al_m = leer_alfas(out / "tramo_alfa.mp4", pw, ph)
    n = min(len(al_m), len(al_r))
    al_m, al_r = al_m[:n], al_r[:n]
    bm, br = al_m > 127, al_r > 127
    inter, union = (bm & br).sum((1, 2)), (bm | br).sum((1, 2))
    iou = inter / np.maximum(union, 1)
    sobra = (br & ~bm).mean((1, 2)) * 100   # RVM recorta de más (fondo que deja)
    falta = (bm & ~br).mean((1, 2)) * 100   # RVM deja afuera algo que nuestro sistema conserva
    banda = borde(al_m) | borde(al_r)
    bmn = borde(al_m).mean() * 100
    brn = borde(al_r).mean() * 100
    tm, tr = temblor(al_m, banda), temblor(al_r, banda)
    peor = int(np.argmin(iou))
    filas = [
        ("Tiempo total (6 s de video)", f"{nuestro['total_s']:.1f} s", f"{rvm['total_s']:.1f} s (+ {rvm['carga_s']:.1f} s de carga)"),
        ("Por cuadro", f"{nuestro['total_s'] / n * 1000:.0f} ms (todo el proceso)",
         f"{rvm['modelo_s'] / n * 1000:.1f} ms de modelo · {rvm['total_s'] / n * 1000:.0f} ms con leer/escribir"),
        ("VRAM pico", f"{nuestro['vram_mb']} MB", f"{rvm['vram_smi_mb']} MB (torch {rvm['vram_mb']} MB)"),
        ("RAM pico del proceso", f"{nuestro['ram_mb']} MB" if nuestro["ram_mb"] else "s/d", "(dentro de este proceso)"),
        ("Resultado del gate", nuestro["ultima"], "sin gate"),
        ("Coincidencia (IoU medio / peor)", "referencia", f"{iou.mean() * 100:.1f} % / {iou.min() * 100:.1f} % (cuadro {peor})"),
        ("RVM deja FONDO de más (medio / máx.)", "—", f"{sobra.mean():.2f} % / {sobra.max():.2f} % del cuadro"),
        ("RVM deja AFUERA lo que nosotros conservamos", "—", f"{falta.mean():.2f} % / {falta.max():.2f} % del cuadro"),
        ("Borde semitransparente (pelo/dedos)", f"{bmn:.2f} % del cuadro", f"{brn:.2f} % del cuadro"),
        ("Temblor del borde (cambio medio entre cuadros, 0-255)", f"{tm:.2f}", f"{tr:.2f}"),
    ]
    md = [f"# RVM solo vs. nuestro sistema — {crudo.name} {a.desde:g}-{a.desde + a.dur:g} s", "",
          f"Tramo {W}x{H} @ {fps}, {n} cuadros, procesado a {pw}x{ph} los dos.", "",
          "| medida | nuestro sistema (MatAnyone 2 + RVM + isnet + pose + gate) | RVM solo |", "|---|---|---|"]
    md += [f"| {f[0]} | {f[1]} | {f[2]} |" for f in filas]
    (out / "_COMPARACION.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    print(f"\nOK: {out / '_COMPARACION.md'}")


if __name__ == "__main__":
    sys.exit(main())
