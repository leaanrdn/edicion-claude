"""marco_pip.py — compone un a-roll ENMARCADO sobre un fondo (madera) + PIPs de croma + carteles
+ inserts a pantalla completa, y re-mezcla la voz con la música. Escribe <edit>/av_nosubs.mp4.

Nació con R64-c2 (réplica de `tinn4`): la mujer de blazer en un panel inclinado sobre madera, la
que dice el hook en PIP abajo-izquierda, el hombre que reacciona en PIP abajo-derecha toda la
pieza, carteles blancos y 4 inserts 3D a pantalla completa con el hombre encima.

    python scripts/componer/marco_pip.py <carpeta edit/>

Todo lo que es de la pieza vive en `<edit>/compose.json` (este script no lleva rutas):
  fondo_textura : "madera" (procedural, se cachea en _textura.png) o ruta a una imagen
  marco         : {ancho, cx, cy, angulo_deg, sombra} — OPCIONAL: sin marco el a-roll va a pantalla
                  completa y todos los inserts también (R64-c3, réplica de tinn5)
  voz_reemplazo : [{src, t0, t1, src_t0}]  — el tramo [t0,t1] de la voz lo dice OTRO clip
                  (ganancia igualada por RMS de voz contra el tramo que reemplaza)
  inserts       : [{src, t0, t1, src_t0, marco}]  — marco:true (default) = ADENTRO del panel, como
                  tinn4; marco:false = pantalla completa (la placa final)
                  + `zona: [x,y,w,h]` = el insert va a ese recuadro, no a pantalla completa (SPLIT de
                  R64-c6: [0,1188,1080,732], la mitad de abajo; el a-roll sigue arriba). `zona_default`
                  en la raíz lo aplica a todos; `zona: [0,0,1080,1920]` fuerza pantalla completa.
  pips          : [{src, t0, t1, src_t0, loop: "boomerang"|null, key, sim, blend, crop:[x,y,w,h],
                    ancho, x, y}]
                  sin croma: `mask` en vez de `key` (la máscara de `matte_pip.py`, `_compose/matte.mp4`)
                  y `src` = video_concat.mp4 con src_t0 = t0 (la persona que habla, en sincro)
  carteles      : [{texto, t0, t1, cx, cy, fs, caja, angulo_deg, ancho_max}]
Rutas relativas de compose.json se resuelven contra la carpeta del job (`root`).

Idempotente: lee SIEMPRE video_concat.mp4 + spine.wav (salidas del build), nunca su propia salida.
La música sale del job.json con la MISMA cadena que build.py::music_mux (voz −14, música music_lufs).
"""
import json, subprocess, sys, math, re
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
from pip_estandar import pips_ancho

EDIT = Path(sys.argv[1]).resolve()
J = json.load(open(EDIT / "job.json", encoding="utf-8"))
C = json.load(open(EDIT / "compose.json", encoding="utf-8"))
# 03-11 (F2, controles bien de entrada): inserts y pips al cuadro y al corte ANTES de componer (bordes_broll
# queda como alarma). Se reescribe compose.json para que los gates midan lo mismo que se renderizó.
import anclar_broll as AB
_antes = json.dumps(C, sort_keys=True)
_notas = AB.anclar_compose(EDIT, C)
if _notas or json.dumps(C, sort_keys=True) != _antes:
    import shutil
    shutil.copy2(EDIT / "compose.json", EDIT / "compose.json.bak-anclar")
    (EDIT / "compose.json").write_text(json.dumps(C, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    for _n in _notas: print("  ancla", _n)
ROOT = Path(J["root"])
MUSDIR = Path(__file__).resolve().parents[2] / "MUSIC"
FONTDIR = Path(__file__).resolve().parents[2] / "fonts"
W, H, FPS = 1080, 1920, 30

def P(p):   # relativa: primero la carpeta edit/ (video_concat, _compose/matte), después la raíz del job
    p = Path(p); return p if p.is_absolute() else ((EDIT / p) if (EDIT / p).exists() else (ROOT / p))
def run(cmd): r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace");  \
    (r.returncode and sys.exit("ffmpeg falló:\n" + r.stderr[-3000:])); return r
def dur(p): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(p)],capture_output=True,text=True).stdout)

