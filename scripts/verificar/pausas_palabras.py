"""pausas_palabras.py — PALABRAS (Whisper, `adN/edit/transcripts/01.json`) + MINIPAUSAS reales (`pausas_audio.py`, onda)
de cada clip `adN/01.mp4` de una prep FOUNDER, ANTES del 1.er build (sin `edit/timeline.json`, que `palabras_timeline`
y `tramos_minipausa` necesitan). Tiempos = del CLIP `adN/01.mp4` (no del crudo). Una línea por pieza, en orden:
`palabra@inicio` y las pausas como `‖ini-fin(ms)` donde caen → los bordes de b-roll/insert/eventual se eligen ahí.

    python scripts/verificar/pausas_palabras.py <CARPETA> [adN ...] [--db 20] [--min-ms 50]

<CARPETA> = ruta absoluta, o relativa a Downloads/ (`FOUNDER/FOUNDER-H69-R2-MAS-VENDIDO`), o el nombre pelado
(se busca en Downloads/ y Downloads/FOUNDER/). Sin piezas = todas las `ad*` con `01.mp4`. Corte fino: `--db 10 --min-ms 30`.
Requiere `mapear_pieza.py` antes (escribe el transcript). Sólo LEE; sin GPU.

Existe porque 3 preps lo armaron a mano (H67 R2 `contar.py`, H66 R2 y H69 R2 con un script de scratchpad;
IMPREVISTOS 29-10, «2.ª vez que una prep FOUNDER arma a mano palabras + pausas»).
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
DOWNLOADS = RAIZ.parent
PAUSAS = RAIZ / "scripts" / "verificar" / "pausas_audio.py"
RX_PAUSA = re.compile(r"^\s*([\d.]+)-\s*([\d.]+)\s+(\d+)\s*ms")


def carpeta(arg: str) -> Path:
    for c in (Path(arg), DOWNLOADS / arg, DOWNLOADS / "FOUNDER" / arg):
        if c.is_dir():
            return c
    sys.exit(f"no encuentro la carpeta «{arg}» (probé absoluta, Downloads/ y Downloads/FOUNDER/)")


def piezas(base: Path, pedidas: list[str]) -> list[str]:
    if pedidas:
        return pedidas
    ads = [p.name for p in base.glob("ad*") if (p / "01.mp4").is_file()]
    return sorted(ads, key=lambda s: int(re.sub(r"\D", "", s) or 0))


def duracion(mp4: Path) -> float | None:
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
                             capture_output=True, text=True, timeout=60).stdout.strip()
        return float(out)
    except (OSError, ValueError, subprocess.SubprocessError):
        return None


def pausas(mp4: Path, db: float, min_ms: int) -> list[tuple[float, float, int]]:
    r = subprocess.run([sys.executable, str(PAUSAS), str(mp4), "--db", str(db), "--min-ms", str(min_ms)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    res = []
    for ln in r.stdout.splitlines():
        m = RX_PAUSA.match(ln)
        if m:
            res.append((float(m.group(1)), float(m.group(2)), int(m.group(3))))
    return res


def palabras(tr: Path) -> list[tuple[float, float, str]]:
    d = json.loads(tr.read_text(encoding="utf-8"))
    res = []
    for w in d.get("words", []):
        if w.get("type", "word") != "word":
            continue
        t = str(w.get("text", "")).strip()
        if t:
            res.append((float(w.get("start", 0.0)), float(w.get("end", 0.0)), t))
    return res


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("carpeta")
    ap.add_argument("piezas", nargs="*")
    ap.add_argument("--db", type=float, default=20.0)
    ap.add_argument("--min-ms", type=int, default=50)
    a = ap.parse_args()
    base = carpeta(a.carpeta)
    for pz in piezas(base, a.piezas):
        mp4 = base / pz / "01.mp4"
        tr = base / pz / "edit" / "transcripts" / "01.json"
        if not mp4.is_file():
            print(f"## {pz}: sin 01.mp4")
            continue
        if not tr.is_file():
            print(f"## {pz}: sin transcript → `mapear_pieza.py {base} {pz}` primero")
            continue
        ws, ps = palabras(tr), pausas(mp4, a.db, a.min_ms)
        dur = duracion(mp4)
        ev = [(s, 0, f"{t}@{s:.2f}") for s, e, t in ws] + [(s, 1, f"‖{s:.2f}-{e:.2f}({ms})") for s, e, ms in ps]
        ev.sort(key=lambda x: (x[0], x[1]))
        cab = f"## {pz} · clip {dur:.2f} s" if dur else f"## {pz}"
        print(f"{cab} · {len(ws)} palabras · {len(ps)} pausas (≥{a.min_ms} ms, ≥{a.db:g} dB abajo)")
        print(" ".join(x[2] for x in ev))


if __name__ == "__main__":
    main()
