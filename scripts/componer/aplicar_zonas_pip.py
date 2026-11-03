"""aplicar_zonas_pip.py — aplica TODAS las zonas de `zonas_sub.json` al `master.ass` en UN pase.

Nació el 2026-09-25 (auditoría FOUNDER ALEJO): `hook_pip_founder.py` ahora deriva el `mv` de cada
tramo por su MODO ("pip" -> centrado y=960 · "full"/"orig" -> abajo y=1400, ver la nota junto a
`Y_POR_MODO` en ese script) y lo deja escrito en `<pip>/zonas_sub.json` = [[t0,t1,y], ...]. Este
script es el equivalente en LOTE de `subs_zona.py` (que mueve una sola ventana y re-quema cada
vez, caro si hay 4-5 tramos): edita TODAS las líneas del `master.ass` en una pasada y re-quema
UNA sola vez.

    python scripts/componer/aplicar_zonas_pip.py <adhN/pip>

Requiere que `subs.py <adhN/pip/job.json>` ya haya corrido (regenera `master.ass` desde cero).

⛔ **CHUNK-AWARE, no por línea** (2026-09-25, la «mancha»): cada bloque de texto que quema `subs.py`
son VARIAS líneas .ass — la SILUETA (layer 0, 3 copias con el `start` del CHUNK entero) y el
KARAOKE (layer 1, una línea POR PALABRA, con su propio `start` más tardío). Decidir la zona
mirando el `start` de CADA línea por separado (como hacía la v1 de este script y `subs_zona.py`)
puede partir un mismo chunk en dos zonas cuando un límite de tramo cae ENTRE el start del chunk y
el start de una palabra suya: la silueta queda de un lado y el relleno de color del karaoke del
otro — la silueta (negra, difusa, 3 capas) queda flotando sola en la posición vieja, con la forma
del texto adentro pero sin el color, y el texto correcto aparece más abajo/arriba en la posición
nueva. Es EXACTAMENTE la «franja negra difusa con el texto borroso» que reportó Leandro (medido:
5 de 7 hooks lo tenían, `IMPREVISTOS.md`). Fix: agrupar por CHUNK (usando el `start` más TEMPRANO
entre todas las líneas que comparten texto de chunk — layer 0 lo da directo) y decidir la zona con
ESE tiempo para TODAS las líneas del chunk, silueta y karaoke por igual, nunca por línea.
"""
import json, math, re, subprocess, sys
from pathlib import Path

EDIT = Path(sys.argv[1]).resolve()
zonas = json.load(open(EDIT / "zonas_sub.json", encoding="utf-8"))
ass = EDIT / "master.ass"
L = ass.read_text(encoding="utf-8").splitlines()


def seg(s):
    h, m, x = s.split(":")
    return int(h) * 3600 + int(m) * 60 + float(x)


def parse_dialogue(l):
    parts = l.split(",", 9)
    layer = int(parts[0].split(":")[1].strip())
    st, en = seg(parts[1]), seg(parts[2])
    return layer, st, en


idxs = [i for i, l in enumerate(L) if l.startswith("Dialogue:")]
# chunk_start[i] = el start MÁS TEMPRANO entre las líneas layer-0 (silueta, timing de chunk
# completo) que solapan la línea i; si no hay ninguna (no debería pasar: toda línea karaoke vive
# dentro de un chunk con silueta), usa su propio start.
l0 = [(i,) + parse_dialogue(L[i]) for i in idxs if parse_dialogue(L[i])[0] == 0]
chunk_start = {}
for i in idxs:
    layer, st, en = parse_dialogue(L[i])
    best = st
    for (j, jl, jst, jen) in l0:
        if jst < en and jen > st:  # se solapan
            best = min(best, jst)
    chunk_start[i] = best

