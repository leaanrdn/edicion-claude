# -*- coding: utf-8 -*-
"""palabras_rojas.py — qué PALABRAS van en ROJO en un cartel de texto largo (criterio de Leandro, 21-10).

    python scripts/guion/palabras_rojas.py "Cuando volvés del trabajo el pitido en el oído aparece más fuerte."
        -> stdout: [{"i":5,"color":"#FF2D2D"},{"i":8,"color":"#FF2D2D"},{"i":11,"color":"#FF2D2D"}]   (sin espacios)
        -> stderr: pitido · oído · fuerte (qué eligió y por qué)
    flags: --fs N   (tamaño PIL del cartel: parte el texto en renglones como `texto_pantalla.py` y aplica «≤1 roja por renglón»;
                     sin --fs sólo cuentan los «\\n» del texto) · --color #RRGGBB (default #FF2D2D) · --max N (default 3)

USO (cartel del hook/CTA): pegar el JSON TAL CUAL en `cartel_opts` de `_edicion.json`:
    "cartel_opts": "--banda arriba --desde 0 --hasta 3.0 --palabras-estilo [{\\"i\\":5,\\"color\\":\\"#FF2D2D\\"},...]"
(`editar.py` parte `cartel_opts` con .split(): el JSON no lleva espacios). `i` = n.º de palabra del texto, contando desde 0 las
que separa el espacio (los «\\n» no reinician la cuenta), igual que `texto_pantalla.py --palabras-estilo`.

CRITERIO (reglas/SUBS-CARTELES-OVERLAYS.md § «CRITERIO DE PALABRAS EN ROJO»): SÓLO palabras con contenido (nunca artículos,
preposiciones, conjunciones, pronombres, «más/muy»). Orden: A) nombra el problema, el cuerpo o el producto + NÚMEROS >
B) intensidad / contraste > C) contexto concreto > D) verbo o conector reemplazable (sólo si no llegan a 2 rojas). Nunca dos
rojas SEGUIDAS; ≤1 por renglón; ≤3 por cartel; gana el mayor orden, a igual orden la primera.
"""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
ROJO = "#FF2D2D"


def _n(w):
    w = unicodedata.normalize("NFD", w.lower())
    return "".join(c for c in w if unicodedata.category(c) != "Mn")


def _set(s):
    return {_n(x) for x in s.split()}


# A) problema / cuerpo / producto
A = _set("""pitido pitidos zumbido zumbidos tinnitus acufeno acufenos ruido ruidos silbido silbidos oido oidos oreja orejas
grillo grillos chicharra chicharras campanilla campanillas pito pitos zumbador eco ecos""")
A |= _set("""
cerebro nervio nervios audicion gotero gotas gota mentra frasco auriculares sordera mareo mareos insomnio sueno cabeza
traductor traductores gato gatos saco cama-gato dolor infeccion""")
# B) intensidad / contraste que sostiene la promesa
B = _set("""fuerte fuertes nunca jamas peor gratis siempre insoportable unico unica mejor urgente peligroso imposible gratuito
todo todos nada ninguno basta real garantizado definitivo""")
# C) contexto concreto
C = _set("""trabajo noche noches casa dia dias manana tarde silencio oficina calle ducha cocina familia medico doctor semana semanas
mes meses ano anos hora horas cama reunion auto""")
NUM = _set("""uno una dos tres cuatro cinco seis siete ocho nueve diez veinte treinta cuarenta cincuenta sesenta cien mil primero
primera segundo segunda""")
# palabras vacías: nunca candidatas
VACIAS = _set("""el la los las un una unos unas lo le les al del de en a ante bajo con contra desde durante entre hacia hasta para
por segun sin sobre tras y e o u ni pero sino que como si no ya se me te nos os mi tu su mis tus sus nuestro nuestra
yo vos tu el ella ellos ellas usted ustedes nosotros esto eso esta este esa ese estos esos aquel aquello
mas muy tan tanto poco mucho muchos mucha muchas es son era eran fue ser estar esta estan estaba hay ha han he
cuando donde quien quienes cual cuales cuyo porque pues entonces tambien solo""")


def clase(w):
    k = _n(w)
    if not k or k in VACIAS:
        return None
    if re.search(r"\d", k) or k in NUM:
        return 0
    if k in A or k.rstrip("s") in A:
        return 0
    if k in B or k.rstrip("s") in B:
        return 1
    if k in C or k.rstrip("s") in C:
        return 2
    return 3


def limpiar(w):
    return w.replace("*", "").strip(".,:;¿?¡!\"«»()…-–—")


def lineas_de(palabras_por_parrafo, fs):
    """Lista de renglón por palabra. Con `fs`, parte igual que texto_pantalla (PIL Poppins Bold, 784 px de texto)."""
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    from texto_estandar import ANCHO_MAX
    f = None
    if fs:
        from PIL import ImageFont
        f = ImageFont.truetype(str(EDIC / "fonts" / "Poppins" / "Poppins-Bold.ttf"), int(fs))
    renglon, out = 0, []
    for par in palabras_por_parrafo:
        aw, vacio = 0.0, True
        for w in par:
            if f is None:           # sin --fs no se conocen los saltos: renglón = el «\n» explícito, o ninguno
                out.append(renglon if len(palabras_por_parrafo) > 1 else -1 - len(out))
                continue
            wl = f.getlength(w)
            gap = f.getlength(" ")
            if vacio or aw + gap + wl <= ANCHO_MAX:
                aw = wl if vacio else aw + gap + wl
                vacio = False
            else:
                renglon += 1
                aw = wl
            out.append(renglon)
        renglon += 1
    return out


def elegir(texto, fs=None, maximo=3, rengl=None):
    pars = [p.split() for p in texto.split("\n")]
    palabras = [w for p in pars for w in p]
    limp = [limpiar(w) for w in palabras]
    cls = [clase(w) for w in limp]
    rengl = rengl if rengl is not None else lineas_de(pars, fs)   # 21-10: `rengl` = n.º de renglón por palabra impuesto (cartel en FASES)
    orden = sorted((i for i, c in enumerate(cls) if c is not None), key=lambda i: (cls[i], i))
    elegidas = []
    for i in orden:
        if len(elegidas) >= maximo:
            break
        if cls[i] == 3 and len(elegidas) >= 2:
            continue           # D sólo para llegar a 2 rojas
        if any(abs(i - j) == 1 for j in elegidas):
            continue           # nunca dos seguidas
        if any(rengl[i] == rengl[j] for j in elegidas):
            continue           # ≤1 por renglón
        elegidas.append(i)
    return sorted(elegidas), limp


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("texto")
    ap.add_argument("--fs", type=int, default=None)
    ap.add_argument("--color", default=ROJO)
    ap.add_argument("--max", type=int, default=3, dest="maximo")
    a = ap.parse_args()
    el, limp = elegir(a.texto, a.fs, a.maximo)
    print(json.dumps([{"i": i, "color": a.color} for i in el], separators=(",", ":")))
    print("   rojas: " + (" · ".join(limp[i] for i in el) if el else "(ninguna)"), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
