# -*- coding: utf-8 -*-
"""muestra_rojo.py — la MUESTRA de un rojo para Leandro (CLAUDE.md § Rojos, 26-10): tira de cuadros del ENTREGABLE en los
tiempos de las líneas «!!» del log del gate, con «cuadro N · t s» arriba de cada uno. Hasta el 28-10 se armaba a mano.

    python scripts/verificar/muestra_rojo.py <T> <pieza> <gate> [--video V.mp4] [--max 6]

- Log: `<T>/_logs/<pieza>_cierre/<gate>.log` («capa_vs_persona(cartel)» → `capa_vs_persona_cartel.log`).
- Tiempos: el 1.er «NN.NNs» de cada línea «!!» (sin repetir; con más de --max se reparten parejos).
- Video: `--video`, si no `FINAL CLAUDE/<T>-<pieza>.mp4`, si no `<pieza>/edit/final_txt.mp4` o `final.mp4`.
- Salida: `Downloads/MUESTRA-<T>-<pieza>-<gate>.png`. ⛔ Nunca pisa una MUESTRA que ya exista: si el nombre está, va
  `-auto` (y `-auto2`, `-auto3`…). Cuadros de 432×768 (el tamaño de las hechas a mano), con `scripts/comun/hoja_contacto.py`.
Sale 0 con el PNG · 2 si falta el log, las líneas «!!» o el video.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comun"))
from hoja_contacto import hoja_contacto  # noqa: E402
import tanda_nombre as TN  # noqa: E402

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass
RE_T = re.compile(r"(?<![\w.,])(\d{1,4}(?:[.,]\d+)?)\s?s\b")


def log_de(td, pieza, gate):
    d = td / "_logs" / f"{pieza}_cierre"
    for n in (gate, re.sub(r"[()\s]+", "_", gate).strip("_")):
        if (d / f"{n}.log").is_file():
            return d / f"{n}.log"
    g = sorted(d.glob(f"{re.sub(r'[()].*', '', gate)}*.log")) if d.is_dir() else []
    return g[0] if g else None


def tiempos(txt):
    """[(t, resto de la línea)] de las líneas «!!» (un tiempo por línea, sin repetir)."""
    out, vistos = [], set()
    for ln in txt.splitlines():
        s = ln.strip()
        if not s.startswith("!!"):
            continue
        m = RE_T.search(s)
        if not m:
            continue
        t = float(m.group(1).replace(",", "."))
        if round(t, 2) in vistos:
            continue
        vistos.add(round(t, 2))
        out.append((t, re.sub(r"\s+", " ", s[m.end():]).strip()))
    return out


def video_de(td, pieza, dl):
    for v in (dl / "FINAL CLAUDE" / f"{td.name}-{pieza}.mp4", td / pieza / "edit" / "final_txt.mp4",
              td / pieza / "edit" / "final.mp4"):
        if v.is_file():
            return v
    return None


def fps_de(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                        "-of", "csv=p=0", str(v)], capture_output=True, text=True).stdout.strip()
    try:
        a, b = r.split("/")
        return float(a) / float(b)
    except Exception:  # noqa: BLE001
        return 30.0


def salida_libre(dl, td, pieza, gate):
    base = f"MUESTRA-{td.name}-{pieza}-{re.sub(r'[()]', '', gate)}"
    p = dl / f"{base}.png"
    k = 1
    while p.exists():
        p = dl / f"{base}-auto{'' if k == 1 else k}.png"
        k += 1
    return p


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tanda"); ap.add_argument("pieza"); ap.add_argument("gate")
    ap.add_argument("--video"); ap.add_argument("--max", type=int, default=6)
    ap.add_argument("--dl", help=argparse.SUPPRESS)     # Downloads falso (tests)
    a = ap.parse_args(argv)
    dl = Path(a.dl) if a.dl else TN.DL
    td = Path(a.tanda) if Path(a.tanda).is_absolute() else TN.dl_o(a.tanda, estricto=True)
    lg = log_de(td, a.pieza, a.gate)
    if not lg:
        print(f"!! no está el log del gate: {td / '_logs' / (a.pieza + '_cierre') / (a.gate + '.log')}")
        return 2
    ts = tiempos(lg.read_text(encoding="utf-8", errors="replace"))
    if not ts:
        print(f"!! {lg.name}: ninguna línea «!!» con un tiempo (¿el gate está verde?)")
        return 2
    if len(ts) > a.max:
        ts = [ts[round(i * (len(ts) - 1) / (a.max - 1))] for i in range(a.max)]
    v = Path(a.video) if a.video else video_de(td, a.pieza, dl)
    if not v or not v.is_file():
        print(f"!! no encuentro el video de {td.name} {a.pieza} (pasá --video)")
        return 2
    fps = fps_de(v)
    items = [(t, f"cuadro {round(t * fps)} · {t:.2f} s · {resto}"[:48]) for t, resto in ts]
    out = salida_libre(dl, td, a.pieza, a.gate)
    if not hoja_contacto(v, items, out, ancho=432, alto=768):
        print(f"!! no pude sacar cuadros de {v}")
        return 2
    print(f"MUESTRA {out}  ({len(items)} cuadros de {v.name}; log {lg.name})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
