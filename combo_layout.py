# -*- coding: utf-8 -*-
"""combo_layout.py — del FRAGMENTO propuesto a la composición: arma el spec que come `combo.py`.

Cierra el circuito: `suggest_combos.py` dice QUÉ fragmento, esto dice CÓMO se compone, `combo.py`
lo quema. Las tres decisiones salen del catálogo, no de mi gusto:

  · **el tiempo de entrada de cada línea es el de SUS palabras**. El combo se arma al ritmo de lo
    que la persona dice — en C01 las entradas son 0,10 / 0,60 / 0,90 / 1,50 sobre un fragmento de
    2,10 s, que es la cadencia hablada. No se reparten parejo.
  · **el ancho de la caja sale de los caracteres** (medido en C01: 6 car → 0,43 · 9 → 0,65 ·
    11 → 0,745, o sea ~0,068 por carácter), y de ahí `combo.py` deduce el cuerpo. La palabra
    subordinada (`your`, `the`, `a`) va más chica a propósito, como el `YOUR` de la referencia.
  · **la composición es zigzag o escalera, nunca centrada**: escalera para el bloque único
    (cada línea arranca más a la izquierda), zigzag para dos bloques en diagonal opuesta.

    python combo_layout.py <transcript.json> <combos_plan.json> <i> <salida.json> [--cabeza 0.50]
"""
import argparse, json, re, sys
from pathlib import Path
from PIL import ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts"))
from comun.ancla import es_ancla  # noqa: E402  (12-11: UNA regla del ancla, H74 ad3)
sys.stdout.reconfigure(encoding="utf-8")

SANS = r"C:\Users\user\Downloads\EdicionClaude\fonts\Montserrat\static\Montserrat-Bold.ttf"
W, H = 720, 1280
CHAR = 0.068                 # ancho de caja por carácter (medido en C01)
SUBORD = {"your", "the", "a", "of", "is", "it's", "and", "to", "for", "su", "el", "la", "de"}
MAX_CAR = 11                 # caracteres por línea (C01: WHAT'S 6 · COMPANY'S 9 · Superpower? 11)
ESCALERA = [0.20, 0.23, 0.18, 0.155, 0.13]      # las x medidas del hook
ZIG = [0.16, 0.16, 0.50, 0.14]                  # arriba-izq, arriba-izq, abajo-der, abajo-izq
UNICO = {"pregunta", "marca", "cierre"}          # bloque único en escalera
BLOQUE = [0.30, 0.28, 0.32, 0.29]                # C07: un solo bloque centrado-izquierda, sin zigzag
# ⚠ La composición se DERIVA de la familia, pero se puede pedir: el catálogo tiene combos de la
# misma familia compuestos distinto (C07 es bloque único y C08 escalera, y los dos cierran).
GUARD_SIG = 0.18   # s antes de la palabra siguiente en que muere el combo (mediana medida en v3;
                   # el rango real es 0,06-0,30). El cuadro se limpia para lo que se dice después.
SLIDE_DUR = 0.30   # el barrido del último elemento (igual que en combo.py)
SLIDE_MIN = 0.14   # piso: por debajo el barrido deja de leerse como barrido y parpadea
LAND_OFFSET = 0.05 # el slide aterriza este delta DESPUÉS del fin de la palabra (mediana v3: +0,06)


