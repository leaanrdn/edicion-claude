"""split_aroll.py — b-roll en PANTALLA DIVIDIDA (a-roll arriba, b-roll abajo) o a PANTALLA COMPLETA, más PLACAS,
sobre el `av_nosubs.mp4` de un a-roll GENERADO (no founder). Nació en R68-ad1 (01-10), formato medido sobre la
referencia jj1: doctora ARRIBA, b-roll ABAJO, costura al 55 % (y=1056), subtítulo sobre la costura.
Generaliza `split_founder.py` (que arma una pista de b-roll continua y la pega entera) a: un plano por clip,
split o full, B&N, foto con push-in, y por TRAMOS (se renderiza cada tramo y se concatena: sin grafos gigantes).

    python scripts/componer/split_aroll.py <carpeta edit/> [--job]

Lee `<edit>/split.json`:
  costura_y : 1056 (y de la costura; franja de abajo = 1920 - costura_y)
  mv_costura: MarginV del subtítulo EN la costura (default 790 = la línea centrada sobre la costura)
  planos    : [{t0, t1, modo: "split"|"full", clip: ruta (absoluta o relativa a la pieza), in: s en el clip (0),
                bn: true → blanco y negro, delta: px que se SUBE la doctora (sólo split; medir con
                delta_split.py --costura 1056), push: true → push-in lento (fotos; evita freezedetect)}]
  placas    : [{t0, t1, png, y, alto, x}]  PNG RGBA centrado en X (o en `x` px, 03-10: para esquivar la cabeza de una
                persona del b-roll de abajo), encima de todo
  modo "insert" (03-10, R68-ad1, el INSERT-IMAGEN de jj1 3,87-5,4 s): {t0, t1, modo: "insert", clip: imagen o video,
                caja: [x0, y0, x1, y1] en FRACCIÓN del cuadro (jj1: [0.16, 0.51, 0.84, 0.82]), foco_y: 0-1 (qué franja
                vertical de la fuente queda al hacer `cover` en la caja; 0.5 = centro), apertura: s (0.2) en los que la
                imagen nace `apertura_escala` (1.10) veces más grande y desenfocada y se asienta en la caja (escala desde
                el centro de la caja; esquinas rectas, sin placa ni borde), zoom_aroll: 1.35 (la doctora detrás AMPLIADA),
                zoom_ancla: [x, y] en fracción = el punto que queda FIJO al ampliar (default [0.5, y0 de la caja]: todo lo
                que está arriba de la caja crece hacia ARRIBA → cabeza y cuello no bajan a la caja; anclar en y=0 los
                empuja ADENTRO de la caja), mv: MarginV del subtítulo en ese tramo (con --job; si falta, avisa)}.
                Deja además `_split_aroll/pNN_fondo.mp4` (el fondo ampliado SIN la imagen) para medir la capa con
                `capa_vs_persona.py _split_aroll/pNN.mp4 _split_aroll/pNN_fondo.mp4`.
  07-11 (RÉPLICAS «como la ref»): `espejo: true` (hflip, cualquier modo) · `mosaico: [4 clips TL, TR, BL, BR]` (sólo modo
                full; 2×2 pegado; `clip` = el 1.º; `espejo` = lista de 4; `mosaico_in`: 4 s) · `reuso_ref: "S05 P26 = P7"`
                (el reuso DECLARADO: sin él, el clip repetido se avisa). Contrato: ~/.claude/skills/edicion-aroll/broll_fx.py.
Tiempos = segundos de SALIDA en av_nosubs, a la grilla de 30 cuadros. Fuera de los planos, la doctora tal cual.
Escribe `av_nosubs.mp4` nuevo (el anterior queda en `av_nosubs_prebroll.mp4`; si el build lo rehízo después, se
toma el nuevo como base) y `split_modos.json`. Con `--job` parchea `job.json`: `mv_zonas` (sub sobre la costura en
los split) y `cortes_forzados` (cada cambio de modo abre cartel nuevo). Audio: el del build, sin tocar.
"""
import json, subprocess, sys, shutil
from pathlib import Path

EDIT = Path(sys.argv[1]).resolve(); PIEZA = EDIT.parent
S = json.load(open(EDIT / "split.json", encoding="utf-8"))
FPS, W, H = 30, 1080, 1920
CY = int(S.get("costura_y", 1056)); BH = H - CY
BASE = EDIT / "av_nosubs_prebroll.mp4"; AV = EDIT / "av_nosubs.mp4"
# ⭐ 07-10 MODO VENTANA (parche por ventana, scripts/componer/parche_ventana.py): `--ventana F0 F1 --salida v.mp4` renderiza
# SÓLO los cuadros [F0, F1) (índices de cuadro, NUNCA segundos) con los MISMOS planos/filtros/codificador que el render
# completo, a un video SIN audio, y sale: no toca `av_nosubs.mp4`, ni la base, ni `split_modos.json`, ni el job. F0/F1 tienen
# que caer en el borde de un plano (un plano partido cambiaría su `in` y sus tiempos): el parche los extiende solo.
def _opt(k, n=1):
    return sys.argv[sys.argv.index(k) + 1: sys.argv.index(k) + 1 + n] if k in sys.argv else None
