# -*- coding: utf-8 -*-
"""parche_ventana.py — CORRECCIÓN POR VENTANA: re-renderiza SÓLO lo corregido y empalma sin tocar el resto (Leandro 07-10).

    python scripts/componer/parche_ventana.py <proy> adN --desde T0 --hasta T1 [--capas texto|video|todo]
        [--salida DIR]            carpeta de trabajo/resultado (default: <proy>/adN/edit/_parche). SIN --aplicar nada del
                                  proyecto se pisa: el resultado queda en DIR/final_parchado.mp4 (+ av_nosubs_parchado.mp4)
        [--aplicar]               tras los gates VERDES: respalda y reemplaza FINAL CLAUDE/<proy>-adN.mp4 y edit/av_nosubs.mp4
        [--job-merge f.json] [--split-json f.json] [--edicion-merge f.json]
                                  el CAMBIO a probar/aplicar (se funde en la COPIA de trabajo; con --aplicar se escribe al
                                  proyecto): job.json (p. ej. {"fix": {...}}), split.json (b-rolls) o la pieza en _edicion.json
        [--habla]                 NO SOPORTADO (cambia lo que se dice): sale con error → ruta completa
        [--prueba-negativa corrimiento|musica]   rompe A PROPÓSITO el resultado y exige que los gates den ROJO

Todo trabaja por ÍNDICE DE CUADRO ENTERO (fps 30): T0/T1 se pasan a cuadros UNA vez (round(t·30)) y de ahí en más nada vuelve a
segundos: `trim=start_frame/end_frame`, `setpts=(N+F0)/(30·TB)` (los subtítulos ASS ven el mismo instante que en el render
completo), planos de `split_aroll.py --ventana F0 F1`, capa Remotion `--frames`, luces del fx por la MISMA lista (`fx_pass.plan_luces`).

Cómo (ventana → ventana segura): se extiende, en bucle hasta que no cambie, al corte/recorte del a-roll más cercano por fuera
(`comun/cortes_aroll.py`), al fin del renglón de subtítulo que cruce, a la luz del fx que caiga a ±0,3 s, a los bordes de
los planos de b-roll / zoom / pantalla verde que la crucen y a un cuadro clave IDR del entregable (`comun/video_au.py`).
Capas (misma cadena que `editar.py`, sin los pasos que no hacen falta):
  video  → `split_aroll.py --ventana` renderiza SÓLO esos cuadros del av_nosubs (planos con el MISMO filtro/codificador) y se empalma al
           av_nosubs por AU (stream copy fuera de la ventana)
  texto  → capa Remotion con alfa SÓLO de esos cuadros (`render_ugc.py --solo-capa --desde-s --hasta-s`) + renglones ASS «resto»
  fx     → luces del fx_pass (lista global → misma variante A/B) · codificación IGUAL a la del entregable (libx264, crf, preset,
           pix_fmt, fps leídos del propio archivo)
  audio  → SIEMPRE se re-mezcla ENTERO desde el av_nosubs (voz+música) + whoosh de apertura (misma cadena que fx_pass); nunca empalmado
  empalme→ AUs del entregable anterior fuera de la ventana COPIADAS tal cual (`video_au.empalmar`)
Gates NO declarables: `scripts/verificar/parche_integridad.py` (cuadros idénticos fuera de la ventana, solape sin corrimiento, sin
duplicados, música constante ±1 ms, voz en sincronía, bordes_broll). Rojo = no se aplica.

⭐ 01-11 (Leandro, H66-R4 ad2: «necesitás rehacer todo el video para corregir ese simple error del cartel y sub» · «van +28 min cada
corrección»): un cambio SÓLO de la capa de texto (orden sub/cartel, posición, color del cartel) va por ventana (`--capas texto`):
  · ORDEN DE CAPAS (01-11 15:1x: el sub ENCIMA del cartel es el DEFAULT; decide `sub_encima_cartel.decidir`): la ventana CONSERVA
    el orden con que se ENTREGÓ la pieza (marca `edit/_sub_encima_marca.json` → nuevo; `final_txt.mp4` sin marca → viejo) y lo
    dice; `"sub_encima_cartel": true|false` explícito lo cambia. Orden nuevo = misma inversión que `editar.py`: base SIN subs
    [F0,F1) (sin pérdida) → carteles → master.ass ENCIMA (`setpts=(N+F0)`, `venc(job.crf)` = `sub_encima_cartel.quemar`) →
    apertura → fx.
  · cartel SIN `--tapar-cabeza` (mide el pelo/mentón en `av_nosubs_prebroll.mp4`): la ventana va con TIEMPOS ABSOLUTOS (relleno
    negro de F0 cuadros sin pérdida + el a-roll, master.ass, timeline.json y sidecars del proyecto junto al clip) → mide lo MISMO
    que el render completo; al final se quitan los F0 cuadros (sin pérdida). También arregla `--clave R:segundo` (absoluto).
  · APERTURA POR PIEZA (§26: `apertura` / `arranque_formato`) se suma al fx como en `editar.py`. whip: F0 = 0 → el MISMO
    `whip_chain()` sobre la ventana; F0 ≥ 6 → la pasada `venc(crf)` del pre-paso (misma cantidad de generaciones).
    enfoque (17-11, XC fix 6): F0 ≥ sus cuadros (aperturas.json, 12) → igual que whip, sólo la pasada `venc(crf)` del pre-paso;
    F0 < 12 → NO SOPORTADO (el pre-paso desenfoca la base SIN texto y pega el texto nítido con su máscara). `ventana_apertura()`.
  · FOUNDER (`edit/spine_fv4.wav`): con `--aplicar`, `final_sinmusica.py` se rehace solo; el completo, `hook_mas_cuerpo.py`.

NO SOPORTADO (sale con error, «usar la ruta completa»): ventana que toca los primeros 0,4 s (apertura agresiva) · rótulos en la
ventana · apertura zoom (estándar / zoom_kf / zoom_in_borroso) · zoom / pantalla verde / insert de compose.json con la capa video ·
presets con sfx · fx con sonido en las luces · cambio del HABLA (`--habla`: mapeo de todos los json de tiempos, sin hacer) ·
`"sub_encima_cartel": true` con subtítulo de Remotion (sin la clave: orden viejo, se dice) · pieza sin `final` previo.
"""
import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
DL = EDIC.parent
SKILL = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll")
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
sys.path.insert(0, str(SKILL / "scripts"))


# (08-10) `python` de Git Bash = venv de video-use SIN cv2 NI av (render_ugc/split_aroll importan cv2, video_au importa av):
# si falta alguno, el script entero se relanza con el primer intérprete que los tenga (comun/interprete.py)
import interprete  # noqa: E402
interprete.asegurar("av", "cv2", motor=True)   # el MISMO Python que editar.py: en .venv-voz rembg muere sin cuDNN (ad6 08-10)
PY_CV2 = sys.executable
import cortes_aroll as CA  # noqa: E402
import video_au as VA  # noqa: E402

FPS = 30
W, H = 1080, 1920
T_INI = time.time()
TIEMPOS = []


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def paso(nombre, t0):
    TIEMPOS.append((nombre, time.time() - t0))
    print(f"   · {nombre}: {time.time() - t0:.1f} s")


def fr(t):
    return int(round(float(t) * FPS))


def no_soportado(motivo):
    sys.exit(f"!! NO SOPORTADO por el parche por ventana: {motivo}\n   → usar la ruta completa: python editar.py <TANDA> <pieza> --desde <paso>")


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)
    if r.returncode:
        sys.exit("!! falló: " + " ".join(map(str, cmd))[:260] + "\n" + (r.stderr or r.stdout)[-1500:])
    return r


def rd(p, d=None):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:
        return d


def ffdur(p, sel="v:0"):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", sel, "-show_entries", "stream=duration", "-of", "csv=p=0",
                        str(p)], capture_output=True, text=True).stdout.split()
    return float(o[0]) if o else 0.0


# ───────────────────────────────────────────────────────── copia de trabajo (nunca se escribe en el proyecto)
def preparar(proy, ad, ST, edicion_merge, job_merge, split_json):
    """ST/_pieza/<tanda>/{_edicion.json, adN/…/edit/…}: ARCHIVOS CHICOS copiados + av_nosubs(+prebroll) como hardlink de SÓLO
    LECTURA (nada de lo que corre acá escribe sobre esos dos nombres). Devuelve (tanda_dir_copia, edit_copia)."""
    E = proy / ad / "edit"
    TC = ST / "_pieza" / proy.name
    EC = TC / ad / "edit"
    if EC.exists():
        shutil.rmtree(TC)
    EC.mkdir(parents=True)
    for f in (proy / "_edicion.json",):
        if f.exists():
            shutil.copy2(f, TC / f.name)
    for f in (proy / ad).iterdir():
        if f.is_file() and f.suffix.lower() in (".json", ".md", ".txt", ".ass", ".png", ".jpg"):
            shutil.copy2(f, TC / ad / f.name)
    SKIP = {"_old", "_compose", "segs", "_split_aroll", "_split_aroll_ventana", "_parche", "mat"}
    LINK = {"av_nosubs.mp4", "av_nosubs_prebroll.mp4"}
    for f in E.iterdir():
        if f.name in SKIP:
            continue
        if f.is_dir():
            shutil.copytree(f, EC / f.name, ignore=shutil.ignore_patterns(*SKIP, "*.mp4", "*.mov", "*.webm", "*.mkv"))
        elif f.name in LINK:
            os.link(f, EC / f.name)
        elif f.suffix.lower() in (".mp4", ".mov", ".webm") or f.stat().st_size > 80e6:
            if f.name == "av_nosubs_detras.mp4":
                shutil.copy2(f, EC / f.name)     # subs.py lo REGENERA: copia, nunca un enlace a lo del proyecto
        else:
            shutil.copy2(f, EC / f.name)
    # el CAMBIO a probar
    if edicion_merge:
        ed = rd(TC / "_edicion.json", {})
        ed.setdefault(ad, {}).update(rd(edicion_merge))
        (TC / "_edicion.json").write_text(json.dumps(ed, ensure_ascii=False, indent=1), encoding="utf-8")
    if job_merge:
        j = rd(EC / "job.json", {})
        for k, v in rd(job_merge).items():
            if isinstance(v, dict) and isinstance(j.get(k), dict):
                j[k].update(v)
            else:
                j[k] = v
        (EC / "job.json").write_text(json.dumps(j, ensure_ascii=False, indent=1), encoding="utf-8")
    if split_json:
        shutil.copy2(split_json, EC / "split.json")
    return TC, EC


