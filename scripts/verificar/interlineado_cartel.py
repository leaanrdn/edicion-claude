"""interlineado_cartel.py (22-10, Leandro: «los renglones siempre deben estar juntos») — gate del cartel RENDERIZADO.

Mide en el PNG del cartel (`edit/final_txt*.png`, sin la sombra) las bandas de tinta por renglón y el HUECO de tinta entre
renglones. ROJO si:
  · hueco > TOPE_HUECO x altura de la letra base (el renglón siguiente quedó «separado»; causa típica: una palabra
    agrandada con --palabras-estilo empujaba el interlineado), o
  · con >=3 renglones, el hueco mayor > TOPE_PAREJO x el menor (huecos desparejos).
Altura de letra base = la banda MÁS BAJA (un renglón con una palabra agrandada es más alto, no cuenta).
Uso:  interlineado_cartel.py <T> <pieza>        (todos los edit/final_txt*.png; salvo _fNN y _fN = fases)
      interlineado_cartel.py --png <ruta.png>
Medido el 22-10 en carteles aprobados (H46 ad1/ad3/ad7/ad8, H36 ad1/ad3): ver _RECETAS.md.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

TOPE_HUECO = 1.1     # medido 22-10: carteles OK (H36 ad2-10, H46 ad4/ad6/ad8) 0,33-0,85 x base; con palabra agrandada
                     # y bug: ad3 1,28 · ad7 1,76 · ad9-v3 2,30. Tope 1,1 (deja pasar ad5 H46 = 1,02, con tilde)
TOPE_PAREJO = 0.8    # con >=3 renglones: (hueco mayor - menor) <= 0,8 x base (OK medidos: <=0,5)


def bandas(png, n_reng=None):
    a = np.array(Image.open(png).convert("RGBA")).astype(int)
    op = a[..., 3] > 200
    if op.mean() > 0.40:                       # cartel con caja: tinta = lo que NO es el color de la caja
        cols, cnt = np.unique(a[op][:, :3], axis=0, return_counts=True)
        caja = cols[cnt.argmax()]
        tinta = op & (np.abs(a[..., :3] - caja).sum(axis=2) > 120)
    else:                                      # sin caja: letra clara u de color (la sombra es oscura)
        tinta = op & (a[..., :3].max(axis=2) > 170)
    filas = tinta.sum(axis=1) >= 2
    out, y = [], 0
    while y < len(filas):
        if filas[y]:
            s = y
            while y < len(filas) and filas[y]:
                y += 1
            out.append((s, y - 1))
        y += 1
    # tildes/puntos: fusionar los huecos más chicos hasta quedar con el n.º REAL de renglones (sidecar .json);
    # sin sidecar: huecos < 12 px
    fus = list(out)
    while len(fus) > 1:
        hs = [fus[i + 1][0] - fus[i][1] - 1 for i in range(len(fus) - 1)]
        i = hs.index(min(hs))
        if (n_reng and len(fus) > n_reng) or (not n_reng and hs[i] < 12):
            fus[i:i + 2] = [(fus[i][0], fus[i + 1][1])]
        else:
            break
    return fus


def _sidecar(png):
    import json
    j = Path(png).with_suffix(".json")
    try:
        return json.loads(j.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}


def evaluar(png):
    sc = _sidecar(png)
    if sc.get("estilo") == "renglon":   # 2 tamaños a propósito (RG_GAP): no aplica
        return dict(png=str(png), renglones=2, ok=True, huecos=[], base=None, motivo="estilo renglon (n/a)")
    b = bandas(png, sc.get("renglones"))
    if len(b) < 2:
        return dict(png=str(png), renglones=len(b), ok=True, huecos=[], base=None, motivo="1 renglón")
    alt = [e - s + 1 for s, e in b]
    base = sorted(alt)[(len(alt) - 1) // 2]   # mediana baja: un renglón con palabra agrandada es más alto y no cuenta
    huecos = [b[i + 1][0] - b[i][1] - 1 for i in range(len(b) - 1)]
    mot = []
    if max(huecos) > TOPE_HUECO * base:
        mot.append(f"hueco {max(huecos)} px > {TOPE_HUECO}x letra base ({base} px)")
    if len(huecos) >= 2 and max(huecos) - min(huecos) > TOPE_PAREJO * base:   # tildes (Í, Á) mueven el hueco hasta ~0,5 x base
        mot.append(f"huecos desparejos {huecos}")
    return dict(png=str(png), renglones=len(b), ok=not mot, huecos=huecos, base=base,
                ratio=round(max(huecos) / base, 2), motivo="; ".join(mot))


def main():
    a = sys.argv[1:]
    if a and a[0] == "--png":
        pngs = [Path(a[1])]
    else:
        here = Path(__file__).resolve()
        sys.path.insert(0, str(here.parents[1] / "estado"))
        import pieza_info as PI
        ed = PI.Pieza(a[0], a[1]).ed
        pngs = sorted(p for p in ed.glob("final_txt*.png")
                      if not __import__("re").search(r"_f\d+\.png$", p.name) and not __import__("re").search(r"_\d+_f\d+\.png$", p.name))
    rojo = False
    for p in pngs:
        r = evaluar(p)
        rojo |= not r["ok"]
        print(("OK   " if r["ok"] else "ROJO ") + f"{Path(r['png']).name}: renglones={r['renglones']} huecos={r['huecos']} base={r['base']} "
              f"ratio={r.get('ratio')} {r['motivo']}")
    if not pngs:
        print("sin final_txt*.png (nada que medir)")
    sys.exit(1 if rojo else 0)


if __name__ == "__main__":
    main()
