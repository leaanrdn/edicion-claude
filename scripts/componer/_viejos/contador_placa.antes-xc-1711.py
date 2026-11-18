#!/usr/bin/env python
"""contador_placa.py — FONDO CONTADOR de $ (video mudo, pantalla completa 1080×1920): una cifra «$ N» que SUBE rápido (sin
precio real) y en `--pregunta` se reemplaza SECO por «$ ¿?» DORADO. Nació para H67-R1 ad4 (27-10): fondo del PIP croma
centro (~0,88) — «¿Cuánto pagarías por volver a escuchar el silencio…» —, el contador ARRIBA, en el aire sobre la cabeza
(`--y`). Determinista (PIL + numpy, sin Remotion, ~3 s por mp4). La placa `contador` de `remotion/src/Placas.tsx` es una
TARJETA blanca con cifra cromada (no un fondo oscuro de pantalla completa): de ella se copia la cuenta con ease.

  python scripts/componer/contador_placa.py --out <pieza>/broll/h67-ad4-contador.mp4 --tramos "0@1.38,1.38@3.06" \
      --pregunta 2.30 [--hasta-cifra 999999] [--curva 1.2] [--escalas 1,1.15] [--y 280] [--ancho 0.75] \
      [--fuente fonts/Anton/Anton-Regular.ttf] [--color FFFFFF --color-pregunta C8941E --fondo 1A1A1A] [--cola 0.25] \
      [--transcript <pieza>/edit/transcripts/01.json] [--nota "…"] [--tira Downloads/MUESTRA-x.png --tira-t …] [--cuadros dir]

⛔ TOPE (Leandro 27-10): el contador NO está exento (la única exención es la pizarra en split): cada TRAMO sale en SU mp4
(`<out>-k1.mp4`, `-k2`…) de ≤ 2,2 s (`tope_broll.TOPE_BROLL_S`); un tramo más largo corta con error. Para que el 2.º no
sea el mismo clip partido, cada tramo tiene su ESCALA (`--escalas`, default 1 y 1,15 = punch-in SECO en el corte) y la
cuenta acelera. Con `--out …-contador.mp4` los nombres terminan en `-contador-kN` (`broll_reuso_founder`: placa generada).

--tramos     t0@t1 (lista con coma; segundos de la PIEZA, el editor los re-mide). La cifra es la MISMA curva en todos
             (continua en el corte): v(t) = 10^(log10(hasta+1)·(t/pregunta)^curva) − 1, formato es-AR («$ 12.345»).
--pregunta   segundo de pieza en que la cifra se reemplaza SECO por «$ ¿?» en `--color-pregunta` (default dorado C8941E).
--escalas    escala de la letra por tramo (1 = la que entra al `--ancho`). El tamaño se calcula para que el texto MÁS ancho
             («$ <hasta>» o «$ ¿?») a la escala mayor ocupe ≤ `--ancho` (0,75 del cuadro, la regla del cartel).
--y          centro vertical (px del cuadro) del alto de las cifras. Default 280 (aire sobre la cabeza del pip ~0,88).
--fuente     default Anton (condensada; cifras en celdas iguales = el número no baila). Contraste WCAG de los 2 colores contra
             `--fondo` ≥ 4,5 o corta (el gate `cartel_contraste` no es declarable).
--cola       segundos de MÁS al final de cada mp4 (la cifra sigue / «$ ¿?» queda); nunca pasa el tope. Default 0,25.
Sidecar `<mp4>.json`: «origen: contador_placa», tramo, pregunta, cifras al entrar/salir, escala, caja del texto, contraste,
palabras, bytes/sha1. No exime de nada.
"""
import argparse
import hashlib
import json
import math
import subprocess
import sys
import time
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "comun"))
import tope_broll as TB  # noqa: E402

