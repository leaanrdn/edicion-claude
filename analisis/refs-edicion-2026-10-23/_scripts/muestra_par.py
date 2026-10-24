"""Muestra REFERENCIA | NUESTRO, lado a lado, para los recursos fabricados (refs 23-10).

Leandro 23-10: «las muestras deben mostrar: lo fabricado por ti + referencia».

Por cada `fabricado/<NOMBRE>/` con `par.json` + `nuestro.mp4` arma
`Downloads/MUESTRAS-RECURSOS/MUESTRA-<NOMBRE>.mp4` (1080x1024):
  barra de 64 px con los rótulos · izquierda la referencia (vNN, t0-t1) · derecha lo nuestro.
Dos pasadas seguidas: 1.ª con el AUDIO de la referencia, 2.ª con el NUESTRO (el rótulo dice cuál suena).
Además deja `fabricado/<NOMBRE>/hoja.jpg` (4 momentos de la 1.ª pasada, 2x2) para el PDF.

Uso: python muestra_par.py [NOMBRE ...]     (sin nombres = todos los que tengan par.json + nuestro.mp4)
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
BASE = AQUI.parent                      # analisis/refs-edicion-2026-10-23
FAB = BASE / "fabricado"
DOWN = Path("C:/Users/user/Downloads")
SALIDA = DOWN / "MUESTRAS-RECURSOS"
REFS = json.loads((AQUI / "refs.json").read_text(encoding="utf-8"))
FUENTE = Path("C:/Users/user/Downloads/EdicionClaude/fonts-tools/gfonts/Poppins/Poppins-Bold.ttf")
W, H, BARRA = 540, 960, 64
PALABRAS = Path("C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/"
                "0e53d610-dc9a-49f9-95d9-cc99186653d0/scratchpad/refs")       # <vNN>/words.json (Whisper)
FIN_ORACION = (".", "?", "!", "…")


def energia(p, t0, d):
    """RMS cada 20 ms del audio de p entre t0 y t0+d (mono 16 kHz)."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(t0, 0):.3f}", "-t", f"{d:.3f}", "-i", str(p),
                          "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32)
    return np.array([np.sqrt(np.mean(a[i:i + 320] ** 2)) for i in range(0, len(a) - 319, 320)])


def pausa_real(ref, t0, t1):
    """Primer silencio ≥ 0,10 s desde t1 (energía < 25 % de la voz del tramo), en su mitad; None si no hay en 3 s."""
    voz = energia(ref, t0, max(t1 - t0, 0.5))
    hab = voz[voz > np.percentile(voz, 40)] if len(voz) > 10 else voz
    if not len(hab):
        return None
    bajo = energia(ref, t1 - 0.04, 3.2) < 0.25 * np.median(hab)
    for i in range(len(bajo) - 4):
        if bajo[i:i + 5].all():
            n = 5
            while i + n < len(bajo) and bajo[i + n] and n < 25:
                n += 1
            return round(max(t1, t1 - 0.04 + (i + n / 2) * 0.02), 2)
    return None


def fin_de_frase(ref, vid, t0, t1):
    """La ref termina cuando el que habla TERMINA LA FRASE, nunca a mitad (Leandro 23-10, DETRAS cortaba en «silue-»).

    Gana el PRIMER fin de frase que encuentre cualquiera de las dos vías:
    - palabras de Whisper: sigue mientras la frase continúa (sin puntuación y hueco < 0,25 s) y corta en el mínimo de
      energía antes de la palabra siguiente (Whisper marca 0,1-0,27 s tarde);
    - la PAUSA REAL por energía (Whisper no siempre puntúa: v11 corría 2,8 s hasta el recurso siguiente).
    """
    p = pausa_real(ref, t0, t1)
    w, oracion = fin_por_palabras(ref, vid, t1)
    if w is not None and (w < t1 or oracion):                    # corte hacia atrás, o fin de ORACIÓN a ≤ 2,5 s
        return w
    return min(x for x in (p, w) if x is not None) if (p or w) else t1


