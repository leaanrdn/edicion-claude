# -*- coding: utf-8 -*-
"""card_redonda.py — una CAPTURA (PNG/JPG) -> CARD con esquinas redondeadas, nítida a un ancho dado (28-10, H67 cuerpo SI, V1).
Hecha con código por un agente Opus MAX (regla 28-10: lo visual con código no lo hace Sonnet); el `editor` sólo la arma.

    python scripts/componer/card_redonda.py <captura.png> --out <prefijo> [--ancho 860] [--radio 28]
        [--unsharp 1.0,55,2] [--sombra-sigma 12] [--sombra-alfa 0.35] [--sombra-dy 10] [--pad 48]
        [--pop 0.12] [--pop-desde 0.86] [--fps 30] [--mantener 2] [--sin-pop] [--forzar]
        [--marco-blanco 6] [--rot 1.5]                     (17-11 XC P9; sin ellos la salida es byte-igual a la de antes)
        [--entra 33.48 --sale 37.46 --nota "…"]            (sólo se copian al .json de tiempos)

--marco-blanco N (17-11, XC P9 I02 «marco blanco tipo polaroid», ficha 33 R3): la foto va a `--ancho` − 2N y queda dentro de un
marco BLANCO opaco de N px por lado (el `--ancho` es el de afuera); el `--radio` redondea el borde de afuera.
--rot G (17-11, XC P9: giro final 1-2° de I01, ficha 01 R2; card girada de A06, ficha 06 R1): la card girada G° alrededor de su centro
sobre un lienzo más grande (la caja justa del giro); + = HORARIO, − = antihorario (la convención `giro0` de entradas.json; la ficha 06
«≈ −4°» se ve horario = `--rot 4`). La sombra y el pop se arman sobre la card YA girada (la sombra cae derecha).

Entra la captura ENTERA (sin recortar): se escala con LANCZOS al `--ancho` (alto proporcional), un UNSHARP leve devuelve la nitidez
que el escalado ×1,3 se come (medido en la card de H67: Laplaciano 75 -> ≈120, el original a su escala ≈112; sin halos: el mínimo
de la fila del punto azul baja 4 niveles de 105), y la máscara de las esquinas se dibuja a 4× y se promedia (borde sin escalón).
El RGB que queda DEBAJO de las esquinas transparentes es el de la captura (no negro): un consumidor que descarta el alfa
(`insert_recuadro.py` hace `.convert("RGB")`) ve esquinas cuadradas, nunca negras.

Salidas (`<prefijo>` = ruta sin extensión; NUNCA pisa: si existe sale con error, salvo --forzar):
  <prefijo>-card.png         RGBA ancho×alto EXACTO, esquinas redondeadas (alfa), SIN sombra. Es lo que pega `cards_escalonadas.py`
                             (cards.json: "fuente" + "ancho": <el mismo>), que AGREGA su sombra (no pasarle la -sombra: doble sombra).
  <prefijo>-card-sombra.png  RGBA con sombra negra suave (σ `--sombra-sigma`, alfa `--sombra-alfa`, corrida `--sombra-dy` px abajo) sobre un
                             lienzo de +`--pad` px por lado: la card queda en (pad, pad). Para `overlay_alfa.py` (x = x_card − pad).
  <prefijo>-card-pop.mov     ProRes 4444 con alfa (BT.709) del POP de entrada (`--pop` s: la card arranca a `--pop-desde` de su tamaño,
                             curva ease_pop de la casa con rebote corto, desde su centro, sin fundido) + `--mantener` cuadros quietos;
                             MISMO lienzo que -sombra y el último cuadro == -sombra.png. Se aplica con
                             `overlay_alfa.py <mov> --t0 T0 --hasta T1 --x X-pad --y Y-pad --mantener` (el último cuadro se queda hasta T1).
  <prefijo>-card.json        sidecar: medidas, offsets, tiempos, comandos.
"""
import argparse
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:   # noqa: BLE001
    pass

NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
SS = 4                      # supersampling de la máscara de las esquinas


def ease_pop(p):            # 0..1 -> escala con rebote corto (misma curva que iconos_tachados.py / iconos_blancos.py)
    if p <= 0:
        return 0.0
    if p >= 1:
        return 1.0
    return 1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2


def sha1(p):
    return hashlib.sha1(Path(p).read_bytes()).hexdigest()


