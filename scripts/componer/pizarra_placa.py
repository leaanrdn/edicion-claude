#!/usr/bin/env python
"""pizarra_placa.py — PIZARRA ANIMADA (video mudo): papel claro donde un dibujo a trazo negro se DIBUJA SOLO (mano
invisible), SIN texto. Determinista (numpy + OpenCV, sin IA, sin Remotion: ~10-20 s para 8 s de clip).
Nació para H66-R1 ad2 (27-10): el fondo de la MITAD DE ARRIBA de un split `orden: clip_arriba` (Gonza abajo) —
una OREJA · una CANILLA con chorro grueso hacia la oreja · el chorro que se corta en GOTAS (no llega) · zoom seco en «hoy».

  python scripts/componer/pizarra_placa.py --out <pieza>/broll/h66-ad2-pizarra.mp4 \
      --dibujos "oreja@0@2.4,canilla+chorro@3.6@5.9,gotas@5.7@7.3" --zoom 6.0@1.12 \
      [--escena canilla_oreja|perfil_conducto] [--espejo] [--dur S] [--costura 960 --fundido 100] [--grosor 16] \
      [--relleno 0.84] [--tinta 161616] [--agua 161616] [--color-flujo 161616] [--papel F4F1EA] \
      [--tira Downloads/MUESTRA-x.png --tira-t 1.2,2.6,4.6,5.85,6.3,7.4] [--cuadros <carpeta>]

--dibujos  nombre@t_empieza@t_termina (segundos DESDE EL INICIO DEL CLIP = de la pieza si el plano arranca en 0 con
           `in: 0`; el editor los re-mide contra la voz y los pasa así). Cada elemento se dibuja en su ventana (trazo
           a trazo, el tiempo repartido por largo). Elementos de la escena `canilla_oreja`:
             oreja           oreja de perfil (mira a la izquierda; con --espejo a la derecha), trazo neutro
             canilla         canilla de pared con manija, pico inclinado hacia la oreja
             chorro          chorro GRUESO desde el pico hasta la entrada del oído (corre como agua)
             canilla+chorro  los dos en la misma ventana (canilla el 1.er 60 %, chorro el resto)
             gotas           el caudal se CORTA: el arco se acorta hacia el pico y se afina (la oreja queda seca desde
                             el 1.er cuadro) y quedan 4 GOTAS que se achican y NO llegan. Arranca en max(t_gotas,
                             fin del chorro): el chorro siempre se ve tocar la oreja antes de cortarse
           Elementos de la escena `perfil_conducto` (27-10, H66 ad2 v2: Leandro descartó la canilla → «un cuerpo de
           perfil, y un conducto de sangre yendo al oído»; se elige sola por los nombres):
             perfil          busto de PERFIL (mira a la izquierda; --espejo a la derecha): frente, nariz, labios, mentón,
                             nuca, cuello y hombros en un trazo + la OREJA grande al final (`silueta` / `oreja` por separado)
             conducto        dos paredes paralelas que suben del pecho por el cuello hasta debajo del lóbulo (las 2 a la vez)
             flujo           trazos cortos que corren por adentro hacia la oreja (el 1.º llega al 60 % de la ventana) y
                             entran en ella; color `--color-flujo` (default negro; Leandro 27-10 aprobó ROJO E53935 en H66)
             seco            el flujo se ESPACIA y se corta: los que iban llegan, salen 3 más cada vez más separados y lentos
                             que frenan y QUEDAN en el 55/32/12 % del conducto achicados a punto → tramo SECO antes de la oreja
           p. ej. `--dibujos "perfil@0@2.4,conducto@3.6@4.6,flujo@4.6@5.9,seco@5.9@7.3" --zoom 6.0@1.12`
--zoom     t@factor[@cx/cy] (lista con coma): ZOOM SECO del dibujo desde t (mantenido; `t@1` vuelve). cx/cy = punto fijo
           en fracción de la franja VISIBLE (default: el `_foco` de la escena —perfil_conducto: la punta del conducto bajo
           la oreja— o el centro del dibujo). Con cx/cy o foco el punto se corre lo mínimo para que el dibujo agrandado no
           se salga de la franja (≥ 24 px; abajo además los 40 px antes del fundido). Imprime el encuadre con y sin zoom.
--costura/--fundido  los MISMOS `costura_y`/`fundido` del split.json (default 960/100 = mitad, como H46 ad5). El dibujo
           se centra en lo que queda VISIBLE arriba (0 → costura − fundido/2 − 40 px de aire para el sub en la costura)
           y con el zoom máximo ocupa `--relleno` (0,84) de esa franja.
--tira     PNG con 4-6 cuadros (sólo la franja visible) rotulados con su tiempo, para mostrar a Leandro · --cuadros:
           los mismos cuadros sueltos (para `leer_frames.py --local`).

Salida: 1080×1920, 30 fps, sin audio, papel en TODO el cuadro y el dibujo en la franja que `split_aroll.py` deja
VISIBLE con `orden: clip_arriba` (escala cover a 1080×1920 + crop de `costura + fundido/2` filas desde `franja_y`):
por eso NO se renderiza al alto de la mitad (un clip de 1080×1010 se agrandaría ×1,9 y se cortaría a los costados).
Imprime el plano listo para `edit/split.json` con `franja_y` explícito — pegarlo con la MISMA costura/fundido.

MARCA (27-10, Leandro): cada render deja al lado el sidecar `<out>.json` («origen: pizarra_placa» + bytes/sha1 del mp4,
`tope_broll.escribir_marca_pizarra`). Con ella `broll_vs_reglas` deja la pizarra EXENTA del tope 2,2 s cuando va en un
plano `split` (a pantalla completa no). Un mp4 ya renderizado sin marca: `--out <mp4> --solo-marca` (no toca el mp4).

PUERTA ABIERTA (otros esqueletos de la skill `formato-pizarra-dibujos`: la planta con 3 flechas, la diana, el banquito,
las dos líneas): una escena = función que devuelve {elemento: [trazos]} en unidades libres (se encuadra sola) +
`ESCENAS[nombre] = función`. Un trazo = np.array (N, 2) que se recorre en orden; los primitivos (`linea`, `arco`, `bez`,
`rect_red`, `unir`, `offset`) están abajo. Elementos «agua» (chorro/gotas) y «flujo» (flujo/seco) tienen render propio; el
resto es trazo genérico. Claves `_` de una escena: `_camino_agua`/`_camino_flujo` (eje por donde corre), `_paralelo` (elementos
cuyos trazos crecen juntos), `_foco` (punto fijo del zoom), `_grosor` (trazo default).
"""
import argparse
import json
import math
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

