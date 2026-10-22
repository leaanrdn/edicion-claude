"""hook_pip_founder.py — el HOOK del FOUNDER con la persona CHICA en una esquina sobre un fondo.

Nació con FOUNDER ALEJO (2026-09-24): Alejo no está en croma, así que se matea con `matte_pip.py`
(rembg) y se compone como PIP abajo-izquierda sobre un fondo. Mientras no estén las imágenes del
fondo rotativo, el fondo es PROVISORIO (gris-azulado oscuro liso). Matte con `isnet-general-use`: `u2net_human_seg`
dejaba pegada la viga del techo y la silla detrás de la cabeza: el matte queda
cacheado y cuando lleguen las imágenes sólo se re-compone.

    python scripts/componer/hook_pip_founder.py <adhN/edit>

Lee `<edit>/compose.json`:
  matte   : lo de `matte_pip.py` (src, crop, modelo, escala) — se corre antes, aparte
  pip     : {alto: 0.33, x: 0, abajo: 0}  ESTÁNDAR (10-10): 33 % del alto 1920; pegado al piso y a la izquierda
            (viejo: `ancho` = fracción del ancho 1080; sin alto ni ancho = 0.55 del ancho)
  cadencia: 1.09  (tope de la casa para hooks; se aplica a video y voz, y escala los tiempos)
  fondos  : [{img, t1}, …] u [{clip, t1, in}, …] OPCIONAL — el fondo rotativo, cada tramo hasta t1
            (tiempo de SALIDA, ya con la cadencia). `img` = foto (se hace loop); `clip` = ruta
            relativa a `Downloads/BANCO CLIPS MENTRA LABS/` de un b-roll (se recorta `in`→`in+dur`,
            sin loop, a su propia velocidad — no lleva cadencia, es una capa muda aparte). Sin
            `fondos` va el provisorio. No se pueden mezclar `img` y `clip` en el mismo item.
            `"modo":"orig"` (sin `clip`/`img`, 2026-09-25): SIN matte ni fondo — el cuadro
            ORIGINAL completo tal cual (ni recortado, ni con la máscara), para un tramo donde
            se agrega otra cosa encima (p.ej. cards de comentarios) y Alejo va en su plano real.
  mv      : MarginV de los subs del hook (default 890, el mismo del cuerpo split)
Escribe `<edit>/../pip/` como carpeta de subs: job.json (copia con mv), timeline.json (tiempos
divididos por la cadencia) y av_nosubs.mp4. Después: `subs.py <edit>/../pip/job.json`.
"""
import json, math, subprocess, sys
from pathlib import Path

BANCO = Path.home() / "Downloads" / "BANCO CLIPS MENTRA LABS"
EDIT = Path(sys.argv[1]).resolve()
C = json.load(open(EDIT / "compose.json", encoding="utf-8"))
M, P = C["matte"], C.get("pip", {})
SRC = EDIT / M.get("src", "av_nosubs.mp4")
MATTE = EDIT / "_compose" / "matte.mp4"
cx, cy, cw, ch = M["crop"]
W, H = 1080, 1920
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
from pip_estandar import hook_pip_tam
pw, ph = hook_pip_tam(P, cw, ch, W, H)   # `"alto": 0.33` = estándar pip de esquina (Leandro 10-10)
px, py = P.get("x", 0), H - ph - P.get("abajo", 0)
fac = C.get("cadencia", 1.0)
OUT = EDIT.parent / "pip"; OUT.mkdir(exist_ok=True)

