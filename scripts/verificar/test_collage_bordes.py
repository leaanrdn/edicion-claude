# -*- coding: utf-8 -*-
"""test_collage_bordes.py — P9 COLLAGE-POLAROID (XCEPTION 17-11): I02 collage en los bordes · delta A06 (card girada + empuje) ·
giro final 1-2° de I01. Regla 17-11 (Leandro): cada imagen entra EN la palabra textual que la justifica (`por`, resuelta contra
timeline.json), nunca por cadencia ni cantidad. Forma copiada de test_stickers_chips.py (P3).

    python -P scripts/verificar/test_collage_bordes.py                 (rc 0 = todo verde)
    python -P scripts/verificar/test_collage_bordes.py --sin-reales    (sin el caso real H75 ad3)

1. card_redonda.py: GOLDEN sin flags = los 4 archivos byte-iguales a _viejos/card_redonda.antes-xc-1711.py · --marco-blanco 6 =
   borde blanco opaco y la foto adentro · --rot 4 = lienzo más grande, esquina transparente, giro HORARIO (+ = horario, la
   convención `giro0` de entradas.json; la ficha 06 «≈ −4°» se ve así).
2. cards_escalonadas.py: GOLDEN sin claves nuevas = PNG del cache + MP4 byte-iguales a _viejos/cards_escalonadas.antes-xc-1711.py ·
   "rot": 4 = mismo centro, más ancha, horario · "empuje": 14 = la card que ya está sube 14 px cuando entra la siguiente.
3. collage_bordes.py SINTÉTICO (gris 1080x1920, prefijo 0,4 s, _cabeza_cuello.json escrito a mano):
   - sin anclas → no escribe · 4 imágenes de _edicion.json[ad1].collage: cada una entra EN su palabra (+ prefijo), salen JUNTAS al
     fin de la oración de la última, fuera de la cabeza+cuello, ancho 22 % por defecto (17 % = el MÍNIMO, Leandro 17-11 P9d), pop
     desde 0 (cuadro 4 = final) DESDE SU ESQUINA
   - AGRUPADO (Leandro 17-11, reglas/BROLL.md § COLLAGE): TRIÁNGULO INVERTIDO de la ref 37 (arriba · abajo entre las dos · arriba…),
     NO perfecto (en cada fila la de la izquierda un poco más alta: 0,12-0,35 del alto; ref 0,20-0,27),
     cada par vecino se superpone APENAS, las no vecinas no se tocan, todas juntas (distancia entre centros ≤ 3 anchos) y PEGADAS a
     la cabeza+cuello (hueco ≤ 80 px, gate insert_cerca); nunca las 4 esquinas
   - CENTRADO en X (Leandro 17-11 P9c) · JUSTO DEBAJO DEL SUB a ≈35 px (P9d: un sub dibujado en final.mp4 y no en av_nosubs)
   - la cabeza tapa arriba → van abajo · primer plano → juntas y pegadas · poco lugar → más chicas, nunca < 17 % (AVISO) · sin
     lugar ni al 17 % → ERROR · re-correr = mismos bytes · --img pisa _edicion.json
   - ERROR (rc 2, no escribe): ancla que no está · repetida sin #n · imagen que no existe · sin `por` · 7 imágenes · ancho 15 / 40
   - anclas pegadas (< 0,5 s) → AVISO (escribe igual) · b-roll: ancla debajo → ERROR · cruza el b-roll → ERROR «partilo» ·
     la oración sigue bajo el b-roll → sale donde empieza el b-roll
   - FUSIÓN con P3 (emoji_sticker.py) en stickers.json: ninguno pisa al otro · --aplicar pega las imágenes
4. REAL (H75 ad3, Mentra; final.mp4 / av_nosubs.mp4 se LEEN, los json se copian a un temporal): 3 imágenes en «acostarte»,
   «sonar», «oído#1»; triángulo invertido agrupado, centrado en X, JUSTO DEBAJO del sub medido (hueco ≤ 40 px) aunque se monte
   sobre el frasco (el producto NO es obstáculo, P9d), ancho ≥ 17 %; ninguna caja toca la cabeza+cuello (rembg) ni la cara (YuNet).
"""
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8")
REPO = Path(__file__).resolve().parents[2]
COMP = REPO / "scripts" / "componer"
CR, CR_VIEJO = COMP / "card_redonda.py", COMP / "_viejos" / "card_redonda.antes-xc-1711.py"
CE, CE_VIEJO = COMP / "cards_escalonadas.py", COMP / "_viejos" / "cards_escalonadas.antes-xc-1711.py"
COL = COMP / "collage_bordes.py"
EMO = COMP / "emoji_sticker.py"
REAL = Path.home() / "Downloads" / "H75" / "ad3" / "edit"
PY = sys.executable
FPS = 30
PRE = 0.4
REALES = "--sin-reales" not in sys.argv
FALLAS = []
sys.path.insert(0, str(REPO / "scripts"))
from comun import zonas as Z  # noqa: E402


def chk(nombre, ok, info=""):
    print(("ok   " if ok else "FALLA ") + nombre + (f"  ({str(info)[-600:]})" if not ok and str(info) else ""))
    if not ok:
        FALLAS.append(nombre)


def corre(script, *extra, env=None):
    if not Path(script).exists():
        return subprocess.CompletedProcess([], 2, f"no existe {script}", "")
    return subprocess.run([PY, "-P", str(script), *[str(x) for x in extra]], capture_output=True, text=True, encoding="utf-8",
                          errors="replace", env=env)


def lee(p, default=None):
    return json.loads(Path(p).read_text(encoding="utf-8")) if Path(p).exists() else default


def byts(p):
    return Path(p).read_bytes() if Path(p).exists() else None