W, H, FPS, SS = 1080, 1920, 30, 2
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import tope_broll as TB  # noqa: E402  (27-10: la MARCA de pizarra → exenta del tope en split)


# ───────────────────────── primitivos (unidades libres, y hacia abajo) ─────────────────────────
def linea(p0, p1, n=16):
    return np.linspace(np.asarray(p0, float), np.asarray(p1, float), n)


def arco(c, r, a0, a1):
    n = max(12, int(abs(a1 - a0) * r / 3))
    a = np.linspace(a0, a1, n)
    return np.stack([c[0] + r * np.cos(a), c[1] + r * np.sin(a)], 1)


def bez(p0, p1, p2, p3, n=48):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = (np.asarray(p, float) for p in (p0, p1, p2, p3))
    return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3


def unir(*partes):
    out = [partes[0]]
    for p in partes[1:]:
        out.append(p[1:] if np.allclose(out[-1][-1], p[0], atol=1.5) else p)
    return np.concatenate(out)


def rect_red(x0, y0, x1, y1, r):
    """rectángulo redondeado como UN trazo cerrado (arranca arriba al medio, sentido horario)"""
    return unir(linea(((x0 + x1) / 2, y0), (x1 - r, y0)), arco((x1 - r, y0 + r), r, -math.pi / 2, 0),
                linea((x1, y0 + r), (x1, y1 - r)), arco((x1 - r, y1 - r), r, 0, math.pi / 2),
                linea((x1 - r, y1), (x0 + r, y1)), arco((x0 + r, y1 - r), r, math.pi / 2, math.pi),
                linea((x0, y1 - r), (x0, y0 + r)), arco((x0 + r, y0 + r), r, math.pi, 1.5 * math.pi),
                linea((x0 + r, y0), ((x0 + x1) / 2, y0)))


def largo(p):
    return np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])


def tramo(p, s0, s1):
    """sub-trazo entre las fracciones de LARGO s0..s1 (interpola los extremos)"""
    c = largo(p); L = c[-1]
    if L <= 0 or s1 <= s0: return None
    a, b = s0 * L, s1 * L
    xs = np.interp(np.r_[a, c[(c > a) & (c < b)], b], c, p[:, 0])
    ys = np.interp(np.r_[a, c[(c > a) & (c < b)], b], c, p[:, 1])
    return np.stack([xs, ys], 1)


def punto(p, s):
    c = largo(p); L = c[-1]
    x, y = np.interp(s * L, c, p[:, 0]), np.interp(s * L, c, p[:, 1])
    x2, y2 = np.interp(min(L, s * L + 2), c, p[:, 0]), np.interp(min(L, s * L + 2), c, p[:, 1])
    u = np.array([x2 - x, y2 - y]); u = u / (np.linalg.norm(u) or 1)
    return np.array([x, y]), u


def gota(c, u, r):
    """gota con la PUNTA hacia atrás (contra el movimiento u); trazo cerrado que arranca en la punta"""
    d = 2.3 * r; phi = math.acos(r / d); beta = math.atan2(-u[1], -u[0])
    tip = c - u * d
    return unir(linea(tip, c + r * np.array([math.cos(beta + phi), math.sin(beta + phi)]), 8),
                arco(c, r, beta + phi, beta - phi + 2 * math.pi),
                linea(c + r * np.array([math.cos(beta - phi), math.sin(beta - phi)]), tip, 8))


