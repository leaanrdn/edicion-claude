# -*- coding: utf-8 -*-
"""test_entradas_texto.py — P1 ENTRADAS-TEXTO (XCEPTION 17-11): las curvas de entrada MEDIDAS (blur-in D01, sube_borde A07,
asienta A02, desliza_blur A01, T01 = blur + lado) en UNA tabla (`scripts/comun/decisiones/entradas.json`, lector
`scripts/comun/entradas.py`) y su dibujo en presets_texto (ASS / libass) y texto_pantalla (cartel PNG -> MP4).

    python -P scripts/verificar/test_entradas_texto.py      (rc 0 = todo verde)

Forma copiada de test_zonas.py / test_apertura_fx.py (chk + FALLAS, rc 0 = pasa) y del render-y-medir de verificar_presets.py.
GOLDEN (default OFF): sin la entrada nueva, el ASS de presets_texto y el MP4/PNG/JSON de texto_pantalla son BYTE-IGUALES a los
de la copia de antes (`scripts/presets/_viejos/presets_texto.antes-xc-1711.py`, `_viejos/texto_pantalla.antes-xc-1711.py`),
que se ejecuta con su `__file__` real. Render con libass/ffmpeg en %TEMP% (se borra al final).
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import types
from pathlib import Path

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "scripts" / "presets"))
PT_VIEJO = REPO / "scripts" / "presets" / "_viejos" / "presets_texto.antes-xc-1711.py"
TP = REPO / "texto_pantalla.py"
TP_VIEJO = REPO / "_viejos" / "texto_pantalla.antes-xc-1711.py"
TMP = Path(tempfile.mkdtemp(prefix="test_entradas_"))

FALLAS = []


def chk(nombre, ok, info=""):
    print(("ok   " if ok else "FALLA ") + nombre + ("" if ok else f"  ({info})"))
    if not ok:
        FALLAS.append(nombre)


def cerca(a, b, tol=1e-6):
    try:
        return abs(float(a) - float(b)) <= tol
    except (TypeError, ValueError):
        return False


# ───────────────────────── 1. la TABLA única + su lector ─────────────────────────
try:
    from comun import entradas as EN
except Exception as e:  # noqa: BLE001
    EN = None
    chk("existe scripts/comun/entradas.py (lector de decisiones/entradas.json)", False, repr(e))

if EN:
    chk("tabla con los 7 tipos", set(EN.tipos()) >= {"blur", "blur_lento", "sube_borde", "asienta", "desliza_blur",
                                                     "overlay_resorte", "chip_crece"}, EN.tipos())
    chk("tipos de TEXTO = los 5 de P1", set(EN.tipos("texto")) == {"blur", "blur_lento", "sube_borde", "asienta", "desliza_blur"},
        EN.tipos("texto"))
    c = EN.curva("blur")
    chk("blur: medidos D01 (blur 10 px · op0 0,45 · sube 8 px · 150 ms)",
        cerca(c["blur_px"], 10) and cerca(c["op0"], 0.45) and cerca(c["sube_px"], 8) and c["ms"] == 150, c)
    e0, e1 = EN.estado(c, 0), EN.estado(c, c["ms"])
    chk("blur: estado inicial (10 px, 45 %, +8 px)", cerca(e0["blur_px"], 10) and cerca(e0["alfa"], 0.45) and cerca(e0["dy"], 8), e0)
    chk("blur: reposo = nítido, opaco, en su lugar", cerca(e1["blur_px"], 0) and cerca(e1["alfa"], 1) and cerca(e1["dy"], 0)
        and cerca(e1["escala"], 1), e1)
    pc = EN.por_cuadro("blur")
    chk("por_cuadro: N cuadros de entrada + 1 de reposo", len(pc) == 6 and cerca(pc[-1]["blur_px"], 0), len(pc))
    chk("ms pisado alarga la curva", EN.curva("blur", ms=300)["ms"] == 300 and len(EN.por_cuadro("blur", ms=300)) == 10)
    chk("blur_lento 15 cuadros (500 ms) desde ≈0 %", EN.curva("blur_lento")["ms"] == 500 and cerca(EN.curva("blur_lento")["op0"], 0))
    chk("sube_borde 6 cuadros, sale del borde de abajo", EN.curva("sube_borde")["ms"] == 200 and EN.curva("sube_borde")["desde_borde"] == "abajo")
    a = EN.curva("asienta")
    chk("asienta 1,17 -> 1 en 13 cuadros, opaco", cerca(a["escala0"], 1.17) and a["ms"] == 433 and cerca(a["op0"], 1), a)
    d = EN.curva("desliza_blur")
    chk("desliza_blur 17 cuadros, blur 8, desde arriba, out_cubic", d["ms"] == 567 and cerca(d["blur_px"], 8)
        and d["desde_borde"] == "arriba" and d["ease"] == "out_cubic", d)
    r = EN.curva("overlay_resorte")
    pico = max(s["escala"] for s in EN.por_cuadro(r))
    chk("overlay_resorte 50 % -> pico ≈108 % -> 100 %, giro -15° -> 0", cerca(EN.estado(r, 0)["escala"], 0.5) and 1.06 <= pico <= 1.085
        and cerca(EN.estado(r, 0)["giro"], -15) and cerca(EN.estado(r, r["ms"])["escala"], 1), pico)
    chk("chip_crece 25 % -> 100 % sin pasarse", cerca(EN.estado("chip_crece", 0)["escala"], 0.25)
        and max(s["escala"] for s in EN.por_cuadro("chip_crece")) <= 1.0 + 1e-9)
    chk("ease out_quad = la de la casa (57/84)", cerca(EN.ease("out_quad", 1 / 3), 5 / 9) and cerca(EN.ease("out_quad", 2 / 3), 8 / 9))
    chk("blur_ass: px de glifo -> \\blur de libass (medido 1,2x)", EN.blur_ass(10) == 12 and EN.blur_ass(0) == 0)
    try:
        EN.curva("rebote")
        chk("tipo inexistente avisa", False)
    except ValueError:
        chk("tipo inexistente avisa", True)

# ───────────────────────── 2. presets_texto: _anim_entrada / ENTRADAS ─────────────────────────
import presets_texto as PT  # noqa: E402

for t in ("blur", "blur_lento", "sube_borde", "asienta", "desliza_blur"):
    chk(f"ENTRADAS contiene «{t}»", t in PT.ENTRADAS)
chk("ENTRADAS conserva las de antes (mismo orden adelante)", PT.ENTRADAS[:8] == ("corte", "fundido", "sube", "baja", "pop", "revela", "derecha", "izquierda"))
an = PT._anim_entrada({"tipo": "blur"})
chk("_anim_entrada(blur): blur0=10 · fade_ms=150 · op0 0,45 · sube 8 px",
    an.get("blur0") == 10 and an.get("fade_ms") == 150 and cerca(an.get("op0"), 0.45) and cerca(an.get("sube", 0) * PT.K, 8), an)
chk("_anim_entrada(blur, ms 300) respeta ms", PT._anim_entrada({"tipo": "blur", "ms": 300}).get("fade_ms") == 300)
an_l = PT._anim_entrada({"tipo": "blur", "desde": "derecha"})
chk("T01: blur + desde derecha = lado +1", an_l.get("lado") == 1 and an_l.get("blur0") == 10, an_l)
an_a = PT._anim_entrada({"tipo": "asienta"})
chk("_anim_entrada(asienta): pop_de 1,17 en 433 ms, sin fundido", cerca(an_a.get("pop_de"), 1.17) and an_a.get("pop_ms") == 433
    and not an_a.get("fade_ms"), an_a)
chk("_anim_entrada(sube_borde): desde_borde abajo", PT._anim_entrada({"tipo": "sube_borde"}).get("desde_borde") == "abajo")
chk("_anim_entrada(desliza_blur): blur0 8 · arriba · out_cubic",
    PT._anim_entrada({"tipo": "desliza_blur"}).get("blur0") == 8 and PT._anim_entrada({"tipo": "desliza_blur"}).get("ease") == "out_cubic")
chk("_anim_entrada de las viejas no cambia (sube)", PT._anim_entrada({"tipo": "sube"}) == {"fade_ms": 200, "op0": 0.0, "mov_ms": 200, "sube": 30})

# ───────────────────────── 3. ASS: lo que dibuja libass ─────────────────────────
FS = PT.fs_de_cap("anton", 80)
COL = "&HFFFFFF&"


def ass_de(anim, base=1500.0, an=2, x=540.0):
    return PT.elemento("ZUMBIDO", "anton", FS, x, base, an, 1.0, 3.0, COL, anim, PT.LAYER0)


HDR = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n"
       "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
       "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
       + PT.ESTILO + "\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, Effect, Text\n")
(TMP / "fonts").mkdir(exist_ok=True)
shutil.copy(REPO / "fonts" / "Anton" / "Anton-Regular.ttf", TMP / "fonts")


def render(lineas, cuadros, nombre):
    """-> {cuadro: luminancia float (1920x1080)} sobre negro, a 30 fps."""
    (TMP / f"{nombre}.ass").write_text(HDR + "\n".join(lineas) + "\n", encoding="utf-8")
    sel = "+".join(f"eq(n\\,{k})" for k in cuadros)
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=black:s=1080x1920:r=30:d=3.2",
                        "-vf", f"ass={nombre}.ass:fontsdir=fonts,select='{sel}'", "-vsync", "0", f"{nombre}_%02d.png"],
                       cwd=TMP, capture_output=True, text=True)
    if r.returncode:
        return {}
    return {k: np.asarray(Image.open(TMP / f"{nombre}_{i + 1:02d}.png").convert("L")).astype(np.float64)
            for i, k in enumerate(cuadros)}


def nitidez(L):
    return float(np.abs(np.diff(L, axis=1)).sum())


def ancho_tinta(L):
    cols = np.where((L > 60).any(0))[0]
    return (cols[-1] - cols[0] + 1) if len(cols) else 0


if EN:
    lb = ass_de(PT._anim_entrada({"tipo": "blur"}))
    chk("ASS blur: capa de relleno \\bord0 con \\blur12 al arrancar", any("\\bord0" in l and "\\blur12" in l for l in lb[:2]), lb[:2])
    chk("ASS blur: capa de halo HUECA (\\1a&HFF&) mientras entra", any("\\1a&HFF&" in l for l in lb[:2]))
    lc = ass_de({"fade_ms": 0, "op0": 1.0, "mov_ms": 0, "sube": 0})
    chk("ASS blur: el reposo es la MISMA línea que la de corte (tramo estático)", lb[-1].split(",", 3)[3] == lc[-1].split(",", 3)[3],
        (lb[-1][-160:], lc[-1][-160:]))
    fr = render(lb, (30, 75), "blur")
    if fr:
        n0, n1 = nitidez(fr[30]), nitidez(fr[75])
        chk("libass: 1.er cuadro del blur-in DESENFOCADO (nitidez < 45 % del reposo)", n0 < 0.45 * n1, f"{n0:.0f} vs {n1:.0f}")
        chk("libass: 1.er cuadro se ve (tinta 25-75 % del reposo, op0 0,45)", 0.25 < fr[30].sum() / fr[75].sum() < 0.75,
            round(fr[30].sum() / fr[75].sum(), 3))
    else:
        chk("render libass del blur", False, "ffmpeg falló")
    fa = render(ass_de(PT._anim_entrada({"tipo": "asienta"})), (30, 75), "asienta")
    if fa:
        ra = ancho_tinta(fa[30]) / max(1, ancho_tinta(fa[75]))
        chk("libass: asienta arranca a ≈117 % del ancho", 1.13 <= ra <= 1.21, round(ra, 3))
    fb = render(ass_de(PT._anim_entrada({"tipo": "sube_borde"})), (30, 32, 75), "borde")
    if fb:
        chk("libass: sube_borde arranca FUERA del cuadro (abajo) y entra", fb[30].sum() < 0.02 * fb[75].sum() and fb[32].sum() > 0.2 * fb[75].sum(),
            (round(fb[30].sum() / fb[75].sum(), 3), round(fb[32].sum() / fb[75].sum(), 3)))
    fd = render(ass_de(PT._anim_entrada({"tipo": "desliza_blur"}), base=400.0), (30, 75), "desliza")
    if fd:
        chk("libass: desliza_blur arranca FUERA del cuadro (arriba)", fd[30].sum() < 0.02 * fd[75].sum(), round(fd[30].sum() / fd[75].sum(), 3))

# ───────────────────────── 4. GOLDEN presets_texto: sin la entrada nueva = byte-igual ─────────────────────────


def cargar_viejo(ruta, real, nombre):
    """La copia de antes ejecutada con su `__file__` REAL (lee el mismo presets_texto.json / fuentes)."""
    m = types.ModuleType(nombre)
    m.__file__ = str(real)
    exec(compile(ruta.read_text(encoding="utf-8"), str(real), "exec"), m.__dict__)
    return m


FRASE = ("Meses antes de que el zumbido se instale del todo, el insomnio, la ansiedad y el aislamiento aparecen. "
         "Mentra los combina en un gotero sublingual. Hoy va 2x1 con envío gratis. Más de 5.000 personas ya lo usan. "
         "Entra directo a la sangre y te da apoyo constante todo el día.")
WORDS = [{"text": w, "s": round(0.1 + i * 0.31, 3), "e": round(0.1 + i * 0.31 + 0.26, 3)} for i, w in enumerate(FRASE.split())]
OUT_END = WORDS[-1]["e"] + 0.5
CASOS = [
    {"preset": "hook_pregunta_apilada", "desde": "Meses antes", "hasta": "del todo,", "textos": ["Meses antes de que", "el zumbido", "SE INSTALE"]},
    {"preset": "keyword_dos_niveles", "desde": "el insomnio,", "hasta": "la ansiedad", "textos": ["el insomnio y", "ANSIEDAD"]},
    {"preset": "enumeracion_items", "desde": "el insomnio,", "hasta": "aislamiento aparecen."},
    {"preset": "nombre_producto", "desde": "Mentra los", "hasta": "gotero sublingual.", "textos": ["MENTRA", "GOTERO", "SUBLINGUAL"]},
    {"preset": "dos_carteles_escalonados", "desde": "Hoy va", "hasta": "envío gratis.", "textos": ["Hoy va", "2X1", "CON ENVÍO GRATIS"]},
    {"preset": "atributos", "desde": "Entra directo", "hasta": "todo el día.", "textos": ["Directo", "A LA SANGRE", "apoyo", "CONSTANTE"]},
    {"preset": "cifra_cruza_cortes", "desde": "Más de", "hasta": "personas."},
    {"preset": "palabra_fantasma", "desde": "se instale", "hasta": "del todo,"},
    {"preset": "coro_acumulado", "desde": "el insomnio,", "hasta": "aislamiento aparecen."},
    {"preset": "todos_repiten", "desde": "Mentra los", "hasta": "combina en", "textos": ["Mentra los combina"]},
    {"preset": "lista_apilada", "desde": "el insomnio,", "hasta": "aislamiento aparecen.", "textos": ["INSOMNIO", "ANSIEDAD", "AISLAMIENTO"]},
]
VARIANTES = [{}, {"entrada": {"tipo": "corte"}}, {"entrada": {"tipo": "fundido", "ms": 180}}, {"entrada": {"tipo": "sube"}},
             {"entrada": {"tipo": "baja"}}, {"entrada": {"tipo": "pop"}}, {"entrada": {"tipo": "revela", "ms": 300}},
             {"entrada": {"tipo": "derecha"}}, {"entrada": {"tipo": "izquierda", "ms": 250}},
             {"salida": {"tipo": "baja", "ms": 200}}, {"lectura": True, "dy": 40, "sombra": 1.3},
             {"renglones": [{"entrada": "izq_der"}, {"entrada": {"tipo": "sube"}, "desfase": 300}]},
             {"renglones": [{"entrada": "pop"}, {"entrada": "der_izq", "ms": 400}]}]


def eventos_de(mod, spec):
    try:
        tr = mod.resolver([json.loads(json.dumps(spec))], WORDS)
        meta = []
        return ("ok", mod.eventos(tr, WORDS, None, OUT_END, meta), json.dumps(meta, ensure_ascii=False, sort_keys=True, default=str))
    except BaseException as e:  # noqa: BLE001 — SystemExit incluido: los dos tienen que fallar IGUAL
        return ("error", type(e).__name__, str(e))


if not PT_VIEJO.exists():
    chk("golden presets: existe la copia de antes", False, str(PT_VIEJO))
else:
    PTV = cargar_viejo(PT_VIEJO, REPO / "scripts" / "presets" / "presets_texto.py", "presets_texto_viejo")
    n_ok = n_tot = n_lin = 0
    malos = []
    for caso in CASOS:
        for var in VARIANTES:
            sp = dict(caso, **var)
            a_, b_ = eventos_de(PTV, sp), eventos_de(PT, sp)
            n_tot += 1
            if a_ == b_:
                n_ok += 1
                n_lin += len(a_[1]) if a_[0] == "ok" else 0
            else:
                malos.append(f"{caso['preset']}+{list(var) or 'nada'}")
    chk(f"GOLDEN presets_texto: {n_tot} casos (preset × entrada vieja/salida/renglones) byte-iguales ({n_lin} líneas ASS)",
        n_ok == n_tot and n_lin > 200, malos[:6])
    for nom in ("hook_pregunta_apilada", "keyword_dos_niveles"):
        caso = next(c for c in CASOS if c["preset"] == nom)
        x = eventos_de(PT, dict(caso, entrada={"tipo": "blur"}))
        y = eventos_de(PTV, dict(caso, entrada={"tipo": "blur"}))
        chk(f"{nom} con entrada blur dibuja el blur-in (la copia vieja no)", x[0] == "ok" and any("\\bord0" in l for l in x[1])
            and not (y[0] == "ok" and any("\\bord0" in l for l in y[1])))
    x = eventos_de(PT, dict(CASOS[0], renglones=[{"entrada": "blur"}, {"entrada": "blur", "desfase": 300}]))
    chk("renglones[].entrada blur + desfase 300 (2.º renglón +0,3 s)", x[0] == "ok" and sum("\\bord0" in l for l in x[1]) >= 2)

# ───────────────────────── 5. texto_pantalla: --entrada nueva + GOLDEN CLI ─────────────────────────
CORRER_VIEJO = ("import sys; v, real = sys.argv[1], sys.argv[2]; sys.argv = [real] + sys.argv[3:]; "
                "g = {'__name__': '__main__', '__file__': real}; "
                "exec(compile(open(v, encoding='utf-8').read(), real, 'exec'), g)")
TPD = TMP / "tp"
TPD.mkdir()
SRC = TMP / "src.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0x6a7a5a:s=1080x1920:r=30:d=2",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", str(SRC)], check=True)
NUBE = ["--estilo", "sombra", "--sombra", "nube"]
BASE = ["ZUMBIDO", "--video", str(SRC), "--out-video", str(TPD / "o.mp4"), "--out", str(TPD / "o.png"), "--desde", "0.2",
        "--hasta", "1.8", "--y-manual", "500", "--sin-hueco", "--tapar-cabeza"]


def correr_tp(args, viejo=False):
    for p in TPD.iterdir():
        shutil.rmtree(p) if p.is_dir() else p.unlink()
    cmd = ([sys.executable, "-P", "-c", CORRER_VIEJO, str(TP_VIEJO), str(TP)] if viejo else [sys.executable, "-P", str(TP)]) + args
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=TMP)
    arch = {str(p.relative_to(TPD)): p.read_bytes() for p in TPD.rglob("*") if p.is_file() and not p.name.endswith("_lista.txt")}
    return r.returncode, arch, (r.stdout + r.stderr)[-600:]


GOLD = [("nube sin entrada", BASE + NUBE), ("nube --entrada sube", BASE + NUBE + ["--entrada", "sube", "--entrada-ms", "200"]),
        ("cartel sin entrada", BASE[:8] + ["0", "--hasta", "1.8", "--y-manual", "500", "--sin-hueco", "--tapar-cabeza", "--cartel"]),
        ("cartel --entrada sube --salida baja", BASE[:8] + ["0", "--hasta", "1.8", "--y-manual", "500", "--sin-hueco", "--tapar-cabeza",
                                                           "--cartel", "--entrada", "sube", "--salida", "baja"]),
        ("renglon --entrada pop", ["ZUMBIDO", "--estilo", "renglon", "--fs", "120", "--base-y", "700", "--desde", "0.2", "--hasta", "1.5",
                                   "--entrada", "pop", "--video", str(SRC), "--out-video", str(TPD / "r.mp4")])]
if not TP_VIEJO.exists():
    chk("golden texto_pantalla: existe la copia de antes", False, str(TP_VIEJO))
else:
    for nom, args in GOLD:
        rv, av, lv = correr_tp(args, viejo=True)
        rn, an_, ln = correr_tp(args)
        dif = sorted(k for k in set(av) | set(an_) if av.get(k) != an_.get(k))
        chk(f"GOLDEN texto_pantalla «{nom}»: rc {rv}/{rn}, {len(av)} archivos byte-iguales (MP4/PNG/JSON)",
            rv == rn == 0 and not dif and any(k.endswith(".mp4") for k in av), (dif[:4], lv[-200:], ln[-200:]))
    rv, _, lv = correr_tp(BASE + ["--entrada", "blur", "--cartel"], viejo=True)
    chk("ANTES: la copia vieja NO acepta --entrada blur (argparse)", rv != 0)


def alfa(arch, sufijo):
    k = next((k for k in arch if k.endswith(sufijo)), None)
    return None if k is None else np.asarray(Image.open(__import__("io").BytesIO(arch[k])).convert("RGBA")).astype(np.float64)


def nit_a(A):
    """Nitidez del cartel = energía del gradiente (suma de diferencias AL CUADRADO) de la luminancia premultiplicada. (La suma de
    |diff| del alfa no sirve: con caja, el alfa es un rectángulo y su variación total no cambia con el blur.)"""
    L = A[..., :3].mean(axis=2) * A[..., 3] / 255.0
    return float((np.diff(L, axis=1) ** 2).sum() + (np.diff(L, axis=0) ** 2).sum())


rn, an_, ln = correr_tp(BASE + ["--cartel", "--entrada", "blur"])
chk("texto_pantalla --entrada blur corre", rn == 0 and any(k.endswith("e000.png") for k in an_), ln[-300:])
if rn == 0:
    A0, A1 = alfa(an_, "e000.png"), alfa(an_, "est.png")
    if A0 is not None and A1 is not None:
        chk("cartel blur: 1.er cuadro desenfocado (nitidez < 45 %)", nit_a(A0) < 0.45 * nit_a(A1), (nit_a(A0), nit_a(A1)))
        chk("cartel blur SIN --entrada-opacidad: sin fundido de alfa (T4: tinta total 85-115 %)", 0.85 < A0[..., 3].sum() / A1[..., 3].sum() < 1.15,
            round(A0[..., 3].sum() / A1[..., 3].sum(), 3))
        chk("cartel blur: ms default = el medido (150 ms -> 5 cuadros de entrada)", sum(k.endswith(".png") and "_e0" in k for k in an_) == 5,
            sorted(k for k in an_ if "_e0" in k))
rn, an_, ln = correr_tp(BASE + ["--cartel", "--entrada", "blur", "--entrada-opacidad"])
if rn == 0:
    A0, A1 = alfa(an_, "e000.png"), alfa(an_, "est.png")
    chk("cartel blur CON --entrada-opacidad: arranca al 45 % (op0 medida)", A0 is not None and 0.35 < A0[..., 3].sum() / A1[..., 3].sum() < 0.55,
        None if A0 is None else round(A0[..., 3].sum() / A1[..., 3].sum(), 3))
else:
    chk("texto_pantalla --entrada blur --entrada-opacidad corre", False, ln[-300:])
for tipo in ("sube_borde", "asienta", "desliza_blur", "blur_lento"):
    rn, an_, ln = correr_tp(BASE + NUBE + ["--entrada", tipo])
    ok = rn == 0 and "o.mp4" in an_
    if ok and tipo in ("sube_borde", "desliza_blur"):
        (TMP / "chk.mp4").write_bytes(an_["o.mp4"])
        f0 = subprocess.run(["ffmpeg", "-v", "error", "-ss", "0.2", "-i", str(TMP / "chk.mp4"), "-frames:v", "1", "-f", "rawvideo",
                             "-pix_fmt", "gray", "-"], capture_output=True).stdout
        g0 = np.frombuffer(f0, np.uint8).astype(np.float64)
        f1 = subprocess.run(["ffmpeg", "-v", "error", "-ss", "1.5", "-i", str(TMP / "chk.mp4"), "-frames:v", "1", "-f", "rawvideo",
                             "-pix_fmt", "gray", "-"], capture_output=True).stdout
        g1 = np.frombuffer(f1, np.uint8).astype(np.float64)
        fondo = np.median(g1)
        d0, d1 = np.abs(g0 - fondo).sum(), np.abs(g1 - fondo).sum()
        ok = d1 > 0 and d0 < 0.05 * d1
        chk(f"texto_pantalla --entrada {tipo}: el 1.er cuadro arranca FUERA del cuadro y después entra", ok, (d0, d1, ln[-200:]))
    else:
        chk(f"texto_pantalla --entrada {tipo} corre", ok, ln[-300:])
# estilo renglon (cuadro-exacto, `rg_frames`): la curva da sus N cuadros medidos + el quieto
RENG = ["ZUMBIDO", "--estilo", "renglon", "--fs", "120", "--base-y", "700", "--desde", "0.2", "--hasta", "1.5",
        "--video", str(SRC), "--out-video", str(TPD / "r.mp4")]
rn, an_, ln = correr_tp(RENG + ["--entrada", "blur"])
fr = sorted(k for k in an_ if k.startswith("r_f") and k.endswith(".png"))
chk("renglon --entrada blur: 5 cuadros medidos + el quieto", rn == 0 and len(fr) == 6, (fr, ln[-200:]))
if rn == 0 and fr:
    chk("renglon blur: 1.er cuadro desenfocado (nitidez < 45 %)", nit_a(alfa(an_, fr[0])) < 0.45 * nit_a(alfa(an_, fr[-1])))
rn, an_, ln = correr_tp(RENG + ["--entrada", "sube_borde"])
fr = sorted(k for k in an_ if k.startswith("r_f") and k.endswith(".png"))
chk("renglon sube_borde: 1.er cuadro entero FUERA del cuadro, el quieto adentro", rn == 0 and len(fr) == 7
    and alfa(an_, fr[0])[..., 3].sum() == 0 and alfa(an_, fr[-1])[..., 3].sum() > 0, (fr, ln[-200:]))

shutil.rmtree(TMP, ignore_errors=True)
print()
print(f"{len(FALLAS)} FALLA(S)" if FALLAS else "TODO VERDE")
sys.exit(1 if FALLAS else 0)