# ⛔⛔ 27-09 (Leandro: «JAMÁS el subtítulo debe tapar la cabeza y cuello… en lejo4 se te coló feo»):
# decidir por el start del chunk dejaba DOS huecos, medidos con `scripts/verificar/sub_vs_cabeza_pip.py`
# en lejo4 (13 cuadros = 1,3 s con el sub sobre la cara):
#   (1) la tolerancia ±20 ms mandaba a la zona ANTERIOR un chunk que arranca justo en el límite
#       (2,47 s contra límite 2,468 → quedó en y=1400 con Alejo ya en PIP: sub sobre su cara);
#   (2) un chunk que CRUZA el cambio de modo seguía entero en la posición vieja.
# Ahora cada línea se PARTE en los límites de zona que caen dentro de ella y cada pedazo toma el `y`
# de la zona de su PUNTO MEDIO. Sin `\k` en el .ass (el karaoke es una línea por palabra), partir por
# tiempo es seguro; silueta y karaoke se parten en el mismo instante → no reaparece la «mancha».
def ts(x):
    # ⛔ 27-09 (medido en adh4, t1=7.033333 = cuadro 211 exacto): el .ass sólo guarda CENTISEGUNDOS,
    # y 1/30 s no entra parejo en 2 decimales (211/30=7.0333…) — `round(x*100)` daba 703 ("07.03"),
    # que el burn de subs lee como floor(7.03·30)=floor(210.9)=CUADRO 210, uno ANTES del 211 que en
    # realidad es. El límite de zona (que SÍ cae en un cuadro exacto, por `alinear_modos_a_subs.py`)
    # perdía su cuadro exacto al pasar por acá, reabriendo el mismo choque sub/cabeza que este script
    # existe para cerrar. Fix: CEIL en vez de ROUND — para cualquier cuadro entero F, escribir
    # ceil(F/30·100) siempre cae en el rango de centisegundos que floorea de vuelta a F (el rango
    # tiene ancho 10/3 cs, ceil nunca se pasa). Para un tiempo que YA es centisegundo exacto (los
    # chunks de `subs.py`, siempre `x·100` entero) da el mismo valor que antes — sólo cambia los
    # límites de zona inyectados por este script.
    cs = math.ceil(x * 100 - 1e-6)
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def zona(t):
    """(y, escala %|None) de la zona que contiene t. Zona = [t0, t1, y] o [t0, t1, y, escala] (27-09:
    `sub_escala` por tramo en compose.json, ver hook_pip_founder.py)."""
    for z in zonas:
        if z[0] <= t < z[1]:
            return z[2], (z[3] if len(z) > 3 else None)
    z = zonas[-1] if t >= zonas[-1][1] else zonas[0]
    return z[2], (z[3] if len(z) > 3 else None)


# ⛔ 27-09 (medido en adh4, junto con el fix de `ts()` de arriba): el `round(t,2)` de acá le hacía
# perder la precisión de cuadro exacto a un límite como 7.033333333… ANTES de llegar a `ts()`
# (quedaba en 7.03, ya sin remedio) — sin el round, `ts()` recibe el float completo y sí puede
# elegir el centisegundo que floorea al cuadro correcto.
# F1-b (03-11, «la regla vive en la herramienta»): el `y` de cada zona viene de `Y_POR_MODO` (hook_pip_founder, a ojo). Antes de
# aplicarlo se mide la cabeza+cuello del pip en su MATTE (scripts/comun/zonas.py, la MISMA medida que sub_vs_cabeza_pip) y, si el sub
# (\an2: `y` = su borde de abajo) quedaría a < MARGEN_PIP, se corre al lado con más aire PEGADO a cabeza+cuello (zonas.zona_sub).
# Nunca se achica el pip (gate no declarable). Sin compose.json / matte: como antes.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import zonas as Z  # noqa: E402


def _alto_sub():
    fs = next((float(l.split(",")[2]) for l in L if l.startswith("Style: Sub,")), 70.0)
    nl = max([l.count(r"\N") + 1 for l in L if l.startswith("Dialogue:")] or [1])
    return int(round(min(nl, 2) * fs * 1.25))