TMP = EDIT / "_compose"; TMP.mkdir(exist_ok=True)
VC, SP = EDIT / "video_concat.mp4", EDIT / "spine.wav"
D = dur(VC)

# ---------------------------------------------------------------- textura de fondo
def madera(path):
    rng = np.random.default_rng(7)
    y = np.arange(H)[:, None]; x = np.arange(W)[None, :]
    def ruido(escy, escx, n):
        g = rng.random((H // escy + 2, W // escx + 2))
        return np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(float) / 255
    warp = ruido(120, 400, 0) * 60 + ruido(40, 160, 0) * 12
    veta = np.sin((y + warp) / 7.0) * 0.5 + np.sin((y + warp * 1.7) / 2.3) * 0.25
    fibra = ruido(3, 60, 0) - 0.5
    manchas = ruido(160, 500, 0) - 0.5
    t = 0.55 + 0.18 * veta + 0.22 * fibra + 0.35 * manchas
    base = np.array([96, 48, 24], float); oscuro = np.array([48, 20, 8], float)
    img = oscuro + (base - oscuro) * np.clip(t, 0, 1.6)[..., None]
    Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(path)

tex = C.get("fondo_textura", "madera")
if tex == "madera":
    TEX = EDIT / "_textura.png"
    if not TEX.exists(): madera(TEX)
else: TEX = P(tex)

# ---------------------------------------------------------------- carteles (PNG)
EMO = ImageFont.truetype(r"C:\Windows\Fonts\seguiemj.ttf", 109)
def es_emoji(ch): o = ord(ch); return o >= 0x1F000 or 0x2600 <= o <= 0x27BF
def runs(linea):
    out, cur, emo = [], "", None
    for ch in linea:
        if ord(ch) == 0xFE0F: continue
        e = es_emoji(ch)
        if emo is None or e == emo: cur += ch
        else: out.append((cur, emo)); cur = ch
        emo = e
    if cur: out.append((cur, emo))
    return out
def cartel_png(c, path):
    fs = c.get("fs", 58); caja = c.get("caja", True)
    f = ImageFont.truetype(str(FONTDIR / "Poppins" / "Poppins-SemiBold.ttf"), fs)
    lineas = c["texto"].split("\n")
    def ancho(l):
        return sum((f.getlength(s) if not e else fs * 1.15) for s, e in runs(l))
    lh = int(fs * 1.25); padx, pady = int(fs * 0.45), int(fs * 0.28)
    bw = int(max(ancho(l) for l in lineas)) + 2 * padx; bh = lh * len(lineas) + 2 * pady
    im = Image.new("RGBA", (bw + 40, bh + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if caja: d.rounded_rectangle([20, 20, 20 + bw, 20 + bh], radius=int(fs * 0.3), fill=(255, 255, 255, 255))
    for i, l in enumerate(lineas):
        xx = 20 + (bw - ancho(l)) / 2; yy = 20 + pady + i * lh
        for s, e in runs(l):
            if e:
                em = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
                ImageDraw.Draw(em).text((0, 0), s[0], font=EMO, embedded_color=True)
                em = em.crop(em.getbbox() or (0, 0, 1, 1)); k = fs * 1.0 / max(em.size)
                em = em.resize((max(1, int(em.width * k)), max(1, int(em.height * k))), Image.LANCZOS)
                im.alpha_composite(em, (int(xx + fs * 0.08), int(yy + (lh - em.height) / 2)))
                xx += fs * 1.15
            else:
                if caja: d.text((xx, yy), s, font=f, fill=(0, 0, 0, 255))
                else: d.text((xx, yy), s, font=f, fill=(255, 255, 255, 255), stroke_width=max(2, fs // 18), stroke_fill=(0, 0, 0, 255))
                xx += f.getlength(s)
    if caja:   # sombra suave para despegarlo del fondo
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([24, 26, 24 + bw, 26 + bh], radius=int(fs * 0.3), fill=(0, 0, 0, 90))
        sh = sh.filter(ImageFilter.GaussianBlur(6)); sh.alpha_composite(im); im = sh
    a = c.get("angulo_deg", 0)
    if a: im = im.rotate(-a, expand=True, resample=Image.BICUBIC)   # PIL gira antihorario con +; angulo_deg + = horario
    im.save(path)
    return int(c["cx"] - im.width / 2), int(c["cy"] - im.height / 2), im.size

# ---------------------------------------------------------------- voz
def pcm(src, t0=0.0, d=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-i", str(src)] + (["-t", f"{d:.3f}"] if d else []) + ["-f", "f32le", "-ac", "1", "-ar", "48000", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).copy()
def rms_voz(a):
    fr = a[: len(a) // 960 * 960].reshape(-1, 960); r = np.sqrt((fr ** 2).mean(1) + 1e-12)
    v = r[r > r.max() * 0.1]; return float(np.sqrt((v ** 2).mean())) if len(v) else 1e-6
voz = pcm(SP)
for vr in C.get("voz_reemplazo", []):
    t0, t1 = vr["t0"], vr["t1"]; i0, i1 = int(t0 * 48000), int(t1 * 48000)
    nuevo = pcm(P(vr["src"]), vr.get("src_t0", 0.0), t1 - t0)[: i1 - i0]
    g = rms_voz(voz[i0:i1]) / rms_voz(nuevo); nuevo = nuevo * g
    f = int(0.012 * 48000); nuevo[-f:] *= np.linspace(1, 0, f)   # 12 ms en el borde: sin chasquido
    voz[i0:i1] = 0; voz[i0:i0 + len(nuevo)] = nuevo
    print(f"voz reemplazada {t0:.3f}-{t1:.3f} s con {Path(vr['src']).name} (ganancia x{g:.2f})")
VOZ = TMP / "voz.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", str(VOZ)], input=voz.tobytes())

# ---------------------------------------------------------------- video
# ⛔ TODO se alinea a la GRILLA DE CUADROS de la salida (R64-c3, 2026-09-23). Antes cada capa se
# habilitaba en `between(t,t0,t1)` con su primer cuadro en `+t0/TB`: con fuentes a 24 fps el fps=30
# redondeaba ese primer cuadro al SIGUIENTE, y en el cuadro t0 no había capa → se veía 1 cuadro del
# a-roll de abajo en 20 de 28 cambios de insert (el «bug» entre clips). Ahora la capa arranca 2
# cuadros ANTES (mismo contenido, trim desde antes) y el enable va en medios cuadros: dos capas
# consecutivas se tocan sin hueco ni solape.
def grilla(t0, t1, src_t0=0.0):
    f0, f1 = round(t0 * FPS), round(t1 * FPS)
    pre = min(2, int(src_t0 * FPS + 1e-6))
    cad = (f"trim=start={src_t0 - pre / FPS:.4f}:duration={(f1 - f0 + pre + 2) / FPS:.4f},setpts=PTS-STARTPTS,"
           f"fps={FPS},setpts=PTS+{f0 - pre}/({FPS}*TB)")
    return cad, f"between(t,{(f0 - 0.5) / FPS:.4f},{(f1 - 0.5) / FPS:.4f})"

ins, fc = ["-loop", "1", "-framerate", str(FPS), "-t", f"{D:.3f}", "-i", str(TEX), "-i", str(VC)], []
n = 2
# `freeze`: [{t0, t1, src_t}] — el a-roll QUIETO en esa ventana, en el cuadro `src_t` (default t0).
# R64-c2 (Leandro, 2026-09-24): en tinn4 la de blazer queda CONGELADA mientras la de bordó (PIP) dice
# el hook (medido: diff 0,1 entre cuadros de 0 a 6,8 s). Moviendo la boca sin sonido se lee como un error.
AR = "1:v"
for k, z in enumerate(C.get("freeze", [])):
    png = TMP / f"freeze{k}.png"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(VC), "-vf", f"select='gte(t,{z.get('src_t', z['t0']):.3f})'",
         "-frames:v", "1", str(png)])
    ins += ["-loop", "1", "-framerate", str(FPS), "-t", f"{D:.3f}", "-i", str(png)]
    fc.append(f"[{AR}][{n}:v]overlay=0:0:enable='{grilla(z['t0'], z['t1'])[1]}'[fz{k}]"); AR = f"fz{k}"; n += 1
    print(f"freeze {k}: a-roll quieto {z['t0']:.2f}-{z['t1']:.2f} s en el cuadro de {z.get('src_t', z['t0']):.2f} s")
m = C.get("marco")
if m:   # a-roll ENMARCADO sobre la textura (tinn4)
    a = math.radians(m.get("angulo_deg", 0)); pw = m["ancho"]; ph = int(round(pw * H / W / 2) * 2)
    fc.append(f"[0:v]scale={W}:{H},setsar=1,format=rgba[bg]")
    # inserts DENTRO del marco (default, como tinn4): reemplazan el a-roll ANTES de escalar/girar el panel
    src_pan = AR; dentro = [it for it in C.get("inserts", []) if it.get("marco", True)]
    for k, it in enumerate(dentro):
        ins += ["-i", str(P(it["src"]))]; cad, en = grilla(it["t0"], it["t1"], it.get("src_t0", 0))
        fc.append(f"[{n}:v]{cad},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1[im{k}]")
        fc.append(f"[{src_pan}][im{k}]overlay=0:0:eof_action=pass:enable='{en}'[pm{k}]"); src_pan = f"pm{k}"; n += 1
    fc.append(f"[{src_pan}]scale={pw}:{ph},setsar=1,format=rgba,rotate={a:.5f}:ow=rotw({a:.5f}):oh=roth({a:.5f}):c=none,split[pan][pan2]")
    sb = m.get("sombra", 0.5)
    fc.append(f"[pan2]colorchannelmixer=rr=0:gg=0:bb=0:aa={sb},boxblur=18:1[sh]")
    fc.append(f"[bg][sh]overlay=x={m['cx']}-overlay_w/2+10:y={m['cy']}-overlay_h/2+16[b0]")
    fc.append(f"[b0][pan]overlay=x={m['cx']}-overlay_w/2:y={m['cy']}-overlay_h/2[b1]")
else:   # sin marco (tinn5): el a-roll a pantalla completa; los inserts van todos a pantalla completa
    fc.append(f"[{AR}]scale={W}:{H},setsar=1,format=rgba[b1]")
    for it in C.get("inserts", []): it["marco"] = False
def desplazar(it, w, h):
    """28-10 (H66 ad5/ad6 #70): `"desplazar_x": N` en un insert = corre el fondo N px (+ derecha, − izquierda) y estira el
    borde que queda vacío (fillborders smear; mirror duplica el objeto). Era ffmpeg a mano (pad+fillborders+crop)."""
    d = int(round(float(it.get("desplazar_x") or 0) / 2)) * 2      # par: yuv420p
    if not d:
        return ""
    lado = "left" if d > 0 else "right"
    return f",pad={w + abs(d)}:{h}:{max(d, 0)}:0,fillborders={lado}={abs(d)}:mode=smear,crop={w}:{h}:{max(-d, 0)}:0"
cur = "b1"
for k, it in enumerate([it for it in C.get("inserts", []) if not it.get("marco", True)]):   # pantalla completa (placa)
    ins += ["-i", str(P(it["src"]))]; cad, en = grilla(it["t0"], it["t1"], it.get("src_t0", 0))
    zx, zy, zw, zh = it.get("zona") or C.get("zona_default") or (0, 0, W, H)   # zona = recuadro (split de R64-c6)
    fund = int(it.get("fundido", C.get("fundido", 130)))
    if zw == W and zy > 0 and zy + zh >= H and fund > 1:
        # 07-10 (Leandro: «LAS PANTALLAS DIVIDIDAS SIEMPRE CON EL CORTE ENTRE AMBOS ENCUADRES … DEGRADADO/MERGE»): una zona
        # que es la FRANJA de abajo a todo el ancho es un split → la costura va en DEGRADÉ de `fundido` px centrado en zy
        # (como split_aroll.py). Antes: overlay recto. `"fundido": 0` = recto (sólo a pedido).
        f2 = fund // 2
        hz = zh + f2
        fc.append(f"[{n}:v]{cad},scale={zw}:{hz}:force_original_aspect_ratio=increase,crop={zw}:{hz}{desplazar(it, zw, hz)},setsar=1,format=rgba,"
                  f"geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(lt(Y,{fund}),255*(Y+0.5)/{fund},255)'[in{k}]")
        fc.append(f"[{cur}][in{k}]overlay={zx}:{zy - f2}:eof_action=pass:enable='{en}'[bi{k}]"); cur = f"bi{k}"; n += 1
        continue
    fc.append(f"[{n}:v]{cad},scale={zw}:{zh}:force_original_aspect_ratio=increase,crop={zw}:{zh}{desplazar(it, zw, zh)},setsar=1[in{k}]")
    fc.append(f"[{cur}][in{k}]overlay={zx}:{zy}:eof_action=pass:enable='{en}'[bi{k}]"); cur = f"bi{k}"; n += 1
for k, p in enumerate(C.get("pips", [])):
    src = P(p["src"]); d_ = p["t1"] - p["t0"]
    if p.get("loop") == "boomerang":
        bm = TMP / f"pip{k}_boomerang.mp4"
        if not bm.exists():
            run(["ffmpeg", "-y", "-i", str(src), "-filter_complex", "[0:v]split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1:a=0[o]", "-map", "[o]", "-an", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", str(bm)])
        ins += ["-stream_loop", "-1", "-i", str(bm)]
    else: ins += ["-i", str(src)]
    x, y, w, h = p["crop"]
    p["ancho"] = pips_ancho(p, w, h)   # sin ancho → estándar 33 % del alto (scripts/comun/pip_estandar.py)
    trim, en = grilla(p["t0"], p["t1"], p.get("src_t0", 0))
    if p.get("mask"):   # sin croma: máscara de matte_pip.py (ya viene del MISMO crop), alphamerge
        n += 1; ins += ["-i", str(P(p["mask"]))]
        fc.append(f"[{n-1}:v]{trim},crop={w}:{h}:{x}:{y},format=rgb24[pv{k}]")
        fc.append(f"[{n}:v]{trim},format=gray[pm{k}m]")
        fc.append(f"[pv{k}][pm{k}m]alphamerge,scale={p['ancho']}:-2,format=rgba[pp{k}]")
        fc.append(f"[{cur}][pp{k}]overlay={p['x']}:{p['y']}:eof_action=pass:enable='{en}'[bp{k}]"); cur = f"bp{k}"; n += 1
        continue
    fc.append(f"[{n}:v]{trim},"
              f"crop={w}:{h}:{x}:{y},format=yuva420p,chromakey={p['key']}:{p.get('sim',0.10)}:{p.get('blend',0.02)},"
              f"scale={p['ancho']}:-2,format=rgba,despill=type=green:mix=0.6:expand=0.1[pp{k}]")
    fc.append(f"[{cur}][pp{k}]overlay={p['x']}:{p['y']}:eof_action=pass:enable='{en}'[bp{k}]"); cur = f"bp{k}"; n += 1
for k, c in enumerate(C.get("carteles", [])):
    png = TMP / f"cartel{k}.png"; cx, cy, sz = cartel_png(c, png)
    print(f"cartel {k}: «{c['texto']}» {sz[0]}x{sz[1]} en ({cx},{cy}) · {c['t0']:.2f}-{c['t1']:.2f} s")
    ins += ["-loop", "1", "-framerate", str(FPS), "-t", f"{D:.3f}", "-i", str(png)]
    fc.append(f"[{cur}][{n}:v]overlay={cx}:{cy}:enable='{grilla(c['t0'], c['t1'])[1]}'[bc{k}]"); cur = f"bc{k}"; n += 1
fc.append(f"[{cur}]format=yuv420p[vout]")
VID = TMP / "video.mp4"
run(["ffmpeg", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[vout]", "-t", f"{D:.3f}", "-r", str(FPS),
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-video_track_timescale", "30000", str(VID)])

# ---------------------------------------------------------------- mezcla (idéntica a build.py::music_mux)
OUT = EDIT / "av_nosubs.mp4"
VOX = "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000"
mus = (MUSDIR / J["music"]) if J.get("music") else None
adur = dur(VOZ)
if mus:
    # música más corta que el video → sin loop: degradé al final y el resto sin música (Leandro 03-10)
    mdur = dur(mus)
    fin, fd = (mdur, float(J.get("music_fade_s", 3.0))) if mdur < adur - 0.05 else (adur, 2.0)
    fa = (f"[1:a]{VOX},volume={J.get('vvol',1.0)},aformat=sample_rates=48000:channel_layouts=mono[v];"
          f"[2:a]atrim=0:{adur:.3f},asetpts=N/SR/TB,aformat=sample_rates=48000:channel_layouts=mono,"
          f"loudnorm=I={J.get('music_lufs',-31)}:TP=-2.0:LRA=11,aresample=48000,afade=t=in:st=0:d=0.5,afade=t=out:st={max(0,fin-fd):.3f}:d={fd:.3f}[m];"
          f"[v][m]amix=inputs=2:duration=first:normalize=0[mx];[mx]alimiter=limit=0.9:level=false[a]")
    run(["ffmpeg", "-y", "-i", str(VID), "-i", str(VOZ), "-i", str(mus), "-filter_complex", fa,
         "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(OUT)])
else:
    run(["ffmpeg", "-y", "-i", str(VID), "-i", str(VOZ), "-map", "0:v:0", "-map", "1:a:0", "-af", VOX, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(OUT)])
print(f"OK -> {OUT}  ({dur(OUT):.2f} s, esperado {D:.2f})")

# ---------------------------------------------------------------- gate: CUADRO INTRUSO en los bordes de capa
# Un cuadro suelto = distinto del anterior Y del siguiente, justo en un borde de insert/PIP (lo que
# se veía entre clips en R64-c3). Se mide acá, sobre av_nosubs (sin luces ni subs que lo confundan).
r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(OUT), "-vf", "scale=108:192,signalstats,metadata=print:file=-",
                    "-an", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
dif = [float(v) for v in re.findall(r"YDIF=([\d.]+)", r)]   # dif[f] = cambio del cuadro f-1 al f
bordes = sorted({round(t * FPS) for it in C.get("inserts", []) + C.get("pips", []) for t in (it["t0"], it["t1"])})
UMBRAL = 20
malos = [f for b in bordes for f in (b - 1, b, b + 1)
         if 0 < f < len(dif) - 1 and dif[f] > UMBRAL and dif[f + 1] > UMBRAL]
if malos:
    sys.exit("!! CUADRO INTRUSO (1 cuadro distinto del anterior y del siguiente) en " +
             ", ".join(f"{f / FPS:.3f} s" for f in sorted(set(malos))) + " — ver IMPREVISTOS.md §1")
print(f"bordes de capa: {len(bordes)} · 0 cuadros intrusos")