# ───────────────────────── escenas ─────────────────────────
def escena_canilla_oreja():
    """canilla de pared arriba-izquierda con el pico hacia ABAJO; el chorro CAE (parábola corta, se lee como agua, no
    como un cable) y entra al oído de una oreja abajo-derecha. 27-10 v2: la v1 (pico a 30°, arco casi recto) Gemma la
    leyó como «una conexión» y las 4 gotas se pisaban como cuentas."""
    th = math.radians(62)
    d = np.array([math.cos(th), math.sin(th)]); nrm = np.array([math.sin(th), -math.cos(th)])
    M = np.array([262.0, 222.0])                       # centro de la boca del pico
    Mo, Mi = M + 27 * nrm, M - 27 * nrm                 # borde de afuera / de adentro de la boca
    cuerpo = unir(linea((34, 95), (200, 95)), bez((200, 95), (250, 95), Mo - 62 * d, Mo), linea(Mo, Mi, 8),
                  bez(Mi, Mi - 28 * d, (200, 150), (180, 150)), linea((180, 150), (34, 150)))
    canilla = [rect_red(0, 40, 34, 205, 12),            # roseta de pared
               cuerpo,                                  # lomo → pico → boca → panza (un solo trazo, como una mano)
               linea((118, 95), (118, 50)),             # vástago
               linea((74, 50), (162, 50))]              # manija
    # chorro: parábola corta desde la boca (dirección del pico) que cae
    v, g2 = 340.0, 120.0
    t = np.linspace(0, 1, 90)[:, None]
    chorro = M + v * d * t + np.c_[np.zeros_like(t), g2 * t ** 2]
    # oreja de perfil (mira a la izquierda): hélice que baja al lóbulo + el rulo de adentro; grilla 24 × k, con la
    # entrada del oído U(9.5, 10) justo donde termina el chorro
    k = 21.0
    O = chorro[-1] - k * np.array([9.5, 10.0])
    U = lambda x, y: O + k * np.array([x, y])
    afuera = unir(arco(U(12.5, 8.5), 6.5 * k, math.pi, 2 * math.pi),
                  bez(U(19, 8.5), U(19, 14.5), U(13, 14.5), U(13, 18.5)),
                  arco(U(9.5, 18.5), 3.5 * k, 0, math.pi))
    adentro = unir(arco(U(12.5, 8.5), 2.5 * k, 0, -math.pi), linea(U(10, 8.5), U(10, 9.5), 4),
                   arco(U(10, 11.5), 2 * k, -math.pi / 2, math.pi / 2))
    return {"canilla": canilla, "oreja": [afuera, adentro], "chorro": [chorro], "_camino_agua": chorro}


def offset(p, d):
    """el trazo `p` corrido `d` unidades a lo largo de su normal (izquierda del sentido de avance = d > 0)"""
    t = np.gradient(p, axis=0); t = t / np.linalg.norm(t, axis=1, keepdims=True).clip(1e-9)
    return p + d * np.c_[t[:, 1], -t[:, 0]]


def escena_perfil_conducto():
    """27-10 (H66-R1 ad2 v2, Leandro: «un cuerpo de perfil, y un conducto de sangre yendo al oído»). Busto de perfil
    mirando a la IZQUIERDA (frente, nariz, labios, mentón, nuca, cuello y hombros en UN trazo que arranca abajo
    adelante y termina abajo atrás; abierto abajo, como un busto) + OREJA grande (hélice, antihélice y trago; es la
    protagonista) + CONDUCTO = dos paredes paralelas que suben del pecho por el cuello y terminan justo debajo del
    lóbulo (se dibujan las DOS a la vez) + `_camino_flujo` (eje del conducto, abajo → oreja) por donde corre el flujo."""
    perfil = unir(
        bez((100, 400), (100, 372), (126, 356), (158, 345)),      # pecho → base del cuello
        bez((158, 345), (166, 330), (166, 300), (160, 278)),      # cuello adelante
        bez((160, 278), (140, 268), (115, 264), (98, 260)),       # garganta → debajo del mentón
        bez((98, 260), (80, 257), (72, 249), (73, 237)),          # mentón
        bez((73, 237), (74, 228), (80, 221), (78, 214)),          # surco del mentón
        bez((78, 214), (71, 212), (67, 206), (71, 200)),          # labio de abajo
        linea((71, 200), (76, 197), 4),                           # comisura
        bez((76, 197), (69, 193), (65, 186), (69, 180)),          # labio de arriba
        bez((69, 180), (72, 176), (76, 172), (74, 168)),          # surco → base de la nariz
        bez((74, 168), (62, 168), (46, 165), (42, 156)),          # nariz por debajo → punta
        bez((42, 156), (44, 146), (66, 124), (76, 110)),          # dorso de la nariz
        bez((76, 110), (78, 104), (70, 100), (68, 92)),           # entrecejo → ceja
        bez((68, 92), (66, 68), (76, 40), (95, 22)),              # frente
        bez((95, 22), (120, 0), (180, -6), (220, 4)),             # coronilla
        bez((220, 4), (275, 18), (305, 70), (304, 120)),          # atrás de la cabeza
        bez((304, 120), (303, 170), (285, 205), (270, 230)),      # nuca
        bez((270, 230), (262, 250), (262, 290), (268, 320)),      # cuello atrás
        bez((268, 320), (285, 345), (340, 350), (375, 365)),      # trapecio → espalda
        bez((375, 365), (395, 374), (405, 388), (406, 400)))      # hombro / espalda abajo
    # oreja (mira a la izquierda, misma grilla que la de `canilla_oreja`): k = 5 → 65 × 100 unidades
    k = 5.0
    O = np.array([159.5, 78.0])
    U = lambda x, y: O + k * np.array([x, y])
    helice = unir(arco(U(12.5, 8.5), 6.5 * k, math.pi, 2 * math.pi),
                  bez(U(19, 8.5), U(19, 14.5), U(13, 14.5), U(13, 18.5)),
                  arco(U(9.5, 18.5), 3.5 * k, 0, math.pi))
    antihelice = arco(U(12.5, 9.6), 3.4 * k, math.radians(200), math.radians(425))
    trago = arco(U(6.6, 12.6), 1.9 * k, -math.pi / 2, math.pi / 2)
    # conducto: eje del pecho (abajo) al lóbulo (arriba); ancho CONDUCTO_W; termina 8 u debajo del lóbulo
    eje = unir(bez((194, 400), (194, 362), (213, 330), (211, 280)),      # sale VERTICAL: paredes al ras del busto
               bez((211, 280), (208, 245), (207, 222), (207, 196)))
    eje = np.stack([np.interp(np.linspace(0, largo(eje)[-1], 160), largo(eje), eje[:, i]) for i in (0, 1)], 1)
    paredes = [offset(eje, CONDUCTO_W / 2), offset(eje, -CONDUCTO_W / 2)]
    oreja = [helice, antihelice, trago]
    return {"perfil": [perfil] + oreja, "silueta": [perfil], "oreja": oreja, "conducto": paredes,
            "_camino_flujo": eje, "_paralelo": {"conducto"}, "_foco": eje[-1], "_grosor": 13.0}


