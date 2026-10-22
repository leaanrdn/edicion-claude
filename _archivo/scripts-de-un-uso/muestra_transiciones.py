# -*- coding: utf-8 -*-
"""Hoja de muestra de las transiciones de MOVIMIENTO nativas de ffmpeg (xfade) + el zoom-out,
que xfade no trae. Genera un video con todas seguidas y una hoja de contactos para elegir a ojo.

Las transiciones de movimiento NO son archivos que se descargan: son una operación geométrica
sobre los dos clips. El efecto ES el desplazamiento de los planos.
"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.stdout.reconfigure(encoding="utf-8")

MU = Path(r"C:\Users\user\Downloads\MUESTRA-TRANSICION")
OUT = MU / "catalogo"; OUT.mkdir(parents=True, exist_ok=True)
A, B = MU / "A_magenta.mp4", MU / "B_verde.mp4"
FNT = Path(r"C:\Users\user\Downloads\EdicionClaude\fonts\Poppins")
DUR, OFF = 0.5, 1.0          # transición de 0,5 s que arranca al segundo 1

# xfade nativas de movimiento. La familia "smooth" es la misma dirección pero con borde blando.
XF = [
    ("slideright",  "EMPUJA hacia la derecha — B entra corriendo a A"),
    ("slideleft",   "EMPUJA hacia la izquierda"),
    ("slideup",     "EMPUJA hacia arriba"),
    ("slidedown",   "EMPUJA hacia abajo"),
    ("wiperight",   "BARRE a la derecha — A se queda quieto, B lo tapa"),
    ("wipeleft",    "BARRE a la izquierda"),
    ("smoothright", "barrido a la derecha con borde SUAVE"),
    ("smoothleft",  "barrido a la izquierda con borde suave"),
    ("squeezeh",    "APLASTA en horizontal"),
    ("squeezev",    "APLASTA en vertical"),
    ("zoomin",      "ZOOM-IN — B entra creciendo desde el centro"),
    ("circleopen",  "círculo que ABRE desde el centro"),
    ("circleclose", "círculo que CIERRA al centro"),
    ("hrslice",     "tiras horizontales que entran a la derecha"),
    ("diagtr",      "diagonal desde arriba a la derecha"),
]

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("   ERR:", r.stderr[-300:])
    return r.returncode == 0

def clip_xfade(nombre):
    o = OUT / f"{nombre}.mp4"
    return o if run(["ffmpeg", "-y", "-i", str(A), "-i", str(B), "-filter_complex",
                     f"[0:v][1:v]xfade=transition={nombre}:duration={DUR}:offset={OFF},format=yuv420p[v]",
                     "-map", "[v]", "-t", "2.2", "-r", "60", "-c:v", "libx264", "-crf", "14",
                     "-preset", "fast", str(o)]) else None

def clip_zoomout():
    """xfade NO trae zoom-out. Se arma a mano: A se aleja mientras B aparece debajo.
    z va de 1.0 a 0.55 durante la transición; el hueco lo llena B."""
    o = OUT / "zoomout.mp4"
    t0, t1 = OFF, OFF + DUR
    z = f"if(lt(t,{t0}),1,if(gt(t,{t1}),0.55,1-0.45*(t-{t0})/{DUR}))"
    # OJO: `pad` NO acepta eval=frame — congela el centrado del primer cuadro y el clip que se
    # aleja se va corriendo a un costado. El centrado tiene que hacerlo el propio overlay.
    fc = (f"[0:v]scale=1080:1920,setsar=1[a];"
          f"[1:v]scale=1080:1920,setsar=1[b];"
          f"[a]scale=w='trunc(1080*({z})/2)*2':h='trunc(1920*({z})/2)*2':eval=frame[az];"
          f"[b][az]overlay=x='(W-w)/2':y='(H-h)/2':eval=frame,format=yuv420p[v]")
    return o if run(["ffmpeg", "-y", "-i", str(A), "-i", str(B), "-filter_complex", fc,
                     "-map", "[v]", "-t", "2.2", "-r", "60", "-c:v", "libx264", "-crf", "14",
                     "-preset", "fast", str(o)]) else None

def clip_whip():
    """WHIP PAN: el slide del UGC. Es slideleft + desenfoque de movimiento en el pico."""
    o = OUT / "whippan.mp4"
    fc = (f"[0:v][1:v]xfade=transition=slideleft:duration={DUR}:offset={OFF}[x];"
          f"[x]boxblur=enable='between(t,{OFF},{OFF+DUR})':lr=28:lp=1:cr=0:ap=1,format=yuv420p[v]")
    return o if run(["ffmpeg", "-y", "-i", str(A), "-i", str(B), "-filter_complex", fc,
                     "-map", "[v]", "-t", "2.2", "-r", "60", "-c:v", "libx264", "-crf", "14",
                     "-preset", "fast", str(o)]) else None

print("generando…")
hechos = []
for nom, desc in XF:
    if clip_xfade(nom):
        hechos.append((nom, desc)); print(f"  {nom}")
if clip_zoomout():
    hechos.append(("zoomout", "ZOOM-OUT — A se aleja y deja ver B (no está en xfade)")); print("  zoomout")
if clip_whip():
    hechos.append(("whippan", "WHIP PAN — slide + desenfoque de movimiento (el de UGC)")); print("  whippan")

# ---- hoja de contactos: 3 frames del momento del efecto, por transición ----
TW, TH = 132, 234
def fnt(p, s): return ImageFont.truetype(str(FNT / f"Poppins-{p}.ttf"), s)
cols = 3
filas = (len(hechos) + cols - 1) // cols
cw, ch = TW * 3 + 30, TH + 62
sheet = Image.new("RGB", (cw * cols + 30, ch * filas + 30), (250, 249, 247))
d = ImageDraw.Draw(sheet)
tmp = OUT / "_f.png"
for i, (nom, desc) in enumerate(hechos):
    bx, by = 15 + (i % cols) * cw, 15 + (i // cols) * ch
    d.text((bx, by), nom, font=fnt("Bold", 21), fill=(24, 24, 27))
    d.text((bx, by + 26), desc[:52], font=fnt("Regular", 13), fill=(113, 113, 122))
    for k, frac in enumerate([0.25, 0.5, 0.75]):
        t = OFF + DUR * frac
        subprocess.run(["ffmpeg", "-y", "-ss", f"{t:.3f}", "-i", str(OUT / f"{nom}.mp4"),
                        "-frames:v", "1", "-vf", f"scale={TW}:{TH}", str(tmp)], capture_output=True)
        if tmp.exists():
            sheet.paste(Image.open(tmp), (bx + k * (TW + 5), by + 48))
tmp.unlink(missing_ok=True)
hoja = MU / "CATALOGO-TRANSICIONES.jpg"
sheet.save(hoja, quality=93)

# ---- video con todas seguidas ----
lista = OUT / "_all.txt"
lista.write_text("".join(f"file '{(OUT / (n + '.mp4')).as_posix()}'\n" for n, _ in hechos), encoding="utf-8")
todas = MU / "TODAS-LAS-TRANSICIONES.mp4"
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(todas)])
lista.unlink(missing_ok=True)
print(f"\n{len(hechos)} transiciones\n  {hoja}\n  {todas}")
