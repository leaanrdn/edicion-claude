# -*- coding: utf-8 -*-
"""imagenes_catalogo_22.py — catálogo de recursos (22-10): genera las 2 imágenes nuevas del VISUAL.
  B1  img/nuevos/cartel-por-caracteres.png  (1080x1920, 6 carteles de 5..15 caracteres, renglón al 75 % = 810 px)
  D   img/nuevos/espacios.png               (esquema 9:16: ARRIBA/CABEZA/ABAJO + apilado bien vs mal)
Uso: python imagenes_catalogo_22.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

F = Path(r"C:\Users\user\Downloads\EdicionClaude\fonts")
OUT = Path(r"C:\Users\user\Downloads\_CATALOGO-RECURSOS\img\nuevos")
MONT = F / "Montserrat/static/Montserrat-ExtraBold.ttf"
SANS = Path(r"C:\Windows\Fonts\arialbd.ttf")
BG = "#1c1c1c"
ANCHO = 810  # 75 % de 1080
TOPE = 200   # tope de altura de mayúscula


def fnt(p, s):
    return ImageFont.truetype(str(p), s)


def cartel_por_caracteres():
    ejemplos = ["OÍDOS", "ZUMBIDO", "MI PITIDO", "DÍA Y NOCHE", "SE ACABÓ TODO", "MI OÍDO ZUMBABA"]
    im = Image.new("RGB", (1080, 1920), BG); d = ImageDraw.Draw(im)
    d.text((540, 50), "Cartel: tamaño por caracteres", font=fnt(SANS, 46), fill="white", anchor="mm")
    d.text((540, 105), "el renglón más largo = 75 % del ancho (810 px)", font=fnt(SANS, 32), fill="#bbbbbb", anchor="mm")
    y = 170
    for t in ejemplos:
        n = len(t)
        s = 400
        while True:
            f = fnt(MONT, s)
            b = d.textbbox((0, 0), t, font=f)
            w = b[2] - b[0]
            cap = d.textbbox((0, 0), "H", font=f); cap = cap[3] - cap[1]
            if (w <= ANCHO and cap <= TOPE) or s <= 20:
                break
            s -= 2
        pct = round(w / 1080 * 100)
        # franja del 75 % (guía)
        top = y + 40
        d.rectangle([135, top - 6, 945, top + cap + 6], outline="#3a5a4f", width=2)
        d.text((540 - w / 2 - b[0], top - (d.textbbox((0, 0), "H", font=f)[1])), t, font=f, fill="white",
               stroke_width=3, stroke_fill="black")
        d.text((60, top + cap + 24), f"{n} car. · mayúscula ≈ {cap} px · ancho {w} px ({pct} %)"
               + (" · tope 200" if cap >= TOPE - 1 else ""), font=fnt(SANS, 32), fill="#9fd8c4")
        y = top + cap + 24 + 80
    assert y < 1920, y
    OUT.mkdir(parents=True, exist_ok=True)
    im.save(OUT / "cartel-por-caracteres.png")
    print("OK cartel-por-caracteres y_final", y)


def espacios():
    W, H = 1080, 1920
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    f = fnt(SANS, 34); fb = fnt(SANS, 44)

    def panel(x0, titulo, bien):
        pw, ph = 480, 853  # 9:16 reducido
        y0 = 150
        d.text((x0 + pw / 2, 90), titulo, font=fb, fill="#9fd8c4" if bien else "#ff8a80", anchor="mm")
        d.rectangle([x0, y0, x0 + pw, y0 + ph], fill="#2b2b2b", outline="white", width=3)
        s = pw / 1080
        def Y(v): return y0 + v * s * 1.0
        # cabeza: pelo 560 / cuello 1050
        d.rectangle([x0, Y(560), x0 + pw, Y(1050)], fill="#3b4a56")
        d.ellipse([x0 + pw / 2 - 90, Y(560), x0 + pw / 2 + 90, Y(1020)], fill="#c8a07e")
        d.text((x0 + pw / 2, Y(800)), "CABEZA", font=f, fill="black", anchor="mm")
        d.text((x0 + 10, Y(10)), "ARRIBA", font=f, fill="#bbbbbb")
        d.text((x0 + 10, Y(1850)), "ABAJO", font=f, fill="#bbbbbb")
        # cartel: centro del hueco
        d.rounded_rectangle([x0 + 60, Y(250), x0 + pw - 60, Y(360)], radius=10, fill="white")
        d.text((x0 + pw / 2, Y(305)), "CARTEL", font=f, fill="black", anchor="mm")
        if bien:
            sub_t, sub_b = 1085, 1180
            ins_t, ins_b = 1215, 1560
            gap = "≈35 px"
        else:
            sub_t, sub_b = 1085, 1180
            ins_t, ins_b = 1530, 1880
            gap = "hueco ≈400 px"
        d.rounded_rectangle([x0 + 40, Y(sub_t), x0 + pw - 40, Y(sub_b)], radius=10, fill="#f2c94c")
        d.text((x0 + pw / 2, Y((sub_t + sub_b) / 2)), "SUB", font=f, fill="black", anchor="mm")
        d.rectangle([x0 + 60, Y(ins_t), x0 + pw - 60, Y(ins_b)], fill="#2d9cdb")
        d.text((x0 + pw / 2, Y((ins_t + ins_b) / 2)), "INSERT", font=f, fill="white", anchor="mm")
        d.text((x0 + pw / 2, y0 + ph + 40), ("pegado " if bien else "") + gap, font=f,
               fill="#9fd8c4" if bien else "#ff8a80", anchor="mm")
    panel(50, "BIEN", True)
    panel(550, "MAL", False)
    d.text((540, 1090), "Todo se apila pegado a la cabeza:", font=fb, fill="white", anchor="mm")
    d.text((540, 1150), "cartel → cabeza → sub → insert", font=fb, fill="white", anchor="mm")
    for i, t in enumerate(["ARRIBA: cartel al centro del hueco (aire igual arriba y abajo)",
                           "CABEZA: nada encima de cara, ojos ni frente",
                           "ABAJO: sub pegado (30-35 px) e insert pegado (≈35 px)",
                           "Nunca un hueco grande en el medio"]):
        d.text((70, 1260 + i * 70), t, font=f, fill="#dddddd")
    im.save(OUT / "espacios.png")
    print("OK espacios")


if __name__ == "__main__":
    cartel_por_caracteres()
    espacios()
