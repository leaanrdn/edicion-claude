# -*- coding: utf-8 -*-
"""¿La tanda nueva repite GUIÓN o CLIPS de las renovaciones anteriores?

    python qa_cruzado.py guiones/R34-LUNES/mentra-r34-lunes-10.md
    python qa_cruzado.py --frase "el ginkgo ayuda a que la sangre llegue"

`qa_tanda.py` mira la repetición **dentro** de la tanda. Esto mira **hacia atrás**: contra todas
las tandas ya entregadas. Son dos cosas distintas y las dos rompen igual —
la audiencia es la misma y ya vio lo anterior [[variar-winner-por-bloque]].

1. **GUIÓN** — n-gramas de 6 palabras compartidos con cualquier tanda previa.
2. **CLIPS** — b-roll que la tanda quiere usar y que ya está registrado en el `_LEDGER.json`.

`--frase` testea UNA línea candidata contra el corpus ANTES de pegarla en diez piezas.
Es la mitad barata de la regla «la columna se define por IDEAS, no por frases»: el spine
se escribe una vez como concepto, cada pieza lo formula distinto, y las 3-4 líneas
riesgosas (mecanismo, alrededores de la dosis, CTA) se testean acá MIENTRAS se escribe —
en R36 escribir primero y medir después costó ~20 colisiones y cuatro rondas de arreglo.

Sale con código 1 si encuentra algo.
"""
import json, re, sys, unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EC = Path(__file__).resolve().parent
G = EC / "guiones"
LEDGER = EC / "MENTRALABS B-ROLL" / "_LEDGER.json"
N = 6


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = re.sub(r"[^\w ]", " ", s)
    return " ".join(s.split())


def bloques(md):
    """Todo lo que dice un avatar en el .md de una tanda.

    ⚠ Las MARCAS DE HABLANTE se sacan (`VO:`, `A:`, `/`). Si se dejan, la letra del hablante entra
    al n-grama como si fuera una palabra: en un dualcast, «A: Que te digan que te resignes» daba el
    6-grama «a que te digan que te», que no matchea el exento declarado —que arranca en «que»— y el
    gate marcaba en rojo una frase eximida. Mismo criterio que `bloques_md()` en fonemas.py."""
    t = Path(md).read_text(encoding="utf-8")
    ini = t.index("# PARTE 1") if "# PARTE 1" in t else 0
    fin = t.index("# PARTE 2") if "# PARTE 2" in t else len(t)
    crudo = re.findall(r"^`\[[^\]]+\]`\s*(.+)$", t[ini:fin], re.M)
    return [re.sub(r"\b(VO|A|R|E|S)\s*:", " ", x).replace(" / ", " ") for x in crudo]


# La dosis va TEXTUAL por regla de marca: que se repita entre tandas es obligatorio, no un error.
# Lo mismo el nombre del producto. Se excluyen para que no tapen las repeticiones que sí importan.
# Y desde 2026-08-08, el CTA: va con la fórmula GENÉRICA DE LOS WINNERS («tenés el link abajo
# (del video)» · «te dejo el link acá abajo» + a lo sumo un dato de oferta), así que repetirlo
# entre tandas es la regla. Lo que sigue mirándose es la frase de IDENTIDAD que lo antecede.
# La DOSIS y el CTA son datos de marca: tienen que decirse igual en toda pieza que los diga, así
# que no cuentan como frase calcada. Ojo con la **vía**: «abajo de la lengua» es parte de la
# instrucción de uso, no redacción — sin exentarla, n-gramas como «a la noche abajo de la» pasaban
# el filtro y el gate marcaba en rojo la posología misma (mismo agujero que tenía FIJAS en
# qa_tanda.py). Los dos gates tienen que exentar lo mismo.
# ⛔ La DOSIS salió de acá el 2026-08-13 (*«siempre en los guiones, eliminar la cantidad de
# gotas»*): ya no se dice, así que no hay nada que eximir — y `qa_tanda` gate LÉXICO la corta.
# Queda exenta la VÍA sublingual, que es mecanismo y se repite por eso, más el CTA genérico.
OBLIGADO = (r"(mentra labs"
            # el MECANISMO en su forma textual (2026-08-13) — ocupa el lugar que dejó la dosis
            r"|gotitas abajo de la lengua|absorbe yendo por la sangre|sin pasar por el"
            r"|cuerpo lo absorbe|yendo por la sangre|por la sangre sin|la sangre sin pasar"
            r"|abajo de la lengua|de la lengua|abajo de la|debajo de la"
            r"|link abajo|dejo el link|link aca abajo|abajo del video"
            # «el link te queda (justo) acá abajo» es la fórmula genérica de los winners
            # (v06 f10, v14 f5) — mismo estatus que «te dejo el link»: CTA exento.
            r"|link te queda"
            r"|sesenta dias|dias de garantia|envio gratis|cuotas sin interes)")