_vw = _opt("--ventana", 2)
VENT = (int(_vw[0]), int(_vw[1])) if _vw else None
SALIDA_V = Path(_opt("--salida")[0]) if _opt("--salida") else None
if VENT and not SALIDA_V: sys.exit("--ventana pide --salida <video.mp4>")
TMP = EDIT / ("_split_aroll_ventana" if VENT else "_split_aroll"); TMP.mkdir(exist_ok=True)
if VENT:
    if not BASE.exists(): sys.exit(f"--ventana necesita {BASE.name} (la base sin b-roll)")
elif not BASE.exists() or AV.stat().st_mtime > BASE.stat().st_mtime + 1:
    shutil.copy2(AV, BASE)          # el build es más nuevo: esa es la base

# 07-10: costura en DEGRADÉ (Leandro: «SIEMPRE … DEGRADADO/MERGE»). Máscara del b-roll de abajo: alfa 0→255 en los
# primeros FUNDIDO px (centrados en la costura), opaca el resto. `"fundido": 0` en split.json = corte recto (sólo a pedido).
FUNDIDO = max(2, int(S.get("fundido", 130))) // 2 * 2
MASCARA = TMP / f"_mascara_costura_{FUNDIDO}.png"
if not MASCARA.exists():
    from PIL import Image
    _h = BH + FUNDIDO // 2
    _m = Image.new("L", (W, _h), 255)
    for _y in range(FUNDIDO):
        _m.paste(int(255 * (_y + 0.5) / FUNDIDO), (0, _y, W, _y + 1))
    _m.save(MASCARA)


def run(cmd):
    import time
    for _ in range(5):   # otros agentes comparten la RAM: «malloc failed» / paginación → reintentar (R68-ad1, 01-10)
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if not r.returncode or not any(s in r.stderr for s in ("malloc", "memory", "paginación")): break
        time.sleep(8)
    if r.returncode:
        sys.exit(f"ffmpeg falló (código {r.returncode}{', se CAYÓ sin mensaje' if not r.stderr.strip() else ''}):\n"
                 + " ".join(map(str, cmd))[:300] + "\n" + r.stderr[-1800:])


def dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def src(p):
    q = Path(p); return q if q.is_absolute() else (PIEZA / q)


def fr(t): return round(t * FPS)


# (11-10, V19b) `-fps_mode passthrough` en vez de `-r 30` (CFR): con un av_nosubs codificado en libx264 (EDICION_NO_NVENC=1, el
# reintento del chequeo mp4 sano) los paquetes traen duración 1001/30000 y el CFR DUPLICABA/TIRABA cuadros (1862 vs 1857). Todos los
# filtros de cada plano dejan los pts EXACTOS (`setpts=N/(30*TB)` / `fps=30`), así que passthrough da los mismos cuadros que antes.
ENC = ["-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-fps_mode", "passthrough", "-an"]
GRIS = ",format=gray,format=yuv420p"
# ⛔ 07-11 (Leandro: en las RÉPLICAS, donde la referencia reusa, espeja o arma un mosaico con un clip, la edición hace LO
# MISMO — excepción a «ningún clip repetido en el video» sólo en esos planos). Claves OPCIONALES del plano:
#   espejo: true      → hflip del clip (en todos los modos: full, split, clip_arriba, insert)
#   mosaico: [4 clips] → sólo modo full: 4 cuadrantes W/2×H/2 PEGADOS, orden TL, TR, BL, BR (la geometría medida en la ref
#                        S05 P125/P138: sin líneas ni márgenes). `clip` = el 1.er cuadrante; `espejo` pasa a ser una lista
#                        de 4 true/false; `mosaico_in` = 4 segundos (default: el `in` del plano para TL y 0 para el resto).
#   reuso_ref: "S05 P26 = P7" → la DECLARACIÓN: sin ella, el clip repetido se avisa como repetido.
# Validación, cover + xstack y conteo de cuadros: el MISMO helper que build.py (`edicion-aroll/broll_fx.py`). Un plano sin
# estas claves sale byte a byte igual que antes.
try:
    sys.path.insert(0, str(Path.home() / ".claude" / "skills" / "edicion-aroll"))
    import broll_fx as BFX
except Exception as _ex_bfx:
    BFX = None
