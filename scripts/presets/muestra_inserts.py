# -*- coding: utf-8 -*-
"""muestra_inserts.py — renderiza los 4 presets de inserts sobre una COPIA de una pieza y los MIDE.

    python scripts/presets/muestra_inserts.py [--pieza <Downloads/R65/ad6>] [--tmp <carpeta temporal>]
                                              [--salida "<Downloads/MUESTRA PRESETS>"]

Copia `edit/` (final_txt, av_nosubs, timeline, master.ass, fonts) a la temporal — nunca toca el original
ni FINAL CLAUDE —, genera assets propios (8 cards de comentario genéricas sobre Mentra/tinnitus y una
lista de composición con los activos que la pieza NOMBRA), aplica cada preset en una frase de rol
parecido al de la referencia y deja `<salida>/<preset>.mp4` (el tramo ± 1,5 s) + `_medicion.json`.
La medición es EN NÚMEROS, con el mismo método que la referencia (caja por cuadro, escala en el tiempo,
ocupación, caracteres/s, px/s de scroll, píxeles del texto bajo la máscara).
Los tramos están pensados para R65/ad6 (otorrino, señales): con otra pieza, cambiar MUESTRAS.
"""
import argparse, json, re, shutil, subprocess, sys, time, tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import presets_inserts as PI  # noqa: E402

DL = PI.RAIZ.parent
MUESTRAS = [
    # 28-09: «Más de 5.000 personas» (prueba social colectiva) termina EN la costura 83,067 → el regreso
    # del zoom a 100 % cae en el corte, como en la ref (antes: «Muchos cuentan … pitido», sin corte cerca)
    {"preset": "cascada_comentarios", "desde": "Más de", "hasta": "personas",
     "comentarios": [
         {"nombre": "Marta G.", "texto": "Hace un mes con las gotitas y el pitido de noche ya no me despierta"},
         {"nombre": "Raúl", "texto": "Me pasaba igual después de los recitales"},
         {"nombre": "Silvia", "texto": "Duermo sin la tele prendida"},
         {"nombre": "Jorge P.", "texto": "Yo pensaba que era normal escuchar el zumbido en el oído todo el día. Ahora pasa a segundo plano y me puedo concentrar en el trabajo"},
         {"nombre": "Ana", "texto": "Lo recomiendo, se toma fácil"},
         {"nombre": "Claudia R.", "texto": "Mi marido lo usa hace dos meses y dice que el pitido bajó muchísimo, volvió a leer de noche tranquilo"},
         {"nombre": "Luis", "texto": "Excelente, llegó rápido"},
         {"nombre": "Norma B.", "texto": "Por fin algo que me sirve para el silencio de la noche, gracias"}]},
    {"preset": "captura_temario", "desde": "Ginkgo", "hasta": "melisa", "assets": ["_assets/temario.png"]},
    {"preset": "pantallas_typewriter", "desde": "con envío", "hasta": "gratis", "texto": "envío gratis"},
    {"preset": "texto_detras_sujeto", "desde": "Mentra los combina", "hasta": "sublingual",
     "texto": "Mentra", "color": "amarillo"},
    # 29-09: la muestra de la FRASE («UN CURSO DE IA», texto_detras_sujeto_frase) se RETIRÓ con la frase (Leandro:
    # «no tiene nada que ver ni tiene animación»); texto_detras_sujeto es una palabra fuerte (GDR 2).
]
# lo medido en la ref para «UN CURSO DE IA» (REF §posición por palabra P9-P10; ficha P8-P10)
REF_FRASE = {"alto_letra_frac": 72 / 1280, "ancho_frac": 458 / 720, "renglones": 1, "tapado": 0.26}


