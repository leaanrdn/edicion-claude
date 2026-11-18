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

── CONTADOR GENÉRICO (XCEPTION 17-11, paquete P8: técnicas E03 «contador que sube con insignia» y A08 «contador con anillo»
   de `_recursos-xception/CATALOGO-Y-PLAN.md`; fichas 41 R2 · 17 R2/R6). Forma copiada del conteo `$ N` de este mismo
   archivo (misma cifra en celdas, mismos tramos/tope/escalas/sidecar) y de `calendario_placa.py` (salida .mov ProRes 4444
   con alfa = su `abrir_ffmpeg`/`probe`/`reetiquetar`, importados, no copiados). SIN estos flags la salida es BYTE-IGUAL a la
   de antes (test `scripts/verificar/test_contador_generico.py`, golden contra `_viejos/contador_placa.antes-xc-1711.py`).
   ⛔ SÓLO cifras reales de marca (`/marcas`): la herramienta no inventa ni redondea, muestra lo que se le pasa.

  python scripts/componer/contador_placa.py --out <pieza>/broll/<x>-contador.mp4 --tramos "0@2.0" \
      --valores 7,14,30,60,90 [--cadencia 0.4] [--prefijo "$ "] [--sufijo " DÍAS"] \
      [--insignia "PACK 3x2" [--insignia-pop ultimo|cada] [--color-insignia E02842]] [--anillo [2.0] [--color-anillo C8941E]] \
      [--alfa --out <x>-contador.mov] [--x 540]

--valores    secuencia de ENTEROS (sin separador de miles: 1240, no 1.240) que reemplaza la curva `$ N`: el valor i se ve desde
             t0 del 1.er tramo + i·`--cadencia` y salta SECO (sin easing, como la ref: 87→214→431… cada 0,25-0,5 s); el último
             queda. Formato es-AR («2.380»). `--pregunta` pasa a ser opcional (si va, desde ahí «¿?» como siempre).
--cadencia   segundos entre valores (default 0,5 = ficha 41 R2; ficha 17 R6 midió 0,25). Fuera de 0,25-0,5 avisa.
--prefijo / --sufijo   texto pegado a la cifra (default «$ » sin --valores, «» con --valores; sufijo «»).
--insignia   PÍLDORA ROJA con TEXTO (sans Bold blanca, Inter) que entra con el pop `overlay_resorte` de
             `scripts/comun/decisiones/entradas.json` (leído con `scripts/comun/entradas.py`, nunca copiado) 0,07 s DESPUÉS del
             último cambio (`--insignia-pop ultimo`, default) o de CADA cambio (`cada`: se esconde en el cambio y re-entra). Va
             centrada bajo la cifra (con `--anillo`, montada sobre el borde de abajo del anillo). Color medido #FF2D4B (ficha 41)
             da 3,67 con blanco → default el mismo tono ×0,88 = #E02842 (4,61); < 4,5 corta como los otros colores.
--anillo [S] ANILLO de progreso que se dibuja desde las 12 h en sentido horario en S s (default 2,0 = ficha 17 R2), lineal,
             punta redonda con un punto del color de la cifra; pista tenue (22 %) del mismo color. Con --anillo, `--ancho` es el
             DIÁMETRO del anillo (a la escala mayor) y la cifra entra adentro (media diagonal ≤ 0,80 del radio interior).
--alfa       OVERLAY en vez de placa: `<x>-kN.mov` ProRes 4444 yuva444p10le (BT.709) 1080×1920 con fondo TRANSPARENTE y un halo
             suave de `--fondo` detrás de la cifra (legible sobre el a-roll; nunca caja). Se pega con
             `overlay_alfa.py <x>-k1.mov --video <entregable> --out-video <nuevo> --t0 <T0>` (x 0, y 0). El contraste real
             sobre el a-roll lo mide `cartel_contraste` al pegarlo; el tope por tramo SIGUE igual.
--x          centro horizontal (px) de la cifra, el anillo y la insignia (default 540 = centrado).

── CONTADOR v2 (17-11 tarde, Leandro vio la MUESTRA: «que el contador tenga animación en los números 30-60-90») ──
   + regla 17-11 «los recursos de énfasis van con lo que se DICE, no por reloj» (`reglas/TRANSICIONES-RITMO-SONIDO.md`
   § ZOOM = LO QUE SE DICE, mismo criterio). Forma copiada de la v1 de arriba (golden: `--animar-valores seco` es BYTE-IGUAL
   a `_viejos/contador_placa.antes-xc-1711-v2.py`; test `scripts/verificar/test_contador_rodar.py`).
--animar-valores rodar|seco   (default `rodar` con --valores) entre un valor y el siguiente el número CUENTA rodando
             (30→31→…→60) con ease-out (`out_cubic` de entradas.EASES) en `--rodar-s` (default 0,42 s; si el hueco entre
             llegadas es menor, 0,8 del hueco) y TERMINA en la llegada; al llegar asienta con un pop corto = la curva
             «asienta» de entradas.json (1,17 → 1) a 200 ms. `seco` = el salto de la v1.
--entrada-numero TIPO   cómo entra el PRIMER valor: una entrada de texto de entradas.json (blur, blur_lento, sube_borde,
             asienta, desliza_blur) o `ninguna`. Default `asienta` con rodar (la misma familia que el pop de llegada),
             `ninguna` con seco.
--en-palabras "treinta,sesenta,noventa"  + --edit <pieza>/edit   CADA valor llega CUANDO SE DICE: cada ítem (palabra, frase
             o cifra, en orden) se busca en `edit/timeline.json` (después del anterior; + `prefijo_s` como linea_tiempo) y el
             rodar termina en el ATAQUE de esa palabra (el 1.er valor ENTRA en su palabra; antes no hay nada). Sin
             --en-palabras las llegadas salen de --cadencia = SÓLO PARA PRUEBAS (avisa por stderr).
             `_edicion.json[adN]` → "contador": {"valores": [30, 60, 90], "en_palabras": ["treinta", "sesenta", "noventa"],
             "animar": "rodar", "entrada_numero": "asienta", "insignia": "PACK 3x2", "anillo": 2.0, "alfa": true, …}.