def tarjeta(src, ancho, radio, usm, marco=0):
    """RGBA ancho×alto: la captura entera, escalada (LANCZOS) + unsharp leve + esquinas redondeadas en el alfa.
    `src` = ruta o PIL.Image. `marco` > 0 (17-11, XC P9): la captura va a ancho − 2·marco dentro de un marco blanco opaco."""
    im = (src if isinstance(src, Image.Image) else Image.open(src)).convert("RGB")
    w0, h0 = im.size
    adentro = ancho - 2 * marco
    alto = int(round(h0 * adentro / w0)) + 2 * marco
    im = im.resize((adentro, alto - 2 * marco), Image.LANCZOS)
    if usm:
        im = im.filter(ImageFilter.UnsharpMask(radius=float(usm[0]), percent=int(usm[1]), threshold=int(usm[2])))
    if marco:
        lienzo = Image.new("RGB", (ancho, alto), (255, 255, 255))
        lienzo.paste(im, (marco, marco))
        im = lienzo
    m = Image.new("L", (ancho * SS, alto * SS), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, ancho * SS - 1, alto * SS - 1], radius=radio * SS, fill=255)
    m = m.resize((ancho, alto), Image.BOX)           # BOX = cobertura exacta de cada píxel (borde suave, sin escalón)
    card = im.convert("RGBA")
    card.putalpha(m)
    return card, (w0, h0)


def con_sombra(card, pad, sigma, alfa, dy):
    """Card sobre un lienzo +pad por lado con una sombra negra suave (el alfa de la card, corrido `dy` abajo y desenfocado)."""
    w, h = card.size
    sh = Image.new("L", (w + 2 * pad, h + 2 * pad), 0)
    sh.paste(card.getchannel("A"), (pad, pad + dy))
    sh = sh.filter(ImageFilter.GaussianBlur(sigma)).point(lambda v: int(round(v * alfa)))
    out = Image.new("RGBA", sh.size, (0, 0, 0, 0))
    out.putalpha(sh)                                    # negro (0,0,0) con el alfa de la sombra
    out.alpha_composite(card, (pad, pad))
    return out