_mattes, _alto = Z.pips_con_matte(EDIT), _alto_sub()
for z in zonas:
    t0z, t1z, yz = float(z[0]), float(z[1]), int(z[2])
    cajas = [c for q in _mattes if float(q["t0"]) < t1z and float(q["t1"]) > t0z
             for t in (t0z + 0.05, (t0z + t1z) / 2, t1z - 0.05) if float(q["t0"]) <= t <= float(q["t1"])
             for c in [Z.cabeza_cuello_matte(EDIT, q, t)] if c]
    if not cajas:
        continue
    pelo, cuello = min(c[1] for c in cajas), max(c[3] for c in cajas)
    if min(Z.holgura((0, yz - _alto, Z.W, yz), (0, c[1], Z.W, c[3])) for c in cajas) >= Z.MARGEN_PIP:
        continue
    lado, _top, bot = Z.zona_sub(pelo, cuello, _alto, "auto", gap=Z.MARGEN_PIP)
    if bot is None:
        print(f"   !! zona {t0z:.2f}-{t1z:.2f}: el sub no entra ni arriba ni abajo de cabeza+cuello ({pelo}-{cuello}) → sub_vs_cabeza_pip avisará")
        continue
    print(f"   zona {t0z:.2f}-{t1z:.2f}: y {yz} pisaba cabeza+cuello del pip ({pelo}-{cuello}) → y {bot} ({lado}, pegado a {Z.MARGEN_PIP} px)")
    z[2] = bot

lim = sorted({t for z in zonas for t in z[:2]})
out, n = [], 0
for i, l in enumerate(L):
    if not l.startswith("Dialogue:"):
        out.append(l)
        continue
    # ⛔ 27-09: subs.py escribe Dialogue con UN solo campo vacío entre MarginR y el texto
    # ("Sub,,0,0,,{...}" -> Layer,Start,End,Style,Name,MarginL,MarginR,(Effect/MarginV fundidos),Text
    # = 9 campos, 8 comas), no el estándar de 10 campos/9 comas. split(",",9) comía la coma DE
    # ADENTRO de "\pos(540,1030)" como si fuera el separador del campo Text, dejando el texto en
    # p[9]="1030)\bord..." SIN el "\pos(" -> la regex de abajo nunca matcheaba y el `y` de zona
    # jamás se aplicaba (las 78 líneas quedaban en el y crudo de subs.py, 1030, sin importar la
    # zona). Medido en adh1: los 78 Dialogue del master.ass tenían pos(540,1030) literal, 0 en
    # pos(...,1400) y 0 en pos(...,960) pese al "OK: 78 líneas repartidas". Fix: split(",",8) para
    # que el campo de texto sea p[8], como realmente lo escribe subs.py.
    parts = l.split(",", 8)
    st, en = seg(parts[1]), seg(parts[2])
    cortes = [st] + [b for b in lim if st + 0.005 < b < en - 0.005] + [en]
    for a, b in zip(cortes, cortes[1:]):
        y, esc = zona((a + b) / 2)
        p = list(parts)
        p[1], p[2] = ts(a), ts(b)
        txt = re.sub(r"\\fsc[xy]\d+(\.\d+)?", "", p[8]) if esc else p[8]   # idempotente
        extra = f"\\fscx{esc}\\fscy{esc}" if esc else ""
        p[8] = re.sub(r"\\pos\((\d+),\d+\)", lambda m: f"\\pos({m.group(1)},{int(y)}){extra}", txt)
        out.append(",".join(p))
        n += 1
L = out

ass.write_text("\n".join(L), encoding="utf-8")
assp = ass.as_posix().replace(":", "\\:")
fd = (EDIT / "fonts").as_posix().replace(":", "\\:")
r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(EDIT / "av_nosubs.mp4"), "-vf",
                    f"subtitles='{assp}':fontsdir='{fd}'", "-c:v", "libx264", "-crf", "18",
                    "-preset", "medium", "-c:a", "copy", str(EDIT / "final.mp4")],
                   capture_output=True, text=True)
if r.returncode:
    sys.exit(r.stderr[-2000:])
print(f"OK: {n} lineas repartidas en {len(zonas)} zonas -> final.mp4 re-quemado")
