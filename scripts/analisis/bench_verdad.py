# -*- coding: utf-8 -*-
"""BENCH LOCAL - generador de las VERDADES SINTÉTICAS exactas (14-10). Todo con semilla fija: se puede regenerar idéntico.

    PYTHONUTF8=1 .venv-voz/Scripts/python.exe scripts/analisis/bench_verdad.py [B1 B2 B4 B5 B6 B7] [--forzar]

Salida: analisis/bench-local/_verdad/<etapa>/ (imágenes/video/audio + verdad.json) y _verdad/README.md.
  B1 zoom      12 cuadros reales del banco de b-roll × escalas 1,00/1,05/1,10/1,20 (ffmpeg crop+scale desde el centro) -> 48 filas
  B2 dirección 12 cuadros × paneo de 1 s con recorte móvil (izq/der/arriba/abajo) + control quieto -> 60 filas (mp4 + 1.er/último cuadro)
  B4 texto     cartel de la casa (texto_pantalla.render, Poppins Bold, estilos reales) sobre cuadros: 16 textos y 8 emojis (código conocido)
  B5 formas    flechas y círculos dibujados con caja EXACTA + cuadros sin forma (control)
  B6 recorte   PNG del producto (alfa por umbral de fondo liso) pegado sobre cuadros -> máscara exacta
  B7 audio     clips generados de una tanda en disco (R75 ad1/ad2: job.json takes[].g = texto del guión) -> wav 16 kHz + texto
Los cuadros base salen de BANCO CLIPS MENTRA LABS (b-roll generado: sin subtítulos ni texto quemado), vertical 9:16, a 540×960.
"""
import json
import random
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
BENCH = RAIZ / "analisis" / "bench-local"
VERDAD = BENCH / "_verdad"
BANCO = Path(r"C:/Users/user/Downloads/BANCO CLIPS MENTRA LABS")
TANDA_B7 = Path(r"C:/Users/user/Downloads/R75")
SEMILLA = 14
W, H = 540, 960
ZOOMS = (1.00, 1.05, 1.10, 1.20)
DIRS = ("izq", "der", "arriba", "abajo", "quieto")
N_BASE = 12

TEXTOS = [
    "Dormí mejor desde la primera semana", "3 CAUSAS DEL ZUMBIDO", "¿Y si a mí no me funciona?", "ENVÍO GRATIS",
    "30 días de garantía", "Mentra Labs", "El pitido bajó un 40 %", "Pedilo hoy con descuento", "Ginkgo biloba + melisa",
    "No es magia, es constancia", "Tinnitus: lo que nadie te dice", "Probalo 90 días sin riesgo", "Volví a dormir de corrido",
    "Cuántos meses tarda en bajar", "Los 5 hábitos que lo empeoran", "Link en la descripción",
]
EMOJIS = ["👇", "✅", "❌", "⚠️", "🔥", "👉", "👂", "💧"]
EMOJI_FRASES = ["Mirá abajo", "Esto sí funciona", "Cuidado con esto", "Ojo con eso", "Tocá acá", "Lo que escuchás", "Una gota por día",
                "Sin vueltas"]
ESTILOS_CARTEL = ["blanca", "invertida", "tintada", "amarillo", "roja"]


def sh(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, **kw)
    if r.returncode:
        raise RuntimeError(r.stderr.decode("utf8", "replace")[-400:])
    return r


def escribir(carpeta, filas, extra=None):
    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / "verdad.json").write_text(json.dumps({"filas": filas, **(extra or {})}, ensure_ascii=False, indent=1), encoding="utf8")


def hecho(carpeta, forzar):
    return (carpeta / "verdad.json").exists() and not forzar


def leer(etapa):
    return json.loads((VERDAD / etapa / "verdad.json").read_text(encoding="utf8"))["filas"]


def ruta(etapa, nombre):
    return str(VERDAD / etapa / nombre)


