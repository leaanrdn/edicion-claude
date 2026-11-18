# -*- coding: utf-8 -*-
"""test_letterbox_liso.py — 17-11 (XCEPTION «edicion» 26, decisión D10 de Leandro): el LETTERBOX puede ir con BARRAS LISAS
(borde ventana↔barra RECTO, sin degradé) con `--difuminado 0`. Antes `grad[-0:]` era la columna entera y le asignaba un array
vacío → ValueError de broadcast. SÓLO el letterbox: el split 50/50 y el collage siguen con degradé (gate `costura_degrade`).
17-11 tarde (Leandro: «se ve feo el letter box, que sea 1x1 el recuadro sin barras» · «Las tres. Cada una es una variante»;
reglas/FOUNDER-GRABACION-REAL.md § Formato LETTERBOX): `--formato 1x1` = RECUADRO 1080×1080 al centro (y 420–1500), borde recto,
y `--fondo negro|blanco|desenfocado` (`--barras blancas|negras` queda como alias de blanco|negro).
Forma copiada de test_cards_detras_cuadros.py (fixture lavfi en tmp + `--script`).

    python -P scripts/verificar/test_letterbox_liso.py [--script <letterbox.py>]   (exit 0 = pasa)

Casos, para letterbox.py Y letterbox_sin_cita.py (comparten `degrade_ventana`, `ventana`, `componer` y el resolver de formato):
 1. `--difuminado 0` corre (barras negras y blancas) y el salto ventana↔barra, arriba y abajo, cae en ≤ 1 px: la fila de
    afuera = color de la barra y la de adentro = el video (±8 niveles); `_letterbox.json` registra `difuminado: 0`.
 2. Discrimina: con el default (130) la fila 20 px adentro de la ventana sigue lejos del video (hay degradé).
 3. `--difuminado -5` → corta con «ERROR:» (no traceback).
 4. GOLDEN: default y `--barras negras` = cuadros idénticos (`-f framemd5`) y el mismo `_letterbox.json` (salvo av_mtime_ns)
    que `scripts/componer/_viejos/<script>.antes-xc-1711.py` (la copia de antes del cambio; sin ella se avisa y no se mide).
 5. 1:1 con cada fondo, sobre un gris con 4 COLUMNAS NEGRAS + 1 gris oscura de transición a cada costado (como trae el
    material de H75: el borde del filete viene antialiaseado): la ventana mide
    1080×1080 en y 420–1500 (filas 419/1500 = fondo, 420/1499 = video, ±8), el filete de los costados NO se ve dentro del
    recuadro (columnas 0-3 ≈ video) y `_letterbox.json` guarda formato, fondo, barras (blancas|negras|desenfocadas), 420/1080/0
    y `lados_negros_px` = 4 (`recorte_lados_px` = 5).
 6. DESENFOCADO sobre contenido con detalle (testsrc2): afuera del recuadro NO es plano (desvío > 2 niveles) y su media es
    ≤ 0,6 de la del cuadro original en la misma zona; con cita (letterbox.py), contraste medido ≥ 4,5 en el json.
 7. Titular SIN comillas en 1:1: «…» y "…" se sacan (el json guarda el texto que se ve).
 8. Alias: `--fondo negro` = `--barras negras` cuadro a cuadro; `--barras blancas --fondo negro` y `--formato 1x1
    --ventana-y 430` cortan con «ERROR:».
 9. crop-y en 1:1: sin cara medible cae al 330 de siempre y lo dice (`crop_y_fuente`); `--crop-y` explícito se respeta.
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
Q_Y, Q_H = 420, 1080          # recuadro 1:1 (17-11)
Q_B = Q_Y + Q_H               # 1500
CITA = "Por esto el 99% de las marcas NO escalan"
fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def ff(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True, creationflags=NO_WINDOW)


def fixture(dst, fuente_lavfi, vf=None):
    ff("-f", "lavfi", "-i", f"{fuente_lavfi}:s={W}x{H}:d=1:r=30", "-f", "lavfi", "-i", "sine=d=1",
       *(["-vf", vf] if vf else []),
       "-c:v", "libx264", "-preset", "ultrafast", "-crf", "10", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(dst))


def correr(script, base, args, cita=CITA):
    """copia `base` a un edit/ nuevo, corre el script y devuelve (rc, salida, edit)."""
    e = Path(tempfile.mkdtemp(prefix="test_lb_liso_")) / "edit"
    e.mkdir()
    shutil.copy2(base, e / "av_nosubs.mp4")
    cita = ["--cita", cita, "--fuente", str(FUENTE)]
    if script.stem.startswith("letterbox_sin_cita"):
        cita = []
    r = subprocess.run([sys.executable, "-P", str(script), str(e), *cita, *args], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", creationflags=NO_WINDOW)
    return r.returncode, (r.stdout + r.stderr).strip(), e


def cuadro(video, t=0.5):
    """cuadro gris (H, W) float32 en t."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-pix_fmt", "gray",
                          "-f", "rawvideo", "-"], capture_output=True, creationflags=NO_WINDOW).stdout
    return np.frombuffer(raw[:W * H], np.uint8).reshape(H, W).astype(np.float32)