_FXK = ("espejo", "mosaico", "mosaico_in", "reuso_ref")
_efx = []
for _k, _p in enumerate(S.get("planos", [])):
    if not any(c in _p for c in _FXK):
        continue
    if BFX is None:
        sys.exit(f"!! plano {_k} pide espejo/mosaico/reuso_ref y no pude importar edicion-aroll/broll_fx.py")
    _efx += BFX.validar_plano(_p, f"plano {_k} ({_p.get('t0')}-{_p.get('t1')} s)")
    if _p.get("mosaico") and _p.get("modo") != "full":
        _efx.append(f"plano {_k}: `mosaico` va sólo en modo full (es {_p.get('modo')!r})")
if _efx:
    print("!! split.json: espejo / mosaico / reuso_ref mal declarados (contrato en edicion-aroll/broll_fx.py):")
    for _x in _efx:
        print(f"   - {_x}")
    sys.exit(1)


def clip_vf(p, w, h, n, tag):
    """filtro que lleva el clip/foto del plano a w×h (cover), n cuadros, B&N si pide; devuelve (inputs, vf)"""
    f = src(p["clip"]); foto = f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")
    bn = GRIS if p.get("bn") else ""
    bn += ",hflip" if p.get("espejo") is True else ""   # 07-11: espejo «como la ref» (va al final: no cambia el cover)
    if foto:
        # push-in lento repartido en TODO el tramo (zoompan con d=1 sobre entrada en bucle: sin cuadros repetidos)
        vf = (f"scale={w*2}:{h*2}:force_original_aspect_ratio=increase,crop={w*2}:{h*2},"
              f"zoompan=z='1+0.10*on/{max(n,1)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={w}x{h}:fps={FPS},"
              f"trim=end_frame={n},setpts=PTS-STARTPTS{bn}")
        return ["-loop", "1", "-framerate", str(FPS), "-i", str(f)], vf
    d_src = dur(f) - p.get("in", 0); d_need = n / FPS
    fac = 1.0
    if d_src < d_need:
        fac = d_need / d_src
        print(f"  ⚠ {tag}: el clip dura {d_src:.2f}s y el plano pide {d_need:.2f}s → se estira {fac:.2f}×" + (" (SE NOTA)" if fac > 1.45 else ""))
    vf = (f"setpts={fac:.5f}*(PTS-STARTPTS),fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},"
          f"trim=end_frame={n},setpts=PTS-STARTPTS{bn},setsar=1")
    return ["-ss", f"{p.get('in', 0):.3f}", "-t", f"{d_need / fac + 0.2:.3f}", "-i", str(f)], vf


