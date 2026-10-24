# -*- coding: utf-8 -*-
"""texto_detras.py — PALABRA o CIFRA gigante DETRÁS (o DELANTE) de la cabeza (23-10, de fabricado/DETRAS · v08a · v08b · v13a).

    python scripts/componer/texto_detras.py <edit/> <textos.json>      (Python: .venv-voz o el de editar.py, con cv2+PIL)

textos.json = lista (o {"textos": [...]}) de:
  {"texto": "PITIDO", "t0": 2.0, "t1": 3.2, "fuente": "Montserrat/static/Montserrat-Black.ttf",
   "color": [245,239,224], "capa": "detras"|"delante", "oscuro": 0.52, "tam": 260, "onset": 2.0}
  - t0/t1: segundos del video (t0 = onset de la palabra − 2 cuadros; con "onset" se calcula solo). Sin fundido: entra por
    MOVIMIENTO + RECORTE (sube 45 px en 4 cuadros, cortado por su propia línea de base) y SALE seco en t1.
  - fuente: ttf (ruta, o relativa a EdicionClaude/fonts/ y fonts-tools/gfonts/); default Montserrat Black. Sin borde (trazo).
  - colores: opcional, lista RGB/"#hex" UNO POR RENGLÓN (p. ej. ["#FFFFFF","#FF6B5B"]); cada renglón se verifica por separado.
  - color: RGB / "#hex" (default crema). Contraste WCAG >= 4,5 sobre el fondo REAL medido en cuadros del tramo: si no llega
    prueba blanco, el verde oscuro (8,26,17) y negro; si ninguno, "oscuro" (fondo × k, p. ej. 0,52 como DETRAS) y blanco.
  - capa "detras" (default): el texto va ENTRE el fondo y la persona (recorte RVM). Línea de base = tope del pelo + cap/3 (la
    cabeza tapa COMO MÁXIMO el tercio de abajo de las letras; el pelo se mide en el material, el más alto del tramo).
  - capa "delante": encima de la persona SIN recortarla; NO puede tapar la cara: va en el hueco de arriba (centro entre y=0 y el pelo),
    con sombreado negro detrás (sin borde). Si el hueco no da para cap >= 60 px -> error.
  REGLAS DURAS (si no cumple: ERROR, no dibuja): <= 8 caracteres por renglón contando espacios, máx. 2 renglones («\\n» o 1 espacio);
  centrado en x=540, ancho <= 88 %; tope de las letras >= 24 px del borde de arriba (sin zona segura: bordes 0 y 1920).
Hace, sobre `edit/av_nosubs.mp4` ANTES del zoom y de los subs: copia previa `edit/av_nosubs_predetras.mp4` (re-correr no apila), audio
copiado. Necesita `_compose/video_concat_alfa.mp4` + `video_concat_frente.mp4` (mismos cuadros que av_nosubs): si faltan los hace con
el recorte estándar (matte_matanyone.py: RVM + SAM; MatAnyone dormido). La ventana debe caer sobre A-ROLL (no sobre b-roll full).
Va DESPUÉS de build/cards y ANTES de `zoom_tramos --aplicar`, subs y cartel; un rebuild pisa av_nosubs -> volver a correrlo.
El sub: mientras el texto vive el sub sigue (no es cartel); si el sub choca, `mv_zonas`/`ocultar_sub` como con cualquier texto.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[2]
W, H = 1080, 1920
VERDE_T = (8, 26, 17)
CREMA = (245, 239, 224)
RISE, RISE_F = 45, 4


def lin(c):
    c = np.asarray(c, np.float32) / 255
    return np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def lum(rgb):
    l = lin(rgb)
    return 0.2126 * l[..., 0] + 0.7152 * l[..., 1] + 0.0722 * l[..., 2]


def contraste(bg, col):
    lb, lt = lum(bg), float(lum(np.array(col, np.float32)))
    return np.where(lb > lt, (lb + .05) / (lt + .05), (lt + .05) / (lb + .05))


def resolver_fuente(f):
    for base in (None, RAIZ / "fonts", RAIZ / "fonts-tools" / "gfonts"):
        p = Path(f) if base is None else base / f
        if p.exists():
            return str(p)
    sys.exit(f"ERROR: fuente no encontrada: {f}")


def color(c):
    if isinstance(c, str):
        c = c.lstrip("#")
        return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
    return tuple(int(v) for v in c)


def leer(path, gray=False):
    cmd = ["ffmpeg", "-v", "error", "-i", str(path), "-f", "rawvideo", "-pix_fmt", "gray" if gray else "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = W * H * (1 if gray else 3)
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape((H, W) if gray else (H, W, 3))
    p.wait()


def fps_de(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0",
                        str(v)], capture_output=True, text=True).stdout.strip().rstrip(",")
    a, b = r.split("/")
    return float(a) / float(b)


def tope_pelo(cnts):
    """fila del tope de la persona: primera fila con >= 12 px de alfa > 128 (descarta ruido/manos sueltas finas)."""
    tops = []
    for cnt in cnts:
        idx = np.where(cnt >= 12)[0]
        tops.append(int(idx[0]) if len(idx) else H)
    return min(tops)


def capa_glifos(lineas, ttf, sz):
    """-> (alfa HxW float 0..1 SIN recorte, base_y, cap, top) ; las posiciones se fijan luego con `y_base`."""
    f = ImageFont.truetype(ttf, sz)
    cap = -f.getbbox("H", anchor="ls")[1]
    return f, cap


def dibujar(lineas, f, cap, base_y, rise=0, solo=None):
    """alfa del bloque con la ÚLTIMA línea en base_y; rise>0 = desplazado hacia abajo y recortado por su propia línea de base.
    solo=i dibuja únicamente el renglón i (color por renglón)."""
    im = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(im)
    paso = int(round(cap * 1.28))
    n = len(lineas)
    for i, ln in enumerate(lineas):
        if solo is not None and i != solo:
            continue
        by = base_y - (n - 1 - i) * paso + rise
        d.text((W / 2, by), ln, font=f, fill=255, anchor="ms")
    a = np.asarray(im, np.float32) / 255
    if rise > 0:
        a[int(base_y + 3):] = 0
    return a


def ajustar(lineas, ttf, cap_max, ancho_max=0.88 * W):
    """mayor tamaño tal que ancho de la línea más larga <= ancho_max y cap <= cap_max."""
    lo, hi = 20, 900
    while lo < hi:
        m = (lo + hi + 1) // 2
        f = ImageFont.truetype(ttf, m)
        w = max(f.getbbox(l, anchor="ls")[2] - f.getbbox(l, anchor="ls")[0] for l in lineas)
        cap = -f.getbbox("H", anchor="ls")[1]
        if w <= ancho_max and cap <= cap_max:
            lo = m
        else:
            hi = m - 1
    return lo


def validar(t):
    txt = t["texto"].strip()
    lineas = txt.split("\n") if "\n" in txt else ([txt] if len(txt) <= 8 else txt.split(" ", 1))
    if len(lineas) > 2 or any(len(l) > 8 or not l for l in lineas):
        sys.exit(f"ERROR: «{txt}» no cumple la regla (<= 8 caracteres por renglón contando espacios, máx. 2 renglones): {[len(l) for l in lineas]}")
    return [l.strip() for l in lineas]


def asegurar_recorte(edit):
    c = edit / "_compose"
    if (c / "video_concat_alfa.mp4").exists() and (c / "video_concat_frente.mp4").exists():
        return
    py = RAIZ / ".venv-matanyone" / "env" / "Scripts" / "python.exe"
    print("recorte estándar (RVM + SAM) ->", c)
    c.mkdir(exist_ok=True)
    subprocess.run([str(py), str(RAIZ / "scripts/componer/matte_matanyone.py"), str(edit / "video_concat.mp4"), "--out", str(c)],
                   check=True, env={**__import__("os").environ, "PYTHONUTF8": "1"})


def main():
    edit, spec = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    S = json.loads(spec.read_text(encoding="utf-8"))
    S = S["textos"] if isinstance(S, dict) else S
    av, pre = edit / "av_nosubs.mp4", edit / "av_nosubs_predetras.mp4"
    if (edit / "av_nosubs_sin_zoom.mp4").exists():
        sys.exit("ERROR: av_nosubs.mp4 ya tiene el ZOOM aplicado (hay av_nosubs_sin_zoom.mp4): el recorte es del cuadro SIN zoom. "
                 "Restaurá av_nosubs_sin_zoom.mp4 -> av_nosubs.mp4, borrá av_nosubs_sin_zoom.mp4 y av_nosubs_predetras.mp4, corré esto y después zoom_tramos --aplicar.")
    if not pre.exists():
        shutil.copy2(av, pre)
        print("copia previa:", pre)
    asegurar_recorte(edit)
    fps = fps_de(pre)
    alfa_p = edit / "_compose/video_concat_alfa.mp4"
    cnts = [(a > 128).sum(axis=1) for a in leer(alfa_p, gray=True)]      # por cuadro: px de persona por fila
    nf = len(cnts)
    P = []
    for t in S:
        lineas = validar(t)
        ttf = resolver_fuente(t.get("fuente", "Montserrat/static/Montserrat-Black.ttf"))
        capa = t.get("capa", "detras")
        t0 = t["onset"] - 2 / fps if "onset" in t else t["t0"]
        f0, f1 = max(0, int(round(t0 * fps))), min(nf, int(round(t["t1"] * fps)))
        pelo = tope_pelo(cnts[f0:f1])
        if capa == "detras":
            cap_max = int(1.5 * (pelo - 24))        # base = pelo + cap/3 -> tope = pelo - 2cap/3 >= 24
        elif capa == "delante":
            cap_max = int((pelo - 48) / (1 + 0.28 * (len(lineas) - 1)))
            if cap_max < 60:
                sys.exit(f"ERROR: «{t['texto']}» DELANTE: el hueco sobre el pelo (y=0..{pelo}) no da para letras de >= 60 px de cap.")
        else:
            sys.exit(f"ERROR: capa «{capa}» (detras|delante)")
        cap_max = min(cap_max, int(t.get("tam", 99999)))
        sz = ajustar(lineas, ttf, cap_max)
        f = ImageFont.truetype(ttf, sz)
        cap = -f.getbbox("H", anchor="ls")[1]
        n = len(lineas)
        if capa == "detras":
            base = pelo + int(cap / 3)
        else:                                       # centro del bloque en el centro del hueco 0..pelo
            alto = cap + (n - 1) * int(round(cap * 1.28))
            base = int(pelo / 2 + alto / 2)
        top = base - (cap + (n - 1) * int(round(cap * 1.28)))
        if top < 24:
            sys.exit(f"ERROR: «{t['texto']}» el tope de las letras queda en y={top} (< 24 px del borde).")
        wmax = max(f.getbbox(l, anchor="ls")[2] - f.getbbox(l, anchor="ls")[0] for l in lineas)
        P.append(dict(t=t, lineas=lineas, f=f, cap=cap, base=base, top=top, f0=f0, f1=f1, capa=capa, pelo=pelo, ttf=ttf,
                      col=color(t.get("color", CREMA)), osc=t.get("oscuro"), sz=sz, wmax=wmax))
        print(f"«{' / '.join(lineas)}» {capa} cuadros {f0}-{f1} ({f0 / fps:.2f}-{f1 / fps:.2f} s) pelo y={pelo} tam {sz} cap {cap} "
              f"base y={base} tope y={top} ancho {wmax} px ({wmax / W:.0%})")

    # lectura de cuadros: pre, frente, alfa
    need = set()
    for p in P:
        p["muestra"] = np.linspace(p["f0"], p["f1"] - 1, 5).astype(int)
        need |= set(int(i) for i in p["muestra"])
    base_in, alfa = {}, {}
    for i, (x, a) in enumerate(zip(leer(pre), leer(alfa_p, gray=True))):
        if i in need:
            base_in[i], alfa[i] = x, a
    assert i + 1 == nf, f"cuadros distintos: pre {i + 1} alfa {nf}"
    # color final por contraste (cuadros de muestra, p10 sobre los píxeles de letra no tapados por la persona)
    for p in P:
        a_full = dibujar(p["lineas"], p["f"], p["cap"], p["base"])
        muestra = p["muestra"]
        n_l = len(p["lineas"])
        dados = [color(c) for c in p["t"]["colores"]] if p["t"].get("colores") else [p["col"]] * n_l
        if len(dados) != n_l:
            sys.exit(f"ERROR: «{p['t']['texto']}» tiene {n_l} renglón(es) y {len(dados)} color(es) en «colores».")
        masks = [dibujar(p["lineas"], p["f"], p["cap"], p["base"], solo=j) > 0.9 for j in range(n_l)]
        sh_full = cv2.GaussianBlur(a_full, (0, 0), 14)[..., None] if p["capa"] == "delante" else None
        k = p["osc"] or 1.0
        elegido = None
        for kk in ([k] if k != 1.0 else [1.0, 0.52]):
            cols, wc = [], 99
            for j in range(n_l):
                cj = None
                for c in ([dados[j], (255, 255, 255), VERDE_T, (0, 0, 0)] if kk == 1.0 else [dados[j], (255, 255, 255)]):
                    vals = []
                    for i in muestra:
                        x = base_in[i].astype(np.float32) * kk
                        if sh_full is not None:
                            x = x * (1 - 0.65 * sh_full)
                        sel = masks[j] & ((alfa[i] < 128) if p["capa"] == "detras" else True)
                        if sel.sum() > 50:
                            vals.append(np.percentile(contraste(x[sel], c), 10))
                    if vals and min(vals) >= 4.5:
                        cj = c
                        wc = min(wc, min(vals))
                        break
                if cj is None:
                    break
                cols.append(cj)
            if len(cols) == n_l:
                elegido = (cols, kk, wc)
                break
        if not elegido:
            sys.exit(f"ERROR: «{p['t']['texto']}» no alcanza contraste 4,5 con ningún color/oscurecido (muestra de {len(muestra)} cuadros).")
        p["cols"], p["k"], p["wcag"] = elegido
        print(f"«{p['t']['texto']}» colores {p['cols']} fondo x{p['k']} contraste WCAG p10 {p['wcag']:.2f}")

    tmp = av.with_suffix(".tmp_detras.mp4")
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", f"{fps}", "-i", "-",
           "-i", str(pre), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p",
           "-c:a", "copy", str(tmp)]
    wr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    cache = {}
    for i, (x, fr_i, al_i) in enumerate(zip(leer(pre), leer(edit / "_compose/video_concat_frente.mp4"), leer(alfa_p, gray=True))):
        act = [p for p in P if p["f0"] <= i < p["f1"]]
        if not act:
            wr.stdin.write(x.tobytes())
            continue
        xf = x.astype(np.float32)
        a = cv2.GaussianBlur(al_i.astype(np.float32) / 255, (0, 0), 0.8)[..., None]
        out = xf
        for p in act:
            u = i - p["f0"]
            rise = int(round(RISE * (1 - (u + 1) / RISE_F) ** 3)) if u < RISE_F else 0
            key = (id(p), rise)
            if key not in cache:
                cache[key] = [dibujar(p["lineas"], p["f"], p["cap"], p["base"], rise, solo=j)[..., None] for j in range(len(p["lineas"]))]
            ms = cache[key]
            if p["capa"] == "detras":
                out = out * (1 - a) * p["k"] + out * a if p["k"] != 1.0 else out
            else:
                sh = cv2.GaussianBlur(np.maximum.reduce(ms)[..., 0], (0, 0), 14)[..., None]
                out = out * (1 - 0.65 * sh)
            for m, c in zip(ms, p["cols"]):
                out = out * (1 - m) + np.array(c, np.float32) * m
            if p["capa"] == "detras":
                out = out * (1 - a) + fr_i.astype(np.float32) * a
        wr.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes())
    wr.stdin.close()
    wr.wait()
    if wr.returncode:
        sys.exit("ERROR ffmpeg")
    shutil.move(str(tmp), str(av))
    print("OK ->", av)


if __name__ == "__main__":
    main()
