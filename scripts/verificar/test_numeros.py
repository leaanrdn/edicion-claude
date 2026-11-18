# -*- coding: utf-8 -*-
"""Tests de LA regla de números del subtítulo (`~/.claude/skills/edicion-aroll/numeros_es.py`).

    python -P -X utf8 scripts/verificar/test_numeros.py

Sale 1 si algo falla. ⛔ SE CORRE DESPUÉS DE TOCAR `numeros_es.py`, `subs.py` o `subs_vs_guion.py`.

POR QUÉ EXISTE (14-11, revisión real H70–H75). Leandro 11-11: «dice "ochocientos" en lugar de "800"».
El arreglo de ese día sumó centenas a una tabla PALABRA POR PALABRA, y los números de varias palabras
quedaron rotos: el control `subs_vs_guion` veía sub «34» contra guión «treinta y cuatro» como ROJO y
SUGERÍA `fix: "34": "treinta y cuatro"`; el editor lo aplicaba y la pieza salía con el número en
palabras. Entregadas así: H70-LEAN ad1 ad2 ad5 · H72-LEAN ad1–ad7 · H73-LEAN ad5 («cinco mil»,
«tres por dos», «treinta y cuatro») y H73-LEAN ad4 con el precio partido («77 990 pesos»: Whisper
escribe «77» + «.990» en dos palabras). Cada caso de abajo es uno de esos, tal cual.
"""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path.home() / ".claude" / "skills" / "edicion-aroll"))
import numeros_es as N  # noqa: E402

fallas = []


def ok(cond, nombre, detalle=""):
    print(("  ok   " if cond else "  FALLA ") + nombre + ("" if cond else f"  → {detalle}"))
    if not cond:
        fallas.append(nombre)


def mostrar(txt):
    """Lo que QUEMA el subtítulo: los tokens con los números fundidos."""
    toks = txt.split()
    out, k = [], 0
    for i, j, t in N.grupos(toks, "mostrar"):
        out += toks[k:i] + [t]
        k = j
    return " ".join(out + toks[k:])


print("== MOSTRAR (lo que se quema): número de varias palabras → cifra")
for entra, sale in [
    ("los treinta y cuatro", "los 34"),                       # H70-LEAN ad5
    ("más de cinco mil personas", "más de 5.000 personas"),    # H70-LEAN ad2, H72-LEAN ad1/ad3/ad6
    ("está el tres por dos", "está el 3x2"),                   # H72-LEAN ad1
    ("el 3 por 2, así", "el 3x2, así"),                         # Whisper lo escribe así
    ("de 5 .000 personas", "de 5.000 personas"),               # Whisper parte los miles
    ("de 5 000 personas", "de 5.000 personas"),                # … o sin punto (R67 c4: fix_seq «5 000»)
    ("por 77 .990 pesos", "por 77.990 pesos"),                 # H73-LEAN ad4 (precio)
    ("de 25 .997 pesos.", "de 25.997 pesos."),                 # H73-LEAN ad4 (precio, cierra oración)
    ("de 5 mil", "de 5.000"),                                  # H72-LEAN ad7 / H73-LEAN ad5
    ("de 5000 personas", "de 5.000 personas"),
    ("el dos por uno", "el 2x1"),
    ("el noventa por ciento", "el 90%"),
    ("el 90 %", "el 90%"),
    ("treinta y un días", "31 días"),
    ("ciento veinte pesos", "120 pesos"),
    ("mil quinientos", "1.500"),
    ("cien mil", "100.000"),
    ("¿treinta y cuatro?", "¿34?"),
    ("en el dos mil veintiséis", "en el 2026"),                # año: sin punto
]:
    r = mostrar(entra)
    ok(r == sale, f"«{entra}» → «{sale}»", f"salió «{r}»")

print("== MOSTRAR: lo que NO es un número a fundir queda igual")
for txt in [
    "la cabeza a mil",          # H74 ad1: modismo
    "a mil por hora",           # modismo
    "dos por tres me pasa",     # modismo rioplatense («a cada rato»): no es promo
    "las 3 y media",            # hora
    "una persona",              # artículo
    "uno, dos, tres",           # enumeración: cada uno solo
    "cinco, mil veces",         # la coma corta
    "con B12 y B9",
    "tenés 60 días",
    "1,5 millones",
    "sesenta días",             # palabra sola: la convierte NUM, no grupos()
    "llamá al 0800 333",        # código / teléfono: el cero adelante no es un número a formatear
    "en el 2026",               # año ya en cifra
    "el 2x1",
]:
    r = mostrar(txt)
    ok(r == txt, f"«{txt}» sin cambios", f"salió «{r}»")

print("== MOSTRAR: palabras sueltas (tabla NUM de subs.py)")
for w, d in [("ochocientos", "800"), ("sesenta", "60"), ("veintitrés", "23"), ("diecisiete", "17"),
             ("dos", "2")]:
    ok(N.NUM.get(w) == d, f"NUM[{w}] = {d}", f"es {N.NUM.get(w)!r}")
for w in ("uno", "una", "un", "mil", "cero"):
    ok(w not in N.NUM, f"«{w}» suelto NO se pasa a cifra al mostrar", "está en NUM")