def escalar_centro(img, s):
    """RGBA escalada `s` alrededor de su centro, mismo lienzo, con alfa premultiplicado (sin halo oscuro en los bordes)."""
    if abs(s - 1.0) < 1e-6:
        return img.copy()
    a = np.asarray(img, dtype=np.float32) / 255.0
    a[..., :3] *= a[..., 3:4]
    h, w = a.shape[:2]
    cx, cy = w / 2.0, h / 2.0
    M = np.array([[s, 0, cx - s * cx], [0, s, cy - s * cy]], dtype=np.float32)
    flag = cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC
    if s < 1:   # INTER_AREA no existe en warpAffine: achicar con resize y centrar
        nw, nh = max(2, int(round(w * s))), max(2, int(round(h * s)))
        r = cv2.resize(a, (nw, nh), interpolation=cv2.INTER_AREA)
        out = np.zeros_like(a)
        x0, y0 = int(round(cx - nw / 2.0)), int(round(cy - nh / 2.0))
        out[y0:y0 + nh, x0:x0 + nw] = r
    else:
        out = cv2.warpAffine(a, M, (w, h), flags=flag, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    al = out[..., 3:4]
    rgb = np.where(al > 1e-6, out[..., :3] / np.maximum(al, 1e-6), 0.0)
    res = np.concatenate([np.clip(rgb, 0, 1), np.clip(al, 0, 1)], axis=-1)
    return Image.fromarray((res * 255.0 + 0.5).astype(np.uint8), "RGBA")


def rotar(img, grados, lienzo=None):
    """RGBA girada `grados` alrededor de su centro (+ = horario, − = antihorario: la convención `giro0` de entradas.json y de
    emoji_sticker.cuadros), alfa premultiplicado (sin halo oscuro). `lienzo` (w, h) = el tamaño de salida, centrado; por defecto la
    caja justa del giro (crece en pares por lado: el centro no se corre)."""
    w, h = img.size
    if lienzo is None:
        th = math.radians(grados)
        bw = abs(w * math.cos(th)) + abs(h * math.sin(th))
        bh = abs(w * math.sin(th)) + abs(h * math.cos(th))
        lienzo = (w + 2 * int(math.ceil((bw - w) / 2.0 - 1e-6)), h + 2 * int(math.ceil((bh - h) / 2.0 - 1e-6)))
    LW, LH = lienzo
    a = np.asarray(img.convert("RGBA"), dtype=np.float32) / 255.0
    a[..., :3] *= a[..., 3:4]
    M = cv2.getRotationMatrix2D(((w - 1) / 2.0, (h - 1) / 2.0), -grados, 1.0)
    M[0, 2] += (LW - w) / 2.0
    M[1, 2] += (LH - h) / 2.0
    out = cv2.warpAffine(a, M, (LW, LH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    al = np.clip(out[..., 3:4], 0, 1)
    rgb = np.where(al > 1e-6, out[..., :3] / np.maximum(al, 1e-6), 0.0)
    return Image.fromarray((np.concatenate([np.clip(rgb, 0, 1), al], axis=-1) * 255.0 + 0.5).astype(np.uint8), "RGBA")


def escribir_mov(frames, size, fps, out_mov):
    """ProRes 4444 con alfa, matriz BT.709 (las piezas son bt709; con la matriz por defecto el dorado/negro se corre 1-2 niveles)."""
    w, h = size
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{w}x{h}", "-r", f"{fps}", "-i", "-",
           "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le",
           "-vendor", "apl0", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(out_mov)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, creationflags=NO_WINDOW)
    for fr in frames:
        p.stdin.write(np.asarray(fr.convert("RGBA")).tobytes())
    p.stdin.close()
    rc = p.wait()
    if rc:
        sys.exit(f"!! ffmpeg (prores) rc {rc}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("captura")
    ap.add_argument("--out", required=True, help="prefijo de las salidas (sin extensión)")
    ap.add_argument("--ancho", type=int, default=860)
    ap.add_argument("--radio", type=int, default=28)
    ap.add_argument("--unsharp", default="1.0,55,2", help="radio,porcentaje,umbral del UnsharpMask ('0' = sin)")
    ap.add_argument("--sombra-sigma", type=float, default=12.0, help="σ del desenfoque de la sombra (≈ CSS blur 24)")
    ap.add_argument("--sombra-alfa", type=float, default=0.35)
    ap.add_argument("--sombra-dy", type=int, default=10)
    ap.add_argument("--pad", type=int, default=48, help="margen del lienzo con sombra (≥ 3σ + dy)")
    ap.add_argument("--pop", type=float, default=0.12, help="duración del pop de entrada (s)")
    ap.add_argument("--pop-desde", type=float, default=0.86, help="escala del 1.er cuadro del pop")
    ap.add_argument("--fps", type=float, default=30.0)
    ap.add_argument("--mantener", type=int, default=2, help="cuadros quietos al final del .mov (el último == -sombra.png)")
    ap.add_argument("--sin-pop", action="store_true", help="no escribe el .mov")
    ap.add_argument("--forzar", action="store_true", help="pisa salidas existentes (por defecto: error)")
    ap.add_argument("--entra", type=float, default=None, help="(sólo .json) segundo del crudo donde entra la card")
    ap.add_argument("--sale", type=float, default=None, help="(sólo .json) segundo del crudo donde sale")
    ap.add_argument("--nota", default="")
    ap.add_argument("--marco-blanco", type=int, default=0, help="px de marco blanco opaco por lado (polaroid, ficha 33: 6); 0 = sin")
    ap.add_argument("--rot", type=float, default=0.0, help="grados de giro (+ horario / − antihorario; I01: 1-2, A06: 4); 0 = sin")
    a = ap.parse_args()

    pre = Path(a.out)
    pre.parent.mkdir(parents=True, exist_ok=True)
    f_card, f_sombra = Path(str(pre) + "-card.png"), Path(str(pre) + "-card-sombra.png")
    f_mov, f_json = Path(str(pre) + "-card-pop.mov"), Path(str(pre) + "-card.json")
    quiero = [f_card, f_sombra, f_json] + ([] if a.sin_pop else [f_mov])
    ya = [str(p) for p in quiero if p.exists()]
    if ya and not a.forzar:
        sys.exit("!! ya existe (no se pisa; usá otro --out o --forzar):\n   " + "\n   ".join(ya))
    if a.pad < math.ceil(3 * a.sombra_sigma + a.sombra_dy):
        print(f"   ⚠ --pad {a.pad} < 3σ+dy ({math.ceil(3 * a.sombra_sigma + a.sombra_dy)}): la sombra se corta en el borde del lienzo")
    usm = None if a.unsharp in ("0", "", "no") else a.unsharp.split(",")

    if a.marco_blanco < 0 or 2 * a.marco_blanco >= a.ancho:
        sys.exit(f"!! --marco-blanco {a.marco_blanco}: entre 0 y {(a.ancho - 1) // 2} px")
    card, (w0, h0) = tarjeta(a.captura, a.ancho, a.radio, usm, a.marco_blanco)
    px_sin_rotar = list(card.size)
    if a.rot:
        card = rotar(card, a.rot)
    card.save(f_card, optimize=True)
    sombra = con_sombra(card, a.pad, a.sombra_sigma, a.sombra_alfa, a.sombra_dy)
    sombra.save(f_sombra, optimize=True)
    W, H = card.size
    LW, LH = sombra.size

    cuadros = []
    if not a.sin_pop:
        n_pop = int(math.ceil(a.pop * a.fps - 1e-6))
        escalas = []
        for i in range(n_pop):
            p = (i + 0.5) / (a.pop * a.fps)          # el cuadro i vale su instante central
            escalas.append(a.pop_desde + (1.0 - a.pop_desde) * ease_pop(p))
        escalas += [1.0] * a.mantener
        for s in escalas:
            cuadros.append(escalar_centro(sombra, s))
        cuadros[-1] = sombra.copy()                    # el último == la PNG quieta (empalme invisible)
        escribir_mov(cuadros, (LW, LH), a.fps, f_mov)
    else:
        escalas = []

    side = {
        "origen": "card_redonda",
        "fecha": "2026-10-28",
        "captura": str(Path(a.captura)),
        "captura_px": [w0, h0],
        "ancho": W, "alto": H, "radio": a.radio,
        "unsharp": a.unsharp,
        "card_png": {"archivo": str(f_card), "px": [W, H], "alfa": "esquinas redondeadas; SIN sombra", "sha1": sha1(f_card)},
        "sombra_png": {"archivo": str(f_sombra), "px": [LW, LH], "pad": a.pad, "card_en": [a.pad, a.pad],
                       "sombra": {"sigma": a.sombra_sigma, "alfa": a.sombra_alfa, "dy": a.sombra_dy}, "sha1": sha1(f_sombra)},
        "pop_mov": None if a.sin_pop else {
            "archivo": str(f_mov), "px": [LW, LH], "fps": a.fps, "cuadros": len(cuadros), "dur_s": round(len(cuadros) / a.fps, 4),
            "pop_s": a.pop, "pop_desde": a.pop_desde, "escalas": [round(s, 4) for s in escalas], "card_en": [a.pad, a.pad],
            "formato": "ProRes 4444 yuva444p10le, BT.709 tv", "sha1": sha1(f_mov)},
        "tiempos_crudo": {"entra_s": a.entra, "sale_s": a.sale},
        "nota": a.nota,
        **({"marco_blanco": a.marco_blanco} if a.marco_blanco else {}),
        **({"rot": a.rot, "_rot": "+ = horario (giro0 de entradas.json)", "px_sin_rotar": px_sin_rotar} if a.rot else {}),
        "aplicar": {
            "estatica_casa": "ad1/cards/cards.json -> {\"cards\":[{\"fuente\":\"<-card.png>\",\"ancho\":%d,\"x\":X,\"y\":Y,\"t0\":T0,\"t1\":T1,\"radio\":%d}]} "
                             "(cards_escalonadas.py lo aplica en `fx`; agrega SU sombra)" % (W, a.radio),
            "estatica_con_sombra": "python scripts/componer/overlay_alfa.py <-card-sombra.png> --video IN --out-video OUT --t0 T0 --hasta T1 --x X-%d --y Y-%d" % (a.pad, a.pad),
            "con_pop": "python scripts/componer/overlay_alfa.py <-card-pop.mov> --video IN --out-video OUT --t0 T0 --hasta T1 --x X-%d --y Y-%d --mantener" % (a.pad, a.pad),
        },
    }
    f_json.write_text(json.dumps(side, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"   card {W}x{H} (captura {w0}x{h0}, x{a.ancho / w0:.3f}) radio {a.radio} · unsharp {a.unsharp}")
    print(f"   {f_card.name} · {f_sombra.name} ({LW}x{LH}, pad {a.pad})" + ("" if a.sin_pop else f" · {f_mov.name} ({len(cuadros)} cuadros, {len(cuadros) / a.fps:.3f} s; escalas {[round(s, 3) for s in escalas]})"))
    print(f"   {f_json}")


if __name__ == "__main__":
    main()