ESCENAS = {"canilla_oreja": escena_canilla_oreja, "perfil_conducto": escena_perfil_conducto}
CONDUCTO_W = 34.0              # perfil_conducto: separación de las dos paredes (unidades de escena)
FLUJO = {"flujo", "seco"}      # perfil_conducto: render propio (trazos que corren por el eje del conducto)
FLUJO_PASO = 0.115             # separación entre trazos del flujo lleno (fracción del largo del conducto; ~40 px)
FLUJO_LARGO = 0.035            # largo de cada trazo (fracción, sin las puntas redondas); grueso = FLUJO_GROSOR × grosor
FLUJO_GROSOR = 1.25
FLUJO_LLEGA = 0.60             # el frente del flujo llega a la oreja al 60 % de la ventana `flujo`
SECO_PARAN = [0.55, 0.32, 0.12]         # `seco`: dónde QUEDAN los últimos trazos (no llegan: tramo SECO 0,55 → oreja)
SECO_HUECOS = [1.8, 2.8]                # cada vez sale menos: hueco entre los últimos trazos × el del flujo lleno
AGUA = {"chorro", "gotas"}
GOTAS_R = [1.00, 0.80, 0.62]   # 3 gotas que se ACHICAN (cada vez llega menos); radio = R × grosor × GOTA_K px
GOTA_K = 1.10                  # la gota más grande ≈ 20 px de radio con grosor 18 (largo con la punta ≈ 3,3 r)
GOTAS_HASTA = 0.68             # ninguna gota pasa del 68 % del camino: queda un hueco SECO antes de la oreja
CHORRO_X = 3.0                 # ancho del chorro = 3 × grosor (chorro GRUESO)
CAMARA_S, CAMARA_MAX = 0.6, 1.30   # `--encuadre sigue`: se abre en 0,6 s; el 1.er elemento solo, a lo sumo ×1,3 la escala final


def hexrgb(h):
    h = h.lstrip("#"); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32)


def ease(p):
    p = min(1.0, max(0.0, p)); return 0.5 - 0.5 * math.cos(math.pi * p)