def fin_por_palabras(ref, vid, t1):
    """(fin, es_fin_de_oración)."""
    wj = PALABRAS / vid / "words.json"
    if not wj.exists():
        print(f"  ⚠ {vid}: sin words.json, la ref corta por energía o en {t1}")
        return None, False
    w = json.loads(wj.read_text(encoding="utf-8"))
    w = w if isinstance(w, list) else w.get("words", [])
    ws = sorted((float(x["start"]), float(x["end"]), str(x.get("word", x.get("text", ""))).strip()) for x in w)
    antes = [k for k, x in enumerate(ws) if x[0] < t1]
    if not antes:
        return t1, False
    punt = (".", "?", "!", "…", ",", ";", ":")                  # coma = pausa: vale
    j = antes[-1]

    def silencio(a, b):                                          # mínimo de energía entre el fin de a y el inicio de b
        a0 = a - 0.25
        e = energia(ref, a0, b + 0.05 - a0)
        if len(e) < 3:
            return a
        return round(a0 + (int(np.argmin(np.convolve(e, np.ones(3) / 3, mode="same"))) + 0.5) * 0.02, 2)

    # t1 cae apenas arrancada una frase nueva (< 0,4 s) y terminarla lleva > 1,5 s: se corta ANTES de ella
    # (CHIPS «Deja de utilizar…» sumaba 2,8 s del recurso siguiente); si no, se termina la frase (no se pierde el recurso)
    atras = None
    if j > 0 and t1 - ws[j][0] < 0.4 and (ws[j - 1][2].endswith(punt) or ws[j][0] - ws[j - 1][1] >= 0.25):
        atras = silencio(ws[j - 1][1], ws[j][0])
    # 1.º el FIN DE ORACIÓN (. ? ! …) si está a ≤ 2,5 s: cortar en una coma también es «a mitad» (Leandro 23-10;
    # TARJETA y X2 terminaban en «…a la noche,» sin «debajo de la lengua.»)
    k = j
    while k + 1 < len(ws) and not ws[k][2].endswith(FIN_ORACION) and ws[k + 1][0] - t1 < 2.5:
        k += 1
    if ws[k][2].endswith(FIN_ORACION) and ws[k][1] - t1 <= 2.5:
        sig = ws[k + 1][0] if k + 1 < len(ws) else ws[k][1] + 0.6
        oracion = max(t1, silencio(ws[k][1], sig))
        return (atras, False) if atras is not None and oracion - t1 > 1.5 else (oracion, True)
    while (j + 1 < len(ws) and not ws[j][2].endswith(punt)
           and ws[j + 1][0] - ws[j][1] < 0.25 and ws[j + 1][0] - t1 < 3.0):
        j += 1
    sig = ws[j + 1][0] if j + 1 < len(ws) else ws[j][1] + 0.6
    adelante = max(t1, silencio(ws[j][1], sig))
    return (atras if atras is not None and adelante - t1 > 1.5 else adelante), False


def dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def tiene_audio(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                        "-of", "csv=p=0", str(p)], capture_output=True, text=True)
    return bool(r.stdout.strip())


