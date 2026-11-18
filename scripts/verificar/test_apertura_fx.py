# -*- coding: utf-8 -*-
"""test_apertura_fx.py — §26 (24-10): apertura por pieza -> flags de fx_pass. Unidad + humo con clip sintético de 3 s.
El humo usa la COPIA de fx_pass en _skill_copia/ (con `whip` y `--sin-whoosh`); si no está, se omite (SKIP).
17-11 (XCEPTION P5b ENFOQUE, A03 focus-pull): bloque «enfoque» al final — tipo/alias/números en aperturas.json, gate de variedad
(variedad_tanda cuenta «enfoque»: 3 iguales = ROJO), humo sobre las DOS fx_pass (la VIVA de la skill, que corre editar.py, y la
COPIA): Laplaciano del cuadro 0 < 20 % del cuadro 8, sube monótono, sin escala, whoosh suave; y GOLDEN byte-igual de las
aperturas que ya existían contra los respaldos `_viejos/fx_pass.antes-xc-1711.py` (libx264: EDICION_NO_NVENC=1).
Uso: python scripts/verificar/test_apertura_fx.py  (exit 0 = pasa)"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts"))
from comun import apertura_fx as A  # noqa: E402

fallas = []


def chk(n, ok, d=""):
    print(("PASA " if ok else "FALLA"), n, d)
    if not ok:
        fallas.append(n)


# --- unidad
chk("sin clave -> sin flags (comportamiento de hoy)", A.flags_apertura(None) == ([], None))
for t, esp in (("zoom_in_borroso", ["--apertura", "zoom_in_borroso", "--zoom-in", "1.13", "--zoom-in-frames", "6"]),
               ("zoom_out_borroso", ["--apertura", "agresiva"]), ("zoom_out", ["--apertura", "estandar"]),
               ("corte_seco", ["--apertura", "off"]), ("whip", ["--apertura", "whip"]),
               ("sin", ["--apertura", "off", "--sin-whoosh"])):
    chk("tipo " + t, A.flags_apertura(t)[0] == esp)
chk("dict {tipo}", A.flags_apertura({"tipo": "whip"})[0] == ["--apertura", "whip"])
chk("alias zoom-out", A.flags_apertura("zoom-out")[0] == ["--apertura", "estandar"])
f, av = A.flags_apertura("whip", "split")
chk("arranque con formato propio fuerza sin + aviso", f == ["--apertura", "off", "--sin-whoosh"] and bool(av))
chk("arranque propio sin apertura declarada -> sin", A.flags_apertura(None, "inserts")[0] == ["--apertura", "off", "--sin-whoosh"])
chk("arranque no propio (otro) no cambia", A.flags_apertura("zoom_out", "a_roll")[0] == ["--apertura", "estandar"])
try:
    A.flags_apertura("rebote")
    chk("tipo inválido avisa", False)
except ValueError:
    chk("tipo inválido avisa", True)
from comun import decisiones as D  # noqa: E402
D.leer("aperturas")["tipos"]["rebote"] = {"flags": ["--apertura", "rebote"], "whoosh": True}    # tipo NUEVO = una entrada, sin tocar código
chk("tipo agregado al json se acepta sin tocar código", A.flags_apertura("rebote")[0] == ["--apertura", "rebote"])
del D.leer("aperturas")["tipos"]["rebote"]
r = subprocess.run([sys.executable, "-m", "py_compile", str(EDIC / "editar.py")], capture_output=True, text=True)
chk("editar.py compila", r.returncode == 0, r.stderr[-200:])

# --- humo con ffmpeg
FX = EDIC / "_skill_copia" / "edicion-aroll" / "scripts" / "fx_pass.py"
if not FX.exists():
    print("SKIP humo: no está la copia de fx_pass")
else:
    tmp = Path(tempfile.mkdtemp(prefix="test_apertura_"))
    src = tmp / "src.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "testsrc2=s=1080x1920:r=30:d=3",
                    "-f", "lavfi", "-i", "sine=f=220:d=3", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
                    "-shortest", str(src)], check=True)

    def energia(p, t0, t1):
        o = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", str(p), "-map", "0:a", "-af",
                            "astats=metadata=1:reset=0,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-", "-f", "null", "-"],
                           capture_output=True, text=True).stdout
        v = [float(x.split("=")[1]) for x in o.splitlines() if "RMS_level" in x and "inf" not in x]
        return v[-1] if v else -99.0

    base = None
    for t in A.tipos():
        out = tmp / (t + ".mp4")
        fl, _ = A.flags_apertura(t)
        r = subprocess.run([sys.executable, str(FX), str(src), str(out), "--every", "0", "--solo-apertura"] + fl,
                           capture_output=True, text=True)
        ok = r.returncode == 0 and out.exists() and out.stat().st_size > 5000
        chk("fx_pass %s sale" % t, ok, (r.stdout + r.stderr)[-250:] if not ok else "")
        if ok:
            e = energia(out, 0, 0.5)
            print("    RMS 0-0,5 s", t, round(e, 1))
            if t == "sin":
                base_sin = e
            if t == "corte_seco":
                base_seco = e
    try:
        chk("«sin» no suena el whoosh (RMS menor que corte_seco)", base_sin < base_seco - 0.3, "%.1f vs %.1f" % (base_sin, base_seco))
    except NameError:
        chk("RMS medibles", False)
chk("alias agresiva -> zoom_out_borroso", A.flags_apertura("agresiva")[0] == ["--apertura", "agresiva"])

# --- dirección del zoom, medida con una CUADRÍCULA sintética (paso 120 px): spacing = 120 * escala
if FX.exists():
    import numpy as np
    g = tmp / "grid.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "color=c=white:s=1080x1920:r=30:d=2,drawgrid=w=120:h=120:t=6:c=black",
                    "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(g)],
                   check=True)

    def paso(video, n):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"select=eq(n\\,{n}),format=gray", "-frames:v", "1",
                              "-f", "rawvideo", "-"], capture_output=True).stdout
        fila = np.frombuffer(raw, np.uint8).reshape(1920, 1080)[1010] < 100      # fila entre dos líneas horizontales (en 960 caería sobre una)
        idx = np.flatnonzero(np.diff(fila.astype(int)) == 1)       # arranques de línea negra
        return float(np.median(np.diff(idx))) if len(idx) > 3 else 0.0

    for tipo, esp_dir in (("zoom_in_borroso", "in"), ("zoom_out", "out")):
        o = tmp / ("g_" + tipo + ".mp4")
        fl, _ = A.flags_apertura(tipo)
        subprocess.run([sys.executable, str(FX), str(g), str(o), "--every", "0", "--solo-apertura", "--no-audio"] + fl, capture_output=True)
        p0, p6, p20 = (paso(o, n) for n in (0, 6, 20)) if o.exists() else (0, 0, 0)
        print("    paso de cuadrícula f0/f6/f20 (120 = escala 1):", tipo, round(p0, 1), round(p6, 1), round(p20, 1))
        if esp_dir == "in":
            chk("zoom_in_borroso: sube de 1 a ≈1,13 hacia el cuadro 6 y asienta en 1", 126 <= p6 <= 145 and abs(p20 - 120) < 2)
        else:
            chk("zoom_out: arranca MÁS cerrado (>1,1x) y termina en 1", p0 > 132 and abs(p20 - 120) < 2)

# --- 17-11 P5b ENFOQUE (A03 focus-pull en el cuadro 0). Forma copiada de los bloques de arriba (unidad con `chk`, humo testsrc2
# 1080x1920 + `energia`); el gate de variedad con el plan sintético de scripts/verificar/test_variedad_tanda.py (`fila`/`plan_tmp`).
import contextlib  # noqa: E402
import hashlib  # noqa: E402
import io  # noqa: E402
import os  # noqa: E402
import shutil  # noqa: E402

import cv2  # noqa: E402
import numpy as np  # noqa: E402

en = D.leer("aperturas")["tipos"].get("enfoque", {})
for n_, v_ in (("enfoque", "--apertura enfoque"), ("focus pull", "alias «focus pull»")):
    try:
        f_ = A.flags_apertura(n_)[0]
    except ValueError as ex_:
        f_ = str(ex_)[:80]
    chk("enfoque: " + v_, f_ == ["--apertura", "enfoque"], str(f_))
chk("enfoque: números de la ficha 27 (25 px, 12 cuadros desde el 17-11 «un poquito más», con whoosh suave < 0 dB)",
    en.get("blur_px") == 25 and en.get("cuadros") == 12 and en.get("whoosh") is True and en.get("whoosh_db", 0) < 0, json.dumps(en)[:160])

# gate de variedad (scripts/plan/variedad_tanda.py, sin tocarlo): «enfoque» es un tipo y 3+ piezas con la misma apertura = ROJO
sys.path.insert(0, str(EDIC / "scripts" / "plan"))
os.environ.pop("VARIEDAD_APERTURAS", None)
import variedad_tanda as V  # noqa: E402
chk("variedad: «enfoque» / «focus pull» se reconocen", (V.apertura_tipo("enfoque"), V.apertura_tipo("focus pull")) == ("enfoque", "enfoque"),
    str((V.apertura_tipo("enfoque"), V.apertura_tipo("focus pull"))))
SUBS_ = ["POPPINS · 2 renglones · REVELA · GRANDE", "INTER · 1 renglón · REVELA SECO · CHICO", "MONTSERRAT · 2 renglones · REVELA SECO · CHICO",
         "ROBOTO · 1 renglón · REVELA · GRANDE", "REDHAT · 1 renglón · REVELA SECO · GRANDE", "GOTHAM · palabra por encuadre · POP · GRANDE"]
ACS_ = ["rosa #FF5FA2", "azul #4D8DFF", "SIN color de acento", "verde #22C55E", "naranja #FF8A00", "violeta #A78BFA"]
ARR_ = ["**CAMBIO DE PLANO**", "**DESENFOQUE + EVENTUALES**", "**ÍCONOS TACHADOS**", "**PANTALLA DIVIDIDA**", "**CROMA**", "**INSERTS DE IMÁGENES**"]
dvar = Path(tempfile.mkdtemp(prefix="test_apertura_var_")) / "FOUNDER-TEST-1"
dvar.mkdir()
(dvar / "_PLAN-EDICION.md").write_text(
    "# plan\nTipo: FOUNDER\nAPERTURA: enfoque en todas\n"
    "| video | ARRANQUE | resto | sub: letra · modo · animación · tamaño | cartel | acento · eventuales |\n|---|---|---|---|---|---|\n"
    + "".join(f"| ad{i + 1} | {ARR_[i]} |  | {SUBS_[i]} | SIN cartel | {ACS_[i]} |\n" for i in range(6)), encoding="utf-8")
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    rc_v = V.main([str(dvar)])
chk("variedad: «APERTURA: enfoque» en las 6 -> ROJO «apertura «enfoque» en N de 6»", rc_v == 1 and "apertura «enfoque» en" in buf.getvalue(),
    [ln for ln in buf.getvalue().splitlines() if "apertura" in ln.lower()][:2])
shutil.rmtree(dvar.parent, ignore_errors=True)

SKV = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll")
FXS = {"viva": SKV / "scripts" / "fx_pass.py", "copia": FX}
t5 = Path(tempfile.mkdtemp(prefix="test_apertura_p5b_"))
s5 = t5 / "src.mp4"       # audio MUDO: el RMS de 0-0,5 s es sólo el whoosh de apertura
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "testsrc2=s=1080x1920:r=30:d=3", "-f", "lavfi", "-i",
                "anullsrc=r=48000:cl=stereo", "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(s5)], check=True)


NF_ = int(en.get("cuadros", 8))     # 17-11: 12 cuadros («un poquito más»); los chequeos leen la tabla


def grises(p, n=NF_ + 5):
    cap, out = cv2.VideoCapture(str(p)), []
    while len(out) < n:
        ok, fr = cap.read()
        if not ok:
            break
        out.append(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY))
    cap.release()
    return out


def lapvar(g):
    return float(cv2.Laplacian(g, cv2.CV_64F).var())


def psnr(a, b):
    mse = float(np.mean((a.astype(np.float64) - b.astype(np.float64)) ** 2))
    return 99.0 if mse == 0 else 10 * np.log10(255 ** 2 / mse)


def sigma_est(a, b):
    """σ del gaussiano que mejor explica `a` a partir de `b` (grilla 0-16 cada 0,25). Forma copiada de
    test_desenfoque_rampa_larga.py: el Laplaciano a resolución completa SATURA con σ ≥ 2 (sirve para «borroso / nítido», no
    para ordenar cuadros borrosos entre sí)."""
    best = None
    for s in np.arange(0, 16.01, 0.25):
        y = cv2.GaussianBlur(b, (0, 0), float(s)) if s > 0.3 else b
        m = float(np.mean((y.astype(np.float32) - a.astype(np.float32)) ** 2))
        if best is None or m < best[0]:
            best = (m, float(s))
    return best[1]


def rms05(p):
    o = subprocess.run(["ffmpeg", "-v", "error", "-t", "0.5", "-i", str(p), "-map", "0:a", "-af",
                        "astats=metadata=1:reset=0,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-", "-f", "null", "-"],
                       capture_output=True, text=True).stdout
    v = [float(x.split("=")[1]) for x in o.splitlines() if "RMS_level" in x and "inf" not in x]
    return v[-1] if v else -99.0


gs = grises(s5)
for nom, fxp in FXS.items():
    if not fxp.exists():
        print("SKIP enfoque", nom, "no está", fxp)
        continue
    o5, o0 = t5 / f"enfoque_{nom}.mp4", t5 / f"seco_{nom}.mp4"
    r = subprocess.run([sys.executable, str(fxp), str(s5), str(o5), "--every", "0", "--solo-apertura", "--apertura", "enfoque"],
                       capture_output=True, text=True)
    ok = r.returncode == 0 and o5.exists() and o5.stat().st_size > 5000
    chk(f"enfoque [{nom}]: fx_pass --apertura enfoque es válido y sale", ok, (r.stdout + r.stderr).strip()[-160:])
    if not ok:
        continue
    subprocess.run([sys.executable, str(fxp), str(s5), str(o0), "--every", "0", "--solo-apertura", "--apertura", "off"], capture_output=True)
    g, g0 = grises(o5), grises(o0)
    L, Ls = [lapvar(x) for x in g], [lapvar(x) for x in gs]
    print(f"    [{nom}] Laplaciano f0..f12 / fuente:", [round(a / b, 3) for a, b in zip(L, Ls)])
    N = NF_
    chk(f"enfoque [{nom}]: Laplaciano del cuadro 0 < 20 % del cuadro {N}", L[0] < 0.2 * L[N], f"{L[0]:.0f} vs {L[N]:.0f}")
    chk(f"enfoque [{nom}]: cuadro {N} nítido (≥ 80 % del fuente)", L[N] >= 0.8 * Ls[N], f"{L[N]:.0f} vs {Ls[N]:.0f}")
    sg = [sigma_est(g[n], gs[n]) for n in range(N + 1)]
    print(f"    [{nom}] σ gaussiano equivalente f0..f{N} (gblur de ffmpeg ≈ 0,86 × la σ pedida):", sg)
    h_, a_, b_ = int(0.375 * N), round(0.625 * N), round(0.875 * N)   # puntos de la `forma` (meseta, 0,48, 0,24)
    chk(f"enfoque [{nom}]: se enfoca con la forma de la ficha (f0-f{h_} iguales y máximos, f{h_} > f{a_} > f{b_} > f{N} = 0)",
        len(set(sg[:h_ + 1])) == 1 and sg[0] >= 8 and sg[h_] > sg[a_] > sg[b_] > sg[N] == 0, str(sg))
    p8, p12 = psnr(g[N], g0[N]), psnr(g[N + 4], g0[N + 4])
    chk(f"enfoque [{nom}]: sin escala ni movimiento (cuadros {N} y {N+4} = los de la apertura sin movimiento, PSNR > 40 dB)",
        p8 > 40 and p12 > 40, f"{p8:.1f} / {p12:.1f} dB")
    e5, e0 = rms05(o5), rms05(o0)
    chk(f"enfoque [{nom}]: whoosh SUAVE (Fast Whoosh a whoosh_db de la apertura sin movimiento)",
        abs((e5 - e0) - en.get("whoosh_db", -6)) < 1.0 and e5 > -60, f"{e5:.1f} vs corte_seco {e0:.1f} dB")

# GOLDEN: las aperturas que YA existían salen byte-iguales que con el fx_pass de antes (respaldo en _viejos/). El viejo corre desde
# una skill armada en tmp (scripts/fx_pass.py + venc.py + assets/: lo que fx_pass busca en SKILL = parent.parent).
gold = t5 / "g.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "testsrc2=s=1080x1920:r=30:d=1.5", "-f", "lavfi", "-i",
                "sine=f=220:d=1.5", "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(gold)], check=True)
env_g = {**os.environ, "EDICION_NO_NVENC": "1"}
casos = [("default", ["--every", "0", "--solo-apertura"]), ("luces", ["--cuts", "0.6", "1.2", "--every", "1"])] + \
        [(t, ["--every", "0", "--solo-apertura"] + A.flags_apertura(t)[0]) for t in A.tipos() if t != "enfoque"]
for nom, fxp in FXS.items():
    viejo = fxp.parent / "_viejos" / "fx_pass.antes-xc-1711.py"
    if not (fxp.exists() and viejo.exists()):
        print("SKIP golden", nom, "(falta", viejo, ")")
        continue
    sk = t5 / ("sk_" + nom)
    (sk / "scripts").mkdir(parents=True)
    shutil.copy2(viejo, sk / "scripts" / "fx_pass.py")
    shutil.copy2(fxp.parent.parent / "venc.py", sk / "venc.py")
    if (fxp.parent.parent / "assets").is_dir():
        shutil.copytree(fxp.parent.parent / "assets", sk / "assets")
    distintos, iguales = [], 0
    for caso, args in casos:
        hs = []
        for lado, script in (("antes", sk / "scripts" / "fx_pass.py"), ("ahora", fxp)):
            d_ = t5 / f"{nom}_{lado}"
            d_.mkdir(exist_ok=True)
            o_ = d_ / f"{caso}.mp4"
            r = subprocess.run([sys.executable, str(script), str(gold), str(o_)] + args, capture_output=True, text=True, env=env_g)
            hs.append((r.returncode, hashlib.sha256(o_.read_bytes()).hexdigest() if o_.exists() else None))
        if hs[0] != hs[1]:
            distintos.append(caso)
        else:
            iguales += 1
    chk(f"golden [{nom}]: {len(casos)} casos (aperturas de antes + default + luces) byte-iguales al fx_pass de antes", not distintos,
        "distintos: " + ", ".join(distintos))
    print(f"    [{nom}] golden: {iguales} iguales (mismo código de salida y mismos bytes)")
shutil.rmtree(t5, ignore_errors=True)
sys.exit(1 if fallas else 0)