# ───────────────────────────────────────────────────────── ventana segura
def tramos_video(E):
    """[(f_ini, f_fin, tipo)] de todo lo que cambia la IMAGEN en un tramo: split/full/insert, compose, verdes, zooms."""
    out = []
    s = rd(E / "split.json", {})
    for p in s.get("planos", []):
        out.append((fr(p["t0"]), fr(p["t1"]), "plano:" + p.get("modo", "split")))
    for q in s.get("placas", []):
        out.append((fr(q["t0"]), fr(q["t1"]), "placa"))
    c = rd(E / "compose.json", {})
    for x in c.get("inserts", []):
        out.append((fr(x["t0"]), fr(x["t1"]), "compose"))
    for x in c.get("pips", []):
        if "t0" in x:
            out.append((fr(x["t0"]), fr(x["t1"]), "compose-pip"))
    for x in rd(E / "_broll_extra.json", {}).get("tramos", []):
        out.append((fr(x["t0"]), fr(x["t1"]), "extra:" + str(x.get("tipo"))))
    for z in rd(E / "zooms.json", []):
        fin = z.get("t_fin") if z.get("mantener") and z.get("t_fin") else z["t1"]
        out.append((fr(z["t0"]), fr(fin), "zoom"))
    return out


def renglones(E):
    """[(t0, t1)] de cada renglón de texto: props de Remotion + eventos de master.ass."""
    out = []
    p = rd(E / "_remotion" / "props.json", {})
    for r in p.get("renglones", []):
        if "t0" in r and "t1" in r:
            out.append((float(r["t0"]), float(r["t1"])))
    for pl in p.get("placas", []):
        d = pl.get("datos", {}) if isinstance(pl, dict) else {}
        if "t0" in pl and "t1" in pl:
            out.append((float(pl["t0"]), float(pl["t1"])))
    ass = E / "master.ass"
    if ass.exists():
        for l in ass.read_text(encoding="utf-8", errors="replace").splitlines():
            m = re.match(r"Dialogue:\s*\d+,(\d+):(\d\d):(\d\d)\.(\d\d),(\d+):(\d\d):(\d\d)\.(\d\d),", l)
            if m:
                g = [int(x) for x in m.groups()]
                out.append((g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 100, g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 100))
    # eventos en CUADROS ENTEROS, sin fundirlos (fundir los que se pisan encadena renglón tras renglón y la región se come el video)
    return sorted({(fr(s), fr(e)) for s, e in out if fr(e) > fr(s)})


# ───────────────────────────────────────────────────────── carteles (texto_pantalla.py) · 19-10
def carteles_de(ed_p):
    """[{texto, opts, desde, hasta}] de los carteles que declara la pieza (lista de {texto, opts} o un cartel suelto + cartel_opts).
    desde/hasta en SEGUNDOS tal cual los pide el cartel; sin --desde/--hasta = todo el video (hasta=None)."""
    c = ed_p.get("cartel")
    if not c:
        return []
    items = c if isinstance(c, list) else [{"texto": c, "opts": ed_p.get("cartel_opts", "--banda arriba")}]
    out = []
    for it in items:
        o = str(it.get("opts", "--banda arriba"))
        m0 = re.search(r"--desde\s+([\d.]+)", o)
        m1 = re.search(r"--hasta\s+([\d.]+)", o)
        out.append({"texto": it["texto"], "opts": o, "desde": float(m0.group(1)) if m0 else 0.0,
                    "hasta": float(m1.group(1)) if m1 else None})
    return out


def desplazar_opts(opts, dt):
    """Las MISMAS opciones del cartel con --desde/--hasta corridos -dt s (la ventana arranca en t=0): las cuentas del cartel
    (entrada, salida, enable) son relativas a esos dos números."""
    return re.sub(r"(--desde|--hasta)\s+([\d.]+)", lambda m: f"{m.group(1)} {float(m.group(2)) - dt:.6f}", opts)


def ass_desplazado(src, dst, dt):
    """master.ass con todos los Dialogue corridos -dt s (texto_pantalla.subs_reales lee los tiempos del ASS junto al video)."""
    def sh(t):
        h, m, sec = t.split(":")
        v = max(0.0, int(h) * 3600 + int(m) * 60 + float(sec) - dt)
        return f"{int(v // 3600)}:{int(v % 3600 // 60):02d}:{v % 60:05.2f}"
    out = []
    for ln in Path(src).read_text(encoding="utf-8", errors="replace").splitlines():
        if ln.startswith("Dialogue:"):
            p = ln[9:].split(",", 9)
            p[1], p[2] = sh(p[1].strip()), sh(p[2].strip())
            ln = "Dialogue:" + ",".join(p)
        out.append(ln)
    Path(dst).write_text("\n".join(out), encoding="utf-8")


def cartel_mide(c):
    """01-11: ¿el cartel MIDE algo del video/proyecto (pelo y mentón en el a-roll, o `--clave` en segundos ABSOLUTOS)? → la ventana
    tiene que ir con tiempos absolutos (`etapa_carteles` modo absoluto)."""
    o = c["opts"]
    return ("--tapar-cabeza" not in o and "--estilo renglon" not in o and "--sin-hueco" not in o) or "--clave" in o


def _sin_perdida(src, dst, vf, frames):
    """yuv420p SIN PÉRDIDA (libx264 -qp 0): recorte/relleno de la ventana sin sumar una generación de codificación."""
    run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-vf", vf, "-frames:v", str(frames), "-an", "-c:v", "libx264", "-qp", "0",
         "-preset", "ultrafast", "-pix_fmt", "yuv420p", str(dst)])


def etapa_carteles(EC, v_in, F0, F1, carteles, N_total, WK):
    """Los carteles que caen en la ventana, UNO POR PASADA y en el orden de la pieza (= `editar.py cartel`: cada uno parte de la
    salida del anterior y re-codifica con venc(18)). Corre el MISMO texto_pantalla.py sobre el clip de la ventana con --desde/--hasta
    corridos y un master.ass corrido. Devuelve (clip, n_pasadas).
    01-11 MODO ABSOLUTO (algún cartel de la ventana `cartel_mide`): el clip se rellena ADELANTE con F0 cuadros negros (sin pérdida),
    junto a él van el a-roll (`av_nosubs_prebroll.mp4`, enlace), master.ass, timeline.json y los sidecars `final_txt*.json` del
    proyecto SIN correr, y el cartel usa sus `--desde/--hasta/--clave` tal cual → texto_pantalla mide el MISMO pelo/mentón/sub que
    en el render completo; al final se quitan los F0 cuadros (sin pérdida)."""
    dt = F0 / FPS
    d = WK / "cartel"
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    en_ven = [c for c in carteles if fr(c["desde"]) < F1 and fr(c["hasta"] if c["hasta"] is not None else N_total / FPS) > F0]
    absoluto = any(cartel_mide(c) for c in en_ven)
    if absoluto:
        for nom in ("av_nosubs_prebroll.mp4", "video_concat.mp4"):      # = pelo_aroll.FUENTES (el primero que exista)
            if (EC / nom).exists():
                try:
                    os.link(EC / nom, d / nom)
                except OSError:
                    shutil.copy2(EC / nom, d / nom)
                break
        for f in [EC / "master.ass", EC / "timeline.json", *sorted(EC.glob("final_txt*.json"))]:
            if f.exists():
                shutil.copy2(f, d / f.name)
        print(f"   cartel en MODO ABSOLUTO (mide pelo/mentón en el a-roll): relleno de {F0} cuadros + a-roll/master.ass del proyecto")
    elif (EC / "master.ass").exists():
        ass_desplazado(EC / "master.ass", d / "master.ass", dt)
    cur = d / "c0.mp4"
    if absoluto and F0 > 0:
        _sin_perdida(v_in, cur, f"tpad=start={F0}:start_mode=add:color=black,format=yuv420p", F1)
    else:
        shutil.copy2(v_in, cur)
    n = 0
    for c in carteles:
        h = c["hasta"] if c["hasta"] is not None else N_total / FPS
        if not (fr(c["desde"]) < F1 and fr(h) > F0):
            # (19-10 PROBADO Y DESCARTADO: repetir una pasada neutra NVENC por cada cartel que no cae en la ventana, para igualar las
            # 13 generaciones del entregable: LOTAPA ventana vs v4 42,3 dB con y sin ellas; no mejora, sólo gasta.)
            continue
        n += 1
        dst = d / f"c{n}.mp4"
        run([PY_CV2, str(EDIC / "texto_pantalla.py"), c["texto"], "--video", str(cur), "--out-video", str(dst),
             *(c["opts"] if absoluto else desplazar_opts(c["opts"], dt)).split()], cwd=str(EDIC))
        cur = dst
    if absoluto and F0 > 0 and n:
        sal = d / "c_ventana.mp4"
        _sin_perdida(cur, sal, f"trim=start_frame={F0}:end_frame={F1},setpts=PTS-STARTPTS,format=yuv420p", F1 - F0)
        cur = sal
    elif absoluto and F0 > 0:
        cur = Path(v_in)
    return cur, n


def etapa_sub_encima(EC, src, F0, N, crf, out):
    """01-11 `"sub_encima_cartel": true`: master.ass ENCIMA del cartel = `sub_encima_cartel.quemar` (mismo filtro, `venc(job.crf)`,
    yuv420p) sobre la ventana; el ASS mira el INSTANTE del video completo (`setpts=(N+F0)/(30·TB)`)."""
    import venc as VE
    assp = (EC / "master.ass").as_posix().replace(":", "\\:")
    fd = (EC / "fonts").as_posix().replace(":", "\\:")
    vf = f"setpts=(N+{F0})/(30*TB),subtitles='{assp}':fontsdir='{fd}',setpts=N/(30*TB),format=yuv420p{_tv()}"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-vf", vf, "-frames:v", str(N), *VE.venc(int(crf)), "-pix_fmt", "yuv420p",
         "-an", str(out)])


