# -*- coding: utf-8 -*-
"""FX PASS estándar del estudio — la última capa de todo creativo a-roll.

Aplica, en una sola pasada de ffmpeg y sobre el render ya subtitulado:
  1. apertura con ZOOM-OUT rápido (1.20x -> 1.0x en 4 frames)  — scale+crop eval=frame, NUNCA zoompan
  2. LIGHT-LEAK cálido 2.4x en CADA corte (--every 1)          — screen en gbrp + repeatlast
  3. Fast Whoosh en el frame 0 — y NADA MÁS con `--solo-apertura`, que es el default de la casa
     desde 2026-08-24 (sin whoosh por luz, sin Bell en el hook)

⛔ LA LUZ RÁPIDA ES UNA DE LAS DOS ÚNICAS TRANSICIONES DE LA CASA (Leandro, 2026-08-23) — la otra
es el whip espejo (`whip_espejo.py`, ANTES de subs). El xfade quedó retirado: el build entrega
cortes secos y la textura del corte la pone ESTA pasada, así que `--every 1` es el default y ya no
hay uniones sin transición. El corte que lleva WHIP se saca con `--salvo` (no lleva luz ni whoosh:
el whip ya es un estímulo ALTO y va mudo por diseño).

Uso:
    python fx_pass.py <video.mp4> <salida.mp4> --cuts 6.37 11.03 17.63 24.73 31.50
    python fx_pass.py <video.mp4> <salida.mp4> --cuts-from-timeline edit/timeline.json
    ... [--salvo 6.80 18.67]  # los cortes que llevan whip espejo: sin luz y sin whoosh
    ... [--every 1] [--no-audio] [--zoom 1.5 --zoom-frames 6]   # MimoPet: superzoom 0.2 s
    ... [--apertura enfoque]   # 17-11 (XCEPTION P5b, A03): FOCUS-PULL, arranca desenfocado y se enfoca en 12 cuadros (texto nítido con --base-sin-texto)
                               # + whoosh suave (números en scripts/comun/decisiones/aperturas.json -> tipos.enfoque)
    ... [--apertura-sfx SONIDOS/Ding.WAV]   # reemplaza el Whoosh SÓLO en la apertura (opt-in,
                                             # el default de la casa sigue siendo Whoosh); el
                                             # ataque del asset se mide y se alinea al mismo
                                             # instante que el Whoosh (memoria
                                             # sfx-se-alinea-por-el-ataque, IMPREVISTOS.md §1)

Los tiempos de corte salen del `timeline.json` que emite build.py (cambio de `take`).

GOTCHAS que esta receta ya resuelve (no improvisar otra, ver /edicion-aroll §4):
  · `format=gbrp` en AMBAS entradas del blend — con rgb24 todo el video sale MAGENTA.
  · cola corta + `shortest=0:repeatlast=1` — con `shortest=1` el video se TRUNCA donde termina el
    primer leak (un video de 60 s salía de 20 s). `tpad stop=-1` NUNCA: buffering desbocado.
  · verificar siempre la duración del STREAM de video, no la del contenedor (esconde truncados).
"""
import argparse, json, struct, subprocess, sys, tempfile, wave
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from venc import venc   # ⛔ 28-09: NVENC si hay GPU (CQ=CRF+4), si no libx264
sys.stdout.reconfigure(encoding="utf-8")

SKILL = Path(__file__).resolve().parent.parent
LEAK  = SKILL / "assets" / "lightleak-calido.mp4"
LEAK_B = SKILL / "assets" / "lightleak-calido-b.mp4"   # espejada: la segunda de la alternancia
SND   = Path(r"C:\Users\user\Downloads\EdicionClaude\SONIDOS")
WHOOSH, BELL = SND / "Fast Whoosh 10.WAV", SND / "Bell 2.WAV"

SPEED = 2.4                        # light-leak RÁPIDA = el estándar (Leandro, 2026-09-03: era 1.8)
LKD   = 1.001 / SPEED
PEAK  = (0.5 / 1.001) * LKD        # el pico de brillo cae justo en el corte
MIN_SEP = 2.0                      # ⛔ dos luces a menos de esto se leen como UN parpadeo
LUZ_MS_MIN, LUZ_MS_MAX = 150, 900   # V19d: duración pedida POR LUZ (ms); fuera de rango se recorta
WHOOSH_DELAY = 0.05                # el instante donde el WHOOSH landea su ataque hoy (legacy)


def onset_s(path, thr=0.10):
    """⛔ EL SFX SE ALINEA POR SU ATAQUE, NUNCA POR LA MUESTRA 0 (memoria
    `sfx-se-alinea-por-el-ataque`, IMPREVISTOS.md §1): el archivo puede traer aire adelante
    (click.WAV trae 47 ms) y pegarlo en t=0 deja el golpe tarde. Se mide sobre el propio asset —
    nunca se hardcodea un valor en ms— y se resta de la posición donde tiene que caer.
    Devuelve la primera muestra que llega al `thr` (10 %) del pico, en segundos."""
    tmp = Path(tempfile.mktemp(suffix=".wav"))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(path), "-ac", "1", "-ar", "48000",
                    "-sample_fmt", "s16", str(tmp)], check=True)
    w = wave.open(str(tmp), "rb")
    sr, n = w.getframerate(), w.getnframes()
    data = w.readframes(n); w.close()
    tmp.unlink(missing_ok=True)
    samples = struct.unpack("<%dh" % n, data)
    peak = max((abs(s) for s in samples), default=0)
    if peak == 0:
        return 0.0
    thr_v = thr * peak
    idx = next(i for i, s in enumerate(samples) if abs(s) >= thr_v)
    return idx / sr

# Apertura con zoom-out. Dos recetas según la marca:
#   Mentra / estándar : 1.20x en 4 frames (0.14 s)
#   MimoPet          : SUPERZOOM 1.50x en 6 frames (0.2 s)  -> --zoom 1.5 --zoom-frames 6
def zoom_chain(z0=1.20, nf=4):
    """scale+crop con eval=frame. NUNCA zoompan: dropea frames (ver memoria mimotag-batch-editado)."""
    if z0 <= 1.0 or nf <= 0:
        return "null"
    step = (z0 - 1.0) / nf
    e = f"if(lt(n,{nf}),{z0:g}-{step:g}*n,1)"
    return (f"scale=w='trunc(iw*({e})/2)*2':h='trunc(ih*({e})/2)*2':eval=frame,"
            "crop=1080:1920:x='(in_w-1080)/2':y='(in_h-1920)/2'")


ZIN = [1.13, 6]      # apertura zoom_in_borroso: zoom máximo y cuadros de subida (valores en scripts/comun/decisiones/aperturas.json)