def insert_plano(p, a, b, n, k, o):
    """INSERT-IMAGEN: la doctora a pantalla completa (ampliada `zoom_aroll` desde `zoom_ancla`) + la imagen en `caja`,
    con apertura (nace más grande y desenfocada, se asienta en `apertura` s). Escribe o (con imagen) y o_fondo (sin)."""
    x0, y0, x1, y1 = p["caja"]
    bw, bh = round((x1 - x0) * W / 2) * 2, round((y1 - y0) * H / 2) * 2
    cx, cy = (x0 + x1) / 2 * W, (y0 + y1) / 2 * H
    z = float(p.get("zoom_aroll", 1.0)); ax, ay = p.get("zoom_ancla", [0.5, y0])
    zw, zh = round(W * z / 2) * 2, round(H * z / 2) * 2
    ox, oy = min(round(ax * W * (z - 1)), zw - W), min(round(ay * H * (z - 1)), zh - H)
    fondo = (f"[0:v]trim=start_frame={a}:end_frame={b},setpts=N/({FPS}*TB),scale={zw}:{zh},"
             f"crop={W}:{H}:{ox}:{oy},setsar=1")
    f = src(p["clip"]); foto = f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")
    fy = float(p.get("foco_y", 0.5)); bn = GRIS if p.get("bn") else ""
    cover = f"scale={bw}:{bh}:force_original_aspect_ratio=increase,crop={bw}:{bh}:(iw-{bw})/2:(ih-{bh})*{fy}"
    if foto:
        inp = ["-loop", "1", "-framerate", str(FPS), "-i", str(f)]
        img = f"[1:v]fps={FPS},{cover},setpts=PTS-STARTPTS{bn},setsar=1"
    else:
        inp = ["-ss", f"{p.get('in', 0):.3f}", "-t", f"{n / FPS + 0.2:.3f}", "-i", str(f)]
        img = f"[1:v]setpts=PTS-STARTPTS,fps={FPS},{cover}{bn},setsar=1"
    if p.get("espejo") is True:   # 07-11: espejo «como la ref» también en el insert
        img += ",hflip"
    ap_n = max(1, round(float(p.get("apertura", 0.2)) * FPS)); e = float(p.get("apertura_escala", 1.10)) - 1
    s = f"(1+{e:.4f}*max(0,1-n/{ap_n}))"
    # ⚠ el desenfoque va ANTES de la escala animada: `gblur` DESPUÉS de un `scale … eval=frame` (tamaño que cambia
    # cuadro a cuadro) hace caer a ffmpeg 8.1 con código 139 y SIN mensaje (03-10)
    if float(p.get("apertura", 0.2)) <= 0:
        # (11-10, editor de retoques V9c) `"apertura": 0` = el insert entra DE GOLPE, ya asentado (sin desenfoque ni escala animada)
        img += f",format=yuv420p,scale={bw}:{bh}"
    else:
        img += (f",format=yuv420p,gblur=sigma=6:enable='lt(n,{max(1, ap_n // 2)})',gblur=sigma=3:enable='lt(n,{ap_n})'"
                f",scale=w='2*trunc({bw}*{s}/2)':h='2*trunc({bh}*{s}/2)':eval=frame")
    fc = (f"{fondo}[f];{img}[i];[f][i]overlay=x='{cx:.1f}-w/2':y='{cy:.1f}-h/2':eval=frame:shortest=0,"
          f"format=yuv420p[v]")
    run(["ffmpeg", "-v", "error", "-y", "-i", str(BASE), *inp, "-filter_complex", fc, "-map", "[v]",
         "-frames:v", str(n), *ENC, str(o)])
    run(["ffmpeg", "-v", "error", "-y", "-i", str(BASE), "-filter_complex", f"{fondo},format=yuv420p[v]",
         "-map", "[v]", "-frames:v", str(n), *ENC, str(o.with_name(o.stem + "_fondo.mp4"))])
    print(f"  insert {k}: caja x {x0*W:.0f}-{x1*W:.0f} y {y0*H:.0f}-{y1*H:.0f} ({bw}×{bh}) · apertura {ap_n} cuadros "
          f"×{1+e:.2f} · doctora ×{z:.2f} ancla ({ax*W:.0f},{ay*H:.0f}): y' = {ay*H:.0f} + (y−{ay*H:.0f})·{z:.2f}")
    return [round(x0 * W), round(y0 * H), round(x1 * W), round(y1 * H)]


def _delta_abajo(p, a, b, cy, f2):
    """delta (px que se BAJA la persona) para `orden: clip_arriba`: mide la caja cabeza+cuello (`_cabeza_cuello.json`) en [a,b) cuadros."""
    cc_p = EDIT / "_cabeza_cuello.json"
    previo = {}
    if cc_p.exists():
        try: previo = json.load(open(cc_p, encoding="utf-8"))
        except Exception: previo = {}
    if "cajas" not in previo:
        # 26-10: se mide sola (la misma medición de `ugc_dinamico.cabezas`), sobre la BASE sin b-roll, no sobre el compuesto.
        # 28-10 (H66 cuerpo ad1, 02:29): `espacio_insert.py` escribe el MISMO archivo con OTRO esquema ({"tramos": …}, sin
        # «cajas») → acá `cc["cajas"]` = KeyError, split_aroll se caía, recomponer_verdes en rojo y la etapa av midió un
        # av_nosubs SIN el split compuesto (76 «A-ROLL ASOMA» que se atribuyeron al zoom). Sin «cajas» = se mide igual y se
        # FUSIONA (las «tramos» de espacio_insert se conservan).
        import os, tempfile
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "presets"))
        import ugc_dinamico as UD
        with tempfile.TemporaryDirectory(dir=str(EDIT)) as td:
            td = Path(td)
            try: os.link(BASE, td / "av_nosubs.mp4")
            except OSError: shutil.copy2(BASE, td / "av_nosubs.mp4")
            UD.cabezas(td, True)
            nuevo = json.load(open(td / "_cabeza_cuello.json", encoding="utf-8"))
        for k, v in previo.items():
            nuevo.setdefault(k, v)
        cc_p.write_text(json.dumps(nuevo, ensure_ascii=False), encoding="utf-8")
        print(f"  _cabeza_cuello.json {'sin «cajas» (esquema de espacio_insert)' if previo else 'no existía'}: "
              f"medido solo sobre la base sin b-roll")
    cc = json.load(open(cc_p, encoding="utf-8")); paso = cc.get("paso_s", 0.5)
    cajas = []
    for i, lst in enumerate(cc["cajas"]):
        if a / FPS - 1e-6 <= i * paso < b / FPS and lst:
            cajas.append(max(lst, key=lambda q: (q[2] - q[0]) * (q[3] - q[1])))
    if not cajas: sys.exit("!! delta auto: _cabeza_cuello.json no tiene cajas en el plano (dar `delta` numérico)")
    y0, y1 = min(c[1] for c in cajas), max(c[3] for c in cajas)
    top, h = cy + f2, H - (cy + f2)                  # zona opaca de la persona
    dl = round(top + (h - (y1 - y0)) / 2 - y0) if (y1 - y0) <= h else round(top + 8 - y0)
    print(f"  delta auto: cabeza+cuello y {y0}-{y1} en {len(cajas)} cajas → baja {dl} px (zona opaca {top}-{H})")
    return dl


