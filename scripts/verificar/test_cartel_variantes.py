# -*- coding: utf-8 -*-
"""test_cartel_variantes.py — P7 CARTEL-VARIANTES (XCEPTION 17-11): BURBUJA iMessage en `cartel_chat.py` (A01) y `--radio-pct` de
`texto_pantalla.py` (C01/C02: radio de la caja = N % del alto de línea, 15-35; hoy r = 28 fijo).

    python -P scripts/verificar/test_cartel_variantes.py      (rc 0 = todo verde)

Forma copiada de test_texto_layout.py (P12: chk + FALLAS, temporales en %TEMP%, GOLDEN contra la copia de antes ejecutada con su
`__file__` real). Spec del catálogo (§ D.2 P7): «--estilo burbuja inexistente» y «--radio-pct inexistente» FALLAN antes; sin los
flags nuevos, PNG/MP4/JSON BYTE-IGUALES a `scripts/componer/_viejos/cartel_chat.antes-xc-p7-1711.py` y
`_viejos/texto_pantalla.antes-xc-p7-1711.py`. La entrada `desliza_blur` se pide a entradas.json (no se copian números).
"""
import io
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "scripts" / "componer"))
sys.path.insert(0, str(REPO / "scripts" / "verificar"))
CC_PY = REPO / "scripts" / "componer" / "cartel_chat.py"
CC_VIEJO = REPO / "scripts" / "componer" / "_viejos" / "cartel_chat.antes-xc-p7-1711.py"
TP_PY = REPO / "texto_pantalla.py"
TP_VIEJO = REPO / "_viejos" / "texto_pantalla.antes-xc-p7-1711.py"
TMP = Path(tempfile.mkdtemp(prefix="test_cartel_variantes_"))
FALLAS = []
FRASE = "¿Te zumban los oídos de noche?"


def chk(nombre, ok, info=""):
    print(("ok   " if ok else "FALLA ") + nombre + ("" if ok else f"  ({info})"))
    if not ok:
        FALLAS.append(nombre)


from comun import entradas as EN  # noqa: E402
from cartel_contraste import _lum  # noqa: E402  la vara del gate (WCAG con R,G,B)
import cartel_chat as CC  # noqa: E402


def wcag(a, b):
    la, lb = _lum(a), _lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def es_azul(rgb):
    r, g, b = (int(v) for v in rgb[:3])
    return b > 170 and b - r > 110 and r < g < b


def caja_dominante(A):
    """Color más frecuente de los píxeles OPACOS (la caja; la letra es minoría)."""
    op = A[..., 3] > 250
    px = A[op][:, :3]
    vals, cnt = np.unique(px, axis=0, return_counts=True)
    return tuple(int(v) for v in vals[cnt.argmax()])


