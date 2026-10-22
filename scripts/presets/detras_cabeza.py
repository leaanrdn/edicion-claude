# -*- coding: utf-8 -*-
"""detras_cabeza.py — quema los presets de texto con permiso «detrás de cabeza» DEBAJO de la persona.

Leandro 29-09 (sobre el reel de presets): enumeracion_items, dos_carteles_escalonados, palabra_fantasma, atributos y
cifra_cruza_cortes tienen «permiso de detrás de cabeza» (los dos primeros, además, de centralidad absoluta).

    python scripts/presets/detras_cabeza.py <carpeta edit>        # lo llama subs.py solo; a mano sólo para probar

Cómo: `presets_texto.eventos` deja esos tramos en `master.ass` como `Comment:` con estilo `PresetDetras` (no se queman
encima). Acá: (1) se arma `presets_detras.ass` con SÓLO esas líneas (como Dialogue/Preset) y el mismo encabezado,
(2) se quema sobre `av_nosubs.mp4` → A, (3) en cada tramo, cuadro a cuadro: salida = A·(1−m) + original·m, con m =
máscara de la persona (rembg u2net_human_seg a ½ resolución, como texto_detras_sujeto), (4) se empalman los tramos
sobre av_nosubs → `av_nosubs_detras.mp4`, que es lo que subs.py quema después (subtítulos y presets normales ARRIBA).
Mide cuánto del texto tapa la persona por tramo (tope 30 %, `catalogo.frecuencia.tapado_max_detras`): lo imprime.
Si `presets_detras.ass` no cambió y la salida es más nueva que av_nosubs, no rehace nada.
"""
import json, shutil, subprocess, sys, tempfile, time
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import presets_inserts as PI  # noqa: E402
import presets_texto as PT  # noqa: E402

UMBRAL_TEXTO = 40      # |A − original| (máx. de canal) que cuenta como píxel de texto
PAD_S = 0.05


def ts(t):
    h, m, s = t.split(":"); return int(h) * 3600 + int(m) * 60 + float(s)


def armar_ass(E):
    """→ (texto de presets_detras.ass, [(t0, t1)] fundidos) o (None, []) si la pieza no tiene tramos detrás."""
    lines = (E / "master.ass").read_text(encoding="utf-8").splitlines()
    k = next(i for i, l in enumerate(lines) if l.startswith("Format:") and "Text" in l and i > 0
             and any(x.startswith("[Events]") for x in lines[:i]))
    head = lines[:k + 1]
    evs, rng = [], []
    for l in lines[k + 1:]:
        if l.startswith("Comment:") and ",PresetDetras," in l:
            d = l.replace("Comment: ", "Dialogue: ", 1).replace(",PresetDetras,", ",Preset,", 1)
            evs.append(d)
            f = d.split(",", 3); rng.append((ts(f[1]), ts(f[2])))
    if not evs: return None, []
    rng.sort(); fus = [list(rng[0])]
    for a, b in rng[1:]:
        if a <= fus[-1][1] + 0.1: fus[-1][1] = max(fus[-1][1], b)
        else: fus.append([a, b])
    return "\n".join(head + evs) + "\n", [(a, b) for a, b in fus]


def main():
    E = Path(sys.argv[1]).resolve()
    src = E / "av_nosubs.mp4"; out = E / "av_nosubs_detras.mp4"; assf = E / "presets_detras.ass"
    txt, rng = armar_ass(E)
    if txt is None:
        print("detras_cabeza: la pieza no tiene tramos detrás de la cabeza"); return 0
    if out.exists() and assf.exists() and assf.read_text(encoding="utf-8") == txt and out.stat().st_mtime > src.stat().st_mtime:
        print(f"detras_cabeza: sin cambios ({len(rng)} tramos) → {out.name}"); return 0
    assf.write_text(txt, encoding="utf-8")
    info = PI.probe(src)
    tmp =Path(tempfile.mkdtemp(prefix="detras_"))
    try:
        return _quemar(E, src, out, rng, tmp, info)
    finally:
        # ⛔ 29-09: sin esto quedaban ~100 MB por corrida en %TEMP% (22 carpetas = 2,2 GB) y el disco llegó a 0 GB
        shutil.rmtree(tmp, ignore_errors=True)


def _quemar(E, src, out, rng, tmp, info):
    W, H, fps, fps_str, st = info
    tic = time.time()
    A = tmp / "A.mp4"
    # quema SÓLO los tramos detrás sobre el video entero (cwd = edit/: el filtro no digiere «C:» en la ruta)
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", "subtitles=presets_detras.ass:fontsdir=fonts",
                        "-c:v", "libx264", "-crf", "10", "-preset", "fast", "-pix_fmt", "yuv420p", "-an", str(A)],
                       cwd=str(E), capture_output=True, text=True)
    if r.returncode: sys.exit("!! detras_cabeza: falló el quemado\n" + r.stderr[-1200:])
    from rembg import new_session, remove
    cfgm = json.loads((PT.AQUI / "presets_inserts.json").read_text(encoding="utf-8"))["texto_detras_sujeto"]
    ses = new_session(cfgm["matte_modelo"]); esc = cfgm["matte_escala"]
    tope = PT.CAT["frecuencia"]["tapado_max_detras"]

    def mascara(fr):
        im = Image.fromarray(fr).resize((int(W * esc), int(H * esc)), Image.BILINEAR)
        m = remove(im, session=ses, only_mask=True)
        return np.asarray(m.convert("L").resize((W, H), Image.BILINEAR), np.float32) / 255.0

    segs = []
    for a, b in rng:
        n0 = max(0, round((a - PAD_S) * fps)); n1 = round((b + PAD_S) * fps)
        # 29-09 (FOUNDER R2 ad2): el tramo «detrás» del final + PAD pasaba del último cuadro → «leí 48 de 50»
        try:
            _d = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0",
                                       str(src)], capture_output=True, text=True).stdout.strip())
            n1 = min(n1, int(round((_d - st) * fps)))
        except Exception:
            pass
        tap = []

        def cuadros():
            for fo, fa in zip(PI.leer_cuadros(src, n0, n1, W, H, fps, st), PI.leer_cuadros(A, n0, n1, W, H, fps, st)):
                m = mascara(fo)
                txtpx = np.abs(fa.astype(np.int16) - fo.astype(np.int16)).max(axis=2) > UMBRAL_TEXTO
                if txtpx.sum() > 50: tap.append(float((m[txtpx] > 0.5).mean()))
                yield (fa.astype(np.float32) * (1 - m[..., None]) + fo.astype(np.float32) * m[..., None]).round().clip(0, 255).astype(np.uint8)

        seg = tmp / f"seg_{n0}.mp4"
        PI.escribir_segmento(cuadros(), seg, W, H, fps_str)
        segs.append((seg, n0))
        tm = max(tap) if tap else 0.0
        print(f"   detrás {a:.2f}–{b:.2f} s: la persona tapa máx. {tm:.0%} del texto"
              + (f"  ⚠ > {tope:.0%}: ilegible, correr el tramo (ugc_dinamico --plan)" if tm > tope else ""))
    PI.empalmar(src, segs, out, fps, st)
    print(f"detras_cabeza: {len(rng)} tramos en {time.time() - tic:.0f} s → {out.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