def temario(out, W=1080):
    """Lista a pantalla completa con los activos que la pieza NOMBRA (sin datos inventados)."""
    activos = ["Ginkgo", "Melisa", "Vitamina B6", "Vitamina B9", "Vitamina B12", "Vitamina D3", "Selenio"]
    fila, cab = 380, 540
    im = Image.new("RGB", (W, cab + fila * len(activos) + 120), (250, 250, 250))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, cab - 40], fill=(255, 255, 255))
    d.text((70, 150), "Mentra Labs", font=PI.fuente("fonts/Montserrat/static/Montserrat-ExtraBold.ttf", 96), fill=(30, 30, 30))
    d.text((70, 290), "Gotero sublingual · composición", font=PI.fuente("fonts/Montserrat/static/Montserrat-Medium.ttf", 52), fill=(110, 110, 110))
    fn = PI.fuente("fonts/Montserrat/static/Montserrat-Bold.ttf", 84)
    fi = PI.fuente("fonts/Montserrat/static/Montserrat-SemiBold.ttf", 60)
    for i, a in enumerate(activos):
        y = cab + i * fila
        d.rounded_rectangle([50, y + 30, W - 50, y + fila - 30], radius=36, fill=(255, 255, 255), outline=(226, 226, 226), width=3)
        d.ellipse([90, y + fila / 2 - 60, 210, y + fila / 2 + 60], fill=(224, 156, 36))
        d.text((150, y + fila / 2), str(i + 1), font=fi, fill=(255, 255, 255), anchor="mm")
        d.text((260, y + fila / 2), a, font=fn, fill=(40, 40, 40), anchor="lm")
    im.save(out)


def decodificar(src, t0, t1):
    W, H, fps, _, st = PI.probe(src)
    n0, n1 = round(t0 * fps), round(t1 * fps)
    return list(PI.leer_cuadros(src, n0, n1, W, H, fps, st)), fps


def lum(fr):
    return fr[..., 0] * 0.299 + fr[..., 1] * 0.587 + fr[..., 2] * 0.114


def medir_cascada(obj, fps, n, final_fr):
    W, H = obj.W, obj.H
    cards = []
    for i, it in enumerate(obj.items):
        wf = 1.0
        serie = []
        for k in range(n):
            t = k / fps
            capa = obj.pegar_cards(Image.new("RGBA", (W, H), (0, 0, 0, 0)), t, solo=i)
            a = np.asarray(capa)[..., 3]
            cols = np.where(a.max(axis=0) > 128)[0]
            if len(cols):
                rows = np.where(a.max(axis=1) > 128)[0]
                serie.append((t, (cols[-1] - cols[0] + 1) / wf, (cols[0] + cols[-1]) / 2, (rows[0] + rows[-1]) / 2))
        wf = serie[-1][1]  # la caja FINAL (asentada) = 100 %, como en la ref
        serie = [(s[0], s[1] / wf, s[2], s[3]) for s in serie]
        t_in = serie[0][0]
        pico = max(serie, key=lambda s: s[1])
        pleno = next(s[0] for s in serie if s[0] > pico[0] and abs(s[1] - 1) < 0.01)
        cards.append({"card": i + 1, "entra_s": round(t_in, 3), "escala_1er_cuadro": round(serie[0][1], 3),
                      "pico": round(pico[1], 3), "ms_al_pico": round((pico[0] - t_in) * 1000),
                      "ms_pico_a_100": round((pleno - pico[0]) * 1000),
                      "centro_se_mueve_px": round(max(abs(s[2] - serie[-1][2]) + abs(s[3] - serie[-1][3]) for s in serie), 1)})
    capa = obj.pegar_cards(Image.new("RGBA", (W, H), (0, 0, 0, 0)), (n - 1) / fps)
    ocup = float((np.asarray(capa)[..., 3] > 128).mean())
    gaps = np.diff([c["entra_s"] for c in cards])
    return {"cards": cards, "intervalos_s": [round(g, 3) for g in gaps],
            "orden_y_de_arriba_abajo": all(obj.items[i]["cy"] - obj.items[i]["im"].height / 2 <=
                                            obj.items[i + 1]["cy"] - obj.items[i + 1]["im"].height / 2 + 1
                                            for i in range(len(obj.items) - 1)),
            "ocupacion_final": round(ocup, 3), "luminancia_final": round(float(lum(final_fr.astype(np.float32)).mean()), 1)}


def eventos_ass(ass):
    """(ini, fin, texto sin tags) de cada Dialogue: la llave de «mismo subtítulo en pantalla»."""
    ev = []
    for ln in Path(ass).read_text(encoding="utf-8").splitlines():
        if ln.startswith("Dialogue:"):
            p = ln.split(",", 9)
            hms = lambda s: sum(float(x) * m for x, m in zip(s.split(":"), (3600, 60, 1)))  # noqa: E731
            ev.append((hms(p[1]), hms(p[2]), re.sub(r"\{[^}]*\}", "", p[9])))
    return ev