def lineas(ws):
    """Agrupa palabras en líneas de ≤MAX_CAR, y **la última palabra va sola**: es la que el combo
    remata y la que se lleva el slide."""
    out, cur = [], []
    for w in ws[:-1]:
        cand = cur + [w]
        if cur and len(" ".join(x["t"] for x in cand)) > MAX_CAR:
            out.append(cur); cur = [w]
        else:
            cur = cand
    if cur: out.append(cur)
    out.append([ws[-1]])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("transcript"); ap.add_argument("plan"); ap.add_argument("i", type=int)
    ap.add_argument("salida"); ap.add_argument("--cabeza", type=float, default=0.50)
    ap.add_argument("--marca", default="")
    ap.add_argument("--composicion", choices=["escalera", "zigzag", "bloque"], default=None,
                    help="pisa la que sale de la familia")
    ap.add_argument("--placa", default=None, help="color hex: el combo va sobre placa (habilita el tipeo)")
    ap.add_argument("--serif-todo", action="store_true", dest="serif_todo",
                    help="molde C05: TODOS los elementos en itálica serif con slide")
    a = ap.parse_args()

    Wds = json.load(open(a.transcript, encoding="utf-8"))
    Wds = Wds["words"] if isinstance(Wds, dict) else Wds
    P = json.load(open(a.plan, encoding="utf-8"))["plan"][a.i]
    marca = {x.strip().lower() for x in a.marca.split(",") if x.strip()}
    ws = [w for w in Wds if w["s"] >= P["t0"] - 0.05 and w["s"] < P["t1"] + 0.05]
    ws = [w for w in ws if w["t"].strip()]
    if not ws: sys.exit("el fragmento no tiene palabras")
    t0 = ws[0]["s"]

    ls = lineas(ws)
    # ⛔ TOPE DE LÍNEAS. Medido en v3: los combos van de 2 a 9 palabras y ninguno pasa de 5 bloques.
    # Con 6 líneas el combo deja de leerse como combo —se vuelve un párrafo que tapa la mitad de
    # abajo del cuadro, sin zigzag ni escalera posible— y encima empuja el último elemento fuera
    # de la zona segura. Si salta, el fragmento es muy largo: se parte en dos combos.
    if len(ls) > 5:
        sys.exit(f"!! el fragmento da {len(ls)} líneas ({len(ws)} palabras) y el tope son 5: "
                 f"eso no es un combo, es un párrafo. Partilo en dos, o quedate con el núcleo.\n"
                 f"   «{' '.join(w['t'] for w in ws)}»")
    els, y = [], a.cabeza
    for k, ln in enumerate(ls):
        txt = " ".join(x["t"] for x in ln).strip(" ,")
        ultima = (k == len(ls) - 1)
        # la itálica serif es SIEMPRE la palabra de marca — si no la hay, la última barre en sans
        es_marca = bool(marca & {re.sub(r'[^\w]', '', x['t'].lower()) for x in ln})
        rol = ("serif" if a.serif_todo else
               "serif" if (ultima and (es_marca or P["familia"] == "marca")) else "sans")
        txt_final = txt if rol == "serif" else txt.upper()
        sub = len(ln) == 1 and ln[0]["t"].lower().strip(",.") in SUBORD
        anch = min(0.86, len(txt_final) * CHAR * (0.75 if sub else 1.0))
        comp = a.composicion or ("escalera" if P["familia"] in UNICO else "zigzag")
        tabla = {"escalera": ESCALERA, "zigzag": ZIG, "bloque": BLOQUE}[comp]
        x = tabla[min(k, len(tabla)-1)]
        x = min(x, 0.97 - anch)
        f = ImageFont.truetype(SANS, 100)
        b = f.getbbox(txt_final)
        alto = ((b[3]-b[1]) / (b[2]-b[0] or 1)) * (anch * W) / H if b[2] > b[0] else 0.05
        els.append({"txt": txt_final, "rol": rol, "x": round(x, 3), "x2": round(x + anch, 3),
                    "y": round(y, 3), "y2": round(y + alto, 3),
                    # ABSOLUTO respecto del video: el elemento entra cuando se dicen SUS palabras
                    "t": round(ln[0]["s"], 2),
                    "anim": "slide" if (ultima or rol == "serif") else "pop",
                    "_fin": ln[-1]["e"]})
        y += alto * 1.30
    if y > 0.97:
        print(f"  ⚠ el combo llega a y={y:.2f}: no entra debajo del mentón. "
              f"Menos líneas, o el fragmento es muy largo para un combo.")

    # ⛔ EL OUT SE ANCLA A LA PALABRA SIGUIENTE, no al fragmento (Leandro, 2026-08-25).
    # Medido en v3: los 7 combos con palabra detrás salen 0,06-0,30 s antes de que ésta arranque
    # (mediana 0,18), y cuatro mueren incluso antes de que termine su propia última palabra.
    # …y el ancla `Corte` NO cuenta como palabra siguiente: es un marcador de fin, no contenido
    # ([[corte-ancla-recorte]]). Si lo único que viene después es el ancla, no hay nada que
    # dejar limpio y el combo llega al final del fragmento.
    # 12-11: QUÉ es ancla = `scripts/comun/ancla.py` (antes un set propio: «cortó» contaba en cualquier lado).
    sig = next((w for k, w in enumerate(Wds) if w["s"] > ws[-1]["s"] + 0.01
                and not es_ancla(Wds, k)), None)
    hasta = round(sig["s"] - GUARD_SIG, 2) if sig else None
    # ⛔ EL BARRIDO ATERRIZA CUANDO LA PALABRA TERMINA DE DECIRSE (Leandro, 2026-08-25:
    # *«la última palabra tiene una animación muy larga, al llegar ya terminó la palabra»*).
    # Yo lo ARRANCABA en el inicio de la palabra, así que con 0,30 s de barrido aterrizaba siempre
    # tarde. Medido en los 5 slides de v3: el aterrizaje cae entre −0,04 y +0,16 s del FIN de la
    # palabra hablada (C01 1,80 contra 1,78 · C05 26,30/26,24 · C07 48,10/48,14 · C08 52,30/52,14).
    # O sea: no se lanza con la palabra, se lanza para LLEGAR con ella.
    for e in els:
        if e.get("anim") != "slide": continue
        land = e.pop("_fin") + LAND_OFFSET
        if hasta is not None: land = min(land, hasta - 0.02)
        sd = SLIDE_DUR
        piso = (els[els.index(e)-1]["t"] + 0.08) if els.index(e) > 0 else 0.0
        if land - sd < piso:
            # …y si ni así entra, se ACORTA el barrido (y con él el recorrido, para que la
            # velocidad no se dispare). Las otras dos salidas que planteó Leandro.
            sd = max(SLIDE_MIN, round(land - piso, 2))
        e["t"] = round(max(piso, land - sd), 2)
        if sd != SLIDE_DUR:
            e["dur"] = sd
            e["desde"] = round(-0.55 * (sd / SLIDE_DUR), 2)   # menos tiempo, menos recorrido
            print(f"  · «{e['txt']}»: barrido acortado a {sd:.2f}s (recorrido {e['desde']}) "
                  f"para aterrizar en {land:.2f}s, cuando la palabra termina")
    for e in els: e.pop("_fin", None)

    spec = {"nota": f"{P['familia']} · «{P['dice']}» · {P['t0']}-{P['t1']}s",
            "hasta": hasta, "elementos": els}
    if a.placa:
        spec["placa"] = a.placa
        for e in els:
            e["anim"] = "tipeo" if e["rol"] == "sans" else e["anim"]
    json.dump(spec, open(a.salida, "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"-> {a.salida}"
          + (f"   (sale en {hasta}s, justo antes de «{sig['t']}» en {sig['s']}s)" if sig else
             "   (no hay palabra después: el combo llega al final)"))
    for e in els:
        print(f"   {e['t']:5.2f}s [{e['rol']:5}/{e['anim']:5}] y {e['y']:.3f}  «{e['txt']}»")


if __name__ == "__main__":
    main()
