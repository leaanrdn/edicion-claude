"""Baja fuentes candidatas (Google Fonts desde GitHub + Fontshare) a fonts/_candidatas2/.

Uso: python scripts/sonido_que_no_existe/bajar_fuentes.py

⚠ Los nombres de Google Fonts llevan corchetes ([wght]) → la URL va con urllib.parse.quote (sin eso, 404).
⚠ api.fontshare.com (Satoshi, General Sans…) dio SSL «certificate has expired» el 08-10: falla de su lado,
  no se baja sin verificar. `curl` en un for-loop lo frena el recordatorio de context-mode: usar este script.
"""
import io
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

D = Path(__file__).resolve().parents[2] / "fonts" / "_candidatas2"
GF = "https://github.com/google/fonts/raw/main/ofl/"
GOOGLE = [
    "hankengrotesk/HankenGrotesk[wght].ttf", "schibstedgrotesk/SchibstedGrotesk[wght].ttf",
    "archivo/Archivo[wdth,wght].ttf", "kumbhsans/KumbhSans[YOPQ,wght].ttf", "leaguespartan/LeagueSpartan[wght].ttf",
    "gabarito/Gabarito[wght].ttf", "hostgrotesk/HostGrotesk[wght].ttf", "intertight/InterTight[wght].ttf",
    "golostext/GolosText[wght].ttf", "wixmadefordisplay/WixMadeforDisplay[wght].ttf", "epilogue/Epilogue[wght].ttf",
    "redhattext/RedHatText[wght].ttf", "nunitosans/NunitoSans[YTLC,opsz,wdth,wght].ttf",
    "funneldisplay/FunnelDisplay[wght].ttf", "readexpro/ReadexPro[HEXP,wght].ttf",
    "bricolagegrotesque/BricolageGrotesque[opsz,wdth,wght].ttf", "monasans/MonaSans[wdth,wght].ttf",
    "afacad/Afacad[wght].ttf", "lexenddeca/LexendDeca[wght].ttf", "rethinksans/RethinkSans[wght].ttf",
    "dmsans/DMSans[opsz,wght].ttf", "plusjakartasans/PlusJakartaSans[wght].ttf", "outfit/Outfit[wght].ttf",
    "figtree/Figtree[wght].ttf", "worksans/WorkSans[wght].ttf", "rubik/Rubik[wght].ttf",
    "redhatdisplay/RedHatDisplay[wght].ttf", "onest/Onest[wght].ttf", "inclusivesans/InclusiveSans[wght].ttf",
    "googlesanscode/GoogleSansCode[wght].ttf", "notosans/NotoSans[wdth,wght].ttf", "sora/Sora[wght].ttf",
    "urbanist/Urbanist[wght].ttf", "mulish/Mulish[wght].ttf", "lato/Lato-Black.ttf", "lato/Lato-Bold.ttf",
]
FONTSHARE = ["satoshi", "general-sans", "cabinet-grotesk", "switzer", "clash-grotesk", "supreme", "chillax"]


def bajar(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=60).read()


def main():
    D.mkdir(parents=True, exist_ok=True)
    for p in GOOGLE:
        dest = D / Path(p).name
        if dest.exists():
            continue
        try:
            dest.write_bytes(bajar(GF + urllib.parse.quote(p)))
        except Exception as e:
            print("FALLA", p, e)
    for f in FONTSHARE:
        try:
            z = zipfile.ZipFile(io.BytesIO(bajar(f"https://api.fontshare.com/v2/fonts/download/{f}")))
            for n in z.namelist():
                if n.endswith((".ttf", ".otf")) and "Variable" in n and "Italic" not in n:
                    (D / Path(n).name).write_bytes(z.read(n))
        except Exception as e:
            print("FALLA", f, e)
    print(len(list(D.iterdir())), "archivos en", D)


if __name__ == "__main__":
    main()
