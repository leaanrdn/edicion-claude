"""rellenos.py — el RELLENO de los bloques cortos en clip de 8 s, calculado, no escrito a mano.

Leandro, 2026-09-26: *«los bloques que sean como hacíamos antes. 8 segundos … sí relleno»*. Con el
texto del cliente cada oración va sola (dos juntas pasan el techo de 112), así que ~3 de cada 4
bloques quedan en 60-100 fonemas; sin relleno el motor los ARRASTRA para llenar los 8 s. El relleno
va DESPUÉS del texto dentro del audioline (sin «Corte.», formato silencio) y se corta en edición
por `fin_por_guion`, así que su contenido no llega al video: por eso sale de un banco de frases
NEUTRAS (sin datos, sin producto, sin promesas), sin repetir dentro de la pieza.

    python scripts/guion/rellenos.py guiones/RNN/mentra-rNN-<dia>-N.md              # muestra
    python scripts/guion/rellenos.py guiones/RNN/mentra-rNN-<dia>-N.md --aplicar    # al spec
    … --aplicar --rehacer     # descarta los relleno del spec y los recalcula (si todos eran automáticos)

Sólo toca las piezas con `"generacion": "silencio"` del spec (a-roll); con `--aplicar` les pone
`"clip_s": 8` y agrega los `relleno` que falten (no pisa uno escrito a mano). En dualcast/llamada
mide el audioline entero (turnos + `relleno_inicio`) y el relleno lo dice quien cierra el bloque.
Meta: ~110 fonemas (105-114): el motor estira la voz hasta llenar el clip (medido 26-09).
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from fonemas import fonemas, ESTANDAR  # noqa: E402

# ⛔ MEDIDO 2026-09-26 (`scripts/verificar/cadencia_clip.py`, Leandro: «la persona habla muy lento»):
# ESTE motor estira la voz hasta llenar el clip — 91 fonemas en un clip de 8 s hablaron 7,62 s
# (11,9 fon/s) y 128 en uno de 10 s, 9,78 s (13,1 fon/s). La cadencia = fonemas del audioline ÷ largo
# del clip, así que para ~14,6 fon/s (winners) un clip de 8 s necesita ~110 fonemas EN TOTAL.
# «Sólo si es necesario» = todo bloque < 105; el umbral de 80 (sacado de un dato del 19-08 de OTRO
# motor, que no llenaba el clip) dejó la voz lenta. El relleno se corta en edición.
# ⛔ Y el relleno SÓLO COMPLETA EL MÍNIMO (Leandro 26-09: «el relleno es simplemente para completar el
# mínimo del rango de sílabas, pero no es fundamental que exista ni fundamental que sea largo»):
# meta = 105, la frase MÁS CORTA que alcance; lo que llena el bloque es el guión (oraciones enteras).
# ⛔ 27-09: el piso lo fija `fonemas.ESTANDAR` (109 = ≈8,2 s, Leandro); antes 105/105/114 a mano.
NECESARIO, META, TECHO = ESTANDAR[0], ESTANDAR[0], ESTANDAR[1]
BANCO = [
    "Así de simple.", "Te lo digo en serio.", "Es así, de verdad.", "Pensalo un segundo.",
    "Quedate con esto.", "Tenelo muy en cuenta.", "Es importante que lo sepas.",
    "No es un detalle menor.", "Es más común de lo que parece.", "Vale la pena saberlo.",
    "Escuchá bien lo que te digo.", "Lo repito porque importa mucho.", "No lo tomes a la ligera.",
    "Eso es lo que quiero que entiendas.", "Mirá lo que te estoy diciendo.",
    "Y esto le pasa a muchísima gente.", "Es algo que casi nadie te explica.",
    "Por eso te lo quiero contar.", "Prestale atención a esto.",
    "Y no lo digo por decir.", "Esto lo tendría que saber todo el mundo.",
    "Es una de esas cosas que conviene saber.", "Te lo cuento tal cual es.",
    "Y nadie te lo dice así de claro.", "Fijate bien en esto.", "Es un punto clave.",
    "Vale la pena que lo escuches.", "Lo digo con total tranquilidad.",
    "No hay que darle más vueltas.", "Es exactamente así.", "Guardate este dato.",
    "Esto conviene tenerlo claro.", "Y te lo digo con conocimiento de causa.",
    "Es algo que se repite muchísimo.", "Seguime un segundo más.",
    "Tal cual.", "Así es.", "Ojo con esto.", "Posta.",       # cortas: para los de 100-104
    # 27-09: con el piso en 109 una pieza tiene 4-6 bloques a 1-8 fonemas del piso y las cuatro
    # cortas se agotaban (R67-c5 PRUEBA SOCIAL quedó en 106 sin relleno y sin aviso)
    "Es así.", "De verdad.", "Te juro.", "Es real.", "Así nomás.", "Sin vueltas.", "Clarísimo.",
]
# 25-11 (Leandro, EMMA para México): spec con `"pais": "MX"` → rellenos en tuteo mexicano (nada de voseo ni «posta»).
BANCO_MX = [
    "Así de simple.", "Te lo digo en serio.", "Es así, de verdad.", "Piénsalo un segundo.",
    "Quédate con esto.", "Tenlo muy en cuenta.", "Es importante que lo sepas.",
    "No es un detalle menor.", "Es más común de lo que parece.", "Vale la pena saberlo.",
    "Escucha bien lo que te digo.", "Lo repito porque importa mucho.", "No lo tomes a la ligera.",
    "Eso es lo que quiero que entiendas.", "Mira lo que te estoy diciendo.",
    "Y esto le pasa a muchísima gente.", "Es algo que casi nadie te explica.",
    "Por eso te lo quiero contar.", "Ponle atención a esto.",
    "Y no lo digo por decir.", "Esto lo tendría que saber todo el mundo.",
    "Es una de esas cosas que conviene saber.", "Te lo cuento tal cual es.",
    "Y nadie te lo dice así de claro.", "Fíjate bien en esto.", "Es un punto clave.",
    "Vale la pena que lo escuches.", "Lo digo con toda tranquilidad.",
    "No hay que darle más vueltas.", "Es exactamente así.", "Guárdate este dato.",
    "Esto conviene tenerlo claro.", "Y te lo digo con conocimiento de causa.",
    "Es algo que se repite muchísimo.", "Sígueme un segundo más.",
    "Tal cual.", "Así es.", "Ojo con esto.", "Neta.",
    "Es así.", "De verdad.", "Te lo juro.", "Es real.", "Sin rodeos.", "Clarísimo.",
]


def bloques(md):
    """{n: [(etiqueta, texto)]} de la PARTE 1."""
    out, n = {}, None
    for ln in Path(md).read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## (\d+) ·", ln)
        if m:
            n = int(m.group(1)); continue
        m = re.match(r"^`\[([^\]]+)\]`\s*(.+)$", ln)
        if m and n:
            out.setdefault(n, []).append((m.group(1), m.group(2).strip()))
    return out


def relleno_para(f, usadas):
    """Frases del banco hasta acercar el bloque a META sin pasar TECHO."""
    falta, elegidas = META - f, []
    libres = [b for b in BANCO if b not in usadas]
    while falta > 0 and libres:
        # la más CORTA que ya alcanza el mínimo; si ninguna alcanza sola, la más larga que entra y se sigue
        alcanza = sorted((b for b in libres if fonemas(b) >= falta and f + fonemas(b) <= TECHO), key=fonemas)
        if alcanza:
            b = alcanza[0]
        else:
            entra = sorted((b for b in libres if f + fonemas(b) <= TECHO), key=fonemas, reverse=True)
            if not entra:
                break
            b = entra[0]
        elegidas.append(b); usadas.add(b); libres.remove(b)
        f += fonemas(b); falta = META - f
    return " ".join(elegidas)


def main(md, aplicar):
    sys.stdout.reconfigure(encoding="utf-8")
    spec_p = next(Path(md).parent.glob("_bloques*.json"))
    spec = json.loads(spec_p.read_text(encoding="utf-8"))
    global BANCO
    if spec.get("pais") == "MX":
        BANCO = BANCO_MX
    # `--piezas 4,5,6`: sólo esas (27-09: el piso subió a 109 «desde c4»; lo ya generado no se toca)
    solo = None
    if "--piezas" in sys.argv:
        solo = {int(x) for x in sys.argv[sys.argv.index("--piezas") + 1].split(",")}
    global NECESARIO, META, TECHO
    from fonemas import rango_clip
    for n, bl in sorted(bloques(md).items()):
        c = spec["creativos"].get(str(n))
        if not c or c.get("generacion") != "silencio" or (solo and n not in solo):
            continue
        # 07-10 (R74-c1, Leandro: bloques de 11 s): el piso y el techo son los de SU clip (8 s = 112-119)
        NECESARIO, TECHO, _ = rango_clip(c.get("clip_s", 8))
        META = NECESARIO
        viejo = {} if "--rehacer" in sys.argv else dict(c.get("relleno") or {})
        rel, usadas = viejo, set(viejo.values())
        nuevos = 0
        ini = c.get("relleno_inicio") or {}
        for et, tx in bl:
            # dualcast/llamada: se mide TODO el audioline (turnos + relleno de arranque de la de cuadro);
            # el relleno lo dice quien cierra el bloque (armar_bloques lo pega a su último turno)
            f = fonemas(re.sub(r"\b(A|VO):", " ", tx) + " " + str(ini.get(et, "")))
            if et in rel:
                # ⛔ 27-09: el bloque que YA llega al piso sin relleno lo pierde (R66-c4 PRUEBA+OFERTA:
                # 135 fonemas + «Ojo con esto.» — el relleno sólo alargaba un bloque que no entra)
                if f >= NECESARIO:
                    usadas.discard(rel.pop(et)); nuevos += 1
                    print(f"c{n} [{et}] {f} fon · relleno QUITADO (ya llega al piso)")
                    continue
                # un relleno puesto para el piso VIEJO (105) que ya no llega al nuevo se re-elige;
                # antes «ya tiene relleno» lo salteaba y el bloque quedaba en 105-108
                # (y si con el relleno viejo PASA el techo — R67 OFERTA 88 + 43 = 131 —, también se re-elige)
                if NECESARIO <= f + fonemas(rel[et]) <= TECHO:
                    continue
                usadas.discard(rel.pop(et))
            if f >= NECESARIO:
                continue
            r = relleno_para(f, usadas)
            if r:
                rel[et] = r; nuevos += 1
                print(f"c{n} [{et}] {f} → {f + fonemas(r)} fon · «{r}»")
            else:
                print(f"!! c{n} [{et}] {f} fon · NINGUNA frase libre del banco entra sin pasar el techo "
                      f"— sumar una corta al BANCO")
        if aplicar:
            c["clip_s"] = c.get("clip_s", 8)     # un 11 (u otro largo) declarado en el spec se respeta
            if rel:
                c["relleno"] = rel
            else:
                c.pop("relleno", None)
        print(f"c{n}: {nuevos} relleno(s) nuevos")
    if aplicar:
        spec_p.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"OK -> {spec_p}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1], "--aplicar" in sys.argv)