# ⭐ 03-11 (F2 «controles bien de entrada»): el que COMPONE ancla cada borde ANTES de renderizar — cuadro exacto, cubre el corte
# del a-roll (fin de toma o recorte), borde compartido con el b-roll vecino (también compose.json), sin a-roll < 0,3 s en cabeza/cola,
# `in` + duración dentro del clip — y deja split.json IGUAL a lo renderizado (bordes_broll / micro_plano / huecos miden lo mismo).
# Regla: scripts/comun/anclar_broll.py. En modo ventana NO (el parche re-renderiza los planos tal cual están).
if not VENT:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
    import anclar_broll as AB
    _notas = AB.anclar_split(EDIT, S["planos"], fin=dur(BASE))
    if _notas:
        shutil.copy2(EDIT / "split.json", EDIT / "split.json.bak-anclar")
        json.dump(S, open(EDIT / "split.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        for _n in _notas:
            print(f"  ancla {_n}")
        print(f"  → split.json anclado ({len(_notas)} cambio(s); el anterior en split.json.bak-anclar)")
planos = sorted(S["planos"], key=lambda p: p["t0"])
total = fr(dur(BASE))
segs, modos, cur = [], [], 0


def aroll(a, b, o):
    run(["ffmpeg", "-v", "error", "-y", "-i", str(BASE), "-vf",
         f"trim=start_frame={a}:end_frame={b},setpts=N/({FPS}*TB),setsar=1", *ENC, str(o)])


if VENT:
    cur, total = VENT[0], min(VENT[1], total)
    for _k, _p in enumerate(planos):   # un plano partido por la ventana cambiaría su `in` y sus tiempos → rojo, no se adivina
        _a, _b = fr(_p["t0"]), fr(_p["t1"])
        if _a < VENT[0] < _b or _a < VENT[1] < _b:
            sys.exit(f"!! la ventana {VENT} parte el plano {_k} ({_a}-{_b}): extenderla a los bordes del plano")
for k, p in enumerate(planos):
    a, b = fr(p["t0"]), fr(p["t1"]); n = b - a
    if VENT and (b <= VENT[0] or a >= VENT[1]): continue
    if not VENT and b > total:
        # 28-10 (H66-SUPL ad2, pizarra con t1 7,53 y voz hasta 7,067): un plano que pasa el FIN del a-roll daba más cuadros que la
        # base y la unión salía ROJO («226 cuadros, deben ser 212»). Se recorta al fin (el resto no existe) y se avisa.
        if a >= total:
            print(f"  ⚠ plano {k} ({p['t0']}-{p['t1']} s) empieza en/después del fin del a-roll ({total / FPS:.3f} s): SALTEADO "
                  f"— sacarlo de split.json")
            continue
        print(f"  ⚠ plano {k}: t1 {p['t1']} s pasa el fin del a-roll ({total / FPS:.3f} s) → RECORTADO a {total / FPS:.3f} s "
              f"(corregir `t1` en split.json)")
        b = total; n = b - a
    if a < cur: sys.exit(f"plano {k} se pisa con el anterior ({p['t0']} < {cur / FPS})")
    if n < 0.8 * FPS - 1: print(f"  ⚠ plano {k} dura {n / FPS:.2f}s (< 0,8 s)")
    if n > 3 * FPS + 1 and not p.get("push"): print(f"  ⚠ plano {k} dura {n / FPS:.2f}s (> 3 s)")
    if a > cur:
        o = TMP / f"a{k:02d}.mp4"; aroll(cur, a, o); segs.append(o)
    o = TMP / f"p{k:02d}.mp4"; segs.append(o)
    caja_px = None
    if p["modo"] == "insert":
        caja_px = insert_plano(p, a, b, n, k, o)
    elif p["modo"] == "full" and p.get("mosaico"):
        # 07-11: MOSAICO 2×2 «como la ref» — cada cuadrante es un plano full en chico (el MISMO clip_vf: cover, estirado si el
        # clip no alcanza, foto con push-in, B&N del plano), su hflip SÓLO de la lista `espejo`, y xstack pegado (broll_fx.py).
        _mi = p.get("mosaico_in") or [None] * 4
        _inp, _cad = [], []
        for _q, _cq in enumerate(p["mosaico"]):
            _in = _mi[_q] if _mi[_q] is not None else (p.get("in", 0) if _q == 0 else 0)
            _i, _v = clip_vf({"clip": _cq, "in": _in, "bn": p.get("bn")}, W // 2, H // 2, n,
                             f"plano {k} cuadrante {BFX.CUADRANTES[_q]}")
            _inp += _i; _cad.append(_v)
        run(["ffmpeg", "-v", "error", "-y", *_inp, "-filter_complex",
             BFX.unir_mosaico(_cad, BFX.espejos_mosaico(p), "format=yuv420p"), "-map", "[v]",
             "-frames:v", str(n), *ENC, str(o)])
        print(f"  plano {k}: MOSAICO 2×2 " + " · ".join(f"{c} {Path(q).name[:28]}{' (espejo)' if e else ''}" for c, q, e in
                                               zip(BFX.CUADRANTES, p["mosaico"], BFX.espejos_mosaico(p))))
    elif p["modo"] == "full":
        inp, vf = clip_vf(p, W, H, n, f"plano {k}")
        run(["ffmpeg", "-v", "error", "-y", *inp, "-vf", vf, "-frames:v", str(n), *ENC, str(o)])
    elif p.get("orden") == "clip_arriba":
        # ⭐ 17-10 (Leandro, H35 ad5/ad7 hook): split INVERTIDO — el CLIP arriba, la PERSONA abajo (opción nueva, apagada por default).
        # Campos del plano: `franja_y` (px de la fuente ya escalada a 1080×1920 donde arranca la franja visible del clip; default centrada),
        # `delta` (px que se BAJA la persona; número, o "auto" = lo mide de `_cabeza_cuello.json`: cabeza centrada en la zona opaca de
        # abajo, o pegada arriba si la caja no entra). Costura = `costura_y` (el clip se extiende F/2 bajo ella; la persona sube F/2 con
        # alfa 0→255). Mismo degradé que el split normal.
        F2 = FUNDIDO // 2
        zona_h = H - (CY - F2)                                   # alto de la capa de la persona (= BH + F2)
        dl = _delta_abajo(p, a, b, CY, F2) if str(p.get("delta", "auto")) == "auto" else int(p["delta"])
        if CY - F2 - dl < 0: sys.exit(f"!! plano {k}: delta {dl} deja el hueco sin cuadro (máx {CY - F2}); bajar `costura_y` o el delta")
        d_src = dur(src(p["clip"])) - p.get("in", 0)
        if d_src < n / FPS - 0.05: print(f"  ⚠ plano {k}: el clip dura {d_src:.2f}s y el plano pide {n / FPS:.2f}s → se estira")
        fy = int(p.get("franja_y", max(0, (H - (CY + F2)) // 2)))
        fac = max(1.0, (n / FPS) / max(d_src, 0.1))
        inp = ["-ss", f"{p.get('in', 0):.3f}", "-t", f"{n / FPS / fac + 0.2:.3f}", "-i", str(src(p["clip"]))]
        cl = (f"setpts={fac:.5f}*(PTS-STARTPTS),fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
              f"crop={W}:{CY + F2}:0:{fy},trim=end_frame={n},setpts=PTS-STARTPTS,setsar=1"
              + (GRIS if p.get("bn") else "") + (",hflip" if p.get("espejo") is True else "")   # 07-11: espejo «como la ref»
              + f",pad={W}:{H}:0:0")
        fc = (f"[1:v]{cl}[c];"
              f"[0:v]trim=start_frame={a}:end_frame={b},setpts=N/({FPS}*TB),crop={W}:{zona_h}:0:{CY - F2 - dl},setsar=1,format=rgba[t];"
              f"[2:v]format=gray,scale={W}:{zona_h}[m];[t][m]alphamerge[tm];"
              f"[c][tm]overlay=0:{CY - F2}:shortest=1,format=yuv420p[v]")
        run(["ffmpeg", "-v", "error", "-y", "-i", str(BASE), *inp, "-loop", "1", "-i", str(MASCARA),
             "-filter_complex", fc, "-map", "[v]", "-frames:v", str(n), *ENC, str(o)])
        print(f"  plano {k}: CLIP ARRIBA · persona abajo (delta {dl}, franja_y {fy}, costura {CY})")
    else:
        dl = int(p.get("delta", 0))
        # 07-10 (Leandro, en mayúsculas: «LAS PANTALLAS DIVIDIDAS SIEMPRE CON EL CORTE ENTRE AMBOS ENCUADRES QUE SEA
        # DEGRADADO/MERGE»): antes `vstack` = corte recto. Ahora el b-roll de abajo entra con un DEGRADÉ de `fundido` px
        # (default 130, la receta medida de `split_founder.py` / memoria split-cuerpo-merge) centrado en la costura:
        # el a-roll se extiende F/2 por debajo de la costura y el b-roll F/2 por encima, con alfa 0→255 en esa franja.
        F2 = FUNDIDO // 2
        top_h = min(CY + F2, H - dl)
        inp, vf = clip_vf(p, W, BH + F2, n, f"plano {k}")
        fc = (f"[0:v]trim=start_frame={a}:end_frame={b},setpts=N/({FPS}*TB),crop={W}:{top_h}:0:{dl},"
              f"pad={W}:{H}:0:0,setsar=1[t];"
              f"[1:v]{vf},format=rgba[b];[2:v]format=gray,scale={W}:{BH + F2}[m];[b][m]alphamerge[bm];"
              f"[t][bm]overlay=0:{CY - F2}:shortest=1,format=yuv420p[v]")
        run(["ffmpeg", "-v", "error", "-y", "-i", str(BASE), *inp, "-loop", "1", "-i", str(MASCARA),
             "-filter_complex", fc, "-map", "[v]", "-frames:v", str(n), *ENC, str(o)])
    if BFX is not None and BFX.tiene_fx(p) and BFX.contar_cuadros(o) != n:
        # 07-11: un plano espejado o en mosaico tiene que dar EXACTO sus cuadros (si no, la unión corre todo lo de después)
        sys.exit(f"!! plano {k} ({'mosaico' if p.get('mosaico') else 'espejo'}): dio {BFX.contar_cuadros(o)} cuadros y "
                 f"deben ser {n} — no sigue")
    m = {"t0": a / FPS, "t1": b / FPS, "modo": p["modo"], "clip": Path(p["clip"]).name, "bn": bool(p.get("bn"))}
    if caja_px: m.update(caja=caja_px, mv=p.get("mv"))
    # 07-11: lo que pidió la ref queda registrado (los gates y el editor lo ven sin abrir split.json)
    if p.get("espejo") is not None: m["espejo"] = p["espejo"]
    if p.get("mosaico"): m["mosaico"] = [Path(q).name for q in p["mosaico"]]
    if p.get("reuso_ref"): m["reuso_ref"] = p["reuso_ref"]
    modos.append(m)
    cur = b
if cur < total:
    o = TMP / "z.mp4"; aroll(cur, total, o); segs.append(o)

lst = TMP / "lista.txt"; lst.write_text("".join(f"file '{q.as_posix()}'\n" for q in segs), encoding="utf-8")
VID = TMP / "video.mp4"
# ⛔ 07-10 (R4-MADRE ad3): con `-c copy` el concat PERDÍA el último cuadro del último plano (bordes desfasados de 1
# cuadro; Leandro: «no debe de ninguna manera pasar… desfase de corte/recorte»). Se re-codifica la unión y se EXIGE el
# número exacto de cuadros: si no da, sale rojo (nunca se entrega un split corrido).
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), *ENC, str(VID)])
_esperado = total - (VENT[0] if VENT else 0)
_n = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                         "stream=nb_read_packets", "-of", "csv=p=0", str(VID)], capture_output=True, text=True).stdout.strip().rstrip(",") or 0)
if _n != _esperado:
    sys.exit(f"!! ROJO split_aroll: la unión dio {_n} cuadros y deben ser {_esperado} (corrimiento de cuadros) — no sigue")

