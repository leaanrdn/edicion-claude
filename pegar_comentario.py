# -*- coding: utf-8 -*-
"""Pega la captura de comentario sobre el video, SIN TAPAR LA CARA.

    python pegar_comentario.py <video.mp4> <comentario.png> <salida.mp4> [job.json] [--lateral]

**Molde fijo** (Leandro, 2026-08-03 · revisado el 2026-08-13): el comentario entra en el **primer
frame y EN SECO** (sin fundido, ni de entrada ni de salida) y **se queda hasta la primera pausa
de la RESPUESTA**, nunca menos de su **lectura exacta (22-10: max(0,8 s, letras/17), sin el piso de 3 s)**. Antes se iba con el final de la pregunta
y quedaba demasiado corto para leerlo. Va **centrado**, en la banda libre que deje la cara.

`--lateral` es el **recurso para cuando no entra centrado**: lo achica, lo manda a un costado y lo
mete entre la cara y los subtítulos. Hizo falta en R33-c1, un plano tan cerrado que la cara no
dejaba banda; ahí además se bajaron los subs 40 px (`mv` 520 → 480) para abrir ese hueco.

La cara se **detecta** sobre los frames del tramo visible: una posición fija no cumple la regla,
porque según el encuadre el avatar queda alto, bajo o llenando el cuadro. El piso de la banda sale
del `mv` real del job (los subs se anclan a esa distancia del borde inferior).
"""
import json, subprocess, sys
from pathlib import Path

import cv2

sys.stdout.reconfigure(encoding="utf-8")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
LAT = "--lateral" in sys.argv
src, card, dst = Path(args[0]), Path(args[1]), Path(args[2])
job = Path(args[3]) if len(args) > 3 else src.parent / "job.json"
# 20-10 (Leandro): la card de Downloads/comments/ se pega SIEMPRE desde su versión sin fondo (sin damero ni contorno)
sys.path.insert(0, str(Path(__file__).parent / "scripts" / "componer"))
card_orig = card   # (22-10, T8) el nombre del archivo de Downloads/comments/ ES el texto del comentario: de ahí salen las letras
try:
    from limpiar_comentarios import ruta_limpia
    card = ruta_limpia(card)
except Exception as _e:
    print(f"⚠ sin versión limpia de la card ({_e})")

H = 1920
SAFE_TOP = 0          # 22-10 (T1): zona segura FUERA; el borde de arriba es y=0 (antes 230)
MARGEN = 34           # aire entre la tarjeta y la cara / los subs
LATERAL = 48          # margen contra el borde: el comentario va al costado, no centrado
# ⛔ LA CARD DE COMENTARIO MIDE 50–55 % DEL ANCHO (Leandro, 2026-09-22): ni más chica (ilegible)
# ni más grande (domina el cuadro). En 1080 px = 540–594. Se apunta al 55 % y se achica hacia el
# 50 % sólo lo que haga falta para entrar en la banda; si ni al 50 % entra, NO se achica más —
# se reporta y se elige otra banda / se coloca a mano (--x/--y/--ancho).
W_FRAME  = 1080
ANCHO_45 = int(0.55 * W_FRAME)   # 594 — tope de legibilidad
ANCHO_40 = int(0.50 * W_FRAME)   # 540 — piso de legibilidad
ANCHO_MAX = ANCHO_45  # (lateral) — mismo criterio 50–55 %
ANCHO_MIN = ANCHO_40


def ffprobe(p, campo):
    return subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                           f"stream={campo}", "-of", "csv=p=0", str(p)],
                          capture_output=True, text=True).stdout.strip()