def caja_sub(con, sin):
    """Caja (x0, y0, x1, y1) de la LETRA del subtítulo = píxeles de letra (R y G altos: blanco o el amarillo
    del karaoke) que el cuadro sin subs no tiene. Sólo la letra: el glow negro difuminado (blur 20-60)
    cambia con el fondo que escala y ensucia la caja (medido: ±13 px con el glow)."""
    m = (np.abs(con.astype(np.int16) - sin.astype(np.int16)).max(axis=2) > 60) & (con[..., :2].min(axis=2) > 200)
    cols, rows = np.where(m.sum(axis=0) >= 2)[0], np.where(m.sum(axis=1) >= 2)[0]
    return (int(cols[0]), int(rows[0]), int(cols[-1]), int(rows[-1])) if len(cols) and len(rows) else None


def medir_sub_constante(con, sin, t_abs, eventos):
    """Por cada subtítulo en pantalla (mismo conjunto de eventos del .ass, ≥ 3 cuadros): cuánto varían
    ancho/alto/borde superior de su caja. Constante = 0-1 px."""
    grupos = {}
    for c, s, t in zip(con, sin, t_abs):
        k = tuple(e for e in eventos if e[0] <= t + 1e-3 < e[1])
        b = caja_sub(c, s)
        if k and b:
            grupos.setdefault(k, []).append(b)
    rng = {"ancho": 0, "alto": 0, "y0": 0, "x0": 0}
    crece = []
    for bs in grupos.values():
        if len(bs) < 3:
            continue
        A = np.array(bs)
        w, h = A[:, 2] - A[:, 0], A[:, 3] - A[:, 1]
        for nom, v in (("ancho", w), ("alto", h), ("y0", A[:, 1]), ("x0", A[:, 0])):
            rng[nom] = max(rng[nom], int(v.max() - v.min()))
        crece.append(round(float(w[-1] / w[0] - 1) * 100, 1))
    return {"grupos_medidos": sum(len(b) >= 3 for b in grupos.values()), "rango_px_max": rng,
            "crecimiento_ancho_pct_por_grupo": crece}


def medir_escala_fondo(zoomed, orig, zobj, ks, fps):
    """Escala real del fondo: la z que mejor lleva el cuadro sin zoom al cuadro con zoom (grilla 0,25 %)."""
    out = []
    for k in ks:
        a = zoomed[k][::4, ::4].astype(np.float32)
        best = None
        for z in np.arange(1.0, 1.08, 0.001):
            l, tp = zobj.ax - zobj.ax / z, zobj.ay - zobj.ay / z
            im = Image.fromarray(orig[k]).resize((zobj.W, zobj.H), Image.BICUBIC,
                                                  box=(l, tp, l + zobj.W / z, tp + zobj.H / z))
            e = float(np.abs(np.asarray(im, np.float32)[::4, ::4] - a).mean())
            if best is None or e < best[0]:
                best = (e, z)
        out.append({"t_s": round(k / fps, 3), "z_medida": round(best[1], 4), "z_esperada": round(zobj.z(k / fps), 4)})
    return out


def medir_captura(frs, fps, H):
    desp = []
    for a, b in zip(frs, frs[1:]):
        A, B = lum(a[:, ::8].astype(np.float32)), lum(b[:, ::8].astype(np.float32))
        mejor = min(range(0, 160), key=lambda o: np.abs(A[o:] - B[:H - o]).mean())
        desp.append(mejor)
    v = float(np.median(desp)) * fps
    return {"px_por_cuadro": [int(x) for x in desp], "px_s": round(v), "altos_por_s": round(v / H, 3)}


def medir_typewriter(frs, fps, obj):
    y0, y1 = int(obj.ty0 - 8), int(obj.ty1 + 8)
    blancos, xs = 0, []
    for fr in frs:
        f = fr.astype(np.int16)
        if f.min() > 240:  # cuadro en blanco (ni barra ni texto)
            blancos += 1; xs.append(None); continue
        reg = f[y0:y1, int(obj.tx) - 10:]
        oscuro = (reg.max(axis=2) < 110)
        cols = np.where(oscuro.any(axis=0))[0]
        xs.append(int(cols[-1]) if len(cols) else -1)
    cambios = [k for k in range(1, len(xs)) if xs[k] is not None and xs[k - 1] is not None and xs[k] > xs[k - 1] + 2]
    inter = np.diff(cambios) / fps if len(cambios) > 1 else []
    return {"cuadros_blanco": blancos, "ms_blanco": round(blancos / fps * 1000),
            "prefijo_al_entrar": obj.pref, "caracteres_tipeados": obj.n_tip,
            "t_cambios_s": [round(k / fps, 3) for k in cambios],
            "car_por_s": round(1 / float(np.median(inter)), 2) if len(inter) else None}