def ngramas(frases):
    out = set()
    for f in frases:
        w = norm(f).split()
        for i in range(len(w) - N + 1):
            g = " ".join(w[i:i + N])
            if not re.search(OBLIGADO, g):
                out.add(g)
    return out


# ---- FRASE EXENTA: la repetición que la GUÍA obliga -----------------------------------------
# Desde 2026-08-12 el método es «iterar los winners cambiando mínimo el hook», y **la guía dicta
# el hook textual** de cada pieza. Cuando ese hook ya salió en una tanda anterior —porque el mismo
# winner ya se había calcado— el gate lo marca en rojo con razón: la audiencia lo va a volver a
# oír. Pero no es algo que podamos reescribir: viene dictado.
#
# El mecanismo es el mismo que el de `EXCEPCIÓN DECLARADA` en variedad.py, y con los mismos
# recaudos: hay que **escribir la frase literal** en el .md (una por línea, con `FRASE EXENTA:`),
# se exime SOLO esa, y **se imprime en cada corrida** para que el costo quede a la vista y no se
# convierta en un cajón donde meter cualquier repetición cómoda.
EXENTA = re.compile(r"^\s*>?\s*\**FRASE EXENTA\**:\s*«?([^»\n]+)»?", re.M)


def exentas(md_path):
    txt = Path(md_path).read_text(encoding="utf-8", errors="ignore")
    return [norm(m.group(1)).strip() for m in EXENTA.finditer(txt)]


# ---- TEXTO DEL CLIENTE: la tanda ENTERA es verbatim ---------------------------------------------
# Leandro 2026-09-26 (R65-R67): cuando el cliente entrega el guión escrito, repite a propósito la
# oferta, «más de 5.000 personas ya lo usan» y la dosis en todas sus piezas, y reusa guiones de una
# renovada a otra (R66-c1 ≈ R65-c3). Listar 150 FRASE EXENTA sería ruido: una línea
# `TEXTO DEL CLIENTE: <motivo>` hace que el gate MIDA e IMPRIMA todo igual, pero no corte.
CLIENTE = re.compile(r"^\s*>?\s*\**TEXTO DEL CLIENTE\**:\s*(.+)$", re.M)


def texto_del_cliente(md_path):
    m = CLIENTE.search(Path(md_path).read_text(encoding="utf-8", errors="ignore"))
    return m.group(1).strip()[:200] if m else None