# EN SECO (Leandro, 2026-08-13): la tarjeta aparece y desaparece de golpe, sin fundido. Además
# de ser lo pedido, alinea esto con la regla de la casa —los overlays van ESTÁTICOS, sin
# animación ([[overlays-sin-animacion-sin-tapar-caras]])—, que el fundido venía incumpliendo.
FADE_IN = 0.0
FADE_OUT = 0.0
MIN_LIMPIO = 3.0      # (VIEJO, sólo FALLBACK si no se sabe el texto de la card) segundos ENTERA en pantalla
# (22-10, T8) La card dura su LECTURA EXACTA: >= max(0,8 s, letras/17), SIN tope ni piso de 3 s. Las letras salen de `--letras=N`, o del
# nombre del archivo de la card (Downloads/comments/<texto del comentario>.png). Sin ninguno de los dos (nombre sin espacios) → se avisa y
# se usa el piso viejo de MIN_LIMPIO.
LECTURA_MIN_S, LECTURA_LETRAS_S = 0.8, 17.0


def segundos_lectura(letras):
    return max(LECTURA_MIN_S, letras / LECTURA_LETRAS_S)


def letras_de_la_card(path_orig):
    """Letras (sin espacios ni signos) del comentario, o None si el nombre del archivo no es un texto legible."""
    for a in sys.argv[1:]:
        if a.startswith("--letras="):
            return int(float(a.split("=", 1)[1]))
    st = Path(path_orig).stem
    if " " not in st.strip():
        return None
    return sum(1 for ch in st if ch.isalnum())


PAUSA = 0.15         # hueco entre palabras que cuenta como pausa respirable


def fin_de_la_pregunta(job_path, desde=0.0):
    """Hasta cuándo se ve (Leandro, 2026-08-13 — antes se iba con la pregunta).

    La tarjeta **NO se va cuando termina la pregunta**: se queda hasta la **primera pausa de la
    RESPUESTA**, y nunca menos de `MIN_LIMPIO` segundos desde que quedó limpia. Las dos
    condiciones tienen que cumplirse, así que se corta en la primera pausa que cae **después**
    del piso — de esa forma siempre termina sobre un silencio y nunca a mitad de una palabra.

    Medido en R41: las pausas reales del habla son de 0,15 a 0,36 s, por eso `PAUSA` va en 0,15.
    """
    # ⚠ el piso incluye las DOS transiciones: "3 s limpio" son 3 s a opacidad plena, y la salida
    # arranca FADE_OUT antes de `hasta`. Sin sumarlo, en el c1 quedaban 2,85 s enteros.
    _let = letras_de_la_card(card_orig)
    if _let is None:
        print(f"⚠ no sé las letras de la card: piso viejo de {MIN_LIMPIO} s (pasá --letras=N para la lectura exacta)")
        _dur = MIN_LIMPIO
    else:
        _dur = segundos_lectura(_let)
        print(f"   card: {_let} letras → lectura {_dur:.2f} s (max(0,8 s, letras/17), sin tope de 3 s)")
    piso = desde + FADE_IN + _dur + FADE_OUT
    tl = job_path.parent / "timeline.json"
    if not tl.exists():
        return round(piso, 2)
    ws = json.loads(tl.read_text(encoding="utf-8"))["words"]
    i = next((k for k, w in enumerate(ws)
              if w["text"].rstrip().endswith(("?", ".", "!")) and w["e"] > 1.2), None)
    if i is None:
        return round(piso, 2)
    for a, b in zip(ws[i:], ws[i + 1:]):
        if b["s"] - a["e"] >= PAUSA and a["e"] >= piso:
            return round(a["e"], 2)
    return round(piso, 2)


def piso_subs(job_path):
    """Techo de la zona de subtítulos, calculado con el `mv` real del job."""
    mv, fs = 470, 134
    if job_path.exists():
        j = json.loads(job_path.read_text(encoding="utf-8"))
        mv, fs = j.get("mv", mv), j.get("sub", fs)
    return H - mv - fs - 20