# ---------------------------------------------------------------------------------------------------------------------------
def cuadros_base():
    """N_BASE cuadros reales (jpg 540×960) de clips del banco, elegidos con semilla fija entre carpetas distintas."""
    carpeta = VERDAD / "_base"
    lista = carpeta / "base.json"
    if lista.exists():
        return [str(carpeta / x) for x in json.loads(lista.read_text(encoding="utf8"))]
    carpeta.mkdir(parents=True, exist_ok=True)
    claves = sorted(k for k in json.loads((BANCO / "_INDICE_LOCAL.json").read_text(encoding="utf8")) if k.endswith(".mp4") and not k.startswith("_"))
    rnd = random.Random(SEMILLA)
    rnd.shuffle(claves)
    por_carpeta, out = {}, []
    import cv2
    try:        # 14-10: un cuadro con texto quemado (p. ej. una captura de pantalla con «PLAY 0:58») ensucia el B4/B5 -> se descarta con RapidOCR
        from rapidocr_onnxruntime import RapidOCR
        ocr = RapidOCR()
    except Exception:  # noqa: BLE001
        ocr = None
    for k in claves:
        c = k.split("/")[0]
        if por_carpeta.get(c, 0) >= 2 or not (BANCO / k).exists():
            continue
        cap = cv2.VideoCapture(str(BANCO / k))
        w, h, n = cap.get(cv2.CAP_PROP_FRAME_WIDTH), cap.get(cv2.CAP_PROP_FRAME_HEIGHT), cap.get(cv2.CAP_PROP_FRAME_COUNT)
        cap.release()
        if not (h > w * 1.5 and n > 30):
            continue
        dst = carpeta / f"base_{len(out):02d}.jpg"
        t = min(1.5, max(0.3, n / 24 / 2))
        try:
            sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(BANCO / k), "-frames:v", "1", "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}",
                "-q:v", "2", str(dst)])
        except RuntimeError:
            continue
        if ocr is not None:
            res, _ = ocr(str(dst))
            if any(float(s) >= 0.5 and len(str(t).strip()) >= 2 for _b, t, s in (res or [])):
                continue
        por_carpeta[c] = por_carpeta.get(c, 0) + 1
        out.append((dst.name, k))
        if len(out) == N_BASE:
            break
    lista.write_text(json.dumps([a for a, _ in out]), encoding="utf8")
    (carpeta / "origen.json").write_text(json.dumps(dict(out), ensure_ascii=False, indent=1), encoding="utf8")
    return [str(carpeta / a) for a, _ in out]


# ---------------------------------------------------------------------------------------------------------------------------
def gen_b1(forzar):
    d = VERDAD / "B1"
    if hecho(d, forzar):
        return
    d.mkdir(parents=True, exist_ok=True)
    filas = []
    for i, base in enumerate(cuadros_base()):
        for z in ZOOMS:
            dst = d / f"z{int(round(z * 100)):03d}_{i:02d}.jpg"
            vf = "null" if z == 1.0 else f"crop=iw/{z}:ih/{z}:(iw-iw/{z})/2:(ih-ih/{z})/2,scale={W}:{H}:flags=lanczos"
            sh(["ffmpeg", "-v", "error", "-y", "-i", base, "-vf", vf, "-q:v", "2", str(dst)])
            filas.append({"id": f"B1-{i:02d}-{int(round(z * 100))}", "base": base, "imagen": str(dst), "zoom": z})
    escribir(d, filas, {"clases": list(ZOOMS), "nota": "imagen 2 = recorte central 1/z reescalado al tamaño original (zoom z)"})