"""
import argparse
import hashlib
import json
import math
import re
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
import entradas as EN  # noqa: E402  (P8: el pop de la insignia y el avance del anillo salen de entradas.json)

ORIGEN = "contador_placa"
COLA_S = 0.25          # --cola por defecto: segundos de MÁS al final de cada mp4 (la cifra sigue)


def cuadros_pieza(plano_s, cola=COLA_S):
    """Cuadros del mp4 de un tramo = plano + cola, nunca más que el tope (TB.TOPE_BROLL_S). 17-11 (XC): la MISMA cuenta la usa
    `claves_xc.ventana_contador` para la ventana en que el contador REEMPLAZA al sub (job.ocultar_sub)."""
    return int(round(min(plano_s + max(0.0, cola), TB.TOPE_BROLL_S) * FPS))


PREG = "$ " + chr(0xBF) + "?"          # «$ ¿?»
DIG = "0123456789"
# ── P8 CONTADOR-GENÉRICO (XCEPTION 17-11) ──
INSIGNIA_COLOR = "E02842"     # #FF2D4B medido (ficha 41 R2) ×0,88: blanco encima da WCAG 4,61 (el medido da 3,67 < 4,5)
INSIGNIA_ENTRADA = "overlay_resorte"   # tipo de entradas.json (E01/E03, ficha 41: escala 0,5→1,08→1, giro −15°→0, 9 cuadros)
INSIGNIA_RETARDO_S = 0.07     # catálogo § A E03: la insignia hace pop 0,07 s después del cambio
INSIGNIA_FUENTE = REPO / "fonts" / "Inter" / "static" / "Inter_24pt-Bold.ttf"   # sans Bold tipo SF Pro (ficha 41)
INSIGNIA_CAP = 0.22           # alto de mayúscula de la insignia / alto de la cifra
ANILLO_S = 2.0                # A08, ficha 17 R2: el anillo llega al 100 % en ≈2 s
ANILLO_HUECO = 0.80           # media diagonal del texto ≤ 0,80 del radio interior (recorte 17_2: ≈0,75)
ANILLO_PISTA = 0.22           # opacidad de la pista (el círculo tenue de la ref)
SS = 4                        # supermuestreo de la píldora (se baja con LANCZOS), como calendario_placa.SS
# ── v2 (17-11 tarde): números que ruedan y llegan con la palabra ──
RODAR_S = 0.42                # Leandro: el número cuenta rodando ~0,35-0,5 s y termina en la llegada
RODAR_EASE = "out_cubic"      # ease-out de entradas.EASES (no se copia la curva)
LLEGADA_POP = ("asienta", 200)  # pop corto al llegar: la curva «asienta» de entradas.json (1,17 → 1) estirada a 200 ms
ENTRADA_NUMERO = "asienta"    # default de --entrada-numero con rodar
NADA = object()               # antes de la 1.ª palabra (--en-palabras): todavía no hay número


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


def texto(v, pre="$ ", suf=""):
    return pre + chr(0xBF) + "?" + suf if v is None else pre + f"{max(0, v):,}".replace(",", ".") + suf


def valor_en(t, t_ini, cadencia, valores, pregunta=None):
    """P8 --valores: el valor i se ve desde t_ini + i·cadencia (salto seco, sin easing); el último queda."""
    if pregunta is not None and t >= pregunta - 1e-9:
        return None
    i = int(math.floor((t - t_ini) / cadencia + 1e-6))
    return valores[max(0, min(len(valores) - 1, i))]


def valor_rodando(t, llegadas, valores, rodar, pregunta=None):
    """v2: (valor a mostrar, i del último valor que llegó). Entre llegadas[i] y llegadas[i+1] el número queda en valores[i]
    hasta que faltan `rodar[i+1]` s; ahí CUENTA (ease-out) y llega a valores[i+1] justo en llegadas[i+1] (nunca antes)."""
    if pregunta is not None and t >= pregunta - 1e-9:
        return None, None
    i = max((j for j, x in enumerate(llegadas) if x <= t + 1e-6), default=None)
    if i is None:
        return NADA, None
    v = valores[i]
    if i + 1 < len(llegadas) and rodar[i + 1] > 0 and t >= llegadas[i + 1] - rodar[i + 1] - 1e-9:
        v0, v1 = valores[i], valores[i + 1]
        x = v0 + (v1 - v0) * EN.ease(RODAR_EASE, (t - (llegadas[i + 1] - rodar[i + 1])) / rodar[i + 1])
        if v1 > v0:
            v = min(int(math.floor(x + 1e-9)), v1 - 1)
        elif v1 < v0:
            v = max(int(math.ceil(x - 1e-9)), v1 + 1)
    return v, i


def llegadas_por_palabras(edit, dice):
    """v2 --en-palabras: [(ítem, palabra del timeline, ataque s en tiempo de SALIDA)] buscando cada ítem (1+ tokens) en
    `edit/timeline.json` DESPUÉS del anterior (normalizado con ancla.norm; la palabra empieza con el token: «sesenta,»).
    El corrimiento `prefijo_s` lo pone linea_tiempo._off (la misma lectura que usa el cerebro)."""
    from ancla import norm
    sys.path.insert(0, str(REPO / "scripts" / "cerebro"))
    import linea_tiempo as LT
    tlp = Path(edit) / "timeline.json"
    if not tlp.exists():
        sys.exit(f"!! --en-palabras: no existe {tlp} (--edit = la carpeta edit/ de la pieza)")
    tl = json.loads(tlp.read_text(encoding="utf-8"))
    words, off = tl.get("words") or [], LT._off(tl)
    pw = [norm(w.get("text", "")) for w in words]
    out, desde = [], 0
    for it in dice:
        toks = [norm(x) for x in it.split() if norm(x)]
        hit = next((i for i in range(desde, len(pw) - len(toks) + 1)
                    if toks and all(pw[i + j].startswith(toks[j]) for j in range(len(toks)))), None)
        if hit is None:
            sys.exit(f"!! --en-palabras: «{it}» no se dice en la pieza después de "
                     f"{round(float(words[desde - 1]['e']) + off, 2) if desde else 0} s (timeline.json: "
                     f"{' '.join(w.get('text', '') for w in words)[:160]}…)")
        out.append((it, words[hit]["text"], round(float(words[hit]["s"]) + off, 3)))
        desde = hit + len(toks)
    return out


def sobre(P, A, al, col, reg=None):
    """«over» de una capa (alfa `al` 0-1, color `col`) sobre P (RGB float) y, con --alfa, sobre A (alfa acumulado);
    `reg` = (y0, y1, x0, x1) cuando `al` es un recorte del cuadro."""
    if reg is None:
        P = P * (1 - al[..., None]) + col * al[..., None]
        if A is not None:
            A = A * (1 - al) + al
        return P, A
    y0, y1, x0, x1 = reg
    P[y0:y1, x0:x1] = P[y0:y1, x0:x1] * (1 - al[..., None]) + col * al[..., None]
    if A is not None:
        A[y0:y1, x0:x1] = A[y0:y1, x0:x1] * (1 - al) + al
    return P, A


def recorte(m, cx, cy):
    """máscara m (h, w) centrada en (cx, cy) → (m recortada al cuadro, reg) o (None, None) si cae afuera."""
    h, w = m.shape
    x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    a0, b0 = max(0, -x0), max(0, -y0)
    a1, b1 = min(w, W - x0), min(h, H - y0)
    if a1 <= a0 or b1 <= b0:
        return None, None
    return m[b0:b1, a0:a1], (y0 + b0, y0 + b1, x0 + a0, x0 + a1)


def disco(X, Y, px, py, r):
    return np.clip(r + 0.5 - np.hypot(X - px, Y - py), 0, 1)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", required=True, help="base: <pieza>/broll/<x>-contador.mp4 → <x>-contador-k1.mp4, -k2…")
    ap.add_argument("--tramos", required=True)
    ap.add_argument("--pregunta", type=float, help="obligatorio sin --valores (el contador $ N)")
    ap.add_argument("--hasta-cifra", type=int, default=999999)
    ap.add_argument("--curva", type=float, default=1.2)
    ap.add_argument("--escalas", default="1,1.15")
    ap.add_argument("--y", type=float, default=280)
    ap.add_argument("--ancho", type=float, default=0.75)
    ap.add_argument("--fuente", default=str(REPO / "fonts" / "Anton" / "Anton-Regular.ttf"))
    ap.add_argument("--color", default="FFFFFF")
    ap.add_argument("--color-pregunta", default="C8941E")
    ap.add_argument("--fondo", default="1A1A1A")
    ap.add_argument("--cola", type=float, default=COLA_S)
    ap.add_argument("--transcript")
    ap.add_argument("--nota", default="")
    ap.add_argument("--tira")
    ap.add_argument("--tira-t")
    ap.add_argument("--cuadros")
    # ── P8 CONTADOR-GENÉRICO (sin estos flags: byte-igual) ──
    ap.add_argument("--valores", help="secuencia de enteros reales 87,214,431,… (reemplaza la curva $ N)")
    ap.add_argument("--cadencia", type=float, default=0.5, help="s entre valores (0,25-0,5 medido)")
    ap.add_argument("--prefijo", help="default «$ » sin --valores, «» con --valores")
    ap.add_argument("--sufijo", default="")
    ap.add_argument("--insignia", help="texto de la píldora roja que entra con pop")
    ap.add_argument("--insignia-pop", choices=("ultimo", "cada"), default="ultimo")
    ap.add_argument("--color-insignia", default=INSIGNIA_COLOR)
    ap.add_argument("--color-insignia-texto", default="FFFFFF")
    ap.add_argument("--anillo", type=float, nargs="?", const=ANILLO_S, help=f"anillo de progreso (s hasta 100 %%; {ANILLO_S})")
    ap.add_argument("--color-anillo", default="C8941E")
    ap.add_argument("--alfa", action="store_true", help="overlay .mov ProRes 4444 con fondo transparente")
    ap.add_argument("--x", type=float, help="centro horizontal (default 540)")
    # ── v2: números que RUEDAN y llegan con la PALABRA (con --animar-valores seco y sin los demás: la v1 byte-igual) ──
    ap.add_argument("--animar-valores", choices=("rodar", "seco"), help="default rodar con --valores; seco = el salto de la v1")
    ap.add_argument("--entrada-numero", choices=tuple(EN.tipos("texto")) + ("ninguna",),
                    help=f"entrada del 1.er valor (entradas.json; default {ENTRADA_NUMERO} con rodar, ninguna con seco)")
    ap.add_argument("--en-palabras", help="lo que DICE cada valor, en orden: «treinta,sesenta,noventa» (con --edit)")
    ap.add_argument("--edit", help="carpeta edit/ de la pieza (timeline.json) para --en-palabras")
    ap.add_argument("--rodar-s", type=float, default=RODAR_S, help=f"s que tarda en contar hasta el valor ({RODAR_S})")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        pass
    if a.valores is None and a.pregunta is None:
        ap.error("falta --pregunta (contador «$ N») o --valores (secuencia de cifras reales)")
    valores = None
    if a.valores is not None:
        toks = [x.strip() for x in a.valores.split(",") if x.strip()]
        if not toks or not all(re.fullmatch(r"[0-9]+", x) for x in toks):
            sys.exit(f"!! --valores «{a.valores}»: enteros ≥ 0 separados por coma, SIN separador de miles (1240, no 1.240)")
        valores = [int(x) for x in toks]
        if a.cadencia <= 0:
            sys.exit("!! --cadencia debe ser > 0")
    if valores is None and (a.animar_valores or a.entrada_numero or a.en_palabras):
        sys.exit("!! --animar-valores / --entrada-numero / --en-palabras van con --valores")
    animar = (a.animar_valores or "rodar") if valores is not None else None
    ent_num = a.entrada_numero or (ENTRADA_NUMERO if animar == "rodar" else "ninguna")
    v2 = valores is not None and (animar == "rodar" or ent_num != "ninguna" or bool(a.en_palabras))
    if a.rodar_s <= 0:
        sys.exit("!! --rodar-s debe ser > 0")
    if a.insignia is not None and not a.insignia.strip():
        sys.exit("!! --insignia vacía")
    if a.insignia and valores is None and a.insignia_pop == "cada":
        sys.exit("!! --insignia-pop cada sólo con --valores (la curva $ N cambia en cada cuadro)")
    if a.anillo is not None and a.anillo <= 0:
        sys.exit("!! --anillo S: S > 0")
    if a.alfa and Path(a.out).suffix.lower() != ".mov":
        sys.exit("!! --alfa sale ProRes 4444 con alfa: --out <x>-contador.mov")
    pre = a.prefijo if a.prefijo is not None else ("$ " if valores is None else "")
    suf = a.sufijo
    preg = texto(None, pre, suf)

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
    con_ins = round(contraste(a.color_insignia_texto, a.color_insignia), 2) if a.insignia else None
    if con_ins is not None and con_ins < 4.5:
        sys.exit(f"!! insignia: #{a.color_insignia_texto} sobre #{a.color_insignia} = WCAG {con_ins} < 4,5 "
                 f"(default #{INSIGNIA_COLOR} = {contraste('FFFFFF', INSIGNIA_COLOR):.2f} con blanco)")
    t_ini = tramos[0][0]
    llegadas, dichos, rodar = None, None, None
    if valores is not None:
        if a.en_palabras:                 # v2: cada valor LLEGA cuando se dice (regla 17-11: lo que se dice, no el reloj)
            if not a.edit:
                sys.exit("!! --en-palabras necesita --edit <pieza>/edit (lee timeline.json)")
            dice = [x.strip() for x in a.en_palabras.split(",") if x.strip()]
            if len(dice) != len(valores):
                sys.exit(f"!! --en-palabras: {len(dice)} ítems para {len(valores)} valores (uno por valor, en orden)")
            dichos = llegadas_por_palabras(a.edit, dice)
            llegadas = [x[2] for x in dichos]
            fuera = [f"«{x[0]}» {x[2]:.2f} s" for x in dichos if not tramos[0][0] - 1e-6 <= x[2] < tramos[-1][1] - 1e-6]
            if fuera:
                sys.exit(f"!! --en-palabras: se dice fuera de los tramos {a.tramos}: {', '.join(fuera)}")
        else:
            llegadas = [t_ini + i * a.cadencia for i in range(len(valores))]
            print(f"AVISO contador_placa: valores por --cadencia {a.cadencia:g} s = SÓLO PARA PRUEBAS; en una pieza cada valor "
                  f"va con lo que se DICE (--en-palabras + --edit, regla 17-11)", file=sys.stderr)
        rodar = [0.0] + [min(a.rodar_s, 0.8 * (llegadas[i] - llegadas[i - 1])) if animar == "rodar" else 0.0
                         for i in range(1, len(llegadas))]
    cur_ent = EN.curva(ent_num) if v2 and ent_num != "ninguna" else None
    cur_pop = EN.curva(LLEGADA_POP[0], ms=LLEGADA_POP[1]) if v2 and animar == "rodar" else None

    # tamaño: el texto más ancho a la escala mayor ocupa ≤ --ancho del cuadro (cifras en celdas iguales)
    def avances(ft):
        celda = max(ft.getlength(d) for d in DIG)
        return celda, {c: (celda if c in DIG else ft.getlength(c)) for c in set("$ ." + PREG)}

    def ancho(s, ft):
        celda, av = avances(ft)
        return sum(celda if c in DIG else av.get(c, ft.getlength(c)) for c in s)

    f100 = ImageFont.truetype(a.fuente, 100)
    if valores is None:
        mas_ancho = max(ancho(texto(a.hasta_cifra, pre, suf), f100), ancho(preg, f100))
    else:
        mas_ancho = max(ancho(s, f100) for s in [texto(v, pre, suf) for v in valores]
                        + ([preg] if a.pregunta is not None else []))
    fs = int(a.ancho * W * 100 / (mas_ancho * max(esc)))
    cx = W / 2 if a.x is None else a.x
    r_pedido = None
    if a.anillo:
        # --ancho = DIÁMETRO del anillo a la escala mayor; la cifra adentro (media diagonal ≤ ANILLO_HUECO del radio interior)
        b100 = f100.getbbox("0", anchor="ls")
        r_pedido = a.ancho * W / 2 / max(esc)                # radio (centro del trazo) a escala 1
        lugar = min(cx, W - cx, a.y, H - a.y) / max(esc)     # el anillo ENTERO adentro del cuadro (si no, arranca cortado)
        r1 = min(r_pedido, (lugar - 6) / 1.0225)              # borde exterior = r + g/2 = 1,0225·r
        if r1 < 60:
            sys.exit(f"!! --anillo: con --x {cx:g} --y {a.y:g} el anillo no entra en el cuadro (radio {r1:.0f} px) — "
                     f"alejá el centro del borde")
        g1 = max(6.0, 0.045 * r1)                            # grosor del trazo a escala 1
        fs = int(ANILLO_HUECO * (r1 - g1) * 100 / math.hypot(mas_ancho / 2, (b100[3] - b100[1]) / 2))
    fs_pedido = fs
    if v2:   # v2: el pop/entrada agranda la cifra (asienta 1,17): a esa escala tiene que seguir ENTERA en el cuadro
        s_max = max([1.0] + [max([float(c["escala0"])] + [float(x[1]) for x in (c.get("escala_claves") or [])])
                             for c in (cur_ent, cur_pop) if c is not None])
        b0_ = f100.getbbox("0", anchor="ls")
        alto100, me = (b0_[3] - b0_[1]) / 100 * max(esc) * s_max, mas_ancho / 100 * max(esc) * s_max
        fs = int(min(fs, (min(a.y, H - a.y) - 4) * 2 / alto100, (min(cx, W - cx) - 4) * 2 / me))
    fuentes = {e: ImageFont.truetype(a.fuente, max(8, int(round(fs * e)))) for e in set(esc)}
    bg = np.array(hexrgb(a.fondo), np.float32)
    words = leer_words(a.transcript)
    capas_extra = bool(a.anillo or a.insignia or a.alfa)

    def capa(s, ft, col):
        """(alfa, color, caja) del texto s centrado en x = --x (W/2) con el alto de las cifras centrado en --y."""
        celda, av = avances(ft)
        b0 = ft.getbbox("0", anchor="ls")                    # alto de cifra: top (neg) → 0
        base = a.y - (b0[1] + b0[3]) / 2
        wtot = sum(celda if c in DIG else av.get(c, ft.getlength(c)) for c in s)
        im = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(im)
        x = cx - wtot / 2
        for c in s:
            adv = celda if c in DIG else av.get(c, ft.getlength(c))
            gx = x + (adv - ft.getlength(c)) / 2 if c in DIG else x
            d.text((gx, base), c, font=ft, fill=255, anchor="ls")
            x += adv
        al = np.asarray(im, np.float32) / 255.0
        ys, xs = np.nonzero(al > 0.5)
        caja = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(xs) else None
        return al, np.array(hexrgb(col), np.float32), caja

    def alto_cifra(ft):
        b0 = ft.getbbox("0", anchor="ls")
        return b0[3] - b0[1]

    # ── P8: geometría por tramo (la escala del tramo agranda TODO: cifra, anillo e insignia = punch-in seco) ──
    anillos = {}
    if a.anillo:
        for e in set(esc):
            r, g = r1 * e, g1 * e
            y0, y1 = max(0, int(a.y - r - g - 3)), min(H, int(math.ceil(a.y + r + g + 3)))
            x0, x1 = max(0, int(cx - r - g - 3)), min(W, int(math.ceil(cx + r + g + 3)))
            Y, X = np.mgrid[y0:y1, x0:x1].astype(np.float32)
            dist = np.hypot(X - cx, Y - a.y)
            anillos[e] = {"r": r, "g": g, "reg": (y0, y1, x0, x1), "X": X, "Y": Y,
                          "banda": np.clip(g / 2 + 0.5 - np.abs(dist - r), 0, 1).astype(np.float32),
                          "ang": np.mod(np.arctan2(X - cx, -(Y - a.y)), 2 * math.pi)}   # 0 = 12 h, horario (y hacia abajo)
    insignias, ins_curva, ins_cambios = {}, None, []
    if a.insignia:
        ins_curva = EN.curva(INSIGNIA_ENTRADA)
        fi100 = ImageFont.truetype(str(INSIGNIA_FUENTE), 100)
        hb = fi100.getbbox("H", anchor="ls")
        for e in set(esc):
            dh = alto_cifra(fuentes[e])
            cap = max(22.0, INSIGNIA_CAP * dh)
            fi = cap * 100 / (hb[3] - hb[1])
            tw = ImageFont.truetype(str(INSIGNIA_FUENTE), max(8, int(round(fi)))).getlength(a.insignia)
            ph, padx = 1.9 * cap, 0.85 * cap
            red = min(1.0, 0.92 * W / (tw + 2 * padx))          # nunca más ancha que el 92 % del cuadro
            cap, fi, tw, ph, padx = cap * red, fi * red, tw * red, ph * red, padx * red
            pw = tw + 2 * padx
            P_, T_ = (Image.new("L", (int(math.ceil(pw)) * SS, int(math.ceil(ph)) * SS), 0) for _ in range(2))
            ImageDraw.Draw(P_).rounded_rectangle([0, 0, P_.width - 1, P_.height - 1], radius=P_.height // 2, fill=255)
            ImageDraw.Draw(T_).text((P_.width / 2, P_.height / 2 + cap * SS / 2), a.insignia, fill=255, anchor="ms",
                                    font=ImageFont.truetype(str(INSIGNIA_FUENTE), max(8, int(round(fi * SS)))))
            tam = (int(math.ceil(pw)), int(math.ceil(ph)))
            py = (a.y + anillos[e]["r"]) if a.anillo else (a.y + dh / 2 + 0.30 * dh + ph / 2)
            insignias[e] = {"pill": P_.resize(tam, Image.LANCZOS), "txt": T_.resize(tam, Image.LANCZOS), "cy": py,
                            "cap_px": round(cap, 1), "caja": [int(round(cx - tam[0] / 2)), int(round(py - tam[1] / 2)),
                                                              int(round(cx + tam[0] / 2)), int(round(py + tam[1] / 2))]}
        if valores is None:
            ins_cambios = [a.pregunta]
        elif a.insignia_pop == "cada":
            ins_cambios = list(llegadas)          # v2: = la llegada de cada valor (con --cadencia, t_ini + i·cadencia)
        else:
            ins_cambios = [llegadas[-1]]
    col_ins, col_ins_txt = (np.array(hexrgb(c), np.float32) for c in (a.color_insignia, a.color_insignia_texto))
    col_ani, col_cifra = (np.array(hexrgb(c), np.float32) for c in (a.color_anillo, a.color))

    t_anillo = llegadas[0] if valores is not None else t_ini   # v2: con --en-palabras arranca con el 1.er valor dicho

    def capas_anillo(P, A, e, t):
        an = anillos[e]
        u = max(0.0, min(1.0, (t - t_anillo) / a.anillo))
        fi_ = 2 * math.pi * EN.ease("lineal", u)
        X, Y, r, g = an["X"], an["Y"], an["r"], an["g"]
        px, py = cx + r * math.sin(fi_), a.y - r * math.cos(fi_)
        arco = np.maximum(an["banda"] * (an["ang"] <= fi_), np.maximum(disco(X, Y, cx, a.y - r, g / 2), disco(X, Y, px, py, g / 2)))
        P, A = sobre(P, A, an["banda"] * ANILLO_PISTA, col_ani, an["reg"])
        P, A = sobre(P, A, arco, col_ani, an["reg"])
        if u >= 1:                                           # completo: el punto guía se va (no queda clavado a las 12 h)
            return P, A
        return sobre(P, A, disco(X, Y, px, py, 0.85 * g), col_cifra, an["reg"])

    def estado_insignia(t):
        """estado de entradas.json de la insignia a t de pieza (None = no está): el último cambio ≤ t manda; hasta
        cambio + 0,07 s no se ve, después entra con la curva."""
        previos = [c for c in ins_cambios if c <= t + 1e-9]
        if not previos or t < previos[-1] + INSIGNIA_RETARDO_S - 1e-9:
            return None
        return EN.estado(ins_curva, (t - previos[-1] - INSIGNIA_RETARDO_S) * 1000.0)

    def capas_insignia(P, A, e, t):
        st = estado_insignia(t)
        if st is None or st["alfa"] <= 0:
            return P, A
        it = insignias[e]
        for clave, col in (("pill", col_ins), ("txt", col_ins_txt)):
            m = it[clave]
            if abs(st["escala"] - 1) > 1e-6:
                m = m.resize((max(1, int(round(m.width * st["escala"]))), max(1, int(round(m.height * st["escala"])))),
                             Image.BICUBIC)
            if abs(st["giro"]) > 1e-6:
                m = m.rotate(-st["giro"], resample=Image.BICUBIC, expand=True)    # giro − = antihorario (entradas.json)
            mm, reg = recorte(np.asarray(m, np.float32) / 255.0 * st["alfa"], cx + st["dx"], it["cy"] + st["dy"])
            if mm is not None:
                P, A = sobre(P, A, mm, col, reg)
        return P, A

    def mover(al, st, cur):
        """v2: la cifra con el estado de entradas.json (escala y giro desde su centro, dy/dx, `desde_borde`, blur del glifo,
        alfa) — la misma lectura que presets_texto hace de la curva; los números salen del json."""
        quieto = (abs(st["escala"] - 1) < 1e-4 and abs(st["giro"]) < 1e-4 and st["blur_px"] < 0.05 and st["alfa"] > 0.9999
                  and not st["dy"] and not st["dx"] and (not cur.get("desde_borde") or st["avance"] >= 1 - 1e-9))
        if quieto:
            return al
        dy, dx = st["dy"], st["dx"]
        if cur.get("desde_borde") and st["avance"] < 1:     # arranca ENTERA fuera del cuadro (como presets_texto)
            ys = np.nonzero(al.max(1) > 0.02)[0]
            if len(ys):
                dy += ((H - ys.min()) if cur["desde_borde"] == "abajo" else -(ys.max() + 1)) * (1 - st["avance"])
        M = cv2.getRotationMatrix2D((float(cx), float(a.y)), -st["giro"], st["escala"])   # giro − = antihorario
        M[0, 2] += dx
        M[1, 2] += dy
        al = cv2.warpAffine(al, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
        if st["blur_px"] > 0.05:
            al = cv2.GaussianBlur(al, (0, 0), st["blur_px"])
        return al * st["alfa"] if st["alfa"] < 1 else al

    def cuadro(k, f):
        t0, _ = tramos[k]
        t = t0 + f / FPS
        st = cur = None
        if valores is None:
            v = cifra(t, a.pregunta, a.hasta_cifra, a.curva)
        elif not v2:
            v = valor_en(t, t_ini, a.cadencia, valores, a.pregunta)
        else:                                                # v2: rueda hacia la próxima llegada; entra / asienta con entradas.json
            v, i = valor_rodando(t, llegadas, valores, rodar, a.pregunta)
            if i == 0 and cur_ent is not None:
                st, cur = EN.estado(cur_ent, (t - llegadas[0]) * 1000.0), cur_ent
            elif i and cur_pop is not None:
                st, cur = EN.estado(cur_pop, (t - llegadas[i]) * 1000.0), cur_pop
        if v is NADA:                                        # v2: antes de la 1.ª palabra no hay número (ni anillo)
            s, al, col, caja = "", None, None, None
        else:
            s = texto(v, pre, suf)
            al, col, caja = capa(s, fuentes[esc[k]], a.color if v is not None else a.color_pregunta)
            if st is not None:
                al2 = mover(al, st, cur)
                if al2 is not al:
                    al = al2
                    ys, xs = np.nonzero(al > 0.5)
                    caja = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(xs) else None
        if not capas_extra:                                  # el camino de siempre (golden byte-igual)
            if al is None:
                out = np.empty((H, W, 3), np.float32)
                out[:] = bg
            else:
                out = bg * (1 - al[..., None]) + col * al[..., None]
            return out.clip(0, 255).astype(np.uint8), s, caja
        if a.alfa:
            P, A = np.zeros((H, W, 3), np.float32), np.zeros((H, W), np.float32)
            if al is not None:
                dh = alto_cifra(fuentes[esc[k]])
                halo = cv2.GaussianBlur(al, (0, 0), max(3.0, 0.06 * dh))
                P, A = sobre(P, A, np.clip(halo * 1.8, 0, 1) * 0.6, bg)   # halo de --fondo detrás de la cifra (no es caja)
        else:
            P, A = np.empty((H, W, 3), np.float32), None
            P[:] = bg
        if a.anillo and v is not NADA:
            P, A = capas_anillo(P, A, esc[k], t)
        if al is not None:
            P, A = sobre(P, A, al, col)
        if a.insignia:
            P, A = capas_insignia(P, A, esc[k], t)
        if A is None:
            return P.clip(0, 255).astype(np.uint8), s, caja
        rgb = np.where(A[..., None] > 1e-6, P / np.maximum(A, 1e-6)[..., None], 0)
        return np.dstack([rgb.clip(0, 255), (A * 255).clip(0, 255)]).round().astype(np.uint8), s, caja

    def plano(im):
        """cuadro para tira/cuadros: con --alfa se aplana sobre gris 128 (como calendario_placa --cuadros)."""
        if im.shape[2] == 3:
            return im
        al = im[..., 3:4].astype(np.float32) / 255.0
        return (im[..., :3] * al + 128 * (1 - al)).round().astype(np.uint8)

    filas, info = [], []
    for k, (t0, t1) in enumerate(tramos):
        outp = nombre_salida(a.out, k + 1)
        outp.parent.mkdir(parents=True, exist_ok=True)
        plano_s = t1 - t0
        nf = cuadros_pieza(plano_s, a.cola)
        if a.alfa:      # P8: el escritor ProRes 4444 de calendario_placa (importado, no copiado)
            sys.path.insert(0, str(REPO / "scripts" / "componer"))
            import calendario_placa as CP  # noqa: E402
            ff = CP.abrir_ffmpeg(outp, W, H, FPS, True, 16)
        else:
            ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                                   "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "16",
                                   "-pix_fmt", "yuv420p", "-r", str(FPS), str(outp)], stdin=subprocess.PIPE,
                                  creationflags=NO_WINDOW)
        textos_mp4 = []
        cajas, primero, ultimo_plano, pregunta_en = [], None, None, None
        Path(str(outp) + ".json").unlink(missing_ok=True)      # el sidecar viejo nunca describe un mp4 nuevo
        try:
            for f in range(nf):
                im, s, caja = cuadro(k, f)
                ff.stdin.write(im.tobytes())
                textos_mp4.append(s)
                if caja:
                    cajas.append(caja)
                primero = primero or s
                if f / FPS < plano_s - 1e-6:
                    ultimo_plano = s
                if s == preg and pregunta_en is None:
                    pregunta_en = round(f / FPS, 3)
        except BaseException:   # 27-10: disco lleno → MemoryError dejaría un mp4 a medias sin sidecar → se borra
            ff.kill()
            ff.wait()
            outp.unlink(missing_ok=True)
            raise
        ff.stdin.close()
        err = ff.stderr.read().decode("utf-8", "replace") if ff.stderr else ""
        if ff.wait():
            outp.unlink(missing_ok=True)
            sys.exit(f"!! ffmpeg salió con error en {outp}" + (f": {err[-400:]}" if err else ""))
        if a.alfa and not CP.etiquetas_ok(CP.probe(outp)):
            CP.reetiquetar(outp)
        if not cajas:
            outp.unlink(missing_ok=True)
            sys.exit(f"!! k{k + 1} ({t0:.2f}→{t1:.2f}): el tramo no muestra ningún número (¿la 1.ª palabra se dice después?)")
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
        extra = ""
        if valores is not None:   # P8: claves nuevas SÓLO con los flags nuevos (sin ellos el sidecar es el de siempre)
            side.update({"valores": valores, "cadencia_s": (None if dichos else a.cadencia), "valores_desde_pieza": round(t_ini, 3),
                         "prefijo": pre, "sufijo": suf,
                         "cambios_en_mp4": [round(f / FPS, 3) for f in range(1, nf) if textos_mp4[f] != textos_mp4[f - 1]]})
            extra += (f" · {len(valores)} valores ({len(set(textos_mp4))} cifras en este mp4 contando las que ruedan)" if v2
                      else f" · {len(set(textos_mp4))} valores, salto seco cada {a.cadencia:g} s")
        if v2:
            side["animar"] = {"modo": animar, "entrada_numero": ent_num,
                              "entrada_cuadros": EN.cuadros(cur_ent) if cur_ent else 0,
                              "rodar_s": [round(x, 3) for x in rodar], "ease_rodar": RODAR_EASE,
                              "pop_llegada": ({"curva": LLEGADA_POP[0], "ms": LLEGADA_POP[1], "cuadros": EN.cuadros(cur_pop)}
                                              if cur_pop else None),
                              "llegadas_pieza": [round(x, 3) for x in llegadas],
                              "llegadas_cuadro_mp4": [int(math.ceil((x - t0) * FPS - 1e-6)) for x in llegadas
                                                      if t0 - 1e-6 <= x < t0 + nf / FPS - 1e-6],
                              "por": ([{"dice": d, "palabra": w, "ataque_s": ts} for d, w, ts in dichos] if dichos
                                      else f"--cadencia {a.cadencia:g} s (SÓLO PRUEBAS: en pieza va --en-palabras)"),
                              "fuente": "Leandro 17-11 «animación en los números» + regla «lo que se DICE» (TRANSICIONES-RITMO-SONIDO)"}
            if fs < fs_pedido:
                side["animar"]["fs_achicada_de"] = int(round(fs_pedido * esc[k]))   # con el pop no entraba en el cuadro
            extra += (f" · {animar}" + (f" (entra {ent_num})" if cur_ent else "")
                      + (f" · cifra achicada de {int(round(fs_pedido * esc[k]))} px para que el pop entre" if fs < fs_pedido else "")
                      + (f" · llega con {', '.join(f'«{w}» {ts:.2f}' for _, w, ts in dichos)}" if dichos
                         else " · por cadencia (prueba)"))
        if a.x is not None:
            side["x_centro"] = a.x
        if a.anillo:
            an = anillos[esc[k]]
            side["anillo"] = {"centro": [round(cx, 1), round(a.y, 1)], "radio": round(an["r"], 1), "grosor": round(an["g"], 1),
                              "color": "#" + a.color_anillo.lstrip("#").upper(), "desde_pieza": round(t_ini, 3),
                              "dur_s": a.anillo, "completo_pieza": round(t_ini + a.anillo, 3), "avance": "lineal",
                              "sentido": "horario desde las 12 h", "fuente": "A08 · ficha 17 R2 (≈2 s al 100 %)"}
            if r1 < r_pedido - 0.5:
                side["anillo"]["radio_pedido"] = round(r_pedido * esc[k], 1)   # --ancho no entraba: se achicó al cuadro
                extra += f" (achicado de {r_pedido * esc[k]:.0f} para que entre entero)"
            extra += f" · anillo r {an['r']:.0f} px, completo a {t_ini + a.anillo:.2f} s de pieza"
        if a.insignia:
            it = insignias[esc[k]]
            side["insignia"] = {"texto": a.insignia, "color": "#" + a.color_insignia.lstrip("#").upper(),
                                "color_texto": "#" + a.color_insignia_texto.lstrip("#").upper(), "contraste_wcag": con_ins,
                                "pop": a.insignia_pop, "curva": INSIGNIA_ENTRADA, "cuadros_curva": EN.cuadros(ins_curva),
                                "retardo_s": INSIGNIA_RETARDO_S, "entra_pieza": [round(c + INSIGNIA_RETARDO_S, 3)
                                                                                 for c in ins_cambios],
                                "cap_px": it["cap_px"], "caja": it["caja"], "fuente": INSIGNIA_FUENTE.name,
                                "de_donde": "E03 · ficha 41 R2 (#FF2D4B medido ×0,88 por WCAG) · curva de entradas.json"}
            extra += (f" · insignia «{a.insignia}» #{a.color_insignia.upper()} (WCAG {con_ins}) pop {INSIGNIA_ENTRADA} "
                      f"desde {', '.join(f'{c + INSIGNIA_RETARDO_S:.2f}' for c in ins_cambios)} s")
        if a.alfa:
            side["alfa"] = True
            side["pegar"] = (f"overlay_alfa.py {outp.name} --video <entregable> --out-video <nuevo> --t0 {t0:.2f} "
                             f"--x 0 --y 0 (lienzo 1080x1920)")
        Path(str(outp) + ".json").write_text(json.dumps(side, ensure_ascii=False, indent=1), encoding="utf-8")
        info.append((outp, nf))
        filas.append(f"   k{k + 1} {outp.name} · pieza {t0:.2f}→{t1:.2f} (plano {plano_s:.2f} s) · mp4 {nf / FPS:.2f} s · "
                     f"escala {esc[k]:g} ({int(round(fs * esc[k]))} px) · «{primero}» → «{ultimo_plano}»"
                     + (f" · «{preg}» desde {pregunta_en:.2f} s del mp4" if pregunta_en is not None else "")
                     + f" · caja x {cj[0]}-{cj[2]} y {cj[1]}-{cj[3]} ({side['ancho_texto_pct']} % del ancho)"
                     + (f" · «{pal}»" if pal else "") + extra)
    print(f"OK {len(tramos)} {'overlays .mov (alfa)' if a.alfa else 'placas'} contador {W}x{H} {FPS} fps · "
          f"fondo #{a.fondo}{' (halo)' if a.alfa else ''} · {Path(a.fuente).name} · "
          f"contraste WCAG {', '.join(f'#{c} {r}' for c, r in cons.items())} (≥ 4,5)")
    print("\n".join(filas))
    print(f"   tope: cada mp4 ≤ {TB.TOPE_BROLL_S} s (el contador NO está exento) · sidecar <mp4>.json «origen: {ORIGEN}»")

    if a.tira or a.cuadros:
        if a.tira_t:
            ts = [float(x) for x in a.tira_t.split(",")]
        elif valores is None:
            ts = sorted({round((t0 + t1) / 2, 2) for t0, t1 in tramos} | {round(a.pregunta + 0.1, 2)})
        else:           # P8: 6 instantes parejos de todo el contador
            ts = [round(t_ini + (tramos[-1][1] - t_ini) * (i + 0.5) / 6, 2) for i in range(6)]
        y_tira = 0 if not capas_extra else max(0, min(H - 960, int(a.y) - 480))
        tiles = []
        for t in ts:
            k = next((i for i, (t0, t1) in enumerate(tramos) if t0 - 1e-6 <= t < t1 - 1e-6), len(tramos) - 1)
            f = min(info[k][1] - 1, max(0, int(round((t - tramos[k][0]) * FPS))))
            im, s, _ = cuadro(k, f)
            im = plano(im)[y_tira:y_tira + 960]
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
