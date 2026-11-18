# -*- coding: utf-8 -*-
"""insert_pantalla_completa.py — pega una IMAGEN o un VIDEO extraído de una referencia a pantalla
completa (breve) sobre `edit/av_nosubs.mp4`, para el caso donde el insert flotante (recuadro,
`reglas/BROLL.md`) NO entra: no hay banda libre arriba de la cabeza (selfie cerrado, pelo pegado
al techo del safe zone).

Nace en R66-c6 (Leandro, 27-09: *«si se usa una imagen de insert, utilizar la misma imagen
extrayéndola… misma imagen insert que en el video de referencia»*), con dos fotos recortadas de
la referencia que traen su propio aspect ratio (no 9:16) — ahí se usó CONTAIN + fondo desenfocado
de la misma imagen, como una placa de noticia (modo `placa`, ver abajo).

⛔ 27-09 (2ª vuelta, R66-c1): Leandro RECHAZÓ esa placa («pésimo») para el caso donde en la
REFERENCIA el elemento es un VIDEO: ahí va VIDEO a pantalla completa, MUDO, cover-crop 1080×1920,
SIN placa y SIN borde — el modo nuevo, **`cover`, default desde ahora para toda fuente (imagen o
video)**. El modo viejo (`placa`: contain + fondo blureado + tarjeta blanca) sólo si se pide
explícito (`--modo placa` o `"modo": "placa"` en el spec), y sólo tiene sentido para imágenes que
NO son 9:16 (si se pide `placa` con una fuente de video, se corta con error: soportar el blur de
fondo por-frame no está implementado y no hace falta — un video ya recortado a 9:16 no lo necesita).

    python scripts/componer/insert_pantalla_completa.py <edit/> <specs.json> [--aplicar] [--modo placa] [--kenburns 1.08]

specs.json: [{"src": "ruta/imagen_o_video.png|mp4", "t0": 2.34, "t1": 6.98, "modo": "cover", "kenburns": 1.08}, ...]
- `src` puede ser imagen (.png/.jpg/.jpeg/.webp) o video (.mp4/.mov/.webm/.m4v); se detecta por
  extensión. Un video de `src` se toma TAL CUAL desde su propio inicio (frame 0) — si hace falta
  otro tramo del video fuente, recortarlo antes con ffmpeg y pasar ya el clip final.
- `t0`/`t1`: dónde vive el insert en el TIMELINE DE `edit/av_nosubs.mp4` (no en la fuente).
- `modo` por spec pisa el `--modo` global; default `cover` para ambos tipos.
- `kenburns` (17-11, XCEPTION «edicion» P5a, técnica I05 — fichas 20 R7/R8, 25 R4): SÓLO IMAGEN. Zoom lento centrado: entra en
  corte seco a 1,00 (el cuadro de siempre) y crece LINEAL hasta la escala FINAL pedida, que se alcanza EXACTA en el último
  cuadro del insert (medido en las refs: 100→108 % en 3 s, 5–10 % por plano de 3–5 s, «lento y continuo» = sin ease).
  `1.08` = escala final (>1, ≤ 1,3) · `true` = 1.08 (el default medido) · `false`/`0`/sin clave = imagen FIJA (byte-igual a
  antes). `--kenburns F` = para todas las imágenes sin clave propia (la del spec manda, como `modo`). Sobre un VIDEO corta con
  error (como `placa`). Va sobre la placa ya armada (cover o placa). El sub no se mueve: este paso es ANTES de subs.
  Forma copiada del zoom lento de `insert_oido.py::hacer_mp4` (zoompan al doble de resolución). Test:
  `scripts/verificar/test_kenburns_insert.py` (escala medida sobre los cuadros + golden framemd5 sin la clave).
Rutas de `src` relativas se resuelven contra la carpeta pasada como primer argumento (o su padre).

Sin --aplicar: escribe `edit/av_nosubs_coninsert.mp4` para revisar. Con --aplicar: además dejá el
original en `edit/av_nosubs_preinsert.mp4` (si no existía ya — no lo pisa en una segunda pasada) y
pone el resultado en `edit/av_nosubs.mp4`, listo para `editar.py --desde subs`.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

W, H, FPS = 1080, 1920, 30
VIDEO_EXT = {".mp4", ".mov", ".webm", ".m4v", ".avi", ".mkv"}
KENBURNS_DEFAULT = 1.08   # I05 medido (20 R7/R8: 100→108 % en 3 s; 25 R4: ≈5 % en 4 s) — `"kenburns": true`
KENBURNS_MAX = 1.3        # techo de cordura: la regla medida es 5–10 % por plano
KENBURNS_COLA = 6         # cuadros de más (no se ven: el enable corta en t1), como el `+0.2` del loop de la imagen fija


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        sys.exit("ffmpeg falló:\n" + r.stderr[-4000:])
    return r


def es_video(path):
    return path.suffix.lower() in VIDEO_EXT


def placa(src_path, out_path):
    """Compone la imagen sobre un fondo desenfocado de sí misma, 1080x1920, con una tarjeta
    blanca redondeada detrás (mismo lenguaje visual que las cards de la casa). MODO VIEJO —
    sólo imágenes, sólo si se pide `--modo placa` explícito."""
    im = Image.open(src_path).convert("RGB")
    w0, h0 = im.size

    # fondo: cubre el canvas entero (cover+crop), desenfocado y oscurecido
    esc_bg = max(W / w0, H / h0)
    bg = im.resize((max(1, round(w0 * esc_bg)), max(1, round(h0 * esc_bg))), Image.LANCZOS)
    bx, by = (bg.width - W) // 2, (bg.height - H) // 2
    bg = bg.crop((bx, by, bx + W, by + H)).filter(ImageFilter.GaussianBlur(46))
    bg = Image.eval(bg, lambda p: int(p * 0.42))

    # primer plano: entra ENTERO (contain), con margen, sobre una tarjeta blanca redondeada
    margen = 64
    max_w, max_h = W - 2 * margen, H - 2 * margen
    esc_fg = min(max_w / w0, max_h / h0)
    fw, fh = max(1, round(w0 * esc_fg)), max(1, round(h0 * esc_fg))
    fg = im.resize((fw, fh), Image.LANCZOS)
    cx, cy = W // 2, H // 2

    canvas = bg.convert("RGB")
    pad = 14
    card = Image.new("RGBA", (fw + 2 * pad, fh + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle([0, 0, card.width - 1, card.height - 1], radius=22, fill=(255, 255, 255, 255))
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(shadow)
    sx0, sy0 = cx - card.width // 2, cy - card.height // 2 + 10
    ds.rounded_rectangle([sx0, sy0, sx0 + card.width, sy0 + card.height], radius=22, fill=(0, 0, 0, 130))
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))
    canvas = Image.alpha_composite(canvas.convert("RGBA"), shadow)
    canvas.paste(card, (cx - card.width // 2, cy - card.height // 2), card)
    canvas.paste(fg, (cx - fw // 2, cy - fh // 2))
    canvas.convert("RGB").save(out_path)


def cover_image(src_path, out_path):
    """MODO NUEVO (default): cover+crop centrado, SIN placa ni borde — llena 1080x1920 entero."""
    im = Image.open(src_path).convert("RGB")
    w0, h0 = im.size
    esc = max(W / w0, H / h0)
    rw, rh = max(1, round(w0 * esc)), max(1, round(h0 * esc))
    im = im.resize((rw, rh), Image.LANCZOS)
    bx, by = (rw - W) // 2, (rh - H) // 2
    im = im.crop((bx, by, bx + W, by + H))
    im.save(out_path)


def kenburns_valor(v):
    """`kenburns` del spec/CLI → escala final (float) o None (= imagen fija, lo de siempre). Valor inválido → sys.exit."""
    if v is None or v is False or v == 0:
        return None
    if v is True:
        return KENBURNS_DEFAULT
    try:
        f = float(v)
    except (TypeError, ValueError):
        sys.exit(f"!! kenburns = {v!r}: tiene que ser la escala FINAL (p. ej. 1.08), true o false")
    if not 1.0 < f <= KENBURNS_MAX:
        sys.exit(f"!! kenburns = {f}: tiene que ser la escala FINAL, > 1 y ≤ {KENBURNS_MAX} (I05: 1.05–1.10; default "
                 f"{KENBURNS_DEFAULT})")
    return f


def cuadros_ventana(t0, t1):
    """Primer y último cuadro (30 fps) que muestra `enable='between(t,t0,t1)'` con los t0/t1 tal como se escriben (.4f)."""
    a, b = round(t0, 4) * FPS, round(t1, 4) * FPS
    return math.ceil(a - 1e-6), math.floor(b + 1e-6)


def kenburns_mp4(png, out_mp4, n, escala_final):
    """Ken Burns de la placa 1080x1920 ya armada (cover o placa) → mp4 de n + KENBURNS_COLA cuadros a 30 fps: zoom centrado
    LINEAL, cuadro 0 = 1,00 y cuadro n-1 = `escala_final` EXACTA. Forma copiada de `insert_oido.py::hacer_mp4` (zoompan sobre
    la imagen al doble de resolución, centrado), salvo la recta: allá `on/n` termina en 1+0,08·(n-1)/n; acá `on/(n-1)`.
    Medido (test_kenburns_insert): error ≤ 0,3 px de ancho por cuadro, centro ±0,5 px."""
    m = n + KENBURNS_COLA
    vf = (f"scale={2 * W}:{2 * H},"
          f"zoompan=z='1+{escala_final - 1:.6f}*on/{max(1, n - 1)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
          f":d={m}:s={W}x{H}:fps={FPS},format=yuv420p")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(png), "-vf", vf, "-frames:v", str(m),
         "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-an", str(out_mp4)])


def main():
    a = sys.argv[1:]
    aplicar = "--aplicar" in a
    if aplicar:
        a.remove("--aplicar")
    modo_global = "cover"
    if "--modo" in a:
        i = a.index("--modo")
        modo_global = a[i + 1]
        del a[i:i + 2]
    kb_global = None
    if "--kenburns" in a:
        i = a.index("--kenburns")
        kb_global = a[i + 1]
        del a[i:i + 2]
    edit = Path(a[0]).resolve()
    specs = json.loads(Path(a[1]).read_text(encoding="utf-8"))
    base_dir = edit if edit.is_dir() else edit.parent
    out_video = edit / "av_nosubs.mp4"
    pre = edit / "av_nosubs_preinsert.mp4"
    # IDEMPOTENTE (mismo patrón que escala_pass::plano): si ya se corrió una vez, el ORIGINAL
    # sin insertar vive en av_nosubs_preinsert.mp4 y av_nosubs.mp4 YA tiene los inserts pegados.
    # Leer siempre del original evita apilar inserts sobre inserts en una segunda pasada.
    # ⛔ PREINSERT VIEJO TRAS UN REBUILD (2026-09-27, R66-c5): `build.py` reescribe `av_nosubs.mp4` y
    # `timeline.json` juntos, pero NO toca `av_nosubs_preinsert.mp4` — la regla de arriba seguía
    # leyendo el preinsert del build ANTERIOR y pegaba el insert sobre el video viejo, en silencio.
    # Si el timeline es más nuevo que el preinsert, hubo un build después: el preinsert se descarta.
    tl = edit / "timeline.json"
    if pre.exists() and tl.exists() and tl.stat().st_mtime > pre.stat().st_mtime:
        viejo = pre.with_name(pre.stem + "_viejo.mp4")
        pre.replace(viejo)
        print(f"  !! {pre.name} era de un build anterior (timeline.json más nuevo): lo aparto a "
              f"{viejo.name} y tomo el av_nosubs.mp4 recién construido")
    # ⚠ Y t0/t1 son tiempos ABSOLUTOS del timeline: si el build cambió el largo de un take ANTERIOR
    # al insert, quedaron corridos. Aviso si el timeline es más nuevo que el spec.
    spf = Path(a[1])
    if tl.exists() and spf.exists() and tl.stat().st_mtime > spf.stat().st_mtime:
        print(f"  ⚠ timeline.json es más nuevo que {spf.name}: t0/t1 se fijaron sobre otro build — "
              f"re-medirlos contra las palabras del timeline actual antes de aplicar")
    src_video = pre if pre.exists() else out_video
    if not src_video.exists():
        sys.exit(f"!! no existe {src_video}")
    if src_video is pre:
        print(f"  (re-corrida: leo el original {pre.name}, no el ya insertado)")

    tmp = edit / "_insert_pantalla"
    tmp.mkdir(exist_ok=True)
    ins = ["-i", str(src_video)]
    fc = []
    cur = "0:v"
    for k, sp in enumerate(specs):
        src = Path(sp["src"])
        if not src.is_absolute():
            src = (base_dir / src) if (base_dir / src).exists() else (base_dir.parent / src)
        if not src.exists():
            sys.exit(f"!! no existe la fuente del insert: {src}")
        t0, t1 = float(sp["t0"]), float(sp["t1"])
        modo = sp.get("modo", modo_global)
        kb = kenburns_valor(sp.get("kenburns", kb_global))
        idx = 1 + k

        if es_video(src):
            if "kenburns" in sp and kb:
                sys.exit(f"!! insert {k}: kenburns es SÓLO para imágenes ({src.name} es VIDEO): sacá la clave o pasá "
                          f"una imagen (I05 = foto fija con zoom lento)")
            if modo == "placa":
                sys.exit(f"!! insert {k}: modo 'placa' no está soportado para fuente de VIDEO "
                          f"({src.name}) — un video ya viene recortado a 9:16, no hace falta "
                          f"blurear fondo por frame. Usar 'cover' (default) o pasar una imagen.")
            # ⛔ `-itsoffset t0` es obligatorio: sin él, el insert arranca en el PTS=0 de SU
            # PROPIO input (sincronizado con el arranque del proceso, no con `t0`), y el
            # framesync del overlay lo da por terminado apenas pasan sus segundos DESDE EL
            # INICIO DEL VIDEO PRINCIPAL — el mismo bug que ya mordió a la versión de imagen
            # (R66-c6): el insert desaparece antes de tiempo si `t0` es grande.
            ins += ["-itsoffset", f"{t0:.3f}", "-an", "-i", str(src)]
            # cover+crop centrado, SIN placa ni borde: llena el cuadro entero; se normaliza
            # fps/formato para que el overlay no trastabille con el framerate de la fuente.
            fc.append(
                f"[{idx}:v]scale={W}:{H}:force_original_aspect_ratio=increase,"
                f"crop={W}:{H},fps={FPS},format=yuv420p,setsar=1[im{k}]"
            )
            fc.append(f"[{cur}][im{k}]overlay=0:0:eof_action=pass:"
                       f"enable='between(t,{t0:.4f},{t1:.4f})'[o{k}]")
            cur = f"o{k}"
            print(f"  insert {k}: {src.name} (VIDEO, cover) -> pantalla completa "
                  f"{t0:.2f}-{t1:.2f}s ({t1 - t0:.2f}s)")
        else:
            png = tmp / f"placa{k}.png"
            if modo == "placa":
                placa(src, png)
            else:
                cover_image(src, png)
            if kb:
                # Ken Burns: el cuadro i del mp4 cae en el cuadro k0+i del timeline (itsoffset = k0/30, redondeado HACIA
                # ABAJO al µs: nunca después del cuadro k0) → 1,00 en el 1.er cuadro visible y `kb` en el último (k1).
                k0, k1 = cuadros_ventana(t0, t1)
                n = max(1, k1 - k0 + 1)
                mp4 = tmp / f"kenburns{k}.mp4"
                kenburns_mp4(png, mp4, n, kb)
                ins += ["-itsoffset", f"{math.floor(k0 * 1e6 / FPS) / 1e6:.6f}", "-an", "-i", str(mp4)]
                fc.append(f"[{idx}:v]format=yuv420p,setsar=1[im{k}]")
                fc.append(f"[{cur}][im{k}]overlay=0:0:eof_action=pass:"
                           f"enable='between(t,{t0:.4f},{t1:.4f})'[o{k}]")
                cur = f"o{k}"
                print(f"  insert {k}: {src.name} (imagen, {modo}, Ken Burns 1,00→{kb:.3f} lineal en {n} cuadros "
                      f"{k0}..{k1}) -> pantalla completa {t0:.2f}-{t1:.2f}s ({t1 - t0:.2f}s) · {mp4}")
                continue
            ins += ["-itsoffset", f"{t0:.3f}", "-loop", "1", "-framerate", str(FPS),
                    "-t", f"{t1 - t0 + 0.2:.3f}", "-i", str(png)]
            fc.append(f"[{idx}:v]format=yuv420p,setsar=1[im{k}]")
            fc.append(f"[{cur}][im{k}]overlay=0:0:eof_action=pass:"
                       f"enable='between(t,{t0:.4f},{t1:.4f})'[o{k}]")
            cur = f"o{k}"
            print(f"  insert {k}: {src.name} (imagen, {modo}) -> pantalla completa "
                  f"{t0:.2f}-{t1:.2f}s ({t1 - t0:.2f}s) · placa {png}")

    out = edit / "av_nosubs_coninsert.mp4"
    run(["ffmpeg", "-y", "-v", "error", *ins,
         "-filter_complex", ";".join(fc), "-map", f"[{cur}]", "-map", "0:a",
         "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p",
         "-c:a", "pcm_s16le", str(out)])
    print(f"  escrito {out}")

    if aplicar:
        if not pre.exists():
            out_video.replace(pre)
            print(f"  original guardado en {pre}")
        else:
            out_video.unlink()
            print(f"  (ya existía {pre.name}, no lo piso; descarto el av_nosubs.mp4 viejo)")
        out.replace(out_video)
        print(f"  {out_video} actualizado. Seguí con: editar.py <TANDA> --solo <pieza> --desde subs")


if __name__ == "__main__":
    main()
