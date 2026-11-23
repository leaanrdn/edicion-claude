# -*- coding: utf-8 -*-
"""test_subs_opt_in.py — (17-11, XCEPTION P2b SUBS-OPT-IN) claves OPCIONALES nuevas de subs.py; sin ellas, master.ass byte a byte igual.

Pedido (CATALOGO-Y-PLAN § D.2 P2b):
  1. `colores_zonas` [[t0, t1, color]] — color del sub por TRAMO (mismo mecanismo que `mv_zonas`: la 1.ª zona que contiene el
     arranque de la palabra manda). Precedencia: `palabras_estilo.color` > `colores` > zona; la activa del karaoke manda.
  2. `mx_zonas` (centro X por tramo) — YA EXISTE: 4.º elemento de `mv_zonas` [t0, t1, mv, x] + `sub_x` global (V4 11-10). Se
     CONFIRMA acá, no se duplica.
  3. `karaoke_escala` (true = 1,45 · número 1,05-2) — la palabra activa del karaoke crece ×k SIN REFLOW: cada palabra reserva el
     ancho que tiene activa (clones invisibles a los lados), las demás no se mueven, la línea base es la del sub estándar y el
     cartel sigue en UN renglón (el ancho reservado entra en la medida que lo parte).
  4. `palabras_estilo[].tracking_pct` — interletra de ESA palabra con la convención de P12 (`presets_texto._px_trk`: % del em de
     la fuente a \\fs; `{\\fsp P}palabr{\\fsp base}a`: vuelve al tracking base ANTES de la última letra).
  5. Itálicas: «Poppins BoldItalic» con Poppins-Bold también en `edit/fonts` salía DERECHA (faltaba `\\i1`). Se mide la
     inclinación de la palabra contra la itálica SOLA y la derecha SOLA (mismo libass).
Regla 17-11: color y escala se anclan a lo que se DICE (la palabra/el tramo los nombra quien edita); estas claves no tienen
parámetro de densidad ni cadencia.

Golden: sin las claves nuevas, master.ass byte a byte igual al de `_viejos/subs.antes-xc-p2b-1711.py` (job sintético en varios
estilos + piezas entregadas COPIADAS a %TEMP%; nunca se escribe en la pieza).

Forma copiada de test_fuentes_banco.py (job sintético: video negro + timeline + job, subs.py de la skill con SUBS_SIN_QUEMAR=1)
y los cuadros se renderizan con el mismo libass del quemado (ffmpeg `ass=` + fontsdir = edit/fonts).

Uso: PYTHONIOENCODING=utf-8 python -P -X utf8 scripts/verificar/test_subs_opt_in.py   (rc 0 = verde)
     EDICION_AROLL=<copia de la skill> para probar una copia · --sin-reales salta el golden de piezas entregadas."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from fontTools.ttLib import TTFont

REPO = Path(__file__).resolve().parents[2]
FONTS = REPO / "fonts"
SKILL = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll")
VIEJO = Path.home() / ".claude" / "skills" / "edicion-aroll" / "_viejos" / "subs.antes-xc-p2b-1711.py"
DL = Path.home() / "Downloads"
REALES = [DL / "H77" / "ad1", DL / "H74" / "ad5", DL / "H75" / "ad2"]   # montserrat2+karaoke+mv_zonas · k-bold «5» · poppins
RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))
T = Path(tempfile.mkdtemp(prefix="test_subs_optin_"))
FPS = 30

# «No es normal.» / «Mentra lo calma.»: sin letras con descendente (la base de la línea se mide con la última fila de tinta)
W = [("No", 0.30, 0.55), ("es", 0.60, 0.80), ("normal.", 0.85, 1.50),
     ("Mentra", 2.30, 2.70), ("lo", 2.75, 2.90), ("calma.", 2.95, 3.50)]
T_PAL = [0.42, 0.70, 1.20]          # mitad de cada palabra del 1.er cartel (karaoke: una activa por cuadro)
VID = T / "negro.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=black:s=1080x1920:r={FPS}:d=4",
                "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "4", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                "-c:a", "aac", str(VID)], check=True)


def correr(nombre, job, skill=SKILL, words=W):
    """job sintético → (rc, salida, master.ass, carpeta edit)."""
    ed = T / nombre / "edit"
    ed.mkdir(parents=True)
    shutil.copy(VID, ed / "av_nosubs.mp4")
    (ed / "timeline.json").write_text(json.dumps({"words": [{"text": w, "s": s, "e": e, "take": 0} for w, s, e in words],
                                                  "out_end": 4.0}), encoding="utf-8")
    (ed / "job.json").write_text(json.dumps(job), encoding="utf-8")
    env = dict(os.environ, SUBS_SIN_QUEMAR="1", PYTHONIOENCODING="utf-8")
    r = subprocess.run([sys.executable, "-P", "-X", "utf8", str(skill / "subs.py"), str(ed / "job.json")], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", cwd=str(ed), env=env)
    a = ed / "master.ass"
    return r.returncode, r.stdout + r.stderr, (a.read_text(encoding="utf-8") if a.exists() else ""), ed


def _e(p):
    return Path(p).as_posix().replace(":", "\\:")


Y0, Y1 = 1100, 1600   # banda del sub (mv 470 → base del renglón en y≈1450)


def cuadros(ass, fontsdir, ts):
    """RGB (n, Y1-Y0, 1080, 3) de los instantes `ts`, con el libass del quemado."""
    ns = sorted({int(round(t * FPS)) for t in ts})
    sel = "+".join(f"eq(n,{n})" for n in ns)
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", f"color=c=black:s=1080x1920:r={FPS}:d={max(ts) + 0.5:.2f}",
                        "-vf", f"ass='{_e(ass)}':fontsdir='{_e(fontsdir)}',select='{sel}',crop=1080:{Y1 - Y0}:0:{Y0}",
                        "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    a = np.frombuffer(r.stdout, np.uint8)
    n = a.size // ((Y1 - Y0) * 1080 * 3)
    a = a[:n * (Y1 - Y0) * 1080 * 3].reshape(n, Y1 - Y0, 1080, 3).astype(int)
    return [a[ns.index(int(round(t * FPS)))] if ns.index(int(round(t * FPS))) < n else None for t in ts]


def blanco(f):  return (f[..., 0] > 200) & (f[..., 1] > 200) & (f[..., 2] > 200)
def amarillo(f): return (f[..., 0] > 200) & (f[..., 1] > 200) & (f[..., 2] < 90)
def naranja(f):  return (f[..., 0] > 200) & (f[..., 1] > 70) & (f[..., 1] < 175) & (f[..., 2] < 90)
def rojo(f):     return (f[..., 0] > 200) & (f[..., 1] < 80) & (f[..., 2] < 80)
def verde(f):    return (f[..., 1] > 200) & (f[..., 0] < 90) & (f[..., 2] < 90)


def caja(m):
    """(x0, x1, y0, y1) de la máscara o None."""
    ys, xs = np.nonzero(m)
    return (int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())) if xs.size else None


def inclinacion(m):
    """corte (shear) que deja los fustes verticales: ≈0 derecha, ≈tan(ángulo) itálica (columna más «afilada» tras enderezar)."""
    ys, xs = np.nonzero(m)
    if xs.size < 200:
        return None
    best = (-1, 0.0)
    for s in np.linspace(-0.4, 0.4, 161):
        xx = np.round(xs + s * (ys - ys.mean())).astype(int)
        h = np.bincount(xx - xx.min()).astype(float)
        sc = (h * h).sum()
        if sc > best[0]:
            best = (sc, s)
    return round(float(best[1]), 3)


def gfs(A):
    m = re.search(r"^Style: Sub,[^,]*,(\d+),", A, re.M)
    return int(m.group(1)) if m else None


def em(ttf):
    """UPM/(winAscent+winDescent): el em de la fuente a \\fs 1 (convención P12 `_px_trk`)."""
    t = TTFont(str(ttf))
    return t["head"].unitsPerEm / (t["OS/2"].usWinAscent + t["OS/2"].usWinDescent)


def ref_inclinacion(ttf, fam, bold, ital, fs, texto):
    """inclinación de `texto` dibujado SÓLO con `ttf` en la carpeta (la itálica sola / la derecha sola)."""
    d = Path(tempfile.mkdtemp(dir=T))
    shutil.copy(ttf, d / Path(ttf).name)
    (d / "r.ass").write_text(
        "[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, "
        "StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: R,{fam},{fs},&H0000FFFF,&H000000FF,&H00000000,&H00000000,{int(bold)},{int(ital)},0,0,100,100,0,0,1,0,0,2,0,0,0,1\n\n"
        "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, Effect, Text\n"
        f"Dialogue: 0,0:00:00.00,0:00:01.00,R,,0,0,,{{\\an2\\pos(540,1450)}}{texto}\n", encoding="utf-8")
    f = cuadros(d / "r.ass", d, [0.1])[0]
    return inclinacion(amarillo(f))


def nombre(ttf):
    n = TTFont(str(ttf))["name"]
    return str(n.getName(1, 3, 1, 0x409)), str(n.getName(2, 3, 1, 0x409) or "").lower().startswith("bold")


# ─────────────────────────────── 1) colores_zonas ───────────────────────────────
rc, out, A, ed = correr("cz", {"estilo": "poppins", "mv": 470, "colores_zonas": [[0.58, 2.31, "#FF0000"]],
                               "colores": [{"s": 0.85, "color": "amarillo"}]})
chk("colores_zonas: subs.py corre", rc == 0, out[-500:])
_nit = [l for l in A.splitlines() if l.startswith("Dialogue: 1,")]
_t1 = next((l for l in _nit if "normal" in l), "")
_t2 = next((l for l in _nit if "Mentra" in l), "")
chk("colores_zonas: «es» (0,60 s, dentro del tramo) va en el color de la zona", "{\\1c&H0000FF&}es{" in _t1, _t1[-160:])
chk("colores_zonas: «No» (0,30 s, antes del tramo) queda blanco", "No" in _t1 and "&}No" not in _t1, _t1[-160:])
chk("colores_zonas: «normal» lleva el de `colores` (manda sobre la zona)", "{\\1c&H00FFFF&}normal{" in _t1, _t1[-160:])
chk("colores_zonas: «Mentra» (2,30 s, la zona termina en 2,31) en la zona; «lo» (2,75) no",
    "{\\1c&H0000FF&}Mentra{" in _t2 and "\\1c&H0000FF&}lo" not in _t2, _t2[-160:])
if rc == 0:
    f = cuadros(ed / "master.ass", ed / "fonts", [0.70])[0]
    chk("colores_zonas: el cuadro tiene la palabra roja (render)", f is not None and rojo(f).sum() > 300, rojo(f).sum() if f is not None else None)
rc, out, A, ed = correr("cz_k", {"estilo": "1", "mv": 470, "colores_zonas": [[0.0, 1.0, "#FF0000"]]})
_ev = [l for l in A.splitlines() if l.startswith("Dialogue: 1,") and "normal" in l]
chk("colores_zonas + karaoke: la ACTIVA va en el color del karaoke (manda), las otras en el de la zona",
    len(_ev) == 3 and "{\\1c&H00FFFF&}No{" in _ev[0] and "{\\1c&H0000FF&}es{" in _ev[0] and "{\\1c&H00FFFF&}es{" in _ev[1],
    [l[-120:] for l in _ev])

# ─────────────────────────────── 2) mx_zonas = mv_zonas[3] (ya existe) ───────────────────────────────
# (XC 17-11, fix 8) la x se limita para que el renglón entre en 0–1080: con x=780 «MENTRA LO CALMA.» (≈636 px) salía 18 px por la
# derecha y ahora queda en 762 → el 2.º tramo va a 740 (entra entero: la x se respeta tal cual); el límite lo mide test_cableado_xc H
rc, out, A, ed = correr("mx", {"estilo": "poppins", "mv_zonas": [[0, 2, 470, 300], [2, 4.5, 470, 740]]})
chk("mx_zonas YA EXISTE (mv_zonas [t0,t1,mv,x]): \\pos(300,1450) en el 1.er tramo y \\pos(740,1450) en el 2.º",
    rc == 0 and "\\pos(300,1450)" in A and "\\pos(740,1450)" in A, out[-300:])

# ─────────────────────────────── 3) karaoke_escala ───────────────────────────────
for est, extra, msk, nom in (("2", {}, naranja, "estilo 2 (Poppins, silueta)"),
                             ("montserrat2", {"karaoke": True, "karaoke_color": "&H00FFFF"}, amarillo, "montserrat2 (tracking −12 %)")):
    rcb, outb, Ab, edb = correr(f"ke_base_{est}", {"estilo": est, "mv": 470, **extra})
    rc, out, A, ed = correr(f"ke_{est}", {"estilo": est, "mv": 470, "karaoke_escala": 1.45, **extra})
    chk(f"karaoke_escala [{nom}]: subs.py corre", rc == 0 and rcb == 0, out[-400:])
    if rc or rcb:
        continue
    fb = cuadros(edb / "master.ass", edb / "fonts", T_PAL)
    fk = cuadros(ed / "master.ass", ed / "fonts", T_PAL)
    # (a) la activa crece ×1,45 contra la MISMA activa sin la clave
    rat = []
    for m in range(3):
        cb, ck = caja(msk(fb[m])), caja(msk(fk[m]))
        rat.append(round((ck[1] - ck[0] + 1) / (cb[1] - cb[0] + 1), 3) if cb and ck else None)
    chk(f"karaoke_escala [{nom}]: la palabra activa ×1,45 (±0,06) en las 3 palabras", all(r and 1.39 <= r <= 1.51 for r in rat), rat)
    # (b) sin reflow: fuera de las palabras activas de cada par de cuadros, cada palabra quieta queda en el MISMO lugar: centroide
    # de luminancia ±0,5 px (libass redondea el avance de cada glifo a 1/64 px: la palabra de 3 tramos vs la activa de 1 deja
    # ~0,1 px de vaivén de antialias; un reflow real son decenas de px) y la tinta casi idéntica (XOR ≤ 3 %).
    def _centroides(f, cols):
        L = f.min(axis=2).astype(float); L[:, ~cols] = 0; L[L < 40] = 0
        cs = np.nonzero(L.any(axis=0))[0]
        if not cs.size:
            return []
        segs, s0, p = [], cs[0], cs[0]
        for c in cs[1:]:
            if c - p > 12:
                segs.append((s0, p)); s0 = c
            p = c
        segs.append((s0, p))
        return [float((L[:, x0:x1 + 1].sum(axis=0) * np.arange(x0, x1 + 1)).sum() / L[:, x0:x1 + 1].sum()) for x0, x1 in segs]
    malos, movs = [], []
    for a in range(3):
        for b in range(a + 1, 3):
            ca, cb_ = caja(msk(fk[a])), caja(msk(fk[b]))
            if not (ca and cb_):
                malos.append((a, b, "sin activa")); continue
            cols = np.ones(1080, bool)
            for c in (ca, cb_):
                cols[max(0, c[0] - 6):c[1] + 7] = False
            wa, wb = blanco(fk[a])[:, cols], blanco(fk[b])[:, cols]
            dif = int((wa ^ wb).sum()); tot = int(wa.sum())
            xa, xb = _centroides(fk[a], cols), _centroides(fk[b], cols)
            mov = max((abs(p - q) for p, q in zip(xa, xb)), default=99) if (xa and len(xa) == len(xb)) else 99
            movs.append(round(mov, 2))
            if tot < 200 or dif > 0.03 * tot or mov > 0.5:
                malos.append((a, b, dif, tot, round(mov, 2)))
    chk(f"karaoke_escala [{nom}]: SIN REFLOW (las palabras quietas no se mueven entre cuadros: máx {max(movs) if movs else '?'} px)",
        not malos, malos)
    # (c) un renglón y la base del renglón = la del sub estándar
    for m in range(3):
        ink = blanco(fk[m]) | msk(fk[m])
        filas = np.nonzero(ink.any(axis=1))[0]
        chk(f"karaoke_escala [{nom}] cuadro {m}: UN renglón (tinta en una sola franja)",
            filas.size and (np.diff(filas).max() if filas.size > 1 else 0) < 8, (filas.min(), filas.max()) if filas.size else None)
        bb = np.nonzero((blanco(fb[m]) | msk(fb[m])).any(axis=1))[0]
        bk = np.nonzero(blanco(fk[m]).any(axis=1))[0]
        chk(f"karaoke_escala [{nom}] cuadro {m}: la base del renglón queda donde el sub estándar (±1 px)",
            bb.size and bk.size and abs(int(bb.max()) - int(bk.max())) <= 1, (int(bb.max()) if bb.size else None, int(bk.max()) if bk.size else None))
    chk(f"karaoke_escala [{nom}]: el tamaño uniforme no cambia (GFS {gfs(Ab)} = {gfs(A)})", gfs(A) == gfs(Ab), (gfs(Ab), gfs(A)))
# palabra larga sola (no entra a ×1,45): el tamaño de la pieza NO se achica; esa activa crece lo que entra y no se sale del cuadro
WL = [("Acostumbrarte", 0.20, 0.70), ("otorrinolaringólogo.", 0.80, 1.60), ("Es", 2.30, 2.50), ("así.", 2.60, 3.20)]
_, _, Ab, edb = correr("ke_larga_base", {"estilo": "2", "mv": 470}, words=WL)
rc, out, A, ed = correr("ke_larga", {"estilo": "2", "mv": 470, "karaoke_escala": True}, words=WL)
fl = cuadros(ed / "master.ass", ed / "fonts", [0.45, 1.2]) if rc == 0 else [None, None]
_tin = [caja(blanco(f) | naranja(f)) if f is not None else None for f in fl]
chk("karaoke_escala con palabra larga: el tamaño uniforme de la pieza no se achica (GFS igual al estándar)",
    rc == 0 and gfs(A) == gfs(Ab), (gfs(Ab), gfs(A), out[-300:]))
chk("karaoke_escala con palabra larga: la activa crece menos y queda dentro del cuadro (tinta entre x 60 y 1020)",
    all(t and t[0] >= 60 and t[1] <= 1020 for t in _tin) and "no entra a" in out, (_tin, out[-200:]))
# k-bold / sin karaoke: la clave se ignora con aviso (salida idéntica)
for est in ("5", "poppins"):
    _, _, A0, _ = correr(f"ke_ign0_{est}", {"estilo": est, "mv": 470})
    rc, out, A1, _ = correr(f"ke_ign1_{est}", {"estilo": est, "mv": 470, "karaoke_escala": True})
    chk(f"karaoke_escala con estilo «{est}» (k-bold / sin karaoke): se ignora con aviso y master.ass idéntico",
        rc == 0 and A0 == A1 and "karaoke_escala" in out, out[-300:])

# ─────────────────────────────── 4) palabras_estilo[].tracking_pct ───────────────────────────────
for est, ttf in (("poppins", FONTS / "Poppins" / "Poppins-Bold.ttf"), ("montserrat2", FONTS / "Montserrat" / "static" / "Montserrat-Bold.ttf")):
    _, _, Ab, edb = correr(f"trk_base_{est}", {"estilo": est, "mv": 470, "palabras_estilo": [{"s": 0.85, "color": "amarillo"}]})
    rc, out, A, ed = correr(f"trk_{est}", {"estilo": est, "mv": 470, "palabras_estilo": [{"s": 0.85, "color": "amarillo", "tracking_pct": 40}]})
    chk(f"tracking por palabra [{est}]: subs.py corre", rc == 0, out[-400:])
    if rc:
        continue
    g = gfs(A)
    P = g * em(ttf) * 40 / 100.0
    base = -12 * g / 100.0 * 0.642 if est == "montserrat2" else 0.0
    Gs = f"{base:.1f}" if est == "montserrat2" else "0"
    nit = [l for l in A.splitlines() if l.startswith("Dialogue: 1,") and "norma" in l]   # «normal» va partida: norma{\fsp…}l
    patron = "\\fsp%.1f}norma{\\fsp%s}l" % (P, Gs)
    chk(f"tracking por palabra [{est}]: `{{\\fsp P}}norma{{\\fsp base}}l` (P12: vuelve al base antes de la última letra)",
        nit and all(patron in l for l in nit), (patron, nit[0][-200:] if nit else None))
    chk(f"tracking por palabra [{est}]: sólo ESA palabra (ningún otro \\fsp {P:.1f})",
        A.count("\\fsp%.1f" % P) == sum(l.count("norma") for l in A.splitlines() if l.startswith("Dialogue:")) > 0, A.count("\\fsp%.1f" % P))
    fb_, fk_ = cuadros(edb / "master.ass", edb / "fonts", [1.2])[0], cuadros(ed / "master.ass", ed / "fonts", [1.2])[0]
    cb, ck = caja(amarillo(fb_)), caja(amarillo(fk_))
    d = (ck[1] - ck[0]) - (cb[1] - cb[0]) if (cb and ck) else None
    chk(f"tracking por palabra [{est}]: la palabra se ensancha (len−1)·(P−base) = {5 * (P - base):.0f} px (±4)",
        d is not None and abs(d - 5 * (P - base)) <= 4, d)
    filas = np.nonzero((blanco(fk_) | amarillo(fk_)).any(axis=1))[0]
    chk(f"tracking por palabra [{est}]: UN renglón", filas.size and np.diff(filas).max() < 8 if filas.size > 1 else False)

# ─────────────────────── 4b) 22-11 INTER −74: el estilo `inter` trae tracking −7,4 % del em DE INTER ───────────────────────
# (antes: sin tracking; y `_fsp_ass` pasaba % → px con el em de Montserrat 0,642 para toda fuente → Inter salía a −6,8 %)
rc, out, Ai, edi = correr("inter74", {"estilo": "inter", "mv": 470})
rc0, out0, Ai0, edi0 = correr("inter74_cero", {"estilo": "inter", "mv": 470, "tracking_pct": 0})
chk("inter −74: subs.py corre (preset y con tracking_pct 0 explícito)", rc == 0 and rc0 == 0, (out + out0)[-400:])
if rc == 0 and rc0 == 0:
    g = gfs(Ai)
    ttf_i = next((p for p in sorted((edi / "fonts").glob("*.ttf")) if "Inter" in TTFont(str(p))["name"].getDebugName(1)), None)
    Pi = g * -7.4 / 100.0 * em(ttf_i) if ttf_i else None
    chk(f"inter −74: \\fsp = GFS·(−7,4 %)·em(Inter) = {Pi:.1f} (no la de Montserrat {g * -7.4 / 100 * 0.642:.1f})" if Pi else
        "inter −74: la Inter está en edit/fonts", Pi is not None and "\\fsp%.1f" % Pi in Ai and "\\fsp%.1f" % (g * -7.4 / 100 * 0.642) not in Ai,
        (ttf_i, re.findall(r"\\fsp-?[\d.]+", Ai)[:4]))
    chk("inter −74: tracking_pct explícito del job manda (0 → sin \\fsp negativo)", not re.search(r"\\fsp-\d", Ai0),
        re.findall(r"\\fsp-?[\d.]+", Ai0)[:4])
    fi, fi0 = cuadros(edi / "master.ass", edi / "fonts", [1.2])[0], cuadros(edi0 / "master.ass", edi0 / "fonts", [1.2])[0]
    ci, ci0 = caja(blanco(fi)), caja(blanco(fi0))
    d = (ci0[1] - ci0[0]) - (ci[1] - ci[0]) if (ci and ci0) else None
    # el sub dice «No es normal» (el punto final no se dibuja): 12 caracteres − 1 − 2 espacios = 9 huecos con \fsp (convención
    # de subs.py); el espacio no se aprieta. Con el em de Montserrat (bug viejo) serían 9·6,4 = 57 px: ±3 los separa.
    chk(f"inter −74: el renglón se angosta ≈ 9·|\\fsp| = {9 * abs(Pi or 0):.0f} px (±3) y los espacios no",
        d is not None and Pi is not None and abs(d - 9 * abs(Pi)) <= 3, (d, Pi))

# ─────────────────────────────── 5) itálicas con la derecha en la carpeta ───────────────────────────────
CASOS_I = [   # (estilo base, [(s, font pedida, color, ttf, itálica?)])
    ("poppins", [(0.85, "Poppins BoldItalic", "amarillo", FONTS / "Poppins" / "Poppins-BoldItalic.ttf", True)]),
    ("montserrat2", [(0.85, "Montserrat BoldItalic", "amarillo", FONTS / "Montserrat" / "static" / "Montserrat-BoldItalic.ttf", True)]),
    ("montserrat2", [(0.30, "Montserrat ExtraBold", "#00FF00", FONTS / "Montserrat" / "static" / "Montserrat-ExtraBold.ttf", False),
                     (0.85, "Montserrat ExtraBoldItalic", "amarillo", FONTS / "Montserrat" / "static" / "Montserrat-ExtraBoldItalic.ttf", True)]),
    ("poppins", [(0.30, "Poppins ExtraBold", "#00FF00", FONTS / "Poppins" / "Poppins-ExtraBold.ttf", False),
                 (0.85, "Poppins ExtraBoldItalic", "amarillo", FONTS / "Poppins" / "Poppins-ExtraBoldItalic.ttf", True)]),
]
for i, (est, pals) in enumerate(CASOS_I):
    rc, out, A, ed = correr(f"ital_{i}", {"estilo": est, "mv": 470,
                                         "palabras_estilo": [{"s": s, "font": fn, "color": c} for s, fn, c, _t, _i in pals]})
    chk(f"itálica [{est} + {', '.join(p[1] for p in pals)}]: subs.py corre", rc == 0, out[-400:])
    if rc:
        continue
    g = gfs(A)
    f = cuadros(ed / "master.ass", ed / "fonts", [1.2])[0]
    for s, fn, c, ttf, ital in pals:
        fam, bold = nombre(ttf)
        txt = "normal" if s == 0.85 else "No"
        msk = amarillo if c == "amarillo" else verde
        got = inclinacion(msk(f))
        der = {"Poppins": FONTS / "Poppins" / "Poppins-Bold.ttf", "Montserrat": FONTS / "Montserrat" / "static" / "Montserrat-Bold.ttf",
               "Montserrat ExtraBold": FONTS / "Montserrat" / "static" / "Montserrat-ExtraBold.ttf",
               "Poppins ExtraBold": FONTS / "Poppins" / "Poppins-ExtraBold.ttf"}[fam]
        r_it = ref_inclinacion(ttf, fam, bold, ital, g, txt)
        r_de = ref_inclinacion(der, *nombre(der), False, g, txt)
        chk(f"itálica: «{fn}» con la derecha también en edit/fonts sale {'INCLINADA como la itálica sola' if ital else 'DERECHA'} "
            f"(medida {got} · itálica sola {r_it} · derecha sola {r_de})",
            got is not None and r_it is not None and abs(got - r_it) <= 0.04 and (not ital or abs(r_it - r_de) >= 0.1), (got, r_it, r_de))
        _ti = "\\i1" if ital else " sin \\i1"
        # el tag que abre ESA palabra (la ExtraBold derecha y la ExtraBoldItalic comparten familia: «… ExtraBold» \b0)
        _tags = [t for t in re.findall(r"\{([^}]*)\}" + re.escape(txt) + r"\{", A) if f"\\fn{fam}\\b{int(bold)}" in t]
        chk(f"itálica: «{fn}» → \\fn{fam}\\b{int(bold)}{_ti} en master.ass",
            bool(_tags) and all(("\\i1" in t) == ital for t in _tags), sorted(set(_tags))[:3])

# ─────────────────────────────── 6) golden: sin las claves nuevas, byte a byte ───────────────────────────────
VS = T / "skill_viejo"
shutil.copytree(SKILL, VS, ignore=shutil.ignore_patterns("_viejos", "__pycache__", "scripts", "assets"))
shutil.copy(VIEJO, VS / "subs.py")
_extra = {"colores": [{"s": 0.30, "color": "dorado"}], "palabras_estilo": [{"s": 0.60, "font": "Montserrat SemiBold", "escala": 1.2},
                                                                      {"s": 2.75, "color": "#00FF00"}],
          "mv_zonas": [[0, 2, 470, 500], [2, 4.5, 520]]}
for est in ("1", "2", "3", "4", "5", "poppins", "montserrat2", "inter", "palabra"):
    for k, extra in (("pelado", {"mv": 470}), ("v4", _extra)):
        if est == "inter":   # 22-11: `inter` trae −7,4 (cambio pedido, 4b); con tracking 0 explícito sigue byte a byte
            extra = {**extra, "tracking_pct": 0}
        _, o_v, A_v, _ = correr(f"g_v_{est}_{k}", {"estilo": est, **extra}, skill=VS)
        _, o_n, A_n, _ = correr(f"g_n_{est}_{k}", {"estilo": est, **extra})
        chk(f"golden sintético estilo «{est}» ({k}): master.ass byte a byte igual", A_v and A_v == A_n, (len(A_v), len(A_n)))
if "--sin-reales" not in sys.argv:
    for pz in REALES:
        src = pz / "edit"
        if not (src / "job.json").exists():
            chk(f"golden pieza entregada {pz.parent.name}/{pz.name}: existe", False, str(src)); continue
        outs = []
        for lado, sk in (("viejo", VS), ("nuevo", SKILL)):
            dst = T / "reales" / lado / pz.parent.name / pz.name / "edit"
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns("*.mp4", "*.wav", "segs", "transcripts", "_viejos", "*.png", "*.ass"))
            shutil.copy(src / "av_nosubs.mp4", dst / "av_nosubs.mp4") if (src / "av_nosubs.mp4").exists() else None
            if (pz.parent / "_edicion.json").exists():
                shutil.copy(pz.parent / "_edicion.json", dst.parent.parent / "_edicion.json")
            env = dict(os.environ, SUBS_SIN_QUEMAR="1", PYTHONIOENCODING="utf-8")
            r = subprocess.run([sys.executable, "-P", "-X", "utf8", str(sk / "subs.py"), str(dst / "job.json")], capture_output=True,
                               text=True, encoding="utf-8", errors="replace", cwd=str(dst), env=env)
            outs.append((r.returncode, (dst / "master.ass").read_bytes() if (dst / "master.ass").exists() else b"", r.stdout[-300:] + r.stderr[-300:]))
        chk(f"golden pieza entregada {pz.parent.name}/{pz.name} (copia en %TEMP%): master.ass byte a byte igual",
            outs[0][0] == 0 and outs[1][0] == 0 and outs[0][1] and outs[0][1] == outs[1][1], (outs[0][0], outs[1][0], len(outs[0][1]), len(outs[1][1]), outs[1][2]))

for n, e, x in RES:
    print(f"{e:6} {n}" + (f"  [{x}]" if e == "FALLA" else ""))
shutil.rmtree(T, ignore_errors=True)
print(f"{sum(e == 'PASA' for _, e, _ in RES)}/{len(RES)} PASA")
print("VERDE" if all(e == "PASA" for _, e, _ in RES) else "ROJO")
sys.exit(1 if any(e == "FALLA" for _, e, _ in RES) else 0)
