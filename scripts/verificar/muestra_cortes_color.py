# -*- coding: utf-8 -*-
"""muestra_cortes_color.py — VERIFICAR A OJO los cortes que detecta el análisis de referencias.

Leandro 07-11: «en el video con más planos/cortes, encima una placa transparente de un color, y cuando cambie de plano,
lo cambiás de color. esto con el fin de identificar si realmente lo hacés bien».

    python scripts/verificar/muestra_cortes_color.py <Downloads/X> <ref> [--out PATH] [--alfa 0.28] [--ancho 720]

Lee los planos de `<X>/_referencias/_analisis/<ref>.json` (los MISMOS que usa todo el sistema: PLANOS.json, gates,
agentes) y quema encima del video una placa de color semitransparente que CAMBIA en cada plano (8 colores en rueda:
nunca el mismo en dos planos seguidos) + rótulo arriba «P<n> · E<k> · HC» (plano, espacio y habla medidos) + reloj
abajo. Cómo se lee:
  · corte real del video SIN cambio de color → corte PERDIDO (dos planos tomados como uno)
  · cambio de color SIN corte en el video  → corte DE MÁS (un plano partido en dos)
  · tramo sin placa → hueco entre planos del análisis
Sale `Downloads/MUESTRA-<ref>-cortes-color.mp4` (con sonido). 0 tokens.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
COLORES = ["E53935", "1E88E5", "43A047", "FDD835", "D81B60", "00ACC1", "FB8C00", "8E24AA"]
FUENTE = "C\\:/Windows/Fonts/arialbd.ttf"
SIGLA = {"habla_a_camara": "HC", "habla_sin_mirar": "HP", "mira_sin_hablar": "MC"}


def rotulo(n, p):
    out = f"P{n}"
    if p.get("espacio"):
        out += f" · {p['espacio']}"
    h = p.get("habla_camara") or {}
    if SIGLA.get(h.get("modo")):
        out += f" · {SIGLA[h['modo']]}" + ("" if h.get("seguro", True) else "?")
    return out


def filtro(planos, alfa, ancho, dur):
    partes = [f"[0:v]scale={ancho}:-2"]
    fs = max(24, ancho // 18)
    for i, p in enumerate(planos):
        t0 = float(p["t0"])
        t1 = float(p["t1"]) if i < len(planos) - 1 else max(float(p["t1"]), dur) + 0.1
        en = f"enable='gte(t,{t0:.3f})*lt(t,{t1:.3f})'"
        partes.append(f"drawbox=x=0:y=0:w=iw:h=ih:color=0x{COLORES[i % len(COLORES)]}@{alfa}:t=fill:{en}")
        partes.append(f"drawtext=fontfile='{FUENTE}':text='{rotulo(i + 1, p)}':x=16:y=16:fontsize={fs}:fontcolor=white:"
                      f"box=1:boxcolor=0x{COLORES[i % len(COLORES)]}@0.95:boxborderw=10:{en}")
    partes.append(f"drawtext=fontfile='{FUENTE}':text='%{{pts\\:hms}}':x=16:y=h-th-16:fontsize={fs * 3 // 4}:"
                  "fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=8")
    return ",\n".join(partes) + "[v]"


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    if len(argv) < 2:
        print(__doc__)
        return 2
    carpeta, ref = Path(argv[0]), argv[1]
    opt = {k: argv[argv.index(k) + 1] for k in ("--out", "--alfa", "--ancho") if k in argv}
    video = carpeta / "_referencias" / f"{ref}.mp4"
    d = json.loads((carpeta / "_referencias" / "_analisis" / f"{ref}.json").read_text(encoding="utf-8"))
    planos = d["planos"]
    out = Path(opt.get("--out") or RAIZ.parent / f"MUESTRA-{ref}-cortes-color.mp4")
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
        f.write(filtro(planos, float(opt.get("--alfa", 0.28)), int(opt.get("--ancho", 720)), float(d.get("dur_s") or 0)))
        script = f.name
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(video), "-filter_complex_script", script, "-map", "[v]", "-map", "0:a?",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
           str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    Path(script).unlink(missing_ok=True)
    if r.returncode != 0:
        print(r.stderr[-1500:])
        return 1
    print(f"{ref}: {len(planos)} planos · {d.get('dur_s', 0):.0f} s → {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
