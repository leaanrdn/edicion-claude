# -*- coding: utf-8 -*-
"""costura_degrade.py — GATE: la unión de una PANTALLA DIVIDIDA, ¿es un DEGRADÉ (merge) o un corte recto?

    python scripts/verificar/costura_degrade.py FOUNDER/FOUNDER-R4-MADRE ad1 [ad2 …] [--video <entregable>]

Leandro 07-10 (en mayúsculas, y «VIENES OLVIDANDO MUCHÍSIMO: EL BLUR/DEGRADÉ/MERGE»): «LAS PANTALLAS DIVIDIDAS SIEMPRE
CON EL CORTE ENTRE AMBOS ENCUADRES QUE SEA DEGRADADO/MERGE». Medido: los splits de R4-MADRE/SUSC salieron con salto de
brillo 53-83 entre filas en y=1055 (corte recto, `vstack`); con degradé 7-20 y sin pico en la costura.
Cómo mide: de cada tramo de split (`edit/split.json` planos «split»; `edit/compose.json` inserts con `zona` = franja de
abajo a todo el ancho) toma hasta 4 cuadros del ENTREGABLE, mira las filas `costura ± 150` (ancho reducido a 270) y
calcula el salto medio fila-a-fila. ROJO si en `costura ± 6` hay un pico ≥ 30 y ≥ 4 × la mediana de las filas vecinas
(eso es un borde recto que atraviesa todo el ancho; un degradé reparte el cambio en ~130 filas). Sale 1 si hay rojo.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
DL = Path(__file__).resolve().parents[3]
W, H, FPS, ANCHO = 1080, 1920, 30, 270
VENT = 150


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def ventanas(e):
    out = []
    s = e / "split.json"
    if s.exists():
        S = json.loads(s.read_text(encoding="utf-8"))
        cy = int(S.get("costura_y", 1056))
        out += [(p["t0"], p["t1"], cy) for p in S.get("planos", []) if p.get("modo", "split") == "split"]
    c = e / "compose.json"
    if c.exists():
        for it in json.loads(c.read_text(encoding="utf-8")).get("inserts", []):
            z = it.get("zona")
            if z and z[2] == W and z[1] > 0 and z[1] + z[3] >= H:
                out.append((it["t0"], it["t1"], int(z[1])))
    return sorted(out)


def filas(video, t, cy):
    y0 = max(0, cy - VENT)
    hh = min(H, cy + VENT) - y0
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1",
                          "-vf", f"crop={W}:{hh}:0:{y0},scale={ANCHO}:{hh},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True).stdout
    if len(raw) < ANCHO * hh:
        return None, y0
    return np.frombuffer(raw[:ANCHO * hh], np.uint8).reshape(hh, ANCHO).astype(np.int16), y0


def revisar(proy, ad, video=None):
    e = proy / ad / "edit"
    from _ruta import entregable_proy
    video = Path(video) if video else entregable_proy(proy, ad)
    vs = ventanas(e)
    if not vs:
        print(f"== {ad}: sin pantalla dividida"); return 0
    if not video.exists():
        # 24-10 (X10): con pantalla dividida y sin entregable NO se midió nada: NO VERIFICADO = rojo (rc 1), como `bordes_broll` (07-10);
        # antes `return 0` = verde sin haber mirado.
        print(f"== {ad}: !! NO VERIFICADO — falta el entregable {video} (hay {len(vs)} tramo(s) de split sin medir)"); return 1
    rojos = []
    for a, b, cy in vs:
        ts = np.linspace(a + 0.1, b - 0.1, num=max(1, min(4, int((b - a) / 0.8))))
        perf = []
        for t in ts:
            F, y0 = filas(video, float(t), cy)
            if F is None:
                continue
            perf.append(np.abs(np.diff(F, axis=0)).mean(axis=1))
        if not perf:
            continue
        p = np.median(np.array(perf), axis=0)
        k = cy - y0                       # índice de la costura en el perfil
        cerca = p[max(0, k - 6):k + 7]
        pico = float(cerca.max()) if len(cerca) else 0.0
        vecinos = np.concatenate([p[:max(0, k - 20)], p[k + 21:]])
        base = float(np.median(vecinos)) if len(vecinos) else 1.0
        # umbral medido 07-10: cortes RECTOS (SUSC ad2/ad3) dan picos 50-85; con degradé 4-19 (el contenido del b-roll
        # cerca de la costura puede dar 13-19). Margen limpio entre 20 y 50.
        recto = pico >= 30 and pico >= 4 * max(base, 1.0)
        estado = "ROJO corte RECTO" if recto else "degradé"
        print(f"   {a:6.2f}-{b:6.2f}s  costura y={cy}  pico {pico:5.1f} · vecinos {base:4.1f}  → {estado}")
        if recto:
            rojos.append((a, b))
    print(f"== {ad}: {len(vs)} tramo(s) de split · " + (f"!! {len(rojos)} con CORTE RECTO" if rojos else "verde — todo en degradé"))
    return len(rojos)


def main():
    vid = sys.argv[sys.argv.index("--video") + 1] if "--video" in sys.argv else None
    args = [a for a in sys.argv[1:] if not a.startswith("--") and a != vid]
    if len(args) < 2:
        sys.exit(__doc__)
    proy = _dlx(args[0], True).resolve()
    rojos = sum(revisar(proy, ad, vid) for ad in args[1:])
    sys.exit(1 if rojos else 0)


if __name__ == "__main__":
    main()
