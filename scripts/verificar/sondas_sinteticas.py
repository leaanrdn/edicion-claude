"""sondas_sinteticas.py - PRUEBA PERMANENTE de eventos_video.py con clips SINTETICOS de verdad conocida (sin Claude, sin API, CPU).

Por que existe: R68 tiene 7 videos y casi ningun caso de cada tipo (fotos con zoom: 6 planos, 5 del mismo PIP; overlays: 6; planos
de < 0,7 s: 7). Un umbral afinado sobre R68 puede estar sobreajustado. Aca cada clip se FABRICA con la verdad conocida (cuando entra el
cartel, cuanto dura el fundido, que foto se mueve, donde esta la costura) y se mide cuantos casos acierta el analizador.
Correr SIEMPRE antes de tocar un umbral de eventos_video.py y despues; ninguna fila que acertaba puede dejar de hacerlo.

Uso (PYTHONUTF8=1, HF_HUB_OFFLINE=1, `.venv-voz/Scripts/python.exe`):
    python scripts/verificar/sondas_sinteticas.py [--grupos carteles,fotos,cortes,cortos,splits,pip,insert,subtitulo,ocr,controles]
           [--perfil rapido|completo] [--out resultados.json] [--comparar antes.json] [--regenerar]
Grupos:
  texto      (03-10, `clasificar_texto.py`) subtítulo sincronizado con words[] sintéticos vs cartel fijo / que cruza un corte (UNO) /
             que cambia por plano (DOS) vs texto de un insert vs texto de una placa; y el mismo clip SIN voz: todo es cartel
  carteles   cartel / forma / texto que entra y sale SIN corte: opaco o al 50 %, entra con corte, fundido 0,08-1,6 s o deslizamiento,
             sobre fondo quieto (hablante), en movimiento (textura / 3D) y -si estan- los fondos reales de _revision-sobreajuste/sint
  fotos      foto oscura / clara con zoom 1,0-1,6x y paneo (verdad foto) y videos reales de poco y mucho movimiento (verdad video)
  cortes     corte seco / fundido / deslizamiento entre clips CON movimiento y entre fotos: tipo de la apertura y de la salida
             (03-10: un fundido ENTRE dos clips = `transicion` en los dos lados; un deslizamiento que TAPA = apertura del que entra)
  aperturas  efecto SOLO del plano que entra / sale tras un corte duro (desenfoque 0,3 / 1 s, sobre fondo movil, zoom, fundido desde
             negro, deslizamiento), salidas (desenfoque, fundido a negro), transiciones que tocan a los dos (desenfoque cruzado, luz),
             negativos (zoom lento de foto, camara en mano fuerte, 3D que gira) e insert que entra en su caja con zoom / desenfoque
  cortos     planos de 0,25 a 0,7 s (foto o video) con cortes secos: medio decidido o `indeterminado`, nunca mal decidido
  splits     split_h / split_v a varias alturas, con a-roll quieto y sin a-roll: composicion, costura y movimiento POR MITAD
  pip        persona recortada NO rectangular (silueta) sobre fondos que cambian: caja por silueta, 1 o 3 cortes
  insert     un insert (recuadro) dentro de una secuencia de splits
  subtitulo  banda del subtitulo POR TRAMO (dos alturas) con un cartel de letra del mismo tamano en medio (usa OCR en CPU)
  ocr        placa con textos que aparecen a destiempo: el texto leido con su TIEMPO (usa OCR en CPU)
  controles  fondos solos: ningun elemento (falsos positivos)
Cada fila = un clip con su verdad. Imprime aciertos por grupo y por categoria; `--comparar antes.json` imprime antes -> despues.
Los clips quedan en analisis/verdad-referencias/_sondas-sinteticas/clips_<version>/ (se regeneran solos; --regenerar los rehace).
"""
import argparse
import difflib
import gc
import json
import os
import subprocess
import sys
import time
import unicodedata
import zlib
from pathlib import Path

os.environ.setdefault("OCR_GPU", "0")          # sondas en CPU: la GPU solo se toca dentro de gpu() y aca no hace falta
os.environ.setdefault("HF_HUB_OFFLINE", "1")
import cv2  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(RAIZ))
import eventos_video as ev  # noqa: E402

W, H, FPS = 360, 640, 30
VERSION = "v1"
SAL = RAIZ / "analisis" / "verdad-referencias" / "_sondas-sinteticas"
REALES = RAIZ / "analisis" / "verdad-referencias" / "_revision-sobreajuste" / "sint"
FUENTE = "C:/Windows/Fonts/arialbd.ttf"
TOL_T = 0.5