def radio_ajustado(alfa, umbral=200):
    """Radio de la esquina de ARRIBA-IZQUIERDA de una caja redondeada (máscara alfa): para cada fila y < R el primer opaco está en
    R − sqrt(R² − (R − y)²); se prueba R = 2..200 y queda el de menor error (mínimos cuadrados)."""
    m = alfa > umbral
    h = m.shape[0]
    filas = [(y, int(np.argmax(m[y]))) for y in range(h // 2) if m[y].any()]
    mejor, err = None, 1e18
    for R in range(2, 201):
        e = 0.0
        for y, x in filas:
            pred = R - np.sqrt(max(0.0, R * R - (R - y) ** 2)) if y < R else 0.0
            e += (pred - x) ** 2
        if e < err:
            mejor, err = R, e
    return mejor


# ───────────────────────── 1. cartel_chat.png(…, "burbuja"): caja azul, letra blanca a la izquierda, cola abajo-der ─────────────────────────
try:
    im = CC.png(FRASE, "burbuja", None)
    A = np.asarray(im.convert("RGBA")).astype(np.int64)
    caja = caja_dominante(A)
    chk("burbuja: caja AZUL tipo iMessage (hoy cae a la caja roja de «sin»)", es_azul(caja), caja)
    chk("burbuja: letra blanca sobre la caja con WCAG ≥ 4,5 (la vara de cartel_contraste, R,G,B)", wcag((255, 255, 255), caja) >= 4.5,
        round(wcag((255, 255, 255), caja), 2))
    med = CC.medidas_burbuja(FRASE, None)
    fs = med["fs"]
    import texto_estandar as TE  # noqa: E402  (scripts/comun ya está en sys.path por cartel_chat)
    asc = TE.asc_px(CC.TP.FONTS / CC.BURBUJA["fuente"], fs)
    chk("burbuja: letra = estándar de la casa (ascendente 49 px de la fuente de la burbuja, nunca más chica)", abs(asc - TE.ALTO_ASCENDENTE) <= 2,
        (fs, asc))
    W, H = im.size
    chk("burbuja: ancho del cuerpo ≤ tope de BURBUJA (% de 1080) y el PNG = cuerpo + cola", med["ancho"] <= CC.BURBUJA["ancho_max_pct"] / 100 * 1080
        and W == med["ancho"] + med["cola"] and H == med["alto"], (med, im.size))
    # renglones de tinta blanca
    bl = (A[..., 0] > 235) & (A[..., 1] > 235) & (A[..., 2] > 235) & (A[..., 3] > 250)
    filas = bl.sum(1) > 0
    tramos = int(((filas[1:].astype(int) - filas[:-1].astype(int)) == 1).sum() + int(filas[0]))
    chk("burbuja: «¿Te zumban los oídos de noche?» en 2 renglones", tramos == 2, tramos)
    # radio de la burbuja: el MEDIDO (BURBUJA["radio_fs"] × fs), no los 28 px de la caja de ✅
    Rm = radio_ajustado(A[..., 3])
    Rq = round(CC.BURBUJA["radio_fs"] * fs) if fs else -1
    chk(f"burbuja: radio de esquina = BURBUJA radio_fs × fs (±3 px; hoy {CC.TP.RADIO} px)", fs and abs(Rm - Rq) <= 3, (Rm, Rq))
    # cola abajo a la derecha: hay caja MÁS ALLÁ del borde derecho del cuerpo SÓLO en las filas de abajo
    op = A[..., 3] > 127
    der = lambda ys: max((int(np.where(op[y])[0].max()) for y in ys if op[y].any()), default=-1)
    borde = der(range(H // 3, H // 2))
    chk("burbuja: COLA abajo-derecha (asoma ≥ 0,1·fs a la derecha del cuerpo en las últimas filas)",
        fs and der(range(H - 4, H)) >= borde + 0.1 * fs, (der(range(H - 4, H)), borde))
    chk("burbuja: nada asoma a la derecha arriba (la cola es sólo abajo)", der(range(0, H // 3)) <= borde, (der(range(0, H // 3)), borde))
    # alineada a la IZQUIERDA: 3 renglones, el 3.º corto empieza donde el 1.º
    im3 = CC.png(FRASE + " Leé esto", "burbuja", None)
    B = np.asarray(im3.convert("RGBA")).astype(np.int64)
    blb = (B[..., 0] > 235) & (B[..., 1] > 235) & (B[..., 2] > 235) & (B[..., 3] > 250)
    f3 = np.where(blb.sum(1) > 0)[0]
    cortes = [i for i in range(1, len(f3)) if f3[i] - f3[i - 1] > 1]
    grupos = np.split(f3, cortes)
    if len(grupos) == 3:
        x0s = [int(np.where(blb[g].any(0))[0].min()) for g in grupos]
        x1s = [int(np.where(blb[g].any(0))[0].max()) for g in grupos]
        chk("burbuja: texto alineado a la IZQUIERDA (renglón corto empieza donde el largo, termina mucho antes)",
            abs(x0s[2] - x0s[0]) <= 0.2 * fs and x1s[0] - x1s[2] >= 100, (x0s, x1s))
    else:
        chk("burbuja: «… Leé esto» en 3 renglones", False, len(grupos))
except Exception as e:  # noqa: BLE001
    chk("cartel_chat.png(…, 'burbuja') existe y dibuja la burbuja", False, repr(e)[:300])

# ───────────────────────── 2. posición: centro del hueco arriba de la cabeza; sin cabeza = y 19 %; nunca tapa la cara ─────────────────────────
try:
    yb = CC.y_burbuja
    chk("y_burbuja sin cabeza = centro en el 19 % del alto (la ref)", yb(260, None) == round(0.19 * 1920 - 260 / 2), yb(260, None))
    pelo = 700 - CC.TP.MARGEN_CABEZA
    chk("y_burbuja con cabeza (700-1100) = centro del hueco y 0 ↔ pelo", yb(260, (700, 1100)) == round((pelo - 260) / 2), yb(260, (700, 1100)))
    try:
        yb(260, (200, 600))
        chk("y_burbuja: cabeza alta sin hueco → ROJO (no la tapa)", False, "no cortó")
    except SystemExit:
        chk("y_burbuja: cabeza alta sin hueco → ROJO (no la tapa)", True)
    try:
        yb(260, (300, 700), y=400)
        chk("y_burbuja: y a mano sobre la cabeza → ROJO", False, "no cortó")
    except SystemExit:
        chk("y_burbuja: y a mano sobre la cabeza → ROJO", True)
    chk("y_burbuja: y a mano sobre la cabeza con tapar=True → se respeta", yb(260, (300, 700), y=400, tapar=True) == 400)
    chk("y_burbuja: y a mano que no toca la cabeza → se respeta", yb(260, (700, 1100), y=100) == 100)
except Exception as e:  # noqa: BLE001
    chk("cartel_chat.y_burbuja existe", False, repr(e)[:200])

# ───────────────────────── 3. CLI: --estilo burbuja + entrada desliza_blur de entradas.json ─────────────────────────
SRC = TMP / "src.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0x6a7a5a:s=1080x1920:r=30:d=2.6",
                "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                "-c:a", "aac", str(SRC)], check=True)


def correr(py, args, viejo=None, cwd=TMP):
    corr = ("import sys; v, real = sys.argv[1], sys.argv[2]; sys.argv = [real] + sys.argv[3:]; "
            "g = {'__name__': '__main__', '__file__': real}; "
            "exec(compile(open(v, encoding='utf-8').read(), real, 'exec'), g)")
    cmd = ([sys.executable, "-P", "-c", corr, str(viejo), str(py)] if viejo else [sys.executable, "-P", str(py)]) + args
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=cwd)
    return r.returncode, (r.stdout + r.stderr)


def cuadro(mp4, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.4f}", "-i", str(mp4), "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(1920, 1080, 3).astype(np.int64)


def n_azul(fr):
    r, g, b = fr[..., 0], fr[..., 1], fr[..., 2]
    return int(((b > 150) & (b - r > 90) & (b > g)).sum())


D = TMP / "cc"
items = TMP / "items.json"
items.write_text(json.dumps([{"texto": FRASE, "desde": 0.2, "hasta": 2.4, "entrada": "desliza_blur"}], ensure_ascii=False), encoding="utf-8")
rc, out = correr(CC_PY, [str(SRC), str(TMP / "b.mp4"), str(items), "--estilo", "burbuja", "--png-dir", str(D)])
rcv, outv = correr(CC_PY, [str(SRC), str(TMP / "bv.mp4"), str(items), "--estilo", "burbuja", "--png-dir", str(TMP / "ccv")], viejo=CC_VIEJO)
chk("ANTES: la copia de antes NO acepta --estilo burbuja (argparse)", rcv != 0, outv[-200:])
chk("cartel_chat --estilo burbuja corre (items sin «tipo» toman el --estilo)", rc == 0 and (TMP / "b.mp4").exists(), out[-400:])
if rc == 0:
    # mismo camino que `texto_pantalla --entrada desliza_blur` (P1): los ms MEDIDOS de entradas.json a 30 fps (17 cuadros = 566,7 ms,
    # redondeado a 567 → el cuadro 18 ya es el reposo; es el redondeo de P1, no se toca acá)
    ms_ent = EN.curva("desliza_blur")["ms"]
    n_ent = sum(1 for k in range(300) if k / 30 < ms_ent / 1000 - 1e-9)
    ent = sorted((D / "_anim").glob("*_e[0-9][0-9][0-9].png")) if (D / "_anim").exists() else []
    chk(f"entrada desliza_blur: {n_ent} cuadros de entrada ({ms_ent} ms de entradas.json, ≥ los {EN.cuadros('desliza_blur')} medidos)",
        len(ent) == n_ent >= EN.cuadros("desliza_blur"), len(ent))
    f_antes, f1, f_quieto = cuadro(TMP / "b.mp4", 0.1), cuadro(TMP / "b.mp4", 0.2 + 1 / 30 + 0.001), cuadro(TMP / "b.mp4", 1.5)
    nq = n_azul(f_quieto)
    chk("antes de --desde no hay burbuja", n_azul(f_antes) == 0, n_azul(f_antes))
    chk("cuadro 1 de la entrada: la burbuja todavía casi afuera, arriba (< 35 % del azul del quieto)", n_azul(f1) < 0.35 * nq, (n_azul(f1), nq))
    ys = np.where(((f_quieto[..., 2] > 150) & (f_quieto[..., 2] - f_quieto[..., 0] > 90)).any(1))[0]
    yc = (ys.min() + ys.max()) / 2 / 1920 if len(ys) else -1
    chk("sin cabeza en el video: burbuja centrada en el 19 % del alto (±1,5 %)", abs(yc - 0.19) <= 0.015, round(yc, 3))
    items.write_text(json.dumps([{"texto": FRASE, "desde": 0.2, "hasta": 2.4}], ensure_ascii=False), encoding="utf-8")
    rc2, out2 = correr(CC_PY, [str(SRC), str(TMP / "s.mp4"), str(items), "--estilo", "burbuja", "--png-dir", str(TMP / "cs")])
    if rc2 == 0:
        chk("sin entrada = TEXTO BÁSICO estático: el cuadro 1 ya es la burbuja entera (±3 %)",
            abs(n_azul(cuadro(TMP / "s.mp4", 0.2 + 1 / 30 + 0.001)) - nq) <= 0.03 * nq)
    else:
        chk("cartel_chat --estilo burbuja sin entrada corre", False, out2[-300:])

# ───────────────────────── 4. GOLDEN cartel_chat: ✅ / «Sin» sin --estilo = byte-igual a la copia de antes ─────────────────────────
items_g = TMP / "items_g.json"
items_g.write_text(json.dumps([{"texto": "Menos Agotado", "tipo": "check", "desde": 0.3, "hasta": 1.4, "y": 600},
                               {"texto": "Sin pastillas ni gotas raras", "tipo": "sin", "desde": 1.2, "hasta": 2.3, "y": 1100}],
                              ensure_ascii=False), encoding="utf-8")


def archivos(d):
    return {str(p.relative_to(d)).replace("\\", "/"): p.read_bytes() for p in d.rglob("*") if p.is_file()}


if not CC_VIEJO.exists():
    chk("golden cartel_chat: existe la copia de antes", False, str(CC_VIEJO))
else:
    res = []
    for k, viejo in (("v", CC_VIEJO), ("n", None)):
        d = TMP / f"g{k}"
        d.mkdir()
        rc_, o_ = correr(CC_PY, [str(SRC), str(d / "o.mp4"), str(items_g), "--png-dir", str(d)], viejo=viejo)
        res.append((rc_, archivos(d), o_.replace(str(d), "<D>")))
    (rv, av, ov), (rn, an_, on) = res
    dif = sorted(k for k in set(av) | set(an_) if av.get(k) != an_.get(k))
    chk(f"GOLDEN cartel_chat ✅ + «Sin»: rc {rv}/{rn}, {len(av)} archivos byte-iguales (PNG/MP4) y misma salida impresa",
        rv == rn == 0 and not dif and "o.mp4" in av and ov == on, (dif[:4], ov[-200:], on[-200:]))

# ───────────────────────── 5. texto_pantalla --radio-pct ─────────────────────────
TPD = TMP / "tp"
TPD.mkdir()
BASE = ["--video", str(SRC), "--out-video", str(TPD / "o.mp4"), "--out", str(TPD / "o.png"), "--desde", "0.0",
        "--hasta", "1.8", "--y-manual", "500", "--sin-hueco", "--tapar-cabeza", "--cartel"]


def correr_tp(args, viejo=False):
    for p in TPD.iterdir():
        shutil.rmtree(p) if p.is_dir() else p.unlink()
    rc_, o_ = correr(TP_PY, args, viejo=TP_VIEJO if viejo else None)
    return rc_, archivos(TPD), o_


def alfa(arch, k="o.png"):
    return np.asarray(Image.open(io.BytesIO(arch[k])).convert("RGBA"))[..., 3].astype(np.int64)


rv, _, ov = correr_tp(["ZUMBIDO", "--estilo", "negra", "--radio-pct", "35"] + BASE, viejo=True)
chk("ANTES: la copia de antes NO acepta --radio-pct (argparse)", rv != 0, ov[-200:])
rc0, a0, o0 = correr_tp(["ZUMBIDO", "--estilo", "negra"] + BASE)
rc1, a1, o1 = correr_tp(["ZUMBIDO", "--estilo", "negra", "--radio-pct", "35"] + BASE)
chk("texto_pantalla --radio-pct 35 corre", rc1 == 0 and "o.png" in a1, o1[-300:])
if rc0 == 0 and rc1 == 0:
    h1 = alfa(a1).shape[0]
    R0, R1 = radio_ajustado(alfa(a0)), radio_ajustado(alfa(a1))
    chk("sin --radio-pct: radio = RADIO 28 px (±2)", abs(R0 - 28) <= 2, R0)
    chk("--radio-pct 35, un renglón: radio = 35 % del alto de línea (= alto de la caja) ±3 px", abs(R1 - 0.35 * h1) <= 3, (R1, round(0.35 * h1)))
    sc = json.loads(a1["o.json"]) if "o.json" in a1 else {}
    chk("sidecar: radio_pct 35 queda escrito (sólo con el flag)", sc.get("radio_pct") == 35 and "radio_pct" not in (json.loads(a0["o.json"]) if "o.json" in a0 else {}),
        sorted(sc)[:12])
    # 1 vs 2 renglones con la MISMA letra (--fs fijo: con --cartel el fs depende del largo del texto)
    for camino, extra in (("caja entera (render)", ["--estilo", "negra", "--radio-pct", "15"]),
                          ("POR PALABRA (--palabras-estilo)", ["--estilo", "blanca", "--radio-pct", "35", "--palabras-estilo",
                                                               '[{"i": 0, "color": "rojo"}]'])):
        pct = float(extra[extra.index("--radio-pct") + 1])
        r1_, b1, o1_ = correr_tp(["ZUMBIDO", "--fs", "90"] + extra + BASE)
        r2_, b2, o2_ = correr_tp(["ZUMBIDO DE NOCHE", "--fs", "90"] + extra + BASE)
        if r1_ == 0 and r2_ == 0:
            Ra, ha = radio_ajustado(alfa(b1)), alfa(b1).shape[0]
            Rb, hb = radio_ajustado(alfa(b2)), alfa(b2).shape[0]
            s2 = json.loads(b2["o.json"]) if "o.json" in b2 else {}
            chk(f"--radio-pct {pct:g} camino {camino}, 1 renglón: radio = {pct:g} % del alto de línea ±3 px (≠ 28 fijo)",
                abs(Ra - pct / 100 * ha) <= 3 and abs(Ra - 28) > 5, (Ra, round(pct / 100 * ha)))
            chk(f"--radio-pct {pct:g} camino {camino}, 2 renglones: el MISMO radio que con 1 (sigue el alto de UN renglón)",
                s2.get("renglones") == 2 and abs(Rb - Ra) <= 2 and hb > 1.5 * ha, (Rb, Ra, hb, ha, s2.get("renglones")))
        else:
            chk(f"--radio-pct camino {camino} corre", False, (o1_ + o2_)[-300:])
    rc4, _, o4 = correr_tp(["ZUMBIDO", "--estilo", "negra", "--radio-pct", "50"] + BASE)
    chk("--radio-pct 50 (fuera de 15-35) → corta", rc4 != 0, o4[-200:])
    rc5, _, o5 = correr_tp(["ZUMBIDO", "--estilo", "contorno", "--radio-pct", "25"] + BASE)
    chk("--radio-pct con un estilo SIN caja (contorno) → corta (un pedido no se descarta en silencio)", rc5 != 0, o5[-200:])

# ───────────────────────── 6. GOLDEN texto_pantalla sin --radio-pct = byte-igual a la copia de antes de P7 ─────────────────────────
GOLD = [("negra", ["ZUMBIDO DE NOCHE", "--estilo", "negra"] + BASE), ("blanca 2 renglones", ["ZUMBIDO DE NOCHE QUE NO PARA NUNCA MÁS",
                                                                                         "--estilo", "blanca"] + BASE),
        ("roja por palabra", ["ZUMBIDO DE NOCHE", "--estilo", "roja", "--palabras-estilo", '[{"i": 1, "color": "amarillo"}]'] + BASE),
        ("verde --entrada desliza_blur", ["ZUMBIDO", "--estilo", "verde", "--entrada", "desliza_blur"] + BASE)]
if not TP_VIEJO.exists():
    chk("golden texto_pantalla: existe la copia de antes de P7", False, str(TP_VIEJO))
else:
    for nom, args in GOLD:
        rv, av, lv = correr_tp(args, viejo=True)
        rn, an_, ln = correr_tp(args)
        av = {k: v for k, v in av.items() if not k.endswith("_lista.txt")}
        an_ = {k: v for k, v in an_.items() if not k.endswith("_lista.txt")}
        dif = sorted(k for k in set(av) | set(an_) if av.get(k) != an_.get(k))
        chk(f"GOLDEN texto_pantalla «{nom}»: rc {rv}/{rn}, {len(av)} archivos byte-iguales (MP4/PNG/JSON)",
            rv == rn == 0 and not dif and "o.mp4" in av, (dif[:4], lv[-200:], ln[-200:]))

shutil.rmtree(TMP, ignore_errors=True)
print()
print(f"{len(FALLAS)} FALLA(S)" if FALLAS else "TODO VERDE")
sys.exit(1 if FALLAS else 0)
