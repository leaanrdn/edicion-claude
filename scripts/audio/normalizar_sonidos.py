# -*- coding: utf-8 -*-
"""normalizar_sonidos.py — deja los SFX de `SONIDOS/` a UN nivel de la casa EN EL ARCHIVO (Leandro 25-10: «LUFS apropiado
siempre en los sonidos, así eso directamente en los archivos así no los corriges regularmente»).

    python scripts/audio/normalizar_sonidos.py [--target -22] [--tp -1] [--carpeta SONIDOS] [--dry]

- Medida: sonoridad MOMENTÁNEA MÁXIMA (EBU R128, ventana 400 ms; `apad` + `ebur128`). La «integrada» no sirve en SFX cortos
  (< 0,4 s da −70 LUFS).
- Objetivo: M_max = `--target` (−22 LUFS = 8 LU bajo la voz, que va a −14 integrada). Pico real ≤ `--tp` dBTP: si la ganancia
  lo pasa, se recorta la ganancia (se informa «tope de pico»).
- Sólo los archivos sueltos de la carpeta (no `sonido tinnitus/` ni `ruido blanco/`: esos se mezclan RELATIVOS a la voz por
  `tinnitus_en_clip.py` / `sonido_broll.py`).
- Copia previa: el original va UNA vez a `<carpeta>/_originales/` (nunca se pisa). Se normaliza siempre DESDE el original:
  re-correr es idempotente.
- Registro: `<carpeta>/_niveles.json` (antes/después por archivo).
- `sfx_retoques.py` ya pone cada sonido RELATIVO a la voz (vol_db): con los archivos parejos, el mismo vol_db suena igual
  sea cual sea el archivo. `fx_pass.py` aplica `--sfx-vol` (0,75) al archivo tal cual: ahí este nivel es el que se oye.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
EXT = {".wav", ".mp3"}


def m_max(f):
    """sonoridad momentánea máxima (LUFS) y pico real (dBTP)."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-af",
                        "apad=pad_dur=1,ebur128=peak=true:metadata=1,ametadata=print:key=lavfi.r128.M",
                        "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    ms = [float(x) for x in re.findall(r"lavfi\.r128\.M=(-?[0-9.]+)", r.stderr)]
    tp = re.findall(r"Peak:\s+(-?[0-9.]+|-inf)\s+dBFS", r.stderr)
    return (max(ms) if ms else None), (float(tp[-1]) if tp and tp[-1] != "-inf" else None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", type=float, default=-22.0)
    ap.add_argument("--tp", type=float, default=-1.0)
    ap.add_argument("--carpeta", default=str(EDIC / "SONIDOS"))
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    car = Path(a.carpeta)
    orig = car / "_originales"
    reg = {"target_M_max": a.target, "tp_max": a.tp, "archivos": {}}
    for f in sorted(p for p in car.iterdir() if p.is_file() and p.suffix.lower() in EXT):
        src = orig / f.name if (orig / f.name).exists() else f
        m0, tp0 = m_max(src)
        if m0 is None:
            print(f"  {f.name:28s} sin medida (¿silencio?) — no se toca")
            continue
        g = a.target - m0
        tope = ""
        if tp0 is not None and tp0 + g > a.tp:
            g = a.tp - tp0
            tope = " · tope de pico"
        print(f"  {f.name:28s} M_max {m0:6.1f} → {m0 + g:6.1f} LUFS  ({g:+5.1f} dB){tope}")
        reg["archivos"][f.name] = {"M_max_antes": round(m0, 1), "tp_antes": tp0, "ganancia_db": round(g, 2),
                                   "M_max_despues": round(m0 + g, 1), "tope_pico": bool(tope)}
        if a.dry:
            continue
        orig.mkdir(exist_ok=True)
        if not (orig / f.name).exists():
            shutil.copy2(f, orig / f.name)
        tmp = f.with_name(f.stem + ".__tmp__" + f.suffix)
        cod = ["-c:a", "pcm_s16le"] if f.suffix.lower() == ".wav" else ["-c:a", "libmp3lame", "-b:a", "192k"]
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(orig / f.name), "-af", f"volume={g:.2f}dB", *cod, str(tmp)],
                       check=True)
        tmp.replace(f)
    if not a.dry:
        (car / "_niveles.json").write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"OK -> {car / '_niveles.json'} · originales en {orig}")


if __name__ == "__main__":
    main()
