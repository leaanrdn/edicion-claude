# -*- coding: utf-8 -*-
"""test_kenburns_insert.py — 17-11 (XCEPTION «edicion», P5a KENBURNS-INSERT, técnica I05): el insert de IMAGEN a pantalla
completa (`insert_pantalla_completa.py`) puede llevar el zoom lento Ken Burns con `"kenburns": 1.08` en el spec (o
`--kenburns 1.08` para todos): entra en corte seco a 1,00 y llega LINEAL a la escala final en el ÚLTIMO cuadro del insert.
Sin la clave sale idéntico a antes. Forma copiada de test_letterbox_liso.py (fixture lavfi en tmp + `--script` + golden contra
`_viejos/<script>.antes-xc-1711.py`).

    python -P scripts/verificar/test_kenburns_insert.py [--script <insert_pantalla_completa.py>]   (exit 0 = pasa)

Medición sobre los CUADROS: la imagen patrón es 1080x1920 negra con un cuadrado blanco de 400 px centrado; el ancho (fila 960)
y el alto (columna 540) del blanco / 400 = escala del cuadro. La base es gris 128: el insert está en un cuadro si la esquina es negra.
 1. `"kenburns": 1.08`, t0 0,5 → t1 3,5 (en la grilla): insert en los cuadros 15..105 (91 = los mismos que el insert fijo), escala
    1,000 en el 15, 1,040 en el 60 (lineal), 1,080 ± 0,005 en el 105, nunca baja.
 2. t0 0,51 → t1 3,49 (fuera de la grilla): cuadros 16..104, 1,000 → 1,080 ± 0,005.
 3. `--kenburns 1.06` global (spec sin clave) → 1,060 ± 0,005 al final · `"kenburns": true` → 1,08 (el default medido de I05).
 4. Errores claros (rc ≠ 0, «!!», sin Traceback): kenburns sobre un VIDEO · kenburns 0,9 (tiene que ser la escala FINAL > 1).
 5. GOLDEN: sin la clave (imagen cover, imagen placa, video) y con `"kenburns": false` → cuadros idénticos (`-f framemd5`) a la
    copia de antes del cambio (sin ella se avisa y no se mide).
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
SCRIPT = (Path(sys.argv[sys.argv.index("--script") + 1]) if "--script" in sys.argv
          else COMP / "insert_pantalla_completa.py")
VIEJO = COMP / "_viejos" / "insert_pantalla_completa.antes-xc-1711.py"
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
W, H, FPS, LADO = 1080, 1920, 30, 400
TOL = 0.005
fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def ff(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True, creationflags=NO_WINDOW)


def base(dst, fuente_lavfi, d=4):
    ff("-f", "lavfi", "-i", f"{fuente_lavfi}s={W}x{H}:d={d}:r={FPS}", "-f", "lavfi", "-i", f"sine=d={d}",
       "-c:v", "libx264", "-preset", "ultrafast", "-crf", "10", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(dst))


def patron(dst):
    from PIL import Image, ImageDraw
    im = Image.new("RGB", (W, H), (0, 0, 0))
    a = (W - LADO) // 2, (H - LADO) // 2
    ImageDraw.Draw(im).rectangle([a[0], a[1], a[0] + LADO - 1, a[1] + LADO - 1], fill=(255, 255, 255))
    im.save(dst)


def correr(script, video_base, specs, args=()):
    """copia la base a un edit/ nuevo, escribe specs.json, corre el script → (rc, salida, mp4 de salida)."""
    e = Path(tempfile.mkdtemp(prefix="test_kb_")) / "edit"
    e.mkdir()
    shutil.copy2(video_base, e / "av_nosubs.mp4")
    sp = e.parent / "specs.json"
    sp.write_text(json.dumps(specs), encoding="utf-8")
    r = subprocess.run([sys.executable, "-P", str(script), str(e), str(sp), *args], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", creationflags=NO_WINDOW)
    return r.returncode, (r.stdout + r.stderr).strip(), e / "av_nosubs_coninsert.mp4"


def cuadros_gris(video):
    """de a UN cuadro gris por vez (sin cargar el video entero: con 2 GB juntos la RAM compartida se cae)."""
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(video), "-pix_fmt", "gray", "-f", "rawvideo", "-"],
                         stdout=subprocess.PIPE, creationflags=NO_WINDOW)
    try:
        while True:
            b = p.stdout.read(W * H)
            if len(b) < W * H:
                break
            yield np.frombuffer(b, np.uint8).reshape(H, W)
    finally:
        p.stdout.close()
        p.wait()


def medir(video):
    """{cuadro: escala} de los cuadros donde está el insert (esquina negra sobre base gris)."""
    out = {}
    for k, fr in enumerate(cuadros_gris(video)):
        if fr[40:120, 40:120].mean() > 40:          # gris 128 = base, sin insert
            continue
        ancho = (fr[H // 2, 150:W - 150].astype(np.float64) / 255).sum()
        alto = (fr[300:H - 300, W // 2].astype(np.float64) / 255).sum()
        out[k] = (ancho + alto) / 2 / LADO
    return out


def framemd5(video):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-map", "0", "-f", "framemd5", "-"], capture_output=True,
                       text=True, creationflags=NO_WINDOW)
    return [x for x in r.stdout.splitlines() if x and not x.startswith("#")]


def limpiar(mp4):
    shutil.rmtree(Path(mp4).parent.parent, ignore_errors=True)


def caso_kb(nombre, specs, args, k0, k1, final):
    rc, out, mp4 = correr(SCRIPT, gris, specs, args)
    chk(f"{nombre}: corre", rc == 0, out[-300:])
    if rc:
        return
    m = medir(mp4)
    ks = sorted(m)
    chk(f"{nombre}: insert en los cuadros {k0}..{k1} ({k1 - k0 + 1}, duración exacta)", ks == list(range(k0, k1 + 1)),
        f"vino {ks[:1]}..{ks[-1:]} ({len(ks)})")
    if ks:
        e0, e1 = m[ks[0]], m[ks[-1]]
        mid = ks[len(ks) // 2]
        esperado_mid = 1 + (final - 1) * (mid - ks[0]) / max(1, ks[-1] - ks[0])
        chk(f"{nombre}: 1.er cuadro escala 1,000 ± {TOL} (entra en corte seco)", abs(e0 - 1) <= TOL, f"{e0:.4f}")
        chk(f"{nombre}: último cuadro escala {final:.3f} ± {TOL}", abs(e1 - final) <= TOL, f"{e1:.4f}")
        chk(f"{nombre}: cuadro {mid} escala {esperado_mid:.3f} ± {TOL} (lineal)", abs(m[mid] - esperado_mid) <= TOL,
            f"{m[mid]:.4f}")
        bajadas = [k for a, k in zip(ks, ks[1:]) if m[k] < m[a] - 0.001]
        chk(f"{nombre}: la escala nunca baja", not bajadas, f"baja en {bajadas[:5]}")
    limpiar(mp4)


T = Path(tempfile.mkdtemp(prefix="test_kb_base_"))
try:
    gris, varia = T / "gris.mp4", T / "varia.mp4"
    base(gris, "color=c=gray:")
    base(varia, "testsrc2=")
    pat, foto, clip = T / "patron.png", T / "foto.png", T / "clip.mp4"
    patron(pat)
    ff("-f", "lavfi", "-i", "testsrc2=s=1280x720:d=1", "-frames:v", "1", str(foto))       # NO 9:16 (cover recorta / placa)
    ff("-f", "lavfi", "-i", f"testsrc2=s=720x1280:d=2:r={FPS}", "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt",
       "yuv420p", str(clip))

    # 1-3. Ken Burns medido sobre los cuadros
    caso_kb("kenburns 1.08 en la grilla", [{"src": str(pat), "t0": 0.5, "t1": 3.5, "kenburns": 1.08}], (), 15, 105, 1.08)
    caso_kb("kenburns 1.08 fuera de la grilla", [{"src": str(pat), "t0": 0.51, "t1": 3.49, "kenburns": 1.08}], (), 16, 104,
            1.08)
    caso_kb("--kenburns 1.06 global", [{"src": str(pat), "t0": 0.5, "t1": 3.5}], ("--kenburns", "1.06"), 15, 105, 1.06)
    caso_kb("kenburns true = 1.08", [{"src": str(pat), "t0": 1.0, "t1": 3.0, "kenburns": True}], (), 30, 90, 1.08)

    # 4. errores claros
    for nom, sp in (("kenburns sobre VIDEO", [{"src": str(clip), "t0": 0.5, "t1": 1.5, "kenburns": 1.08}]),
                    ("kenburns 0.9", [{"src": str(pat), "t0": 0.5, "t1": 1.5, "kenburns": 0.9}])):
        rc, out, mp4 = correr(SCRIPT, gris, sp)
        chk(f"{nom}: error claro («!!», rc ≠ 0, sin Traceback)", rc != 0 and "!!" in out and "Traceback" not in out,
            f"rc {rc}: {out[-200:]}")
        limpiar(mp4)

    # 5. golden contra la copia de antes del cambio
    if not VIEJO.exists():
        print(f"AVISO: sin {VIEJO.name}, golden no medido")
    else:
        for nom, sp, args in (
                ("imagen cover", [{"src": str(foto), "t0": 0.5, "t1": 2.0}], ()),
                ("imagen placa", [{"src": str(foto), "t0": 1.0, "t1": 2.5}], ("--modo", "placa")),
                ("video + imagen", [{"src": str(clip), "t0": 0.2, "t1": 1.4}, {"src": str(foto), "t0": 2.0, "t1": 3.3}], ()),
                ("kenburns false", [{"src": str(foto), "t0": 0.5, "t1": 2.0, "kenburns": False}], ())):
            r0, o0, m0 = correr(VIEJO, varia, sp, args)
            r1, o1, m1 = correr(SCRIPT, varia, sp, args)
            ok = r0 == 0 and r1 == 0
            chk(f"golden {nom}: cuadros idénticos (framemd5)", ok and framemd5(m0) == framemd5(m1), (o0 + o1)[-300:])
            limpiar(m0)
            limpiar(m1)
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