inputs = ["-i", str(SRC), "-i", str(MATTE)]
fondos = C.get("fondos")
if fondos:
    # cada fondo (imagen en loop, o b-roll recortado) como entrada, recortado a su tramo, y concatenados.
    # "modo":"orig" (2026-09-25, FOUNDER lejo1 cards de mensajes): SIN matte ni fondo — el propio
    # cuadro original completo (v0, ya con la cadencia) hace de "bg" en ese tramo; no consume input
    # nuevo, así que el índice de los que sí abren archivo (idx) se lleva aparte de k.
    # ⛔ (2026-09-27) El tramo orig NO puede depender sólo del bg: `trim`+`fps=30` le come el ÚLTIMO
    # cuadro (lejo1: 129 en vez de 130), el concat corre el b-roll siguiente 1 cuadro antes, y ese
    # cuadro de borde quedaba SIN persona (la ventana full arranca en t1). Por eso el cuadro original
    # se pinta ADEMÁS encima, con su propia ventana `orig` en el reloj de salida ([v0x], abajo).
    # ⛔ (2026-09-27) Y cada tramo de fondo se corta por CUADROS EXACTOS, no por segundos: con
    # `trim=duration` cada tramo perdía ~1 cuadro, el concat se ADELANTABA y el fondo siguiente entraba
    # antes que su ventana de persona (lejo4 7,033 s: fondo 3D con Alejo todavía en PIP). El cuadro i
    # (t=i/30) va en el tramo [t0,t1) → cuadros = ceil(t1·30) − ceil(t0·30), con relleno clonado por si
    # el clip trae de menos. `scripts/verificar/cuadro_intruso.py` los caza.
    cuadro = lambda t: math.ceil(t * 30 - 1e-6)
    tiene_orig = any(f.get("modo") == "orig" for f in fondos)
    fc = (f"[0:v]setpts=PTS/{fac},split=3[v0][v0o][v0x];" if tiene_orig
          else f"[0:v]setpts=PTS/{fac}[v0];")
    t0, parts, idx = 0.0, [], 2
    for k, f in enumerate(fondos):
        dur = f["t1"] - t0
        n0, n1 = cuadro(t0), cuadro(f["t1"])
        if f.get("modo") == "orig":
            fc += (f"[v0o]fps=30,trim=start_frame={n0}:end_frame={n1},setpts=PTS-STARTPTS,"
                   f"format=yuv420p[f{k}];")
        else:
            if "clip" in f:
                src = BANCO / f["clip"]
                inputs += ["-ss", f"{f.get('in', 0):.3f}", "-t", f"{dur + 0.2:.3f}", "-i", str(src)]
            else:
                inputs += ["-loop", "1", "-t", f"{dur + 0.2:.3f}", "-i", str((EDIT / f["img"]).resolve())]
            fc += (f"[{idx}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                   f"setsar=1,fps=30,format=yuv420p,tpad=stop_mode=clone:stop=6,"
                   f"trim=end_frame={n1 - n0},setpts=PTS-STARTPTS[f{k}];")
            idx += 1
        parts.append(f"[f{k}]"); t0 = f["t1"]
    fc += "".join(parts) + f"concat=n={len(parts)}:v=1:a=0[bg];"
else:
    # provisorio NEUTRO: el propio cuadro desenfocado deja su cara fantasma detrás del PIP
    inputs += ["-f", "lavfi", "-i", f"color=c=0x2a2f3a:s={W}x{H}:r=30"]
    fc = f"[2:v]vignette=PI/3,format=yuv420p[bg];[0:v]setpts=PTS/{fac}[v0];"
# modo por tramo (Leandro 2026-09-24): "pip" = chico en la esquina · "full" = a su tamaño y lugar
# original, pero igual recortado sobre la imagen. Sin `modo` todo va pip.
def ventanas(modo):
    t0, w = 0.0, []
    for f in fondos or [{"t1": 1e9}]:
        if f.get("modo", "pip") == modo: w.append(f"between(t,{t0:.3f},{f['t1'] - 0.001:.3f})")
        t0 = f["t1"]
    return "+".join(w) or "0"
fc += (f"[v0]crop={cw}:{ch}:{cx}:{cy}[fg];[1:v]setpts=PTS/{fac},format=gray[m];"
       f"[fg][m]alphamerge,split[fa][fb];[fa]scale={pw}:{ph}[pip];"
       f"[bg][pip]overlay={px}:{py}:shortest=1:enable='{ventanas('pip')}'[v1];"
       f"[v1][fb]overlay={cx}:{cy}:shortest=1:enable='{ventanas('full')}',format=yuv420p[v2];"
       f"[0:a]atempo={fac}[a];")
fc += (f"[v2][v0x]overlay=0:0:shortest=1:enable='{ventanas('orig')}',format=yuv420p[v]"
       if fondos and tiene_orig else "[v2]null[v]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
                "-r", "30", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-c:a", "aac", "-b:a", "192k",
                str(OUT / "av_nosubs.mp4")], check=True)
# gate (2026-09-27): ningún cuadro suelto en los cambios de tramo (persona que desaparece, fondo que
# entra antes). Corta acá, antes de subs/zonas/cards — IMPREVISTOS.md §1.
if subprocess.run([sys.executable, str(Path(__file__).parents[1] / "verificar" / "cuadro_intruso.py"),
                   str(OUT / "av_nosubs.mp4")]).returncode:
    sys.exit("!! hook_pip_founder: CUADRO INTRUSO en av_nosubs — no seguir con subs")

