# -*- coding: utf-8 -*-
"""test_ficha_cartel.py — la ficha dice CARTEL OBLIGATORIO, no «SIN cartel … derogada 28-09» (12-11, H74).

Copia la forma de test_bajadas_a_pieza.py (chk + fallas + exit 1). Lo que rompía:
  `ficha_pieza.py` (sección Guión y DECISIONES auto) decía «no trae → SIN cartel … (regla del cartel obligatorio derogada
  28-09)» y «SIN cartel (salvo pedido)». La regla vigente es SUBS-CARTELES-OVERLAYS § 29-10 20:2x: cartel / texto estático
  en TODOS los videos (sin texto del doc lo escribe el coordinador). Las 6 fichas de H74 decían «SIN cartel» con 5 carteles
  ya escritos en `_edicion.json` y el tipo decidido en `_edicion.json[_diversificacion].carteles`.
  `prellenar_edicion.py` decía «si el guión no lo trae, NADA (regla 28-09)» y callaba.
Ahora: `scripts/comun/cartel_obligatorio.linea(ecfg, P, hook)` (en la ficha: `linea_cartel`) = UNA línea para los dos
lugares de la ficha (texto del guión verbatim · si no, el ya completado en `_edicion.json` · si no, «CARTEL OBLIGATORIO:
falta texto → el coordinador lo completa en `_edicion.json`») + el tipo de `_diversificacion.carteles[P]` si está; y
`prellenar_edicion.calcular` avisa ⛔ con el mismo texto (`CO.FALTA`).
La ficha corre EN SECO (`--stdout`: no escribe `_FICHA.md`). `--decisiones-auto` sólo si la pieza ya tiene su letra A
(si no, la ficha la asignaría y escribiría `_edicion.json`). `prellenar_edicion.calcular` es en memoria (escribe `main`).

    python scripts/verificar/test_ficha_cartel.py                                    # ficha y prellenado vigentes
    python scripts/verificar/test_ficha_cartel.py <ficha_pieza.py> [<prellenar.py>]  # p. ej. los backups de _viejos (FALLAN)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
FICHA = EDIC / "scripts" / "guion" / "ficha_pieza.py"
SRC = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else FICHA
PREL = EDIC / "scripts" / "guion" / "prellenar_edicion.py"
SRC_P = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else PREL
DL = EDIC.parent

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


def ficha(tanda, pieza, *extra):
    prog = ("import sys; sys.argv = [%r, %r, %r, '--stdout', *%r]; src = open(%r, encoding='utf-8').read(); "
            "exec(compile(src, %r, 'exec'), {'__name__': '__main__', '__file__': %r})"
            % (str(FICHA), tanda, pieza, list(extra), str(SRC), str(FICHA), str(FICHA)))
    r = subprocess.run([sys.executable, "-c", prog], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", cwd=str(EDIC))
    return r.stdout


VIEJO = re.compile(r"derogada 28-09|SIN cartel")
print(f"ficha: {SRC}\nprellenar: {SRC_P}\n")
# ---------------------------------------------------------------- 1 · la línea única (en memoria)
ns = {"__name__": "ficha_pieza_test", "__file__": str(FICHA)}
exec(compile(SRC.read_text(encoding="utf-8"), str(FICHA), "exec"), ns)
lc = ns.get("linea_cartel")
chk("existe ficha_pieza.linea_cartel(ecfg, P, hook)", callable(lc))
if callable(lc):
    ed = {"_diversificacion": {"carteles": {"ad1": "caja negra letra blanca (d), arriba"}},
          "ad1": {"cartel": [{"texto": "¿Pitido en el oído?", "opts": "--estilo negra"}]}, "ad2": {"cartel": None}}
    s = lc(ed, "ad2", None)
    chk("sin TEXTO HOOK ni cartel escrito → «CARTEL OBLIGATORIO: falta texto → el coordinador lo completa en `_edicion.json`»",
        "CARTEL OBLIGATORIO: falta texto → el coordinador lo completa en `_edicion.json`" in s and not VIEJO.search(s), f"→ {s}")
    s = lc(ed, "ad1", None)
    chk("sin TEXTO HOOK pero ya escrito en `_edicion.json` → lo muestra + el tipo de `_diversificacion.carteles`",
        "¿Pitido en el oído?" in s and "caja negra letra blanca (d), arriba" in s and "falta texto" not in s, f"→ {s}")
    s = lc(ed, "ad1", "Tu oído no está roto")
    chk("con TEXTO HOOK del guión → verbatim + tipo", "Tu oído no está roto" in s and "caja negra" in s, f"→ {s}")

# ---------------------------------------------------------------- 2 · la ficha real de H74 (en seco)
H74 = DL / "H74"
if (H74 / "_edicion.json").exists():
    ED = json.loads((H74 / "_edicion.json").read_text(encoding="utf-8"))
    for p in ("ad1", "ad2"):
        extra = ("--decisiones-auto",) if (ED.get(p) or {}).get("eventual_a") else ()
        out = ficha("H74", p, *extra)
        malas = [ln.strip()[:110] for ln in out.splitlines() if VIEJO.search(ln)]
        buenas = [ln for ln in out.splitlines() if "CARTEL OBLIGATORIO" in ln]
        tipo = ((ED.get("_diversificacion") or {}).get("carteles") or {}).get(p)
        chk(f"ficha H74 {p}{' --decisiones-auto' if extra else ''}: ni «SIN cartel» ni «derogada 28-09»", not malas, f"→ {malas}")
        chk(f"ficha H74 {p}: «CARTEL OBLIGATORIO» en Guión{' y DECISIONES' if extra else ''} con el tipo «{tipo}»",
            len(buenas) >= (2 if extra else 1) and all(tipo in ln for ln in buenas), f"→ {[b[:110] for b in buenas]}")

    # ------------------------------------------------------------ 2b · prellenar avisa (en memoria, sin escribir)
    import copy
    sys.path.insert(0, str(PREL.parent))
    nsp = {"__name__": "prellenar_test", "__file__": str(PREL)}
    exec(compile(SRC_P.read_text(encoding="utf-8"), str(PREL), "exec"), nsp)
    ed2 = copy.deepcopy(ED)
    ed2["ad1"].pop("cartel", None)                    # ad1 sin texto (el guión de H74 no trae TEXTO HOOK)
    _ag, av = nsp["calcular"]("H74", H74, ed2, ["ad1", "ad2", "ad3"], True, {})
    falta = "CARTEL OBLIGATORIO: falta texto → el coordinador lo completa en `_edicion.json`"
    chk("prellenar H74 con ad1 sin `cartel`: aviso ⛔ «CARTEL OBLIGATORIO: falta texto …» para ad1",
        any(x.startswith("ad1:") and falta in x for x in av), f"→ {[x[:110] for x in av]}")
    chk("prellenar: sin aviso para ad3 (cartel escrito) ni ad2 (sin voz: el cartel va en slideshow.json)",
        not any(falta in x and x.startswith(("ad2:", "ad3:")) for x in av))

# ---------------------------------------------------------------- 3 · nadie más repite la regla derogada
viva = []
for f in (EDIC / "scripts").rglob("*.py"):
    if "_viejos" in f.parts or ".bak" in f.name or f.resolve() == Path(__file__).resolve():
        continue
    t = f.read_text(encoding="utf-8", errors="ignore")
    if re.search(r"cartel obligatorio derogada|NADA \(regla 28-09\)", t):
        viva.append(str(f.relative_to(EDIC)))
chk("ningún script repite «cartel obligatorio derogada 28-09» / «NADA (regla 28-09)»", not viva, f"→ {viva}")

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
