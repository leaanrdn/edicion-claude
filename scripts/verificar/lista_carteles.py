"""lista_carteles.py — lista ordenada de TODO el texto quemado de una pieza (subtítulo + destacados) con su y de centro,
y el SALTO VERTICAL entre carteles consecutivos (Leandro 02-10, FOUNDER-R3-GOTAS ad1: «el texto cambia de posición y
marea»: UNA zona de lectura por tramo; dos carteles consecutivos <2 s no difieren > 150 px de centro vertical).

    python scripts/verificar/lista_carteles.py <edit/> [--max 150] [--out <log.txt>] [--modos 5.833,37.2,44.567]

Lee `master.ass` (subtítulo, capa 1; destacados no-detrás, estilo Preset) y `presets_detras.ass`. y de centro ≈ y de
la línea de base (\\an2) − 0,6·fs. Los saltos que cruzan un instante de `--modos` (cambio de modo) no cuentan.
Rojo (exit 1) = hay saltos > max dentro de un mismo modo.
"""
import re, sys
from pathlib import Path

E = Path(sys.argv[1])
MAX = float(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 150.0
MODOS = [float(x) for x in sys.argv[sys.argv.index("--modos") + 1].split(",")] if "--modos" in sys.argv else []
OUT = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else None


def seg(s):
    h, m, x = s.split(":"); return int(h) * 3600 + int(m) * 60 + float(x)


ev = []
for fn in ("master.ass", "presets_detras.ass"):
    p = E / fn
    if not p.exists(): continue
    for l in p.read_text(encoding="utf-8", errors="replace").splitlines():
        if not l.startswith("Dialogue:"): continue
        c = l.split(",", 8)   # los .ass de subs.py llevan 8 campos antes del texto (name,ml,mr,mv; sin «effect»)
        c.append(c[8])
        pos = re.search(r"\\pos\(([\d.]+),([\d.]+)\)", c[9])
        if not pos: continue
        capa = int(c[0].split(":")[1]); estilo = c[3]
        if estilo == "Sub" and capa != 1: continue          # capa 0 = sombra del subtítulo
        fs = re.search(r"\\fs([\d.]+)", c[9]); fs = float(fs.group(1)) if fs else 134.0
        txt = re.sub(r"\{[^}]*\}", "", c[9]).replace("\\N", " ").strip()
        if not txt: continue
        yc = float(pos.group(2)) - 0.6 * fs
        ev.append([seg(c[1]), seg(c[2]), "subtítulo" if estilo == "Sub" else "destacado" + (" (detrás)" if fn.startswith("presets_detras") else ""),
                   round(yc), txt])
ev.sort()
# une cuadros contiguos del mismo texto/capa/y (la animación del preset son muchos eventos de 0,03 s)
car = []
for e in ev:
    for c in car:
        if c[2] == e[2] and c[4] == e[4] and abs(c[3] - e[3]) < 3 and e[0] - c[1] < 0.12:
            c[1] = max(c[1], e[1]); break
    else:
        car.append(list(e))
car.sort()
lin, malos, prev, mx = [], 0, None, 0
for c in car:
    salto = ""
    if prev is not None and c[0] - prev[1] < 2.0 and abs(c[3] - prev[3]) > 0:
        cruza = any(prev[0] < m <= c[0] + 0.05 for m in MODOS)
        d = abs(c[3] - prev[3])
        if not cruza:
            mx = max(mx, d)
            if d > MAX: malos += 1
        salto = f"{d:+d}".replace("+", "") + ("  !!" if (d > MAX and not cruza) else "  (cambio de modo)" if cruza else "")
    lin.append(f"{c[0]:6.2f}-{c[1]:6.2f}  y {c[3]:4d}  {c[2]:18s} {c[4][:46]:46s} {salto}")
    prev = c
res = f"== lista_carteles · {len(car)} carteles · salto máx. dentro de un mismo modo {mx:.0f} px · {malos} > {MAX:.0f} px"
txt = "\n".join([res] + lin)
print(txt)
if OUT: OUT.write_text(txt, encoding="utf-8")
sys.exit(1 if malos else 0)