# ---------------------------------------------------------------------------------------------------------------
# materiales: texturas, escenas, fotos
def _campo(rng, h, w, escala):
    g = rng.random((max(h // escala, 2), max(w // escala, 2), 3)).astype(np.float32)
    return cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)


def textura(seed, h=H, w=W, formas=14, brillo=0.5, contraste=1.0, valor=1.0, claro=False):
    """Imagen BGR float32 con estructura a varias escalas + formas de color (parecida a una escena: bordes, zonas, detalle)."""
    rng = np.random.default_rng(seed)
    img = sum(_campo(rng, h, w, e) * a for e, a in ((64, .5), (24, .3), (8, .15), (3, .05)))
    img = (img - img.mean((0, 1))) / (img.std((0, 1)) + 1e-6)
    u8 = np.clip(brillo * 255 + 60 * contraste * img, 0, 255).astype(np.uint8)
    for _ in range(formas):
        col = tuple(int(c) for c in rng.integers(20, 235, 3))
        x0, y0 = int(rng.integers(0, max(w - 30, 2))), int(rng.integers(0, max(h - 30, 2)))
        x1, y1 = x0 + int(rng.integers(20, max(w // 2, 21))), y0 + int(rng.integers(20, max(h // 3, 21)))
        if rng.random() < .5:
            cv2.rectangle(u8, (x0, y0), (x1, y1), col, -1)
        else:
            cv2.ellipse(u8, ((x0 + x1) // 2, (y0 + y1) // 2), (max((x1 - x0) // 2, 2), max((y1 - y0) // 2, 2)), 0, 0, 360, col, -1)
    img = cv2.GaussianBlur(u8, (3, 3), 0).astype(np.float32)
    if claro:
        img = 255 - (255 - img) * valor
    else:
        img = img * valor
    return img


def escena_hablante(seed, desde_y=0):
    """Persona que habla en un cuarto: fondo quieto + cabeza/hombros que se balancean + boca que parpadea (act ~0,4-1,5 a 10 fps)."""
    base = textura(seed, formas=8, contraste=.7, brillo=.45)

    def f(k):
        t = k / FPS
        img = base.copy()
        dx, dy = 4.0 * np.sin(2 * np.pi * .7 * t), 3.0 * np.sin(2 * np.pi * .45 * t + 1)
        pts = np.array([[60 + dx, 640], [90 + dx, 480 + dy], [180 + dx, 440 + dy], [270 + dx, 480 + dy], [300 + dx, 640]], np.int32)
        cv2.fillPoly(img, [pts], (150, 60, 60))
        cv2.ellipse(img, (int(180 + dx), int(300 + dy)), (62, 80), 0, 0, 360, (150, 170, 215), -1)
        v = (0, 45, -35, 20)[(k // 3) % 4]
        img[int(322 + dy):int(346 + dy), int(158 + dx):int(202 + dx)] = (80 + v, 70 + v, 140 + v)
        return img
    return f


def escena_movil(seed, amp=1.0):
    """Textura grande que se desplaza / acerca continuamente (camara en mano, video real con movimiento propio)."""
    big = textura(seed, 2 * H, 2 * W, formas=40, contraste=1.0)

    def f(k):
        t = k / FPS
        z = 1.0 + .12 * amp * np.sin(2 * np.pi * .35 * t)
        cx, cy = W + 120 * amp * np.sin(2 * np.pi * .28 * t), H + 160 * amp * np.sin(2 * np.pi * .21 * t + .7)
        M = np.array([[z, 0, W / 2 - z * cx], [0, z, H / 2 - z * cy]], np.float32)
        img = cv2.warpAffine(big, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        for j in range(3):
            c = (int(W / 2 + 110 * np.sin(2 * np.pi * (.4 + .1 * j) * t * amp + j)), int(H / 2 + 200 * np.cos(2 * np.pi * (.3 + .1 * j) * t * amp + 2 * j)))
            cv2.circle(img, c, 26 + 6 * j, (40 + 70 * j, 200 - 50 * j, 90 + 40 * j), -1)
        return img
    return f


def escena_3d(seed, amp=1.0):
    """Render 3D oscuro: fondo casi negro (zonas quietas) con un objeto brillante que gira y satelites (como el 3D real de R68)."""
    rng = np.random.default_rng(seed)
    col = tuple(int(c) for c in rng.integers(120, 255, 3))

    def f(k):
        t = k / FPS * amp
        img = np.full((H, W, 3), 12, np.float32)
        yy = (np.arange(H)[:, None] - H / 2) / H
        xx = (np.arange(W)[None, :] - W / 2) / W
        img += (30 * np.exp(-(xx ** 2 + yy ** 2) * 6))[..., None]
        ang = 2 * np.pi * .25 * t
        pts = np.array([[W / 2 + (60 + 50 * (i % 2)) * np.cos(ang + i * np.pi / 4), H * .45 + (110 + 60 * (i % 2)) * np.sin(ang + i * np.pi / 4)] for i in range(8)], np.int32)
        ob = np.zeros((H, W, 3), np.uint8)
        cv2.fillPoly(ob, [pts], col)
        ob = cv2.GaussianBlur(ob, (0, 0), 3).astype(np.float32)
        img = np.maximum(img, ob)
        for j in range(3):
            c = (int(W / 2 + 120 * np.cos(2 * np.pi * (.15 + .07 * j) * t + j)), int(H * .45 + 220 * np.sin(2 * np.pi * (.15 + .07 * j) * t + j)))
            cv2.circle(img, c, 9, (90, 220, 255), -1)
        return img
    return f


def desde_video(path):
    cap = cv2.VideoCapture(str(path))
    fr = []
    while True:
        ok, im = cap.read()
        if not ok:
            break
        fr.append(cv2.resize(im, (W, H)).astype(np.float32))
    cap.release()
    return (lambda k: fr[min(k, len(fr) - 1)]), len(fr)


def _detalle(img, seed, fuerza):
    """Detalle fino de una foto real (grano, trazos, rotulos): lo que hace que un zoom interpolado NO alinee perfecto."""
    rng = np.random.default_rng(seed + 1000)
    h, w = img.shape[:2]
    fino = cv2.GaussianBlur(rng.standard_normal((h, w)).astype(np.float32), (0, 0), .7)[..., None] * 16 * fuerza
    u8 = np.clip(img + fino, 0, 255).astype(np.uint8)
    for _ in range(14):
        x, y = int(rng.integers(0, max(w - 200, 5))), int(rng.integers(30, h - 10))
        col = tuple(int(c) for c in rng.integers(0, 255, 3))
        cv2.putText(u8, "MENTRA %d" % int(rng.integers(0, 99)), (x, y), cv2.FONT_HERSHEY_SIMPLEX, float(rng.uniform(.5, 1.4)), col, int(rng.integers(1, 3)), cv2.LINE_AA)
        cv2.line(u8, (x, y), (x + int(rng.integers(20, 160)), y + int(rng.integers(-40, 40))), col, 1, cv2.LINE_AA)
    return u8.astype(np.float32)


def foto(seed, tipo):
    """Imagen fija GRANDE (2x) para mover la camara por encima: oscura (render 3D), clara (producto sobre blanco) o REAL (still de R68 si esta en disco)."""
    if tipo == "oscura":
        return _detalle(textura(seed, 2 * H, 2 * W, formas=30, valor=.3), seed, .5)
    if tipo in ("real_3d", "real_persona", "real_producto"):
        p = REALES / {"real_3d": "still_3d_oscuro.png", "real_persona": "still_persona.png", "real_producto": "still_producto.png"}[tipo]
        return cv2.resize(cv2.imread(str(p)), (2 * W, 2 * H), interpolation=cv2.INTER_AREA).astype(np.float32)
    return _detalle(textura(seed, 2 * H, 2 * W, formas=30, valor=.45, claro=True), seed, 1.0)


def camara(big, z0, z1, dur, pan=(0.0, 0.0), centro=(.5, .5)):
    """Foto con zoom z0->z1 y paneo (fraccion del ancho / alto recorrido) a lo largo de `dur` s. Camara AFIN EXACTA sobre la foto."""
    n = max(int(dur * FPS), 2)

    def f(k):
        p = min(k / (n - 1), 1.0)
        z = z0 + (z1 - z0) * p
        cx, cy = 2 * W * (centro[0] + pan[0] * p), 2 * H * (centro[1] + pan[1] * p)
        s = z / 2.0
        M = np.array([[s, 0, W / 2 - s * cx], [0, s, H / 2 - s * cy]], np.float32)
        return cv2.warpAffine(big, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return f


def secuencia(tramos):
    """tramos = [(fuente, t_fin_s), ...] con corte seco entre ellos; cada fuente arranca en su cuadro 0."""
    fins = [int(round(t * FPS)) for _, t in tramos]

    def f(k):
        i0 = 0
        for (fu, _), fin in zip(tramos, fins):
            if k < fin:
                return fu(k - i0)
            i0 = fin
        return tramos[-1][0](k - (fins[-2] if len(fins) > 1 else 0))
    return f


def transicion(a, b, t_c, modo, d):
    """a -> b alrededor de t_c: corte seco / fundido (mezcla lineal) / deslizamiento (b entra desde la derecha) de duracion d."""
    k_c = int(round(t_c * FPS))
    nd = max(int(round(d * FPS)), 1)
    k0 = k_c - nd // 2

    def f(k):
        if modo == "seco":
            return a(k) if k < k_c else b(k - k_c)
        if k < k0:
            return a(k)
        if k >= k0 + nd:
            return b(k - k_c)
        p = (k - k0 + 1) / (nd + 1)
        A, B = a(k), b(k - k_c)
        if modo == "fundido":
            return A * (1 - p) + B * p
        x = int(round(W * (1 - p)))                 # deslizamiento: b entra desde la derecha
        out = A.copy()
        out[:, x:] = B[:, :W - x]
        return out
    return f


# ---------------------------------------------------------------------------------------------------------------
# escritura
def escribir(path, n, fuente, ruido=1.0, seed=0, regenerar=False):
    path = Path(path)
    if path.exists() and not regenerar:
        return path
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.stem + "_tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an",
                          "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(tmp)], stdin=subprocess.PIPE)
    rng = np.random.default_rng(seed)
    for k in range(n):
        fr = fuente(k)
        if ruido:
            fr = fr + rng.standard_normal((H, W, 1)).astype(np.float32) * ruido
        p.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close()
    p.wait()
    tmp.replace(path)
    return path


def _pil_parche(w, h, fn):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    fn(ImageDraw.Draw(im))
    a = np.array(im)
    return a[..., 2::-1].astype(np.float32), a[..., 3].astype(np.float32) / 255.0


def _font(px):
    return ImageFont.truetype(FUENTE, px)


def parche(estilo, tam, texto="OFERTA 2X1"):
    """-> (bgr[h,w,3], mascara[h,w]) del cartel. caja = caja amarilla con texto negro; texto = blanco con contorno; forma = flecha roja."""
    g = tam == "grande"
    if estilo == "caja":
        w, h = (300, 80) if g else (150, 44)
        return _pil_parche(w, h, lambda d: (d.rounded_rectangle((0, 0, w - 1, h - 1), radius=10, fill=(255, 212, 0, 255)),
                                            d.text((w / 2, h / 2), texto, font=_font(46 if g else 24), fill=(0, 0, 0, 255), anchor="mm")))
    if estilo == "texto":
        w, h = (320, 80) if g else (170, 44)
        return _pil_parche(w, h, lambda d: d.text((w / 2, h / 2), "ENVIO GRATIS", font=_font(44 if g else 24), fill=(255, 255, 255, 255),
                                                 stroke_width=3, stroke_fill=(0, 0, 0, 255), anchor="mm"))
    w, h = (150, 110) if g else (70, 52)
    # amarillo vivo: el analisis es en GRIS, una flecha roja del mismo brillo que el fondo no se puede ver por luminancia
    return _pil_parche(w, h, lambda d: d.polygon([(0, h * .35), (w * .55, h * .35), (w * .55, 0), (w, h * .5), (w * .55, h), (w * .55, h * .65), (0, h * .65)],
                                                 fill=(255, 225, 0, 255)))


def _curva(t, t_in, t_out, modo, fade, x_f, pw):
    if not (t_in <= t < t_out):
        return 0.0, 0.0
    if modo == "corte":
        return 1.0, 0.0
    if modo == "fade":
        return float(min(np.clip((t - t_in) / fade, 0, 1), np.clip((t_out - t) / fade, 0, 1))), 0.0
    p = min(np.clip((t - t_in) / .4, 0, 1), np.clip((t_out - t) / .4, 0, 1))      # slide desde el borde izquierdo (frena al llegar)
    return 1.0, -((1 - p) ** 2) * (x_f + pw)


def pegar(img, bgr, mask, x, y, a):
    ph, pw = mask.shape
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + pw, W), min(y + ph, H)
    if a <= 0 or x1 <= x0 or y1 <= y0:
        return img
    m = (mask[y0 - y:y1 - y, x0 - x:x1 - x] * a)[..., None]
    img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1 - m) + bgr[y0 - y:y1 - y, x0 - x:x1 - x] * m
    return img


def con_cartel(fuente, bgr, mask, xy, t_in, t_out, modo, fade, alfa):
    xf, yf = xy
    pw = mask.shape[1]

    def f(k):
        img = fuente(k)
        a, dx = _curva(k / FPS, t_in, t_out, modo, fade, xf, pw)
        if a <= 0:
            return img
        return pegar(img.copy(), bgr, mask, int(round(xf + dx)), yf, a * alfa)
    return f


def solape(a0, a1, b0, b1):
    return max(0.0, min(a1, b1) - max(a0, b0))


USAR_OCR = True        # carteles / controles / insert / pip / splits: con OCR (hace falta para la banda del subtitulo y el texto de un overlay)


def correr(clip, planos=None, ocr=None):
    res = ev.analizar_completo(str(clip), planos, None, ocr=USAR_OCR if ocr is None else ocr)
    res.pop("_cache", None)
    return res


def _norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if c.isalnum())


def _similar(a, b):
    return difflib.SequenceMatcher(None, _norm(a), _norm(b)).ratio()


# ---------------------------------------------------------------------------------------------------------------
# GRUPO carteles / controles
def fondos():
    d = {"quieto": (escena_hablante(1), 7.0), "movil": (escena_movil(2, 1.0), 7.0), "3d": (escena_3d(3), 7.0)}
    for nombre, arch, dur in (("real_q", "base_quieto.mp4", 7.0), ("real_m", "base_mov.mp4", 5.8)):
        if (REALES / arch).exists():
            f, n = desde_video(REALES / arch)
            d[nombre] = (f, n / FPS)
    return d


def casos_carteles(perfil):
    F = list(fondos())
    out = []
    ent_c = [("corte", 0), ("fade", .08), ("fade", .5), ("fade", 1.0), ("fade", 1.6), ("slide", 0)]
    if perfil == "rapido":
        for fo in F:
            for al, en in ((1.0, ("corte", 0)), (1.0, ("fade", .5)), (1.0, ("fade", 1.6)), (.5, ("fade", .5)), (1.0, ("slide", 0))):
                out.append((fo, "caja", "grande", al, en))
            out += [(fo, "texto", "grande", 1.0, ("fade", .5)), (fo, "forma", "grande", 1.0, ("fade", .5)), (fo, "caja", "chico", 1.0, ("corte", 0)),
                    (fo, "forma", "chico", 1.0, ("fade", 1.0))]
        return out
    for fo in F:
        for al in (1.0, .5):
            for en in ent_c:
                out.append((fo, "caja", "grande", al, en))
        for al in (1.0, .5):
            for en in (("corte", 0), ("fade", .5), ("fade", 1.6)):
                out.append((fo, "texto", "grande", al, en))
        for en in (("corte", 0), ("fade", .5), ("fade", 1.6), ("slide", 0)):
            out.append((fo, "forma", "grande", 1.0, en))
        for en in (("corte", 0), ("fade", 1.0)):
            out.append((fo, "caja", "chico", 1.0, en))
            out.append((fo, "forma", "chico", 1.0, en))
    return out


def grupo_carteles(cl, perfil, regenerar):
    F = fondos()
    filas = []
    for fo, estilo, tam, alfa, (modo, fade) in casos_carteles(perfil):
        fu, dur = F[fo]
        t_in, t_out = 1.2, dur - 2.2
        bgr, mask = parche(estilo, tam)
        pos = (int((W - mask.shape[1]) / 2), 70) if estilo != "forma" else (170, 300)
        nm = f"cartel_{fo}_{estilo}_{tam}_{int(alfa * 100)}_{modo}{int(fade * 100) if fade else ''}"
        clip = escribir(cl / f"{nm}.mp4", int(dur * FPS), con_cartel(fu, bgr, mask, pos, t_in, t_out, modo, fade, alfa), seed=zlib.crc32(nm.encode()) % 1000, regenerar=regenerar)
        r = correr(clip)
        els = r["elementos"]
        ov = [e for e in els if e["tipo"] == "overlay"]
        mejor = max(ov, key=lambda e: solape(e["t0"], e["t1"], t_in, t_out), default=None)
        det = bool(mejor and solape(mejor["t0"], mejor["t1"], t_in, t_out) >= .5 * (t_out - t_in))
        t_ok = bool(det and abs(mejor["t0"] - t_in) <= TOL_T and abs(mejor["t1"] - t_out) <= TOL_T)
        fp = sum(1 for e in els if solape(e["t0"], e["t1"], t_in, t_out) < .3 * (t_out - t_in))
        filas.append({"grupo": "carteles", "caso": nm, "fondo": fo, "estilo": estilo, "tam": tam, "alfa": alfa, "entrada": f"{modo}{fade if fade else ''}",
                      "det": det, "t_ok": t_ok, "fp": fp, "visto": [(e["tipo"], e["t0"], e["t1"]) for e in els][:4]})
        print(f"  {nm:48s} det={int(det)} t={int(t_ok)} fp={fp} {filas[-1]['visto']}", flush=True)
        del r
        gc.collect()
    return filas


def grupo_controles(cl, perfil, regenerar):
    filas = []
    for fo, (fu, dur) in fondos().items():
        clip = escribir(cl / f"control_{fo}.mp4", int(dur * FPS), fu, seed=7, regenerar=regenerar)
        r = correr(clip)
        n = len([e for e in r["elementos"] if e["tipo"] != "insert" or True])
        filas.append({"grupo": "controles", "caso": f"control_{fo}", "fondo": fo, "fp": n, "det": n == 0, "visto": [(e["tipo"], e["t0"], e["t1"]) for e in r["elementos"]][:4]})
        print(f"  control_{fo:8s} elementos={n} {filas[-1]['visto']}", flush=True)
    return filas


# ---------------------------------------------------------------------------------------------------------------
# GRUPO fotos
def a_clase(m):
    return {"fijo": "foto", "zoom_paneo": "foto", "video": "video"}.get(m, "indet")


def grupo_fotos(cl, perfil, regenerar):
    filas = []
    casos = []
    tipos = ["oscura", "clara"] + [t for t in ("real_3d", "real_persona", "real_producto") if (REALES / {"real_3d": "still_3d_oscuro.png", "real_persona": "still_persona.png",
                                                                                                  "real_producto": "still_producto.png"}[t]).exists()]
    for tipo in tipos:
        for z in (1.0, 1.05, 1.1, 1.2, 1.4, 1.6):
            casos.append((tipo, f"zoom{int(z * 100)}", dict(z0=1.0, z1=z), "foto"))
        for pan in (.05, .12, .25):
            casos.append((tipo, f"pan{int(pan * 100)}", dict(z0=1.25, z1=1.25, pan=(pan, 0)), "foto"))
        casos.append((tipo, "zoom130pan8", dict(z0=1.0, z1=1.3, pan=(.08, .04)), "foto"))
    if perfil == "rapido":
        casos = [c for c in casos if c[1] in ("zoom100", "zoom110", "zoom120", "zoom160", "pan12", "zoom130pan8") and (c[0] in ("oscura", "clara") or c[1] in ("zoom110", "zoom130pan8"))]
    for i, (tipo, et, kw, verdad) in enumerate(casos):
        for dur in (3.0,):
            nm = f"foto_{tipo}_{et}"
            clip = escribir(cl / f"{nm}.mp4", int(dur * FPS), camara(foto(11 + i % 5, tipo), dur=dur, **kw), ruido=0.0, regenerar=regenerar)       # una foto movida por la camara no trae ruido de sensor
            filas.append(_fila_mov("fotos", nm, clip, verdad, {"tipo": tipo, "mov": et}))
    for nm, fu, verdad in (("video_movil_100", escena_movil(21, 1.0), "video"), ("video_movil_50", escena_movil(22, .5), "video"), ("video_movil_25", escena_movil(23, .25), "video"),
                           ("video_3d_100", escena_3d(24, 1.0), "video"), ("video_3d_30", escena_3d(25, .3), "video"), ("video_hablante", escena_hablante(26), "video")):
        clip = escribir(cl / f"{nm}.mp4", 90, fu, seed=3, regenerar=regenerar)
        filas.append(_fila_mov("fotos", nm, clip, verdad, {"tipo": "video", "mov": nm.split("_", 1)[1]}))
    return filas


def _fila_mov(grupo, nm, clip, verdad, extra, t0=0.0, t1=None, planos=None):
    fps, u8 = ev.decodificar(clip)
    dur = len(u8) / fps
    pl = planos or [{"t0": t0, "t1": t1 or dur}]
    m = ev.medir_planos(u8, fps, pl)[0]["movimiento"]
    got = m["movimiento"]
    cl = a_clase(got)
    fila = {"grupo": grupo, "caso": nm, "verdad": verdad, "got": got, "clase": cl, "ok": cl == verdad, "indet": cl == "indet", "mal": cl not in (verdad, "indet"),
            "act": m.get("act_10fps"), "dif": m.get("dif_principio_fin"), "res": m.get("residuo"), "rho1": m.get("rho1"), "rho2": m.get("rho2"),
            "cola": m.get("cola"), **extra}
    print(f"  {nm:34s} verdad={verdad:5s} got={got:11s} act={m.get('act_10fps')} dif={m.get('dif_principio_fin')} res={m.get('residuo')}", flush=True)
    return fila


# ---------------------------------------------------------------------------------------------------------------
# GRUPO cortes (tipo de apertura / salida)
def grupo_cortes(cl, perfil, regenerar):
    filas = []
    pares = {"movil>movil": (escena_movil(31, 1.0), escena_movil(32, 1.0)), "hablante>movil": (escena_hablante(33), escena_movil(34, .6)),
             "3d>3d": (escena_3d(35), escena_3d(36, .7)), "foto>foto": (camara(foto(37, "oscura"), 1.0, 1.0, 9), camara(foto(38, "clara"), 1.0, 1.0, 9)),
             "movil>foto": (escena_movil(39, 1.0), camara(foto(40, "oscura"), 1.0, 1.0, 9))}
    # verdad (criterio Leandro 02-10, 03-10): un fundido ENTRE dos clips toca a los dos = TRANSICION (ni apertura ni salida); un
    # deslizamiento en que el que entra TAPA al otro = apertura del que entra (el que sale no se modifica); seco = seco
    modos = [("seco", 0, ("seco", "seco")), ("fundido", .3, ("transicion", "transicion")), ("fundido", .8, ("transicion", "transicion")),
             ("slide", .4, (None, "deslizamiento"))]
    if perfil == "rapido":
        pares = {k: v for k, v in pares.items() if k in ("movil>movil", "hablante>movil", "foto>foto")}
    for pn, (a, b) in pares.items():
        for modo, d, tipo in modos:
            nm = f"corte_{pn.replace('>', '_')}_{modo}{int(d * 100) if d else ''}"
            tc = 3.0
            clip = escribir(cl / f"{nm}.mp4", 180, transicion(a, b, tc, "fundido" if modo == "fundido" else ("seco" if modo == "seco" else "slide"), d), seed=5, regenerar=regenerar)
            filas.append(_fila_corte(clip, nm, pn, modo + (str(int(d * 100)) if d else ""), tipo, tc))
    # clips REALES de R68 hechos por la revision de sobreajuste (corte seco entre tramos reales; fundidos entre dos stills)
    for arch in sorted(REALES.glob("corte_*.mp4")):
        filas.append(_fila_corte(arch, "real_" + arch.stem[:30], "real>real", "seco", ("seco", "seco"), 3.0))
    for arch, d in (("xf_2.mp4", .2), ("xf_6.mp4", .6), ("xf_10.mp4", 1.0), ("xf_16.mp4", 1.6)):
        if (REALES / arch).exists():
            filas.append(_fila_corte(REALES / arch, "real_" + arch[:-4], "foto>foto", f"fundido{int(d * 100)}", ("transicion", "transicion"), 3.0))
    return filas


def clase_ap(x):
    """tipo de una apertura / salida medida; `transicion` si el sistema la marco como efecto de los DOS planos."""
    x = x or {}
    return x.get("tipo") or ("transicion" if x.get("transicion") else None)


def _fila_corte(clip, nm, par, modo, verdad, tc, planos=None, grupo="cortes", k_lim=0):
    """verdad = (salida del plano k_lim, apertura del plano k_lim + 1)."""
    fps, u8 = ev.decodificar(clip)
    pl = ev.medir_planos(u8, fps, planos or [{"t0": 0.0, "t1": tc, "quien": "broll"}, {"t0": tc, "t1": len(u8) / fps, "quien": "broll"}])
    sa, ap = clase_ap(pl[k_lim]["salida"]), clase_ap(pl[k_lim + 1]["apertura"])
    v_sa, v_ap = verdad
    fila = {"grupo": grupo, "caso": nm, "par": par, "modo": modo, "verdad": f"{v_sa}|{v_ap}", "salida": sa, "apertura": ap,
            "ok_salida": sa == v_sa, "ok_apertura": ap == v_ap, "ok": sa == v_sa and ap == v_ap,
            "mov_a": pl[k_lim]["movimiento"]["movimiento"], "mov_b": pl[k_lim + 1]["movimiento"]["movimiento"]}
    print(f"  {nm:40s} verdad={fila['verdad']:26s} salida={sa}({(pl[k_lim]['salida'] or {}).get('duracion_s')}) apertura={ap}"
          f"({(pl[k_lim + 1]['apertura'] or {}).get('duracion_s')}) mov={fila['mov_a']}/{fila['mov_b']} {'OK' if fila['ok'] else 'MAL'} "
          f"gruesa={[((x or {}).get('diag') or {}).get('nit_gruesa0') for x in (pl[k_lim]['salida'], pl[k_lim + 1]['apertura'])]}", flush=True)
    return fila


# ---------------------------------------------------------------------------------------------------------------
# GRUPO aperturas (03-10): efecto SOLO del plano que entra / sale (se asienta) vs transicion (toca a los dos) vs seco con movimiento propio
def _rampa(fu, d, efecto, al_final=False, largo=None):
    """Aplica `efecto(img, p)` (p = 0 en el limite -> 1 asentado) en los d s pegados al inicio (o al final, si al_final) de la fuente."""
    n = max(int(round(d * FPS)), 1)

    def f(k):
        img = fu(k)
        j = (largo - 1 - k) if al_final else k
        return efecto(img, j / n) if 0 <= j < n else img
    return f


def _blur(sig):
    return lambda img, p: cv2.GaussianBlur(img, (0, 0), sig * (1 - p)) if sig * (1 - p) > 0.3 else img


def _negro(img, p):
    return img * p


def _blanco(img, p):
    return img * p + 255.0 * (1 - p)


def _zoom(z0):
    def e(img, p):
        z = z0 + (1 - z0) * (1 - (1 - p) ** 2)
        return cv2.warpAffine(img, cv2.getRotationMatrix2D((W / 2, H / 2), 0, z), (W, H), borderMode=cv2.BORDER_REFLECT)
    return e


def _corrida(frac):
    def e(img, p):
        dx = frac * W * (1 - p) ** 2
        return cv2.warpAffine(img, np.float32([[1, 0, dx], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0))
    return e


def _con_insert(fondo, cont, caja, t_in, t_out, d, modo):
    """Insert `cont` en `caja` (fracciones) sobre `fondo` entre t_in y t_out; entra en d s con zoom (de 0,55 a 1, centrado) o desenfoque."""
    x0, y0, x1, y1 = int(caja[0] * W), int(caja[1] * H), int(caja[2] * W), int(caja[3] * H)
    n = max(int(round(d * FPS)), 1)
    k0, k1 = int(round(t_in * FPS)), int(round(t_out * FPS))

    def f(k):
        img = fondo(k)
        if not (k0 <= k < k1):
            return img
        c = cv2.resize(cont(k - k0), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
        p = min((k - k0) / n, 1.0)
        if modo == "zoom" and p < 1:
            s = .55 + .45 * (1 - (1 - p) ** 2)
            w2, h2 = max(int((x1 - x0) * s), 4), max(int((y1 - y0) * s), 4)
            c = cv2.resize(c, (w2, h2), interpolation=cv2.INTER_AREA)
            cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
            img = img.copy()
            img[cy - h2 // 2:cy - h2 // 2 + h2, cx - w2 // 2:cx - w2 // 2 + w2] = c
            return img
        if modo == "desenfoque" and p < 1:
            c = cv2.GaussianBlur(c, (0, 0), 7 * (1 - p)) if 7 * (1 - p) > 0.3 else c
        img = img.copy()
        img[y0:y1, x0:x1] = c
        return img
    return f


def grupo_aperturas(cl, perfil, regenerar):
    tc, n = 3.0, 180
    L = int(tc * FPS)
    hab, still, still2 = escena_hablante(41), camara(foto(42, "clara"), 1.0, 1.0, 9), camara(foto(47, "oscura"), 1.0, 1.0, 9)
    casos = [  # nombre, A (sale), B (entra), (verdad salida de A, verdad apertura de B)
        ("ap_desenfoque30", hab, _rampa(still, .3, _blur(6)), ("seco", "desenfoque")),
        ("ap_desenfoque100", hab, _rampa(still, 1.0, _blur(6)), ("seco", "desenfoque")),
        ("ap_desenfoque50_movil", hab, _rampa(escena_movil(43, .5), .5, _blur(6)), ("seco", "desenfoque")),
        ("ap_zoom50", hab, _rampa(still2, .5, _zoom(1.35)), ("seco", "zoom")),
        ("ap_fundido50", still, _rampa(escena_hablante(44), .5, _negro), ("seco", "fundido")),
        ("ap_desliz40", hab, _rampa(still, .4, _corrida(.5)), ("seco", "deslizamiento")),
        ("seco_kenburns", hab, camara(foto(45, "oscura"), 1.0, 1.15, 3.0), ("seco", "seco")),
        ("seco_movil_fuerte", escena_movil(48, 1.0), escena_movil(46, 1.6), ("seco", "seco")),
        ("seco_3d_gira", hab, escena_3d(49, 1.5), ("seco", "seco")),
        ("sa_desenfoque50", _rampa(still, .5, _blur(6), al_final=True, largo=L), hab, ("desenfoque", "seco")),
        ("sa_fundido50", _rampa(escena_hablante(50), .5, _negro, al_final=True, largo=L), still, ("fundido", "seco")),
        ("tr_desenfoque", _rampa(still2, .3, _blur(6), al_final=True, largo=L), _rampa(still, .3, _blur(6)), ("transicion", "transicion")),
        ("tr_luz", _rampa(hab, .25, _blanco, al_final=True, largo=L), _rampa(still2, .25, _blanco), ("transicion", "transicion")),
    ]
    if perfil == "rapido":
        casos = [c for c in casos if c[0] in ("ap_desenfoque30", "ap_zoom50", "seco_kenburns", "seco_movil_fuerte", "tr_luz", "sa_fundido50")]
    filas = []
    for nm, a, b, verdad in casos:
        clip = escribir(cl / f"apert_{nm}.mp4", n, transicion(a, b, tc, "seco", 0), seed=9, regenerar=regenerar)
        filas.append(_fila_corte(clip, nm, "a>b", nm.split("_")[0], verdad, tc, grupo="aperturas"))
    # ELEMENTO parcial: un insert entra en su caja (zoom / desenfoque) sobre el a-roll que sigue
    caja = [.12, .14, .88, .5]
    for modo, d in (("zoom", .4), ("desenfoque", .5)):
        nm = f"insert_{modo}{int(d * 100)}"
        clip = escribir(cl / f"apert_{nm}.mp4", n, _con_insert(hab, camara(foto(51, "clara"), 1.0, 1.0, 9), caja, tc, 5.0, d, modo), seed=9, regenerar=regenerar)
        pl = [{"t0": 0.0, "t1": tc, "quien": "aroll"}, {"t0": tc, "t1": 5.0, "quien": "broll", "composicion": "insert", "caja": caja},
              {"t0": 5.0, "t1": n / FPS, "quien": "aroll"}]
        filas.append(_fila_corte(clip, nm, "aroll>insert", "insert", ("seco", modo), tc, planos=pl, grupo="aperturas"))
    return filas


# ---------------------------------------------------------------------------------------------------------------
# GRUPO cortos
def grupo_cortos(cl, perfil, regenerar):
    filas = []
    contenidos = [("foto_osc", lambda L: camara(foto(41, "oscura"), 1.0, 1.0, L), "foto"), ("movil", lambda L: escena_movil(42, 1.0), "video"),
                  ("foto_clara_zoom", lambda L: camara(foto(43, "clara"), 1.0, 1.3, L), "foto"), ("3d", lambda L: escena_3d(44, 1.0), "video"),
                  ("foto_osc_zoom", lambda L: camara(foto(45, "oscura"), 1.0, 1.3, L), "foto"), ("movil_suave", lambda L: escena_movil(46, .4), "video"),
                  ("foto_clara", lambda L: camara(foto(47, "clara"), 1.0, 1.0, L), "foto"), ("hablante", lambda L: escena_hablante(48), "video")]
    for L in ((.25, .35, .5, .7) if perfil != "rapido" else (.25, .5)):
        tramos, t, planos = [], 0.0, []
        for nm, mk, verdad in contenidos:
            t += L
            tramos.append((mk(L), t))
            planos.append({"t0": round(t - L, 3), "t1": round(t, 3), "quien": "broll", "_nm": nm, "_verdad": verdad})
        clip = escribir(cl / f"cortos_{int(L * 100)}.mp4", int(round(t * FPS)) + 3, secuencia(tramos), seed=9, regenerar=regenerar)
        r = correr(clip, planos=[{k: v for k, v in p.items() if not k.startswith("_")} for p in planos])
        cortes = r["cortes"]
        P = sum(1 for c in cortes if any(abs(c - p["t0"]) <= .25 for p in planos[1:]))
        R = sum(1 for p in planos[1:] if any(abs(c - p["t0"]) <= .25 for c in cortes))
        for p, m in zip(planos, r["planos_medidos"]):
            got = m["movimiento"]["movimiento"]
            cl_ = a_clase(got)
            filas.append({"grupo": "cortos", "caso": f"cortos_{int(L * 100)}_{p['_nm']}", "L": L, "verdad": p["_verdad"], "got": got, "clase": cl_, "ok": cl_ == p["_verdad"], "indet": cl_ == "indet",
                          "mal": cl_ not in (p["_verdad"], "indet"), "act": m["movimiento"].get("act_10fps"), "n": m["movimiento"].get("n_cuadros"), "cortes_P": P, "cortes_R": R})
            print(f"  L={L:4.2f} {p['_nm']:16s} verdad={p['_verdad']:5s} got={got:11s} act={m['movimiento'].get('act_10fps')} n={m['movimiento'].get('n_cuadros')}", flush=True)
        print(f"    cortes detectados {cortes} · P={P}/{len(cortes)} R={R}/{len(planos) - 1}", flush=True)
        filas.append({"grupo": "cortos_cortes", "caso": f"cortos_{int(L * 100)}_cortes", "L": L, "P": P, "nP": len(cortes), "R": R, "nR": len(planos) - 1, "ok": P == len(cortes) and R == len(planos) - 1})
    return filas


# ---------------------------------------------------------------------------------------------------------------
# GRUPO splits / insert / pip
def split_frame(top, bot, f, orient):
    def g(k):
        a, b = top(k), bot(k)
        img = b.copy()
        if orient == "h":
            y = int(round(f * H))
            img[:y] = a[:y]
        else:
            x = int(round(f * W))
            img[:, :x] = a[:, :x]
        return img
    return g


def grupo_splits(cl, perfil, regenerar):
    filas = []
    ro = {"foto": lambda s: camara(foto(s, "oscura"), 1.0, 1.0, 9), "movil": lambda s: escena_movil(s, 1.0)}
    alturas = [(.3, "h"), (.4, "h"), (.5, "h"), (.58, "h"), (.7, "h"), (.5, "v")] if perfil != "rapido" else [(.4, "h"), (.58, "h"), (.5, "v")]
    for f, orient in alturas:
        for aroll in (True, False):
            nm = f"split_{orient}{int(f * 100)}_{'aroll' if aroll else 'sinaroll'}"
            if aroll:
                bot = secuencia([(ro["foto"](52), 2.0), (ro["movil"](53), 4.0), (ro["foto"](54), 6.0)])
                fr = split_frame(escena_hablante(51), bot, f, orient)
                verdad_mov = ["foto", "video", "foto"]
            else:
                tp = secuencia([(ro["movil"](55), 2.0), (escena_3d(56), 4.0), (ro["movil"](57), 6.0)])
                bot = secuencia([(ro["foto"](52), 2.0), (ro["movil"](53), 4.0), (ro["foto"](54), 6.0)])
                fr = split_frame(tp, bot, f, orient)
                verdad_mov = ["video", "video", "video"]
            clip = escribir(cl / f"{nm}.mp4", 180, fr, seed=11, regenerar=regenerar)
            comp = "split_h" if orient == "h" else "split_v"
            planos = [{"t0": a, "t1": b, "quien": "broll", "composicion": comp, "costura": f} for a, b in ((0.0, 2.0), (2.0, 4.0), (4.0, 6.0))]
            r = correr(clip, planos=planos)
            cp = r["composiciones_parciales"]
            cub = sum(solape(c["t0"], c["t1"], 0, 6) for c in cp)
            Pn = cub / max(sum(c["t1"] - c["t0"] for c in cp), 1e-6) if cp else 0.0
            Rn = min(cub / 6.0, 1.0)
            pos = cp[0].get("costura") if cp else None            # la costura medida (fraccion); `caja_cambia` solo si no hay `costura`
            if cp and pos is None:
                pos = cp[0]["caja_cambia"][1 if orient == "h" else 0]
            movs = [m["movimiento"]["movimiento"] for m in r["planos_medidos"]]
            ok_mov = sum(a_clase(m) == v for m, v in zip(movs, verdad_mov))
            det = bool(cp) and Rn >= .8 and Pn >= .8
            ok_pos = bool(pos is not None and abs(pos - f) <= .02)
            filas.append({"grupo": "splits", "caso": nm, "orient": orient, "altura": f, "aroll": aroll, "det": det, "pos_ok": ok_pos, "P": round(Pn, 2), "R": round(Rn, 2),
                          "mov_ok": ok_mov, "mov_n": 3, "mov": movs, "verdad_mov": verdad_mov, "elementos": [(e["tipo"], e["t0"], e["t1"]) for e in r["elementos"]][:3]})
            print(f"  {nm:26s} det={int(det)} P={Pn:.2f} R={Rn:.2f} pos={pos} mov={movs} (verdad {verdad_mov})", flush=True)
    return filas


def grupo_insert(cl, perfil, regenerar):
    """Un recuadro (insert) que entra y sale CON corte dentro de una secuencia de splits. Dos casos: el b-roll de la mitad de abajo es una foto
    (el insert es lo unico que cambia en su corte) o un video (el insert queda quieto sobre un fondo que se mueve)."""
    filas = []
    caja = (.16, .51, .84, .82)
    x0, y0, x1, y1 = int(caja[0] * W), int(caja[1] * H), int(caja[2] * W), int(caja[3] * H)
    img_ins = cv2.resize(foto(61, "clara"), (x1 - x0, y1 - y0))
    t_in, t_out = 3.0, 4.5
    for nm, medio in (("insert_en_split_foto", "foto"), ("insert_en_split_video", "video")):
        if medio == "foto":
            bot = secuencia([(camara(foto(52, "oscura"), 1.0, 1.0, 9), 2.0), (camara(foto(53, "oscura"), 1.0, 1.0, 9), 4.5), (camara(foto(54, "oscura"), 1.0, 1.0, 9), 6.0)])
        else:
            bot = secuencia([(camara(foto(52, "oscura"), 1.0, 1.0, 9), 2.0), (escena_movil(53, 1.0), 4.5), (camara(foto(54, "oscura"), 1.0, 1.0, 9), 6.0)])
        base = split_frame(escena_hablante(51), bot, .58, "h")

        def fr(k, base=base):
            im = base(k)
            if t_in <= k / FPS < t_out:
                im = im.copy()
                im[y0:y1, x0:x1] = img_ins
            return im
        clip = escribir(cl / f"{nm}.mp4", 180, fr, seed=13, regenerar=regenerar)
        r = correr(clip)
        ins = [e for e in r["elementos"] if e["tipo"] == "insert"]
        mejor = max(ins, key=lambda e: solape(e["t0"], e["t1"], t_in, t_out), default=None)
        det = bool(mejor and solape(mejor["t0"], mejor["t1"], t_in, t_out) >= .6 * (t_out - t_in))
        t_ok = bool(det and abs(mejor["t0"] - t_in) <= TOL_T and abs(mejor["t1"] - t_out) <= TOL_T)
        filas.append({"grupo": "insert", "caso": nm, "medio": medio, "det": det, "t_ok": t_ok, "caja": mejor.get("caja") if mejor else None,
                      "visto": [(e["tipo"], e["t0"], e["t1"]) for e in r["elementos"]], "splits": [(c["t0"], c["t1"]) for c in r["composiciones_parciales"]]})
        print(f"  {nm} det={int(det)} t={int(t_ok)} elementos={filas[-1]['visto']} splits={filas[-1]['splits']}", flush=True)
    return filas


def silueta(seed):
    """Persona recortada NO rectangular (cabeza + hombros) con textura propia: (bgr[288,180], mascara)."""
    h, w = 288, 180
    tex = _detalle(textura(seed, h, w, formas=6, contraste=.8), seed, .6)     # una persona fotografiada tiene detalle (pelo, tela, rostro)
    m = np.zeros((h, w), np.uint8)
    cv2.ellipse(m, (90, 70), (46, 60), 0, 0, 360, 255, -1)
    cv2.rectangle(m, (72, 120), (108, 150), 255, -1)                              # cuello
    cv2.fillPoly(m, [np.array([[0, 288], [8, 190], [50, 150], [90, 140], [130, 150], [172, 190], [180, 288]], np.int32)], 255)
    return tex, cv2.GaussianBlur(m, (3, 3), 0).astype(np.float32) / 255.0


def grupo_pip(cl, perfil, regenerar):
    filas = []
    tex, mask = silueta(71)
    px, py = 18, 352
    caja_v = [px / W, py / H, (px + 180) / W, 1.0]
    fondos_seq = {"fotos": [lambda s: camara(foto(s, "oscura"), 1.0, 1.0, 9), lambda s: camara(foto(s + 1, "clara"), 1.0, 1.2, 9)],
                  "movil": [lambda s: escena_movil(s, 1.0), lambda s: escena_movil(s + 1, .7)], "3d": [lambda s: escena_3d(s), lambda s: escena_3d(s + 1, .6)]}
    for fn, mk in fondos_seq.items():
        for ncortes in (1, 3):
            nm = f"pip_{fn}_{ncortes}cortes"
            tr = [(mk[i % 2](80 + i * 3), 6.0 * (i + 1) / (ncortes + 1)) for i in range(ncortes + 1)]
            tr[-1] = (tr[-1][0], 6.0)
            bg = secuencia(tr)

            def fr(k, bg=bg):
                t = k / FPS
                im = bg(k).copy()
                dx, dy = int(round(2 * np.sin(2 * np.pi * .7 * t))), int(round(1.5 * np.sin(2 * np.pi * .45 * t)))
                return pegar(im, tex + (0 if (k // 3) % 4 else 12), mask, px + dx, py + dy, 1.0)
            clip = escribir(cl / f"{nm}.mp4", 180, fr, seed=17, regenerar=regenerar)
            r = correr(clip)
            pips = [e for e in r["elementos"] if e["tipo"] == "pip"]
            mejor = max(pips, key=lambda e: solape(e["t0"], e["t1"], 0, 6), default=None)
            det = bool(mejor and solape(mejor["t0"], mejor["t1"], 0, 6) >= 4.8)
            iou = ev._iou_f(mejor["caja"], caja_v) if mejor else 0.0
            filas.append({"grupo": "pip", "caso": nm, "fondo": fn, "cortes": ncortes, "det": det, "iou": round(iou, 2), "caja_ok": iou >= .6, "caja": mejor["caja"] if mejor else None,
                          "otros": [(e["tipo"], e["t0"], e["t1"]) for e in r["elementos"] if e is not mejor][:3]})
            print(f"  {nm:24s} det={int(det)} iou={iou:.2f} caja={filas[-1]['caja']} verdad={[round(v, 2) for v in caja_v]} otros={filas[-1]['otros']}", flush=True)
    return filas


# ---------------------------------------------------------------------------------------------------------------
# GRUPO subtitulo / ocr (con OCR en CPU)
def texto_parche(texto, px, fondo=None, relleno=(255, 255, 255, 255), contorno=(0, 0, 0, 255), ancho=330):
    if fondo:
        return _pil_parche(ancho, int(px * 1.9), lambda d: (d.rounded_rectangle((0, 0, ancho - 1, int(px * 1.9) - 1), radius=10, fill=fondo),
                                                             d.text((ancho / 2, px * .95), texto, font=_font(px), fill=(0, 0, 0, 255), anchor="mm")))
    return _pil_parche(ancho, int(px * 1.9), lambda d: d.text((ancho / 2, px * .95), texto, font=_font(px), fill=relleno, stroke_width=4, stroke_fill=contorno, anchor="mm"))


def grupo_subtitulo(cl, perfil, regenerar):
    filas = []
    frases = ["me desperte con el pitido", "y no podia dormir", "probe de todo", "nada me ayudaba", "hasta que encontre esto", "las gotitas debajo de la lengua",
              "en dos semanas cambio", "ahora duermo bien"]
    pat = [texto_parche(f, 32) for f in frases]
    cart = texto_parche("ENVIO GRATIS", 32, fondo=(255, 212, 0, 255))
    A, B = escena_hablante(91), escena_hablante(92)
    y1c, y2c = .78, .30                   # centro del subtitulo en cada tramo
    t_cut, dur = 4.0, 8.0

    def fr(k):
        t = k / FPS
        im = (A(k) if t < t_cut else B(k)).copy()
        j = int(t / .8) % len(frases)
        yc = y1c if t < t_cut else y2c
        pegar(im, pat[j][0], pat[j][1], int((W - 330) / 2), int(yc * H - 32 * .95), 1.0)
        if 1.0 <= t < 3.4:                # cartel con la letra del mismo tamano
            pegar(im, cart[0], cart[1], int((W - 330) / 2), int(.10 * H), 1.0)
        return im
    clip = escribir(cl / "subtitulo_dos_tramos.mp4", int(dur * FPS), fr, seed=19, regenerar=regenerar)
    r = correr(clip, ocr=True)
    bandas = r.get("bandas_subtitulo")
    if not bandas:
        bf = r.get("banda_subtitulo_filas")
        bandas = [{"t0": 0.0, "t1": dur, "filas": bf}] if bf else []
    verdad = [(0.0, t_cut, y1c), (t_cut, dur, y2c)]
    for t0, t1, yc in verdad:
        fr_ = yc * ev.GH
        cand = [b for b in bandas if b.get("filas") and solape(b["t0"], b["t1"], t0, t1) >= .5 * (t1 - t0)]
        b = max(cand, key=lambda b: solape(b["t0"], b["t1"], t0, t1), default=None)
        ok = bool(b and b["filas"][0] <= fr_ <= b["filas"][1] and (b["filas"][1] - b["filas"][0]) <= 8 and b["filas"][0] >= fr_ - 5 and b["filas"][1] <= fr_ + 5)
        filas.append({"grupo": "subtitulo", "caso": f"banda_{t0}-{t1}", "ok": ok, "banda": b["filas"] if b else None, "verdad_fila": round(fr_, 1)})
        print(f"  banda tramo {t0}-{t1}: ok={int(ok)} banda={b['filas'] if b else None} fila verdad={fr_:.1f}", flush=True)
    ov = [e for e in r["elementos"] if e["tipo"] == "overlay"]
    mejor = max(ov, key=lambda e: solape(e["t0"], e["t1"], 1.0, 3.4), default=None)
    det = bool(mejor and solape(mejor["t0"], mejor["t1"], 1.0, 3.4) >= 1.2)
    filas.append({"grupo": "subtitulo", "caso": "cartel_misma_letra", "ok": det, "visto": [(e["tipo"], e["t0"], e["t1"]) for e in r["elementos"]]})
    print(f"  cartel con letra igual al subtitulo: emitido={int(det)} elementos={[(e['tipo'], e['t0'], e['t1']) for e in r['elementos']]}", flush=True)
    s = r["subtitulo"]
    filas.append({"grupo": "subtitulo", "caso": "y_centro", "ok": bool(s.get("hay")), "y_centro": s.get("y_centro"), "altura_fija": s.get("altura_fija")})
    print(f"  subtitulo: hay={s.get('hay')} y_centro={s.get('y_centro')} altura_fija={s.get('altura_fija')} (dos alturas en el video: .78 y .30)", flush=True)
    return filas


def grupo_ocr(cl, perfil, regenerar):
    """Una placa de 8 s dentro de un video de 30 s (entre dos planos en movimiento): su titulo aparece a destiempo y se va antes de que
    pase el cuadro de OCR uniforme. Verdad: cada texto + el intervalo en que esta visible."""
    filas = []
    bg = textura(95, formas=4, brillo=.15, contraste=.4)
    # (texto, desde, hasta) en segundos DESDE EL INICIO DE LA PLACA
    textos = [("Recupera tu silencio", 1.0, 2.2, 52, .35), ("Envio gratis", 2.6, 3.3, 40, .58), ("Pidelo en tu farmacia", 5.0, 8.0, 36, .74)]
    parches = [texto_parche(t, px, ancho=340) for t, _, _, px, _ in textos]
    P0, P1, dur = 10.0, 18.0, 30.0

    def placa(k):
        t = k / FPS
        im = bg.copy()
        for (tx, d0, d1, px, yc), (b, m) in zip(textos, parches):
            if d0 <= t < d1:
                pegar(im, b, m, int((W - 340) / 2), int(yc * H - px * .95), 1.0)
        return im
    fr = secuencia([(escena_movil(97, .6), P0), (placa, P1), (escena_movil(98, .6), dur)])
    clip = escribir(cl / "ocr_placa_destiempo.mp4", int(dur * FPS), fr, seed=23, regenerar=regenerar)
    r = correr(clip, ocr=True)
    obs = [(l["txt"], l["t"]) for l in (r.get("_lineas_ocr") or [])]
    for l in r.get("_lineas_ocr_dirigido") or []:
        obs.append((l["txt"], l["t"]))
    for e in r["elementos"]:
        obs += [(t["texto"], t["t"]) for t in e.get("textos", [])]
    for t_ in r.get("textos") or []:
        obs.append((t_["texto"], t_["t"]))
    for tx, d0, d1, _, _ in textos:
        ok_a = any(_similar(tx, o) >= .7 for o, _ in obs)                                          # leido en CUALQUIER momento (la metrica vieja)
        ok_t = any(_similar(tx, o) >= .7 and P0 + d0 - .1 <= t <= P0 + d1 + .1 for o, t in obs)    # leido CUANDO esta visible
        filas.append({"grupo": "ocr", "caso": f"texto_{tx}", "ok": ok_t, "ok_sin_tiempo": ok_a, "visible": [P0 + d0, P0 + d1]})
        print(f"  «{tx}» visible {P0 + d0}-{P0 + d1}: leido en su tiempo={int(ok_t)} (en cualquier momento={int(ok_a)})", flush=True)
    print(f"    cuadros de OCR: base {r.get('_ocr_cuadros')} + elementos/dirigidos {r.get('_ocr_cuadros_elementos')}", flush=True)
    return filas


def escena_3d_gemela(seed, fase, amp=1.0):
    """Render 3D oscuro IGUAL de estilo que otro (mismo color, mismo fondo, mismo objeto) con otra fase de giro: el limite entre dos renders
    oscuros parecidos (punto debil real de R68: jj3 ~22 s y ~118,7 s)."""
    g = escena_3d(seed, amp)
    return lambda k: g(k + fase)


def textura_oscura(seed):
    """Textura oscura de poco contraste con pequeno desplazamiento (renders / fotos oscuras)."""
    big = textura(seed, H + 40, W + 40, formas=10, brillo=.10, contraste=.25, valor=.55)
    return lambda k: big[int(20 + 12 * np.sin(k / FPS * 1.3)):int(20 + 12 * np.sin(k / FPS * 1.3)) + H, 20:20 + W]


def grupo_limites(cl, perfil, regenerar):
    """LIMITES DE PLANO con limites_plano.detectar: corte seco / fundido 0,2-0,6 s / deslizamiento entre pares, incluidos pares OSCUROS PARECIDOS
    (3d gemelo, textura oscura), y controles sin limite. ok = un limite confirmado a <= 0,25 s (+ mitad del fundido) del real y ninguno de mas."""
    import limites_plano as lpl
    filas = []
    pares = {"movil>movil": (escena_movil(61, 1.0), escena_movil(62, 1.0)), "hablante>movil": (escena_hablante(63), escena_movil(64, .6)),
             "3d>3d": (escena_3d(65), escena_3d(66, .7)), "3dgemelo>3dgemelo": (escena_3d(67), escena_3d_gemela(67, 40, 1.0)),
             "oscura>oscura": (textura_oscura(68), textura_oscura(69)), "foto>foto": (camara(foto(70, "oscura"), 1.0, 1.0, 9), camara(foto(71, "oscura"), 1.0, 1.0, 9))}
    modos = [("seco", 0), ("fundido", .2), ("fundido", .4), ("fundido", .6), ("slide", .4)]
    if perfil == "rapido":
        pares = {k: v for k, v in pares.items() if k in ("3d>3d", "3dgemelo>3dgemelo", "oscura>oscura")}
    tc = 3.0
    for pn, (a, b) in pares.items():
        for modo, d in modos:
            nm = f"limite_{pn.replace('>', '_')}_{modo}{int(d * 100) if d else ''}"
            clip = escribir(cl / f"{nm}.mp4", 180, transicion(a, b, tc, modo if modo != "slide" else "slide", d), seed=11, regenerar=regenerar)
            L = lpl.detectar(str(clip))
            tol = 0.25 + d / 2
            hit = [x for x in L if abs(x["t"] - tc) <= tol]
            fp = [x for x in L if abs(x["t"] - tc) > tol]
            filas.append({"grupo": "limites", "caso": nm, "par": pn, "modo": modo + (str(int(d * 100)) if d else ""), "ok": bool(hit) and not fp,
                          "rec": bool(hit), "fp": len(fp), "tipo": hit[0]["tipo"] if hit else None})
            print(f"  {nm:46s} rec={bool(hit)} fp={len(fp)} tipo={filas[-1]['tipo']} {[ (x['t'], x['tipo'], x['puntos']) for x in L][:4]}", flush=True)
    for nm, f in (("movil", escena_movil(72, 1.0)), ("3d", escena_3d(73)), ("hablante", escena_hablante(74)), ("oscura", textura_oscura(75))):
        clip = escribir(cl / f"limite_control_{nm}.mp4", 180, f, seed=12, regenerar=regenerar)
        L = lpl.detectar(str(clip))
        filas.append({"grupo": "limites_control", "caso": f"limite_control_{nm}", "ok": not L, "rec": True, "fp": len(L)})
        print(f"  control {nm:10s} limites falsos={len(L)} {[(x['t'], x['puntos']) for x in L]}", flush=True)
    return filas


def grupo_texto(cl, perfil, regenerar):
    """03-10 `clasificar_texto.py`: subtítulo sincronizado con una «voz» sintética (words[] fabricados) vs cartel fijo vs cartel
    que cruza un corte (UNO) vs cartel que cambia por plano (DOS) vs texto dentro de un insert (entra y sale con él) vs texto de
    una placa (endcard); y el MISMO clip sin voz: todo texto quemado es cartel. OCR denso real (2 fps) sobre el clip."""
    import clasificar_texto as CT
    filas = []
    frases = ["me desperte con el pitido", "y no podia dormir", "probe de todo", "nada me ayudaba", "hasta que encontre esto",
              "unas gotitas debajo de la lengua", "en dos semanas cambio", "ahora duermo mejor", "lo recomiendo siempre", "probalo vos"]
    pat = [texto_parche(f, 26) for f in frases]
    envio = texto_parche("ENVIO GRATIS", 30, fondo=(255, 212, 0, 255), relleno=(0, 0, 0, 255), ancho=240)
    oferta = texto_parche("OFERTA 2X1", 30, fondo=(40, 40, 220, 255), ancho=220)
    dia1, dia30 = texto_parche("DIA 1", 30, ancho=150), texto_parche("DIA 30", 30, ancho=150)
    cel = texto_parche("CELULAS", 18, fondo=(250, 250, 250, 255), relleno=(0, 0, 0, 255), ancho=120)
    tin, piezas = texto_parche("TINICALM", 40, ancho=300), texto_parche("12 PIEZAS", 26, ancho=200)
    A, B = escena_hablante(71), escena_hablante(72)
    placa_bg = textura(73, formas=0, contraste=.15, brillo=.35)
    ins_tex = textura(74, formas=6)
    c1, c2, dur = 6.0, 10.0, 14.0
    caja_ins = (0.55, 0.40, 0.95, 0.60)

    def fr(k):
        t = k / FPS
        im = (A(k) if t < c1 else B(k) if t < c2 else placa_bg).copy()
        if t >= c2:                                             # placa (endcard): textos de la imagen de la placa
            pegar(im, tin[0], tin[1], int((W - 300) / 2), int(.35 * H), 1.0)
            pegar(im, piezas[0], piezas[1], int((W - 200) / 2), int(.55 * H), 1.0)
            return im
        j = int(t)                                              # subtítulo: una frase por segundo, abajo, centrado
        pegar(im, pat[j][0], pat[j][1], int((W - 330) / 2), int(.80 * H), 1.0)
        if 1.0 <= t < 4.0:
            pegar(im, envio[0], envio[1], int((W - 240) / 2), int(.08 * H), 1.0)
        if 4.5 <= t < 8.0:                                      # cruza el corte de 6,0 s: UN cartel
            pegar(im, oferta[0], oferta[1], int((W - 220) / 2), int(.22 * H), 1.0)
        if 2.5 <= t < c1 - 0.05:
            pegar(im, dia1[0], dia1[1], 20, int(.45 * H), 1.0)
        if c1 + 0.2 <= t < c2 - 0.2:
            pegar(im, dia30[0], dia30[1], 20, int(.45 * H), 1.0)
        if 7.0 <= t < 9.0:                                      # insert con su texto adentro
            x0, y0, x1, y1 = (int(caja_ins[0] * W), int(caja_ins[1] * H), int(caja_ins[2] * W), int(caja_ins[3] * H))
            im[y0:y1, x0:x1] = ins_tex[:y1 - y0, :x1 - x0]
            pegar(im, cel[0], cel[1], x0 + 12, y0 + 40, 1.0)
        return im
    clip = escribir(cl / "texto_clasificar.mp4", int(dur * FPS), fr, seed=23, regenerar=regenerar)
    lin, _ = CT.ocr_denso(clip, dur, cl / "texto_clasificar_ocr.json")
    words = []
    for i, f in enumerate(frases):
        ps = f.split()
        for k, w in enumerate(ps):
            words.append({"text": w, "start": i + 0.9 * k / len(ps), "end": i + 0.9 * (k + 1) / len(ps)})
    planos = [{"t0": 0.0, "t1": c1, "quien": "aroll", "composicion": "full"}, {"t0": c1, "t1": c2, "quien": "broll", "composicion": "full"},
              {"t0": c2, "t1": dur, "quien": "placa", "composicion": "full"}]
    ev = {"elementos": [{"tipo": "insert", "t0": 7.0, "t1": 9.0, "caja": list(caja_ins)}]}
    nb = lambda o: CT.plano(o["texto"])  # noqa: E731
    for voz in (True, False):
        r = CT.clasificar(lin, words if voz else [], ev, planos, dur)
        ov, ins, plc, subs = r["overlays"], r["texto_insert"], r["texto_placa"], r["_sub_tracks"]
        casos = []
        if voz:
            casos.append(("subtitulo_sincronizado", r["subtitulo"]["hay"] and len(subs) >= 7
                          and not any(o["caja"][1] > .7 for o in ov), f"sub={r['subtitulo']['hay']} {len(subs)} textos"))
            casos.append(("cartel_fijo", any("envio" in nb(o) and o["t0"] <= 1.6 and o["t1"] >= 3.4 for o in ov), ""))
            of = [o for o in ov if "oferta" in nb(o)]
            casos.append(("cartel_cruza_corte_uno", len(of) == 1 and of[0]["t0"] <= 5.0 and of[0]["t1"] >= 7.5,
                          f"{[(o['t0'], o['t1']) for o in of]}"))
            dd = [o for o in ov if nb(o).startswith("dia")]
            casos.append(("cartel_por_plano_dos", len(dd) == 2 and {nb(o) for o in dd} == {"diauno", "diatreinta"},
                          f"{[(o['t0'], o['t1'], o['texto']) for o in dd]}"))
            casos.append(("texto_insert", any("celulas" in nb(o) for o in ins) and not any("celulas" in nb(o) for o in ov), ""))
            casos.append(("texto_placa", any("tinicalm" in nb(o) for o in plc) and not any("tinicalm" in nb(o) for o in ov), ""))
        else:
            n_fr = sum(1 for o in ov if o["caja"][1] > .7)
            casos.append(("sin_voz_todo_cartel", (not r["subtitulo"]["hay"]) and n_fr >= 7 and len(subs) == 0,
                          f"sub={r['subtitulo']['hay']} frases-como-cartel={n_fr}"))
        for nm, ok, det in casos:
            filas.append({"grupo": "texto", "caso": nm, "ok": bool(ok), "detalle": det})
            print(f"  {nm}: ok={int(bool(ok))} {det}", flush=True)
    return filas


GRUPOS = {"texto": grupo_texto, "limites": grupo_limites, "carteles": grupo_carteles, "controles": grupo_controles, "fotos": grupo_fotos, "cortes": grupo_cortes, "cortos": grupo_cortos, "splits": grupo_splits,
          "insert": grupo_insert, "pip": grupo_pip, "subtitulo": grupo_subtitulo, "ocr": grupo_ocr, "aperturas": grupo_aperturas}


# ---------------------------------------------------------------------------------------------------------------
# resumen
def _cuenta(filas, clave, ok):
    d = {}
    for f in filas:
        d.setdefault(str(f.get(clave)), []).append(f)
    return {k: f"{sum(1 for x in v if x.get(ok))}/{len(v)}" for k, v in sorted(d.items())}


def resumen(filas):
    out = {}
    por = {}
    for f in filas:
        por.setdefault(f["grupo"], []).append(f)
    for g, fs in por.items():
        s = {}
        if g == "carteles":
            s["det"] = f"{sum(f['det'] for f in fs)}/{len(fs)}"
            s["t_ok"] = f"{sum(f['t_ok'] for f in fs)}/{len(fs)}"
            s["fp"] = sum(f["fp"] for f in fs)
            for c in ("fondo", "estilo", "tam", "alfa", "entrada"):
                s[f"det_por_{c}"] = _cuenta(fs, c, "det")
        elif g == "controles":
            s["elementos_falsos"] = sum(f["fp"] for f in fs)
        elif g in ("fotos", "cortos"):
            s["ok"] = f"{sum(f['ok'] for f in fs)}/{len(fs)}"
            s["indeterminado"] = sum(f["indet"] for f in fs)
            s["mal"] = sum(f["mal"] for f in fs)
            s["foto_ok"] = f"{sum(f['ok'] for f in fs if f['verdad'] == 'foto')}/{sum(1 for f in fs if f['verdad'] == 'foto')}"
            s["video_ok"] = f"{sum(f['ok'] for f in fs if f['verdad'] == 'video')}/{sum(1 for f in fs if f['verdad'] == 'video')}"
            if g == "cortos":
                s["ok_por_L"] = _cuenta(fs, "L", "ok")
                s["mal_por_L"] = {k: sum(1 for f in fs if str(f["L"]) == k and f["mal"]) for k in sorted({str(f["L"]) for f in fs})}
        elif g == "cortos_cortes":
            s["cortes_P"] = f"{sum(f['P'] for f in fs)}/{sum(f['nP'] for f in fs)}"
            s["cortes_R"] = f"{sum(f['R'] for f in fs)}/{sum(f['nR'] for f in fs)}"
        elif g == "cortes":
            s["ok"] = f"{sum(f['ok'] for f in fs)}/{len(fs)}"
            s["salida_ok"] = f"{sum(f['ok_salida'] for f in fs)}/{len(fs)}"
            s["apertura_ok"] = f"{sum(f['ok_apertura'] for f in fs)}/{len(fs)}"
            s["ok_por_modo"] = _cuenta(fs, "modo", "ok")
            s["ok_por_par"] = _cuenta(fs, "par", "ok")
        elif g == "splits":
            s["composicion_detectada"] = f"{sum(f['det'] for f in fs)}/{len(fs)}"
            s["costura_ok"] = f"{sum(f['pos_ok'] for f in fs)}/{len(fs)}"
            s["movimiento_ok"] = f"{sum(f['mov_ok'] for f in fs)}/{sum(f['mov_n'] for f in fs)}"
            s["det_con_aroll"] = f"{sum(f['det'] for f in fs if f['aroll'])}/{sum(1 for f in fs if f['aroll'])}"
            s["det_sin_aroll"] = f"{sum(f['det'] for f in fs if not f['aroll'])}/{sum(1 for f in fs if not f['aroll'])}"
            s["mov_con_aroll"] = f"{sum(f['mov_ok'] for f in fs if f['aroll'])}/{sum(f['mov_n'] for f in fs if f['aroll'])}"
            s["mov_sin_aroll"] = f"{sum(f['mov_ok'] for f in fs if not f['aroll'])}/{sum(f['mov_n'] for f in fs if not f['aroll'])}"
        elif g == "pip":
            s["det"] = f"{sum(f['det'] for f in fs)}/{len(fs)}"
            s["caja_iou>=0.6"] = f"{sum(f['caja_ok'] for f in fs)}/{len(fs)}"
            s["det_por_cortes"] = _cuenta(fs, "cortes", "det")
        elif g == "insert":
            s["det"] = f"{sum(f['det'] for f in fs)}/{len(fs)}"
            s["t_ok"] = f"{sum(f['t_ok'] for f in fs)}/{len(fs)}"
        else:
            s["ok"] = f"{sum(f['ok'] for f in fs)}/{len(fs)}"
            if g == "ocr":
                s["ok_sin_tiempo"] = f"{sum(f['ok_sin_tiempo'] for f in fs)}/{len(fs)}"
        out[g] = s
    return out


def imprimir(res, antes=None):
    for g, s in res.items():
        print(f"== {g}")
        for k, v in s.items():
            a = antes.get(g, {}).get(k) if antes else None
            extra = f"   (antes: {a})" if antes and a != v else ""
            print(f"   {k}: {v}{extra}")


def main(argv):
    ap = argparse.ArgumentParser(description="Sondas sinteticas de eventos_video.py")
    ap.add_argument("--grupos", default="carteles,controles,fotos,cortes,aperturas,cortos,splits,insert,pip,subtitulo,ocr,texto")
    ap.add_argument("--perfil", default="completo", choices=["rapido", "completo"])
    ap.add_argument("--out")
    ap.add_argument("--comparar")
    ap.add_argument("--regenerar", action="store_true")
    ap.add_argument("--reanudar", action="store_true", help="con --out: salta los grupos que ya estan en ese JSON (se guarda tras cada grupo)")
    ap.add_argument("--sin-ocr", action="store_true", help="carteles/controles/splits/pip/insert sin OCR (rapido; un overlay que pide texto no se confirma)")
    ap.add_argument("--gpu", action="store_true", help="OCR en GPU (dentro de gpu_lock); por defecto CPU")
    ap.add_argument("--modulo", help="ruta de OTRA version de eventos_video.py (p. ej. la de antes, para medir el «antes» con los mismos clips)")
    a = ap.parse_args(argv)
    global USAR_OCR, ev
    USAR_OCR = not a.sin_ocr
    if a.modulo:
        from importlib.machinery import SourceFileLoader
        ev = SourceFileLoader("eventos_video_alt", a.modulo).load_module()
    if a.gpu:
        os.environ["OCR_GPU"] = "1"
    cl = SAL / f"clips_{VERSION}"
    cl.mkdir(parents=True, exist_ok=True)
    filas = []
    hechos = set()
    if a.reanudar and a.out and Path(a.out).exists():
        filas = json.loads(Path(a.out).read_text(encoding="utf-8"))["filas"]
        hechos = {f["grupo"].split("_")[0] for f in filas}
    t0 = time.time()
    for g in a.grupos.split(","):
        if g in hechos:
            print(f"### {g} (ya hecho)", flush=True)
            continue
        print(f"### {g}", flush=True)
        t = time.time()
        filas += GRUPOS[g](cl, a.perfil, a.regenerar)
        print(f"   ({time.time() - t:.0f} s)", flush=True)
        if a.out:
            Path(a.out).parent.mkdir(parents=True, exist_ok=True)
            Path(a.out).write_text(json.dumps({"perfil": a.perfil, "resumen": resumen(filas), "filas": filas}, ensure_ascii=False, indent=1, default=ev._json_np), encoding="utf-8")
    res = resumen(filas)
    antes = json.loads(Path(a.comparar).read_text(encoding="utf-8"))["resumen"] if a.comparar else None
    print("\n########## RESUMEN ##########")
    imprimir(res, antes)
    print(f"({time.time() - t0:.0f} s en total)")


if __name__ == "__main__":
    main(sys.argv[1:])
