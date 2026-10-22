"""TÍTULOS + SUBTÍTULOS al estilo de MARCA Mentra («El sonido que no existe») sobre un video ya armado.

    python scripts/presets/titulos_marca.py <video.mp4> <config.json> <salida.mp4>

Reutiliza de `scripts/sonido_que_no_existe/armar_video.py`: `png_renglon` (tipografías A = Red Hat Display 800 con
tracking −1,5 %, B = Instrument Serif ITALIC, sombra difusa), `DESPLAZ` (direcciones de entrada) y las curvas
(cubica / quint / expo, ease-out). NO es un runner de edición: el b-roll y el audio vienen de `editar.py`
(`av_nosubs.mp4`); esto sólo SUPERPONE texto (el audio se copia).

config.json (todo opcional salvo lo que se use):
{
  "timeline": "<proy>/p1/edit/timeline.json",        # de acá salen los tiempos de SALIDA de cada beat y las palabras
  "subs": {"guion": "<proy>/guion.md", "fix": {"consumidos": "con zumbidos"},   # fix: lo que oyó Whisper (minúsculas)
           "base_y": 1384, "size": 96, "hold_max": 0.3, "ass": "<ruta.ass>"},    # UNA palabra, al corte, sin fundido
  "titulos": [
    {"beats": [0, 1],            # o "t0"/"t1" absolutos · t0 = inicio del 1.er beat, t1 = salida del último
     "salida": 0.3,              # ease-in corta antes del corte
     "curva": "expo", "t_ent": 0.9,       # cubica | quint | expo
     "push": 0.07,               # opcional: el bloque crece 7 % parejo hasta t1 (slow push-in)
     "base_y": 460, "interlinea": 110,
     "lineas": [{"partes": [["Mentra Labs", null, "rh"]], "dir": "izq", "ret": 0.0},
                {"partes": [["bienestar auditivo", "dorado", "serif"]], "dir": "abajo", "ret": 0.45}]}
  ]
}
Colores: null = blanco #E8EDF5 · "dorado" = #c1914c. Claves de fuente: rh (A, 92 px) · RH (A, 84) · serif (B, 118).
Verifica palabra por palabra las palabras del sub contra el guión (sale 3 si difieren) y escribe
`<salida>.palabras.json`. Con `subs.ass` escribe además un .ass de una palabra por evento (para `subs_vs_guion`).
"""
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sonido_que_no_existe"))
import armar_video as AV   # noqa: E402
import armar_muestra as A  # noqa: E402
import lamina_tipografia as L  # noqa: E402

W, H = AV.W, AV.H
COL = {None: None, "dorado": L.DORADO, "blanco": None}


def colr(c):
    """None/«blanco» = blanco · «dorado» · o un hex «#RRGGBB» (editor de retoques, modo VO)."""
    if isinstance(c, str) and c.startswith("#"):
        h = c.lstrip("#")
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    return COL[c]

# NUBE de sombra de la marca (Leandro 10-10, v3: «más oscura y con más altura, abajo y arriba; no es tan legible»):
# +28 % de opacidad (fuerza 1,5 → 1,92) y +45 % de altura (copias del halo desplazadas ±DY px); el ancho NO cambia.
SOMBRA_FUERZA, SOMBRA_DY = 1.92, 17
TIT_ESCALA = 1.2   # Leandro 10-10 (v4): títulos de arriba +20 % (tamaño e interlineado). Default; cfg "escala_titulos" lo pisa.
BANDA_Y, BANDA_H = 1250, 260   # banda de los subtítulos (palabras como una sola entrada concat)


def con_sombra_marca(capa, radio=16, fuerza=SOMBRA_FUERZA, dy=SOMBRA_DY):
    from PIL import Image, ImageChops, ImageFilter
    a = capa.split()[3].filter(ImageFilter.GaussianBlur(radio))
    a = ImageChops.lighter(ImageChops.lighter(a, ImageChops.offset(a, 0, -dy)), ImageChops.offset(a, 0, dy))
    a = a.point(lambda v: min(255, int(v * fuerza)))
    sombra = Image.new("RGBA", capa.size, (0, 0, 0, 0))
    sombra.putalpha(a)
    return Image.alpha_composite(sombra, capa)