def medir_texto_detras(frs_out, frs_src, obj, fps):
    capa = obj.capa
    h = capa.shape[0]
    y = int(round(obj.y))
    n_in = int(round(obj.t_in * fps))
    ident = [float(np.abs(a.astype(np.int16) - b).mean()) for a, b in zip(frs_out[:n_in], frs_src[:n_in])]
    tapados, visibles, con_persona, huecos, frac_oculto = [], [], 0, [], []
    mas = dict(obj.mascaras)
    for k in range(len(frs_out)):
        t = round(k / fps, 4)
        if t - obj.t_in < obj.sub_s + 1e-6 or t not in mas:
            continue
        m = np.asarray(Image.fromarray((mas[t] * 255).astype(np.uint8)).resize((obj.W, obj.H), Image.BILINEAR),
                       np.float32)[y:y + h] / 255.0
        d = np.abs(frs_out[k][y:y + h].astype(np.int16) - frs_src[k][y:y + h]).max(axis=2)
        T = capa > 0.5
        bajo = T & (m > 0.9)
        fuera = T & (m < 0.1)
        frac_oculto.append(float((T & (d <= 25)).sum() / max(1, T.sum())))
        if bajo.sum():
            con_persona += 1
            tapados.append(float((d[bajo] <= 25).mean()))
            cols = np.where((T & (d > 25)).any(axis=0))[0]
            tcols = np.where(T.any(axis=0))[0]
            hueco = sorted(set(tcols) - set(cols))
            huecos.append((t, int(hueco[0]) if hueco else None, int(hueco[-1]) if hueco else None))
        if fuera.sum():
            visibles.append(float((d[fuera] > 25).mean()))
    per = obj.t_por_cuadro
    return {"cuadros_medidos": len(visibles), "cuadros_con_persona_delante": con_persona,
            "texto_bajo_persona_tapado": round(float(np.mean(tapados)), 4) if tapados else None,
            "texto_fuera_de_persona_visible": round(float(np.mean(visibles)), 4) if visibles else None,
            "fraccion_letras_ocultas_min_med_max": [round(min(frac_oculto), 3), round(float(np.mean(frac_oculto)), 3),
                                                    round(max(frac_oculto), 3)] if frac_oculto else None,
            "tapado_1er_cuadro_(auto)": getattr(obj, "tapado_1er_cuadro", None),
            "texto_x": [int(np.where((capa > 0.5).any(axis=0))[0][0]), int(np.where((capa > 0.5).any(axis=0))[0][-1])],
            "hueco_x_por_cuadro_(muestra)": huecos[:: max(1, len(huecos) // 6)],
            "identidad_antes_de_entrar_(dif_media_0-255)": [round(x, 2) for x in ident],
            "banda_y": [y, y + h], "s_por_cuadro_matte+comp": round(float(np.mean(per[n_in:])), 3) if per[n_in:] else None}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pieza", default=str(DL / "R65" / "ad6"))
    ap.add_argument("--tmp", default=str(Path(tempfile.gettempdir()) / "muestra_presets"))
    ap.add_argument("--salida", default=str(DL / "MUESTRA PRESETS"))
    ap.add_argument("--solo", help="presets a renderizar, separados por coma (el resto de _medicion.json se conserva)")
    a = ap.parse_args()
    src_edit, tmp, sal = Path(a.pieza) / "edit", Path(a.tmp), Path(a.salida)
    edit = tmp / "edit"
    (edit / "_assets").mkdir(parents=True, exist_ok=True); sal.mkdir(parents=True, exist_ok=True)
    for f in ["final_txt.mp4", "av_nosubs.mp4", "timeline.json", "master.ass"]:
        if not (edit / f).exists() or (edit / f).stat().st_size != (src_edit / f).stat().st_size:
            shutil.copy2(src_edit / f, edit / f)
    if not (edit / "fonts").exists():
        shutil.copytree(src_edit / "fonts", edit / "fonts")
    temario(edit / "_assets" / "temario.png")
    tl = json.loads((edit / "timeline.json").read_text(encoding="utf-8"))
    words, cortes = tl["words"], PI.cortes_de_timeline(tl)
    segtmp = tmp / "seg"; segtmp.mkdir(exist_ok=True)
    medf = sal / "_medicion.json"
    med = json.loads(medf.read_text(encoding="utf-8")) if medf.exists() else {}
    elegidas = [m for m in MUESTRAS if not a.solo or m["preset"] in a.solo.split(",")
                or m.get("muestra") in a.solo.split(",")]

    # fase 1 (antes de subs, sobre av_nosubs): texto_detras_sujeto + ZOOM de la cascada
    antes = PI.specs_fase(elegidas, "antes_subs")
    out_a = tmp / "av_antes.mp4"
    objs_a = PI.aplicar(edit / "av_nosubs.mp4", antes, words, out_a, edit, segtmp, cortes) if antes else []
    # fase 3 (después de subs): captura y typewriter sobre final_txt; las cards de la cascada, más abajo
    otros = [s for s in PI.specs_fase(elegidas, "despues_subs") if s["preset"] != "cascada_comentarios"]
    out_d = tmp / "final_presets.mp4"
    objs_d = PI.aplicar(edit / "final_txt.mp4", otros, words, out_d, edit, segtmp) if otros else []
    W, H, fps, _, _ = PI.probe(edit / "av_nosubs.mp4")

    def recorte_con_subs(src, A, D, dst):
        # fase 2: los subs se queman ENCIMA de lo de la fase 1 (así va en el pipeline)
        # -ss medio cuadro ANTES: con -ss exacto (redondeado a 4 decimales) el 1er cuadro salía el siguiente (medido)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{A - 0.5 / fps:.4f}", "-copyts", "-i", str(src), "-t", f"{D:.4f}",
                        "-vf", "ass=master.ass:fontsdir=fonts,setpts=PTS-STARTPTS", "-af", "asetpts=PTS-STARTPTS",
                        *PI.venc(18), "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", str(dst)],
                        cwd=str(edit), check=True)

    for spec, n0, n1, obj, seg_s in objs_a + objs_d:
        t0, t1 = n0 / fps, n1 / fps
        preset = spec["preset"]
        nombre = spec.get("muestra", preset)
        if preset == "cascada_comentarios_zoom":
            continue
        dst = sal / f"{nombre}.mp4"
        A = round(max(0.0, t0 - 1.5) * fps) / fps
        D = (t1 + 1.5) - A
        if preset == "texto_detras_sujeto":
            recorte_con_subs(out_a, A, D, dst)
            frs_o, _ = decodificar(out_a, t0, t1)
            frs_s, _ = decodificar(edit / "av_nosubs.mp4", t0, t1)
            m = medir_texto_detras(frs_o, frs_s, obj, fps)
            m["tamano"] = obj.medidas
            m["tapado_por_cuadro_min_med_max"] = [round(min(obj.tapado_por_cuadro), 3),
                                                  round(float(np.mean(obj.tapado_por_cuadro)), 3),
                                                  round(max(obj.tapado_por_cuadro), 3)]
            if spec["texto"].upper() == "UN CURSO DE IA":  # el texto de la ref: comparación directa
                m["vs_referencia"] = {"ref": REF_FRASE, "nuestro": {
                    "alto_letra_frac": obj.medidas["alto_letra_frac"], "ancho_frac": obj.medidas["ancho_frac"],
                    "renglones": 1, "tapado_por_cuadro_max": round(max(obj.tapado_por_cuadro), 3)}}
        else:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{A:.3f}", "-i", str(out_d), "-t", f"{D:.3f}",
                            *PI.venc(18), "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", str(dst)], check=True)
            frs, _ = decodificar(out_d, t0, t1)
            m = medir_captura(frs, fps, H) if nombre == "captura_temario" else medir_typewriter(frs, fps, obj)
        m.update({"tramo_s": [round(t0, 3), round(t1, 3)], "dur_s": round(t1 - t0, 3),
                  "render_s": round(seg_s, 1), "s_por_s_de_video": round(seg_s / (t1 - t0), 2),
                  "muestra": str(dst), "muestra_desde_s": round(A, 3)})
        med[nombre] = m
        print(f"\n== {nombre}\n{json.dumps(m, ensure_ascii=False, indent=1)}")

    # cascada: zoom (fase 1, ya en out_a) → subs (fase 2) → cards SIN zoom (fase 3)
    for spec in [s for s in elegidas if s["preset"] == "cascada_comentarios"]:
        z = next(o for s_, _, _, o, _ in objs_a if s_["preset"] == "cascada_comentarios_zoom")
        t0c, t1c, _ = PI.tramo(words, spec)
        n0, n1 = round(t0c * fps), round(t1c * fps)
        t0, t1 = n0 / fps, n1 / fps
        A = round(max(0.0, t0 - 1.5) * fps) / fps
        D = (max(t1, z.t1) + 1.5) - A
        clip = tmp / "cascada_con_subs.mp4"
        recorte_con_subs(out_a, A, D, clip)
        dst = sal / "cascada_comentarios.mp4"
        objs_c = PI.aplicar(clip, [dict(spec, desde=t0 - A, hasta=t1 - A)], words, dst, edit, segtmp)
        _, _, _, obj, seg_s = objs_c[0]
        nz0, nz1 = round(z.t0 * fps), round(z.t1 * fps)
        # medición: subtítulo (con subs − sin subs, ambos con el mismo zoom) durante TODO el zoom
        con, _ = decodificar(clip, z.t0 - A, z.t1 - A)
        sin, _ = decodificar(out_a, z.t0, z.t1)
        t_abs = [(nz0 + k) / fps for k in range(len(con))]
        ev = eventos_ass(edit / "master.ass")
        ahora = medir_sub_constante(con, sin, t_abs, ev)
        # ANTES (28-09, pipeline viejo): el zoom sobre el cuadro YA subtitulado (final_txt) → se simula igual
        ftx, _ = decodificar(edit / "final_txt.mp4", z.t0, z.t1)
        avn, _ = decodificar(edit / "av_nosubs.mp4", z.t0, z.t1)
        antes_z = medir_sub_constante([z.cuadro(f, k / fps) for k, f in enumerate(ftx)],
                                      [z.cuadro(f, k / fps) for k, f in enumerate(avn)], t_abs, ev)
        n = len(sin)
        fondo = medir_escala_fondo(sin, avn, z, [0, n // 2, n - 1], fps)
        # regreso a 100 %: último cuadro con zoom vs 1er cuadro después (contra av_nosubs)
        par, _ = decodificar(out_a, (nz1 - 1) / fps, (nz1 + 1) / fps)
        par0, _ = decodificar(edit / "av_nosubs.mp4", (nz1 - 1) / fps, (nz1 + 1) / fps)
        dif = [round(float(np.abs(x.astype(np.int16) - y).mean()), 2) for x, y in zip(par, par0)]
        frs, _ = decodificar(dst, t0 - A, t1 - A)
        m = medir_cascada(obj, fps, n1 - n0, frs[-1])
        m.update({"sub_ahora_zoom_antes_de_subs": ahora, "sub_antes_zoom_sobre_subtitulado": antes_z,
                  "fondo_escala": fondo, "zoom_tramo_s": [round(z.t0, 3), round(z.t1, 3)],
                  "zoom_pct_al_final": round(z.zoom * (nz1 - nz0 - 1) / fps * 100, 1),
                  "zoom_regreso_en_corte_s": z.corte_alineado,
                  "dif_media_vs_sin_zoom_ultimo_cuadro_zoom_y_siguiente": dif,
                  "tramo_s": [round(t0, 3), round(t1, 3)], "dur_s": round(t1 - t0, 3),
                  "render_s": round(seg_s, 1), "s_por_s_de_video": round(seg_s / (t1 - t0), 2),
                  "muestra": str(dst), "muestra_desde_s": round(A, 3)})
        med["cascada_comentarios"] = m
        print(f"\n== cascada_comentarios\n{json.dumps(m, ensure_ascii=False, indent=1)}")
    medf.write_text(json.dumps(med, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nOK → {sal}")


if __name__ == "__main__":
    main()