def barra(izq, der, suena, ruta):
    im = Image.new("RGB", (2 * W, BARRA), (18, 18, 18))
    d = ImageDraw.Draw(im)
    for i, txt in enumerate((izq, der)):
        activo = (i == 0) == (suena == "ref")
        color = (255, 214, 10) if activo else (200, 200, 200)
        t = ("SUENA · " if activo else "") + txt
        tam = 22                        # el rótulo nunca invade la otra mitad (DESENFOQUE 23-10)
        f = ImageFont.truetype(str(FUENTE), tam)
        while d.textlength(t, font=f) > W - 24 and tam > 14:
            tam -= 1
            f = ImageFont.truetype(str(FUENTE), tam)
        while d.textlength(t, font=f) > W - 24:
            t = t[:-2] + "…"
        d.text((i * W + W // 2, BARRA // 2), t, font=f, fill=color, anchor="mm")
    d.line([(W, 0), (W, BARRA)], fill=(90, 90, 90), width=2)
    im.save(ruta)


def armar(nombre):
    car = FAB / nombre
    crudo = (car / "par.json").read_bytes()
    try:
        par = json.loads(crudo.decode("utf-8"))
    except UnicodeDecodeError:          # algún agente lo guarda en cp1252 (Windows)
        par = json.loads(crudo.decode("cp1252"))
    nuestro = car / "nuestro.mp4"
    ref = DOWN / REFS[par["ref"]]["archivo"]
    t0, t1 = float(par["t0"]), float(par["t1"])
    t1_frase = fin_de_frase(ref, par["ref"], t0, t1)
    if abs(t1_frase - t1) > 0.005 and t1_frase > t0 + 0.5:
        print(f"  {nombre}: la ref cortaba a mitad de frase en {t1} → corta en el fin de frase {t1_frase}")
        t1 = t1_frase
    d_ref, d_nos = t1 - t0, dur(nuestro)
    e = energia(nuestro, 0, d_nos)
    if len(e) > 10 and e[-5:].mean() > 0.25 * np.median(e[e > np.percentile(e, 30)]):
        print(f"  ⚠⚠ {nombre}: NUESTRO termina con VOZ (a mitad de frase) → re-render con DUR hasta el silencio del fin "
              f"de la frase de A; una muestra así NO se pasa a Leandro (23-10)")
    # 1.ª pasada = lo que dura la REF (suena la ref) · 2.ª = lo que dura lo NUESTRO (suena lo nuestro).
    # El lado más corto NUNCA se congela (Leandro 23-10, STICKER: «ese freeze al final jamás debe ir»): funde a negro.
    D1, D2 = round(d_ref, 3), round(d_nos, 3)

    def lado(ent, d, Dk, sal):
        if d >= Dk - 0.01:
            return f"[{ent}]trim=duration={Dk},setpts=PTS-STARTPTS[{sal}];"
        return (f"[{ent}]fade=t=out:st={max(d - 0.13, 0):.3f}:d=0.13,tpad=stop_mode=add:"
                f"stop_duration={Dk - d + 0.1:.3f}:color=black,trim=duration={Dk},setpts=PTS-STARTPTS[{sal}];")

    tmp = Path(tempfile.mkdtemp(prefix="muestra_"))
    rot_ref = f"REFERENCIA · {par['ref']} · {t0:.1f}-{t1:.1f} s".replace(".", ",")
    rot_nos = f"NUESTRO · {par.get('nombre', nombre)}"
    barra(rot_ref, rot_nos, "ref", tmp / "b1.png")
    barra(rot_ref, rot_nos, "nos", tmp / "b2.png")
    fc = (
        f"[0:v]fps=30,scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,setsar=1,"
        f"split[r1][r2];[1:v]fps=30,scale={W}:{H},setsar=1,split[n1][n2];"
        + lado("r1", d_ref, D1, "ra") + lado("n1", d_nos, D1, "na")
        + lado("r2", d_ref, D2, "rb") + lado("n2", d_nos, D2, "nb")
        + f"[ra][na]hstack,pad={2 * W}:{H + BARRA}:0:{BARRA}[s1];[rb][nb]hstack,pad={2 * W}:{H + BARRA}:0:{BARRA}[s2];"
        f"[s1][2:v]overlay=0:0:shortest=1[v1];[s2][3:v]overlay=0:0:shortest=1[v2];"
        f"[{'0' if tiene_audio(ref) else '4'}:a]aresample=48000,apad,atrim=duration={D1},asetpts=PTS-STARTPTS[a1];"
        f"[{'1' if tiene_audio(nuestro) else '4'}:a]aresample=48000,apad,atrim=duration={D2},asetpts=PTS-STARTPTS[a2];"
        f"[v1][a1][v2][a2]concat=n=2:v=1:a=1[v][a]"
    )
    if not tiene_audio(nuestro):
        print(nombre, "⚠ nuestro.mp4 SIN audio: la 2.ª pasada va muda")
    SALIDA.mkdir(exist_ok=True)
    out = SALIDA / f"MUESTRA-{nombre.replace('_', '-')}.mp4"
    cmd = ["ffmpeg", "-y", "-v", "error", "-ss", f"{t0}", "-t", f"{d_ref}", "-i", str(ref), "-i", str(nuestro),
           "-loop", "1", "-i", str(tmp / "b1.png"), "-loop", "1", "-i", str(tmp / "b2.png"),
           "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
           "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-pix_fmt", "yuv420p",
           "-crf", "20", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(nombre, "ERROR", r.stderr[-600:])
        return
    # hoja para el PDF: 4 momentos de la 1.ª pasada (20/40/60/80 %), 2x2
    tiles = []
    for k, frac in enumerate((0.2, 0.4, 0.6, 0.8)):
        png = tmp / f"h{k}.png"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{D1 * frac:.3f}", "-i", str(out), "-frames:v", "1",
                        str(png)], capture_output=True)
        tiles.append(Image.open(png).convert("RGB"))
    tw, th = tiles[0].size
    hoja = Image.new("RGB", (2 * tw + 12, 2 * th + 12), (255, 255, 255))
    for k, t in enumerate(tiles):
        hoja.paste(t, ((k % 2) * (tw + 12), (k // 2) * (th + 12)))
    hoja.thumbnail((1400, 1400))
    hoja.save(car / "hoja.jpg", quality=85)
    (car / "muestra.json").write_text(json.dumps({"pasada1": D1, "pasada2": D2, "t1_ref": t1}), encoding="utf-8")
    print(f"{nombre}: {out} · {D1 + D2:.1f} s")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    nombres = sys.argv[1:] or sorted(p.parent.name for p in FAB.glob("*/par.json") if (p.parent / "nuestro.mp4").exists())
    for n in nombres:
        armar(n)
