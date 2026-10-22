# -*- coding: utf-8 -*-
"""slideshow_sin_voz.py — pieza SIN VOZ: planos de video a pantalla completa (o cuadro partido) + TEXTOS EN PANTALLA
+ música. Origen: R68 ad7 (04-10, réplica de jj7: 7 planos de video + 10 textos del cliente, cortes secos).

    python scripts/componer/slideshow_sin_voz.py <Downloads/RNN/adN> [--hasta texto|final] [--solo musica|texto]
    (`--solo texto` = corrección de textos: re-quema sobre el sin_texto.mp4 existente + música, sin re-render de planos)
    ⛔ TAMAÑO (04-10): `tam` ≥ el de SU referencia medido con `tamano_texto.py` (R68-ad7: 66 daba 80 % de jj7 →
    90); por texto se puede pisar con `"tam"`. Si un renglón pasa `ancho_max` el script CORTA: más renglones.

Lee `<pieza>/slideshow.json`:
{
  "fuente": "fonts-tools/gfonts/Be_Vietnam_Pro/BeVietnamPro-ExtraBold.ttf",   (relativa a EdicionClaude o absoluta)
  "tam": 66, "ancho_max": 940, "contorno": 4, "sombra": 3,                   (px sobre 1080×1920)
  "music": "referencias/R68-c7-....wav", "music_lufs": -14, "music_fade": 1.0,  (relativa a MUSIC/)
  "entregable": "C:/Users/user/Downloads/FINAL CLAUDE/R68-ad7.mp4",
  "planos": [
    {"id": "P01", "clip": "Man_...mp4", "ss": 0.0, "dur": 3.4, "foco_y": 0.5},
    {"id": "P02", "dur": 3.17, "split": {"costura": 0.50, "difuminado": 140,
        "arriba": {"clip": "...", "ss": 0.3, "foco_y": 0.45}, "abajo": {"clip": "...", "ss": 0.6, "foco_y": 0.5}}},
    {"id": "P10", "clip": "endcard.mp4", "ss": 0, "dur": 7.67, "velocidad": 0.78}   (velocidad < 1 = más lento)
  ],
  "textos": [{"texto": "Si sufrís de pitidos\\nen el oído,", "desde": 0.0, "hasta": 4.8, "y": 0.635}]
}
`clip` relativo a la pieza (o absoluto: banco). `foco_y` = qué altura del fuente queda al centro del recorte (cover).
`y` = centro vertical del bloque de texto (fracción de 1920). El texto va VERBATIM; `\\n` = salto de línea; si una
línea pasa `ancho_max` (medido con PIL sobre la misma fuente) sale con error: se parte en más renglones.
Cortes SECOS (concat sin transición). Video mudo; el único audio es la música (cortada al largo, degradé final,
loudnorm a `music_lufs` porque no hay voz encima).
Salidas en `<pieza>/edit/`: `sin_texto.mp4` (para `capa_vs_persona.py final.mp4 sin_texto.mp4`) · `textos.ass` ·
`final.mp4` · `slideshow_timeline.json` (inicio/fin de cada plano y caja de cada texto) · copia al `entregable`.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import ImageFont

RAIZ = Path(__file__).resolve().parents[2]
W, H, FPS = 1080, 1920, 30


def ff(args):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-v", "error", "-y"] + args, capture_output=True, text=True)
    if r.returncode:
        sys.exit("ffmpeg falló:\n" + r.stderr[-1500:])


def ruta(base, p):
    p = Path(p)
    return p if p.is_absolute() else base / p


def cover(foco_y, h_out):
    """scale cover a 1080 de ancho (o más) y recorte vertical de h_out centrado en foco_y del fuente."""
    return (f"scale={W}:-2:force_original_aspect_ratio=increase,"
            f"crop={W}:{h_out}:0:'max(0,min(ih-{h_out},ih*{foco_y}-{h_out}/2))'")


def plano(pieza, p, out, n):
    """n = cuadros exactos del plano (grilla de 30 fps acumulada: sin deriva entre planos y textos)."""
    dur = n / FPS
    if "split" in p:
        s = p["split"]
        cy = int(H * s.get("costura", 0.5))
        # 07-10 (Leandro: «LAS PANTALLAS DIVIDIDAS SIEMPRE … DEGRADADO/MERGE»): 130 px como split_aroll; nunca 0 (dividía por 0)
        f = max(2, int(s.get("difuminado", 130)))
        ht, hb = cy + f // 2, H - (cy - f // 2)
        a, b = s["arriba"], s["abajo"]
        fc = (f"[0:v]{cover(a.get('foco_y', 0.5), ht)},format=rgba,"
              f"geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(lt(Y,{ht - f}),255,255*({ht}-Y)/{f})'[t];"
              f"[1:v]{cover(b.get('foco_y', 0.5), hb)},pad={W}:{H}:0:{H - hb}[bb];"
              f"[bb][t]overlay=0:0,fps={FPS},format=yuv420p,trim=start_frame=1,setpts=PTS-STARTPTS[v]")
        # 05-10 R71-ad4: el 1.er cuadro del overlay salía sin la mitad de arriba (luma 58 → cuadro_intruso en el corte)
        ff(["-ss", str(a.get("ss", 0)), "-t", str(dur + 0.2), "-i", str(ruta(pieza, a["clip"])),
            "-ss", str(b.get("ss", 0)), "-t", str(dur + 0.2), "-i", str(ruta(pieza, b["clip"])),
            "-filter_complex", fc, "-map", "[v]", "-frames:v", str(n), "-an",
            "-c:v", "libx264", "-crf", "16", "-preset", "medium", str(out)])
        return
    vel = float(p.get("velocidad", 1.0))
    vf = f"setpts=PTS/{vel},{cover(p.get('foco_y', 0.5), H)},fps={FPS},format=yuv420p"
    ff(["-ss", str(p.get("ss", 0)), "-t", f"{dur * vel + 0.2:.3f}", "-i", str(ruta(pieza, p["clip"])),
        "-vf", vf, "-frames:v", str(n), "-an", "-c:v", "libx264", "-crf", "16", "-preset", "medium", str(out)])


def ass_tiempo(t):
    # piso, medio centésimo antes: el cuadro del borde (t exacto, 30 fps) ya muestra el texto nuevo y el anterior no
    # (redondeando, 17,5333 → 17,53 dejaba el texto viejo en el 1er cuadro del plano: capa_vs_persona lo marcó)
    cs = max(0, int((t - 0.005) * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def textos_ass(cfg, fuente, out):
    # ⛔ 07-10 ESTÁNDAR FIJO de texto en pantalla (scripts/comun/texto_estandar.py): ascendente 49 px, texto ≤ 784 px,
    # interlínea 85 px (un Dialogue por renglón, `\pos` a ese paso); `tam` / `ancho_max` / `factor_ref` del json YA NO
    # mandan. Pisarlo sólo si Leandro lo pide: `"estandar": false` (vuelve al `tam` × `factor_ref` de antes).
    sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
    from texto_estandar import fs_para, k_ass, ANCHO_MAX as ANCHO_STD, INTERLINEA
    estandar = cfg.get("estandar", True)
    if estandar:
        tam_std = fs_para(fuente, 1080)                    # em de PIL que da 49 px de ascendente
        kass = k_ass(fuente)                               # libass: Fontsize = em × (winAsc+winDesc)/upm
        tam0, amax = int(round(tam_std * kass)), ANCHO_STD
    else:
        tam0, amax = int(cfg.get("tam", 66)), int(cfg.get("ancho_max", 940))
    nombre = " ".join(ImageFont.truetype(str(fuente), 20).getname())     # p. ej. «Be Vietnam Pro ExtraBold»
    cont, somb = cfg.get("contorno", 4), cfg.get("sombra", 3)
    cab = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n"
           "ScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, "
           "SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, "
           "Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
           f"Style: T,{nombre},{tam0},&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,"
           f"{cont},{somb},5,40,40,0,1\n"
           # estilo C = caja opaca por texto (`"caja": true`; 05-10 R70-ad6): `caja_texto`/`caja_color` = &HBBGGRR
           # ⛔ 05-10 (Leandro, R71-ad5: «los fondos/cuadros de texto deben tener siempre bordes semi-redondos, no
           # rectos 90 grados»): la caja ya NO es la BorderStyle 3 de ASS (esquinas rectas, no se redondea): el texto
           # va en el estilo C sin borde y la caja es un DIBUJO ASS (\p1) de rectángulo redondeado en la capa de abajo.
           f"Style: C,{nombre},{tam0},{cfg.get('caja_texto', '&H00000000')},&H00000000,"
           f"&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,40,40,0,1\n"
           f"Style: D,Arial,20,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1\n"
           "\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, "
           "MarginV, Effect, Text\n")
    ev, cajas = [], []
    col_caja = "&H" + cfg.get("caja_color", "&H00FFFFFF").replace("&", "").replace("H", "")[-6:] + "&"
    radio_k = float(cfg.get("caja_radio", 0.28))     # radio = fracción del alto de la caja (semi-redondo)

    def caja_redonda(t, x0, y0, w, h):
        """Dialogue (capa 0) con un rectángulo de esquinas redondeadas en (x0,y0)-(x0+w,y0+h)."""
        w, h = int(round(w)), int(round(h))
        r = int(round(min(h * radio_k, w / 2, h / 2)))
        p = (f"m {r} 0 l {w - r} 0 b {w} 0 {w} 0 {w} {r} l {w} {h - r} b {w} {h} {w} {h} {w - r} {h} "
             f"l {r} {h} b 0 {h} 0 {h} 0 {h - r} l 0 {r} b 0 0 0 0 {r} 0")
        return (f"Dialogue: 0,{ass_tiempo(t['desde'])},{ass_tiempo(t['hasta'])},D,,0,0,0,,"
                f"{{\\an7\\pos({int(round(x0))},{int(round(y0))})\\p1\\bord0\\shad0\\1c{col_caja}}}{p}{{\\p0}}")
    # 07-10 (Leandro: «los textos en pantalla de los videos de referencia salen más chicos de lo ideal, todos. aumentale
    # un 20%»): el `tam` medido contra la referencia se multiplica por FACTOR_REF (1,20). `"factor_ref": 1.0` en el
    # slideshow.json lo apaga (piezas entregadas antes del 07-10 que se re-rendericen sin querer cambiarles el tamaño).
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verificar"))
        from tamano_texto import FACTOR_REF
    except Exception:
        FACTOR_REF = 1.20
    fac = float(cfg.get("factor_ref", FACTOR_REF))   # ⛔ 07-10: sólo con `"estandar": false`
    for t in cfg["textos"]:
        if estandar:
            tam = tam0                                   # tamaño ASS (Fontsize) del estándar
            f = ImageFont.truetype(str(fuente), tam_std)  # el ancho se mide con el em de PIL
        else:
            tam = int(round(int(t.get("tam", tam0)) * fac))
            f = ImageFont.truetype(str(fuente), tam)
        ancho = lambda s: f.getbbox(s)[2] - f.getbbox(s)[0]
        # ⛔ 04-10 (Leandro, R68-ad7: «al ser tan chicos son poco legibles»): si no entra, MÁS RENGLONES, nunca letra
        # más chica. Desde 07-10 se parte SOLO por palabras (antes cortaba con error y había que poner \n a mano).
        lineas = []
        for bloque in t["texto"].split("\n"):
            cur = ""
            for pal in bloque.split():
                if cur and ancho(cur + " " + pal) > amax:
                    lineas.append(cur); cur = pal
                else:
                    cur = (cur + " " + pal).strip()
            lineas.append(cur)
        t = {**t, "texto": "\n".join(lineas)}
        anchos = [ancho(l) for l in lineas]
        if max(anchos) > amax:
            sys.exit(f"una sola palabra no entra en ancho_max ({max(anchos)} > {amax} px a {tam}): «{t['texto']!r}»")
        tam_box = tam_std if estandar else tam         # alto de caja con el em de PIL (no el Fontsize de ASS)
        alto = int((len(lineas) - 1) * INTERLINEA + tam_box * 1.2) if estandar else int(len(lineas) * tam * 1.22)
        cy = int(H * float(t["y"]))

        def evs(capa, estilo, cy_, pre_, lins, tt=t):
            """Dialogue(s) del texto: estándar = UNO POR RENGLÓN a paso INTERLINEA (85 px); antes un `\\N` de ASS."""
            if not estandar:
                return [f"Dialogue: {capa},{ass_tiempo(tt['desde'])},{ass_tiempo(tt['hasta'])},{estilo},,0,0,0,,"
                        f"{{\\an5\\pos(540,{cy_}){pre_}}}" + "\\N".join(lins)]
            n_ = len(lins)
            return [f"Dialogue: {capa},{ass_tiempo(tt['desde'])},{ass_tiempo(tt['hasta'])},{estilo},,0,0,0,,"
                    f"{{\\an5\\pos(540,{int(round(cy_ + (i - (n_ - 1) / 2) * INTERLINEA))}){pre_}}}{l_}"
                    for i, l_ in enumerate(lins)]
        pre = "" if tam == tam0 else f"\\fs{tam}"
        if t.get("color"):      # 05-10 R71-ad4: color por texto (&HBBGGRR; amarillo = &H00FFFF)
            pre += "\\1c&H" + t["color"].replace("&", "").replace("H", "") + "&"
        if "contorno" in t:     # 05-10 R71-ad6: contorno por texto (px; 0 = sin contorno ni sombra). Default = el de la pieza
            pre += f"\\bord{int(t['contorno'])}" + ("\\shad0" if int(t["contorno"]) == 0 else "")
        if t.get("caja") and cfg.get("caja_por_palabra"):
            # 05-10 R71-ad5: UNA CAJA POR PALABRA (como «Absorción transdérmica» de G11): cada palabra = su Dialogue
            # con \pos propio sobre el estilo C; renglones centrados, hueco `caja_hueco` px entre cajas.
            pad, hueco = int(cfg.get("caja_pad", 18)), int(cfg.get("caja_hueco", 10))
            paso = int(tam_box * 1.2 + 2 * pad + 6)
            alto = paso * len(lineas)
            anchos = []
            for i, l in enumerate(lineas):
                ws = l.split()
                wl = [f.getlength(w) + 2 * pad for w in ws]
                tot = sum(wl) + hueco * (len(ws) - 1)
                anchos.append(int(tot))
                x = 540 - tot / 2
                yl = cy - alto / 2 + paso * (i + 0.5)
                hc = tam_box * 1.2 + 2 * pad
                for w, ww in zip(ws, wl):
                    ev.append(caja_redonda(t, x, yl - hc / 2, ww, hc))
                    ev.append(f"Dialogue: 1,{ass_tiempo(t['desde'])},{ass_tiempo(t['hasta'])},C,,0,0,0,,"
                              f"{{\\an5\\pos({int(x + ww / 2)},{int(yl)}){pre}}}{w}")
                    x += ww + hueco
        elif t.get("caja"):
            pad = int(cfg.get("caja_pad", 18))
            wc, hc = max(anchos) + 2 * pad, alto + 2 * pad
            ev.append(caja_redonda(t, 540 - wc / 2, cy - hc / 2, wc, hc))
            ev.extend(evs(1, "C", cy, pre, lineas))
        else:
            ev.extend(evs(0, "T", cy, pre, lineas))
        cajas.append({"texto": t["texto"].replace("\n", " "), "desde": t["desde"], "hasta": t["hasta"], "tam": tam,
                      "caja": [540 - max(anchos) // 2, cy - alto // 2, 540 + max(anchos) // 2, cy + alto // 2],
                      "letras": sum(c.isalnum() for c in t["texto"]),
                      "lectura_min": round(max(0.8, sum(c.isalnum() for c in t["texto"]) / 17), 2)})
    out.write_text(cab + "\n".join(ev) + "\n", encoding="utf-8")
    return cajas


def musica(cfg, dur, out_audio):
    m = ruta(RAIZ / "MUSIC", cfg["music"])
    fade = float(cfg.get("music_fade", 1.0))
    lufs = float(cfg.get("music_lufs", -14))
    ff(["-i", str(m), "-t", f"{dur:.3f}", "-af",
        f"afade=t=out:st={dur - fade:.3f}:d={fade},loudnorm=I={lufs}:TP=-1.5:LRA=11,aresample=48000",
        "-ac", "2", "-c:a", "aac", "-b:a", "192k", str(out_audio)])


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        return 2
    pieza = Path(a[0])
    cfg = json.loads((pieza / "slideshow.json").read_text(encoding="utf-8"))
    ed = pieza / "edit"
    tmp = ed / "_slideshow"
    tmp.mkdir(parents=True, exist_ok=True)
    fuente = ruta(RAIZ, cfg["fuente"])
    fdir = ed / "fonts"
    fdir.mkdir(exist_ok=True)
    shutil.copy2(fuente, fdir / fuente.name)
    dur = sum(float(p["dur"]) for p in cfg["planos"])
    sin = ed / "sin_texto.mp4"
    solo_musica = "--solo" in a and a[a.index("--solo") + 1] == "musica"
    # grilla de cuadros: cada plano empieza en round(acumulado*30) → los textos se enganchan a esos bordes
    bordes, acc = [0], 0.0
    for p in cfg["planos"]:
        acc += float(p["dur"])
        bordes.append(int(round(acc * FPS)))
    dur = bordes[-1] / FPS
    # tope de b-roll en pantalla (comun/tope_broll.py): 3,0 s; persona CAMINANDO 2,0 s (Leandro 08-10, R70-ad1 P05 4 s)
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
    import tope_broll as TB  # noqa: E402
    largos = [(p["id"], p["clip"], (bordes[i + 1] - bordes[i]) / FPS) for i, p in enumerate(cfg["planos"]) if p.get("clip")]
    malos = [(i, c, d) for i, c, d in largos if TB.excede(d, c)]
    for i, c, d in malos:
        print(f"⛔ {i} «{Path(c).name[:45]}» {d:.2f} s > {TB.tope_para(c)} s → partir en 2 clips (otro clip del banco)")
    if malos and "--solo" not in a:
        sys.exit("tope de b-roll violado (NO declarable): corregir slideshow.json")
    tl = [{"id": p["id"], "desde": round(bordes[i] / FPS, 3), "hasta": round(bordes[i + 1] / FPS, 3)}
          for i, p in enumerate(cfg["planos"])]
    por_id = {x["id"]: x for x in tl}
    for t in cfg["textos"]:            # `"planos": ["P01", "P01b"]` → desde/hasta = bordes reales de esos planos
        if t.get("planos"):
            t["desde"], t["hasta"] = por_id[t["planos"][0]]["desde"], por_id[t["planos"][-1]]["hasta"]
    # `--solo texto` (04-10): re-quema SÓLO la capa de texto sobre el `sin_texto.mp4` que ya existe (no re-renderiza
    # los planos) y vuelve a mezclar la música → una corrección de textos no rehace lo que estaba bien.
    solo_texto = "--solo" in a and a[a.index("--solo") + 1] == "texto"
    if solo_texto and not sin.exists():
        sys.exit(f"--solo texto: falta {sin}")
    if not solo_musica:
        if not solo_texto:
            partes = []
            for i, p in enumerate(cfg["planos"]):
                o = tmp / f"p{i:02d}_{p['id']}.mp4"
                plano(pieza, p, o, bordes[i + 1] - bordes[i])
                partes.append(o)
            lista = tmp / "lista.txt"
            lista.write_text("".join(f"file '{x.name}'\n" for x in partes), encoding="utf-8")
            ff(["-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(sin)])
        # ⛔ 04-10 (R68-ad7): un plano puede salir con UN cuadro menos que su grilla (P05: 95 en vez de 96) y desde
        # ahí todos los cortes reales caen 1 cuadro antes → cada texto se veía 1 cuadro sobre el plano SIGUIENTE
        # (el de P08 sobre el endcard; capa_vs_persona lo marcó en 17,50 y 20,65 s). Los bordes salen de los
        # cuadros REALES de cada parte renderizada.
        partes_ex = [tmp / f"p{i:02d}_{p['id']}.mp4" for i, p in enumerate(cfg["planos"])]
        if all(x.exists() for x in partes_ex):
            reales = [0]
            for x in partes_ex:
                n = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v",
                                    "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", str(x)],
                                   capture_output=True, text=True).stdout.strip()
                reales.append(reales[-1] + int(n))
            if reales != bordes:
                print(f"   aviso: cortes reales ≠ grilla en {sum(1 for u, v in zip(reales, bordes) if u != v)} "
                      f"borde(s) → los textos se enganchan a los REALES")
                bordes, dur = reales, reales[-1] / FPS
                tl = [{"id": p["id"], "desde": round(bordes[i] / FPS, 3), "hasta": round(bordes[i + 1] / FPS, 3)}
                      for i, p in enumerate(cfg["planos"])]
                por_id = {x["id"]: x for x in tl}
                for t in cfg["textos"]:
                    if t.get("planos"):
                        t["desde"], t["hasta"] = por_id[t["planos"][0]]["desde"], por_id[t["planos"][-1]]["hasta"]
        cajas = textos_ass(cfg, fuente, ed / "textos.ass")
        (ed / "slideshow_timeline.json").write_text(json.dumps({"duracion": round(dur, 3), "planos": tl,
                                                                 "textos": cajas}, ensure_ascii=False, indent=1),
                                                     encoding="utf-8")
        # ass con rutas relativas (Windows: la «:» de la unidad rompe el filtro)
        r = subprocess.run(["ffmpeg", "-hide_banner", "-v", "error", "-y", "-i", "sin_texto.mp4", "-vf",
                            "ass=textos.ass:fontsdir=fonts", "-an", "-c:v", "libx264", "-crf", "16",
                            "-preset", "medium", "con_texto_mudo.mp4"], cwd=ed, capture_output=True, text=True)
        if r.returncode:
            sys.exit("ass falló:\n" + r.stderr[-1500:])
        if "--hasta" in a and a[a.index("--hasta") + 1] == "texto":
            print(f"-> {ed / 'con_texto_mudo.mp4'}")
            return 0
    musica(cfg, dur, tmp / "musica.m4a")
    ff(["-i", str(ed / "con_texto_mudo.mp4"), "-i", str(tmp / "musica.m4a"), "-map", "0:v", "-map", "1:a",
        "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", str(ed / "final.mp4")])
    if cfg.get("entregable"):
        Path(cfg["entregable"]).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ed / "final.mp4", cfg["entregable"])
    print(f"-> {ed / 'final.mp4'}  ({dur:.2f} s)" + (f"  -> {cfg['entregable']}" if cfg.get("entregable") else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