def zoom_in_chain(z=None, nf=None):
    """24-10 (§26, vocabulario 06-10: ZOOM = del encuadre normal a uno MÁS CERRADO sobre la persona). Apertura zoom_in_borroso:
    escala 1 -> z en `nf` cuadros con desenfoque que se va (primeros nf cuadros) y asienta de vuelta a 1 en otros nf (sin corte).
    scale eval=frame + crop (NUNCA zoompan), centrado un poco hacia arriba (la cara)."""
    z = z or ZIN[0]
    nf = int(nf or ZIN[1])
    tri = f"if(lt(n,{nf}),n/{nf},if(lt(n,{2*nf}),({2*nf}-n)/{nf},0))"
    e = f"(1+({z:g}-1)*{tri})"
    w = (f"[w0]scale=w='trunc(1080*{e}/2)*2':h='trunc(1920*{e}/2)*2':eval=frame,"
         f"crop=1080:1920:x='(in_w-1080)/2':y='(in_h-1920)*0.35',"
         f"gblur=sigma=22:enable='lt(n,{nf})'[w]")
    return (f"[0:v]setsar=1,split[a][b];[a]trim=end_frame={2*nf},setpts=PTS-STARTPTS[w0];{w};"
            f"[b]trim=start_frame={2*nf},setpts=PTS-STARTPTS[r];[w][r]concat=n=2:v=1:a=0,setsar=1[v]")


def whip_chain(nf=6, amp=1.25):
    """24-10 (§26) apertura WHIP en el cuadro 0: barrido horizontal borroso de `nf` cuadros (0,2 s a 30 fps) que cae en el encuadre.
    Cuadro 0: escala `amp`, corrido todo a la derecha y con blur horizontal; cuadro nf: escala 1, centrado, nítido (sin salto).
    scale eval=frame + crop (NUNCA zoompan). Devuelve el filtro de video COMPLETO (con split/trim/concat)."""
    e = f"({amp:g}-({amp:g}-1)*n/{nf})"
    ease = f"(1-n/{nf})*(1-n/{nf})"      # el desplazamiento frena al llegar
    w = (f"[w0]scale=w='trunc(1080*{e}/2)*2':h='trunc(1920*{e}/2)*2':eval=frame,"
         f"crop=1080:1920:x='(in_w-1080)*(0.5+0.5*{ease})':y='(in_h-1920)/2',"
         f"gblur=sigma=26:sigmaV=0:enable='lt(n,{nf})'[w]")
    return (f"[0:v]setsar=1,split[a][b];[a]trim=end_frame={nf},setpts=PTS-STARTPTS[w0];{w};"
            f"[b]trim=start_frame={nf},setpts=PTS-STARTPTS[r];[w][r]concat=n=2:v=1:a=0,setsar=1[v]")


def enfoque_chain(base=None):
    """17-11 (XCEPTION P5b, técnica A03 FOCUS-PULL en el cuadro 0): el a-roll arranca DESENFOCADO y se enfoca en `cuadros` cuadros,
    sin escala ni movimiento. Forma copiada de `whip_chain` (apertura = pre-paso de `fx()` con gblur + `enable` por cuadro sobre
    los primeros cuadros); los números NO viven acá: scripts/comun/decisiones/aperturas.json -> tipos.enfoque (blur_px 25,
    cuadros 8, `forma` medida en la ficha 27 R1, sigma = px · sigma_por_px). Un gblur por cuadro: gblur no evalúa la sigma por
    cuadro. -> (filtro de video COMPLETO con [v], whoosh_db de la apertura)."""
    e = json.loads((RAIZ_E / "scripts" / "comun" / "decisiones" / "aperturas.json").read_text(encoding="utf-8"))["tipos"]["enfoque"]
    nf = int(e["cuadros"])
    sig = [e["blur_px"] * e["sigma_por_px"] * _interp(e["forma"], k / nf) for k in range(nf)]
    bl = ",".join(f"gblur=sigma={s_:.3f}:enable='eq(n,{k})'" for k, s_ in enumerate(sig) if s_ > 0.3)
    if not base:
        return f"[0:v]setsar=1,{bl or 'null'}[v]", float(e.get("whoosh_db", 0))
    # 17-11 (Leandro, MUESTRA P5b: «arreglá el defecto»): con la BASE SIN TEXTO (input 1 = edit/av_nosubs.mp4) se desenfoca sólo
    # la base y el texto —lo que difiere entre el render y la base (`_MASCARA_TEXTO`)— se pega NÍTIDO encima; en A03 el texto está
    # nítido desde el cuadro 0. Sólo los `nf` cuadros de la apertura pasan por la máscara; después, el render tal cual.
    return (f"[0:v]setsar=1,split=2[t0][tt];[tt]trim=end_frame={nf},split=2[t1][t2];"
            f"[1:v]setsar=1,trim=end_frame={nf},split=2[b0][b1];"
            f"[b0]{bl or 'null'},format=gbrp[bb];[t2]format=gbrp[tg];[t1]format=gbrp[t1g];[b1]format=gbrp[b1g];"
            f"[t1g][b1g]blend=all_mode=difference,{_MASCARA_TEXTO},format=gbrp[m];"
            f"[bb][tg][m]maskedmerge[mm];[t0][mm]overlay=eof_action=pass,format=yuv420p[v]"), float(e.get("whoosh_db", 0))


# máscara del TEXTO = |render − base| (en RGB) > ~14 niveles; erosión = fuera los puntitos del ruido de compresión (H74 ad3), engordada 4 px y suavizada
_MASCARA_TEXTO = "format=gray,lut=c0='clip((val-14)*10,0,255)',erosion,dilation,dilation,dilation,dilation,gblur=sigma=1.2"


