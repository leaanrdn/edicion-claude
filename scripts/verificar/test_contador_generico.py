# -*- coding: utf-8 -*-
"""test_contador_generico.py — XCEPTION 17-11, paquete P8 CONTADOR-GENÉRICO (técnicas E03 · A08 de
`_recursos-xception/CATALOGO-Y-PLAN.md`): `contador_placa.py` cuenta una SECUENCIA de valores reales (`--valores`, salto SECO
cada `--cadencia` s, sin easing), con INSIGNIA roja que entra con el pop de `entradas.json` (`overlay_resorte`, leído por
`scripts/comun/entradas.py`, nunca copiado) 0,07 s después del último cambio (o de cada uno), ANILLO que se dibuja desde las
12 h en ≈2 s alrededor del número, y salida `--alfa` (.mov ProRes 4444) para pegarlo sobre el a-roll con `overlay_alfa.py`.
Forma copiada de `test_contador_placa.py` (render real en tmp, medir los cuadros decodificados) y del GOLDEN de
`test_entradas_texto.py` § 5 (la copia `_viejos/*.antes-xc-1711.py` corre con el mismo `__file__` y se compara byte a byte).

Uso: python -P scripts/verificar/test_contador_generico.py   (exit 0 = pasa; renderiza ~10 s de video en tmp, ~1 min)

Casos: (0) ANTES: la copia vieja NO acepta --valores · (1) GOLDEN: sin flags nuevos, mp4 + framemd5 + tira/cuadros PNG +
stdout byte-iguales y sidecar igual salvo «fecha» · (2) --valores: cada valor en SU ventana de cuadros (cambio en un solo
cuadro, quieto entre cambios) y el texto de la ventana = render de referencia del mismo valor · (3) --insignia: nada rojo
antes de último cambio + 0,07 s, pop de los cuadros de `overlay_resorte` con sobrepaso, quieta después; `cada` re-entra en
cada cambio · (4) --anillo: arranca a las 12 h, horario, ≈25 % a 0,5 s, ≈50 % a 1 s, completo a 2 s · (5) --alfa: .mov
ProRes 4444 con alfa (esquina 0, número opaco) · (6) errores: valor con separador de miles, insignia con contraste < 4,5,
sin --pregunta ni --valores, tramo > tope."""
import json
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
from comun import entradas as EN  # noqa: E402

SCRIPT = REPO / "scripts" / "componer" / "contador_placa.py"
VIEJO = REPO / "scripts" / "componer" / "_viejos" / "contador_placa.antes-xc-1711.py"
NOW = 0x08000000 if sys.platform == "win32" else 0
CORRER_VIEJO = ("import sys; v, real = sys.argv[1], sys.argv[2]; sys.argv = [real] + sys.argv[3:]; "
                "g = {'__name__': '__main__', '__file__': real}; "
                "exec(compile(open(v, encoding='utf-8').read(), real, 'exec'), g)")
fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def correr(*args, viejo=False):
    cmd = ([sys.executable, "-P", "-c", CORRER_VIEJO, str(VIEJO), str(SCRIPT)] if viejo
           else [sys.executable, "-P", str(SCRIPT)]) + [str(x) for x in args]
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=NOW)


def cuadros(vid, alfa=False):
    """todos los cuadros decodificados (RGB, o RGBA con --alfa) como array (n, h, w, c)."""
    fmt, c = ("rgba", 4) if alfa else ("rgb24", 3)
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(vid), "-f", "rawvideo", "-pix_fmt", fmt, "-"],
                       capture_output=True, creationflags=NOW)
    a = np.frombuffer(r.stdout, np.uint8)
    return a.reshape(-1, 1920, 1080, c)


def framemd5(vid):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(vid), "-f", "framemd5", "-"], capture_output=True, text=True,
                       creationflags=NOW)
    return [ln for ln in r.stdout.splitlines() if not ln.startswith("#")]


def side(vid):
    p = Path(str(vid) + ".json")
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def cerca(im, hexcol, tol=40):
    c = np.array([int(hexcol.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)])
    return (np.abs(im[..., :3].astype(int) - c).max(-1) < tol)


def rojizo(im):
    """píxeles con tinte rojo (R − max(G, B) > 20): ve la píldora también semitransparente (1.er cuadro del pop, alfa ≈0,2
    sobre el fondo oscuro); la cifra blanca y su antialias son neutros."""
    x = im[..., :3].astype(int)
    return (x[..., 0] - np.maximum(x[..., 1], x[..., 2])) > 20