WHIP_NF = 6       # cuadros del barrido de la apertura whip (fx_pass.whip_chain nf=6)


def etapa_whip(src, F0, FP, crf, out):
    """01-11 apertura whip (§26): réplica del PRE-PASO de fx_pass (`whip_chain()` sobre TODO el archivo, `-r 30 venc(crf)` yuv420p).
    F0 = 0 → el mismo barrido sobre la ventana · F0 ≥ WHIP_NF → sólo la pasada de codificación (misma cantidad de generaciones)."""
    import venc as VE
    if F0 == 0:
        fc = ["-filter_complex", FP.whip_chain(), "-map", "[v]"]
    else:
        fc = ["-vf", f"null{_tv()}"]
    run(["ffmpeg", "-y", "-v", "error", "-i", str(src), *fc, "-r", "30", *VE.venc(int(crf)), "-pix_fmt", "yuv420p", "-an", str(out)])


APERTURAS_PARCHE = ("agresiva", "off", "whip", "enfoque")   # las que el parche reproduce (17-11 XC fix 6: + enfoque)


def enfoque_nf():
    """cuadros del focus-pull de la apertura «enfoque» (fx_pass.enfoque_chain): el MISMO dato, aperturas.json → tipos.enfoque.cuadros."""
    return int(json.loads((EDIC / "scripts" / "comun" / "decisiones" / "aperturas.json").read_text(encoding="utf-8"))
               ["tipos"]["enfoque"]["cuadros"])


def ventana_apertura(apertura, F0):
    """-> (F0, motivo de NO SOPORTADO | None) según la APERTURA de la pieza y el cuadro donde arranca la ventana.
    whip (01-11): 0 < F0 < WHIP_NF → F0 = 0 (la ventana no corta el barrido a la mitad; el cuadro 0 siempre es IDR).
    enfoque (17-11, XC consolidación fix 6): F0 < cuadros (12) → NO SOPORTADO: el pre-paso de fx_pass desenfoca la BASE SIN TEXTO
    (edit/av_nosubs.mp4) y pega encima el texto nítido con su máscara, y eso no se reproduce en una ventana → ruta completa.
    F0 ≥ cuadros → como whip, sólo la pasada de codificación del pre-paso: enfoque_chain no toca esos cuadros (gblur con `enable`
    sólo en los primeros y el overlay los deja pasar tal cual; test_cableado_xc K lo mide cuadro a cuadro).
    agresiva sigue con su chequeo propio (F0 < 12, después de --solo-ventana)."""
    if apertura == "whip" and 0 < F0 < WHIP_NF:
        return 0, None
    if apertura == "enfoque":
        nf = enfoque_nf()
        if F0 < nf:
            return F0, (f"la ventana toca los primeros {nf} cuadros ({nf / FPS:.2f} s) de la apertura enfoque (pre-paso que desenfoca la "
                        f"base sin texto y pega el texto nítido encima: no se reproduce en una ventana)")
    return F0, None


# ───────────────────────────────────────────────────────── cambio SÓLO de subtítulos (ASS) · 19-10
def eventos_ass(p):
    """{(inicio, fin, estilo, texto)} de cada Dialogue de un .ass (lo que se quema)."""
    out = set()
    for ln in Path(p).read_text(encoding="utf-8", errors="replace").splitlines():
        if ln.startswith("Dialogue:"):
            q = ln[9:].split(",", 9)
            if len(q) >= 10:
                out.add((q[1].strip(), q[2].strip(), q[3].strip(), q[9]))
    return out


def _seg_ass(s):
    h, m, sec = s.split(":")
    return int(h) * 3600 + int(m) * 60 + float(sec)


def regenerar_ass(EC, ed_p):
    """Rehace `EC/master.ass` desde `EC/job.json` (+ lo que `editar.py` copia al job antes de `subs`: estilo y mv_zonas fijas de
    _edicion.json) SIN quemar: `SUBS_SIN_QUEMAR=1 subs.py job.json`. Sólo la copia de trabajo."""
    job = EC / "job.json"
    if not job.exists():
        no_soportado("falta job.json en la pieza (no hay de dónde rehacer los subtítulos)")
    J = rd(job, {})
    est = ed_p.get("estilo")
    if est and est not in ("ugc-dinamico", "robles") and str(J.get("estilo")) != str(est):
        J["estilo"] = est
    fijas = ed_p.get("mv_zonas") or []
    if fijas:      # = editar.reaplicar_mv_zonas
        quedan = []
        for a_, b_, mv_ in J.get("mv_zonas") or []:
            trozos = [(a_, b_)]
            for fa, fb, _m in fijas:
                trozos = [p for x0, x1 in trozos for p in ((x0, min(x1, fa)), (max(x0, fb), x1)) if p[1] - p[0] > 0.05]
            quedan += [[round(x0, 3), round(x1, 3), mv_] for x0, x1 in trozos]
        J["mv_zonas"] = sorted(quedan + [[float(x[0]), float(x[1]), x[2]] for x in fijas])
    job.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8")
    r = subprocess.run([PY_CV2, str(SKILL / "subs.py"), str(job)], capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env={**os.environ, "PYTHONUTF8": "1", "SUBS_SIN_QUEMAR": "1"}, cwd=str(EDIC))
    if r.returncode or "SUBS_SIN_QUEMAR" not in r.stdout:
        sys.exit("!! subs.py (sin quemar) falló:\n" + (r.stdout + r.stderr)[-1500:])
    return EC / "master.ass"


def parse_fx(txt):
    import fx_default as _fxa   # scripts/comun (sys.path arriba) — 16-11: «--cuts a,b,c» con comas = con espacios
    t = _fxa.fx_args(txt or "--every 1 --solo-apertura")
    o = {"every": 1, "solo_apertura": False, "cuts": None, "salvo": None, "min_sep": None, "apertura": "agresiva", "crf": 18, "otros": []}
    i = 0
    while i < len(t):
        a = t[i]
        if a == "--every":
            o["every"] = int(t[i + 1]); i += 2
        elif a == "--solo-apertura":
            o["solo_apertura"] = True; i += 1
        elif a in ("--cuts", "--salvo"):
            j = i + 1; v = []
            while j < len(t) and not t[j].startswith("--"):
                v.append(float(t[j])); j += 1
            o["cuts" if a == "--cuts" else "salvo"] = v; i = j
        elif a == "--min-sep":
            o["min_sep"] = float(t[i + 1]); i += 2
        elif a == "--apertura":
            o["apertura"] = t[i + 1]; i += 2
        elif a == "--crf":
            o["crf"] = int(t[i + 1]); i += 2
        elif a == "--sin-whoosh":
            # 01-11: apertura «sin» (§26) = sólo AUDIO (el frame 0 sin whoosh); el parche COPIA el audio del entregable → no cambia nada
            o["sin_whoosh"] = True; i += 1
        else:
            o["otros"].append(a); i += 1
    return o


def luces_de(E, ed_pieza, FX):
    import fx_pass as FP
    # 20-10: `fx` sin declarar → el MISMO default que editar.py (nueva = --every 0 · ya editada = --every 1; scripts/comun/fx_default.py)
    fx_ = ed_pieza.get("fx")
    if not fx_:
        try:
            sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
            from comun import fx_default as _fxd  # noqa: PLC0415
            fx_ = _fxd.fx_por_defecto(E)
        except Exception:  # noqa: BLE001
            fx_ = None
    # 01-11 (H66-R4 ad2): la APERTURA POR PIEZA (§26, `apertura` / `arranque_formato`) se suma al fx IGUAL que en editar.py (el último
    # `--apertura` gana). Antes se leía sólo `fx` → una pieza con whip se tomaba como agresiva («la ventana toca los primeros 0,4 s»).
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from comun import apertura_fx as _apf  # noqa: PLC0415
        _ap = _apf.flags_apertura(ed_pieza.get("apertura"), ed_pieza.get("arranque_formato"))[0]
    except ValueError as _ex:
        no_soportado(f"apertura de la pieza: {_ex}")
    o = parse_fx(" ".join([*(fx_ or "--every 1 --solo-apertura").split(), *_ap]))
    cuts = o["cuts"] if o["cuts"] else (FP.cuts_from_timeline(E / "timeline.json") if (E / "timeline.json").exists() else [])
    # 20-10 («nunca luz»): con `--every 0` quedan las luces de SALTO DE PLANO dentro de la voz (igual que fx_pass.main)
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from comun import fx_default as _fxd  # noqa: PLC0415
        _sa = _fxd.saltos_activos(E)
    except Exception:  # noqa: BLE001
        _sa = False
    saltos = FP.saltos_from_timeline(E / "timeline.json") if (_sa and o["every"] == 0 and not o["cuts"] and (E / "timeline.json").exists()) else None
    leaks, fuera, _ = FP.plan_luces(cuts, o["every"], o["salvo"], o["min_sep"] if o["min_sep"] is not None else FP.MIN_SEP, saltos)
    return o, leaks, fuera


def intervalo_luz(FP, k, t):
    """cuadros [a, b) que ocupa la luz k (peak en el corte t)."""
    vel = FP.SPEED if k % 2 == 0 else FP.SPEED * 1.18
    asset = FP.LEAK if k % 2 == 0 else FP.LEAK_B
    d = ffdur(asset)
    ts = max(0.0, t - FP.PEAK)
    return math.floor(ts * FPS) - 1, math.ceil((ts + d / vel + 0.2) * FPS) + 2