def g(t):
    return round(t * FPS) / FPS


def rgba(p):
    return np.asarray(Image.open(p).convert("RGBA"))


def probe(p, campos="pix_fmt,width,height"):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                        f"stream={campos},nb_read_packets", "-of", "json", str(p)], capture_output=True, text=True)
    return (json.loads(r.stdout or "{}").get("streams") or [{}])[0]


def cuadros_rgba(mov):
    i = probe(mov)
    w, h = int(i["width"]), int(i["height"])
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mov), "-f", "rawvideo", "-pix_fmt", "rgba", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(-1, h, w, 4)


def caja_alfa(fr, umbral=128):
    m = fr[..., 3] > umbral
    xs, ys = np.where(m.any(0))[0], np.where(m.any(1))[0]
    return (0, 0, 0, 0) if not len(xs) else (int(xs[0]), int(ys[0]), int(xs[-1]) + 1, int(ys[-1]) + 1)


def cuadro(p, t, w=1080, h=1920):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(p), "-frames:v", "1", "-f", "rawvideo", "-pix_fmt",
                        "rgb24", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(h, w, 3)


def caja_color(fr, canal):
    """caja del color puro `canal` (0 rojo · 2 azul) en un cuadro rgb24."""
    o = [c for c in range(3) if c != canal]
    m = (fr[..., canal] > 160) & (fr[..., o[0]] < 100) & (fr[..., o[1]] < 100)
    xs, ys = np.where(m.any(0))[0], np.where(m.any(1))[0]
    return (0, 0, 0, 0) if not len(xs) else (int(xs[0]), int(ys[0]), int(xs[-1]) + 1, int(ys[-1]) + 1), m