def banda_caras(video, hasta_s, desde_s=0.0):
    """(y0, y1) de las caras en el tramo visible, en píxeles de 1920. None si no hay."""
    cap = cv2.VideoCapture(str(video))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    alto = cap.get(cv2.CAP_PROP_FRAME_HEIGHT) or H
    det = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    # el haar tira FALSOS POSITIVOS sobre texturas (en el c2, todo b-roll, "vio" una cara de 402 a
    # 1556; en el c1, manos y caja "eran" cara de 1000 a 1399). Solo cuenta lo que aparece en
    # >=50 % de los frames: la cara real del c1 salía en 11 de 11 y el fantasma en 3 de 11.
    filas, vistos = [], 0
    for k in range(int(desde_s * fps), int(hasta_s * fps), max(1, int(fps // 4))):
        cap.set(cv2.CAP_PROP_POS_FRAMES, k)
        ok, fr = cap.read()
        if not ok:
            break
        vistos += 1
        e = alto / H
        for (x, y, w, h) in det.detectMultiScale(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY),
                                                 1.12, 6, minSize=(70, 70)):
            filas.append((int(y / e), int((y + h) / e), int((x + w / 2) / e)))
    cap.release()
    if not filas or not vistos:
        return None
    from collections import Counter
    c = Counter(b for a, z, _ in filas for b in range(a // 100, z // 100 + 1))
    solidas = [b for b, n in c.items() if n >= max(2, vistos * 0.5)]
    if not solidas:
        return None
    cx = sum(f[2] for f in filas) / len(filas)
    return min(solidas) * 100, (max(solidas) + 1) * 100, cx


# --desde / --hasta: ventana explícita. El default (fin de la 1ª oración) es el molde de un hook
# con pregunta; no sirve cuando la tarjeta acompaña un bloque entero (el c8 LEE el mensaje) ni
# cuando la cita no arranca en el primer frame (el c5 pregunta recién en el 2º bloque).
def _opt(nombre, defecto):
    for a in sys.argv[1:]:
        if a.startswith(nombre + "="): return float(a.split("=", 1)[1])
    return defecto
desde = _opt("--desde", 0.0)
hasta = _opt("--hasta", fin_de_la_pregunta(job, desde))
techo_subs = piso_subs(job)
ancho0, alto0 = int(ffprobe(card, "width")), int(ffprobe(card, "height"))

# ── OVERRIDE MANUAL (Leandro, 2026-09-22) ────────────────────────────────────
# La detección auto FALLA en encuadres centrales con subs altos (cuerpo mv~700 →
# piso de subs y~1066): la reply-card landscape (1440×810) no entra en las bandas
# y el haar SOBREESTIMA el mentón ~150 px. Antes había que colocar a mano con un
# script aparte. Ahora: mirás UN frame y pasás la posición exacta. Es el camino
# recomendado para talking-head central / pizarra / cabina.
#   python pegar_comentario.py final.mp4 card.png out.mp4 [job] --ancho=460 --x=300 --y=786
# --x/--y en píxeles de 1080×1920; si omitís --x va centrado; si omitís --y va a SAFE_TOP.
XMAN, YMAN, WMAN = _opt("--x", -1), _opt("--y", -1), _opt("--ancho", -1)
if WMAN > 0:
    ancho = int(WMAN)
    alto = round(alto0 * ancho / ancho0)
    x = int(XMAN) if XMAN >= 0 else (1080 - ancho) // 2
    y_ini = int(YMAN) if YMAN >= 0 else SAFE_TOP
    usar = card
    if ancho != ancho0:
        usar = card.with_name(card.stem + f"_{ancho}.png")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(card), "-vf", f"scale={ancho}:-1",
                        str(usar)], capture_output=True)
    fc = (f"[1:v]format=rgba[c];"
          f"[0:v][c]overlay={x}:{y_ini}:enable='between(t,{desde:.2f},{hasta:.2f})'[v]")
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-loop", "1",
                        "-t", f"{hasta + 1:.2f}", "-i", str(usar), "-filter_complex", fc,
                        "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-crf", "17",
                        "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", str(dst)],
                       capture_output=True, text=True)
    if r.returncode:
        print("FFMPEG ERR:", r.stderr[-1200:]); sys.exit(1)
    print(f"{dst.name}  ·  {ancho}px MANUAL en ({x},{y_ini})  ·  {desde:.2f} a {hasta:.2f}s  "
          f"·  ⚠ verificá el frame (que NO tape cara ni subtítulo)")
    sys.exit(0)