def extender(E, c0, c1, N, idr_final, capas, leaks, FP, ed_pieza):
    """ETAPA 1 · REGIÓN CAMBIADA (a punto fijo, sin cuadros clave): lo pedido se extiende (a) al corte/recorte del a-roll más
    cercano POR FUERA (con la capa video siempre; con sólo texto, sólo si el borde queda a ≤ 7 cuadros de un corte) · (b) al
    renglón de subtítulo que cruce (cúmulo de eventos que se pisan) · (c) a la luz del fx que caiga a ±9 cuadros (0,3 s) ·
    (d) a los bordes de los planos de b-roll / zoom / verde que crucen. ETAPA 2 · VENTANA: la región ± 3 cuadros de solape
    se lleva a los cuadros clave IDR del entregable (por fuera). Devuelve (r0, r1, F0, F1) en CUADROS ENTEROS."""
    r0, r1 = c0, c1
    cs = [fr(c["t"]) for c in CA.cortes(E)]
    rens = renglones(E)
    tr = tramos_video(E) if capas in ("video", "todo") else []
    # (19-10) un cartel (texto_pantalla.py) que cruza el borde entra ENTERO: su posición se calcula sobre todo su tramo
    tr = tr + [(fr(c["desde"]), fr(c["hasta"] if c["hasta"] is not None else N), "cartel") for c in carteles_de(ed_pieza)]
    lz =[intervalo_luz(FP, k, t) for k, t in enumerate(leaks)]
    if capas in ("video", "todo"):      # (a) UNA vez, literal: al corte más cercano por fuera (si no, cada extensión pide otra)
        a = [c for c in cs if c <= r0]; b = [c for c in cs if c >= r1]
        r0 = max(a) if a else 0
        r1 = min(b) if b else N
    if capas in ("texto", "todo"):      # (b) UNA vez: el renglón de subtítulo más largo que cruce cada borde pedido entra ENTERO
        x0, x1 = r0, r1
        for s, e in rens:
            if s < x0 < e and s < r0:
                r0 = s
            if s < x1 < e and e > r1:
                r1 = e
    for _ in range(40):
        n0, n1 = r0, r1
        a = [c for c in cs if c <= r0]; b = [c for c in cs if c >= r1]
        if a and r0 - max(a) <= 7: r0 = max(a)       # un borde a ≤ 7 cuadros (0,25 s) de un corte lo cubre entero
        if b and min(b) - r1 <= 7: r1 = min(b)
        for la, lb in lz:
            if lb >= r0 - 9 and la <= r1 + 9:
                r0, r1 = min(r0, la), max(r1, lb)
        for a_, b_, tipo in tr:
            if a_ < r0 < b_:
                r0 = a_
            if b_ > r1 > a_:
                r1 = b_
        r0, r1 = max(0, r0), min(N, r1)
        # (08-10) PROBADO Y DESCARTADO: volver a extender al renglón que cruza el borde DESPUÉS de mover la luz/plano/corte.
        # Es lo correcto si el render del texto cambió (ad4: borde 591 dentro del preset 586-644 → 21 dB), pero encadena con
        # el zoom 652-706 y los renglones siguientes (ventana 163-766 = 66 % del video) y entra en el fondo verde 0-159.
        # Ver IMPREVISTOS «(08-10, PARCHE) entregable más viejo que el código de presets».
        if os.environ.get("PARCHE_DEBUG"):
            print(f"      [extender] región {n0},{n1} → {r0},{r1}")
        if (n0, n1) == (r0, r1):
            break
    m0, m1 = r0 - 3, r1 + 3
    f0 = max([i for i in idr_final if i <= m0] or [0]) if m0 > 0 else 0
    f1 = min([i for i in idr_final + [N] if i >= m1]) if m1 < N else N
    return r0, r1, f0, f1


# ───────────────────────────────────────────────────────── render de la ventana
def codificador(final, crf=18):
    """`crf` = el que usó el paso que codificó `final` (NVENC no lo deja en el archivo): para el entregable, el `--crf` del fx
    de la pieza (`parse_fx`; fx_pass usa 16 en piezas con zoom lento, 18 por defecto)."""
    inf = VA.info_codificacion(final)
    if inf["codec"] != "h264":
        no_soportado(f"el entregable no es H.264 ({inf['codec']})")
    nv = not inf.get("x264")
    if nv:
        # (08-10) sin SEI de x264 = lo codificó NVENC (fx_pass exporta con `venc(CRF)`, CRF → cq CRF+4): se repiten LOS MISMOS
        # argumentos importando `venc` del motor. Sin GPU no se puede repetir el codificador → ruta completa.
        import venc as VE
        if not VE.nvenc_ok():
            no_soportado("el entregable está codificado con NVENC (sin SEI de x264) y la GPU no está disponible (EDICION_NO_NVENC o sin NVENC)")
        inf.update({"crf": float(crf), "keyint": 30, "keyint_min": 30, "nvenc": True})
    # etiquetas de color del propio entregable (el SPS las lleva: bt709/bt709/bt709 vs «sin especificar» cambia el SPS y el
    # empalme por paquetes exige SPS idéntico)
    p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=color_primaries,color_transfer,color_space,color_range", "-of", "json", str(final)],
                       capture_output=True, text=True).stdout
    cs = json.loads(p)["streams"][0]
    num = {"unknown": 2, "bt709": 1, "smpte170m": 6, "bt470bg": 5, "bt2020nc": 9, "bt470m": 4, "smpte240m": 7, "iec61966-2-1": 13}
    # (ffmpeg ≥ 7 deja que las propiedades del CUADRO pisen `-color_primaries`: se reescribe el VUI con el bsf)
    bsf = (f"h264_metadata=colour_primaries={num.get(cs.get('color_primaries', 'unknown'), 2)}"
           f":transfer_characteristics={num.get(cs.get('color_transfer', 'unknown'), 2)}"
           f":matrix_coefficients={num.get(cs.get('color_space', 'unknown'), 2)}")  # (08-10) ffprobe OMITE en el json el campo «unknown»: ausente = 2, no bt709
    # (19-10) entregable SIN etiquetas de color (LOTAPA av_nosubs / v3): el `bsf` de arriba escribe igual el bloque «video_signal_type»
    # (range=tv) y el SPS ya no coincide ("SPS/PPS de la ventana ≠ los del entregable"). Sin etiquetas se QUITAN del cuadro con
    # `setparams=…=unknown` (cada etapa que codifica lo agrega con `tags_vf(inf)`) y no se usa el bsf.
    inf["sin_tags"] = all(cs.get(k, "unknown") in ("unknown", "", None) for k in ("color_primaries", "color_transfer", "color_space"))
    bs = [] if inf["sin_tags"] else ["-bsf:v", bsf]
    if nv:
        return inf, [*VE.venc(int(inf["crf"])), "-pix_fmt", inf["pix_fmt"], *bs, "-r", str(int(inf["fps"])),
                     "-g", "30", "-keyint_min", "30"]
    return inf, ["-c:v", "libx264", "-crf", f"{inf['crf']:g}", "-preset", inf["preset"], "-profile:v", (inf.get("profile") or "High").lower(),
                 "-pix_fmt", inf["pix_fmt"], *bs, "-r", str(int(inf["fps"])), "-g", str(inf["keyint"]), "-keyint_min", str(inf["keyint_min"])]


SETP = "setparams=range=unknown:color_primaries=unknown:color_trc=unknown:colorspace=unknown"


TAGS_VF = ""      # lo fija main() con el entregable a parchear

def _tv():
    return ("," + TAGS_VF) if TAGS_VF else ""


def tags_vf(inf):
    """filtro que borra las etiquetas de color del cuadro cuando el entregable no las lleva (ver `codificador`)."""
    return SETP if inf.get("sin_tags") else ""


def psnr_bordes(nuevo, viejo, F0, F1, k=3):
    """PSNR luma (1/4 de resolución) de los k cuadros de cada borde de la ventana: `nuevo` (0..N) contra `viejo` (F0..F1)."""
    N = F1 - F0
    sel = lambda a, b: f"select='between(n\\,{a}\\,{a + k - 1})+between(n\\,{b - k}\\,{b - 1})',setpts=N/30/TB,scale=iw/4:ih/4,format=gray"
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", str(nuevo), "-i", str(viejo), "-lavfi",
                        f"[0:v]{sel(0, N)}[a];[1:v]{sel(F0, F1)}[b];[a][b]psnr", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    m = re.search(r"PSNR y:([\d.]+|inf)", r.stderr + r.stdout)
    return float(m.group(1)) if m else 0.0


def render_capa(TC, EC, ad, F0, F1, W_, fmt=None):
    cmd = [PY_CV2, str(EDIC / "scripts" / "remotion" / "render_ugc.py"), str(TC), ad, "--solo-capa",
           "--desde-s", repr(F0 / FPS), "--hasta-s", repr(F1 / FPS)]
    # Capa con alfa en VP8, como los renders completos hechos con poco disco (default de render_ugc < 4 GB libres): medido 07-10
    # que la MISMA capa en ProRes (yuva444p12le) compone ~1,7 niveles de luma más clara que la VP8 (yuva420p) sobre el mismo
    # video → la ventana saldría con un escalón de brillo contra sus vecinos. `REMOTION_CAPA=prores` lo cambia.
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env={**os.environ, "PYTHONUTF8": "1", "REMOTION_CAPA": fmt or os.environ.get("REMOTION_CAPA", "vp8")})
    if r.returncode:
        sys.exit("!! render_ugc --solo-capa falló:\n" + (r.stdout + r.stderr)[-2500:])
    m = re.search(r"CAPA (.+) (\d+) (\d+)\s*$", r.stdout.strip(), re.M)
    if not m:
        sys.exit("!! render_ugc no devolvió la capa:\n" + r.stdout[-1500:])
    capa, c0, c1 = Path(m.group(1)), int(m.group(2)), int(m.group(3))
    if (c0, c1) != (F0, F1 - 1):
        sys.exit(f"!! la capa quedó en los cuadros {c0}-{c1} y se pidieron {F0}-{F1 - 1}")
    return capa