A.con_sombra = con_sombra_marca   # png_renglon la llama como A.con_sombra


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def palabras_sub(tl, guion_md, fix, hold_max, min_s=0.14):
    """Palabras del VO (tiempos de SALIDA del timeline) con el texto del guión; verifica 1 a 1."""
    wl = []
    for w in tl["words"]:
        k = norm(w["text"])
        rep = {norm(a): b for a, b in fix.items()}.get(k)
        partes = rep.split() if rep else [w["text"]]
        d = (w["e"] - w["s"]) / len(partes)
        for i, p in enumerate(partes):
            wl.append((p, w["s"] + i * d, w["s"] + (i + 1) * d))
    gtok = []
    for ln in Path(guion_md).read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*`\[[A-ZÁÉÍÓÚ ]+ \d+/\d+\]`\s*(.*)", ln)
        if m:
            gtok += m.group(1).split()
    a, b = [norm(x) for x, _, _ in wl], [norm(x) for x in gtok]
    dif = [(i, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y]
    if a != b:
        print(f"!! sub vs guión: {len(a)} palabras vs {len(b)} del guión · primeras diferencias: {dif[:6]}")
        sys.exit(3)
    # una palabra que Whisper dio de < min_s se ADELANTA (toma tiempo del final de la anterior): si no, queda < 3 cuadros
    # y el gate la ve INVISIBLE (18.59 s «el», 0,06 s)
    wl = [list(x) for x in wl]
    for i in range(1, len(wl)):
        falta = min_s - (wl[i][2] - wl[i][1])
        if falta > 0 and wl[i - 1][2] - wl[i - 1][1] - falta >= 0.1:
            nuevo = wl[i][2] - min_s
            wl[i][1] = nuevo
            wl[i - 1][2] = min(wl[i - 1][2], nuevo)
    out = []
    for i, ((_, s, e), g) in enumerate(zip(wl, gtok)):
        sig = wl[i + 1][1] if i + 1 < len(wl) else 1e9
        out.append((g.rstrip(".,;:"), round(s, 3), round(min(sig, e + hold_max), 3)))
    return out


def ass_palabras(pal, ruta, base_y):
    def t(x):
        h, r = divmod(x, 3600)
        m, s = divmod(r, 60)
        return f"{int(h)}:{int(m):02d}:{s:05.2f}"
    ev = "".join(f"Dialogue: 0,{t(s)},{t(e)},Sub,,0,0,,{{\\an2\\pos(540,{base_y})}}{w}\n" for w, s, e in pal)
    Path(ruta).write_text(
        "[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, "
        "PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, "
        "Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: Sub,Red Hat Display,96,"
        "&H00F5EDE8,&H000000FF,&H00000000,&H80000000,1,0,0,0,100,100,-1.5,0,1,0,2,2,60,60,470,1\n\n[Events]\nFormat: Layer, "
        "Start, End, Style, Name, MarginL, MarginR, Effect, Text\n" + ev, encoding="utf-8")


def main():
    video, cfgp, salida = sys.argv[1:4]
    cfg = json.loads(Path(cfgp).read_text(encoding="utf-8"))
    tl = json.loads(Path(cfg["timeline"]).read_text(encoding="utf-8"))
    bt = [b["out"] for b in tl["beats"]]       # [inicio, fin] de cada beat en el video de SALIDA
    tmp = Path(tempfile.mkdtemp(prefix="titulos_marca_"))
    esc_t = cfg.get("escala_titulos", TIT_ESCALA)
    capas = []   # (png, t0, t1, fade_in, dx, dy, fase, curva, t_ent, salida, push, cy)

    for k, tit in enumerate(cfg.get("titulos", [])):
        bs = tit.get("beats")
        t0 = tit["t0"] if "t0" in tit else float(bt[bs[0]][0])
        t1 = tit["t1"] if "t1" in tit else float(bt[bs[-1]][1])
        fase = t0 if tit.get("push") else None
        for r, ln in enumerate(tit["lineas"]):
            partes = [(p[0], colr(p[1]), p[2]) for p in ln["partes"]]
            p = tmp / f"t{k}_{r}.png"
            AV.png_renglon(partes, tit.get("base_y", 460) + int(r * tit.get("interlinea", 110) * esc_t), p, escala=esc_t * ln.get("escala", 1.0))
            dx, dy = AV.DESPLAZ[ln["dir"]]
            sdx, sdy = AV.DESPLAZ[ln["dir_sal"]] if ln.get("dir_sal") else (dx, dy)   # V21: `dir_sal` = hacia dónde SALE (sin la clave, hacia donde entró, como siempre)
            capas.append((p, round(t0 + ln.get("ret", 0.0), 2), t1, 0.35, dx, dy, fase, tit.get("curva", "cubica"),
                          tit.get("t_ent", 0.65), tit.get("salida", 0.3), tit.get("push"), tit.get("base_y", 460) + 50,
                          ln.get("dx", 0), ln.get("dy", 0), sdx, sdy))   # dx/dy: desplazamiento fino de la línea (editor de retoques VO) · sdx/sdy: movimiento de salida

    pal = []
    seq = []   # (png de banda, t0, t1) por palabra: UNA sola entrada concat (65 entradas -loop colgaban ffmpeg)
    sb = cfg.get("subs")
    bandy = BANDA_Y
    if sb:
        pal = palabras_sub(tl, sb["guion"], sb.get("fix", {}), sb.get("hold_max", 0.3))
        from PIL import Image
        size, by = sb.get("size", 96), sb.get("base_y", 1384)
        bandy = max(0, min(H - BANDA_H, by - 134))      # = 1250 con base_y 1384 (default); sigue a base_y si el editor lo mueve
        cpal = {norm(k): hex_rgb(v) for k, v in sb.get("colores_palabra", cfg.get("colores_palabra", {})).items()}
        # 10-10 (Leandro: «las palabras de los ingredientes en MAYÚSCULA»): true = las de colores_palabra; o una lista.
        # Sólo cambia lo que se DIBUJA; el .palabras.json conserva el texto del guión para subs_vs_guion.
        my = sb.get("mayus", False)
        mayus = set(cpal) if my is True else {norm(k) for k in (my or [])}
        for i, (w, s, e) in enumerate(pal):
            p = tmp / f"s{i}.png"
            txt = w.upper() if norm(w) in mayus else w
            if sb.get("nube", True):
                AV.png_renglon([(txt, cpal.get(norm(w)), "rh")], by, p, escala=size / AV.TAM["rh"])
            else:   # subs SIN nube/sombra (opción; default True)
                A.con_sombra = lambda capa: capa
                AV.png_renglon([(txt, cpal.get(norm(w)), "rh")], by, p, escala=size / AV.TAM["rh"])
                A.con_sombra = con_sombra_marca
            im = Image.open(p).convert("RGBA")
            bb = im.getchannel("A").getbbox()
            if bb and (bb[1] < bandy or bb[3] > bandy + BANDA_H):
                sys.exit(f"palabra {w!r} fuera de la banda {bandy}..{bandy + BANDA_H}: {bb}")
            im.crop((0, bandy, W, bandy + BANDA_H)).save(p)
            seq.append((p, s, e))
        if sb.get("ass"):
            ass_palabras(pal, sb["ass"], by - 34)
        Path(str(salida) + ".palabras.json").write_text(json.dumps(pal, ensure_ascii=False), encoding="utf-8")
        print(f"ok subs: {len(pal)} palabras == guión (palabra por palabra)")
        # V21 (editor de retoques): RENGLÓN EXTRA del sub = `subs.renglones` [{t0, t1, lado: arriba|abajo, texto, n?}] (lo agrega Leandro con el «+»).
        # Texto EXTRA (no es voz): mismo estilo que el sub (Red Hat Display 800, nube), pegado arriba o abajo de la palabra (1,18 alturas de
        # letra × n), sólo entre t0 y t1, con un fundido corto. No entra a `.palabras.json` ni al .ass (no es del guión). Sin la clave, nada cambia.
        for rr, rx in enumerate(sb.get("renglones") or []):
            txt_x = str(rx.get("texto") or "").strip()
            if not txt_x or float(rx["t1"]) <= float(rx["t0"]):
                continue
            pitch = round(size * 1.18) * max(1, int(rx.get("n") or 1))
            px_ = tmp / f"x{rr}.png"
            if not sb.get("nube", True):
                A.con_sombra = lambda capa: capa
            AV.png_renglon([(txt_x, None, "rh")], by + (-pitch if rx.get("lado") == "arriba" else pitch), px_, escala=size / AV.TAM["rh"])
            A.con_sombra = con_sombra_marca
            capas.append((px_, round(float(rx["t0"]), 2), round(float(rx["t1"]), 2), 0.12, 0, 0, None, "cubica", 0.2, 0.12, None, by + 50))
            print(f"ok renglón extra del sub ({rx.get('lado')}, {rx['t0']}-{rx['t1']} s): «{txt_x}»")

    args, fc, prev = ["-i", video], [], "0:v"
    nsub = 0
    if seq:
        from PIL import Image
        vac = tmp / "vacio.png"
        Image.new("RGBA", (W, BANDA_H), (0, 0, 0, 0)).save(vac)
        lst, t = [], 0.0
        for p, s0, e0 in seq:
            if s0 > t + 1e-3:
                lst.append((vac, s0 - t))
            lst.append((p, e0 - max(s0, t)))
            t = e0
        lst.append((vac, 5.0))
        txt = "".join(f"file '{Path(p).as_posix()}'\nduration {d:.4f}\n" for p, d in lst) + f"file '{vac.as_posix()}'\n"
        (tmp / "subs.txt").write_text(txt, encoding="utf-8")
        args += ["-f", "concat", "-safe", "0", "-i", str(tmp / "subs.txt")]
        fc.append("[1:v]format=rgba[sb]")
        fc.append(f"[0:v][sb]overlay=x=0:y={bandy}:eof_action=pass[os]")
        prev, nsub = "os", 1
    for k, (p, t0, t1, fd, dx, dy, fase, curva, t_ent, sal, push, cy, *ofs) in enumerate(capas):
        ox = oy = 0
        if not push:   # recorta el PNG a su caja (71 capas de 1080x1920 RGBA agotaban la RAM: ffmpeg 4 GB y colgado)
            from PIL import Image
            im = Image.open(p)
            bb = im.getchannel("A").getbbox()
            if bb:
                im.crop(bb).save(p)
                ox, oy = bb[0], bb[1]
        # SIN `-t` en la entrada -loop: con `-t` finito (que termina antes que el video) ffmpeg se CUELGA al llegar al
        # EOF de esa entrada (~5 s, 1 fps, 1,6-4 GB); el largo lo pone el `-t` de salida.
        args += ["-loop", "1", "-framerate", "30", "-i", str(p)]
        es_sub = curva is None
        cad = "format=rgba"
        if push:
            S = f"(1+{push}*clip((t-{fase})/{t1 - fase:.2f},0,1))"
            cad += f",scale=w='trunc(iw*{S}/2)*2':h='trunc(ih*{S}/2)*2':eval=frame"
        if not es_sub:
            cad += f",fade=t=in:st={t0}:d={fd}:alpha=1,fade=t=out:st={t1 - sal:.2f}:d={sal}:alpha=1"
        fc.append(f"[{k + 1 + nsub}:v]{cad}[c{k}]")
        if es_sub:
            x = y = "0"
        else:
            pp = f"clip((t-{t0})/{t_ent},0,1)"
            mov = {"cubica": f"pow(1-{pp},3)", "quint": f"pow(1-{pp},5)", "expo": f"pow(2,-10*{pp})"}[curva]
            ps = f"pow(clip((t-{t1 - sal:.2f})/{sal},0,1),3)"      # salida: ease-in corta, hacia donde entró (la mitad)
            sdx_, sdy_ = (ofs[2], ofs[3]) if len(ofs) > 3 else (dx, dy)     # V21: la salida puede ir hacia otro lado que la entrada
            x = f"{dx}*{mov}+{sdx_ * 0.4}*{ps}" if (dx or sdx_) else "0"
            y = f"{dy}*{mov}+{sdy_ * 0.4}*{ps}" if (dy or sdy_) else "0"
            if push:
                x = f"{x}+{W / 2}*(1-{S})"
                y = f"{y}+{cy}*(1-{S})"
        ox, oy = ox + (ofs[0] if ofs else 0), oy + (ofs[1] if ofs else 0)
        x, y = f"{ox}+{x}", f"{oy}+{y}"
        fc.append(f"[{prev}][c{k}]overlay=x='{x}':y='{y}':enable='between(t,{t0},{t1})'[o{k}]")
        prev = f"o{k}"
    from PIL import Image, ImageDraw
    idx = 1 + nsub + len(capas)
    wpal = {}
    for w, s0, e0 in pal:
        wpal.setdefault(norm(w), []).append((s0, e0))
    # LOGO (reemplaza un título): recorte a su alfa, ancho `ancho`, centrado, centro en `cy`; entra DESDE ARRIBA (ease-out)
    # y SIEMPRE con curva de opacidad (1-(1-p)^3), nunca en seco ni lineal.
    for k, lg in enumerate(cfg.get("logo", [])):
        bs = lg.get("beats")
        t0 = lg["t0"] if "t0" in lg else float(bt[bs[0]][0])
        t1 = lg["t1"] if "t1" in lg else float(bt[bs[-1]][1])
        im = Image.open(lg["png"]).convert("RGBA")
        im = im.crop(im.getchannel("A").getbbox())
        ancho = lg.get("ancho", 620)
        im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
        pad = 70
        cv = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
        cv.paste(im, (pad, pad), im)
        if lg.get("nube", True):
            cv = con_sombra_marca(cv)
        pl = tmp / f"logo{k}.png"
        cv.save(pl)
        fy = round(lg.get("cy", 470) - cv.height / 2)
        fx = round((W - cv.width) / 2) + (round(lg["cx"] - W / 2) if "cx" in lg else 0)   # cx: centro X (default 540)
        te, sal = lg.get("t_ent", 0.9), lg.get("salida", 0.3)
        pp = f"clip((t-{t0})/{te},0,1)"
        ps = f"pow(clip((t-{t1 - sal:.2f})/{sal},0,1),3)"
        dy0 = -(fy + cv.height)
        op = f"(1-pow(1-clip((T-{t0})/{te},0,1),3))*(1-pow(clip((T-{t1 - sal:.2f})/{sal},0,1),2))"
        args += ["-loop", "1", "-framerate", "30", "-i", str(pl)]
        fc.append(f"[{idx}:v]format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='alpha(X,Y)*{op}'[lg{k}]")
        fc.append(f"[{prev}][lg{k}]overlay=x={fx}:y='{fy}+{dy0}*pow(2,-10*{pp})+{dy0 * 0.4}*{ps}':enable='between(t,{t0},{t1})'[ol{k}]")
        prev, idx = f"ol{k}", idx + 1
    # INSERT de video (recorte 1:1 centrado, esquinas redondeadas, sin audio) entre dos palabras del sub; opacidad corta.
    for k, ins in enumerate(cfg.get("insert", [])):
        t0 = wpal[norm(ins["desde_palabra"])][0][0] if "desde_palabra" in ins else ins["t0"]
        t1 = wpal[norm(ins["hasta_palabra"])][-1][1] if "hasta_palabra" in ins else ins["t1"]
        lado, rad, cy = ins.get("lado", 560), ins.get("radio", 32), ins.get("cy", 470)
        mk = Image.new("L", (lado * 4, lado * 4), 0)
        ImageDraw.Draw(mk).rounded_rectangle([0, 0, lado * 4 - 1, lado * 4 - 1], radius=rad * 4, fill=255)
        pm = tmp / f"mask{k}.png"
        mk.resize((lado, lado), Image.LANCZOS).save(pm)
        fd = ins.get("fade", 0.2)
        args += ["-ss", f"{ins.get('in', 0)}", "-t", f"{t1 - t0 + 0.2:.3f}", "-i", ins["clip"], "-loop", "1", "-framerate", "30", "-i", str(pm)]
        fc.append(f"[{idx}:v]crop='min(iw,ih)':'min(iw,ih)',scale={lado}:{lado},fps=30,setpts=PTS-STARTPTS+{t0}/TB,format=rgba[iv{k}]")
        fc.append(f"[{idx + 1}:v]format=gray[im{k}]")
        # APERTURA (default "arriba_abajo", t_ent 0,25 s, expo ease-out): máscara que revela el recuadro del borde superior al
        # inferior (esquinas redondeadas intactas, van en la máscara). Sumada a la curva de opacidad `fade`. "apertura": null = sin wipe.
        wipe = ""
        if ins.get("apertura", "arriba_abajo") == "arriba_abajo":
            te = ins.get("t_ent", 0.25)
            pw = f"if(gte(T-{t0},{te}),1,1-pow(2,-10*clip((T-{t0})/{te},0,1)))"
            wipe = f",geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='alpha(X,Y)*lt(Y,{lado}*{pw}+0.5)'"
        fc.append(f"[iv{k}][im{k}]alphamerge{wipe},fade=t=in:st={t0}:d={fd}:alpha=1,fade=t=out:st={t1 - fd:.3f}:d={fd}:alpha=1[ic{k}]")
        fc.append(f"[{prev}][ic{k}]overlay=x={(W - lado) // 2 + (round(ins["cx"] - W / 2) if "cx" in ins else 0)}:y={round(cy - lado / 2)}:eof_action=pass:enable='between(t,{t0},{t1})'[oi{k}]")
        prev, idx = f"oi{k}", idx + 2
    script = tmp / "fc.txt"
    script.write_text(";".join(fc), encoding="utf-8")
    # 11-10 (editor VO): `-t out_end` (21,975) > el video de entrada (21,967 = 659 cuadros) estiraba el último cuadro a 660 y el cierre
    # veía un «micro-plano» de 0,025 s al final (`micro_plano` ROJO no declarable) → nunca más largo que el video que llega.
    try:
        dv = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
                                  capture_output=True, text=True).stdout.strip())
    except Exception:  # noqa: BLE001
        dv = None
    # (`-t` deja pasar el cuadro cuyo pts es < t: 21,9667 < 21,967 → un 660.º cuadro; media cuadro menos lo evita)
    t_out = min(tl["out_end"], dv - 0.5 / 30) if dv else tl["out_end"]
    cmd = ["ffmpeg", "-nostdin", "-v", "warning", "-stats", "-y", *args, "-filter_complex_script", str(script), "-map", f"[{prev}]", "-map", "0:a?",
           "-t", f"{t_out:.3f}", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "copy", str(salida)]
    (tmp / "cmd.json").write_text(json.dumps(cmd), encoding="utf-8")
    with open(tmp / "ffmpeg.log", "w", encoding="utf-8") as lg:   # a archivo (no PIPE): evita bloqueos por buffer
        r = subprocess.run(cmd, stdout=lg, stderr=subprocess.STDOUT, text=True)
    r.stderr = Path(tmp / "ffmpeg.log").read_text(encoding="utf-8", errors="replace")
    if r.returncode:
        sys.exit(r.stderr[-1500:])
    print("ok", salida)


if __name__ == "__main__":
    main()