print("== COMPARAR (controles): mismo número escrito distinto = igual")
for a, b in [
    ("los treinta y cuatro", "los 34"),
    ("cinco mil personas", "5.000 personas"),
    ("cinco mil personas", "5 .000 personas"),
    ("cinco mil personas", "5000 personas"),
    ("cinco mil personas", "5 mil personas"),
    ("el tres por dos", "el 3x2"),
    ("el tres por dos", "el 3X2"),
    ("el noventa por ciento", "el 90%"),
    ("por setenta y siete mil novecientos noventa pesos", "por 77 .990 pesos"),
    ("$77.990", "77.990"),
    ("ochocientos", "800"),
    ("uno", "1"),
    ("mil", "1000"),
]:
    ca, cb = N.comparables(a), N.comparables(b)
    ok(ca == cb, f"«{a}» == «{b}»", f"{ca} vs {cb}")
for a, b in [("treinta y cuatro", "35"), ("tres por dos", "2x1"), ("cinco mil", "500")]:
    ok(N.comparables(a) != N.comparables(b), f"«{a}» != «{b}»", "dio igual")

print("== FIX del job viejo que pasaba la cifra a palabras (12× '2x1'→'dos por uno', H70-LEAN ad5 '34'→…)")
for entra, sale in [("dos por uno", "2x1"), ("tres por dos", "3x2"), ("treinta y cuatro", "34"),
                    ("cinco mil", "5.000"), ("cinco", "5"), ("sesenta", "60"), ("probé mentra", "probé mentra"),
                    ("cero", "cero"), ("mil", "mil")]:
    r = N.a_cifras(entra, sueltas=True)
    ok(r == sale, f"fix «{entra}» se quema «{sale}»", f"salió «{r}»")

print("== FUNDIR (controles con tiempo/bloque): un número de varias palabras = UN ítem, con los datos del 1.º")
f = N.fundir([("más", 1.0), ("de", 1.1), ("cinco", 1.2), ("mil", 1.4), ("personas.", 1.6)])
ok(f == [("más", 1.0), ("de", 1.1), ("cinco mil", 1.2), ("personas.", 1.6)], "tuplas", str(f))
ok(N.fundir(["por", "77", ".990", "pesos"]) == ["por", "77 .990", "pesos"], "strings",
   str(N.fundir(["por", "77", ".990", "pesos"])))

print("== FUNDIR_PALABRAS (el timeline de subs.py y de ugc_dinamico.cargar: dicts con text/s/e/take)")
def _w(t, s, e, tk=0): return {"text": t, "s": s, "e": e, "take": tk}
fw, nn = N.fundir_palabras([_w("Más", 1.0, 1.1), _w("de", 1.1, 1.2), _w("cinco", 1.2, 1.4), _w("mil", 1.4, 1.6),
                            _w("personas.", 1.6, 2.0)])
ok(nn == 1 and [w["text"] for w in fw] == ["Más", "de", "5.000", "personas."] and fw[2]["s"] == 1.2
   and fw[2]["e"] == 1.6, "«cinco mil» → UNA palabra «5.000» (s del 1.º, e del último)", str(fw))
fw, nn = N.fundir_palabras([_w("los", 0, .2), _w("treinta", .2, .5), _w("y", .5, .6, 1), _w("cuatro", .6, .9, 1)])
ok(nn == 0 and len(fw) == 4, "no cruza takes", str(fw))
fw, nn = N.fundir_palabras([_w("cinco", 3.0, 3.0), _w("mil", 3.0, 3.0), _w("personas", 3.0, 3.0)])
ok(nn == 0 and len(fw) == 3, "no funde una corrida colapsada por un `removed` (duración cero)", str(fw))
fw, nn = N.fundir_palabras([_w("¿Por", 0, .2), _w("77", .2, .5), _w(".990?", .5, .9)])
ok([w["text"] for w in fw] == ["¿Por", "77.990?"], "precio partido por Whisper, con la puntuación", str(fw))

print("== ugc_dinamico usa LA MISMA regla (los `desde`/`hasta` de un preset se buscan en las palabras de subs.py)")
_src = (Path(__file__).resolve().parents[1] / "presets" / "ugc_dinamico.py").read_text(encoding="utf-8")
ok("fundir_palabras" in _src and "NUM = _N.NUM" in _src and "a_cifras" in _src,
   "ugc_dinamico: cargar funde números + disp_de con a_cifras + NUM de numeros_es", "sigue con su tabla propia")
_src = (Path.home() / ".claude" / "skills" / "edicion-aroll" / "subs.py").read_text(encoding="utf-8")
ok("_NUMES.fundir_palabras(words)" in _src, "subs.py funde con numeros_es.fundir_palabras", "copia propia del lazo")

print("== COMPARAR: tildes y puntuación afuera, palabras comunes intactas")
ok(N.comparables("¿Probé Mentra, sí?") == ["probe", "mentra", "si"], "normaliza como pelar()",
   str(N.comparables("¿Probé Mentra, sí?")))

print()
if fallas:
    print(f"ROJO — {len(fallas)} falla(s)")
    sys.exit(1)
print("verde — la regla de números está bien")