def capa_guardada_vigente(E, TC, EC, ad):
    """(08-10) ¿la capa con alfa que dejó el render COMPLETO (`render_ugc.py` → `_remotion/capa_guardada.mkv`, FFV1 sin pérdida)
    sirve para esta pieza tal como quedó la copia de trabajo? Sí si el props de AHORA (`render_ugc.py --solo-props` sobre la copia,
    ya con el video nuevo: la sombra se mide sobre él) tiene el MISMO sha256 que el que la generó → el texto no cambió y no hace falta
    Remotion. Devuelve (ruta, meta) o (None, motivo)."""
    j = rd(E / "_remotion" / "capa_guardada.json")
    if not j:
        return None, "no hay capa_guardada.json (render completo anterior al 08-10 o con --sin-guardar-capa)"
    capa = E / "_remotion" / ("capa_guardada" + j.get("ext", ".mkv"))
    if not capa.exists():
        return None, "falta el archivo de la capa guardada"
    r = subprocess.run([PY_CV2, str(EDIC / "scripts" / "remotion" / "render_ugc.py"), str(TC), ad, "--solo-props"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env={**os.environ, "PYTHONUTF8": "1"})
    if r.returncode:
        return None, "render_ugc --solo-props falló: " + (r.stdout + r.stderr)[-300:].strip()
    import hashlib
    sha = hashlib.sha256((EC / "_remotion" / "props.json").read_bytes()).hexdigest()
    if sha != j.get("props_sha"):
        return None, "el props de ahora no es el de la capa guardada (cambió el texto/la sombra): se renderiza"
    return capa, j


def etapa_texto(EC, base, capa, F0, F1, enc, out, recorte=False):
    """base[F0,F1) + capa (alfa) + renglones ASS «resto», un solo codificado (= el paso `subs` del editar.py).
    `recorte`: la capa es la GUARDADA del render completo (todo el video) → se toman sus cuadros [F0,F1)."""
    N = F1 - F0
    fc = f"[0:v]trim=start_frame={F0}:end_frame={F1},setpts=PTS-STARTPTS,format=yuv420p[b]"
    ent = ["-i", str(base)]
    if capa is not None:
        dec = ["-c:v", "libvpx"] if capa.suffix == ".webm" else []
        ent += [*dec, "-i", str(capa)]
        if recorte:
            # `settb=1/30,setpts=N`: el mkv tiene base de tiempo de 1 ms (33,333 → 33/34 ms) y el overlay sincroniza por
            # TIMESTAMP: sin esto el último cuadro de la ventana tomaba la capa del cuadro anterior (22 dB, 08-10)
            fc += f";[1:v]settb=1/{FPS},setpts=N,trim=start_frame={F0}:end_frame={F1},setpts=PTS-STARTPTS[c]"
            fc += ";[b][c]overlay=0:0:format=auto:eof_action=pass[o]"
        else:
            fc += ";[b][1:v]overlay=0:0:format=auto:eof_action=pass[o]"
        cur = "[o]"
    else:
        cur = "[b]"
    ass = (EC / "master.ass").read_text(encoding="utf-8").splitlines() if (EC / "master.ass").exists() else []
    resto = [l for l in ass if not (l.startswith("Dialogue:") and ",Preset," in l)] if capa is not None else ass
    hay = any(l.startswith("Dialogue:") for l in resto)
    if hay:
        sin = EC / "_remotion" / "resto_ventana.ass"
        sin.parent.mkdir(exist_ok=True)
        sin.write_text("\n".join(resto), encoding="utf-8")
        assp = sin.as_posix().replace(":", "\\:"); fd = (EC / "fonts").as_posix().replace(":", "\\:")
        # el ASS mira el INSTANTE: (N+F0)/(30·TB) = el mismo PTS que tenía ese cuadro en el video completo
        fc += (f";{cur}setpts=(N+{F0})/(30*TB),subtitles='{assp}':fontsdir='{fd}',setpts=N/(30*TB),format=yuv420p{_tv()}[v]")
    else:
        fc += f";{cur}format=yuv420p{_tv()}[v]"
    run(["ffmpeg", "-y", "-v", "error", *ent, "-filter_complex", fc, "-map", "[v]", "-frames:v", str(N), *enc, "-an", str(out)])
    return hay


def etapa_apertura(src, out):
    """Réplica del PRE-PASO de `fx_pass` (apertura_agresiva.ensamblar): el clip entero pasa por `concat` con la 1.ª parte en PNG
    (rgb24) → el resto se convierte yuv→rgb24→yuv420p (matriz por defecto) y se codifica con libx264 crf 14 medium. Medido
    07-10 en ad4: ese viaje baja ~2 niveles el luma; sin repetirlo la ventana saldría 2 niveles más clara que sus vecinos."""
    run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-vf", "format=rgb24,format=yuv420p", "-an", "-c:v", "libx264", "-crf", "14",
         "-preset", "medium", str(out)])


def etapa_fx(src, F0, F1, leaks, FP, enc, out, N_total):
    """luces del fx_pass sobre los cuadros [F0,F1): la MISMA lista global de luces (misma variante A/B y velocidad)."""
    N = F1 - F0
    ins, fc = ["-i", str(src)], "[0:v]format=gbrp[base];"
    cur, usadas = "[base]", 0
    for k, t in enumerate(leaks):
        a, b = intervalo_luz(FP, k, t)
        if b < F0 or a > F1:
            continue
        vel = FP.SPEED if k % 2 == 0 else FP.SPEED * 1.18
        asset = FP.LEAK if k % 2 == 0 else FP.LEAK_B
        ts = max(0.0, t - FP.PEAK)
        ins += ["-i", str(asset)]
        i = 1 + usadas; usadas += 1
        # idéntico a fx_pass.fx(), más el recorte a la ventana POR CUADRO (después del relleno): cuadro n del lk = cuadro n del video
        fc += (f"[{i}:v]setpts=PTS/{vel},scale=1080:1920,fps=30,format=gbrp,tpad=start_duration={ts:.3f}:start_mode=add:"
               f"stop_duration=0.2:stop_mode=add:color=black,trim=start_frame={F0}:end_frame={F1},setpts=PTS-STARTPTS[lk{k}];")
        fc += f"{cur}[lk{k}]blend=all_mode=screen:shortest=0:repeatlast=1[b{k}];"
        cur = f"[b{k}]"
    # `setsar=0/1`: el fx_pass real sale SIN relación de aspecto declarada (el blend la pierde) y el entregable no la trae; con
    # 1:1 el SPS de la ventana tiene 1 byte más y no se puede empalmar sobre el SPS del entregable.
    fc += f"{cur}format=yuv420p,setsar=0/1{_tv()}[v]"
    run(["ffmpeg", "-y", "-v", "error", *ins, "-filter_complex", fc, "-map", "[v]", "-frames:v", str(N), *enc, "-an", str(out)])
    return usadas


def audio_entero(av, dur_s, out):
    """audio re-mezclado ENTERO: av_nosubs (voz + música ya mezcladas por el build) + whoosh de apertura, misma cadena que fx_pass
    --solo-apertura (`adelay` 50 ms, vol 0,75, amix sin normalizar, alimiter 0,95) y AAC 192k."""
    import fx_pass as FP
    fc = ("[1:a]adelay=50|50,volume=0.75[w0];[0:a][w0]amix=inputs=2:normalize=0:duration=first,"
          "alimiter=limit=0.95:level=false[a]")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(av), "-i", str(FP.WHOOSH), "-filter_complex", fc, "-map", "[a]",
         "-c:a", "aac", "-b:a", "192k", "-t", f"{dur_s:.3f}", str(out)])