def perfil(video, t=0.5):
    """media por fila (gris, columnas 100-980) del cuadro en t."""
    return cuadro(video, t)[:, 100:980].mean(axis=1)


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


def error_claro(rc, out):
    return rc != 0 and "ERROR:" in out and "Traceback" not in out


T = Path(tempfile.mkdtemp(prefix="test_lb_liso_base_"))
try:
    gris, varia, filete = T / "gris.mp4", T / "varia.mp4", T / "filete.mp4"
    fixture(gris, "color=c=gray")          # video plano 128: el borde se mide limpio
    fixture(varia, "testsrc2=r=30")        # contenido con detalle y movimiento: para el golden
    fixture(filete, "color=c=gray",        # gris con 4 columnas negras + 1 de transición a cada costado (como H75)
            "drawbox=x=0:y=0:w=4:h=ih:color=black:t=fill,drawbox=x=iw-4:y=0:w=4:h=ih:color=black:t=fill,"
            "drawbox=x=4:y=0:w=1:h=ih:color=0x505050:t=fill,drawbox=x=iw-5:y=0:w=1:h=ih:color=0x505050:t=fill")
    for sc in SCRIPTS:
        nom = sc.stem
        con_cita = not nom.startswith("letterbox_sin_cita")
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
        chk(f"{nom} --difuminado -5: «ERROR:» claro", error_claro(rc, out), out[-200:])
        limpiar(e)
        # 5. recuadro 1:1 con cada fondo (sobre el gris con filete a los costados)
        for fondo, barras_json in (("negro", "negras"), ("blanco", "blancas"), ("desenfocado", "desenfocadas")):
            rc, out, e = correr(sc, filete, ["--formato", "1x1", "--fondo", fondo])
            chk(f"{nom} 1x1 --fondo {fondo}: corre", rc == 0, out[-300:])
            if rc == 0:
                c = cuadro(e / "av_nosubs.mp4")
                p = c[:, 100:980].mean(axis=1)
                vid = float(p[Q_Y + Q_H // 2])
                ref = {"negro": 0.0, "blanco": 255.0}.get(fondo, float(p[Q_B + 200]))
                if fondo == "desenfocado":
                    chk(f"{nom} 1x1 desenfocado: el fondo se distingue del recuadro (oscurecido)", vid - ref >= 30,
                        f"video {vid:.0f} fondo {ref:.0f}")
                bordes = {"arriba afuera (y=%d)" % (Q_Y - 1): (p[Q_Y - 1], ref), "arriba adentro (y=%d)" % Q_Y: (p[Q_Y], vid),
                          "abajo adentro (y=%d)" % (Q_B - 1): (p[Q_B - 1], vid), "abajo afuera (y=%d)" % Q_B: (p[Q_B], ref)}
                malos = {k: round(float(v), 1) for k, (v, r) in bordes.items() if abs(v - r) > 8}
                chk(f"{nom} 1x1 {fondo}: recuadro 1080×1080 en y 420–1500, borde recto (video {vid:.0f}, fondo {ref:.0f})",
                    not malos, f"filas fuera de ±8: {malos}")
                lados = [float(c[Q_Y + 50:Q_B - 50, x].mean()) for x in (0, 1, 2, 3, W - 4, W - 3, W - 2, W - 1)]
                chk(f"{nom} 1x1 {fondo}: sin filete negro a los costados del recuadro", min(lados) >= vid - 12,
                    f"columnas 0-3/1076-1079 = {[round(x) for x in lados]} vs video {vid:.0f}")
                m = meta(e)
                esperado = {"formato": "1x1", "fondo": fondo, "barras": barras_json, "ventana_y": Q_Y, "ventana_alto": Q_H,
                            "difuminado": 0, "lados_negros_px": 4, "recorte_lados_px": 5}
                malos = {k: m.get(k) for k, v in esperado.items() if m.get(k) != v}
                chk(f"{nom} 1x1 {fondo}: _letterbox.json guarda formato/fondo/geometría/lados", not malos, malos)
            limpiar(e)
        # 6. desenfocado sobre contenido: no plano y oscurecido
        rc, out, e = correr(sc, varia, ["--formato", "1x1", "--fondo", "desenfocado"])
        chk(f"{nom} 1x1 desenfocado (testsrc2): corre", rc == 0, out[-300:])
        if rc == 0:
            c, o = cuadro(e / "av_nosubs.mp4"), cuadro(varia)
            zona = np.r_[0:100, Q_B:H]          # afuera del recuadro y lejos de la cita (centrada en y≈210)
            sd, med, med0 = float(c[zona].std()), float(c[zona].mean()), float(o[zona].mean())
            chk(f"{nom} desenfocado: afuera del recuadro NO es plano (desvío {sd:.1f})", sd > 2, f"desvío {sd:.2f}")
            chk(f"{nom} desenfocado: media afuera ≤ 0,6 de la del original ({med:.0f} vs {med0:.0f} = {med / med0:.2f})",
                med <= 0.6 * med0, f"{med:.1f} / {med0:.1f}")
            if con_cita:
                cm = meta(e).get("contraste_medido")
                chk(f"{nom} desenfocado: titular blanco con contraste medido ≥ 4,5 ({cm})", isinstance(cm, (int, float)) and cm >= 4.5,
                    meta(e).get("contraste"))
        limpiar(e)
        # 7. titular sin comillas (sólo donde hay titular)
        if con_cita:
            for conq in (f"«{CITA}»", f"\"{CITA}\"", f"“{CITA}”"):
                rc, out, e = correr(sc, gris, ["--formato", "1x1", "--fondo", "negro"], cita=conq)
                chk(f"{nom} 1x1 cita {conq[0]}…{conq[-1]}: sale sin comillas", rc == 0 and meta(e).get("cita") == CITA,
                    out[-200:] if rc else meta(e).get("cita"))
                limpiar(e)
        # 8. alias y choques
        r0, o0, e0 = correr(sc, varia, ["--barras", "negras"])
        r1, o1, e1 = correr(sc, varia, ["--fondo", "negro"])
        chk(f"{nom} alias: --fondo negro = --barras negras (framemd5)",
            r0 == 0 and r1 == 0 and framemd5(e0 / "av_nosubs.mp4") == framemd5(e1 / "av_nosubs.mp4"), (o0 + o1)[-300:])
        limpiar(e0)
        limpiar(e1)
        rc, out, e = correr(sc, gris, ["--barras", "blancas", "--fondo", "negro"])
        chk(f"{nom} --barras blancas --fondo negro: «ERROR:» claro", error_claro(rc, out), out[-200:])
        limpiar(e)
        rc, out, e = correr(sc, gris, ["--formato", "1x1", "--ventana-y", "430"])
        chk(f"{nom} --formato 1x1 --ventana-y 430: «ERROR:» claro", error_claro(rc, out), out[-200:])
        limpiar(e)
        # 9. crop-y en 1:1
        rc, out, e = correr(sc, gris, ["--formato", "1x1", "--fondo", "blanco"])
        m = meta(e) if rc == 0 else {}
        chk(f"{nom} 1x1 sin cara medible: crop_y 330 y lo dice", m.get("crop_y") == 330 and "default" in str(m.get("crop_y_fuente")),
            {k: m.get(k) for k in ("crop_y", "crop_y_fuente")} if rc == 0 else out[-200:])
        limpiar(e)
        rc, out, e = correr(sc, gris, ["--formato", "1x1", "--fondo", "blanco", "--crop-y", "200"])
        chk(f"{nom} 1x1 --crop-y 200 explícito: se respeta", rc == 0 and meta(e).get("crop_y") == 200, out[-200:])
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