# ======================================================================= 1. card_redonda
def card_redonda(tmp):
    src = tmp / "captura.png"
    im = Image.new("RGB", (600, 400), (30, 120, 200))
    d = ImageDraw.Draw(im)
    d.rectangle((40, 40, 300, 200), fill=(240, 200, 40))
    d.ellipse((350, 120, 560, 360), fill=(200, 40, 60))
    im.save(src)
    pre = tmp / "golden" / "x"
    sal = [Path(str(pre) + s) for s in ("-card.png", "-card-sombra.png", "-card-pop.mov", "-card.json")]
    r1 = corre(CR_VIEJO, src, "--out", pre, "--forzar")
    viejo = [byts(p) for p in sal]
    r2 = corre(CR, src, "--out", pre, "--forzar")
    nuevo = [byts(p) for p in sal]
    chk("card_redonda sin flags: GOLDEN byte-igual (png · sombra · mov · json vs _viejos)",
        r1.returncode == 0 and r2.returncode == 0 and all(viejo) and viejo == nuevo,
        (r1.stdout + r1.stderr + r2.stdout + r2.stderr)[-300:] + str([a == b for a, b in zip(viejo, nuevo)]))
    chk("card_redonda sin flags: el sidecar no suma claves nuevas", "marco_blanco" not in (lee(sal[3]) or {}) and "rot" not in (lee(sal[3]) or {}))

    pm = tmp / "marco" / "x"
    r = corre(CR, src, "--out", pm, "--ancho", "300", "--marco-blanco", "6", "--unsharp", "0", "--sin-pop")
    chk("--marco-blanco 6: rc 0", r.returncode == 0, r.stdout + r.stderr)
    if r.returncode == 0:
        c = rgba(str(pm) + "-card.png")
        alto = round(400 * 288 / 600) + 12
        chk(f"--marco-blanco 6: card 300x{alto} (la foto a 288 + 6 por lado)", c.shape[:2] == (alto, 300), c.shape)
        chk("--marco-blanco 6: borde blanco opaco", tuple(c[alto // 2, 3]) == (255, 255, 255, 255) and tuple(c[2, 150]) == (255, 255, 255, 255),
            (c[alto // 2, 3], c[2, 150]))
        chk("--marco-blanco 6: la foto adentro (azul)", np.abs(c[150, 54, :3].astype(int) - (30, 120, 200)).max() <= 8, c[150, 54])
        chk("--marco-blanco 6: esquina redondeada transparente", c[0, 0, 3] == 0, c[0, 0])
        chk("--marco-blanco 6: sidecar marco_blanco 6", (lee(str(pm) + "-card.json") or {}).get("marco_blanco") == 6)

    pr = tmp / "rot" / "x"
    r = corre(CR, src, "--out", pr, "--ancho", "300", "--rot", "4", "--sin-pop")
    chk("--rot 4: rc 0", r.returncode == 0, r.stdout + r.stderr)
    if r.returncode == 0:
        c = rgba(str(pr) + "-card.png")
        h, w = c.shape[:2]
        chk("--rot 4: lienzo > 300x200 y esquina transparente", w > 300 and h > 200 and c[0, 0, 3] == 0, (w, h, c[0, 0]))

        def arriba(x):
            return int(np.argmax(c[:, x, 3] > 128))
        chk("--rot 4 = HORARIO (+ = horario, giro0): el borde de arriba baja hacia la derecha",
            arriba(int(w * 0.3)) < arriba(int(w * 0.7)) - 5, (arriba(int(w * 0.3)), arriba(int(w * 0.7))))
        s = lee(str(pr) + "-card.json") or {}
        chk("--rot 4: sidecar rot 4 + px sin girar", s.get("rot") == 4 and s.get("px_sin_rotar") == [300, 200], s.get("rot"))
        rs = rgba(str(pr) + "-card-sombra.png")
        chk("--rot 4: la -sombra.png es la card girada + pad", rs.shape[1] == w + 2 * 48 and rs.shape[0] == h + 2 * 48, rs.shape)


# ======================================================================= 2. cards_escalonadas
def cards_escalonadas(tmp):
    raiz = tmp / "ce"
    (raiz / "ad1" / "edit").mkdir(parents=True)
    cards = raiz / "ad1" / "cards"
    cards.mkdir()
    video = raiz / "base.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0x707070:s=540x960:r=30:d=1.6", "-f", "lavfi", "-i",
                    "anullsrc=r=48000:cl=stereo", "-t", "1.6", "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-shortest", str(video)], check=True)
    for nombre, col in (("rojo", (230, 20, 20)), ("azul", (20, 40, 230))):
        im = Image.new("RGB", (400, 240), col)
        ImageDraw.Draw(im).rectangle((40, 100, 360, 140), fill=(255, 255, 255))
        im.save(cards / f"{nombre}.png")
    base = [{"fuente": str(cards / "rojo.png"), "ancho": 200, "x": 60, "y": 400, "t0": 0.2, "t1": 1.4, "radio": 18},
            {"fuente": str(cards / "azul.png"), "ancho": 200, "x": 300, "y": 400, "t0": 0.8, "t1": 1.4}]

    def spec(nombre, d):
        p = cards / nombre
        p.write_text(json.dumps(d), encoding="utf-8")
        return p
    s0 = spec("cards.json", {"cards": base})
    env = dict(os.environ, PYTHONPATH=str(COMP))       # el viejo busca limpiar_comentarios al lado de sí mismo (_viejos/)
    r1 = corre(CE_VIEJO, video, s0, "--out", raiz / "viejo.mp4", env=env)
    viejo = [byts(cards / "rojo_200.png"), byts(cards / "azul_200.png"), byts(raiz / "viejo.mp4")]
    r2 = corre(CE, video, s0, "--out", raiz / "nuevo.mp4")
    nuevo = [byts(cards / "rojo_200.png"), byts(cards / "azul_200.png"), byts(raiz / "nuevo.mp4")]
    chk("cards_escalonadas sin claves nuevas: GOLDEN byte-igual (2 PNG del cache + MP4 vs _viejos)",
        r1.returncode == 0 and r2.returncode == 0 and all(viejo) and viejo == nuevo,
        (r1.stdout + r1.stderr + r2.stdout + r2.stderr)[-300:] + str([a == b for a, b in zip(viejo, nuevo)]))

    rot = [dict(base[0], rot=4), base[1]]
    r = corre(CE, video, spec("cards_rot.json", {"cards": rot}), "--out", raiz / "rot.mp4")
    chk("\"rot\": 4 → rc 0 + cache con su nombre (rojo_200_r4.png)", r.returncode == 0 and (cards / "rojo_200_r4.png").exists(),
        r.stdout + r.stderr)
    if r.returncode == 0 and (raiz / "nuevo.mp4").exists():
        bg, _ = caja_color(cuadro(raiz / "nuevo.mp4", 0.5, 540, 960), 0)
        br, m = caja_color(cuadro(raiz / "rot.mp4", 0.5, 540, 960), 0)
        cg, cr = ((bg[0] + bg[2]) / 2, (bg[1] + bg[3]) / 2), ((br[0] + br[2]) / 2, (br[1] + br[3]) / 2)
        chk("\"rot\": 4 → mismo centro (±2 px) y más ancha", abs(cg[0] - cr[0]) <= 2 and abs(cg[1] - cr[1]) <= 2
            and br[2] - br[0] >= bg[2] - bg[0] + 6, (bg, br))
        xa, xb = br[0] + int(0.25 * (br[2] - br[0])), br[0] + int(0.75 * (br[2] - br[0]))
        ya, yb = int(np.argmax(m[:, xa])), int(np.argmax(m[:, xb]))
        chk("\"rot\": 4 = HORARIO (el borde de arriba baja hacia la derecha)", ya < yb - 3, (ya, yb))

    r = corre(CE, video, spec("cards_emp.json", {"empuje": 14, "cards": base}), "--out", raiz / "emp.mp4")
    chk("\"empuje\": 14 → rc 0", r.returncode == 0, r.stdout + r.stderr)
    if r.returncode == 0:
        a, _ = caja_color(cuadro(raiz / "emp.mp4", 0.5, 540, 960), 0)
        b, _ = caja_color(cuadro(raiz / "emp.mp4", 1.0, 540, 960), 0)
        az, _ = caja_color(cuadro(raiz / "emp.mp4", 1.0, 540, 960), 2)
        chk("\"empuje\": 14 → la card que estaba sube 14 px (±1) cuando entra la siguiente", abs((a[1] - b[1]) - 14) <= 1, (a, b))
        chk("\"empuje\": 14 → la que entra no se mueve (y 400 ±1)", abs(az[1] - 400) <= 1, az)
        g0, _ = caja_color(cuadro(raiz / "nuevo.mp4", 1.0, 540, 960), 0)
        chk("sin \"empuje\" la card no se mueve", abs(g0[1] - a[1]) <= 1, (g0, a))


# ======================================================================= 3. collage_bordes
GUION = ("Hola. Me zumba el oído todas las noches. El oído me pide silencio, la cama tranquila, el celular lejos y la campana "
         "callada. ¿Dormís mal? Probá Mentra hoy mismo. Gracias.")
CABEZA = {"desde": 0.0, "hasta": 999.0, "top": 250, "cuello": 1000, "x0": 330, "x1": 750, "muestras": 4, "v": 2}
PEDIDO = [{"img": "oreja", "por": "oído#2"}, {"img": "silencio", "por": "silencio"}, {"img": "durmiendo", "por": "cama"},
          {"img": "celular", "por": "celular"}]


def fixture():
    raiz = Path(tempfile.mkdtemp(prefix="test_collage_"))
    E = raiz / "ad1" / "edit"
    E.mkdir(parents=True)
    words, t = [], 0.5
    for x in GUION.split():
        words.append({"take": 0, "text": x, "s": round(t, 3), "e": round(t + 0.32, 3)})
        t += 0.36 + (0.3 if x[-1] in ".?" else 0)
    out_end = round(t + 0.3 + PRE, 3)
    (E / "timeline.json").write_text(json.dumps({"out_end": out_end, "prefijo_s": PRE, "sufijo_s": 0.0, "words": words},
                                                ensure_ascii=False), encoding="utf-8")
    for n in ("final.mp4", "av_nosubs.mp4"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x707070:s=1080x1920:r={FPS}:d={out_end}",
                        "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", str(E / n)], check=True)
    cabeza(E, CABEZA)
    return raiz, E, words


def cabeza(E, rec):
    (E / "_cabeza_cuello.json").write_text(json.dumps({"tramos": [rec]}), encoding="utf-8")


def edicion(raiz, ad, d):
    (raiz / "_edicion.json").write_text(json.dumps({ad: d}, ensure_ascii=False), encoding="utf-8")


def palabra(words, txt, k=1):
    return [w for w in words if w["text"].strip(".,¿?") == txt][k - 1]


def mios(PL):
    return [x for x in lee(PL, []) if x.get("_por") == "collage_bordes"]


def inter(a, b):
    return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))


