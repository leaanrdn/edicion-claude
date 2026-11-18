# -*- coding: utf-8 -*-
"""test_letterbox_liso.py — 17-11 (XCEPTION «edicion» 26, decisión D10 de Leandro): el LETTERBOX puede ir con BARRAS LISAS
(borde ventana↔barra RECTO, sin degradé) con `--difuminado 0`. Antes `grad[-0:]` era la columna entera y le asignaba un array
vacío → ValueError de broadcast. SÓLO el letterbox: el split 50/50 y el collage siguen con degradé (gate `costura_degrade`).
Forma copiada de test_cards_detras_cuadros.py (fixture lavfi en tmp + `--script`).

    python -P scripts/verificar/test_letterbox_liso.py [--script <letterbox.py>]   (exit 0 = pasa)

Casos, para letterbox.py Y letterbox_sin_cita.py (comparten `degrade_ventana`):
 1. `--difuminado 0` corre (barras negras y blancas) y el salto ventana↔barra, arriba y abajo, cae en ≤ 1 px: la fila de
    afuera = color de la barra y la de adentro = el video (±8 niveles); `_letterbox.json` registra `difuminado: 0`.
 2. Discrimina: con el default (130) la fila 20 px adentro de la ventana sigue lejos del video (hay degradé).
 3. `--difuminado -5` → corta con «ERROR:» (no traceback).
 4. GOLDEN: default y `--barras negras` = cuadros idénticos (`-f framemd5`) y el mismo `_letterbox.json` (salvo av_mtime_ns)
    que `scripts/componer/_viejos/<script>.antes-xc-1711.py` (la copia de antes del cambio; sin ella se avisa y no se mide).
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
COMP = EDIC / "scripts" / "componer"
SCRIPTS = ([Path(sys.argv[sys.argv.index("--script") + 1])] if "--script" in sys.argv
           else [COMP / "letterbox.py", COMP / "letterbox_sin_cita.py"])
FUENTE = EDIC / "fonts" / "Poppins" / "Poppins-Bold.ttf"
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
W, H, WY, WH = 1080, 1920, 430, 1100
WB = WY + WH
fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def ff(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True, creationflags=NO_WINDOW)


def fixture(dst, fuente_lavfi):
    ff("-f", "lavfi", "-i", f"{fuente_lavfi}:s={W}x{H}:d=1:r=30", "-f", "lavfi", "-i", "sine=d=1",
       "-c:v", "libx264", "-preset", "ultrafast", "-crf", "10", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(dst))


def correr(script, base, args):
    """copia `base` a un edit/ nuevo, corre el script y devuelve (rc, salida, edit)."""
    e = Path(tempfile.mkdtemp(prefix="test_lb_liso_")) / "edit"
    e.mkdir()
    shutil.copy2(base, e / "av_nosubs.mp4")
    cita = ["--cita", "Por esto el 99% de las marcas NO escalan", "--fuente", str(FUENTE)]
    if script.stem.startswith("letterbox_sin_cita"):
        cita = []
    r = subprocess.run([sys.executable, "-P", str(script), str(e), *cita, *args], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", creationflags=NO_WINDOW)
    return r.returncode, (r.stdout + r.stderr).strip(), e


def perfil(video, t=0.5):
    """media por fila (gris, columnas 100-980) del cuadro en t."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-pix_fmt", "gray",
                          "-f", "rawvideo", "-"], capture_output=True, creationflags=NO_WINDOW).stdout
    return np.frombuffer(raw[:W * H], np.uint8).reshape(H, W)[:, 100:980].astype(np.float32).mean(axis=1)


def framemd5(video):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-map", "0", "-f", "framemd5", "-"], capture_output=True,
                       text=True, creationflags=NO_WINDOW)
    return [x for x in r.stdout.splitlines() if x and not x.startswith("#")]


def meta(e):
    d = json.loads((e / "_letterbox.json").read_text(encoding="utf-8"))
    d.pop("av_mtime_ns", None)
    return d


def limpiar(e):
    shutil.rmtree(e.parent, ignore_errors=True)


T = Path(tempfile.mkdtemp(prefix="test_lb_liso_base_"))
try:
    gris, varia = T / "gris.mp4", T / "varia.mp4"
    fixture(gris, "color=c=gray")          # video plano 128: el borde se mide limpio
    fixture(varia, "testsrc2=r=30")        # contenido con detalle y movimiento: para el golden
    for sc in SCRIPTS:
        nom = sc.stem
        # 1. --difuminado 0 = barras lisas
        for barras, fondo in (("negras", 0.0), ("blancas", 255.0)):
            rc, out, e = correr(sc, gris, ["--difuminado", "0", "--barras", barras])
            chk(f"{nom} --difuminado 0 --barras {barras}: corre", rc == 0, out[-300:])
            if rc == 0:
                p = perfil(e / "av_nosubs.mp4")
                vid = float(p[WY + WH // 2])
                bordes = {"arriba afuera (y=%d)" % (WY - 1): (p[WY - 1], fondo), "arriba adentro (y=%d)" % WY: (p[WY], vid),
                          "abajo adentro (y=%d)" % (WB - 1): (p[WB - 1], vid), "abajo afuera (y=%d)" % WB: (p[WB], fondo)}
                malos = {k: round(float(v), 1) for k, (v, ref) in bordes.items() if abs(v - ref) > 8}
                chk(f"{nom} liso {barras}: salto ventana↔barra en ≤ 1 px (video {vid:.0f}, barra {fondo:.0f})", not malos,
                    f"filas fuera de ±8: {malos}")
                chk(f"{nom} liso {barras}: _letterbox.json difuminado = 0", meta(e).get("difuminado") == 0, meta(e).get("difuminado"))
            limpiar(e)
        # 2. el default sigue degradado (el medidor discrimina)
        rc, out, e = correr(sc, gris, ["--barras", "negras"])
        if rc == 0:
            p = perfil(e / "av_nosubs.mp4")
            vid = float(p[WY + WH // 2])
            chk(f"{nom} default (130): hay degradé (y=WY+20 lejos del video)", abs(p[WY + 20] - vid) >= 30,
                f"p={p[WY + 20]:.0f} video={vid:.0f}")
        else:
            chk(f"{nom} default corre", False, out[-300:])
        limpiar(e)
        # 3. negativo = error claro
        rc, out, e = correr(sc, gris, ["--difuminado", "-5"])
        chk(f"{nom} --difuminado -5: «ERROR:» claro", rc != 0 and "ERROR:" in out and "Traceback" not in out, out[-200:])
        limpiar(e)
        # 4. golden contra la copia de antes del cambio
        viejo = sc.parent / "_viejos" / f"{nom}.antes-xc-1711.py"
        if not viejo.exists():
            print(f"AVISO {nom}: sin {viejo.name}, golden no medido")
            continue
        for args in ([], ["--barras", "negras"]):
            r0, o0, e0 = correr(viejo, varia, args)
            r1, o1, e1 = correr(sc, varia, args)
            ok = r0 == 0 and r1 == 0
            chk(f"{nom} golden {args or 'default'}: cuadros idénticos (framemd5)",
                ok and framemd5(e0 / "av_nosubs.mp4") == framemd5(e1 / "av_nosubs.mp4"), (o0 + o1)[-300:])
            chk(f"{nom} golden {args or 'default'}: mismo _letterbox.json", ok and meta(e0) == meta(e1))
            limpiar(e0)
            limpiar(e1)
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
