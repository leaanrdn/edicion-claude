"""tarjetas_fuentes.py — catálogo de recursos (13-10): una tarjeta 1080x360 por fuente de fonts/ (PIL, fondo #1c1c1c):
el nombre escrito EN esa fuente + «Aa Bb Cc 123 ¿qué tenés?» debajo. Salida: _CATALOGO-RECURSOS/img/tipografias/<ID>.jpg
Uso: python tarjetas_fuentes.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

F = Path(r"C:\Users\user\Downloads\EdicionClaude\fonts")
OUT = Path(r"C:\Users\user\Downloads\_CATALOGO-RECURSOS\img\tipografias")
MUESTRA = "Aa Bb Cc 123 ¿qué tenés?"
# id, texto del nombre, ruta, variación (peso) opcional
LISTA = [
    ("MONTSERRAT", "Montserrat", F / "Montserrat/static/Montserrat-ExtraBold.ttf", None),
    ("APRETADA", "Montserrat Apretada", F / "Montserrat/static/MontserratApretada-ExtraBold.ttf", None),
    ("POPPINS", "Poppins", F / "Poppins/Poppins-Bold.ttf", None),
    ("ANTON", "Anton", F / "Anton/Anton-Regular.ttf", None),
    ("BEBAS", "Bebas Neue", F / "BebasNeue/BebasNeue-Regular.ttf", None),
    ("ROBOTO", "Roboto", F / "Roboto/static/Roboto-Black.ttf", None),
    ("MONO", "Roboto Mono", F / "RobotoMono/static/RobotoMono-Medium.ttf", None),
    ("SERIF", "Instrument Serif", F / "InstrumentSerif/InstrumentSerif-Italic.ttf", None),
    ("REDHAT", "Red Hat Display", F / "_candidatas2/RedHatDisplay[wght].ttf", 800),
    ("INTER", "Inter", F / "Inter/static/Inter_24pt-Bold.ttf", None),
    ("GOTHAM", "Gotham", F / "Gotham/static/Gotham-Bold.ttf", None),
    ("HELVETICA", "Helvetica", F / "helvetica-255/Helvetica-Bold.ttf", None),
    ("EMOJI", "Emoji", Path(r"C:/Windows/Fonts/seguiemj.ttf"), None),
    ("FJALLA", "Fjalla One (descartada)", F / "Fjalla_One/FjallaOne-Regular.ttf", None),
    ("PASSION", "Passion One (descartada)", F / "PassionOne/PassionOne-Bold.ttf", None),
    ("CRIMSON", "Crimson Pro (dormida)", F / "CrimsonPro/CrimsonPro[wght].ttf", 700),
]


def font(p, size, wght):
    ft = ImageFont.truetype(str(p), size)
    if wght:
        try:
            ft.set_variation_by_axes([wght])
        except Exception:
            pass
    return ft


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for ident, nombre, p, w in LISTA:
        if not Path(p).exists():
            print("FALTA", ident, p); continue
        im = Image.new("RGB", (1080, 360), "#1c1c1c"); d = ImageDraw.Draw(im)
        if ident == "EMOJI":
            fe = font(p, 110, None)
            d.text((60, 40), "😴 🎧 💤", font=fe, embedded_color=True, fill="white")
            d.text((60, 250), "Segoe UI Emoji", font=ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 44), fill="#bbbbbb")
        else:
            sz = 130
            fn = font(p, sz, w)
            while d.textlength(nombre, font=fn) > 960 and sz > 40:
                sz -= 6; fn = font(p, sz, w)
            d.text((60, 40), nombre, font=fn, fill="white")
            d.text((60, 235), MUESTRA, font=font(p, 64, w), fill="#d9d9d9")
        im.save(OUT / f"{ident}.jpg", quality=85)
        print("OK", ident)


if __name__ == "__main__":
    main()