# ───────────────────────────────────────────────────────── principal
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("proy"); ap.add_argument("ad")
    ap.add_argument("--desde", type=float); ap.add_argument("--hasta", type=float)
    ap.add_argument("--auto-subs", action="store_true",
                    help="(19-10) cambio SÓLO de subtítulos (sacar un ocultar_sub, mover un sub, un fix): sin --desde/--hasta. Rehace master.ass "
                         "de la copia de trabajo (subs.py SUBS_SIN_QUEMAR), la compara con la del proyecto y la ventana sale de los "
                         "renglones que CAMBIARON. Sólo piezas con subtítulo ASS (no ugc-dinámico/Remotion). El cambio se hace en job.json/_edicion.json "
                         "EN SU LUGAR (o con --job-merge/--edicion-merge)")
    ap.add_argument("--entregar-como", help="(19-10) con --aplicar: el resultado va a ESTE archivo nuevo (p. ej. …-sinmusica-v6.mp4) y el entregable "
                    "anterior NO se pisa (regla «lo entregado no se pisa»)")
    ap.add_argument("--quitar", nargs=2, type=float, action="append", metavar=("T0", "T1"),
                    help="(19-10) QUITAR un tramo del entregable (tiempo del VIDEO ENTREGADO, s): corta el mp4 en el punto, sin re-render total. "
                         "Se puede repetir. Lo hace scripts/componer/cortar_entregable.py (acepta además --pausa T --tipo punto|coma)")
    ap.add_argument("--ruido-declarado", action="store_true",
                    help="(con --quitar) el tramo pasa el umbral de voz pero ES basura (respiración/click) y alguien lo ESCUCHÓ: se corta igual")
    ap.add_argument("--pausa", type=float, action="append", help="(con --quitar-modo) instante dentro de una pausa a acortar; ver cortar_entregable.py")
    ap.add_argument("--tipo", choices=["punto", "coma"], help="costura a dejar en una pausa acortada: punto = el aparte de la pieza (0,185, o la pausa de su ref PAUSADA: comun/costura.py, 16-11) · coma 0,080")
    ap.add_argument("--capas", choices=["texto", "video", "todo"], default="todo")
    ap.add_argument("--salida"); ap.add_argument("--aplicar", action="store_true")
    ap.add_argument("--job-merge"); ap.add_argument("--split-json"); ap.add_argument("--edicion-merge")
    ap.add_argument("--final-anterior", help="entregable a parchear (default FINAL CLAUDE/<proy>-<ad>.mp4)")
    ap.add_argument("--sin-capa-guardada", action="store_true",
                    help="(08-10) NO usa `_remotion/capa_guardada.mkv` del render completo: renderiza la capa de la ventana con Remotion (prueba A/B)")
    ap.add_argument("--audio-remix", action="store_true", help="(legado) re-mezcla el audio desde el av_nosubs + whoosh en vez de copiar el del entregable")
    ap.add_argument("--habla", action="store_true")
    ap.add_argument("--prueba-negativa", choices=["corrimiento", "musica"])
    ap.add_argument("--psnr-solape", type=float, default=37.0)
    ap.add_argument("--solo-ventana", action="store_true", help="imprime la ventana segura y sale")
    a = ap.parse_args()
    if a.habla:
        no_soportado("cambio del HABLA (se acorta/alarga una toma): hay que correr todos los json de tiempos con un mapeo viejo→nuevo "
                     "y no se hizo con la seguridad que pide Leandro (jamás desfase de corte ni de música)")
    if a.quitar or a.pausa:
        # (19-10) quitar un tramo del entregable: otro programa (comparte las guardas y el empalme de este)
        import cortar_entregable as CE
        sys.exit(CE.desde_parche(a))
    if not a.auto_subs and (a.desde is None or a.hasta is None):
        sys.exit("!! faltan --desde y --hasta (o --auto-subs para un cambio sólo de subtítulos, o --quitar T0 T1)")
    proy = _dlx(a.proy, True).resolve() if not Path(a.proy).is_absolute() else Path(a.proy)
    ad = a.ad
    E = proy / ad / "edit"
    # (08-10) por "pieza" de _edicion.json (p. ej. «ad4-single»): antes armaba `<proy>-adN.mp4` fijo → «NO SOPORTADO»
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verificar"))
    from _ruta import entregable_proy
    final_old = Path(a.final_anterior) if a.final_anterior else entregable_proy(proy, ad)
    if not final_old.exists():
        no_soportado(f"falta el entregable anterior {final_old}")
    ST = Path(a.salida).resolve() if a.salida else E / "_parche"
    WK = ST / "_work"
    if not a.solo_ventana or a.auto_subs:          # (08-10) la vista previa no deja carpetas vacías dentro del proyecto
        ST.mkdir(parents=True, exist_ok=True); WK.mkdir(exist_ok=True)
    ed = rd(proy / "_edicion.json", {})
    ed_p = {**(ed.get("_default") or {}), **(ed.get(ad) or {})}
    if a.edicion_merge:
        ed_p.update(rd(a.edicion_merge))
    if a.auto_subs:
        a.capas = "texto"
    print(f"== parche_ventana · {proy.name}/{ad} · "
          f"{'auto (cambio de subtítulos)' if a.auto_subs else f'{a.desde}-{a.hasta} s'} · capas {a.capas} · salida {ST}")

    t0 = time.time()
    import fx_pass as FP
    final_orig = final_old
    d_au, au_f = VA.leer_au(final_old)
    idr_f = VA.idr(au_f)
    gaps = [b - a for a, b in zip(idr_f + [len(au_f)], idr_f[1:] + [len(au_f)])] if idr_f else [len(au_f)]
    if max(gaps) > 31 and not a.solo_ventana:
        # la 1.ª vez: el entregable no tiene cuadros clave donde hacen falta (GOP irregular) → se re-exporta UNA vez con GOP de 1 s
        # (`-g 30 -keyint_min 30`, mismo codificador/crf/preset) y queda así; editar.py/fx_pass ya exportan así desde el 07-10.
        g30 = ST / "final_gop30.mp4"
        if not g30.exists():
            inf0, enc0 = codificador(final_old, parse_fx(ed_p.get("fx"))["crf"])
            run(["ffmpeg", "-y", "-v", "error", "-i", str(final_old), "-map", "0:v:0", "-map", "0:a:0", *enc0[:-4], "-g", "30", "-keyint_min", "30",
                 "-c:a", "copy", str(g30)])
        final_old = g30
        d_au, au_f = VA.leer_au(final_old)
        idr_f = VA.idr(au_f)
        print(f"   ⚠ el entregable tenía GOP irregular (máx {max(gaps)} cuadros entre IDR): re-exportado UNA vez con GOP de 30 → {g30.name} "
              f"(es la base de comparación del parche)")
    N = len(au_f)
    if len(au_f) != N:
        N = len(au_f)
    o_fx, leaks, fuera = luces_de(E, ed_p, None)
    # (19-10) fx SIN luces (`--every 0`) y con apertura apagada (`--apertura off`): el fx es una pasada de re-codificación sin
    # nada que reproducir (ni pre-paso de apertura ni luces) → se parchea sólo la ventana. Las luces SIN `--solo-apertura`
    # (con sonido) siguen sin soporte.
    if o_fx["otros"] or (not o_fx["solo_apertura"] and leaks):
        no_soportado(f"el fx de la pieza (`{ed_p.get('fx')}`) lleva sonido en las luces u opciones que el parche no reproduce")
    if o_fx["apertura"] not in APERTURAS_PARCHE:
        no_soportado(f"apertura «{o_fx['apertura']}» (sólo agresiva / whip / enfoque / off: la estándar y las de zoom mueven los primeros cuadros "
                     f"con su propia cadena)")
    ap_agresiva = o_fx["apertura"] == "agresiva"
    ap_whip = o_fx["apertura"] == "whip"
    ap_enfoque = o_fx["apertura"] == "enfoque"   # 17-11 XC fix 6: fuera de sus 12 cuadros, la pasada de codificación (como whip)
    # 01-11 15:1x: ORDEN DE CAPAS (con cartel o rótulos, como editar.py) = `sub_encima_cartel.decidir` (única fuente): la ventana
    # CONSERVA el orden con que se entregó (marca → nuevo · final_txt sin marca → viejo · sin final_txt → el default, nuevo);
    # `true`/`false` explícito (en la pieza o en `--edicion-merge`) lo cambia; `true` imposible (Remotion…) = NO SOPORTADO.
    import sub_encima_cartel as SEC
    sec = False
    orden_parche = None
    if ed_p.get("cartel") or ed_p.get("rotulos"):
        _dec = SEC.decidir(ed_p, E, procedencia=False)
        if _dec["rojo"]:
            no_soportado(f"`sub_encima_cartel: true`: {_dec['motivo']}")
        sec = _dec["orden"] == SEC.NUEVO
        orden_parche = _dec["orden"]
        print(f"   {SEC.texto_orden(_dec)}")
        if sec:
            print(f"   sub ENCIMA del cartel: base {SEC.base_sin_subs(E).name} → cartel → master.ass encima")
    sfx = rd(E / "presets_sfx.json", {}).get("sfx", [])
    if sfx:
        no_soportado("la pieza trae presets con sfx (pops mezclados al audio): re-mezclar el audio con ellos no está soportado")
    # (19-10) la base de video del proyecto tiene que ser del largo del entregable (si no, un `--quitar` por parche anterior la dejó larga)
    _av = E / "av_nosubs.mp4"
    if _av.exists() and abs(ffdur(_av) - ffdur(final_old)) > 0.12:
        no_soportado(f"av_nosubs.mp4 ({ffdur(_av):.2f} s) no tiene el largo del entregable ({ffdur(final_old):.2f} s): la pieza se acortó por "
                     f"`--quitar` (cortar_entregable.py) y su base de video quedó vieja → ruta completa (`editar.py … --desde build`)")
    preparado = None
    if a.auto_subs:
        estilo_ = (ed_p.get("estilo") or "").lower()
        if estilo_ in ("ugc-dinamico", "robles") and (ed_p.get("motor") or "remotion") != "ass":
            no_soportado("--auto-subs sólo para subtítulo ASS; esta pieza usa Remotion (ugc-dinámico/robles): dar --desde/--hasta")
        if ed_p.get("sub_zonas"):
            no_soportado("la pieza tiene sub_zonas (subs_zona.py re-quema): no se reproducen en la copia")
        if not (E / "master.ass").exists():
            no_soportado("falta edit/master.ass")
        t_a = time.time()
        TC, EC = preparar(proy, ad, ST, a.edicion_merge, a.job_merge, a.split_json)
        preparado = (TC, EC)
        regenerar_ass(EC, ed_p)
        ev_old, ev_new = eventos_ass(E / "master.ass"), eventos_ass(EC / "master.ass")
        dif = ev_old ^ ev_new
        paso("subtítulos: master.ass rehecho y comparado", t_a)
        if not dif:
            print("   ⓘ el master.ass rehecho es IGUAL al del proyecto: ningún subtítulo cambió, no hay nada que parchear")
            return
        print(f"   {len(ev_old - ev_new)} renglón(es) quitado(s)/cambiado(s) y {len(ev_new - ev_old)} nuevo(s) en master.ass")
        c0 = min(fr(_seg_ass(e[0])) for e in dif)
        c1 = max(fr(_seg_ass(e[1])) for e in dif)
    else:
        c0, c1 = fr(a.desde), fr(a.hasta)
    if c1 <= c0:
        sys.exit("!! hasta ≤ desde")
    r0, r1, F0, F1 = extender(E, c0, c1, N, idr_f, a.capas, leaks, FP, ed_p)
    F0, motivo_ap = ventana_apertura(o_fx["apertura"], F0)   # whip: F0 → 0 dentro del barrido · enfoque: motivo si toca sus cuadros
    c0, c1 = r0, r1       # lo CAMBIADO a propósito (los gates exigen que los bordes de la ventana queden fuera)
    print(f"   cambio pedido → región [{r0}, {r1}) cuadros → ventana segura [{F0}, {F1}) = {(F1 - F0) / FPS:.2f} s de {N / FPS:.2f} s "
          f"({100 * (F1 - F0) / N:.0f} %) · luces {[round(t, 2) for t in leaks]}")
    if a.solo_ventana:
        if max(gaps) > 31:
            print(f"   ⓘ el entregable tiene GOP irregular (máx {max(gaps)} cuadros entre IDR): la corrida real lo re-exporta con GOP "
                  f"de 30 y la ventana sale MÁS ANGOSTA que esta (los bordes se ajustan a cuadros clave)")
        return
    if ap_agresiva and F0 < 12:
        no_soportado("la ventana toca los primeros 0,4 s (apertura agresiva zoom-out + blur: pre-paso de todo el archivo)")
    if motivo_ap:
        no_soportado(motivo_ap)
    rot = ed_p.get("rotulos")
    if rot:
        rl = rot if isinstance(rot, list) else [rot]
        if any(isinstance(r, dict) and fr(float(r.get("desde", 0))) < F1 and fr(float(r.get("hasta", N / FPS))) > F0 for r in rl) \
                or not all(isinstance(r, dict) for r in rl):
            no_soportado(f"la ventana [{F0},{F1}) pisa los rótulos (rotulo_dia.py) de la pieza: no se reproducen en la ventana")
    cart = carteles_de(ed_p)
    car_ven = [c for c in cart if fr(c["desde"]) < F1 and fr(c["hasta"] if c["hasta"] is not None else N / FPS) > F0]
    # (01-11) el cartel que MIDE la cabeza (sin --tapar-cabeza) ya no es NO SOPORTADO: `etapa_carteles` va en MODO ABSOLUTO
    if any(cartel_mide(c) for c in car_ven) and not any((E / n).exists() for n in ("av_nosubs_prebroll.mp4", "video_concat.mp4")):
        no_soportado("el cartel de la ventana mide el pelo/mentón en el a-roll y la pieza no tiene edit/av_nosubs_prebroll.mp4 "
                     "ni video_concat.mp4")
    if a.capas in ("video", "todo") and not a.audio_remix:
        for sb in (rd(E / "_sonido_broll.json", {}).get("sonidos") or []):
            if fr(sb.get("t0", 0)) < F1 and fr(sb.get("t1", 0)) > F0:
                no_soportado(f"la ventana cruza el sonido propio de un b-roll ({sb.get('clip')} {sb.get('t0')}-{sb.get('t1')} s, "
                             f"sonido_broll.py): el audio cambiaría y el parche copia el audio del entregable")
    cj = E.parent / "cards" / "cards.json"
    if cj.exists():
        for k in (rd(cj, {}).get("cards") or []):
            if fr(k.get("t0", 0)) < F1 and fr(k.get("t1", 0)) > F0:
                no_soportado("la ventana pisa una card de comentario (cards_escalonadas.py) pegada sobre el entregable")
    if a.capas in ("video", "todo") and (rd(E / "_remotion" / "props.json", {}).get("base") or "av_nosubs.mp4") != "av_nosubs.mp4":
        # (08-10) ANTES de renderizar: la misma condición que se chequeaba después de la capa (ad6: 50 s gastados para llegar acá)
        no_soportado("pieza con presets «detrás» + cambio de video: la base `av_nosubs_detras.mp4` se compone con el video (ruta completa)")
    if a.capas in ("video", "todo"):
        bad = [(x, y, t) for x, y, t in tramos_video(E) if (t.startswith(("zoom", "compose", "extra")) and x < F1 and y > F0)]
        if bad:
            # (08-10) también con `todo`: la capa video re-compone TODOS los cuadros de la ventana con split_aroll, que no conoce
            # el zoom / la pantalla verde / el cutaway compuestos aparte → se pierden, y los gates sólo miran los bordes
            # (ad4 11,0-19,1: la ventana creció a 150-788 por los presets y entró en el fondo verde 0-159 → 11,7 dB en el borde).
            no_soportado(f"con la capa {a.capas} la ventana cruza {bad[:3]} (zoom / pantalla verde / cutaway compuestos aparte con marco_pip/insert_*)")
    paso("ventana segura", t0)

    # ── copia de trabajo + el cambio
    t0 = time.time()
    TC, EC = preparado or preparar(proy, ad, ST, a.edicion_merge, a.job_merge, a.split_json)
    paso("copia de trabajo", t0)

    # ── capa video: AV ventana (planos) → empalme al av_nosubs
    av_old = E / "av_nosubs.mp4"
    av_new = av_old
    A0, A1 = max(0, c0 - 3), c1 + 3
    if a.capas in ("video", "todo") and (EC / "split.json").exists():
        t0 = time.time()
        d_av, au_av = VA.leer_au(av_old)
        idr_av = VA.idr(au_av)
        tr = [(x, y) for x, y, t in tramos_video(EC) if t.startswith(("plano", "placa"))]
        for _ in range(40):
            n0, n1 = A0, A1
            A0 = max([i for i in idr_av if i <= A0] or [0]); A1 = min([i for i in idr_av + [len(au_av)] if i >= A1])
            for x, y in tr:
                if x < A0 < y: A0 = x
                if y > A1 > x: A1 = y
            if (n0, n1) == (A0, A1):
                break
        print(f"   AV: ventana [{A0}, {A1}) (cuadros clave del av_nosubs {A1 - A0} cuadros)")
        avw = WK / "av_ventana.mp4"
        run([PY_CV2, str(EDIC / "scripts" / "componer" / "split_aroll.py"), str(EC), "--ventana", str(A0), str(A1), "--salida", str(avw)])
        # el av_nosubs del proyecto quedó re-codificado por el último paso (zoom: libx264 medium crf 16): la ventana se
        # re-codifica igual (mismo SPS) para poder empalmar por paquetes
        inf_av, enc_av = codificador(av_old)
        avw2 = WK / "av_ventana_enc.mp4"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(avw), "-an", *(["-vf", tags_vf(inf_av)] if tags_vf(inf_av) else []), *enc_av, "-frames:v", str(A1 - A0), str(avw2)])
        av_new = ST / "av_nosubs_parchado.mp4"
        VA.empalmar(av_old, avw2, A0, A1, av_old, av_new)
        os.link(av_new, EC / "av_nosubs.mp4") if not (EC / "av_nosubs.mp4").exists() else None
        if (EC / "av_nosubs.mp4").samefile(av_old):      # el enlace de lectura apuntaba al original: se reemplaza por el nuevo
            (EC / "av_nosubs.mp4").unlink(); os.link(av_new, EC / "av_nosubs.mp4")
        paso("video: planos + empalme del av_nosubs", t0)
    elif (EC / "av_nosubs.mp4").exists():
        pass

    # ── capa texto (Remotion) + resto ASS → ventana del subs
    t0 = time.time()
    estilo = (ed_p.get("estilo") or "").lower()
    inf, enc = codificador(final_old, parse_fx(ed_p.get("fx"))["crf"])
    global TAGS_VF
    TAGS_VF = tags_vf(inf)
    props0 =rd(E / "_remotion" / "props.json", {})
    capa = None
    base_name = props0.get("base") or "av_nosubs.mp4"
    v_txt = WK / "ventana_texto.mp4"
    con_capa = estilo in ("ugc-dinamico", "robles") and (ed_p.get("motor") or "remotion") != "ass"
    # (08-10) El formato de la capa del render completo original (ProRes si había ≥ 4 GB libres, si no VP8) no queda registrado:
    # ad4 (ProRes) con capa VP8 daba PSNR 36,4 en el solape (rojo); con ProRes, 40,4. Sin `REMOTION_CAPA` se prueba ProRes (rápido,
    # ~12 s) y, si su solape no llega a 39 dB, también VP8 y se queda el que más se parece al entregable.
    formatos = [os.environ["REMOTION_CAPA"]] if os.environ.get("REMOTION_CAPA") else (["prores", "vp8"] if con_capa else [None])
    # (08-10) capa GUARDADA del render completo (FFV1 sin pérdida) si el props actual es idéntico → sin Remotion
    guardada, g_meta = None, None
    if con_capa and not a.sin_capa_guardada:
        guardada, g_meta = capa_guardada_vigente(E, TC, EC, ad)
        if guardada is None:
            print(f"   · capa guardada: no se usa ({g_meta})")
        else:
            formatos = ["guardada"]
            print(f"   · capa guardada: se usa {guardada.name} (formato original {g_meta.get('formato_original')}, sha del props idéntico)", flush=True)
    capa_origen = "guardada" if guardada else ("renderizada" if con_capa else "sin_capa")
    t_capa = 0.0
    mejor = None
    for fmt in formatos:
        capa = None
        base_name = props0.get("base") or "av_nosubs.mp4"
        if con_capa and fmt == "guardada":
            capa = guardada
            base_name = g_meta.get("base") or base_name
            paso("texto: capa guardada (sin Remotion)", t0)
        elif con_capa:
            t_cr = time.time()
            capa = render_capa(TC, EC, ad, F0, F1, None, fmt)
            t_capa += time.time() - t_cr
            props1 = rd(EC / "_remotion" / "props.json", {})
            base_name = props1.get("base") or base_name
            paso(f"texto: capa Remotion de la ventana ({fmt})", t0)
        base = EC / base_name
        if base_name != "av_nosubs.mp4" and a.capas in ("video", "todo") and av_new != av_old:
            no_soportado("pieza con presets «detrás» + cambio de video: la base `av_nosubs_detras.mp4` se compone con el video (ruta completa)")
        if not base.exists():
            base = EC / "av_nosubs.mp4"
        t0 = time.time()
        v_try = WK / f"ventana_texto_{fmt}.mp4"
        if sec:
            # 01-11: base SIN subtítulos [F0,F1) sin pérdida (el sub se quema DESPUÉS del cartel, `etapa_sub_encima`)
            _sin_perdida(SEC.base_sin_subs(EC), v_try, f"trim=start_frame={F0}:end_frame={F1},setpts=PTS-STARTPTS,format=yuv420p", F1 - F0)
        else:
            etapa_texto(EC, base, capa, F0, F1, enc, v_try, recorte=(fmt == "guardada"))
        paso("texto: composición de la ventana", t0)
        if len(formatos) == 1:
            mejor = (0.0, v_try, fmt)
            break
        # se compara DESPUÉS de apertura + fx (la ventana sola, antes del fx, da ~27 dB contra el entregable en ambos formatos)
        v_try_ap = WK / f"ventana_ap_{fmt}.mp4"
        v_try_c = etapa_carteles(EC, v_try, F0, F1, cart, N, WK)[0] if car_ven else v_try
        if ap_agresiva:
            etapa_apertura(v_try_c, v_try_ap)
        elif ap_whip or ap_enfoque:
            etapa_whip(v_try_c, F0, FP, o_fx["crf"], v_try_ap)
        else:
            v_try_ap = v_try_c
        v_try_fx = WK / f"ventana_fx_{fmt}.mp4"
        etapa_fx(v_try_ap, F0, F1, leaks, FP, enc, v_try_fx, F1 - F0)
        p = psnr_bordes(v_try_fx, final_old, F0, F1)
        print(f"   · capa {fmt}: PSNR de los bordes de la ventana contra el entregable = {p:.2f} dB", flush=True)
        if mejor is None or p > mejor[0] + 0.5:      # empate (≤ 0,5 dB) → se queda el primero (ProRes, el rápido)
            mejor = (p, v_try, fmt)
        if p >= 39.0:
            break
        t0 = time.time()
    shutil.copy2(mejor[1], v_txt)
    print(f"   · capa elegida: {mejor[2]}", flush=True)

    # ── fx (luces) + codificado igual al entregable
    t0 = time.time()
    v_fx = WK / "ventana_fx.mp4"
    v_ap = WK / "ventana_ap.mp4"
    n_car = 0
    if car_ven:         # (19-10) los carteles de la ventana van ANTES del fx, como en editar.py (subs → cartel → fx)
        v_txt, n_car = etapa_carteles(EC, v_txt, F0, F1, cart, N, WK)
        paso(f"cartel: {n_car} pasada(s) sobre la ventana", t0)
        t0 = time.time()
    if sec:             # 01-11: el sub ENCIMA del cartel (= sub_encima_cartel.py al final del paso cartel)
        v_sub = WK / "ventana_sub_encima.mp4"
        etapa_sub_encima(EC, v_txt, F0, F1 - F0, SEC.crf_job(EC), v_sub)
        v_txt = v_sub
        paso(f"sub encima del cartel (master.ass, venc({SEC.crf_job(EC)}))", t0)
        t0 = time.time()
    if ap_agresiva:
        etapa_apertura(v_txt, v_ap)
    elif ap_whip or ap_enfoque:
        etapa_whip(v_txt, F0, FP, o_fx["crf"], v_ap)
        paso(f"apertura {o_fx['apertura']} ({'barrido' if F0 == 0 else 'sólo la pasada de codificación'})", t0)
        t0 = time.time()
    else:
        v_ap = v_txt
    n_luces = etapa_fx(v_ap, F0, F1, leaks, FP, enc, v_fx, N)
    paso(f"fx: {n_luces} luz/luces", t0)
    # ── audio
    t0 = time.time()
    aud = WK / "audio.m4a"
    if a.audio_remix:
        audio_entero(av_new, ffdur(final_old, "v:0"), aud)
        paso("audio re-mezclado entero (legado)", t0)
    else:
        # (19-10) una corrección de IMAGEN no cambia el audio: se COPIAN los paquetes AAC del entregable anterior (bit a bit;
        # incluye música, sonido_broll, whoosh y lo que se haya pegado después). Antes se re-mezclaba desde el av_nosubs y se
        # perdía todo lo que `fx` agrega (sonido de b-roll, bell). Ver `sonido_toca_ventana` (b-roll con audio propio).
        run(["ffmpeg", "-y", "-v", "error", "-i", str(final_old), "-vn", "-c:a", "copy", str(aud)])
        paso("audio copiado del entregable anterior", t0)
    # ── empalme final
    t0 = time.time()
    out = ST / "final_parchado.mp4"
    if a.prueba_negativa == "corrimiento":
        # rompe A PROPÓSITO: la ventana sale con un cuadro de menos al principio (corrida 1 cuadro) y se repite el último
        neg = WK / "ventana_corrida.mp4"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(v_fx), "-vf", f"select='gte(n\\,1)',setpts=N/(30*TB),tpad=stop=1:stop_mode=clone",
             "-frames:v", str(F1 - F0), *enc, "-an", str(neg)])
        v_fx = neg
    if a.prueba_negativa == "musica":
        # rompe A PROPÓSITO: 200 ms de salto en la música (el audio entero con un hueco de 200 ms a mitad)
        neg = WK / "audio_roto.m4a"
        D = ffdur(final_old, "v:0")
        run(["ffmpeg", "-y", "-v", "error", "-i", str(aud), "-filter_complex",
             f"[0:a]atrim=0:{D / 2:.3f},asetpts=PTS-STARTPTS[x];[0:a]atrim={D / 2 + 0.2:.3f},asetpts=PTS-STARTPTS[y];"
             f"[x][y]concat=n=2:v=0:a=1,apad=whole_dur={D:.3f}[a]", "-map", "[a]", "-c:a", "aac", "-b:a", "192k", "-t", f"{D:.3f}", str(neg)])
        aud = neg
    VA.empalmar(final_old, v_fx, F0, F1, aud, out)
    paso("empalme sin recodificar el resto", t0)

    # ── gates
    t0 = time.time()
    cmd = [sys.executable, str(EDIC / "scripts" / "verificar" / "parche_integridad.py"), "--viejo", str(final_old), "--nuevo", str(out),
           "--ventana", str(F0), str(F1), "--cambio", str(c0), str(c1), "--edit", str(E), "--av", str(av_new), "--musica-offset", "auto",
           "--psnr-solape", str(a.psnr_solape)]
    if not a.audio_remix:
        cmd += ["--audio-copiado"]
    if "sinmusica" in final_orig.stem.lower():       # FOUNDER: entregable con la voz FV4 sola (final_sinmusica.py)
        cmd += ["--sin-musica"]
    if not rd(E / "job.json", {}).get("music") and ed_p.get("music"):
        mus = Path(ed_p["music"]) if Path(ed_p["music"]).is_absolute() else EDIC / "MUSIC" / ed_p["music"]
        cmd += ["--musica", str(mus)]
    if (E / "split.json").exists() and (E / "av_nosubs_prebroll.mp4").exists():
        rel = proy.relative_to(DL).as_posix() if proy.is_relative_to(DL) else str(proy)
        cmd += ["--bordes", rel, ad, "--base", str(E / "av_nosubs_prebroll.mp4")]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(r.stdout[-6000:]); print(r.stderr[-800:])
    paso("gates de integridad", t0)
    # salida completa + qué control falló, para no pagar otra corrida de 3-5 min sólo para saber POR QUÉ salió rojo (08-10)
    (ST / "_parche_gates.log").write_text(r.stdout + "\n" + r.stderr, encoding="utf-8")
    rojos = [ln.strip()[4:].strip() for ln in r.stdout.splitlines() if ln.strip().startswith("ROJO ")]
    if r.returncode and not rojos:
        rojos = [(r.stderr.strip().splitlines() or ["parche_integridad salió con error, ver _parche_gates.log"])[-1][:300]]
    (ST / "_parche.json").write_text(json.dumps({"ventana": [F0, F1], "cambio": [c0, c1], "capas": a.capas, "gates_verdes": r.returncode == 0,
                                                 "rojos": rojos, "capa_formato": mejor[2],
                                                 "capa": capa_origen, "capa_remotion_s": round(t_capa, 1),
                                                 "viejo": str(final_old), "original": str(final_orig),
                                                 "tiempos_s": TIEMPOS}, indent=1), encoding="utf-8")
    print(f"== TOTAL {time.time() - T_INI:.0f} s · ventana {(F1 - F0) / FPS:.2f} s de {N / FPS:.2f} s · resultado {out}")
    if a.prueba_negativa:
        print(f"== PRUEBA NEGATIVA ({a.prueba_negativa}): los gates dieron {'ROJO (correcto)' if r.returncode else 'VERDE (¡LOS GATES NO ATRAPARON LA FALLA!)'}")
        sys.exit(0 if r.returncode else 2)
    if r.returncode:
        sys.exit("!! gates en ROJO: el parche NO se aplica")
    if a.aplicar:
        # respaldos DENTRO de edit/ (nunca junto al entregable): el original entregado y la base de comparación del parche
        # (= el entregable con GOP de 1 s, que es contra lo que se mide fuera de la ventana); `edit/_parche.json` hace que
        # `cierre_pieza.py` corra `parche_integridad` sobre el entregable nuevo
        shutil.copy2(final_orig, E / "_parche_original.mp4")
        shutil.copy2(final_old, E / "_parche_prev.mp4")
        if a.entregar_como:
            # (19-10) «lo entregado no se pisa»: la versión nueva va a un archivo NUEVO; el anterior queda como está
            dest = Path(a.entregar_como)
            if dest.exists():
                sys.exit(f"!! --entregar-como: {dest} ya existe (no se pisa)")
            shutil.copy2(out, dest)
            final_orig = dest
        else:
            shutil.copy2(out, final_orig)
        if a.auto_subs and (EC / "master.ass").exists():
            shutil.copy2(E / "master.ass", E / "master.ass.pre_parche")
            shutil.copy2(EC / "master.ass", E / "master.ass")
        if av_new != av_old:
            shutil.copy2(av_old, E / "_parche_av_nosubs_prev.mp4"); shutil.copy2(av_new, av_old)
        for f, nom in ((EC / "split.json", "split.json"), (EC / "job.json", "job.json")):
            if f.exists() and (a.split_json if nom == "split.json" else a.job_merge):
                shutil.copy2(f, E / nom)
        if orden_parche and SEC.orden_en_disco(E) != orden_parche:
            # 01-11 15:1x: `true`/`false` explícito CAMBIÓ el orden de capas del entregable → queda escrito en la marca, así las
            # correcciones que vengan (editar.py, otro parche, el gate) conservan ESTE orden aunque después se borre la clave
            (E / SEC.MARCA).write_text(json.dumps({"orden": orden_parche, "por": "parche_ventana"}, ensure_ascii=False), encoding="utf-8")
            print(f"   orden de capas del entregable → {orden_parche} (marca {SEC.MARCA})")
        meta = json.loads((ST / "_parche.json").read_text(encoding="utf-8"))
        meta["viejo"] = str(E / "_parche_prev.mp4")
        (E / "_parche.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
        print(f"   aplicado → {final_orig}. respaldos en {E} (_parche_original.mp4, _parche_prev.mp4). "
              f"Falta: `python scripts/verificar/cierre_pieza.py` (corre parche_integridad) y la lectura de coherencia del habla si tocaste texto")
        if (E / "spine_fv4.wav").exists() and "sinmusica" not in final_orig.stem.lower():
            # 01-11 FOUNDER: el completo (`hook_mas_cuerpo.py`) parte de edit/final_sinmusica.mp4 = remux del entregable + FV4: sin
            # rehacerlo, el completo saldría con el hook VIEJO (o frenaría por «final_sinmusica MÁS VIEJO»)
            r2 = subprocess.run([sys.executable, str(EDIC / "scripts" / "componer" / "final_sinmusica.py"), str(proy), ad,
                                 "--out", str(final_orig), "--forzar"], capture_output=True, text=True, encoding="utf-8", errors="replace")
            print((r2.stdout or "").strip()[-400:] or f"   final_sinmusica rc {r2.returncode}")
            print(f"   FOUNDER: falta el completo → python scripts/componer/hook_mas_cuerpo.py {proy.name} {ad} --cuerpo <CUERPO> "
                  f"(--out-dir NUEVA si lo anterior ya se entregó)")


if __name__ == "__main__":
    main()