def lum(h):
    c = [int(h.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def wcag(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


tmp = Path(tempfile.mkdtemp(prefix="test_contador_generico_"))
try:
    # ── (0) ANTES: la copia vieja no conoce --valores ──
    r = correr("--out", tmp / "v0" / "x-contador.mp4", "--tramos", "0@0.5", "--valores", "87,214", "--cadencia", "0.25",
               viejo=True)
    chk("(0) ANTES: la copia vieja NO acepta --valores (argparse)", r.returncode != 0 and not (tmp / "v0").exists(),
        r.stderr[-200:])

    # ── (1) GOLDEN: sin flags nuevos = byte-igual a la copia vieja ──
    GOLD = [("2 tramos + pregunta", ["--tramos", "0@0.5,0.5@1.1", "--pregunta", "0.8", "--cola", "0.1"]),
            ("escalas/curva/y + tira + cuadros", ["--tramos", "0.3@1.2,1.2@2.0", "--pregunta", "1.7", "--hasta-cifra", "5000",
                                                  "--curva", "1.5", "--escalas", "1,1.3", "--y", "600", "--tira", "{d}/t.png",
                                                  "--cuadros", "{d}/c", "--tira-t", "0.4,1.0,1.5,1.9"])]
    for nom, args in GOLD:
        res = {}
        for cual in ("viejo", "nuevo"):
            d = tmp / "g" / cual
            out = d / "x-contador.mp4"
            r = correr("--out", out, *[a.replace("{d}", str(d)) for a in args], viejo=(cual == "viejo"))
            mp4s = sorted(d.glob("*.mp4"))
            pngs = sorted(d.rglob("*.png"))
            res[cual] = {"rc": r.returncode, "stdout": r.stdout.replace(str(d), "<d>"),
                         "mp4": {m.name: m.read_bytes() for m in mp4s}, "fmd5": {m.name: framemd5(m) for m in mp4s},
                         "png": {str(p.relative_to(d)): p.read_bytes() for p in pngs},
                         "side": {m.name: {k: v for k, v in side(m).items() if k not in ("fecha",)} for m in mp4s}}
        v, n = res["viejo"], res["nuevo"]
        chk(f"(1) GOLDEN «{nom}»: rc {v['rc']}/{n['rc']}, {len(v['mp4'])} mp4 con framemd5 iguales",
            v["rc"] == n["rc"] == 0 and len(v["mp4"]) == 2 and v["fmd5"] == n["fmd5"], (v["rc"], n["rc"]))
        chk(f"(1) GOLDEN «{nom}»: mp4 byte-iguales · PNG byte-iguales ({len(v['png'])}) · sidecar igual salvo fecha · stdout igual",
            v["mp4"] == n["mp4"] and v["png"] == n["png"] and v["side"] == n["side"] and v["stdout"] == n["stdout"],
            [k for k in ("mp4", "png", "side", "stdout") if v[k] != n[k]])

    # ── (2) --valores: cada valor en su ventana, salto seco ──
    VAL = [87, 214, 431, 768, 1240, 2380]
    CAD = 0.25
    d = tmp / "val"
    r = correr("--out", d / "x-contador.mp4", "--tramos", "0@1.6", "--cola", "0", "--valores", ",".join(map(str, VAL)),
               "--cadencia", CAD, "--animar-valores", "seco")       # v2 (17-11): rodar es el default; acá se mide el seco
    mp4 = d / "x-contador-k1.mp4"
    chk("(2) --valores renderiza", r.returncode == 0 and mp4.exists(), (r.stdout + r.stderr)[-400:])
    if mp4.exists():
        F = cuadros(mp4)
        esperados = sorted({math.ceil(i * CAD * 30 - 1e-6) for i in range(1, len(VAL))})   # 8, 15, 23, 30, 38
        cambios = [f for f in range(1, len(F)) if int((np.abs(F[f].astype(int) - F[f - 1].astype(int)) > 60).sum()) > 400]
        chk(f"(2) cambia SÓLO en los cuadros esperados {esperados} (seco, sin easing)", cambios == esperados, str(cambios))
        s = side(mp4)
        chk("(2) sidecar: valores + cadencia + texto al entrar/al final",
            s.get("valores") == VAL and s.get("cifra_entra") == "87" and s.get("cifra_fin_plano") == "2.380", str(s)[:300])
        # referencia: el MISMO conjunto de valores (mismo tamaño de letra) con el valor buscado primero → su cuadro 0
        for i in (2, 5):
            orden = [VAL[i]] + [x for x in VAL if x != VAL[i]]
            dr = tmp / f"ref{i}"
            correr("--out", dr / "r-contador.mp4", "--tramos", "0@0.2", "--cola", "0", "--valores", ",".join(map(str, orden)),
                   "--cadencia", CAD, "--animar-valores", "seco")
            R = cuadros(dr / "r-contador-k1.mp4")
            f_in = esperados[i - 1] + 2
            igual = int((np.abs(F[f_in].astype(int) - R[0].astype(int)) > 60).sum())
            otro = int((np.abs(F[esperados[0] + 2].astype(int) - R[0].astype(int)) > 60).sum())
            chk(f"(2) el cuadro {f_in} muestra «{VAL[i]}» = render de referencia (difieren {igual} px; el de «214» {otro})",
                igual < 150 and otro > 2000, f"{igual} {otro}")

    # ── (3) --insignia: pop 0,07 s después del último cambio, curva overlay_resorte de entradas.json ──
    d = tmp / "ins"
    r = correr("--out", d / "x-contador.mp4", "--tramos", "0@2.0", "--cola", "0", "--valores", "30,60,90", "--cadencia",
               "0.5", "--insignia", "PACK 3x2")
    mp4 = d / "x-contador-k1.mp4"
    chk("(3) --insignia renderiza", r.returncode == 0 and mp4.exists(), (r.stdout + r.stderr)[-400:])
    if mp4.exists():
        s = side(mp4)
        ins = s.get("insignia") or {}
        col = ins.get("color", "#FF2D4B")
        F = cuadros(mp4)
        rojo = [int(rojizo(fr).sum()) for fr in F]
        n_pop = EN.cuadros("overlay_resorte")
        t_pop = 1.0 + 0.07                                   # último cambio (90) a 1,0 s + 0,07
        f0 = math.ceil(t_pop * 30 + 1e-6)                    # 1.er cuadro con la insignia ya entrando (33)
        quieta = rojo[f0 + n_pop + 1]
        chk(f"(3) nada rojo antes de {t_pop:.2f} s (cuadros < {f0})", max(rojo[:f0]) < 30, str(rojo[:f0]))
        chk(f"(3) entra en {n_pop} cuadros (overlay_resorte de entradas.json) con sobrepaso y queda quieta",
            0 < rojo[f0] < quieta * 0.6 and max(rojo[f0:f0 + n_pop]) > quieta * 1.06
            and max(rojo[f0 + n_pop:]) - min(rojo[f0 + n_pop:]) < quieta * 0.02, f"{rojo[f0 - 1:f0 + n_pop + 3]} quieta {quieta}")
        chk(f"(3) sidecar: curva «overlay_resorte», {n_pop} cuadros, texto blanco WCAG ≥ 4,5 contra la píldora",
            ins.get("curva") == "overlay_resorte" and ins.get("cuadros_curva") == n_pop
            and wcag(ins.get("color_texto", "#FFFFFF"), col) >= 4.5 and ins.get("texto") == "PACK 3x2", str(ins)[:300])
        d2 = tmp / "ins_cada"
        correr("--out", d2 / "x-contador.mp4", "--tramos", "0@2.0", "--cola", "0", "--valores", "30,60,90", "--cadencia", "0.5",
               "--insignia", "PACK 3x2", "--insignia-pop", "cada")
        mp4c = d2 / "x-contador-k1.mp4"
        if mp4c.exists():
            G = cuadros(mp4c)
            rc = [int(rojizo(fr).sum()) for fr in G]
            chk("(3) --insignia-pop cada: re-entra 0,07 s después de CADA cambio (≈0 en 2, 17 y 32; quieta en 14 y 29)",
                max(rc[2], rc[17], rc[32]) < 30 and min(rc[14], rc[29]) > quieta * 0.9, str([rc[i] for i in (2, 14, 17, 29, 32)]))
        else:
            chk("(3) --insignia-pop cada renderiza", False)

    # ── (4) --anillo: desde las 12 h, horario, completo a ≈2 s ──
    d = tmp / "ani"
    r = correr("--out", d / "x-contador.mp4", "--tramos", "0@2.2", "--valores", "1,30,60,90", "--cadencia", "0.5", "--anillo")
    mp4 = d / "x-contador-k1.mp4"
    chk("(4) --anillo renderiza", r.returncode == 0 and mp4.exists(), (r.stdout + r.stderr)[-400:])
    if mp4.exists():
        s = side(mp4)
        an = s.get("anillo") or {}
        F = cuadros(mp4)
        if an:
            cx, cy = an["centro"]
            rad, colr = an["radio"], an["color"]
            angs = np.radians(np.arange(360) + 0.5)
            xs = np.round(cx + rad * np.sin(angs)).astype(int)
            ys = np.round(cy - rad * np.cos(angs)).astype(int)

            def prendido(fr):
                return cerca(fr[ys, xs][None], colr, 50)[0]

            g = an.get("grosor", 0)
            chk("(4) el anillo entra ENTERO en el cuadro (con --y 280 de siempre se achica, no se corta)",
                min(cx, cy) - rad - g / 2 >= 0 and cx + rad + g / 2 <= 1080 and cy + rad + g / 2 <= 1920, str(an)[:200])
            fr = {f: prendido(F[f]).mean() for f in (0, 15, 30, 54, 60, len(F) - 1)}
            p15 = prendido(F[15])
            chk("(4) a 0,5 s ≈25 % (horario desde las 12 h: prende 45°, no 270°)",
                abs(fr[15] - 0.25) < 0.05 and p15[45] and not p15[270], f"{fr[15]:.3f}")
            chk("(4) a 1,0 s ≈50 % · a 1,8 s < 95 %", abs(fr[30] - 0.5) < 0.05 and fr[54] < 0.95, f"{fr[30]:.3f} {fr[54]:.3f}")
            chk("(4) completo a t≈2 s (≥ 97 % del círculo) y sigue completo", fr[60] >= 0.97 and fr[len(F) - 1] >= 0.97,
                f"{fr[60]:.3f} {fr[len(F) - 1]:.3f}")
            chk("(4) al arrancar casi nada (≤ 6 %)", fr[0] <= 0.06, f"{fr[0]:.3f}")
        else:
            chk("(4) sidecar con la geometría del anillo", False, str(s)[:200])

    # ── (5) --alfa: .mov ProRes 4444 con alfa ──
    d = tmp / "alfa"
    r = correr("--out", d / "x-contador.mov", "--tramos", "0@1.0", "--cola", "0", "--valores", "30,60,90", "--cadencia",
               "0.25", "--anillo", "--insignia", "PACK 3x2", "--alfa", "--x", "300", "--ancho", "0.4", "--y", "600")
    mov = d / "x-contador-k1.mov"
    chk("(5) --alfa renderiza .mov", r.returncode == 0 and mov.exists(), (r.stdout + r.stderr)[-400:])
    if mov.exists():
        pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_name,pix_fmt",
                             "-of", "csv=p=0", str(mov)], capture_output=True, text=True, creationflags=NOW).stdout.strip()
        A = cuadros(mov, alfa=True)
        u = A[-1]
        chk("(5) ProRes 4444 con alfa (yuva444p) · esquina transparente · el número opaco en (x 300, y 600)",
            pr.startswith("prores,yuva444p") and u[5, 5, 3] == 0 and u[1900, 1070, 3] == 0
            and (u[560:640, 220:380, 3] > 250).sum() > 500, f"{pr} {u[5, 5, 3]} {(u[560:640, 220:380, 3] > 250).sum()}")
        s = side(mov)
        chk("(5) sidecar «origen: contador_placa» con alfa: true", s.get("origen") == "contador_placa" and s.get("alfa") is True,
            str(s)[:200])

    # ── (6) errores ──
    r = correr("--out", tmp / "e1" / "x-contador.mp4", "--tramos", "0@1", "--valores", "87,1.240", "--cadencia", "0.25")
    chk("(6) valor con separador de miles («1.240») → error, no escribe", r.returncode != 0 and not (tmp / "e1").exists())
    r = correr("--out", tmp / "e2" / "x-contador.mp4", "--tramos", "0@1", "--valores", "30,60", "--cadencia", "0.5",
               "--insignia", "PACK", "--color-insignia", "FF2D4B")
    chk("(6) insignia blanca sobre #FF2D4B (WCAG 3,67 < 4,5) → error, no escribe", r.returncode != 0 and not (tmp / "e2").exists(),
        r.stdout[-200:])
    r = correr("--out", tmp / "e3" / "x-contador.mp4", "--tramos", "0@1")
    chk("(6) sin --pregunta ni --valores → error", r.returncode != 0 and not (tmp / "e3").exists())
    r = correr("--out", tmp / "e4" / "x-contador.mp4", "--tramos", "0@2.6", "--valores", "30,60", "--cadencia", "0.5")
    chk("(6) --valores con tramo de 2,6 s → error (sigue el tope)", r.returncode != 0 and not (tmp / "e4").exists())
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print(f"{'OK' if not fallas else 'FALLAN ' + str(len(fallas))} test_contador_generico")
sys.exit(1 if fallas else 0)