caras = banda_caras(src, hasta, desde)

if caras:
    cy0, cy1, cx = caras
else:
    cy0 = cy1 = 0
    cx = 540

if LAT:
    # entre la cara y los subs, a un costado
    y_ini = (cy1 + MARGEN) if caras else SAFE_TOP + 110
    disp = techo_subs - MARGEN - y_ini
    lado = "derecha" if cx < 540 else "izquierda"
    tope, piso = ANCHO_MAX, ANCHO_MIN
else:
    # centrado: la banda más ancha que deje la cara, arriba o abajo
    arriba = cy0 - MARGEN - SAFE_TOP if caras else 0
    abajo = techo_subs - MARGEN - (cy1 + MARGEN) if caras else techo_subs - SAFE_TOP - 110
    if not caras:
        y_ini, disp, lado = SAFE_TOP + 110, abajo, "centrado"
    elif abajo >= arriba:
        y_ini, disp, lado = cy1 + MARGEN, abajo, "centrado, debajo de la cara"
    else:
        y_ini, disp, lado = SAFE_TOP, arriba, "centrado, arriba de la cara"
    tope, piso = min(ancho0, ANCHO_45), ANCHO_40   # 40–45 % del ancho (legibilidad); nunca más chica

ancho = min(tope, ancho0)
alto = round(alto0 * ancho / ancho0)
while alto > disp and ancho > piso:
    ancho -= 20
    alto = round(alto0 * ancho / ancho0)
if not LAT and lado.endswith("arriba de la cara"):
    y_ini = cy0 - MARGEN - alto

if alto > disp:
    print(f"!! NO ENTRA{' (lateral)' if LAT else ''}: banda de {disp} px "
          f"(cara hasta y {cy1}, subs desde y {techo_subs}); la tarjeta mide {alto} px.")
    if not LAT:
        print("   Probar con --lateral, y bajar los subs 40 px si sigue sin entrar.")
    sys.exit(1)

usar = card
if ancho != ancho0:
    usar = card.with_name(card.stem + f"_{ancho}.png")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(card), "-vf", f"scale={ancho}:-1",
                    str(usar)], capture_output=True)

if LAT:
    x = LATERAL if lado == "izquierda" else 1080 - ancho - LATERAL
else:
    x = (1080 - ancho) // 2
tr = ""
if FADE_IN > 0:
    tr += f",fade=t=in:st={desde:.2f}:d={FADE_IN}:alpha=1"
if FADE_OUT > 0:
    tr += f",fade=t=out:st={hasta - FADE_OUT:.2f}:d={FADE_OUT}:alpha=1"
fc = (f"[1:v]format=rgba{tr}[c];"
      f"[0:v][c]overlay={x}:{y_ini}:enable='between(t,{desde:.2f},{hasta:.2f})'[v]")
r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-loop", "1",
                    # `-t` es opción de ENTRADA: limita el PNG en bucle, no la salida. Sin esto
                    # el bucle es infinito y ffmpeg encodea hasta llenar el disco.
                    "-t", f"{hasta + 1:.2f}", "-i", str(usar), "-filter_complex", fc,
                    "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-crf", "17",
                    "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", str(dst)],
                   capture_output=True, text=True)
if r.returncode:
    print("FFMPEG ERR:", r.stderr[-1200:]); sys.exit(1)
print(f"{dst.name}  ·  {ancho}px {lado} en y={y_ini}  ·  {desde:.2f} a {hasta:.2f}s"
      f"  (cara hasta {cy1}, subs desde {techo_subs})")
