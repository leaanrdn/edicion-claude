#!/usr/bin/env python3
"""Baja un set curado de Google Fonts (TTF) al banco, directo del repo google/fonts via jsDelivr
(archivos planos, sin API que el MITM pueda manglar). verify=False por el MITM SSL."""
import urllib3, requests
from pathlib import Path
urllib3.disable_warnings()
OUT = Path(r"C:/Users/user/Downloads/EdicionClaude/fonts-tools/gfonts"); OUT.mkdir(parents=True, exist_ok=True)
BASE = "https://cdn.jsdelivr.net/gh/google/fonts@main"
UA={"User-Agent":"Mozilla/5.0"}

FAMS = ["Poppins","Montserrat","Inter","Roboto","Open Sans","Lato","Oswald","Bebas Neue","Anton",
"Archivo","Archivo Black","DM Sans","Nunito","Nunito Sans","Work Sans","Rubik","Manrope","Barlow",
"Barlow Condensed","Barlow Semi Condensed","Fjalla One","Bricolage Grotesque","Sora","Outfit",
"Plus Jakarta Sans","Space Grotesk","Figtree","Lexend","Epilogue","Kanit","Prompt","Teko",
"Josefin Sans","Quicksand","Comfortaa","Raleway","Mulish","Karla","Hind","PT Sans","Titillium Web",
"Cabin","Assistant","Heebo","Overpass","Red Hat Display","Libre Franklin","Public Sans",
"Schibsted Grotesk","Onest","Instrument Sans","Albert Sans","Hanken Grotesk","Be Vietnam Pro",
"Urbanist","League Spartan","Chivo","Saira","Saira Condensed","Roboto Condensed","Antonio",
"Big Shoulders Display","Archivo Narrow","Staatliches","Passion One","Bungee","Righteous","Fredoka"]

def ok(content): return len(content)>2000 and content[:4] in (b"\x00\x01\x00\x00",b"true",b"OTTO",b"wOFF",b"wOF2")

def try_get(url):
    try:
        r=requests.get(url,headers=UA,verify=False,timeout=30)
        if r.status_code==200 and ok(r.content): return r.content
    except Exception: pass
    return None

def fetch(fam):
    fam_ns=fam.replace(" ",""); slug=fam_ns.lower()
    lic_slug=fam.replace(" ","").lower()
    d=OUT/fam.replace(" ","_"); got=0
    # patrones: variable primero (un archivo cubre todos los pesos), luego estaticos
    cands=[]
    for lic in ("ofl","apache","ufl"):
        cands += [
            f"{BASE}/{lic}/{lic_slug}/{fam_ns}[wght].ttf",
            f"{BASE}/{lic}/{lic_slug}/{fam_ns}[opsz,wght].ttf",
            f"{BASE}/{lic}/{lic_slug}/{fam_ns}-Regular.ttf",
            f"{BASE}/{lic}/{lic_slug}/static/{fam_ns}-Regular.ttf",
            f"{BASE}/{lic}/{lic_slug}/{fam_ns}-Bold.ttf",
            f"{BASE}/{lic}/{lic_slug}/static/{fam_ns}-Bold.ttf",
        ]
    variable_found=False
    for u in cands:
        if variable_found and ("-Regular" in u or "-Bold" in u):  # ya tengo el variable, no hace falta static
            continue
        c=try_get(u)
        if c:
            d.mkdir(exist_ok=True)
            name=u.split("/")[-1].replace("[","_").replace("]","").replace(",","_")
            (d/name).write_bytes(c); got+=1
            if "wght" in u: variable_found=True
    return got

tot=0; okf=0
for fam in FAMS:
    n=fetch(fam); tot+=n; okf+= 1 if n else 0
    print(f"{fam:26} {n}")
print(f"\nTOTAL: {tot} ttf de {okf}/{len(FAMS)} familias -> {OUT}")
