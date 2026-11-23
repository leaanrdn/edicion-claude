# -*- coding: utf-8 -*-
"""MUESTRA de los CUATRO ESTILOS DE SUBTÍTULO de la casa, sobre material real.

Corre `subs.py` de verdad —el mismo motor y el mismo libass que quema los entregables— una vez por
estilo sobre el `av_nosubs.mp4` de un proyecto, y devuelve:
  · <salida>-comparativa.png : los cuatro estilos sobre el MISMO frame, uno al lado del otro
  · <salida>-<estilo>.mp4    : un tramo corto de cada uno (el karaoke sólo se ve en movimiento)

No inventa nada: si un estilo se ve mal en la muestra, se ve igual de mal en la pieza.

    python muestra_subs.py "<proyecto>/adN" [--seg 8] [--desde 0] [--out <carpeta>]
    python muestra_subs.py "<proyecto>/adN" --estilos kbold-naranja,kbold-azul   # kbold = estilo «5» + caja
"""
import argparse, json, shutil, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")

SKILL = Path.home() / ".claude/skills/edicion-aroll"
ESTILOS = ["montserrat2", "poppins", "montserrat", "inter"]


def run(c, **kw):
    r = subprocess.run(c, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.exit(f"!! {c[0]} falló:\n{(r.stderr or r.stdout)[-1200:]}")
    return r


def _tracking_nueva(estilo):
    """`tracking_pct` de `editar.sync_sub_job` para una pieza nueva sin uno explícito (una sola fuente: `editar.tracking_default`)."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import editar
    return editar.tracking_default(estilo, {}, editada=False)


def dur(p):
    return float(run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                      "-show_entries", "stream=duration", "-of", "csv=p=0", str(p)]).stdout.strip())


def main(proj, seg, desde, out, negro=False, estilos=None):
    estilos = estilos or ESTILOS
    proj = Path(proj)
    edit = proj / "edit"
    for f in ("av_nosubs.mp4", "timeline.json", "job.json"):
        if not (edit / f).exists():
            sys.exit(f"!! falta {edit/f} — el proyecto tiene que estar buildeado")
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    base = json.loads((edit / "job.json").read_text(encoding="utf-8"))
    tl = json.loads((edit / "timeline.json").read_text(encoding="utf-8"))

    # se trabaja sobre una COPIA: subs.py escribe final.mp4 y master.ass en el edit del proyecto,
    # y una muestra no puede pisar el entregable de una pieza.
    tmp = out / "_tmp"; (tmp / "edit").mkdir(parents=True, exist_ok=True)
    # el tramo corto: se recorta el video y se corren los tiempos del timeline para que coincidan
    # `--negro`: mismo tramo y mismos tiempos, pero el fondo es NEGRO PLENO. Sirve para juzgar la
    # tipografía sola —la forma de la letra, el tracking, el peso— sin que el material meta ruido.
    # ⚠ NO reemplaza a la muestra sobre video: sobre negro TODOS los estilos se ven bien, y lo que
    # separa a uno de otro es justamente cómo aguantan un fondo claro.
    if negro:
        run(["ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c=black:s=1080x1920:r=30:d={seg}",
             "-ss", str(desde), "-t", str(seg), "-i", str(edit / "av_nosubs.mp4"),
             "-map", "0:v:0", "-map", "1:a:0", "-shortest",
             "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-pix_fmt", "yuv420p",
             "-c:a", "aac", str(tmp / "edit" / "av_nosubs.mp4")])
    else:
        run(["ffmpeg", "-y", "-ss", str(desde), "-t", str(seg), "-i", str(edit / "av_nosubs.mp4"),
             "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-pix_fmt", "yuv420p",
             "-c:a", "aac", str(tmp / "edit" / "av_nosubs.mp4")])
    d = dur(tmp / "edit" / "av_nosubs.mp4")
    ws = [dict(w, s=round(w["s"] - desde, 3), e=round(w["e"] - desde, 3)) for w in tl["words"]
          if w["e"] > desde and w["s"] < desde + seg]
    if not ws:
        sys.exit("!! ese tramo no tiene palabras: mové --desde")
    for w in ws:
        w["s"] = max(0.0, w["s"]); w["e"] = min(d, w["e"])
    (tmp / "edit" / "timeline.json").write_text(
        json.dumps({**tl, "words": ws, "out_end": d}, ensure_ascii=False), encoding="utf-8")

    # LOS DOS MOMENTOS QUE HAY QUE MIRAR, elegidos MIDIENDO y no a ojo:
    #  · «claro» = el instante con la BANDA DEL SUBTÍTULO más luminosa. Es el caso que decide:
    #    Montserrat e Inter resignan sombra, así que un fondo claro es donde se pierden. Buscar el
    #    frame lindo esconde exactamente el defecto que la muestra tiene que mostrar.
    #  · «lleno» = el instante con más palabras en pantalla (el cartel más ancho).
    # 22-10 noche: sin 470 inventado — `mv` del job o, si no, la 1.ª zona medida (`mv_zonas`); sin ninguna = ROJO
    _mvz = [z[2] for z in (base.get("mv_zonas") or []) if len(z) > 2 and z[2] is not None]
    if base.get("mv") is None and not _mvz:
        sys.exit("!! ROJO muestra_subs: el job no trae `mv` ni `mv_zonas` (altura del sub sin medir) — "
                 "medir la cara (split_aroll --job / mv_zonas en _edicion.json) antes de la muestra")
    MV_ = int(base["mv"] if base.get("mv") is not None else _mvz[0])
    cand = [round(x, 2) for x in
            [(w["s"] + w["e"]) / 2 for w in ws] if 0.1 < x < d - 0.1]
    crop = f"crop=1080:300:0:{max(0, 1920 - MV_ - 200)}"
    # `-v info`, NO `-v error`: `metadata=print` escribe a nivel info y con error queda mudo —
    # el script seguía igual y elegía el primer frame, o sea el peor caso no se medía nunca.
    sig = run(["ffmpeg", "-v", "info", "-i", str(tmp / "edit" / "av_nosubs.mp4"),
               "-vf", f"{crop},signalstats,metadata=print:key=lavfi.signalstats.YAVG",
               "-f", "null", "-"]).stderr
    luma = {}
    for a, b in zip(sig.splitlines(), sig.splitlines()[1:]):
        if "pts_time:" in a and "YAVG" in b:
            luma[round(float(a.split("pts_time:")[1].split()[0]), 2)] = float(b.split("=")[1])
    if luma and cand:
        t_claro = max(cand, key=lambda t: max((v for k, v in luma.items() if abs(k - t) < 0.06), default=0))
        print(f"  banda del subtítulo: luma {min(luma.values()):.0f}-{max(luma.values()):.0f} · "
              f"peor caso (más claro) en t={t_claro:.2f}s")
    else:
        t_claro = cand[0] if cand else 0.5
    t_lleno = max(cand, key=lambda x: sum(1 for w in ws if w["s"] <= x <= w["e"])) if cand else 0.5
    momentos = [("claro", t_claro), ("lleno", t_lleno)]

    frames = []
    for est in estilos:
        j = {**base, "estilo": est, "root": str(tmp), "broll": {}, "inserts": {}, "title": None}
        for k in ("font", "sub_bord", "sub_shadow", "shadow_style", "karaoke", "karaoke_color", "karaoke_caja"):
            j.pop(k, None)          # el preset manda: si el job viejo traía el campo, pisaba al estilo
        for k in ("cortes_forzados", "mv_zonas", "ocultar_sub"):
            j.pop(k, None)          # (07-10) tiempos de la pieza ENTERA: en un tramo recortado apuntan a palabras que no están
                                    # (05-11) + ocultar_sub: con el tramo corrido a 0 escondía subs que sí van (y la muestra no trae carteles)
        j.pop("presets", None)     # (07-10) con presets subs.py fuerza el estilo `presets`: la muestra compara ESTILOS, no la pieza
        # (22-11) el tracking que `editar.py` le da a una pieza NUEVA de ese estilo (no el `tracking_pct` del job de la pieza:
        # el de un montserrat2 dejaba a `inter` en 0) → inter −7,4 (Leandro: le gana al «sin espaciado negativo»), resto 0
        j["tracking_pct"] = _tracking_nueva(j["estilo"])
        if est.startswith("kbold"):  # kbold = estilo «5» + color de caja de la paleta (nunca "estilo": "kbold")
            j["estilo"] = "5"; j["karaoke_caja"] = est.split("-", 1)[1] if "-" in est else "naranja"
        (tmp / "edit" / "job.json").write_text(json.dumps(j, ensure_ascii=False, indent=1), encoding="utf-8")
        shutil.rmtree(tmp / "edit" / "fonts", ignore_errors=True)   # cada estilo trae SU fuente
        r = run([sys.executable, str(SKILL / "subs.py"), str(tmp / "edit" / "job.json")])
        print("  " + [l for l in r.stdout.splitlines() if l.startswith("estilo:")][0])
        mp4 = out / f"muestra-subs-{est}.mp4"
        shutil.move(str(tmp / "edit" / "final.mp4"), mp4)
        shutil.copy(tmp / "edit" / "master.ass", out / f"muestra-subs-{est}.ass")   # (07-10) para verificar los carteles en texto
        pngs = []
        for etq, t in momentos:
            p = tmp / f"{est}-{etq}.png"
            run(["ffmpeg", "-y", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1", str(p)])
            pngs.append(p)
        frames.append((est, pngs)); print(f"  -> {mp4.name}")

    # contact sheet: un frame por estilo en fila, con el nombre arriba.
    # Se arma con PIL y no con `drawtext`: el ffmpeg de esta máquina no tiene fontconfig
    # («Cannot load default config file») y drawtext sin `fontfile=` no renderiza.
    from PIL import Image, ImageDraw, ImageFont
    lab = {"montserrat2": "1 · MONTSERRAT2 — EL ESTÁNDAR (tracking -12 %)",
           "poppins": "2 · POPPINS — silueta completa (ex u7)",
           "montserrat": "3 · MONTSERRAT — borde fino + karaoke",
           "inter": "4 · INTER — blanco pelado",
           "palabra": "PALABRA — como el estándar, 1 palabra en seco"}
    W, H, TOP, GAP = 540, 960, 54, 12
    tf = ImageFont.truetype(str(Path(__file__).parent / "fonts/Montserrat/static/Montserrat-Bold.ttf"), 24)
    tf2 = ImageFont.truetype(str(Path(__file__).parent / "fonts/Montserrat/static/Montserrat-Bold.ttf"), 20)
    salidas = []
    for mi, (etq, tm) in enumerate(momentos):
        hoja = Image.new("RGB", (W * len(estilos) + GAP * (len(estilos) + 1), H + TOP + GAP), (16, 16, 18))
        dr = ImageDraw.Draw(hoja)
        for i, (est, pngs) in enumerate(frames):
            x = GAP + i * (W + GAP)
            hoja.paste(Image.open(pngs[mi]).resize((W, H), Image.LANCZOS), (x, TOP))
            t = lab.get(est, est.upper()); w = dr.textbbox((0, 0), t, font=tf)[2]
            dr.text((x + (W - w) // 2, 16), t, font=tf, fill=(255, 255, 255))
        comp = out / f"muestra-subs-{etq}.png"; hoja.save(comp); salidas.append(comp)

        # y la BANDA del subtítulo a tamaño real, apilada: es donde se ve el borde y la sombra
        banda = Image.new("RGB", (1080, (330 + GAP) * len(estilos) + GAP + 30), (16, 16, 18))
        dr = ImageDraw.Draw(banda)
        dr.text((GAP, 8), f"banda del subtítulo · t={tm:.2f}s · "
                          f"{'PEOR CASO: el fondo más claro del tramo' if etq=='claro' else 'el cartel más ancho'}",
                font=tf2, fill=(210, 210, 215))
        for i, (est, pngs) in enumerate(frames):
            im = Image.open(pngs[mi])
            y0 = max(0, im.height - MV_ - 210)
            banda.paste(im.crop((0, y0, 1080, min(im.height, y0 + 330))), (0, 30 + GAP + i * (330 + GAP)))
        zoom = out / f"muestra-subs-banda-{etq}.png"; banda.save(zoom); salidas.append(zoom)
    shutil.rmtree(tmp, ignore_errors=True)
    for s in salidas: print(f"-> {s}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("proyecto"); ap.add_argument("--seg", type=float, default=8.0)
    ap.add_argument("--desde", type=float, default=0.0)
    ap.add_argument("--out", default=r"C:\Users\user\Downloads\MUESTRA SUBS")
    ap.add_argument("--negro", action="store_true",
                    help="quemar sobre fondo NEGRO en vez del material (la tipografía sola)")
    ap.add_argument("--estilos", help="lista con comas; kbold va como kbold-<color> "
                    "(naranja·azul·amarillo·rosa·verde), p. ej. --estilos kbold-naranja,kbold-rosa")
    a = ap.parse_args()
    main(a.proyecto, a.seg, a.desde, a.out, a.negro, a.estilos.split(",") if a.estilos else None)