# placas: PNG centrado en X, encima de todo
vin = VID
_off = VENT[0] if VENT else 0   # en modo ventana el cuadro n del video es el cuadro n + F0 de la pieza
for k, q in enumerate(S.get("placas", [])):
    a, b = fr(q["t0"]), fr(q["t1"]); alto = int(q.get("alto", 120)); o = TMP / f"pl{k}.mp4"
    if VENT and (b <= VENT[0] or a >= VENT[1]): continue
    if VENT and (a < VENT[0] or b > VENT[1]): sys.exit(f"!! la ventana {VENT} parte la placa {k} ({a}-{b}): extenderla")
    run(["ffmpeg", "-v", "error", "-y", "-i", str(vin), "-i", str(src(q["png"])), "-filter_complex",
         f"[1:v]scale=-1:{alto}[p];[0:v][p]overlay={q.get('x', '(W-w)/2')}:{int(q['y'])}:enable='between(n,{a - _off},{b - 1 - _off})',format=yuv420p[v]",
         "-map", "[v]", *ENC, str(o)])
    vin = o
    modos.append({"t0": a / FPS, "t1": b / FPS, "modo": "placa", "clip": Path(q["png"]).name})

if VENT:   # ⭐ modo ventana: el video (sin audio) a donde pidió el parche y NADA más (ni av_nosubs, ni base, ni json, ni job)
    SALIDA_V.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(vin, SALIDA_V)
    print(f"VENTANA OK -> {SALIDA_V} · cuadros {VENT[0]}-{VENT[1]} ({VENT[1] - VENT[0]}) · {sum(1 for m in modos if m['modo'] != 'placa')} planos")
    sys.exit(0)