def clamp01(x): return min(1.0, max(0.0, x))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", required=True)
    ap.add_argument("--dibujos", required="--solo-marca" not in sys.argv)
    ap.add_argument("--solo-marca", action="store_true",
                    help="sólo escribe la MARCA (<out>.json) de un mp4 YA renderizado por este script; no lo toca")
    ap.add_argument("--escena", choices=sorted(ESCENAS),
                    help="default: la escena que tiene los elementos de --dibujos (si no, canilla_oreja)")
    ap.add_argument("--zoom", default="")
    ap.add_argument("--dur", type=float, help="largo del clip (default: último dibujo + 0,5 s)")
    ap.add_argument("--hasta", type=float, help="fin del PLANO en la pieza para el split.json impreso (default: --dur)")
    ap.add_argument("--costura", type=int, default=960); ap.add_argument("--fundido", type=int, default=100)
    ap.add_argument("--franja-y", type=int, help="fila del clip donde arranca lo visible (default: la de split_aroll)")
    ap.add_argument("--grosor", type=float, help="trazo en px de salida (el chorro ×3) · default: 18 (canilla_oreja), "
                                                 "13 (perfil_conducto)")
    ap.add_argument("--encuadre", default="sigue", choices=("sigue", "fijo"),
                    help="sigue = encuadra lo ya dibujado y se abre al entrar algo nuevo · fijo = encuadre final siempre")
    ap.add_argument("--relleno", type=float, default=0.84, help="fracción de la franja visible que ocupa con el zoom máximo")
    ap.add_argument("--espejo", action="store_true", help="canilla a la derecha, oreja mirando a la derecha")
    ap.add_argument("--tinta", default="161616"); ap.add_argument("--agua", default="161616")
    ap.add_argument("--papel", default="F4F1EA")
    ap.add_argument("--color-flujo", default="161616",
                    help="perfil_conducto: color del FLUJO (default negro, regla de pizarra; rojo = E53935)")
    ap.add_argument("--tira"); ap.add_argument("--tira-t"); ap.add_argument("--cuadros")
    a = ap.parse_args()
    try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # «→» en la consola cp1252 rompía el print final
    except Exception: pass
    if a.solo_marca:
        if not Path(a.out).is_file(): sys.exit(f"!! --solo-marca: no existe {a.out}")
        s = TB.escribir_marca_pizarra(a.out, marcado_despues=True)
        print(f"OK marca → {s} (el mp4 no se tocó)")
        return 0

    extra = {"canilla_oreja": {"gotas", "canilla+chorro"}, "perfil_conducto": FLUJO}
    noms = [it.strip().rsplit("@", 2)[0] for it in a.dibujos.split(",")]
    if a.escena is None:
        a.escena = next((e for e, f in ESCENAS.items() if all(n in f() or n in extra.get(e, ()) for n in noms)),
                        "canilla_oreja")
    esc = ESCENAS[a.escena]()
    if a.grosor is None: a.grosor = esc.get("_grosor", 18.0)
    items = []
    for it in a.dibujos.split(","):
        nom, t0, t1 = it.strip().rsplit("@", 2); t0, t1 = float(t0), float(t1)
        if t1 <= t0: sys.exit(f"!! {nom}: t_termina ({t1}) <= t_empieza ({t0})")
        if nom == "canilla+chorro":
            m = t0 + 0.6 * (t1 - t0); items += [("canilla", t0, m), ("chorro", m, t1)]
        elif (nom in esc and not nom.startswith("_")) or nom in extra.get(a.escena, ()):
            items.append((nom, t0, t1))
        else:
            sys.exit(f"!! elemento «{nom}» no existe en la escena {a.escena}: "
                     f"{sorted(k for k in esc if not k.startswith('_'))} + {sorted(extra.get(a.escena, ()))}")
    ven = {n: (t0, t1) for n, t0, t1 in items}
    if "seco" in ven and "flujo" not in ven: sys.exit("!! «seco» necesita «flujo» (el corte es del flujo que ya corre)")
    dur = a.dur or max(t1 for _, _, t1 in items) + 0.5
    zooms = []
    for z in filter(None, a.zoom.split(",")):
        partes = z.split("@")
        c = tuple(float(x) for x in partes[2].split("/")) if len(partes) > 2 else None
        zooms.append((float(partes[0]), float(partes[1]), c))
    zooms.sort(key=lambda q: q[0])
    zmax = max([1.0] + [q[1] for q in zooms])

    # ── encuadre: bbox de lo dibujado → centrado en la franja visible. `--encuadre sigue` (default): la «cámara»
    # encuadra lo que YA empezó a dibujarse (la oreja sola, centrada) y cuando entra un elemento nuevo se abre en
    # CAMARA_S s (ease) al encuadre del conjunto; nunca más de CAMARA_MAX × la escala final. `fijo` = encuadre final.
    sx = -1.0 if a.espejo else 1.0
    trz = {n: [p * [sx, 1] for p in v] for n, v in esc.items() if not n.startswith("_")}
    camino = esc.get("_camino_agua", esc.get("_camino_flujo")) * [sx, 1]
    paralelo = esc.get("_paralelo", set())       # elementos cuyos trazos se dibujan A LA VEZ (las 2 paredes)
    F2 = a.fundido // 2
    fy = a.franja_y if a.franja_y is not None else max(0, (H - (a.costura + F2)) // 2)
    banda_h = a.costura - F2 - 40
    Co = np.array([W / 2, banda_h / 2])

    def caja(nombres):
        us = [p for n in nombres if n not in AGUA for p in trz.get(n, [])]
        if "chorro" in nombres or "gotas" in nombres or "flujo" in nombres or "seco" in nombres: us.append(camino)
        pp = np.concatenate(us); b0, b1 = pp.min(0), pp.max(0)
        s = a.relleno * min(W / (b1[0] - b0[0]), banda_h / (b1[1] - b0[1])) / zmax
        return s, (b0 + b1) / 2, b1 - b0

    orden = sorted(items, key=lambda q: q[1])
    s_fin, C_fin, wh_fin = caja([n for n, _, _ in orden])
    estados = []                      # (t de arranque, escala, centro) por cada elemento nuevo que agranda el encuadre
    for i, (n, t0, _) in enumerate(orden):
        s_i, C_i, _ = caja([m for m, _, _ in orden[:i + 1]])
        s_i = min(s_i, CAMARA_MAX * s_fin)
        if a.encuadre == "fijo": s_i, C_i = s_fin, C_fin
        if not estados or abs(s_i - estados[-1][1]) > 1e-3 or np.abs(C_i - estados[-1][2]).max() > 0.5:
            estados.append((t0, s_i, C_i))

    def encuadre(t):
        s, C = estados[0][1], estados[0][2]
        for t0, s1, C1 in estados[1:]:
            if t <= t0: break
            k = ease((t - t0) / CAMARA_S)
            s, C = s * (s1 / s) ** k, C + (C1 - C) * k
        return s, C
    esc_s = s_fin

    # gotas: en px de salida (escala final, el zoom no cambia las proporciones), separadas ~1 gota entre sí, la primera
    # pegada al pico y ninguna más allá de GOTAS_HASTA del camino
    L_cam = largo(camino)[-1] * s_fin
    gotas_s, pos = [], 0.02 * L_cam
    for rr in GOTAS_R:
        r = rr * a.grosor * GOTA_K
        c = pos + 2.3 * r                     # la punta queda en `pos`, el centro 2,3 r más abajo
        if (c + r) / L_cam > GOTAS_HASTA: break
        gotas_s.append((c / L_cam, rr)); pos = c + r + 1.8 * r   # hueco ≈ 1,8 r (media gota) hasta la próxima punta
    if "gotas" in ven and len(gotas_s) < len(GOTAS_R):
        print(f"   ⚠ entran {len(gotas_s)} de {len(GOTAS_R)} gotas antes del {GOTAS_HASTA:.0%} del camino (bajar --grosor)")

    def xf(p, z, zc, t):
        s, C = encuadre(t)
        q = Co + s * (p - C)
        q = zc + z * (q - zc)
        return q + [0, fy]

    # punto fijo del zoom: cx/cy dado, o el `_foco` de la escena (perfil_conducto: la punta del conducto bajo la oreja),
    # o el centro. Con cx/cy o foco se CORRE lo mínimo para que el dibujo agrandado no se salga de la franja
    # (≥ ZOOM_AIRE px de cada borde; abajo, banda_h ya deja 40 px antes del fundido de la costura).
    ZOOM_AIRE = 24
    q_fin = np.concatenate([Co + s_fin * (p - C_fin) for n in ven if n in trz for p in trz[n]] +
                           [Co + s_fin * (camino - C_fin)] * bool(set(ven) & (AGUA | FLUJO)))
    b0f, b1f = q_fin.min(0), q_fin.max(0)
    foco = esc.get("_foco")

    def centro_zoom(z, c):
        if c is None and foco is None: return Co
        zc = np.array([c[0] * W, c[1] * banda_h]) if c is not None else Co + s_fin * (np.asarray(foco) * [sx, 1] - C_fin)
        if z <= 1.0 + 1e-6: return zc
        lim = np.array([W, banda_h], float)
        lo = (z * b1f - lim + ZOOM_AIRE) / (z - 1)        # zc ≥ lo: el borde de abajo/derecha no se sale
        hi = (z * b0f - ZOOM_AIRE) / (z - 1)              # zc ≤ hi: el borde de arriba/izquierda no se sale
        return np.where(lo <= hi, np.clip(zc, lo, hi), (lo + hi) / 2)

    centros = {i: centro_zoom(f, cc) for i, (_, f, cc) in enumerate(zooms)}

    def zoom_en(t):
        z, c, i_z = 1.0, None, None
        for i, (tz, f, cc) in enumerate(zooms):
            if t >= tz - 1e-6: z, c, i_z = f, cc, i
        zc = Co if i_z is None else centros[i_z]
        return z, zc

    tinta, agua, papel, col_flujo = hexrgb(a.tinta), hexrgb(a.agua), hexrgb(a.papel), hexrgb(a.color_flujo)

    # FLUJO (perfil_conducto): trazos cortos que suben por el eje del conducto. `flujo`: salen de abajo cada
    # FLUJO_PASO a velocidad v0 (el 1.º llega a la oreja al FLUJO_LLEGA de la ventana) y entran en la oreja.
    # `seco`: desde su t0 ya no sale el chorro parejo: los que estaban adentro SIGUEN y llegan (el tramo de arriba se
    # vacía), y salen unos pocos más, cada vez más espaciados (SECO_HUECOS) y más lentos, que frenan (ease-out) y
    # QUEDAN quietos en SECO_PARAN, achicándose a punto: el último tramo antes de la oreja queda SECO.
    trazos_flujo = []                 # (t_sale, None) = parejo · (t_sale, s_para) = de los últimos
    if "flujo" in ven:
        f0, f1 = ven["flujo"]
        v0 = 1.0 / (FLUJO_LLEGA * (f1 - f0)); paso_t = FLUJO_PASO / v0
        corte = ven["seco"][0] if "seco" in ven else dur + 1.0
        e = f0
        while e < corte - 1e-9 and e <= dur:
            trazos_flujo.append((e, None)); e += paso_t
        if "seco" in ven:
            huecos = [0.0] + [h * paso_t for h in SECO_HUECOS]
            for s_para, hu in zip(SECO_PARAN, huecos):
                e += hu
                if e >= ven["seco"][1] - 0.15: break
                trazos_flujo.append((e, s_para))

    def flujo_en(t):
        """[(s_frente, largo)] de cada trazo visible en t (fracciones del eje)"""
        out = []
        if "flujo" not in ven: return out
        s1 = ven["seco"][1] if "seco" in ven else None
        for e, s_para in trazos_flujo:
            if t < e: continue
            if s_para is None:
                fr, lg = v0 * (t - e), FLUJO_LARGO
                if fr - lg >= 1.0: continue
            else:
                u = clamp01((t - e) / (s1 - e))
                fr = s_para * (1 - (1 - u) ** 3)
                lg = FLUJO_LARGO * (0.45 + 0.55 * (1 - u) ** 2)    # frena → se achica a un punto
            out.append((fr, lg))
        return out
    # papel: color + grano FIJO (semilla) + viñeta suave — estático, no titila
    rng = np.random.RandomState(7)
    grano = cv2.GaussianBlur(rng.normal(0, 3.0, (H, W)).astype(np.float32), (0, 0), 0.8)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vin = 1 - 0.05 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - (fy + banda_h / 2)) / (banda_h)) ** 2).clip(0, 1.5)
    base = (papel[None, None, :] * vin[..., None] + grano[..., None]).clip(0, 255).astype(np.float32)

    def poli(mask, p, grosor, cerrado=False):
        q = np.round(p * SS * 16).astype(np.int32)
        cv2.polylines(mask, [q], cerrado, 255, max(1, int(round(grosor * SS))), cv2.LINE_AA, shift=4)

    def cuadro(t):
        z, zc = zoom_en(t)
        mt = np.zeros((H * SS, W * SS), np.uint8); ma = np.zeros_like(mt); mf = np.zeros_like(mt)
        g = a.grosor * z
        for n, t0, t1 in items:
            if n in AGUA or n in FLUJO or t < t0: continue
            p = ease((t - t0) / (t1 - t0))
            if n in paralelo:                        # todos los trazos del elemento crecen juntos (las 2 paredes)
                for s in trz[n]:
                    sub = s if p >= 1 else tramo(s, 0, p)
                    if sub is not None and len(sub) > 1: poli(mt, xf(sub, z, zc, t), g)
                continue
            ls = [largo(s)[-1] for s in trz[n]]; tot = sum(ls); hecho = p * tot
            for s, L in zip(trz[n], ls):
                if hecho <= 0: break
                sub = s if hecho >= L else tramo(s, 0, hecho / L)
                if sub is not None and len(sub) > 1: poli(mt, xf(sub, z, zc, t), g)
                hecho -= L
        # chorro: la cabeza corre del pico a la oreja (lineal, como agua). Con «gotas» el caudal se CORTA: el arco se
        # ACORTA hacia el pico (menos presión = menos alcance; la oreja se queda sin agua desde el primer cuadro del
        # corte), se afina, y donde se retiró quedan las gotas. El corte arranca cuando el chorro ya llegó (si las
        # ventanas se pisan, max(t_gotas, fin del chorro): el chorro siempre se ve TOCAR la oreja antes de cortarse).
        cab = clamp01((t - ven["chorro"][0]) / (ven["chorro"][1] - ven["chorro"][0])) if "chorro" in ven else 0.0
        ret, gts = 0.0, []
        if "gotas" in ven:
            gb = max(ven["gotas"][0], ven["chorro"][1] if "chorro" in ven else 0.0); wg = ven["gotas"][1] - gb
            borra = 0.55 * wg
            ret = clamp01((t - gb) / borra) if t >= gb else 0.0
            dd = min(0.18, 0.4 * wg / max(1, len(gotas_s)))
            for s, rr in gotas_s:
                ts = gb + (1 - (s - 0.06)) * borra          # la gota nace cuando el chorro ya se retiró de su lugar
                if t >= ts: gts.append((s, rr, clamp01((t - ts) / dd)))
        cab = min(cab, 1 - ret)
        if cab > 0.004:
            sub = tramo(camino, 0, cab)
            if sub is not None and len(sub) > 1: poli(ma, xf(sub, z, zc, t), g * (CHORRO_X - 1.2 * ret))
        for s, rr, pr in gts:
            c, u = punto(camino, s)
            cont = gota(c, u, rr * a.grosor * GOTA_K / esc_s)   # radio en unidades de escena (escala final)
            if pr >= 1:
                q = np.round(xf(cont, z, zc, t) * SS * 16).astype(np.int32)
                cv2.fillPoly(ma, [q], 255, cv2.LINE_AA, shift=4); poli(ma, xf(cont, z, zc, t), g * 0.6, True)
            else:
                sub = tramo(cont, 0, ease(pr))
                if sub is not None and len(sub) > 1: poli(ma, xf(sub, z, zc, t), g * 0.6)
        for fr, lg in flujo_en(t):                   # flujo: cada trazo = el tramo [frente − largo, frente] del eje
            a0, a1 = max(0.0, fr - lg), min(1.0, fr)
            if a1 - a0 < 0.004: continue
            sub = tramo(camino, a0, a1)
            if sub is not None and len(sub) > 1: poli(mf, xf(sub, z, zc, t), g * FLUJO_GROSOR)
        out = base.copy()
        for m, col in ((mt, tinta), (ma, agua), (mf, col_flujo)):
            if m is mf and not mf.any(): continue    # sin flujo: el cuadro queda idéntico al de antes
            mm = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255.0
            out = out * (1 - mm) + col[None, None, :] * mm
        return out.clip(0, 255).astype(np.uint8)

    outp = Path(a.out); outp.parent.mkdir(parents=True, exist_ok=True)
    nf = int(round(dur * FPS))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "16",
                           "-pix_fmt", "yuv420p", "-r", str(FPS), str(outp)], stdin=subprocess.PIPE,
                          creationflags=NO_WINDOW)
    for f in range(nf):
        ff.stdin.write(cuadro(f / FPS).tobytes())
    ff.stdin.close(); rc = ff.wait()
    if rc: sys.exit(f"!! ffmpeg salió {rc}")
    # 27-10 (Leandro): la MARCA sale SOLA en cada render (pisa la vieja: bytes/sha1 del mp4 nuevo) → exenta del tope en split
    marca = TB.escribir_marca_pizarra(outp, escena=a.escena, dibujos=a.dibujos, zoom=a.zoom, dur=round(dur, 3), cuadros=nf,
                                      costura=a.costura, fundido=a.fundido, franja_y=fy)
    vis = (fy, fy + a.costura - F2)
    print(f"OK {outp} · {nf} cuadros {W}x{H} {FPS} fps · {dur:.2f}s · escena {a.escena}{' (espejo)' if a.espejo else ''}")
    print(f"   marca → {marca.name} (en split: exenta del tope 2,2 s, Leandro 27-10)")
    for n, t0, t1 in items: print(f"   {n:8s} {t0:5.2f} → {t1:5.2f}")
    for i, (tz, f, c) in enumerate(zooms):
        zc_ = centros[i]; bb0, bb1 = zc_ + f * (b0f - zc_), zc_ + f * (b1f - zc_)
        print(f"   zoom seco ×{f:.2f} desde {tz:.2f}" + (f" centro {c}" if c else "") +
              (f" · punto fijo ({zc_[0]:.0f}, {zc_[1]:.0f}) px de la franja" if (c or foco is not None) else "") +
              f" · dibujo con zoom: x {bb0[0]:.0f}-{bb1[0]:.0f}, y {bb0[1]:.0f}-{bb1[1]:.0f} (franja 0-{banda_h}, "
              f"fundido de la costura desde {a.costura - F2})")
    print(f"   dibujo sin zoom: x {b0f[0]:.0f}-{b1f[0]:.0f}, y {b0f[1]:.0f}-{b1f[1]:.0f} (aire arriba {b0f[1]:.0f} · "
          f"abajo {banda_h - b1f[1]:.0f} hasta {banda_h})")
    if "flujo" in ven:
        quedan = [sp for _, sp in trazos_flujo if sp is not None]
        print(f"   flujo: {sum(sp is None for _, sp in trazos_flujo)} trazos parejos (llegan a la oreja en "
              f"{ven['flujo'][0] + FLUJO_LLEGA * (ven['flujo'][1] - ven['flujo'][0]):.2f}s) · color #{a.color_flujo.lstrip('#')}" +
              (f" · seco: {len(quedan)} últimos quedan en {', '.join(f'{x:.0%}' for x in quedan)} del conducto "
               f"(tramo SECO {max(quedan, default=0):.0%} → oreja)" if "seco" in ven else ""))
    print(f"   franja visible del clip: filas {vis[0]}-{vis[1]} (costura {a.costura}, fundido {a.fundido}) · dibujo "
          f"{s_fin * wh_fin[0]:.0f}×{s_fin * wh_fin[1]:.0f} px sin zoom · {len(gotas_s) if 'gotas' in ven else 0} gotas · "
          f"encuadre {a.encuadre}: " + " → ".join(f"{t0:.2f}s ×{s / s_fin:.2f}" for t0, s, _ in estados))
    if a.hasta and a.hasta > dur + 1e-6: print(f"   ⚠ --hasta {a.hasta} > clip {dur:.2f}s: split_aroll lo ESTIRARÍA → subir --dur")
    plano = {"t0": 0.0, "t1": round(a.hasta or dur, 3), "modo": "split", "orden": "clip_arriba",
             "clip": str(outp.resolve()).replace("\\", "/"), "in": 0, "franja_y": fy, "delta": "auto"}
    print(f'   split.json → "costura_y": {a.costura}, "fundido": {a.fundido}, plano: {json.dumps(plano, ensure_ascii=False)}')

    if a.tira or a.cuadros:
        ts = [float(x) for x in a.tira_t.split(",")] if a.tira_t else \
            sorted({round(t1, 2) for _, _, t1 in items} | {round(dur - 0.05, 2)})
        tiles = []
        for t in ts:
            im = cuadro(t)[vis[0]:vis[1]]
            if a.cuadros:
                Path(a.cuadros).mkdir(parents=True, exist_ok=True)
                cv2.imwrite(str(Path(a.cuadros) / f"pizarra_t{t:05.2f}.png"), cv2.cvtColor(im, cv2.COLOR_RGB2BGR))
            sm = cv2.resize(im, (360, int(360 * im.shape[0] / W)), interpolation=cv2.INTER_AREA)
            lab = np.full((44, 360, 3), 30, np.uint8)
            cv2.putText(lab, f"cuadro {int(round(t * FPS))}  t={t:.2f}s", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.75,
                        (255, 255, 255), 2, cv2.LINE_AA)
            tiles.append(np.vstack([lab, sm, np.full((6, 360, 3), 255, np.uint8)]))
        if a.tira:
            sep = np.full((tiles[0].shape[0], 6, 3), 255, np.uint8)
            fila = np.hstack([x for tl in tiles for x in (tl, sep)][:-1])
            Path(a.tira).parent.mkdir(parents=True, exist_ok=True)
            cv2.imwrite(str(a.tira), cv2.cvtColor(fila, cv2.COLOR_RGB2BGR))
            print(f"   tira -> {a.tira} ({len(ts)} cuadros: {', '.join(f'{t:.2f}' for t in ts)})")


if __name__ == "__main__":
    sys.exit(main())
