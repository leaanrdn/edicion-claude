"""TARJETA v2 (G1, 23-10): replica v06 0-5 s sobre clip D (FOUNDER-CUERPO-ESCEPTICOS ad1/03.mp4).
Medido en la ref (30 fps, 1080): tarjeta blanca pura, radio 45, alto 186 FIJO, 2 renglones, centro y=1217 FIJO (no sigue la cabeza),
ancho = renglón largo + 80 (822 / 579 / 876), letra Montserrat Bold ~50 px (742 px el renglón «Cómo Cambiar Tu Identidad»), interlínea 64,
negro, sin sombra ni borde. Cambio SECO en el MISMO cuadro del jump cut (2,467 y 4,667); cada corte = escala ×0,95 y otra pose."""
import sys, time, json
sys.path.insert(0, "C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts")
from g1_lib import *

SRC = D + "FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1/03.mp4"
OUT = D + "EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/TARJETA/nuestro.mp4"
T0, DUR = 4.0, 8.84   # g10: termina en el silencio tras «lengua.» (12,72-13,06) -> 12,84; antes 7,9 cortaba «debajo de la» a mitad
MONT = GF + "Montserrat/Montserrat_wght.ttf"
_f = ImageFont.truetype(MONT, 50)
_f.set_variation_by_name(b"Bold")
F = _f
LH, CH, R = 64, 186, 45
CY = 1093  # centro fijo: tope de la tarjeta (1000) ~60 px bajo el mentón (940)
NEGRO = (10, 10, 10, 255)

CORTES = [(183 / 30, 217 / 30)]  # jump cut real en la pausa «adentro.»(6,00) -> «Y»(7,28): se sacan 1,13 s
CARDS = [(4.40, 183 / 30, ["Al Oído", "DESDE Adentro"], 1.10),     # g12: sin «,» ni «.» al final
         (217 / 30, 293 / 30, ["y se toma muy fácil", "son 15 gotas a la mañana"], 1.045),
         (293 / 30, 11.68, ["y 15 gotas", "a la noche"], 1.0),
         (11.68, 13.0, ["debajo", "de la lengua"], 1.0)]   # 23-10 noche (coordinador): faltaba; «debajo» 11,68 (onset medido en g12_x2, mismo clip D)
LOG = []
_cache = {}


def card(lines):
    k = tuple(lines)
    if k in _cache:
        return _cache[k]
    w = int(max(F.getlength(l) for l in lines) + 80)
    im = Image.new("RGBA", (w, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, CH - 1], R, fill=(255, 255, 255, 255))
    b1 = CH / 2 - 14.5
    for j, l in enumerate(lines):
        d.text((w / 2, b1 + j * LH), l, font=F, fill=NEGRO, anchor="ms")
    _cache[k] = im
    return im


def frames():
    for t, fr in frames_con_cortes(SRC, T0, DUR, CORTES):
        s = 1.10 if t < CARDS[1][0] - 1e-6 else (1.045 if t < CARDS[2][0] - 1e-6 else 1.0)
        fr = zoom_en(fr, s, 540, 900)
        n = len(LOG)
        for a, b, lines, _ in CARDS:
            if a - 1e-6 <= t < b - 1e-6:
                im = card(lines)
                x, y = (W - im.width) // 2, CY - CH // 2
                fr = comp(fr, im, x, y)
                LOG.append((round(t, 3), x, x + im.width, y, y + CH, s, " / ".join(lines)))
        if len(LOG) == n:
            LOG.append((round(t, 3), None, None, None, None, s, ""))
        yield fr


if __name__ == "__main__":
    t = time.time()
    write_cortes(frames(), OUT, SRC, T0, DUR, CORTES)
    print("render s", round(time.time() - t, 1), "cuadros", len(LOG))
    json.dump(LOG, open(OUT.replace("nuestro.mp4", "g1_log.json"), "w"))
    json.dump({"nombre": "TARJETA", "ref": "v06", "t0": 0.0, "t1": 5.0, "palabra": "15",
               "t_palabra_nuestro": round(8.58 - T0 - (217 - 183) / 30, 2)}, open(OUT.replace("nuestro.mp4", "par.json"), "w"), ensure_ascii=False)
