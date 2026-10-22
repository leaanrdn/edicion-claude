# -*- coding: utf-8 -*-
"""bajar_aroll_titular.py — «BAJAR A GONZA» para que el TITULAR entre ARRIBA sin tocar la cabeza (Leandro 10-10, H21 ad2).

Cuando la cabeza arranca arriba (pelo y≈340-470) entre el borde de arriba (y 0; 22-10 sin zona segura) y el pelo no cabe un titular
(el titular NO baja al cuello ni tapa el pelo). Mientras dura el titular se BAJA/ACHICA el a-roll de la persona:
el cuadro entero se escala `s` (<1), queda pegado ABAJO y centrado; el hueco de arriba y los costados se rellenan con
el MISMO cuadro desenfocado (blur fuerte, cover). Entrada/salida SECA (sin animación), en minipausa/corte.

    python scripts/componer/bajar_aroll_titular.py <TANDA> <pieza> --desde 0 --hasta 2.733 [--escala auto|0.93]
           [--alto-titular 165] [--pelo Y] [--quitar]
    (<TANDA> relativa a Downloads, p. ej. FOUNDER/FOUNDER-H21)

Qué hace (no es un runner propio: deja un plano en `edit/split.json` y la ruta oficial lo compone):
  1. Mide el pelo (tope de cabeza+cuello, mínimo del tramo) con `espacio_libre.py` sobre `av_nosubs_prebroll.mp4`
     (o lo toma de `--pelo`). Escala auto: s = (1920 - (0 + alto_titular + 30)) / (1920 - pelo - 10), tope 0,97.
  2. Renderiza `edit/_titular_bajo.mp4` (1080×1920, cuadros [t0,t1) de la base + 6 de sobra) y agrega a `split.json` un
     plano {"modo":"full","fijo":true,"titular_bajo":true,"clip":<ese mp4>}. `--quitar` lo borra.
  3. Imprime el `--y` del cartel para `cartel_opts` (`--banda arriba --y <y> --tapar-cabeza --hasta <t1>`) y el comando
     de la ruta: `python editar.py <T> <pieza> --desde build --seguir` (después el cierre).
Orden: correrlo DESPUÉS de `plan_broll.py --aplicar` (que reescribe split.json); t1 = borde del 1.er cutaway/minipausa.
Si el titular tiene otro alto, pasar `--alto-titular` (alto de la caja del cartel: 2 renglones ≈ 165).
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
PY312 = r"C:\Program Files\Python312\python.exe"
W, H, FPS = 1080, 1920, 30
SAFE_TOP, MARGEN = 0, 30   # 22-10 (T1): zona segura FUERA; el borde de arriba es y=0 (antes 235). Script BLOQUEADO (aroll_escala): sólo `--quitar`


def medir_pelo(base, t0, t1):
    out = subprocess.run([PY312, str(EDIC / "scripts" / "verificar" / "espacio_libre.py"), str(base),
                          "--desde", str(t0), "--hasta", str(t1), "--paso", "0.25"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace", env={**__import__("os").environ, "PYTHONUTF8": "1"}).stdout
    tops = [int(m.group(1)) for m in re.finditer(r"cabeza\+cuello y (\d+)-\d+", out)]
    if not tops:
        sys.exit("!! no pude medir el pelo (espacio_libre sin personas); pasá --pelo Y\n" + out[-400:])
    return min(tops)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda"); ap.add_argument("pieza")
    ap.add_argument("--desde", type=float, default=0.0); ap.add_argument("--hasta", type=float)
    ap.add_argument("--escala", default="auto"); ap.add_argument("--alto-titular", type=int, default=165)
    ap.add_argument("--pelo", type=int); ap.add_argument("--quitar", action="store_true")
    a = ap.parse_args()
    if not a.quitar:
        sys.exit("!! PROHIBIDO (reglas/FOUNDER-GRABACION-REAL.md 12-10 H26 ad7, 13-10 H32 ad7, 21-10 H36 ad1/ad7 + H45 ad8): "
                 "JAMAS se achica el encuadre original del a-roll (nada de bajar_aroll_titular, ni borde blureado/espejado). "
                 "Acortar el titular o subir/mover el cartel. Solo `--quitar` sigue activo, para deshacer.")
    _t = DL / a.tanda
    if not _t.is_dir():                           # 16-10: carpeta con el TIPO (H29-REF)
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
        import tanda_nombre as _TN
        _t = _TN.dl_dir(a.tanda)
    edit = _t / a.pieza / "edit"
    sj = edit / "split.json"
    S = json.load(open(sj, encoding="utf-8")) if sj.exists() else {"planos": []}
    S["planos"] = [p for p in S.get("planos", []) if not p.get("titular_bajo")]
    if a.quitar:
        json.dump(S, open(sj, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print("plano de titular quitado de split.json"); return
    if a.hasta is None:
        sys.exit("falta --hasta")
    base = edit / "av_nosubs_prebroll.mp4"
    if not base.exists():
        sys.exit(f"!! falta {base}: correr antes `editar.py {a.tanda} {a.pieza} --hasta build`")
    pelo = a.pelo if a.pelo else medir_pelo(base, a.desde, a.hasta)
    if a.escala == "auto":
        s = (H - (SAFE_TOP + a.alto_titular + MARGEN)) / (H - pelo + 10)
        s = min(0.97, int(s * 200) / 200)
    else:
        s = float(a.escala)
    if s < 0.80:
        print(f"⚠ escala {s:.3f} < 0,80: el a-roll queda muy chico; acortar el titular (menos renglones)")
    fw, fh = round(W * s / 2) * 2, round(H * s / 2) * 2
    x, y = (W - fw) // 2, H - fh
    a0, a1 = round(a.desde * FPS), round(a.hasta * FPS)
    n = a1 - a0
    out = edit / "_titular_bajo.mp4"
    fc = (f"[0:v]trim=start_frame={a0}:end_frame={a1 + 6},setpts=PTS-STARTPTS,fps={FPS},setsar=1,split[b][f];"
          f"[b]scale=270:480,gblur=sigma=6,scale={W}:{H},eq=brightness=-0.12[bg];"
          f"[f]scale={fw}:{fh}[fg];[bg][fg]overlay={x}:{y},format=yuv420p[v]")
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(base), "-filter_complex", fc, "-map", "[v]",
                        "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an", str(out)])
    if r.returncode:
        sys.exit("!! ffmpeg falló")
    S["planos"].append({"t0": round(a0 / FPS, 3), "t1": round(a1 / FPS, 3), "modo": "full", "in": 0, "clip": str(out),
                        "fijo": True, "titular_bajo": True})
    S["planos"].sort(key=lambda p: p["t0"])
    json.dump(S, open(sj, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    top = y + round(pelo * s)
    cy = SAFE_TOP + 5
    print(f"pelo y={pelo} · escala {s:.3f} ({fw}x{fh}, x={x}, y={y}) · pelo bajado a y≈{top} · {n} cuadros {a.desde}-{a.hasta}s")
    print(f"cartel_opts: --banda arriba --y {cy} --desde 0 --hasta {a.hasta} --tapar-cabeza  (alto del titular ≤ {top - MARGEN - cy})")
    print(f"siguiente: python editar.py {a.tanda} {a.pieza} --desde build --seguir")


main()