def area(c):
    return (c[2] - c[0]) * (c[3] - c[1])


def hueco(a, b):
    """distancia entre dos rectángulos (0 si se tocan)."""
    dx = max(b[0] - a[2], a[0] - b[2], 0)
    dy = max(b[1] - a[3], a[1] - b[3], 0)
    return math.hypot(dx, dy)


def zigzag(P):
    """(ok, info) TRIÁNGULO INVERTIDO de la ref 37 (Leandro 17-11 «entre inserts hacen un triángulo invertido entre sus puntas/lados y
    uno siempre superpuesto o siendo superpuesto apenas de otro»): por orden de entrada arriba · abajo · arriba…; la de abajo con el
    centro ENTRE sus dos vecinas; cada par vecino se superpone APENAS (0 < área ∩ ≤ 25 % de la menor · lado 8-32 % del ancho; medido
    en la ref 10-26 %); las no vecinas no se tocan."""
    c = [e["caja"] for e in sorted(P, key=lambda e: e["desde"])]
    cx = [(b[0] + b[2]) / 2 for b in c]
    malos = []
    for k in range(1, len(c)):
        a, b = c[k - 1], c[k]
        h = min(a[3] - a[1], b[3] - b[1])
        arriba, abajo = (a, b) if k % 2 else (b, a)
        if abajo[1] - arriba[1] < 0.3 * h:
            malos.append(f"{k}: la de abajo no baja ≥ 30 % (Δy {abajo[1] - arriba[1]})")
        fr = inter(a, b) / min(area(a), area(b))
        lado = (min(a[2], b[2]) - max(a[0], b[0])) / min(a[2] - a[0], b[2] - b[0])
        if not (0 < fr <= 0.25 and 0.08 <= lado <= 0.32):
            malos.append(f"{k - 1}-{k}: solape área {fr:.2f} · lado {lado:.2f}")
    for k in range(1, len(c) - 1, 2):
        if not min(cx[k - 1], cx[k + 1]) < cx[k] < max(cx[k - 1], cx[k + 1]):
            malos.append(f"{k}: no queda ENTRE sus vecinas")
    malos += [f"{i}-{j}: no vecinas se tocan" for i in range(len(c)) for j in range(i + 2, len(c)) if inter(c[i], c[j]) > 0]
    # NO perfecto (Leandro 17-11 «la de la izquierda está un poco más elevada que la de la derecha»): en cada fila, de izquierda a
    # derecha, cada una arranca más abajo que la de su izquierda: (top der − top izq) / alto izq = 0,20-0,27 medido en la ref 37 (± 0,08)
    for fila in (0, 1):
        f = sorted((c[k] for k in range(fila, len(c), 2)), key=lambda b: b[0])
        for iz, de in zip(f, f[1:]):
            dn = (de[1] - iz[1]) / (iz[3] - iz[1])
            if not 0.12 <= dn <= 0.35:
                malos.append(f"fila {'abajo' if fila else 'arriba'}: la izq. no va un poco más alta que la der. ((top der − top izq)/alto "
                             f"{dn:.2f}, ref 37: 0,20-0,27)")
    return not malos, (malos, c)


def junto(P):
    """distancia máxima entre centros ≤ 3 × el ancho mayor (la ref 33 dispersa en esquinas da ≈ 8 anchos)."""
    cs = [((e["caja"][0] + e["caja"][2]) / 2, (e["caja"][1] + e["caja"][3]) / 2) for e in P]
    w = max(e["caja"][2] - e["caja"][0] for e in P)
    d = max((math.dist(a, b) for i, a in enumerate(cs) for b in cs[i + 1:]), default=0)
    return d <= 3 * w, (round(d), w)


def grupo(P):
    c = [e["caja"] for e in P]
    return (min(b[0] for b in c), min(b[1] for b in c), max(b[2] for b in c), max(b[3] for b in c))


TOL_CENTRO = 6
ANCHO_DEF, ANCHO_MIN = 22, 17      # Leandro 17-11 P9d: «ese sí que es el mínimo» (17) · «un poco más grandes» (ref 37: 22-35 %)
SUB = (340, 1030, 740, 1100)       # sub dibujado (x0, y0, x1, y1) debajo de CABEZA (cuello 1000)


def centrado(P):
    """Leandro 17-11 «el collage va centrado en X»: el centro de la caja del GRUPO entero en x = 540 (± TOL_CENTRO px)."""
    if not P:
        return False, "sin entradas"
    gr = grupo(P)
    cx = (gr[0] + gr[2]) / 2
    return abs(cx - 540) <= TOL_CENTRO, (cx, gr)