def base_coincide(src, base, tope=0.35):
    """¿`base` es el mismo video que `src` sin el texto? Fracción de la máscara de texto en el cuadro 0 (≤ `tope`).
    Una base de otra pieza o de otra versión daría máscara en todo el cuadro = sin desenfoque en silencio. -> (ok, fracción)."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-i", str(base), "-filter_complex",
                        f"[0:v]trim=end_frame=1,setsar=1,format=gbrp[a];[1:v]trim=end_frame=1,setsar=1,format=gbrp[b];"
                        f"[a][b]blend=all_mode=difference,{_MASCARA_TEXTO},signalstats,"
                        f"metadata=print:key=lavfi.signalstats.YAVG:file=-", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    v = [float(x.split("=")[1]) for x in r.stdout.splitlines() if "YAVG=" in x]
    if r.returncode or not v:
        return False, None
    fr = v[0] / 255.0
    return fr <= tope, fr


RAIZ_E = Path(__import__("os").environ.get("EDICION_RAIZ", r"C:\Users\user\Downloads\EdicionClaude"))
KFN = [None]       # apertura zoom_kf: nombre del tipo en aperturas.json -> zoom_kf


def cabeza_cuadro0(src, t=0.0):
    """Caja de la cabeza (0-1) en el cuadro 0 de `src`, con el MISMO detector que mide las referencias
    (scripts/analisis/medir_zoom_apertura.py --solo-cabeza: YOLOv8n-pose). None si no se ve a nadie."""
    py = r"C:\Program Files\Python312\python.exe"
    py = py if Path(py).exists() else sys.executable
    r = subprocess.run([py, str(RAIZ_E / "scripts" / "analisis" / "medir_zoom_apertura.py"), str(src), "--solo-cabeza", "--t", str(t)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    try:
        c = json.loads(r.stdout.strip().splitlines()[-1])
    except Exception:
        return None
    return c if c and "x0" in c else None


def _interp(pts, x):
    """Interpolación lineal en pts=[(x, y)...] ordenados; fuera del rango, el extremo."""
    if x <= pts[0][0]:
        return pts[0][1]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0) if x1 > x0 else y1
    return pts[-1][1]


def _pieces(vals, tol=0.0006):
    """Valores por cuadro -> puntos (m, v) de una poligonal que los sigue a +-tol (greedy)."""
    if len(vals) < 3:
        return list(enumerate(vals))
    out, i = [(0, vals[0])], 0
    while i < len(vals) - 1:
        j = i + 1
        while j + 1 < len(vals):
            k = j + 1
            if all(abs(vals[q] - (vals[i] + (vals[k] - vals[i]) * (q - i) / (k - i))) <= tol for q in range(i, k + 1)):
                j = k
            else:
                break
        out.append((j, vals[j])); i = j
    return out


PUNCH = [[]]       # apertura zoom_punch: lista de (segundo del golpe, segundos que sostiene)


def punch_ent(res, t, hold, fps=30, z=None):
    """Entrada tipo zoom_kf para UN punch de v03: 1 -> z en 1 cuadro, sostiene `hold` s con subida lenta (`creep`), vuelve a 1 de golpe."""
    z = z or res["z"]
    z2 = z * (1 + res["creep"])
    h = max(hold, 2 / fps)
    return dict(arranca_s=t, queda=False, punto_fijo_en_cabezas=res["punto_fijo_en_cabezas"],
                keyframes=[[0.0, 1.0, 0.0], [1 / fps, z, 0.0], [h, z2, 0.0], [h + 1 / fps, 1.0, 0.0]])


def zoom_kf_chain(nombre, src, cuts=None, fps=30, ent=None, t_cab=0.0):
    """24-10 (Leandro: «seguir el flow EXACTO» de la referencia): apertura copiada de KEYFRAMES medidos
    (scripts/comun/decisiones/aperturas.json -> zoom_kf[nombre]: [t_rel_s, Z, sigma_frac] por cuadro de la ref).
    El punto fijo del zoom se pone donde la ref lo pone RESPECTO DE LA CABEZA (caja del cuadro 0 de ESTA pieza, mismo detector):
    crop x=(in_w-1080)*px, y=(in_h-1920)*py -> el punto (px,py) no se mueve mientras escala. NUNCA el centro del cuadro por defecto.
    scale eval=frame + crop (NUNCA zoompan). Z>=1 siempre (no deja bordes). `queda`: se mantiene hasta el 1.er corte de la pieza.
    -> (filtro de video COMPLETO con [v], info) o (None, motivo) si no hay cabeza."""
    ap = json.loads((RAIZ_E / "scripts" / "comun" / "decisiones" / "aperturas.json").read_text(encoding="utf-8"))
    ent = ent or ap["zoom_kf"][nombre]
    cab = cabeza_cuadro0(src, t_cab)
    if not cab:
        return None, "no se ve ninguna cabeza en el cuadro 0: sin apertura (no se centra en el medio)"
    dx, dy = ent["punto_fijo_en_cabezas"]
    hw, hh = (cab["x1"] - cab["x0"]) / 2, (cab["y1"] - cab["y0"]) / 2
    px = min(max(cab["cx"] + dx * hw, 0.02), 0.98)
    py = min(max(cab["cy"] + dy * hh, 0.02), 0.98)
    kf = ent["keyframes"]
    zp = [(t, z) for t, z, _ in kf]
    sp = [(t, s) for t, _, s in kf]
    n0 = int(round(ent["arranca_s"] * fps))
    nf = int(round(kf[-1][0] * fps)) + 1
    E = n0 + nf
    if ent.get("queda"):
        # «se queda hasta el 1.er corte»: el primero que llegue de (a) los cortes del timeline, (b) el primer CAMBIO DE PLANO visible
        # del propio video (b-roll/insert/split que el timeline no lista como corte de toma)
        cand = [c for c in (cuts or [])] + ([cab["primer_corte_s"]] if cab.get("primer_corte_s") else [])
        cut_f = next((int(round(c * fps)) for c in sorted(cand) if c * fps > E - 1), None)
        E = cut_f if cut_f else E + int(1.5 * fps)
    m_tot = E - n0
    zl = [_interp(zp, m / fps) for m in range(m_tot)]
    # ⛔ 24-10 vuelta 2 (TEMBLOR): los keyframes medidos en la ref traen el ruido de la medición (±0,3 % por cuadro en el «sostenido»)
    # y se veía como temblor. Los tramos SOSTENIDOS (>= 12 cuadros sin salto > 2 %) se suavizan con media móvil de 9; los saltos quedan secos.
    cortes_ = [0] + [m for m in range(1, m_tot) if abs(zl[m] - zl[m - 1]) > 0.02] + [m_tot]
    for a_, b_ in zip(cortes_, cortes_[1:]):
        if b_ - a_ >= 12:
            seg = zl[a_:b_]
            zl[a_:b_] = [sum(seg[max(0, k - 4):k + 5]) / len(seg[max(0, k - 4):k + 5]) for k in range(len(seg))]
            zl[a_], zl[b_ - 1] = seg[0], seg[-1]
        elif b_ - a_ >= 2 and False:
            pass
    sl = [_interp(sp, m / fps) * 1080 if m < nf else 0.0 for m in range(m_tot)]
    pz = _pieces(zl)
    def _expr(v):
        e_ = f"{zl[-1]:.4f}"
        for (m0, z0), (m1, z1) in reversed(list(zip(pz, pz[1:]))):
            e_ = f"if(lt({v},{m1}),{z0:.4f}+({z1 - z0:.4f})*({v}-{m0})/{m1 - m0},{e_})"
        return e_
    e = _expr("n")                                    # para el crop
    # ⛔ 24-10: el `n` de `scale eval=frame` va ADELANTADO 1 cuadro respecto del de `crop` (medido: con Z=if(lt(n,3),1,1.2) el
    # cuadro 2 sale ya escalado 1,2 pero con el offset de Z=1 -> un cuadro anclado en la esquina). El scale usa max(n-1,0).
    es = _expr("max(n-1,0)")
    bl, i = [], 0
    while i < m_tot:                                  # gblur por tramos de sigma igual (cuantizado a 0,25 px)
        q = round(sl[i] * 4) / 4
        j = i
        while j + 1 < m_tot and round(sl[j + 1] * 4) / 4 == q:
            j += 1
        if q >= 0.25:
            bl.append(f"gblur=sigma={q:g}:enable='between(n,{i},{j})'")
        i = j + 1
    # ⛔ 24-10 (HERRAMIENTA zoom): NUNCA `in_w`/`in_h` en el crop de un scale eval=frame: crop los fija en la CONFIGURACIÓN (cuadro 0,
    # escala 1 -> in_w=1080) y el desplazamiento queda en 0 = el zoom ancla en la ESQUINA SUPERIOR IZQUIERDA (medido: punto fijo (0,0)).
    # Por eso el offset se calcula con la MISMA expresión de la escala (n está disponible en crop).
    # SOBREMUESTREO ×2: se escala a 2160x3840·Z (ancho/alto PARES a ×2 = resolución de 0,5 px en el 1×), se recorta 2160x3840 y se baja a
    # 1080x1920. Con ancho/alto pares a 1× y crop entero, la imagen saltaba 1-2 px entre cuadros (temblor).
    ws, hs = f"(trunc(2160*({e})/2)*2)", f"(trunc(3840*({e})/2)*2)"
    wss, hss = f"(trunc(2160*({es})/2)*2)", f"(trunc(3840*({es})/2)*2)"
    w = (f"[w0]scale=w='{wss}':h='{hss}':eval=frame:flags=bicubic,"
         f"crop=2160:3840:x='({ws}-2160)*{px:.4f}':y='({hs}-3840)*{py:.4f}',scale=1080:1920:flags=bicubic" + ("," + ",".join(bl) if bl else "") + "[w]")
    pre = f"[a]trim=end_frame={n0},setpts=PTS-STARTPTS[p];" if n0 > 0 else ""
    union = "[p][w][r]concat=n=3:v=1:a=0" if n0 > 0 else "[w][r]concat=n=2:v=1:a=0"
    ns = 3 if n0 > 0 else 2
    ch = (f"[0:v]setsar=1,split={ns}{'[a]' if n0 > 0 else ''}[b][c];{pre}"
          f"[b]trim=start_frame={n0}:end_frame={E},setpts=PTS-STARTPTS[w0];{w};"
          f"[c]trim=start_frame={E},setpts=PTS-STARTPTS[r];{union},setsar=1[v]")
    info = dict(n0=n0, E=E, px=round(px, 4), py=round(py, 4), cabeza=cab, z_max=round(max(zl), 4), cuadros_efecto=nf)
    return ch, info


def _mp4_sano(p, D):
    """⛔ 11-10: el mp4 existe, pesa algo y su STREAM de video dura ≈ D (un segfault de NVENC dejaba 48 bytes)."""
    p = Path(p)
    return p.exists() and p.stat().st_size > 10_000 and abs(vdur(p) - D) < 0.5


def vdur(p):
    """Duración del STREAM de video (el contenedor miente cuando hay truncado)."""
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=duration", "-of", "default=nw=1:nk=1", str(p)],
                       capture_output=True, text=True).stdout.strip()
    return float(o) if o and o != "N/A" else 0.0


def cuts_from_timeline(path):
    """Bordes de take del timeline.json de build.py — o, si el timeline es el de `build_av.py`
    (VO sobre b-roll: palabras sin `take`), los inicios de cada beat.

    ⛔ LA COSTURA SIN MATERIAL (Leandro, 2026-09-27): cuando `build.py` no tuvo cuadros reales
    hasta el cambio de plano y siguió de largo con la OTRA toma para completar el aire (campo
    `salto_plano` por take en el timeline), el salto de encuadre queda DENTRO del take saliente,
    pegado (<0,2s) al corte de bloque — «el pico de la luz tiene que caer sobre el cambio de
    plano, no sólo sobre el corte entre bloques». Se sustituye el corte de ESA costura por el
    instante del salto: la luz sigue siendo UNA por costura (no se suma una segunda), sólo se
    retiman para que su pico tape el salto real en vez del punto de palabra."""
    tl = json.loads(Path(path).read_text(encoding="utf-8"))
    w = tl["words"]
    if w and "take" not in w[0]:
        return [round(b["out"][0], 2) for b in tl.get("beats", [])[1:]]
    cuts = [round(w[i]["s"], 2) for i in range(1, len(w)) if w[i]["take"] != w[i - 1]["take"]]
    # una costura por take (salvo el último): si cuenta y orden coinciden, se puede mapear 1 a 1.
    saltos = [t.get("salto_plano") for t in tl.get("takes", [])[:-1]]
    if len(saltos) == len(cuts) and any(s is not None for s in saltos):
        cuts = [round(s, 2) if s is not None else c for c, s in zip(cuts, saltos)]
    return cuts


AGRESIVA = Path(r"C:\Users\user\Downloads\EdicionClaude\apertura_agresiva.py")


def saltos_from_timeline(path):
    """Instantes de SALTO DE PLANO (campo `salto_plano` no nulo por take, salvo el último) del timeline de build.py.
    20-10 (Leandro, «nunca luz salvo…»): `build.py` sólo lo escribe cuando el salto cae DENTRO de la voz (no se puede recortar);
    es el único caso de luz de costura que sobrevive con `--every 0`. [] si el timeline no tiene takes (VO sobre b-roll)."""
    try:
        tl = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    return [round(float(t["salto_plano"]), 2) for t in tl.get("takes", [])[:-1] if t.get("salto_plano") is not None]


def luces_salto(saltos, min_sep=MIN_SEP, ya=None, salvo=None):
    """Luz de la casa en cada salto de plano (excepción (a) de «Luz: dónde va», 20-10) → (luces, secas). Respeta `min_sep`
    contra las luces `ya` puestas y entre sí (gana la primera); la que no entra va SECA (aviso de una línea). Función PURA,
    la usa `plan_luces` (y por eso fx, cierre, parche por ventana, bordes_broll y el editor de retoques ven las MISMAS luces)."""
    luces, secas = [], []
    prev = sorted(ya or [])
    for t in sorted(set(round(float(s), 2) for s in (saltos or []))):
        if salvo and any(abs(t - s) <= 0.08 for s in salvo):
            secas.append(t)
        elif min_sep > 0 and any(abs(t - u) < min_sep for u in prev + luces):
            secas.append(t)
        else:
            luces.append(t)
    return luces, secas


def plan_luces(cuts, every=1, salvo=None, min_sep=MIN_SEP, saltos=None):
    """Qué cortes llevan LUZ y cuáles van secos → (leaks, fuera, cuts_all). ÚNICA fuente: la usan `fx()` y el parche por
    ventana (scripts/componer/parche_ventana.py: la luz k de la ventana tiene que ser la MISMA k —y la misma variante A/B—
    que en el render completo; 07-10, extraída de `fx()` sin cambiar su lógica).
    20-10: con `every == 0` (sin luces de costura) y `saltos` (de `saltos_from_timeline`), igual hay una luz en cada SALTO DE
    PLANO no nulo (`luces_salto`). Con `every > 0` los saltos ya son los cortes (`cuts_from_timeline` los sustituye)."""
    if every == 0 and saltos:
        lz, secas = luces_salto(saltos, min_sep, salvo=salvo)
        if secas:
            print(f"   ⚠ {len(secas)} salto(s) de plano ({', '.join(f'{t:.2f}' for t in secas)} s) sin luz: a menos de "
                  f"{min_sep:.1f}s de otra luz (o con whip): van SECOS")
        return lz, list(salvo or []) + secas, list(cuts or [])
    fuera = list(salvo or [])
    cuts_all = list(cuts or [])
    if cuts and fuera:
        cuts = [t for t in cuts if all(abs(t - s) > 0.08 for s in fuera)]
    leaks = cuts[::every] if (cuts and every > 0) else []

    # ⛔ NUNCA DOS TRANSICIONES A MENOS DE 2 s (Leandro, 2026-09-22, sobre R64·c1: *«no poner 2
    # transiciones cada 2 segs; remover transición de luz 0:26-0:27»*). La luz va en TODOS los
    # cortes por la regla del 23-08, pero cuando dos takes cortos se tocan las dos luces se leen
    # como UN parpadeo, no como dos transiciones — y encima el segundo corte se pierde, que es
    # justo lo que la luz tenía que marcar. Es la regla de `/ritmo` («máx. 3 estímulos ALTOS en
    # 1 s») en el único caso donde el motor los genera solo.
    # Gana el PRIMERO: es el que abre el bloque nuevo; el de atrás va seco.
    # ⚠ Se resuelve acá y no con `--salvo` a mano: hacerlo a mano depende de que alguien mire la
    # lista de luces pieza por pieza, y lo medido es que nadie la mira.
    if leaks and min_sep > 0:
        quedan, ult = [], -1e9
        for t in leaks:
            if t - ult < min_sep:
                fuera.append(t)
            else:
                quedan.append(t); ult = t
        if len(quedan) != len(leaks):
            print(f"   ⚠ {len(leaks)-len(quedan)} luz/luces a menos de {min_sep:.1f}s de la "
                  f"anterior: van SECAS")
        leaks = quedan
    return leaks, fuera, cuts_all

def fx(src, out, cuts, every=1, audio=True, zoom=1.20, zoom_frames=4, sfx_vol=0.75, CRF=18,
       apertura="agresiva", salvo=None, solo_apertura=False, leak_speed=SPEED,
       min_sep=MIN_SEP, apertura_sfx=None, apertura_ataque=None, luz_ms=None, saltos=None, sin_whoosh=False, base_sin_texto=None):
    src, out = Path(src), Path(out)
    entradas_ap = ["-i", str(src)]
    whoosh_db = 0.0     # 17-11 P5b: sólo «enfoque» baja su whoosh de apertura (aperturas.json -> tipos.enfoque.whoosh_db)
    # 24-10 (§26) apertura WHIP: pre-paso ffmpeg (barrido borroso en los primeros 6 cuadros), el audio pasa SIN tocar;
    # la cadena de luces corre sobre ese intermedio sin zoom. Si falla, sigue sin apertura (no con otra).
    if apertura == "zoom_punch":
        # RECURSO PUNCH (v03): 1-2 golpes en los segundos pedidos, cada uno anclado a la CABEZA del cuadro del golpe. Un pase por golpe.
        res_ = json.loads((RAIZ_E / "scripts" / "comun" / "decisiones" / "aperturas.json").read_text(encoding="utf-8"))["zoom_punch"][KFN[0]]
        cur = src
        for i_, (t_, h_) in enumerate(PUNCH[0]):
            cad, inf = zoom_kf_chain(None, cur, cuts, ent=punch_ent(res_, t_, h_), t_cab=t_)
            if cad is None:
                print("punch", t_, "no se aplica:", inf); continue
            print("punch", t_, h_, inf)
            nxt = out.parent / f"_pu{i_}_{out.name}"
            r_ = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(cur), "-filter_complex", cad, "-map", "[v]", "-map", "0:a?", "-r", "30",
                                 *venc(CRF), "-pix_fmt", "yuv420p", "-c:a", "copy", str(nxt)], capture_output=True, text=True)
            if r_.returncode == 0 and nxt.exists():
                cur = nxt
            else:
                print("punch falló, sigo sin él:", (r_.stderr or "")[-200:])
        src, zoom = cur, 1.0
    if apertura in ("whip", "zoom_in_borroso", "zoom_kf", "enfoque"):
        inter = out.parent / ("_ap_" + out.name)
        if apertura == "enfoque":       # 17-11 P5b: focus-pull (enfoque_chain); sin sus datos sigue sin apertura, como whip
            base_ok = None
            if base_sin_texto:          # 17-11: texto nítido desde el cuadro 0 (sólo se desenfoca la base sin texto)
                ok_b, fr_b = base_coincide(src, base_sin_texto) if Path(base_sin_texto).exists() else (False, None)
                if ok_b:
                    base_ok = base_sin_texto
                    entradas_ap = ["-i", str(src), "-i", str(base_sin_texto)]
                    print(f"apertura enfoque: texto NÍTIDO (base sin texto {Path(base_sin_texto).name}, texto = {fr_b:.0%} del cuadro)")
                else:
                    print(f"⚠ apertura enfoque: la base sin texto no coincide con el render ({base_sin_texto}, "
                          f"máscara {fr_b if fr_b is None else f'{fr_b:.0%}'}) → se desenfoca TODO, texto incluido")
            try:
                cadena, whoosh_db = enfoque_chain(base_ok)
            except Exception as ex:
                print("apertura enfoque sin datos en aperturas.json, sigo sin apertura:", ex)
                cadena = "[0:v]null[v]"
        if apertura == "zoom_kf":
            cadena, info = zoom_kf_chain(KFN[0], src, cuts)
            if cadena is None:
                print("apertura", KFN[0], "no se aplica:", info)
                cadena = "null"
            else:
                print("apertura", KFN[0], info)
        r = subprocess.run(["ffmpeg", "-y", "-v", "error", *entradas_ap, "-filter_complex",
                            (cadena if apertura == "zoom_kf" and cadena != "null" else "[0:v]null[v]") if apertura == "zoom_kf" else
                            cadena if apertura == "enfoque" else
                            whip_chain() if apertura == "whip" else zoom_in_chain(),
                            "-map", "[v]", "-map", "0:a?", "-r", "30", *venc(CRF), "-pix_fmt", "yuv420p",
                            "-c:a", "copy", str(inter)], capture_output=True, text=True)
        if r.returncode == 0 and inter.exists():
            src, zoom = inter, 1.0
        else:
            print(f"apertura {apertura} falló, sigo sin apertura:", (r.stderr or "")[-200:])
            zoom = 1.0
    # APERTURA AGRESIVA (default del estudio desde 2026-08-07, pedido de Leandro: "en todos"):
    # zoom-out 2,85x -> 1x en 300 ms con blur radial keyframeado (medido de x10.mp4). No sale de
    # ffmpeg puro (promedia 14 escalas por frame) -> pre-paso con apertura_agresiva.py y la cadena
    # de luces corre sobre ese intermedio SIN el zoom viejo. El whoosh del frame 0 queda: suena
    # justo con el golpe del zoom. --apertura estandar recupera el zoom-out 1,20x/4f de siempre.
    if apertura == "agresiva":
        inter = out.parent / ("_ap_" + out.name)
        r = subprocess.run([sys.executable, str(AGRESIVA), str(src), str(inter)],
                           capture_output=True, text=True)
        if r.returncode == 0 and inter.exists():
            src, zoom = inter, 1.0
        else:
            print("apertura agresiva falló, sigo con la estándar:", (r.stderr or r.stdout)[-200:])
    D = vdur(src)
    # ⛔ `cuts[::every]` NUNCA da lista vacía: `[::999]` deja igual el PRIMER corte (2026-08-19).
    # El runbook documentaba `--every 999` como «sólo apertura, sin light-leaks» y en realidad
    # dejaba una luz suelta en el primer corte de toda pieza de a-roll puro. `--every 0` es la
    # forma de pedir NINGUNA — el Bell del remate del hook sigue entrando, que es lo que se
    # quería conservar.
    # --salvo: los cortes que YA llevan whip espejo quedan fuera de la luz. Los dos efectos juntos
    # en el mismo corte no suman: el whip esconde el corte en su propio pico y la luz encima le
    # tapa el mecanismo (mismo motivo por el que el whip va sin xfade). Tolerancia ±0,08 s porque
    # el tiempo del whip sale del timeline y el del corte también, pero redondeados distinto.
    # (07-10: la decisión de qué cortes llevan luz + la regla de 2 s viven en `plan_luces`, arriba)
    leaks, fuera, cuts_all = plan_luces(cuts, every, salvo, min_sep, saltos)

    # DOS variantes de luz, alternadas: la misma transición repetida 20 veces en un minuto cansa
    # al espectador. La B es la A espejada y con otro recorrido — mismo lenguaje cálido, otra
    # lectura. Alterna A/B/A/B, y cada una entra a distinta velocidad.
    leak_de = lambda k: LEAK if k % 2 == 0 else LEAK_B
    vel_de = lambda k: leak_speed if k % 2 == 0 else leak_speed * 1.18
    # V19d (editor de retoques): duración POR LUZ. `luz_ms` = {t_del_corte: ms} (flag `--luz-ms T=MS`). La luz más cercana (±0,06 s)
    # dura EXACTAMENTE esos ms (velocidad = 1,001 s del asset / ms, en A y en B) con su pico en el centro (= el corte). Sin
    # `luz_ms` nada de esto corre: mismas velocidades y mismo ts que antes (video idéntico).
    ms_de = {}
    for tt, mm in (luz_ms or {}).items():
        if not leaks:
            break
        k_ = min(range(len(leaks)), key=lambda i: abs(leaks[i] - float(tt)))
        if abs(leaks[k_] - float(tt)) <= 0.06:
            mc = min(LUZ_MS_MAX, max(LUZ_MS_MIN, float(mm)))
            ms_de[k_] = mc
            if mc != float(mm):
                print(f"   ⚠ luz en {leaks[k_]:.2f}: {float(mm):g} ms fuera de {LUZ_MS_MIN}-{LUZ_MS_MAX} → {mc:g} ms")
        else:
            print(f"   ⚠ --luz-ms {float(tt):g}: no hay luz ahí (se ignora)")
    if ms_de:
        _vel0 = vel_de
        vel_de = lambda k: (1.001 / (ms_de[k] / 1000.0)) if k in ms_de else _vel0(k)
    ins = ["-i", str(src)] + sum([["-i", str(leak_de(k))] for k in range(len(leaks))], [])

    fc, cur = f"[0:v]{zoom_chain(zoom, zoom_frames)},format=gbrp[base];", "[base]"
    for k, t in enumerate(leaks):
        ts = max(0.0, t - (0.5 * ms_de[k] / 1000.0 if k in ms_de else PEAK))
        fc += (f"[{k+1}:v]setpts=PTS/{vel_de(k)},scale=1080:1920,fps=30,format=gbrp,"
               f"tpad=start_duration={ts:.3f}:start_mode=add:"
               f"stop_duration=0.2:stop_mode=add:color=black[lk{k}];")
        fc += f"{cur}[lk{k}]blend=all_mode=screen:shortest=0:repeatlast=1[b{k}];"
        cur = f"[b{k}]"
    # ⛔ 11-10: `setsar=1` AL FINAL de la cadena cuando hay zoom estándar. Con `scale…eval=frame`+`crop`
    # h264_nvenc de ffmpeg 8.1 se cae (segfault 139 / 3221225477, mp4 de 48 bytes); con `setsar=1` como
    # ÚLTIMO filtro anda (antes del crop o antes del format NO sirve). SAR ya es 1:1: el video es idéntico.
    fin = ",setsar=1" if zoom > 1.0 else ""
    fc += f"{cur}format=yuv420p{fin}[v]"
    amap = ["-map", "0:a"]

    # El Bell marca el remate del HOOK, o sea el PRIMER corte de la pieza — no "el primero que
    # quedó". Si ese corte es justo el que lleva whip, no hay bell: el whip va mudo por diseño
    # y correrlo al corte siguiente lo pondría en un lugar que no es el remate.
    bell = audio and bool(cuts_all) and all(abs(cuts_all[0] - s) > 0.08 for s in fuera)

    # ⛔ SIN SONIDO EN LAS TRANSICIONES (Leandro, 2026-08-24: *«eliminar sonidos de transiciones,
    # sin contar apertura»*). Queda **sólo el whoosh del frame 0** — el de la apertura, que
    # acompaña el zoom-out y por eso tiene referente visual. Se van el whoosh de cada luz y el
    # Bell del remate del hook.
    # El motivo está medido en `/ritmo`: la luz YA es un estímulo ALTO, y sumarle un sonido en el
    # mismo instante no agrega, satura — en una pieza con un corte cada 1,8 s son 20 golpes de
    # audio que compiten con la voz sin decir nada. La apertura es distinta: es un solo golpe, en
    # el frame 0, y ahí el sonido es lo que hace leer el zoom como una entrada.
    if solo_apertura:
        bell = False

    # §26: --sin-whoosh = el frame 0 va SIN whoosh (apertura «sin»); las luces conservan el suyo
    if audio and sin_whoosh and solo_apertura and not bell:
        audio = False
    if audio:
        n_leaks = 0 if solo_apertura else len(leaks)
        # ⛔ APERTURA CON OTRO ASSET (`--apertura-sfx`, opt-in): reemplaza el Whoosh SÓLO en el
        # golpe de apertura — las luces (si las hay) siguen con el Whoosh de siempre. El delay se
        # corrige por el ATAQUE del asset nuevo, no por su muestra 0 (memoria
        # `sfx-se-alinea-por-el-ataque`): se apunta a que el ataque caiga en el MISMO instante
        # donde caía el del Whoosh (`WHOOSH_DELAY` + su propio onset), así que el swap no mueve
        # el golpe aunque el archivo tenga otra forma de ataque.
        open_sfx = Path(apertura_sfx) if apertura_sfx else WHOOSH
        open_delay = WHOOSH_DELAY
        if apertura_sfx:
            target = WHOOSH_DELAY + onset_s(WHOOSH)
            open_delay = max(0.0, target - onset_s(open_sfx))
            print(f"   apertura: {open_sfx.name} (ataque a {onset_s(open_sfx)*1000:.1f} ms del "
                  f"archivo) -> delay {open_delay*1000:.0f} ms, ataque efectivo en "
                  f"{(open_delay+onset_s(open_sfx))*1000:.0f} ms")
        if apertura_ataque is not None:
            # V19c (editor de retoques): el ATAQUE del sonido de apertura cae en `apertura_ataque` s (se mide sobre el propio
            # asset; ms enteros). Sin el flag, todo igual que antes.
            open_delay = max(0.0, float(apertura_ataque) - onset_s(open_sfx))
            print(f"   apertura: ataque pedido en {float(apertura_ataque)*1000:.0f} ms -> delay {int(open_delay*1000)} ms")
        whoosh_paths = ([] if sin_whoosh else [str(open_sfx)]) + [str(WHOOSH)] * n_leaks
        ins += sum([["-i", p] for p in whoosh_paths], []) + (["-i", str(BELL)] if bell else [])
        b0 = 1 + len(leaks)
        delays = ([] if sin_whoosh else [open_delay]) + ([] if solo_apertura else [t - 0.06 for t in leaks])
        ai = ""
        # el nivel de los SFX es RELATIVO a la voz: si el VO viene bajo, un whoosh a 0.75 se come
        # la pieza. Con la voz a -14 LUFS el default está bien; --sfx-vol lo baja si hace falta.
        for k, d in enumerate(delays):
            ms = int(max(0.0, d) * 1000)
            # 17-11 P5b: whoosh SUAVE de la apertura «enfoque» (sólo el del frame 0; las luces siguen a sfx_vol)
            vol = sfx_vol * 10 ** (whoosh_db / 20) if (k == 0 and whoosh_db and not sin_whoosh) else sfx_vol
            ai += f"[{b0+k}:a]adelay={ms}|{ms},volume={vol:.2f}[w{k}];"
        if bell:
            ms = int(max(0.0, cuts_all[0] - 0.06) * 1000)     # Bell 2 en el remate del hook
            ai += f"[{b0+len(delays)}:a]adelay={ms}|{ms},volume={sfx_vol*0.73:.2f}[bl];"
        ai += ("[0:a]" + "".join(f"[w{k}]" for k in range(len(delays)))
               + ("[bl]" if bell else "")
               + f"amix=inputs={len(delays)+1+int(bell)}:normalize=0:duration=first,"
               "alimiter=limit=0.95:level=false[a]")
        fc += ";" + ai
        amap = ["-map", "[a]"]

    cmd = (["ffmpeg", "-y", "-v", "error"] + ins +
           ["-filter_complex", fc, "-map", "[v]"] + amap +
           # 07-10: GOP de 1 s (`-g 30 -keyint_min 30`) → el parche por ventana (parche_ventana.py) empalma
           # en cuadros clave IDR cada ≤ 30 cuadros, sin re-exportar el entregable.
           ["-r", "30", *venc(CRF), "-g", "30", "-keyint_min", "30",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
            "-t", f"{D:.3f}", str(out)])
    r = subprocess.run(cmd)
    if r.returncode != 0 or not _mp4_sano(out, D):
        # ⛔ 11-10: respaldo — si NVENC se cae (o deja un mp4 roto) se repite UNA vez con libx264, sin
        # depender de EDICION_NO_NVENC. Si tampoco sale, rc≠0 con mensaje claro (nunca un mp4 roto en silencio).
        print(f"   ⚠ fx_pass: el encode falló (rc={r.returncode}) o dejó un mp4 roto; reintento con libx264")
        out.unlink(missing_ok=True)
        i, j = cmd.index("-c:v"), cmd.index("-g")
        cmd[i:j] = ["-c:v", "libx264", "-crf", str(int(CRF)), "-preset", "medium"]
        r = subprocess.run(cmd)
        if r.returncode != 0 or not _mp4_sano(out, D):
            out.unlink(missing_ok=True)
            print(f"⛔ fx_pass: ffmpeg falló (rc={r.returncode}) y {out.name} no quedó sano "
                  f"(ni con libx264). No se entrega un mp4 roto.")
            sys.exit(1)

    d2 = vdur(out)
    ok = "OK" if abs(d2 - D) < 0.2 else "  <<< TRUNCADO"
    print(f"{src.name}: {D:.2f}s -> {d2:.2f}s {ok} · luces en {[round(t,2) for t in leaks]}"
          + (f" · sin luz (whip) en {[round(t,2) for t in fuera]}" if fuera else "")
          + ("" if bell else " · sin bell"))
    if src.name.startswith("_ap_"):
        src.unlink(missing_ok=True)
    return d2


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out")
    ap.add_argument("--cuts", nargs="*", type=float, default=None)
    ap.add_argument("--cuts-from-timeline", default=None)
    ap.add_argument("--every", type=int, default=1,
                    help="1 luz cada N cortes (default 1 = en TODOS, el estándar desde 2026-08-23, "
                         "porque el build ya no pone xfade) · 0 = NINGUNA luz "
                         "(999 NO sirve: deja la del primer corte)")
    ap.add_argument("--salvo", nargs="*", type=float, default=None,
                    help="cortes que NO llevan luz ni whoosh: los que lleven whip espejo")
    ap.add_argument("--min-sep", type=float, default=MIN_SEP,
                    help=f"separación mínima entre dos luces (default {MIN_SEP}s, Leandro "
                         "2026-09-22); la segunda va seca. 0 = apagar la guarda")
    ap.add_argument("--saltos-luz", action="store_true",
                    help="20-10: con --every 0, igual pone la luz de la casa en cada `salto_plano` del timeline "
                         "(salto de plano dentro de la voz). Lo pasa editar.py sólo en piezas NUEVAS (scripts/comun/fx_default.py)")
    ap.add_argument("--no-audio", action="store_true", help="sin whoosh ni bell")
    ap.add_argument("--solo-apertura", action="store_true",
                    help="DEFAULT de la casa desde 2026-08-24: sólo el whoosh del frame 0, "
                         "sin sonido en las luces ni Bell en el hook")
    ap.add_argument("--sfx-vol", type=float, default=0.75,
                    help="nivel de whoosh/bell; 0.75 = estándar, bajarlo si tapan la voz")
    ap.add_argument("--crf", type=int, default=18, help="16 en piezas con zoom lento: el centelleo de bordes baja")
    ap.add_argument("--zoom", type=float, default=1.20, help="zoom-out de apertura (MimoPet: 1.5)")
    ap.add_argument("--zoom-frames", type=int, default=4, help="frames del zoom (MimoPet: 6 = 0.2s)")
    ap.add_argument("--punch-en", nargs="*", default=None, metavar="T:HOLD", help="apertura zoom_punch: golpes `T:HOLD` (segundo del golpe : segundos que sostiene), 1-2")
    ap.add_argument("--zoom-kf", default=None, help="apertura zoom_kf: nombre del tipo en aperturas.json -> zoom_kf (copia EXACTA de una referencia, centrada en la cabeza)")
    ap.add_argument("--apertura", choices=["agresiva", "estandar", "off", "whip", "zoom_in_borroso", "zoom_kf", "zoom_punch", "enfoque"], default="agresiva",
                    help="apertura: agresiva (default, 2,85x+blur) / estandar (zoom 1,20x) / off / enfoque (17-11 P5b: focus-pull 12 cuadros + whoosh suave; con --base-sin-texto el texto queda nítido)")
    ap.add_argument("--base-sin-texto", default=None,
                    help="17-11 (P5b): con --apertura enfoque, la base SIN subs/cartel (edit/av_nosubs.mp4): se desenfoca sólo "
                         "la base y el texto queda nítido desde el cuadro 0 (editar.py la pasa sola)")
    ap.add_argument("--zoom-in", type=float, default=ZIN[0], help="apertura zoom_in_borroso: zoom máximo (≈1,12-1,15)")
    ap.add_argument("--zoom-in-frames", type=int, default=ZIN[1], help="apertura zoom_in_borroso: cuadros de subida (y otros tantos de vuelta)")
    ap.add_argument("--sin-whoosh", action="store_true",
                    help="§26 (24-10): sin el whoosh del frame 0 (apertura «sin»); no toca el de las luces")
    ap.add_argument("--leak-speed", type=float, default=SPEED,
                    help=f"velocidad de la luz (default {SPEED}); más alto = luz más rápida/corta (2x = {SPEED*2})")
    ap.add_argument("--apertura-sfx", default=None,
                    help="reemplaza el Fast Whoosh SÓLO en la apertura por este asset (opt-in; "
                         "el default de la casa sigue siendo Whoosh). El ataque se mide sobre el "
                         "propio archivo (nunca se hardcodea) y se alinea al mismo instante donde "
                         "cae el del Whoosh, para que el swap no mueva el golpe")
    ap.add_argument("--apertura-ataque", type=float, default=None,
                    help="V19c: segundo donde cae el ATAQUE del sonido de apertura (default: el del Fast Whoosh, 0,087)")
    ap.add_argument("--luz-ms", nargs="*", default=None, metavar="T=MS",
                    help=f"V19d: duración en ms de UNA luz: `--luz-ms 15.067=250 35.433=700` (la luz del corte T dura MS; "
                         f"{LUZ_MS_MIN}-{LUZ_MS_MAX}; sin esto, todas a la velocidad de --leak-speed ≈ {round(LKD*1000)} ms)")
    a = ap.parse_args()
    luz_ms = {}
    for x in a.luz_ms or []:
        try:
            t_, m_ = x.split("=")
            luz_ms[float(t_)] = float(m_)
        except ValueError:
            sys.exit(f"--luz-ms: «{x}» no es T=MS (ej. 15.067=250)")
    cuts = a.cuts or (cuts_from_timeline(a.cuts_from_timeline) if a.cuts_from_timeline else None)
    # 20-10: la luz de un SALTO DE PLANO dentro de la voz sale aunque el fx diga `--every 0` (sólo con --cuts-from-timeline)
    saltos = saltos_from_timeline(a.cuts_from_timeline) if (a.saltos_luz and a.cuts_from_timeline and not a.cuts) else None
    if not cuts and a.every == 0:
        cuts = []          # sin cortes y sin luces: sólo la apertura (antes salía «Faltan los cortes»)
    elif not cuts:
        sys.exit("Faltan los cortes: --cuts 6.37 11.03 ... o --cuts-from-timeline edit/timeline.json")
    ZIN[0], ZIN[1] = a.zoom_in, a.zoom_in_frames
    KFN[0] = a.zoom_kf
    PUNCH[0] = [(float(x.split(":")[0]), float(x.split(":")[1])) for x in (a.punch_en or [])]
    if a.apertura == "zoom_punch" and not (a.zoom_kf and PUNCH[0]):
        sys.exit("--apertura zoom_punch pide --zoom-kf <recurso> y --punch-en T:HOLD [T:HOLD]")
    if a.apertura == "zoom_kf" and not a.zoom_kf:
        sys.exit("--apertura zoom_kf pide --zoom-kf <nombre>")
    if a.apertura == "off":
        a.zoom = 1.0
    fx(a.src, a.out, cuts, every=a.every, audio=not a.no_audio, zoom=a.zoom,
       zoom_frames=a.zoom_frames, sfx_vol=a.sfx_vol, CRF=a.crf, apertura=a.apertura,
       salvo=a.salvo, solo_apertura=a.solo_apertura, leak_speed=a.leak_speed,
       min_sep=a.min_sep, apertura_sfx=a.apertura_sfx, apertura_ataque=a.apertura_ataque, luz_ms=luz_ms or None, saltos=saltos, sin_whoosh=a.sin_whoosh,
       base_sin_texto=a.base_sin_texto)