def gen_b2(forzar):
    d = VERDAD / "B2"
    if hecho(d, forzar):
        return
    import cv2
    d.mkdir(parents=True, exist_ok=True)
    T, K = 1.0, 0.88            # 1 s; ventana = 88 % del cuadro -> el recorte recorre el 12 % del lado
    expr = {  # (x, y) del recorte; el CONTENIDO se desplaza al revés que la ventana
        "izq": ("(iw-ow)*t/%s" % T, "(ih-oh)/2"),          # ventana a la derecha -> el contenido va a la izquierda
        "der": ("(iw-ow)*(1-t/%s)" % T, "(ih-oh)/2"),
        "arriba": ("(iw-ow)/2", "(ih-oh)*t/%s" % T),
        "abajo": ("(iw-ow)/2", "(ih-oh)*(1-t/%s)" % T),
        "quieto": ("(iw-ow)/2", "(ih-oh)/2"),
    }
    filas = []
    for i, base in enumerate(cuadros_base()):
        for dr in DIRS:
            x, y = expr[dr]
            mp4 = d / f"{dr}_{i:02d}.mp4"
            sh(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "24", "-t", str(T), "-i", base, "-vf",
                f"crop=w=iw*{K}:h=ih*{K}:x='{x}':y='{y}',scale={W}:{H}:flags=lanczos,format=yuv420p", "-c:v", "libx264", "-crf", "17", "-r", "24", str(mp4)])
            cap = cv2.VideoCapture(str(mp4))
            fr = []
            while True:
                ok, f = cap.read()
                if not ok:
                    break
                fr.append(f)
            cap.release()
            a, b = d / f"{dr}_{i:02d}_a.jpg", d / f"{dr}_{i:02d}_b.jpg"
            cv2.imwrite(str(a), fr[0], [cv2.IMWRITE_JPEG_QUALITY, 95])
            cv2.imwrite(str(b), fr[-1], [cv2.IMWRITE_JPEG_QUALITY, 95])
            filas.append({"id": f"B2-{i:02d}-{dr}", "video": str(mp4), "a": str(a), "b": str(b), "direccion": dr, "n_cuadros": len(fr)})
    escribir(d, filas, {"clases": list(DIRS), "nota": "dirección = hacia dónde se desplaza el CONTENIDO visible (izq: lo que se ve va hacia la izquierda)"})


# ---------------------------------------------------------------------------------------------------------------------------
def _cartel(texto, estilo, fs):
    sys.path.insert(0, str(RAIZ))
    import texto_pantalla as TP
    im, _ = TP.render(texto, estilo=estilo, fs=fs)
    return im


def gen_b4(forzar):
    d = VERDAD / "B4"
    if hecho(d, forzar):
        return
    from PIL import Image
    d.mkdir(parents=True, exist_ok=True)
    base = cuadros_base()
    rnd = random.Random(SEMILLA + 4)
    filas = []

    def pegar(tipo, k, texto, extra):
        bg = Image.open(base[k % len(base)]).convert("RGBA")
        estilo = ESTILOS_CARTEL[k % len(ESTILOS_CARTEL)]
        fs = rnd.choice([84, 96, 108])
        cart = _cartel(texto, estilo, fs)
        esc = W / 1080                       # el cartel se arma en el lienzo de 1080 de ancho
        cart = cart.resize((max(1, round(cart.width * esc)), max(1, round(cart.height * esc))), Image.LANCZOS)
        y = round(H * rnd.choice([0.14, 0.30, 0.50, 0.66]))
        x = (W - cart.width) // 2
        bg.alpha_composite(cart, (x, y))
        dst = d / f"{tipo}_{k:02d}.jpg"
        bg.convert("RGB").save(dst, quality=95)
        filas.append({"id": f"B4-{tipo}-{k:02d}", "imagen": str(dst), "tipo": tipo, "texto": texto, "estilo": estilo,
                      "caja": [x / W, y / H, (x + cart.width) / W, (y + cart.height) / H], **extra})

    for k, t in enumerate(TEXTOS):
        pegar("texto", k, t, {})
    for k, e in enumerate(EMOJIS):
        pegar("emoji", k, f"{EMOJI_FRASES[k]} {e}", {"emoji": e, "opcion": "ABCDEFGH"[k]})
    escribir(d, filas, {"emojis": EMOJIS, "nota": "cartel = texto_pantalla.render (Poppins Bold + Segoe UI Emoji), estilos de la casa"})