def main(nuevo):
    nuevo = Path(nuevo)
    mios = ngramas(bloques(nuevo))
    exc = exentas(nuevo)
    if exc:
        print(f"(!) {len(exc)} FRASE(S) EXENTA(S) declaradas en el .md — se repiten a propósito:")
        for e in exc:
            print(f"      «{e}»")
        mios = {g for g in mios if not any(g in e or e in g for e in exc)}
    print(f"{nuevo.name}: {len(mios)} n-gramas de {N} palabras\n")

    # --- 1 · guión contra todas las tandas anteriores
    otras = [p for p in G.rglob("mentra-[rh]*-*.md")
             if p.name != nuevo.name and "avatar-bloques" not in p.name
             and "PRODUCCION" not in p.name and "-VO" not in p.name and "brolls" not in p.name]
    choques = 0
    for p in sorted(otras):
        try:
            comunes = mios & ngramas(bloques(p))
        except ValueError:
            continue
        if comunes:
            choques += len(comunes)
            print(f"!! {p.name} — {len(comunes)} frase(s) repetida(s)")
            for c in sorted(comunes)[:4]:
                print(f"     «{c}»")
    if not choques:
        print("GUIÓN: OK — ninguna frase de 6 palabras se repite contra tandas anteriores")
    else:
        todas = set()
        for p in otras:
            try:
                todas |= ngramas(bloques(p))
            except ValueError:
                pass
        print(f"\n--- LAS {len(mios & todas)} FRASES A REESCRIBIR (sin la dosis obligatoria) ---")
        for c in sorted(mios & todas):
            print("  ", c)

    # --- 2 · clips ya usados
    # el ledger está indexado POR VIDEO: {"videos": {"<video>": {"reno": ..., "clips": [...]}}}.
    # Acá se invierte a clip -> [videos que lo usaron], que es lo que hace falta consultar.
    usados = {}
    if LEDGER.exists():
        try:
            L = json.loads(LEDGER.read_text(encoding="utf-8"))
            for vid, datos in (L.get("videos") or {}).items():
                for c in (datos.get("clips") or []):
                    usados.setdefault(Path(c).name, []).append(datos.get("reno") or vid)
        except Exception as e:
            print(f"\n(no pude leer el ledger: {e})")

    print(f"\nCLIPS: el ledger registra {len(usados)} clips ya usados en "
          f"{len({r for v in usados.values() for r in v})} videos.")
    # si la tanda ya tiene jobs armados, se comparan de una
    jobs = list(Path(r"C:\Users\user\Downloads").glob("*MENTRA*/ad*/edit/job.json"))
    quiere = {}
    for j in jobs:
        try:
            d = json.loads(j.read_text(encoding="utf-8"))
            for c in (d.get("broll") or {}).values():
                quiere.setdefault(Path(c).name, []).append(j.parent.parent.name)
        except Exception:
            pass
    repes = {c: (usados[c], quiere[c]) for c in quiere if c in usados and len(set(usados[c])) > 1}
    if repes:
        print(f"   !! {len(repes)} clip(s) usados en MÁS DE UNA reno:")
        for c, (renos, donde) in list(repes.items())[:8]:
            print(f"      {c[:52]:54} en {', '.join(sorted(set(renos))[:4])}")
    else:
        print("   OK — ningún clip de los jobs actuales aparece en dos renovaciones distintas")
    print("   Al armar el job: `banco.py buscar <tema>` y tomar SOLO los «[sin usar]».")
    cli = texto_del_cliente(nuevo)
    if choques and cli:
        print(f"\n(!) TEXTO DEL CLIENTE declarado — {choques} repeticiones medidas, no cortan: {cli}")
        return 0
    return 1 if choques else 0


def frase(texto, menos=None):
    """Una línea candidata contra el corpus completo. `menos` = la tanda que se está escribiendo
    (si no se excluye, la línea vieja que estás por reemplazar matchea contra sí misma)."""
    w = norm(texto).split()
    if len(w) < N:
        print(f"({len(w)} palabras: menos que un n-grama de {N} — se busca como subcadena)")
        aguja = {" ".join(w)}
        contra = lambda gs: {g for g in gs if " ".join(w) in g}
    else:
        aguja = {" ".join(w[i:i + N]) for i in range(len(w) - N + 1)
                 if not re.search(OBLIGADO, " ".join(w[i:i + N]))}
        contra = lambda gs: aguja & gs
    if not aguja:
        print("la frase entera cae en lo OBLIGADO (dosis/marca) — esa repetición es por regla")
        return 0
    hits = 0
    for p in sorted(G.rglob("mentra-[rh]*-*.md")):
        if re.search(r"(avatar-bloques|PRODUCCION|-VO|brolls?)", p.name):
            continue
        if menos and Path(menos).name == p.name:
            continue
        try:
            comunes = contra(ngramas(bloques(p)))
        except ValueError:
            continue
        if comunes:
            hits += len(comunes)
            print(f"!! {p.name}")
            for c in sorted(comunes)[:6]:
                print(f"     «{c}»")
    if not hits:
        print("LIBRE — ninguna tanda entregada usa esa construcción")
    return 1 if hits else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    if sys.argv[1] == "--frase":
        resto = sys.argv[2:]
        menos = next((x for x in resto if x.endswith(".md")), None)
        sys.exit(frase(" ".join(x for x in resto if not x.endswith(".md")), menos))
    sys.exit(main(sys.argv[1]))
