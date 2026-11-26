# -*- coding: utf-8 -*-
"""Test del MISMO LUFS por toma de a-roll (Leandro 25-11: «los a-rolls deben tener siempre el MISMO LUFS»).

    python scripts/verificar/test_lufs_tomas.py <tanda> <pieza>                 # sobre edit/av_nosubs.mp4
    python scripts/verificar/test_lufs_tomas.py <tanda> <pieza> --spine         # sobre edit/spine.wav (sólo voz)
    python scripts/verificar/test_lufs_tomas.py <tanda> <pieza> --archivo X.mp4 # otro archivo de la pieza
    python scripts/verificar/test_lufs_tomas.py <tanda> <pieza> --max 0.5       # tope del spread (default 0,5 LU)

`<tanda>` acepta ruta absoluta (una copia de prueba fuera de Downloads). Mide el LUFS INTEGRADO (EBU R128, `ebur128`) de
cada toma entre sus bordes EXACTOS del spine (`frames`×1600 muestras desde `prefijo_s`, la misma cuenta de
`aire_bloques.py`) y sale con código 1 si max−min > tope. Tomas de < 0,5 s no cuentan (el integrado no se estabiliza).

⛔ POR QUÉ EXISTE. `build.py` pasaba cada toma por un `loudnorm` DINÁMICO de una pasada: en tomas de 4-8 s no llega al
objetivo y cada una sale distinta (H80 ad2: −17,8 … −16,5 LUFS por toma en `segs/a_NN.wav`; −15,4 … −14,3 en el
`av_nosubs`, 1,1 LU). El arreglo vive en el MOTOR (`build.py::igualar_lufs_toma`); esto es su alarma.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).parent))
from _ruta import edit  # noqa: E402

SR = 48000
MIN_DUR = 0.5


def lufs(path, t0=None, t1=None):
    """LUFS integrado (= `prefijo_sufijo.lufs`, con ventana opcional). None si ebur128 no da número."""
    cmd = ["ffmpeg", "-nostats"]
    if t0 is not None:
        cmd += ["-ss", f"{t0:.4f}", "-to", f"{t1:.4f}"]
    cmd += ["-i", str(path), "-vn", "-af", "ebur128=peak=none", "-f", "null", "-"]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    m = re.findall(r"I:\s+(-?\d+\.\d+) LUFS", r.stderr)
    return float(m[-1]) if m else None


def rangos(tl):
    """{i: (t0, t1)} — bordes exactos de cada toma en el spine (copia de `aire_bloques.main`)."""
    if all("frames" in t for t in tl["takes"]):
        acc, rng = int(float(tl.get("prefijo_s", 0)) * SR), {}
        for t in tl["takes"]:
            rng[t["i"]] = (acc / SR, (acc + t["frames"] * (SR // 30)) / SR)
            acc += t["frames"] * (SR // 30)
        return rng
    return {t["i"]: (float(t["out0"]), float(t["out1"])) for t in tl["takes"]}


def medir(E, archivo):
    tl = json.loads((E / "timeline.json").read_text(encoding="utf-8"))
    out = []
    for i, (t0, t1) in sorted(rangos(tl).items()):
        out.append((i, t0, t1, lufs(archivo, t0, t1) if t1 - t0 >= MIN_DUR else None))
    return out


def main():
    a = [x for x in sys.argv[1:]]
    if len(a) < 2:
        sys.exit(__doc__)
    tanda, pieza = a[0], a[1]
    tope = float(a[a.index("--max") + 1]) if "--max" in a else 0.5
    E = edit(tanda, pieza)
    if "--archivo" in a:
        archivo = E / a[a.index("--archivo") + 1]
    else:
        archivo = E / ("spine.wav" if "--spine" in a else "av_nosubs.mp4")
    if not archivo.exists():
        sys.exit(f"!! no existe {archivo}")
    filas = medir(E, archivo)
    vals = [v for *_, v in filas if v is not None]
    print(f"LUFS por toma · {archivo}")
    for i, t0, t1, v in filas:
        print(f"  {i:2d}  {t0:6.2f}-{t1:6.2f}  " + (f"{v:6.1f} LUFS" if v is not None else "   (corta, no cuenta)"))
    if len(vals) < 2:
        print("una sola toma medible: nada que comparar")
        return 0
    spread = max(vals) - min(vals)
    ok = spread <= tope + 1e-9
    print(f"{'OK' if ok else '!! ROJO'} — spread {spread:.1f} LU (tope {tope:.1f}) · "
          f"min {min(vals):.1f} · max {max(vals):.1f}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