# ---------------------------------------------------------------------------------------------------------------------------
def _flecha(dr, p0, p1, color, grosor):
    import math
    dr.line([p0, p1], fill=color, width=grosor)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    L = grosor * 5
    pts = [p1, (p1[0] - L * math.cos(ang - 0.45), p1[1] - L * math.sin(ang - 0.45)), (p1[0] - L * math.cos(ang + 0.45), p1[1] - L * math.sin(ang + 0.45))]
    dr.polygon(pts, fill=color)
    xs = [p[0] for p in pts] + [p0[0], p1[0]]
    ys = [p[1] for p in pts] + [p0[1], p1[1]]
    return [min(xs) - grosor / 2, min(ys) - grosor / 2, max(xs) + grosor / 2, max(ys) + grosor / 2]


def gen_b5(forzar):
    d = VERDAD / "B5"
    if hecho(d, forzar):
        return
    import math
    from PIL import Image, ImageDraw
    d.mkdir(parents=True, exist_ok=True)
    base = cuadros_base()
    rnd = random.Random(SEMILLA + 5)
    colores = [(235, 40, 40), (255, 214, 0), (255, 255, 255), (40, 200, 70)]
    filas = []
    for k in range(24):
        forma = "flecha" if k % 2 == 0 else "circulo"
        im = Image.open(base[(k // 2) % len(base)]).convert("RGB")
        dr = ImageDraw.Draw(im)
        col, gr = colores[k % 4], rnd.choice([7, 9])
        if forma == "flecha":
            ang = rnd.uniform(0, 2 * math.pi)
            L = rnd.uniform(150, 230)
            cx, cy = rnd.uniform(0.3, 0.7) * W, rnd.uniform(0.3, 0.7) * H
            p0 = (cx - L / 2 * math.cos(ang), cy - L / 2 * math.sin(ang))
            p1 = (cx + L / 2 * math.cos(ang), cy + L / 2 * math.sin(ang))
            caja = _flecha(dr, p0, p1, col, gr)
        else:
            rx, ry = rnd.uniform(60, 120), rnd.uniform(60, 130)
            cx, cy = rnd.uniform(0.3, 0.7) * W, rnd.uniform(0.3, 0.7) * H
            caja = [cx - rx, cy - ry, cx + rx, cy + ry]
            dr.ellipse(caja, outline=col, width=gr)
        caja = [max(0, caja[0]) / W, max(0, caja[1]) / H, min(W, caja[2]) / W, min(H, caja[3]) / H]
        dst = d / f"{forma}_{k:02d}.jpg"
        im.save(dst, quality=95)
        filas.append({"id": f"B5-{forma}-{k:02d}", "imagen": str(dst), "forma": forma, "caja": caja})
    for k in range(8):
        dst = d / f"ninguna_{k:02d}.jpg"
        Image.open(base[k % len(base)]).convert("RGB").save(dst, quality=95)
        filas.append({"id": f"B5-ninguna-{k:02d}", "imagen": str(dst), "forma": "ninguna", "caja": None})
    escribir(d, filas, {"clases": ["flecha", "circulo", "ninguna"], "nota": "caja exacta en fracciones del cuadro (x0,y0,x1,y1)"})


# ---------------------------------------------------------------------------------------------------------------------------
def producto_rgba():
    """Recorte del producto (AVATARS/productoMentra.png trae alfa 255 en todo): alfa = distancia al color de fondo liso (borde), limpiado."""
    import cv2
    import numpy as np
    from PIL import Image
    src = Path(r"C:/Users/user/Downloads/AVATARS/productoMentra.png")
    im = np.asarray(Image.open(src).convert("RGB"), dtype=np.float32)
    borde = np.concatenate([im[0], im[-1], im[:, 0], im[:, -1]])
    bg = np.median(borde, axis=0)
    dist = np.sqrt(((im - bg) ** 2).sum(-1))
    m = (dist > 28).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n > 1:
        m = (lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8)
    cnt, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    m = np.zeros_like(m)
    cv2.drawContours(m, cnt, -1, 1, cv2.FILLED)          # rellena huecos internos (etiqueta clara sobre fondo claro)
    alfa = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0)
    out = np.dstack([im.astype(np.uint8), (alfa * 255).astype(np.uint8)])
    return Image.fromarray(out, "RGBA"), float(m.mean())


def gen_b6(forzar):
    d = VERDAD / "B6"
    if hecho(d, forzar):
        return
    import numpy as np
    from PIL import Image
    d.mkdir(parents=True, exist_ok=True)
    prod, frac = producto_rgba()
    if not (0.15 < frac < 0.95):
        raise SystemExit(f"B6: el alfa del producto ocupa {frac:.0%} del PNG (esperado 15-95 %): fondo no liso, no se genera")
    base = cuadros_base()
    rnd = random.Random(SEMILLA + 6)
    filas = []
    for k in range(12):
        bg = Image.open(base[k % len(base)]).convert("RGBA")
        alto = round(H * rnd.uniform(0.28, 0.42))
        p = prod.resize((max(1, round(prod.width * alto / prod.height)), alto), Image.LANCZOS).rotate(rnd.uniform(-10, 10), expand=True, resample=Image.BICUBIC)
        x = round(rnd.uniform(0.15, 0.85) * W - p.width / 2)
        y = round(rnd.uniform(0.45, 0.85) * H - p.height / 2)
        x, y = max(0, min(W - p.width, x)), max(0, min(H - p.height, y))
        capa = Image.new("RGBA", bg.size, (0, 0, 0, 0))
        capa.paste(p, (x, y))
        out = Image.alpha_composite(bg, capa).convert("RGB")
        masc = (np.asarray(capa.split()[3]) >= 128).astype(np.uint8) * 255
        ys, xs = np.nonzero(masc)
        dst, mdst = d / f"comp_{k:02d}.jpg", d / f"mask_{k:02d}.png"
        out.save(dst, quality=95)
        Image.fromarray(masc, "L").save(mdst)
        filas.append({"id": f"B6-{k:02d}", "imagen": str(dst), "mascara": str(mdst), "caja": [xs.min() / W, ys.min() / H, (xs.max() + 1) / W, (ys.max() + 1) / H],
                      "area_px": int((masc > 0).sum())})
    escribir(d, filas, {"nota": "máscara exacta = alfa >= 128 del PNG pegado; caja = bbox de la máscara (fracciones)", "fraccion_alfa_png": frac})


# ---------------------------------------------------------------------------------------------------------------------------
def gen_b7(forzar):
    d = VERDAD / "B7"
    if hecho(d, forzar):
        return
    d.mkdir(parents=True, exist_ok=True)
    filas = []
    for ad in ("ad1", "ad2"):
        jp = TANDA_B7 / ad / "edit" / "job.json"
        if not jp.exists():
            continue
        for k, t in enumerate(json.loads(jp.read_text(encoding="utf8")).get("takes") or []):
            mp4 = TANDA_B7 / ad / (t["m"] + ".mp4")
            g = (t.get("g") or "").strip()
            if not mp4.exists() or not g or "_" * 3 in g:
                continue
            wav = d / f"{ad}_{k:02d}.wav"
            sh(["ffmpeg", "-v", "error", "-y", "-i", str(mp4), "-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", str(wav)])
            filas.append({"id": f"B7-{ad}-{k:02d}", "wav": str(wav), "texto": g, "seccion": t.get("seccion"), "clip": mp4.name})
    if not filas:
        raise SystemExit(f"B7: no hay clips en {TANDA_B7} (job.json takes[].g)")
    escribir(d, filas, {"nota": "texto = audioline del guión (job.json takes[].g) de clips generados; WER contra eso (el drift del generador es igual para todos)"})


GEN = {"B1": gen_b1, "B2": gen_b2, "B4": gen_b4, "B5": gen_b5, "B6": gen_b6, "B7": gen_b7}


def main(argv):
    forzar = "--forzar" in argv
    quiero = [a for a in argv if a in GEN] or list(GEN)
    for q in quiero:
        GEN[q](forzar)
        print(q, "ok", len(leer(q)), "filas", flush=True)
    (VERDAD / "README.md").write_text(__doc__.replace("\n    ", "\n"), encoding="utf8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