# timeline y job de la capa de subs: mismos datos, tiempos / cadencia
tl = json.load(open(EDIT / "timeline.json", encoding="utf-8"))
for w in tl["words"]:
    w["s"], w["e"] = round(w["s"] / fac, 3), round(w["e"] / fac, 3)
for t in tl["takes"]:
    t["out0"], t["out1"] = round(t["out0"] / fac, 3), round(t["out1"] / fac, 3)
tl["out_end"] = round(tl["out_end"] / fac, 3)
json.dump(tl, open(OUT / "timeline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
job = json.load(open(EDIT / "job.json", encoding="utf-8"))
job["mv"] = C.get("mv", 890)
# ⛔ 27-09 (Leandro: el cambio de encuadre va en una minipausa y el sub cambia a la vez): los límites donde el
# sub cambia de lugar (pip ↔ full/orig) van a `cortes_forzados` → subs.py abre un cartel NUEVO en esa palabra.
# Los límites se ponen en una minipausa con `alinear_modos_a_subs.py` ANTES de este script.
_fs = fondos or []
job["cortes_forzados"] = [f["t1"] for a_, f in enumerate(_fs[:-1])
                          if (f.get("modo", "pip") == "pip") != (_fs[a_ + 1].get("modo", "pip") == "pip")]
json.dump(job, open(OUT / "job.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ⛔ REGLA DURA (Leandro 2026-09-25): el sub JAMÁS sobre cabeza/cuello. Se DERIVA del modo del
# tramo — no se elige a mano cada vez (eso es lo que hizo que lejo2-7 quedaran con el sub por
# defecto ENCIMA de la cara: sólo lejo1 había recibido el subs_zona a mano, y aun así sólo en
# orig/full, nunca en pip). "pip" (persona achicada en la esquina) -> CENTRADO en pantalla;
# "full"/"orig" (persona a su tamaño, sin achicar) -> ABAJO, debajo del cuello.
# Medido sobre los 7 hooks FOUNDER ALEJO (haar + grilla manual, 2026-09-25): en full/orig el
# mentón cae en y~1180-1230 y el cuello/collar en ~1260-1360 -> mv=890 (y=1030, el default del
# cuerpo/split) caía ENCIMA de la cara. y=1400 deja ~140-220 px de margen bajo el collar
# (22-10, T1: ya NO hay piso de safe zone y<=1460; el borde es y=1920). En pip la persona ocupa sólo la esquina abajo-izq
# (py=1062 con pip 55%): "centrado" es el centro de PANTALLA (960), muy por encima del techo del
# PIP (no cruza el PIP con ningún alto de caja razonable, el ancla \an2 sólo crece hacia arriba).
Y_POR_MODO = {"pip": 960, "full": 1400, "orig": 1400}
zonas, t0z = [], 0.0
# ⛔ override POR TRAMO (27-09, lejo6): el karaoke `kbold` es ~226 px de alto y, en un `full` con la
# persona baja, a y=1400 su borde de arriba entra al cuello (medido −45 px con sub_vs_cabeza_pip). La
# regla ya decide: persona a su tamaño → sub ABAJO (sin piso de zona segura, 22-10); si igual no entra, se ACHICA el sub.
# En `compose.json`, por fondo: "sub_y": <y medido bajo el cuello> y/o "sub_escala": 90 (% de \fscx/\fscy). Se mide
# después con `scripts/verificar/sub_vs_cabeza_pip.py`; nunca se sube el sub sobre la persona.
for f in (fondos or []):
    z = [t0z, f["t1"], f.get("sub_y", Y_POR_MODO.get(f.get("modo", "pip"), 960))]
    if f.get("sub_escala"):
        z.append(int(f["sub_escala"]))
    zonas.append(z)
    t0z = f["t1"]
if zonas:
    json.dump(zonas, open(OUT / "zonas_sub.json", "w", encoding="utf-8"), indent=1)

print(f"OK -> {OUT/'av_nosubs.mp4'}  pip {pw}x{ph} en ({px},{py}) · cadencia {fac}× · "
      f"fondo {'rotativo' if fondos else 'PROVISORIO'}")
if zonas:
    print(f"zonas_sub.json escrito ({len(zonas)} tramos) -> subs.py {OUT/'job.json'} y DESPUÉS "
          f"scripts/componer/aplicar_zonas_pip.py {OUT} (mv por MODO, default — no elegir a mano)")
