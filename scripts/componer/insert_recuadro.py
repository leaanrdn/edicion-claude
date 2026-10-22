# -*- coding: utf-8 -*-
"""insert_recuadro.py — pega una IMAGEN FIJA o un CLIP DE VIDEO (extraído de una referencia u otra
fuente) como INSERT FLOTANTE (recuadro, no pantalla completa) sobre un video ya construido, con la
MISMA regla de posición que el cartel de texto (`texto_pantalla.py`) y la card de comentario:
arriba de la cabeza, centrado, sin zona segura (22-10), sin cruzar subtítulos ni cabeza/cuello
(`reglas/BROLL.md` — insert flotante; regla 27-09: la imagen extraída de una referencia; regla
27-09 2ª vuelta: si en la referencia el recuadro es VIDEO, va VIDEO, nunca foto congelada).

    python scripts/componer/insert_recuadro.py <imagen.png|clip.mp4> --video <in.mp4> \\
        --out-video <out.mp4> --desde <t0> --hasta <t1> [--ancho-pct 46] [--y Y] [--in 0.0]

Mide la cabeza en el tramo [desde, hasta] con `banda_cabeza()` de `texto_pantalla.py` (mismo
detector haar) y sienta el recuadro arriba del pelo (22-10: sin zona segura, el borde es y=0) y sin bajar
del techo de subtítulos. Si el hueco es menor a ALTO_MIN, NO inventa:
imprime que no entra y hay que usar `insert_pantalla_completa.py` en su lugar (pantalla completa
breve, regla de la casa) — no decide solo. `--y` fuerza la posición (salta la medición de cabeza) —
es lo que hace falta para el caso EXCEPCIONAL de replicar la ubicación ORIGINAL de la referencia
(p. ej. «a la altura del pecho», R67-c3 27-09): ahí la posición no la decide este script, la trae
quien lo llama, medida contra la referencia.

FUENTE — se detecta por extensión (`.mp4/.mov/.webm/.m4v/.avi/.mkv` = video, el resto = imagen):
- IMAGEN: se escala al ancho pedido preservando su aspecto (si hace falta cuadrado, recortarla
  ANTES con ffmpeg — este script no fuerza aspecto en una imagen).
- VIDEO: el contenido se recorta a CUADRADO por cover-crop (mismo criterio que
  `insert_pantalla_completa.py`: `scale…force_original_aspect_ratio=increase,crop`), sin audio.
  Si el clip fuente es más corto que `hasta-desde`, se LOOPEA (`-stream_loop -1`); si es más largo,
  se lee desde `--in` (offset dentro del archivo fuente, default 0) y se corta en `in+dur`. El
  marco (borde blanco redondeado + sombra) es una placa ESTÁTICA con un agujero transparente en el
  centro — el video se compone POR DEBAJO de esa placa, en la misma posición/tamaño que ocuparía la
  imagen — así el borde no hay que re-renderizarlo por cuadro.

La imagen/video entra con un marco blanco redondeado fino (mismo lenguaje visual que las cards de
la casa), EN SECO (21-10, Leandro: los inserts entran y salen al corte, sin fundido). `--fade 0.15` = el viejo fade in/out.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from texto_pantalla import banda_cabeza  # noqa: E402
TECHO = 0            # 22-10 (T1): zona segura FUERA; el borde de arriba es y=0 (antes SAFE_Y[0] = 230)

W = 1080
ALTO_MIN = 140      # menos que esto no se lee: usar pantalla completa en su lugar
MARGEN = 24         # aire entre el recuadro y el pelo / el techo de subs
RADIO = 22
BORDE = 8
VIDEO_EXT = {".mp4", ".mov", ".webm", ".m4v", ".avi", ".mkv"}
# ⛔⛔ Leandro 19-10 (H39): «INSERTS JAMÁS CON BORDE» → default SIN marco ni sombra; `--con-borde` = lo viejo.
CON_BORDE = False


def es_video(path):
    return Path(path).suffix.lower() in VIDEO_EXT


def placa(src_path, ancho_px):
    """IMAGEN: card completa (marco + contenido pegado), tal cual antes."""
    im = Image.open(src_path).convert("RGB")
    w0, h0 = im.size
    esc = ancho_px / w0
    fw, fh = ancho_px, round(h0 * esc)
    fg = im.resize((fw, fh), Image.LANCZOS)
    if not CON_BORDE:
        return fg.convert("RGBA")
    card = Image.new("RGBA", (fw + 2 * BORDE, fh + 2 * BORDE), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle([0, 0, card.width - 1, card.height - 1], radius=RADIO, fill=(255, 255, 255, 255))
    card.paste(fg, (BORDE, BORDE))
    shadow = Image.new("RGBA", (card.width + 24, card.height + 24), (0, 0, 0, 0))
    ds = ImageDraw.Draw(shadow)
    ds.rounded_rectangle([12, 16, 12 + card.width, 16 + card.height], radius=RADIO, fill=(0, 0, 0, 110))
    shadow = shadow.filter(ImageFilter.GaussianBlur(10))
    out = Image.new("RGBA", shadow.size, (0, 0, 0, 0))
    out.alpha_composite(shadow)
    out.alpha_composite(card, (12, 6))
    return out


def frame_hueco(ancho_px):
    """VIDEO: la MISMA placa (marco + sombra) pero con un AGUJERO transparente en el centro,
    cuadrado (fw=fh=ancho_px), para que el contenido lo ponga ffmpeg (el video, por debajo).
    Devuelve (imagen_RGBA, (offset_x, offset_y) del agujero dentro de esa imagen, (fw, fh))."""
    fw = fh = ancho_px
    if not CON_BORDE:
        return Image.new("RGBA", (fw, fh), (0, 0, 0, 0)), (0, 0), (fw, fh)
    card = Image.new("RGBA", (fw + 2 * BORDE, fh + 2 * BORDE), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle([0, 0, card.width - 1, card.height - 1], radius=RADIO, fill=(255, 255, 255, 255))
    d.rectangle([BORDE, BORDE, BORDE + fw - 1, BORDE + fh - 1], fill=(0, 0, 0, 0))
    shadow = Image.new("RGBA", (card.width + 24, card.height + 24), (0, 0, 0, 0))
    ds = ImageDraw.Draw(shadow)
    ds.rounded_rectangle([12, 16, 12 + card.width, 16 + card.height], radius=RADIO, fill=(0, 0, 0, 110))
    shadow = shadow.filter(ImageFilter.GaussianBlur(10))
    out = Image.new("RGBA", shadow.size, (0, 0, 0, 0))
    out.alpha_composite(shadow)
    out.alpha_composite(card, (12, 6))
    return out, (12 + BORDE, 6 + BORDE), (fw, fh)


ALARGAR = False   # 19-10: default = la salida NO es más larga que la base (--alargar = lo viejo)


def _cuadros_base(video):
    """Cuadros de video de la base (ffprobe, sin ventana) -> `-frames:v N` para que el loop del PNG/clip no alargue la salida
    (19-10, H39 ad1/ad5/ad6/ad9: con desde+dur+0,5 > largo, el hook salía +0,37 s MÁS LARGO que su audio). [] si no se puede medir."""
    if ALARGAR:
        return []
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0",
                            "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(video)],
                           capture_output=True, text=True, timeout=120)
        n = int(r.stdout.strip().split(",")[0])
        return ["-frames:v", str(n)] if n > 0 else []
    except Exception:  # noqa: BLE001
        return []


FADE = 0.0   # 21-10 (Leandro): los inserts van SIEMPRE EN SECO (entran y salen al corte). `--fade 0.15` = lo viejo


def _fd(desde, hasta, fade):
    """Cadena de fades alpha ('' si en seco: el filtro queda format=rgba y nada más)."""
    if not fade:
        return ""
    return f",fade=t=in:st={desde}:d={fade}:alpha=1,fade=t=out:st={hasta - fade}:d={fade}:alpha=1"


def sobre_video(png_path, video, out_video, y, desde, hasta, fade=None):
    """IMAGEN: overlay único. En seco por default (FADE=0)."""
    fade = FADE if fade is None else fade
    en = f":enable='between(t,{desde},{hasta})'"
    x = "(W-w)/2"
    filt = (
        f"[1:v]format=rgba{_fd(desde, hasta, fade)}[ins];"
        f"[0:v][ins]overlay={x}:{y}{en}[v]"
    )
    # ⛔ La imagen va con -loop 1 desde t=0 hasta pasado `hasta`: con un PNG suelto hay UN solo
    # cuadro en PTS 0, el fade-in (st=desde) lo deja transparente y el overlay repite ESE cuadro
    # transparente para siempre — el insert no aparece y ffmpeg no avisa (mismo reloj de PTS que
    # el bug de -itsoffset de insert_pantalla_completa, IMPREVISTOS §4).
    r = subprocess.run(["ffmpeg", "-y", "-i", video,
                        "-loop", "1", "-framerate", "30", "-t", f"{hasta + 0.5:.3f}", "-i", str(png_path),
                        "-filter_complex", filt,
                        "-map", "[v]", "-map", "0:a?", *_cuadros_base(video), "-c:v", "libx264", "-crf", "18",
                        "-preset", "medium", "-c:a", "copy", out_video],
                       capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-2000:]); sys.exit(1)
    print(f"OK -> {out_video}")


def sobre_video_video(frame_png, x_card, y_card, cx, cy, cw, ch, src_video, in_off,
                       video, out_video, desde, hasta, fade=None):
    """VIDEO: DOS overlays — el clip fuente (cover-crop a cw x ch, sin audio, con loop si hace
    falta) se pega primero en (x_card+cx, y_card+cy); el marco con el agujero (`frame_png`) va
    ENCIMA, en (x_card, y_card). Las dos capas fadean juntas (mismos tiempos que la imagen)."""
    fade = FADE if fade is None else fade
    dur = hasta - desde
    x_video = x_card + cx
    y_video = y_card + cy
    en = f":enable='between(t,{desde},{hasta})'"
    ins = ["-i", str(video)]
    ss = ["-ss", f"{in_off:.3f}"] if in_off else []
    ins += ["-stream_loop", "-1", *ss, "-itsoffset", f"{desde:.3f}", "-an",
            "-t", f"{dur + 0.3:.3f}", "-i", str(src_video)]
    ins += ["-itsoffset", f"{desde:.3f}", "-loop", "1", "-framerate", "30",
            "-t", f"{dur + 0.5:.3f}", "-i", str(frame_png)]
    filt = (
        f"[1:v]scale={cw}:{ch}:force_original_aspect_ratio=increase,crop={cw}:{ch},"
        f"format=rgba{_fd(desde, hasta, fade)}[vid];"
        f"[2:v]format=rgba{_fd(desde, hasta, fade)}[frm];"
        f"[0:v][vid]overlay={x_video}:{y_video}{en}[tmp1];"
        f"[tmp1][frm]overlay={x_card}:{y_card}{en}[v]"
    )
    r = subprocess.run(["ffmpeg", "-y", *ins,
                        "-filter_complex", filt,
                        "-map", "[v]", "-map", "0:a?", *_cuadros_base(video), "-c:v", "libx264", "-crf", "18",
                        "-preset", "medium", "-c:a", "copy", out_video],
                       capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-2000:]); sys.exit(1)
    print(f"OK -> {out_video}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("imagen", help="imagen (cualquier aspecto) o video (recortado a cuadrado solo)")
    ap.add_argument("--video", required=True)
    ap.add_argument("--out-video", required=True)
    ap.add_argument("--desde", type=float, required=True)
    ap.add_argument("--hasta", type=float, required=True)
    ap.add_argument("--ancho-pct", type=float, default=46.0,
                     help="ancho del recuadro, %% de 1080 (default 46, tamaño estándar de insert)")
    ap.add_argument("--y", type=int, help="fuerza la posición Y (salta la medición de cabeza)")
    ap.add_argument("--in", dest="in_", type=float, default=0.0,
                     help="sólo VIDEO: offset dentro del clip fuente donde empezar a leer (default 0)")
    ap.add_argument("--out-png", default=None, help="guarda la placa compuesta acá (debug)")
    ap.add_argument("--con-borde", action="store_true",
                     help="marco blanco + sombra (VIEJO; Leandro 19-10: los inserts JAMÁS llevan borde)")
    ap.add_argument("--alargar", action="store_true",
                     help="VIEJO: la salida puede durar más que la base (overlay en loop). Default 19-10: mismos cuadros que la base")
    ap.add_argument("--fade", type=float, default=0.0,
                    help="fade in/out en s (default 0 = EN SECO, regla Leandro 21-10; 0.15 = lo viejo)")
    ap.add_argument("--pegado", choices=("abajo", "arriba", "auto"), default=None,
                    help="(HF 22-10) APILADO pegado a la cabeza: abajo = bajo el cuello (o el sub si está debajo) +35 px · arriba = sobre el pelo "
                         "(lo de siempre) · auto = el lado con más aire que entre. Mide cabeza+cuello en [desde,hasta] (rembg; cache "
                         "<edit>/_cabeza_cuello.json). No entra en ninguno → exit 2 (full breve). Con --y manda --y")
    ap.add_argument("--info-json", default=None, help="escribe acá {y, alto, pegado, ...} de lo que decidió (lo lee el gate insert_cerca)")
    a = ap.parse_args()
    FADE = a.fade
    CON_BORDE = a.con_borde
    ALARGAR = a.alargar

    ancho = round(W * a.ancho_pct / 100)
    video_src = es_video(a.imagen)

    if video_src:
        frame_img, (cx, cy), (cw, ch) = frame_hueco(ancho)
    else:
        frame_img = placa(a.imagen, ancho)

    tmp_png = a.out_png or (str(Path(a.out_video).with_suffix("")) + "_insert.png")
    frame_img.save(tmp_png)
    print(f"recuadro {frame_img.size[0]}x{frame_img.size[1]} ({a.ancho_pct:.0f}% ancho"
          f"{', VIDEO' if video_src else ''})")

    y = a.y
    _info = {"alto": frame_img.size[1], "ancho": frame_img.size[0]}
    if y is None and a.pegado:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import espacio_insert as EI
        y, _i = EI.decidir(a.video, a.desde, a.hasta, frame_img.size[1], a.pegado)
        _info.update({k: v for k, v in _i.items() if k in ("modo", "lado", "pelo", "cuello", "sub", "cartel_fondo", "aire_arriba", "aire_abajo")})
        if y is None:
            print(f"⚠ NO ENTRA pegado ({a.pegado}): {json.dumps(_i, ensure_ascii=False, default=str)} — usar insert_pantalla_completa.py (full breve)")
            sys.exit(2)
        print(f"   PEGADO {_i.get('lado', a.pegado)}: pelo {_i['pelo']} · cuello {_i['cuello']} · sub {_i['sub']} -> y={y} (alto {frame_img.size[1]})")
    if y is None:
        cab = banda_cabeza(a.video, a.desde, a.hasta)
        if not cab:
            print("~ no encontré cabeza en el tramo: pasá --y a mano y verificá por frame")
            sys.exit(1)
        pelo, menton = cab
        libre = pelo - MARGEN - TECHO
        if libre >= frame_img.size[1]:
            y = pelo - MARGEN - frame_img.size[1]
            print(f"   pelo en y={pelo} -> recuadro arriba de la cabeza, y={y} (hueco {libre}px)")
        else:
            print(f"⚠ NO ENTRA arriba de la cabeza: pelo en y={pelo}, hueco libre {libre}px, "
                  f"recuadro mide {frame_img.size[1]}px de alto. Usar insert_pantalla_completa.py "
                  f"(pantalla completa breve) en su lugar, o --ancho-pct más chico y reintentar.")
            sys.exit(2)

    if video_src:
        x_card = round((W - frame_img.size[0]) / 2)
        sobre_video_video(tmp_png, x_card, y, cx, cy, cw, ch, a.imagen, a.in_,
                           a.video, a.out_video, a.desde, a.hasta)
    else:
        sobre_video(tmp_png, a.video, a.out_video, y, a.desde, a.hasta)
    _info["y"] = y
    if a.info_json:
        Path(a.info_json).write_text(json.dumps(_info, ensure_ascii=False, indent=1, default=str), encoding="utf8")
