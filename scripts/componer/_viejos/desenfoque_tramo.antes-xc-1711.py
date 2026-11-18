# -*- coding: utf-8 -*-
"""desenfoque_tramo.py — DESENFOQUE + OSCURECIDO del a-roll en una ventana (23-10, de fabricado/DESENFOQUE).

    python scripts/componer/desenfoque_tramo.py <edit/> --tramo T0 T1 [--tramo T0 T1 ...] [--sigma 7 --oscuro 0.66 --rampa 4]

Entra en `--rampa` cuadros (blur 0->sigma y brillo 1->oscuro, lineal) y se suelta SECO en 1 cuadro (T1). Todo el cuadro (persona incluida).
Sobre `edit/av_nosubs.mp4`, ANTES de `zoom_tramos --aplicar`, subs y cartel; copia previa `edit/av_nosubs_predesenfoque.mp4` (re-correr no apila;
un rebuild pisa av_nosubs -> re-correr). Audio copiado.
ENCIMA van TEXTOS EVENTUALES (los pone después el paso cartel: `cartel` sin fondo con --desde T0 --hasta T1). UNA sola lectura: mientras dura la
ventana el sub NO se ve: `editar.py` ya suma a `job.ocultar_sub` la ventana de todo cartel SIN fondo (`ocultar_sub_carteles`); si el texto va por
otra vía, escribir `"ocultar_sub": [[T0, T1]]` en `edit/job.json` (el gate `ocultar_sub_huerfano` pide que haya un texto en pantalla en ese rango).
De vez en cuando; nunca dos veces de la misma manera en la tanda.
24-10: escribe `edit/_desenfoque.json` ({"tramos", "sigma", "oscuro", "rampa"}): los gates `texto_vs_cara_final` y `capa_vs_persona` NO cuentan como
«texto sobre la cara» las muestras dentro de esos tramos (la cara está desenfocada; el texto eventual va al CENTRO encima) y escriben «NO APLICA».
Sólo si el av_nosubs actual está de verdad desenfocado ahí (`scripts/verificar/desenfoque_ventanas.py`); no se acumula entre corridas.

27-10 (H67-R1 ad3, «oscurecido como de noche»): SÓLO OSCURECER = `--sigma 0` (ya andaba: sin blur, sólo brillo; la cara
se sigue leyendo → `_desenfoque.json` lo anota con sigma 0 y `desenfoque_ventanas` NO lo cuenta como cara ilegible: el
texto sobre la cara sigue en rojo). RAMPA DE SALIDA `--salida N` (cuadros, default 0 = suelta SECO en T1 como siempre,
salida idéntica): en los últimos N cuadros antes de T1 vuelve lineal a la luz normal; T1 ya sale normal. `--rampa` y
`--salida` son CUADROS (30 fps: 5,0 s = 150). Ej. 100 % → 30 % de 0 a 5,0 s, quieto hasta 6,90 y vuelve 6,90 → 7,30:
    desenfoque_tramo.py <edit/> --tramo 0 7.30 --sigma 0 --oscuro 0.30 --rampa 150 --salida 12
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
W, H = 1080, 1920


def info(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate,width,height", "-of",
                        "csv=p=0", str(v)], capture_output=True, text=True).stdout.strip().split(",")
    w, h, fr = int(r[0]), int(r[1]), r[2]
    a, b = fr.split("/")
    return w, h, float(a) / float(b)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("edit")
    ap.add_argument("--tramo", nargs=2, type=float, action="append", required=True, metavar=("T0", "T1"))
    ap.add_argument("--sigma", type=float, default=7)
    ap.add_argument("--oscuro", type=float, default=0.66)
    ap.add_argument("--rampa", type=int, default=4)
    ap.add_argument("--salida", type=int, default=0,
                    help="27-10: cuadros de rampa de VUELTA antes de T1 (0 = suelta seco, como siempre)")
    a = ap.parse_args()
    if a.salida < 0 or a.rampa < 1:
        sys.exit("ERROR: --rampa >= 1 y --salida >= 0 (cuadros)")
    edit = Path(a.edit).resolve()
    av, pre = edit / "av_nosubs.mp4", edit / "av_nosubs_predesenfoque.mp4"
    if (edit / "av_nosubs_sin_zoom.mp4").exists() and not pre.exists():
        sys.exit("ERROR: av_nosubs.mp4 ya tiene el ZOOM aplicado (av_nosubs_sin_zoom.mp4). Restauralo (sin_zoom -> av_nosubs), borrá sin_zoom, corré esto y después zoom_tramos --aplicar.")
    if not pre.exists():
        shutil.copy2(av, pre)
        print("copia previa:", pre)
    w, h, fps = info(pre)
    ven = [(round(t0 * fps), round(t1 * fps)) for t0, t1 in a.tramo]
    for (f0, f1), (t0, t1) in zip(ven, a.tramo):
        print(f"{'OSCURECIDO (sin blur)' if a.sigma <= 0.3 else 'DESENFOQUE'} cuadros {f0}-{f1 - 1} ({t0:.2f}-{t1:.2f} s) "
              f"sigma {a.sigma} oscuro x{a.oscuro} rampa {a.rampa}" + (f" salida {a.salida}" if a.salida else ""))
        if a.salida and a.rampa + a.salida > f1 - f0:
            print(f"  ⚠ rampa {a.rampa} + salida {a.salida} > {f1 - f0} cuadros del tramo: nunca llega a x{a.oscuro}")
    tmp = av.with_suffix(".tmp_desenfoque.mp4")
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(pre), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", f"{fps}", "-i", "-",
                            "-i", str(pre), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "14", "-preset", "medium",
                            "-pix_fmt", "yuv420p", "-c:a", "copy", str(tmp)], stdin=subprocess.PIPE)
    n, nb = 0, w * h * 3
    while True:
        b = dec.stdout.read(nb)
        if len(b) < nb:
            break
        x = np.frombuffer(b, np.uint8).reshape(h, w, 3)
        for f0, f1 in ven:
            if f0 <= n < f1:
                k = min(1.0, (n - f0 + 1) / a.rampa)
                if a.salida:            # 27-10: vuelve lineal en los últimos `salida` cuadros (T1 ya sale normal)
                    k = min(k, (f1 - n) / (a.salida + 1))
                s = a.sigma * k
                y = cv2.GaussianBlur(x, (0, 0), s) if s > 0.3 else x
                x = np.clip(y.astype(np.float32) * (1 - (1 - a.oscuro) * k), 0, 255).astype(np.uint8)
                break
        enc.stdin.write(x.tobytes())
        n += 1
    enc.stdin.close()
    enc.wait()
    dec.wait()
    if enc.returncode:
        sys.exit("ERROR ffmpeg")
    shutil.move(str(tmp), str(av))
    # 24-10: deja anotado QUÉ se aplicó para que `texto_vs_cara_final` y `capa_vs_persona` no cuenten el texto eventual encima de esta
    # placa (cara ilegible) como «texto sobre la cara». Cada corrida parte de la copia previa (no apila): el json es EXACTAMENTE el
    # conjunto de esta corrida. Si después un rebuild pisa av_nosubs, el json queda colgado y los gates lo ignoran (miden el video).
    js = edit / "_desenfoque.json"
    d = {"tramos": [[t0, t1] for t0, t1 in a.tramo], "sigma": a.sigma, "oscuro": a.oscuro, "rampa": a.rampa}
    if a.salida:
        d["salida"] = a.salida
    if a.sigma <= 0.3:           # 27-10: sólo oscurece → la cara se LEE; desenfoque_ventanas no lo cuenta como cara ilegible
        d["solo_oscurece"] = True
    js.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("OK ->", av, "· anotado", js.name)


if __name__ == "__main__":
    main()