OUT = TMP / "av_nuevo.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(vin), "-i", str(BASE), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
     "-c:a", "copy", str(OUT)])   # SIN -shortest: con él se comió 3 cuadros (68,300 vs 68,399) y aire_bloques dio ROJO
shutil.copy2(OUT, AV)
# ⛔ 03-10 (R68-ad1): la base tiene que quedar MÁS NUEVA que el av_nosubs compuesto. Si no, la corrida siguiente veía
# «AV más nuevo que BASE» → creía que el build lo había rehecho → copiaba el COMPUESTO como base, y los b-rolls de la
# corrida anterior quedaban quemados debajo de los nuevos (planos «persona sola» con splits viejos; el gate
# edicion_vs_referencia lo vio, los diffs contra la base no, porque la base estaba contaminada).
import os as _os
_os.utime(BASE, None)
json.dump(modos, open(EDIT / "split_modos.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
if BFX is not None:
    # 07-11: el mismo control que build.py — un clip repetido en el video SIN `reuso_ref` se avisa; con la declaración
    # pasa y se lista («como la ref»). Un mosaico es un uso de cada archivo distinto que tiene.
    _decl, _sin = BFX.reporte_reuso([(p.get("mosaico") or [p["clip"]], p.get("reuso_ref"),
                                      f"plano {k} {p['t0']:.2f}-{p['t1']:.2f}s {p['modo']}")
                                     for k, p in enumerate(planos) if p.get("modo") in ("full", "split", "insert")])
    for _d in _decl:
        print(f"   reuso como la ref: {_d}")
    if _sin:
        print(f"!! mismo clip repetido en el video SIN `reuso_ref` ({len(_sin)}): "
              + " · ".join(f"{a} ({', '.join(e)})" for a, e in _sin.items()))
print(f"OK -> {AV} · {len(planos)} planos ({sum(1 for p in planos if p['modo'] == 'split')} split) · "
      f"{len(S.get('placas', []))} placas · {dur(AV):.3f}s (base {dur(BASE):.3f}s)")

if "--job" in sys.argv:
    jp = EDIT / "job.json"; J = json.load(open(jp, encoding="utf-8"))
    mvc = int(S.get("mv_costura", 790))
    # (11-10, V19b) la zona se corre MEDIO cuadro antes: `subs.py` elige la zona con `a <= t < b` sobre el INICIO de la palabra,
    # que cae a 1-3 ms ANTES del cuadro del corte (35,430 vs 35,433) → el sub del a-roll que sigue al split heredaba
    # la zona (sub sobre la costura/cara; `texto_vs_cara_final` ROJO). Corrida -1/60 s, el borde de salida queda del lado de afuera.
    _MC = 1 / 60
    _viejas = J.get("mv_zonas", [])
    J["mv_zonas"] = [[round(m["t0"] - _MC, 4), round(m["t1"] - _MC, 4), mvc] for m in modos if m["modo"] == "split"]
    if any(p.get("orden") == "clip_arriba" for p in planos):   # 17-10: se CONSERVAN las zonas de fuera de los split (antes se tiraban)
        _ven = sorted((m["t0"] - _MC, m["t1"] - _MC) for m in modos if m["modo"] == "split")
        for z0, z1, zv in _viejas:
            for v0, v1 in _ven:
                if z0 < v1 and z1 > v0:
                    if z0 < v0: J["mv_zonas"].append([z0, round(v0, 4), zv])
                    z0 = max(z0, v1)
            if z1 > z0 + 0.01: J["mv_zonas"].append([round(z0, 4), z1, zv])
    for m in modos:
        if m["modo"] == "insert":
            if m.get("mv") is None:
                print(f"  ⚠ insert {m['t0']:.2f}-{m['t1']:.2f}s sin \"mv\": el sub queda en el mv del job — medir que no pise la caja {m['caja']}")
            else:
                J["mv_zonas"].append([round(m["t0"] - _MC, 4), round(m["t1"] - _MC, 4), int(m["mv"])])
    J["mv_zonas"].sort()
    J["cortes_forzados"] = sorted({round(x, 3) for m in modos if m["modo"] in ("split", "full", "insert")
                                   for x in (m["t0"], m["t1"]) if 0.2 < x < total / FPS - 0.2})
    json.dump(J, open(jp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"job.json: mv_zonas {len(J['mv_zonas'])} · cortes_forzados {len(J['cortes_forzados'])}")