def collage(tmp):
    raiz, E, words = fixture()
    PL = E / "stickers.json"
    try:
        edicion(raiz, "ad1", {})
        r = corre(COL, E)
        chk("collage sin anclas: rc 0 y no escribe stickers.json", r.returncode == 0 and not PL.exists(), r.stdout + r.stderr)

        edicion(raiz, "ad1", {"collage": PEDIDO})
        r = corre(COL, E)
        P = mios(PL)
        chk("collage de _edicion.json (4 imágenes): rc 0 + 4 entradas", r.returncode == 0 and len(P) == 4, r.stdout + r.stderr)
        if len(P) == 4:
            P = sorted(P, key=lambda e: e["desde"])
            esper = [g(palabra(words, "oído", 2)["s"]) + PRE, g(palabra(words, "silencio")["s"]) + PRE,
                     g(palabra(words, "cama")["s"]) + PRE, g(palabra(words, "celular")["s"]) + PRE]
            chk("cada imagen entra EN su palabra (+ prefijo, a la grilla)", all(abs(e["desde"] - x) < 0.02 for e, x in zip(P, esper)),
                ([e["desde"] for e in P], esper))
            fin = g(palabra(words, "callada")["e"]) + PRE
            chk("salen JUNTAS al fin de la oración de la última", all(abs(e["hasta"] - fin) < 0.02 for e in P), ([e["hasta"] for e in P], fin))
            chk("entradas con por/_por/tipo collage/img", all(e.get("tipo") == "collage" and e.get("img") and e.get("por") for e in P),
                P[0])
            chk("«oído#2» guarda n 2", P[0].get("por") == "oído" and P[0].get("n") == 2, P[0])
            cajas = [e["caja"] for e in P]
            ok, info = zigzag(P)
            chk("AGRUPADO: triángulo invertido (arriba · abajo ENTRE las dos · arriba…), vecinas apenas superpuestas", ok, info)
            ok, info = junto(P)
            chk("AGRUPADO: todas juntas (distancia entre centros ≤ 3 anchos; dispersas en esquinas ≈ 8)", ok, info)
            cab = (CABEZA["x0"], CABEZA["top"], CABEZA["x1"], CABEZA["cuello"])
            chk("AGRUPADO: pegado a la cabeza+cuello (hueco ≤ 80 px, insert_cerca)", hueco(grupo(P), cab) <= 80, (grupo(P), cab))
            chk(f"CENTRADO en X: el centro del grupo en x 540 (± {TOL_CENTRO} px)", *centrado(P))
            chk("AGRUPADO: las más viejas debajo (stickers.json en orden de entrada)",
                [e["desde"] for e in mios(PL)] == sorted(e["desde"] for e in mios(PL)))
            chk("ninguna caja toca la cabeza+cuello de _cabeza_cuello.json (holgura ≥ 19)", all(Z.holgura(c, cab) >= 19 for c in cajas),
                [(c, Z.holgura(c, cab)) for c in cajas])
            px = round(ANCHO_DEF / 100 * 1080)
            chk(f"ancho por defecto {ANCHO_DEF} % = {px} px (> {ANCHO_MIN} % = el mínimo; la caja girada ≤ +8 %)",
                all(px - 2 <= c[2] - c[0] <= px * 1.08 for c in cajas), cajas)
            rots = [e.get("rot") for e in P]
            chk("giro 1-2° alternado (I01)", all(r_ and 1 <= abs(r_) <= 2 for r_ in rots) and all(a * b < 0 for a, b in zip(rots, rots[1:])), rots)
            chk("post_fx overlay_card por imagen", all((e.get("post_fx") or {}).get("paso") == "overlay_card" for e in P))
            mov = E / P[0]["mov"]
            i = probe(mov)
            chk(".mov ProRes 4444 con alfa", i.get("pix_fmt", "").startswith("yuva"), i)
            fr = cuadros_rgba(mov)
            chk(".mov: round(dura·30) cuadros", len(fr) == round((P[0]["hasta"] - P[0]["desde"]) * FPS), (len(fr), P[0]))
            chk(".mov: cuadro 0 casi invisible (pop desde 0)", fr[0][..., 3].max() < 60, fr[0][..., 3].max())
            b4 = caja_alfa(fr[4])
            c0 = P[0]["caja"]
            chk(".mov: cuadro 4 = tamaño final (±4 px)", abs((b4[2] - b4[0]) - (c0[2] - c0[0])) <= 4, (b4, c0))
            borde = fr[-1][(b4[1] + b4[3]) // 2, b4[0] + 5]
            chk(".mov: marco blanco en el borde de la foto", int(borde[:3].min()) >= 230 and borde[3] >= 250, borde)
            b2, bf = caja_alfa(fr[2], 60), caja_alfa(fr[-1], 60)
            esq = [abs(b2[i] - bf[i]) <= 4 and abs(b2[j] - bf[j]) <= 4 for i, j in ((0, 1), (2, 1), (0, 3), (2, 3))]
            chk(".mov: entra DESDE SU ESQUINA (ficha 37 R8): a mitad del pop una esquina ya está en su lugar",
                (b2[2] - b2[0]) < (bf[2] - bf[0]) - 20 and sum(esq) == 1, (b2, bf, esq))
        uno = byts(PL)
        r = corre(COL, E)
        chk("re-correr = mismos bytes", r.returncode == 0 and byts(PL) == uno, r.stdout + r.stderr)

        # --- la cabeza tapa toda la mitad de arriba → van abajo
        cabeza(E, dict(CABEZA, top=0, cuello=760, x0=0, x1=1080))
        edicion(raiz, "ad1", {"collage": PEDIDO[:2]})
        r = corre(COL, E)
        P = mios(PL)
        chk("cabeza+cuello arriba: rc 0 y las dos van debajo del cuello (+20)",
            r.returncode == 0 and len(P) == 2 and all(e["caja"][1] >= 780 for e in P), r.stdout + r.stderr + str([e["caja"] for e in P]))
        chk("cabeza+cuello arriba: el grupo centrado en X", *centrado(P))

        # --- CABEZA DESCENTRADA (100-560): el grupo NO se va al costado libre de la cabeza; va centrado en X y baja debajo del cuello
        DC = dict(CABEZA, x0=100, x1=560)
        cabeza(E, DC)
        edicion(raiz, "ad1", {"collage": PEDIDO[:3]})
        r = corre(COL, E)
        P = mios(PL)
        cab = (DC["x0"], DC["top"], DC["x1"], DC["cuello"])
        chk("cabeza descentrada: rc 0 y entran las 3", r.returncode == 0 and len(P) == 3, r.stdout + r.stderr)
        chk(f"cabeza descentrada: el grupo centrado en X (± {TOL_CENTRO} px), nunca corrido de costado", *centrado(P))
        chk("cabeza descentrada: sin tocar la cabeza+cuello (holgura ≥ 19) y pegado debajo (≤ 80 px)",
            len(P) == 3 and all(Z.holgura(e["caja"], cab) >= 19 for e in P) and hueco(grupo(P), cab) <= 80,
            [(e["caja"], Z.holgura(e["caja"], cab)) for e in P])

        # --- PRIMER PLANO (la caja medida en H75 ad3: 194-888 x 146-876): las 4 juntas en triángulo, pegadas, sin tocar la cabeza
        PP = dict(CABEZA, top=146, cuello=876, x0=194, x1=888)
        cabeza(E, PP)
        edicion(raiz, "ad1", {"collage": PEDIDO})
        r = corre(COL, E)
        P = mios(PL)
        cab = (PP["x0"], PP["top"], PP["x1"], PP["cuello"])
        chk("primer plano: rc 0 y entran las 4", r.returncode == 0 and len(P) == 4, r.stdout + r.stderr)
        chk("primer plano: ninguna toca la cabeza+cuello (holgura ≥ 19)", len(P) == 4 and all(Z.holgura(e["caja"], cab) >= 19 for e in P),
            [(e["caja"], Z.holgura(e["caja"], cab)) for e in P])
        chk("primer plano: triángulo invertido, juntas y pegadas (≤ 80 px)", len(P) == 4 and zigzag(P)[0] and junto(P)[0]
            and hueco(grupo(P), cab) <= 80, (zigzag(P)[1], junto(P)[1], grupo(P)) if P else r.stdout)
        chk("primer plano: el grupo centrado en X", *centrado(P))

        # --- SUB debajo de la cabeza (Leandro 17-11 P9d «lo más viable es ponerlos justo debajo del subtítulo»): el grupo va JUSTO
        # DEBAJO del sub, pegado ≈35 px (BROLL § Insert PEGADO), centrado; el sub = una caja blanca en final.mp4 y no en av_nosubs
        gris = E / "_gris.mp4"
        shutil.copy2(E / "final.mp4", gris)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(gris), "-vf",
                        f"drawbox=x={SUB[0]}:y={SUB[1]}:w={SUB[2] - SUB[0]}:h={SUB[3] - SUB[1]}:color=white:t=fill",
                        "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", str(E / "final.mp4")], check=True)
        cabeza(E, CABEZA)
        edicion(raiz, "ad1", {"collage": PEDIDO[:3]})
        r = corre(COL, E)
        P = mios(PL)
        gr = grupo(P) if P else (0, 0, 0, 0)
        chk("SUB: rc 0 y entran las 3", r.returncode == 0 and len(P) == 3, r.stdout + r.stderr)
        chk("SUB: el grupo JUSTO DEBAJO del sub, ≈35 px de aire (32-50 contra la caja dibujada: ni pegoteado ni flotando)",
            len(P) == 3 and 32 <= gr[1] - SUB[3] <= 50, (gr, SUB, gr[1] - SUB[3]))
        chk("SUB: ninguna toca el sub (holgura ≥ 19) y el grupo centrado en X",
            len(P) == 3 and all(Z.holgura(e["caja"], SUB) >= 19 for e in P) and centrado(P)[0], (centrado(P), [e["caja"] for e in P]))
        chk(f"SUB: ancho por defecto {ANCHO_DEF} % (entra)", len(P) == 3 and all(e["ancho"] == ANCHO_DEF for e in P),
            [e["ancho"] for e in P])
        shutil.copy2(gris, E / "final.mp4")

        # --- POCO LUGAR: la cabeza+cuello baja hasta y 1500 → 376 px abajo: al 22 % no entra → más chicas, NUNCA < 17 %, con AVISO
        cabeza(E, dict(CABEZA, top=0, cuello=1500, x0=0, x1=1080))
        edicion(raiz, "ad1", {"collage": PEDIDO[:2]})
        r = corre(COL, E)
        P = mios(PL)
        chk(f"poco lugar: rc 0, las 2 más chicas pero ≥ {ANCHO_MIN} % (el mínimo), debajo del cuello, con AVISO achicada",
            r.returncode == 0 and len(P) == 2 and all(ANCHO_MIN <= e["ancho"] < ANCHO_DEF and e["caja"][1] >= 1520 for e in P)
            and "achic" in r.stdout, r.stdout + r.stderr + str([(e["ancho"], e["caja"]) for e in P]))
        chk("poco lugar: el grupo achicado sigue centrado en X", *centrado(P))

        # --- SIN LUGAR ni al 17 %: la cabeza+cuello baja hasta y 1640 → 236 px abajo: ERROR, nunca más chicas que el mínimo
        cabeza(E, dict(CABEZA, top=0, cuello=1640, x0=0, x1=1080))
        antes = byts(PL)
        r = corre(COL, E)
        chk(f"sin lugar ni al {ANCHO_MIN} %: ERROR rc 2 (nunca < {ANCHO_MIN} %), no escribe",
            r.returncode == 2 and f"{ANCHO_MIN} %" in r.stdout and byts(PL) == antes, r.stdout + r.stderr)
        cabeza(E, CABEZA)
        edicion(raiz, "ad1", {"collage": PEDIDO})
        corre(COL, E)
        uno = byts(PL)

        # --- errores: no escriben
        for nombre, ped, extra, pista in (
                ("ancla que no está → parecidas", [{"img": "oreja", "por": "zumbido"}], (), "Parecidas"),
                ("repetida sin #n → candidatas", [{"img": "oreja", "por": "oído"}], (), "2 veces"),
                ("imagen que no existe → lista", [{"img": "unicornio", "por": "cama"}], (), "oreja"),
                ("item sin por → ERROR", [{"img": "oreja"}], (), "sin `por`"),
                ("7 imágenes → ERROR (6 lugares)", [{"img": "oreja", "por": w} for w in
                                                   ("pide", "silencio", "cama", "tranquila", "celular", "lejos", "campana")], (), "6"),
                (f"ancho 15 < {ANCHO_MIN} % = debajo del mínimo (Leandro 17-11)", [dict(PEDIDO[1], ancho=15)], (), f"{ANCHO_MIN}"),
                ("ancho 40 > 35 % (ref 37)", [dict(PEDIDO[1], ancho=40)], (), "35")):
            edicion(raiz, "ad1", {"collage": ped})
            r = corre(COL, E, *extra)
            chk(f"ERROR {nombre}", r.returncode == 2 and pista in r.stdout and byts(PL) == uno, r.stdout + r.stderr)
        r = corre(COL, E, "--img", "oreja", "zumbido")
        chk("ERROR por CLI --img (ancla que no está)", r.returncode == 2 and "Parecidas" in r.stdout and byts(PL) == uno, r.stdout + r.stderr)

        # --- pegadas → AVISO
        edicion(raiz, "ad1", {"collage": [{"img": "oreja", "por": "pide"}, {"img": "silencio", "por": "silencio"}]})
        r = corre(COL, E)
        chk("anclas pegadas (0,36 s) → AVISO pegadas (escribe igual)", r.returncode == 0 and "AVISO" in r.stdout and "pegad" in r.stdout
            and len(mios(PL)) == 2, r.stdout + r.stderr)

        # --- b-roll
        T = round(palabra(words, "y")["s"] - 0.05, 3)
        (E / "split.json").write_text(json.dumps({"planos": [{"t0": T, "t1": T + 1.5, "modo": "full"}]}), encoding="utf-8")
        edicion(raiz, "ad1", {"collage": PEDIDO})
        r = corre(COL, E)
        P = mios(PL)
        fin_b = math.floor(T * FPS + 1e-6) / FPS + PRE
        chk("la oración sigue bajo el b-roll → salen donde empieza el b-roll", r.returncode == 0 and len(P) == 4
            and all(abs(e["hasta"] - fin_b) < 0.02 for e in P), r.stdout + r.stderr + str([e["hasta"] for e in P]) + f" {fin_b}")
        uno = byts(PL)
        edicion(raiz, "ad1", {"collage": [{"img": "campana", "por": "campana"}]})
        r = corre(COL, E)
        chk("ancla debajo del b-roll → ERROR", r.returncode == 2 and "b-roll" in r.stdout and byts(PL) == uno, r.stdout + r.stderr)
        (E / "split.json").write_text(json.dumps({"planos": [{"t0": T, "t1": T + 0.5, "modo": "full"}]}), encoding="utf-8")
        edicion(raiz, "ad1", {"collage": [{"img": "celular", "por": "celular"}, {"img": "durmiendo", "por": "Dormís"}]})
        r = corre(COL, E)
        chk("el collage cruza un b-roll → ERROR «partilo»", r.returncode == 2 and "partilo" in r.stdout and byts(PL) == uno,
            r.stdout + r.stderr)
        (E / "split.json").unlink()

        # --- fusión con P3
        PL.unlink(missing_ok=True)
        r = corre(EMO, E, "--sticker", "campana", "zumba")
        p3 = [x for x in lee(PL, []) if x.get("_por") == "emoji_sticker"]
        edicion(raiz, "ad1", {"collage": PEDIDO})
        r2 = corre(COL, E)
        todo = lee(PL, [])
        chk("FUSIÓN: el sticker de P3 queda intacto + 4 del collage", r.returncode == 0 and r2.returncode == 0 and len(p3) == 1
            and [x for x in todo if x.get("_por") == "emoji_sticker"] == p3 and len(mios(PL)) == 4, r.stdout + r2.stdout + r2.stderr)
        antes = mios(PL)
        r = corre(EMO, E, "--sticker", "campana", "zumba")
        chk("FUSIÓN: re-correr P3 no toca el collage", r.returncode == 0 and mios(PL) == antes, r.stdout + r.stderr)

        # --- --img pisa _edicion.json
        r = corre(COL, E, "--img", "oreja", "oído#2", "--img", "campana", "campana")
        P = mios(PL)
        chk("--img pisa _edicion.json: 2 entradas (oído n 2 · campana)", r.returncode == 0 and len(P) == 2
            and {(e["por"], e.get("n")) for e in P} == {("oído", 2), ("campana", None)}, r.stdout + r.stderr)

        # --- --aplicar
        corre(COL, E)
        P = sorted(mios(PL), key=lambda e: e["desde"])
        out = raiz / "aplicado.mp4"
        r = corre(COL, E, "--aplicar", "--video", E / "final.mp4", "--out-video", out)
        chk("--aplicar: rc 0", r.returncode == 0 and out.exists(), r.stdout + r.stderr)
        if r.returncode == 0 and P:
            fr = cuadro(out, P[-1]["hasta"] - 0.2)
            dif = [int(np.abs(fr[(c[1] + c[3]) // 2, (c[0] + c[2]) // 2].astype(int) - 112).max()) for c in (e["caja"] for e in P)]
            chk("--aplicar: las 4 imágenes se ven a la vez antes de salir", all(d > 30 for d in dif), dif)
    finally:
        shutil.rmtree(raiz, ignore_errors=True)


# ======================================================================= 4. REAL
def reales():
    if not (REAL / "final.mp4").exists():
        chk("REAL: falta H75 ad3", False, REAL)
        return
    raiz = Path(tempfile.mkdtemp(prefix="test_collage_real_"))
    E = raiz / "ad3" / "edit"
    E.mkdir(parents=True)
    try:
        for p in REAL.glob("*.json"):
            shutil.copy2(p, E / p.name)
        (E / "_cabeza_cuello.json").unlink(missing_ok=True)
        edicion(raiz, "ad3", {"collage": [{"img": "durmiendo", "por": "acostarte"}, {"img": "campana", "por": "sonar"},
                                          {"img": "oreja", "por": "oído#1"}]})
        antes = {p.name: p.stat().st_mtime for p in REAL.iterdir() if p.is_file()}
        r = corre(COL, E, "--video", REAL / "final.mp4", "--probar")
        P = [x for x in r.stdout.splitlines() if "collage" in x]
        chk("REAL: 3 imágenes, rc 0 (--probar)", r.returncode == 0, r.stdout + r.stderr)
        cc = lee(E / "_cabeza_cuello.json", {}).get("tramos") or []
        chk("REAL: midió cabeza+cuello en la COPIA (no en la pieza)", bool(cc) and not (REAL / "_cabeza_cuello.json").exists(), cc)
        r = corre(COL, E, "--video", REAL / "final.mp4")
        P = mios(E / "stickers.json")
        chk("REAL: escribe 3 entradas", r.returncode == 0 and len(P) == 3, r.stdout + r.stderr)
        if len(P) == 3:
            chk("REAL: triángulo invertido, vecinas apenas superpuestas", *zigzag(P))
            chk("REAL: juntas (distancia entre centros ≤ 3 anchos)", *junto(P))
            chk(f"REAL: el grupo centrado en X (± {TOL_CENTRO} px, nunca de costado)", *centrado(P))
            chk(f"REAL: ancho ≥ {ANCHO_MIN} % (el mínimo, Leandro 17-11)", all(e["ancho"] >= ANCHO_MIN for e in P), [e["ancho"] for e in P])
            # el sub y el frasco medidos aparte (el Medidor de emoji_sticker sobre la PIEZA: final.mp4 vs av_nosubs.mp4 · YOLO)
            sys.path[:0] = [str(COMP), str(REPO / "scripts" / "comun")]
            import emoji_sticker as ES
            obs = ES.Medidor(REAL / "final.mp4", REAL / "av_nosubs.mp4").obstaculos(min(e["desde"] for e in P), max(e["hasta"] for e in P))[0]
            tx = [c for _t, q, c, _m in obs if q == "el texto quemado"]
            pr = [c for _t, q, c, _m in obs if q == "el producto"]
            gr = grupo(P)
            gap = gr[1] - max(c[3] for c in tx) if tx else None
            chk("REAL: JUSTO DEBAJO del sub medido (0 < hueco ≤ 40 px; Leandro P9d «justo debajo del subtítulo»)",
                gap is not None and 0 < gap <= 40, (gr, gap))
            chk("REAL: el frasco NO es obstáculo: el grupo pegado al sub se monta sobre el producto medido (YOLO)",
                bool(pr) and any(inter(e["caja"], c) > 0 for e in P for c in pr), (gr, pr[:2]))
        if cc and P:
            cab = (cc[0]["x0"], cc[0]["top"], cc[0]["x1"], cc[0]["cuello"])
            chk("REAL: ninguna caja toca la cabeza+cuello medida (rembg)", all(Z.holgura(e["caja"], cab) > 0 for e in P),
                [(e["caja"], cab) for e in P])
            det = Z.detector_caras()
            peor = 9e9
            for e in P:
                for t in np.arange(e["desde"], e["hasta"], 0.25):
                    fr = cuadro(REAL / "final.mp4", float(t))
                    rgb = np.asarray(Image.fromarray(fr).resize((540, 960)))
                    for f in Z.caras_grandes(det, rgb):
                        for _n, caja, _mg in Z.cajas_de_cara(f):
                            peor = min(peor, Z.holgura(e["caja"], caja))
            chk("REAL: ninguna caja toca la cara medida aparte (YuNet)", peor > 0, peor)
        chk("REAL: la pieza no se tocó", antes == {p.name: p.stat().st_mtime for p in REAL.iterdir() if p.is_file()})
    finally:
        shutil.rmtree(raiz, ignore_errors=True)


if __name__ == "__main__":
    tmp = Path(tempfile.mkdtemp(prefix="test_p9_"))
    try:
        card_redonda(tmp)
        cards_escalonadas(tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    collage(tmp)
    if REALES:
        reales()
    print("\n== TODO PASA" if not FALLAS else f"\n== {len(FALLAS)} FALLA(N): " + " · ".join(FALLAS))
    sys.exit(1 if FALLAS else 0)
