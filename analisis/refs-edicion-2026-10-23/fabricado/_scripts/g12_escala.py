"""ESCALA v2 (G1, 23-10): replica v04 29,5-32,6 s sobre clip D (ad1/03.mp4), sub ARRIBA de la cabeza, SECO (0 cuadros), posición fija.
Ref medida: Poppins Bold 55 px, blanco; énfasis celeste (212,246,244): tipo 1 «su atención» = última palabra ×1,25 (misma línea base);
tipo 2 «vídeos virales» = bloque entero celeste a tamaño normal; tipo 3 «sígueme» = una palabra sola ×1,6 blanca.
Todo bloque entra y sale en el mismo cuadro; baseline fija ≈ 75 px sobre el pelo; un jump cut (ref 30,50) en una pausa + escala 1,08 -> 1,0."""
import sys, time, json
sys.path.insert(0, "C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts")
from g1_lib import *

SRC = D + "FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1/03.mp4"
OUT = D + "EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/ESCALA/nuestro.mp4"
T0, DUR = 7.0, 5.85   # g10: termina en el silencio tras «lengua.» (12,72-13,06); antes 6,2 cortaba la «Y no,» siguiente
BL = (255, 255, 249)
CE = (212, 246, 244)
S = 55
CORTES = [(250 / 30, 254 / 30)]  # pausa «fácil,»(8,26) -> «son»(8,50)
HAIR = 472  # pelo medido en el clip D (sin zoom)
f1, f125, f16 = font(S), font(int(round(S * 1.25))), font(int(round(S * 1.6)))
# (desde, hasta, runs[(texto, fuente, color)])
B = [(7.28, 8.30, [("y se toma muy fácil", f1, BL)]),     # g12: sin «,» ni «.» al final (las refs no los muestran)
     (8.50, 9.22, [("son ", f1, BL), ("15 gotas", f125, CE)]),
     (9.22, 9.76, [("a la mañana", f1, BL)]),
     (9.76, 10.72, [("y 15 gotas", f1, CE)]),
     (10.72, 11.30, [("a la noche", f1, BL)]),
     (11.68, 12.34, [("debajo de la", f1, BL)]),
     (12.34, 12.92, [("lengua", f16, BL)])]
LOG = []
_c = {}


def bloque(runs):
    k = tuple((t, f.size, c) for t, f, c in runs)
    if k not in _c:
        asc = max(f.getmetrics()[0] for _, f, _ in runs)
        _c[k] = (render_lines([runs], 80), 40 + asc)
    return _c[k]


def frames():
    for t, fr in frames_con_cortes(SRC, T0, DUR, CORTES):
        s = 1.08 if t < CORTES[0][0] else 1.0
        fr = zoom_en(fr, s, 540, 900)
        base = 900 + (HAIR - 900) * s - 75
        n = len(LOG)
        for a, b, runs in B:
            if a - 1e-6 <= t < b - 1e-6:
                im, bi = bloque(runs)
                x, y = 540 - im.width / 2, base - bi
                bb = im.split()[3].point(lambda v: 255 if v > 200 else 0).getbbox()
                fr = comp(fr, im, x, y)
                LOG.append((round(t, 3), int(x + bb[0]), int(x + bb[2]), int(y + bb[1]), int(y + bb[3]), s, "".join(r[0] for r in runs)))
        if len(LOG) == n:
            LOG.append((round(t, 3), None, None, None, None, s, ""))
        yield fr


if __name__ == "__main__":
    t = time.time()
    write_cortes(frames(), OUT, SRC, T0, DUR, CORTES)
    print("render s", round(time.time() - t, 1), "cuadros", len(LOG))
    json.dump(LOG, open(OUT.replace("nuestro.mp4", "g1_log.json"), "w"))
    json.dump({"nombre": "ESCALA", "ref": "v04", "t0": 29.5, "t1": 32.6, "palabra": "15 gotas (×1,25) / sígueme (×1,6)",
               "t_palabra_nuestro": round(8.58 - T0 - 4 / 30, 2)}, open(OUT.replace("nuestro.mp4", "par.json"), "w"), ensure_ascii=False)
