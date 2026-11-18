# -*- coding: utf-8 -*-
"""test_cartel_contraste_caja.py — 16-11 (HERRAMIENTA A2): `cartel_contraste` 8 % rojo de entrada y 63 % «sigue» tras arreglar.
Causa: en los estilos CON caja, cuando la CAJA aclara la escena (caja naranja/roja/amarilla sobre un fondo oscuro) el modo «texto»
(lo que sube > 25 de luma) agarraba la CAJA ENTERA como «letra» y medía caja contra escena: H72-LEAN ad7 (blanca + caja #F5821F,
letra negra = 7,4:1 de teoría) daba 2,5-3,7:1 y H71-LEAN ad6 (roja, letra blanca sobre #D6161E = 5,3:1) daba 2,2-2,4:1 → FALSO ROJO.
Y al revés: caja amarilla con letra ROJA (estilo `amarillo`, 3,8:1 de teoría) salía VERDE porque la caja sí contrasta con la escena.
Ahora, con caja, la letra se ubica por SU color (el del sidecar `colores` / `--letra-color` / el del estilo) y se mide contra lo que
tiene atrás en el cuadro quemado (la caja) → modo «letra-caja». Sin caja: igual que antes.
Forma copiada de test_cartel_contraste_real.py (chk/fallas, fuente real, K importado) + video sintético de test_cartel_reflow_caja.py.
Caso 6 (H75 ad4, apareció en el barrido de 47 piezas): adentro de la caja la letra no tiene que «cambiar» la escena píxel a píxel.
Uso: "C:/Program Files/Python312/python.exe" -P scripts/verificar/test_cartel_contraste_caja.py   (exit 0 = pasa)"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
import cartel_contraste as K  # noqa: E402

fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra else ""))
    if not ok:
        fallas.append(n)


W, H = 1080, 1920
FUENTE = EDIC / "fonts" / "Poppins" / "Poppins-Bold.ttf"
TEXTO = "¿Cuánto tarda Mentra\nen bajar el zumbido\nen el oído?"


def cuadro(escena, caja=None, letra=None, y=31, alto=282, fs=64, acento=None):
    """RGB uint8 1080×1920: escena lisa (+ruido) y, si `caja`, el cartel (caja 75 % + 3 renglones de letra real; con `acento`,
    la palabra «tarda» de ese color, como `--acento-color`)."""
    rng = np.random.default_rng(0)
    im = np.clip(np.ones((H, W, 3)) * np.asarray(escena, float) + rng.normal(0, 2, (H, W, 3)), 0, 255).astype(np.uint8)
    if caja is None:
        return im
    pil = Image.fromarray(im)
    d = ImageDraw.Draw(pil)
    x0 = round(W * 0.125)
    d.rounded_rectangle((x0, y, W - x0, y + alto), radius=18, fill=tuple(caja))
    f = ImageFont.truetype(str(FUENTE), fs)
    for i, ln in enumerate(TEXTO.split("\n")):
        bx = d.textbbox((0, 0), ln, font=f)
        x = (W - (bx[2] - bx[0])) / 2 - bx[0]
        for pal in ln.split(" "):
            d.text((x, y + 30 + i * 80), pal, font=f, fill=tuple(acento if acento and pal == "tarda" else letra))
            x += d.textlength(pal + " ", font=f)
    return np.asarray(pil)


def video(ruta, im, seg=2, fps=10):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps),
                          "-i", "-", "-c:v", "libx264", "-crf", "8", "-pix_fmt", "yuv420p", str(ruta)], stdin=subprocess.PIPE)
    for _ in range(seg * fps):
        p.stdin.write(im.tobytes())
    p.stdin.close()
    p.wait()


def pieza(T, ad, escena, caja, letra, estilo, opts="", colores=None, cap=45, acento=None):
    ed = T / ad / "edit"
    ed.mkdir(parents=True)
    video(ed / "final.mp4", cuadro(escena))
    video(ed / "final_txt.mp4", cuadro(escena, caja, letra, acento=acento))
    cfg = json.loads((T / "_edicion.json").read_text(encoding="utf-8")) if (T / "_edicion.json").exists() else {}
    cfg[ad] = {"cartel": [{"texto": TEXTO, "opts": f"--estilo {estilo} --desde 0 --hasta 2 {opts}".strip()}]}
    (T / "_edicion.json").write_text(json.dumps(cfg), encoding="utf-8")
    sc = {"texto": TEXTO, "estilo": estilo, "fs": 64, "cap_px": cap, "ancho_pct": 75.0, "renglones_texto": TEXTO.split("\n"),
          "desde": 0.0, "hasta": 2.0}
    if colores:
        sc["colores"] = colores
    (ed / "final_txt.json").write_text(json.dumps(sc), encoding="utf-8")
    r = K.medir_pieza(T, ad, guardar=False)
    return r["textos"][0] if r["textos"] else {}


def ks(r):
    return [float(f.split(":1")[0].split()[-1]) for f in r.get("filas", []) if ":1" in f]


# (1) de dónde sale el color de la letra CON caja (sin caja: [] → nada cambia)
K.colores_caja = getattr(K, "colores_caja", lambda *a: [None])     # antes del arreglo no existía: que falle, no que reviente
chk("roja → letra blanca", K.colores_caja("roja", "", None) == [(255, 255, 255)], str(K.colores_caja("roja", "", None)))
chk("amarillo → letra roja", K.colores_caja("amarillo", "", None) == [(214, 22, 30)], str(K.colores_caja("amarillo", "", None)))
chk("negra → blanca + acento rojo", K.colores_caja("negra", "", None) == [(255, 255, 255), (230, 32, 40)],
    str(K.colores_caja("negra", "", None)))
chk("sidecar `colores` manda (lo quemado)", K.colores_caja("blanca", "", {"caja": [245, 130, 31], "letra": [16, 16, 16]}) == [(16, 16, 16)])
chk("`--letra-color` sin sidecar", K.colores_caja("negra", "--letra-color dorado", None)[0] == (200, 148, 30),
    str(K.colores_caja("negra", "--letra-color dorado", None)))
chk("sin caja (sombra/contorno) → [] (sigue la vara de siempre)", K.colores_caja("sombra", "", None) == [] and K.colores_caja("contorno", "", None) == [])

T = Path(tempfile.mkdtemp(prefix="test_contraste_caja_"))
try:
    # (2) H72-LEAN ad7 sintético: caja NARANJA #F5821F + letra negra sobre escena oscura → 7,4:1 de teoría (antes 2,5-3,7 = falso rojo)
    r = pieza(T, "ad1", (70, 66, 62), (245, 130, 31), (16, 16, 16), "blanca", "--caja-color #F5821F",
              {"caja": [245, 130, 31], "letra": [16, 16, 16], "acento": None})
    chk("caja naranja + letra negra sobre escena oscura → VERDE (letra contra CAJA)", r and not r["rojo"] and min(ks(r) or [0]) >= 6.0,
        str(r.get("filas")))
    chk("… modo «letra-caja»", r and all("letra-caja" in f for f in r["filas"]), str(r.get("filas")))
    # (3) H71-LEAN ad6 sintético: estilo `roja` (caja #D6161E, letra blanca), sidecar SIN `colores` → 5,3:1 de teoría (antes 2,2-2,4)
    #     escena MUY oscura: la caja roja (gris 80) sube > 25 → el modo «texto» agarraba caja + letra (núcleo 115-123 en el real)
    r = pieza(T, "ad2", (35, 32, 30), (214, 22, 30), (255, 255, 255), "roja", cap=46)
    chk("estilo roja (letra blanca) sobre escena muy oscura → VERDE", r and not r["rojo"] and min(ks(r) or [0]) >= 4.5, str(r.get("filas")))
    #     y el número es el de la luminancia RGB (5,3 de teoría), no el atajo gris (la caja roja «gris 80» daba 8,9:1)
    chk("… con la luminancia RGB de la caja (≤ 6,5:1, no el atajo gris)", r and max(ks(r) or [99]) <= 6.5, str(r.get("filas")))
    # (4) lo ilegible de verdad: estilo `amarillo` (caja amarilla, letra ROJA) = 3,8:1 < 4,5 → ROJO (antes VERDE: medía caja vs escena)
    r = pieza(T, "ad3", (70, 66, 62), (255, 216, 0), (214, 22, 30), "amarillo")
    chk("caja amarilla + letra roja (cartel chico) → ROJO", r and r["rojo"] and max(ks(r) or [9]) < 4.5, str(r.get("filas")))
    # (5) lo que ya andaba sigue igual: caja negra + letra blanca sobre pared clara · caja blanca + letra negra sobre pared clara
    r = pieza(T, "ad4", (215, 215, 210), (16, 16, 16), (255, 255, 255), "negra")
    chk("caja negra + letra blanca sobre pared clara → VERDE", r and not r["rojo"] and min(ks(r) or [0]) >= 10, str(r.get("filas")))
    r = pieza(T, "ad5", (225, 225, 220), (250, 250, 250), (16, 16, 16), "blanca")
    chk("caja blanca + letra negra sobre pared clara → VERDE", r and not r["rojo"] and min(ks(r) or [0]) >= 10, str(r.get("filas")))
    # (6) H75 ad4 sintético: caja BLANCA, letra #1A1A1A + acento rojo #E53935 en una palabra, escena MUY oscura → la letra negra
    #     casi no cambia el cuadro (26 vs 22): si se exige «cambió» a CADA píxel de letra, sólo queda el acento rojo y mide 4,2:1
    #     (falso rojo). Adentro de la caja la letra es letra aunque la escena fuera del mismo color → manda la negra (dominante).
    r = pieza(T, "ad6", (22, 22, 22), (255, 255, 255), (26, 26, 26), "blanca", "--caja-color blanco --letra-color negro --acento-color rojo",
              {"caja": [255, 255, 255], "letra": [26, 26, 26], "acento": [229, 57, 53]}, cap=43, acento=(229, 57, 53))
    chk("caja blanca + letra negra (acento rojo) sobre escena muy oscura → VERDE (manda la negra)",
        r and not r["rojo"] and min(ks(r) or [0]) >= 10, str(r.get("filas")))
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N): {fallas}'}")
sys.exit(1 if fallas else 0)