ORIGEN = "contador_placa"
PREG = "$ " + chr(0xBF) + "?"          # «$ ¿?»
DIG = "0123456789"


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def lum(rgb):
    c = [x / 255 for x in rgb]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contraste(a, b):
    la, lb = sorted((lum(hexrgb(a)), lum(hexrgb(b))), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def sha1(p):
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def leer_words(transcript):
    if not transcript:
        return []
    d = json.loads(Path(transcript).read_text(encoding="utf-8"))
    return d.get("words") or [w for s in d.get("segments", []) for w in s.get("words", [])]


def palabras(words, t0, t1):
    return " ".join(str(w.get("word", w.get("text", ""))).strip() for w in words
                    if t0 - 1e-6 <= (float(w["start"]) + float(w["end"])) / 2 < t1 - 1e-6)


def nombre_salida(out, i):
    out = Path(out)
    return out.with_name(f"{out.stem}-k{i}{out.suffix or '.mp4'}")


def cifra(t, pregunta, hasta, curva):
    if t >= pregunta - 1e-9:
        return None
    u = max(0.0, t / pregunta)
    return int(math.floor(10 ** (math.log10(hasta + 1) * u ** curva))) - 1


def texto(v):
    return PREG if v is None else "$ " + f"{max(0, v):,}".replace(",", ".")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", required=True, help="base: <pieza>/broll/<x>-contador.mp4 → <x>-contador-k1.mp4, -k2…")
    ap.add_argument("--tramos", required=True)
    ap.add_argument("--pregunta", type=float, required=True)
    ap.add_argument("--hasta-cifra", type=int, default=999999)
    ap.add_argument("--curva", type=float, default=1.2)
    ap.add_argument("--escalas", default="1,1.15")
    ap.add_argument("--y", type=float, default=280)
    ap.add_argument("--ancho", type=float, default=0.75)
    ap.add_argument("--fuente", default=str(REPO / "fonts" / "Anton" / "Anton-Regular.ttf"))
    ap.add_argument("--color", default="FFFFFF")
    ap.add_argument("--color-pregunta", default="C8941E")
    ap.add_argument("--fondo", default="1A1A1A")
    ap.add_argument("--cola", type=float, default=0.25)
    ap.add_argument("--transcript")
    ap.add_argument("--nota", default="")
    ap.add_argument("--tira")
    ap.add_argument("--tira-t")
    ap.add_argument("--cuadros")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        pass

    tramos = []
    for it in filter(None, (x.strip() for x in a.tramos.split(","))):
        t0, t1 = (float(x) for x in it.split("@"))
        if t1 <= t0:
            sys.exit(f"!! tramo {it}: t1 <= t0")
        if t1 - t0 > TB.TOPE_BROLL_S + TB.TOLERANCIA_S:
            sys.exit(f"!! tramo {it} dura {t1 - t0:.2f} s > tope {TB.TOPE_BROLL_S} s: el contador NO está exento → partirlo")
        tramos.append((t0, t1))
    for (_, b), (c, _) in zip(tramos, tramos[1:]):
        if c < b - 1e-6:
            sys.exit(f"!! los tramos se pisan ({b} > {c})")
    esc = [float(x) for x in a.escalas.split(",")]
    esc = (esc + [esc[-1]] * len(tramos))[:len(tramos)]
    cons = {c: round(contraste(c, a.fondo), 2) for c in (a.color, a.color_pregunta)}
    malos = {c: r for c, r in cons.items() if r < 4.5}
    if malos:
        sys.exit(f"!! contraste WCAG < 4,5 contra #{a.fondo}: {malos} (cartel_contraste no es declarable)")

    # tamaño: el texto más ancho a la escala mayor ocupa ≤ --ancho del cuadro (cifras en celdas iguales)
    def avances(ft):
        celda = max(ft.getlength(d) for d in DIG)
        return celda, {c: (celda if c in DIG else ft.getlength(c)) for c in set("$ ." + PREG)}

    def ancho(s, ft):
        celda, av = avances(ft)
        return sum(celda if c in DIG else av.get(c, ft.getlength(c)) for c in s)

    f100 = ImageFont.truetype(a.fuente, 100)
    mas_ancho = max(ancho(texto(a.hasta_cifra), f100), ancho(PREG, f100))
    fs = int(a.ancho * W * 100 / (mas_ancho * max(esc)))
    fuentes = {e: ImageFont.truetype(a.fuente, max(8, int(round(fs * e)))) for e in set(esc)}
    bg = np.array(hexrgb(a.fondo), np.float32)
    words = leer_words(a.transcript)

    def capa(s, ft, col):
        """(alfa, color, caja) del texto s centrado en x = W/2 con el alto de las cifras centrado en --y."""
        celda, av = avances(ft)
        b0 = ft.getbbox("0", anchor="ls")                    # alto de cifra: top (neg) → 0
        base = a.y - (b0[1] + b0[3]) / 2
        wtot = sum(celda if c in DIG else av.get(c, ft.getlength(c)) for c in s)
        im = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(im)
        x = W / 2 - wtot / 2
        for c in s:
            adv = celda if c in DIG else av.get(c, ft.getlength(c))
            gx = x + (adv - ft.getlength(c)) / 2 if c in DIG else x
            d.text((gx, base), c, font=ft, fill=255, anchor="ls")
            x += adv
        al = np.asarray(im, np.float32) / 255.0
        ys, xs = np.nonzero(al > 0.5)
        caja = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(xs) else None
        return al, np.array(hexrgb(col), np.float32), caja

    def cuadro(k, f):
        t0, _ = tramos[k]
        t = t0 + f / FPS
        v = cifra(t, a.pregunta, a.hasta_cifra, a.curva)
        al, col, caja = capa(texto(v), fuentes[esc[k]], a.color if v is not None else a.color_pregunta)
        out = bg * (1 - al[..., None]) + col * al[..., None]
        return out.clip(0, 255).astype(np.uint8), texto(v), caja

    filas, info = [], []
    for k, (t0, t1) in enumerate(tramos):
        outp = nombre_salida(a.out, k + 1)
        outp.parent.mkdir(parents=True, exist_ok=True)
        plano_s = t1 - t0
        nf = int(round(min(plano_s + max(0.0, a.cola), TB.TOPE_BROLL_S) * FPS))
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                               "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "16",
                               "-pix_fmt", "yuv420p", "-r", str(FPS), str(outp)], stdin=subprocess.PIPE,
                              creationflags=NO_WINDOW)
        cajas, primero, ultimo_plano, pregunta_en = [], None, None, None
        Path(str(outp) + ".json").unlink(missing_ok=True)      # el sidecar viejo nunca describe un mp4 nuevo
        try:
            for f in range(nf):
                im, s, caja = cuadro(k, f)
                ff.stdin.write(im.tobytes())
                if caja:
                    cajas.append(caja)
                primero = primero or s
                if f / FPS < plano_s - 1e-6:
                    ultimo_plano = s
                if s == PREG and pregunta_en is None:
                    pregunta_en = round(f / FPS, 3)
        except BaseException:   # 27-10: disco lleno → MemoryError dejaría un mp4 a medias sin sidecar → se borra
            ff.kill()
            ff.wait()
            outp.unlink(missing_ok=True)
            raise
        ff.stdin.close()
        if ff.wait():
            outp.unlink(missing_ok=True)
            sys.exit(f"!! ffmpeg salió con error en {outp}")
        cj = [min(c[0] for c in cajas), min(c[1] for c in cajas), max(c[2] for c in cajas), max(c[3] for c in cajas)]
        pal = palabras(words, t0, t1) if words else ""
        side = {"origen": ORIGEN, "pieza_t0": round(t0, 3), "pieza_t1": round(t1, 3), "plano_s": round(plano_s, 3),
                "dur_mp4": round(nf / FPS, 3), "cuadros": nf, "cola_s": round(nf / FPS - plano_s, 3),
                "pregunta_pieza": a.pregunta, "pregunta_en_mp4": pregunta_en, "cifra_entra": primero,
                "cifra_fin_plano": ultimo_plano, "escala": esc[k], "fs_px": int(round(fs * esc[k])),
                "fuente": Path(a.fuente).name, "y_centro": a.y, "caja_texto": cj,
                "ancho_texto_pct": round(100 * (cj[2] - cj[0] + 1) / W, 1),
                "color": "#" + a.color.lstrip("#").upper(), "color_pregunta": "#" + a.color_pregunta.lstrip("#").upper(),
                "fondo": "#" + a.fondo.lstrip("#").upper(), "contraste_wcag": {"#" + c.upper(): r for c, r in cons.items()},
                "palabras": pal, "transcript": str(a.transcript or ""), "nota": a.nota, "w": W, "h": H, "fps": FPS,
                "tope": f"SIN exención: cuenta como b-roll / fondo de croma, cada mp4 ≤ {TB.TOPE_BROLL_S} s (Leandro 27-10)",
                "bytes": outp.stat().st_size, "sha1": sha1(outp), "fecha": time.strftime("%Y-%m-%d %H:%M:%S")}
        Path(str(outp) + ".json").write_text(json.dumps(side, ensure_ascii=False, indent=1), encoding="utf-8")
        info.append((outp, nf))
        filas.append(f"   k{k + 1} {outp.name} · pieza {t0:.2f}→{t1:.2f} (plano {plano_s:.2f} s) · mp4 {nf / FPS:.2f} s · "
                     f"escala {esc[k]:g} ({int(round(fs * esc[k]))} px) · «{primero}» → «{ultimo_plano}»"
                     + (f" · «$ ¿?» desde {pregunta_en:.2f} s del mp4" if pregunta_en is not None else "")
                     + f" · caja x {cj[0]}-{cj[2]} y {cj[1]}-{cj[3]} ({side['ancho_texto_pct']} % del ancho)"
                     + (f" · «{pal}»" if pal else ""))
    print(f"OK {len(tramos)} placas contador {W}x{H} {FPS} fps · fondo #{a.fondo} · {Path(a.fuente).name} · "
          f"contraste WCAG {', '.join(f'#{c} {r}' for c, r in cons.items())} (≥ 4,5)")
    print("\n".join(filas))
    print(f"   tope: cada mp4 ≤ {TB.TOPE_BROLL_S} s (el contador NO está exento) · sidecar <mp4>.json «origen: {ORIGEN}»")

    if a.tira or a.cuadros:
        ts = [float(x) for x in a.tira_t.split(",")] if a.tira_t else \
            sorted({round((t0 + t1) / 2, 2) for t0, t1 in tramos} | {round(a.pregunta + 0.1, 2)})
        tiles = []
        for t in ts:
            k = next((i for i, (t0, t1) in enumerate(tramos) if t0 - 1e-6 <= t < t1 - 1e-6), len(tramos) - 1)
            f = min(info[k][1] - 1, max(0, int(round((t - tramos[k][0]) * FPS))))
            im, s, _ = cuadro(k, f)
            im = im[:960]
            if a.cuadros:
                Path(a.cuadros).mkdir(parents=True, exist_ok=True)
                cv2.imwrite(str(Path(a.cuadros) / f"contador_t{t:05.2f}.png"), cv2.cvtColor(im, cv2.COLOR_RGB2BGR))
            sm = cv2.resize(im, (360, int(360 * im.shape[0] / W)), interpolation=cv2.INTER_AREA)
            lab = np.full((44, 360, 3), 30, np.uint8)
            cv2.putText(lab, f"k{k + 1} t={t:.2f}s c{f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (255, 255, 255), 2,
                        cv2.LINE_AA)
            tiles.append(np.vstack([lab, sm, np.full((6, 360, 3), 255, np.uint8)]))
        if a.tira:
            sep = np.full((tiles[0].shape[0], 6, 3), 255, np.uint8)
            fila = np.hstack([x for tl in tiles for x in (tl, sep)][:-1])
            Path(a.tira).parent.mkdir(parents=True, exist_ok=True)
            cv2.imwrite(str(a.tira), cv2.cvtColor(fila, cv2.COLOR_RGB2BGR))
            print(f"   tira -> {a.tira} ({len(ts)} cuadros: {', '.join(f'{t:.2f}' for t in ts)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
