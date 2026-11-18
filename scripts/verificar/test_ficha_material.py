# -*- coding: utf-8 -*-
"""test_ficha_material.py — la ficha no cuenta las TOMAS a-roll de Flow como b-roll sobrante (12-11, H74 ad6).

Copia la forma de test_bajadas_a_pieza.py (chk + fallas + exit 1). Lo que rompía:
  `ficha_pieza.py H74 ad6` decía «⛔ El spec espera 5 b-roll y hay 19 … SOBRAN 14»: las 14 tomas a-roll
  (`c6-HOOK__v1.mp4` …) caen en la raíz de la pieza junto a los b-roll y se contaban como b-roll. Mismo falso rojo en
  H73 ad1 («espera 4 … hay 20 … SOBRAN 16») y H70 ad4. Ahora la ficha descuenta las tomas con la MISMA regla que
  `mapear_pieza.py` (`flow_ids.ids_bloques` + `flow_ids.es_id`: `<id de bloque>` o `<id>__vK`).
Corre la ficha EN SECO (`--stdout`, no escribe `_FICHA.md` ni el mapa). Las piezas sin tomas quedan igual (H72 ad1).

    python scripts/verificar/test_ficha_material.py                       # la ficha vigente
    python scripts/verificar/test_ficha_material.py <otra ficha_pieza.py>  # p. ej. el backup de _viejos (tiene que FALLAR)
"""
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
FICHA = EDIC / "scripts" / "guion" / "ficha_pieza.py"
SRC = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else FICHA
DL = EDIC.parent

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


def material(tanda, pieza):
    """La sección «## Material en disco» de la ficha en seco. `SRC` se ejecuta con el __file__ de la ficha real (EDIC)."""
    prog = ("import sys; sys.argv = [%r, %r, %r, '--stdout']; src = open(%r, encoding='utf-8').read(); "
            "exec(compile(src, %r, 'exec'), {'__name__': '__main__', '__file__': %r})"
            % (str(FICHA), tanda, pieza, str(SRC), str(FICHA), str(FICHA)))
    r = subprocess.run([sys.executable, "-c", prog], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", cwd=str(EDIC))
    m = re.search(r"## Material en disco\n(.*?)(?:\n\n|\Z)", r.stdout, re.S)
    return m.group(1) if m else f"<sin sección: rc {r.returncode} {r.stderr[-300:]}>"


def espera(sec):
    m = re.search(r"El spec espera (\d+) b-roll y hay (\d+)\*\*.*?(FALTAN|SOBRAN) (\d+)", sec)
    return m.groups() if m else None


print(f"ficha: {SRC}\n")
# ---------------------------------------------------------------- 1 · H74 ad6: espera 5, sobran 0
if (DL / "H74" / "ad6").is_dir():
    s = material("H74", "ad6")
    chk("H74 ad6: sin «El spec espera … SOBRAN» (5 b-roll + 14 tomas a-roll en la raíz)", espera(s) is None,
        f"→ {espera(s)}")
    chk("H74 ad6: dice «14 son TOMAS a-roll … no cuentan como b-roll»", "14 son TOMAS a-roll" in s)
# ---------------------------------------------------------------- 2 · H73 ad1: espera 4, sobran 0 (mismo falso rojo)
if (DL / "H73-LEAN" / "ad1").is_dir():
    s = material("H73-LEAN", "ad1")
    chk("H73 ad1: sin «SOBRAN» (4 b-roll + 16 tomas)", espera(s) is None, f"→ {espera(s)}")
# ---------------------------------------------------------------- 3 · las tomas se descuentan, el b-roll real se sigue contando
if (DL / "H70-LEAN" / "ad4").is_dir():
    s = material("H70-LEAN", "ad4")
    chk("H70 ad4: 12 tomas fuera, 9 b-roll contra 10 del spec → «FALTAN 1» (el faltante real sigue avisándose)",
        espera(s) == ("10", "9", "FALTAN", "1"), f"→ {espera(s)}")
# ---------------------------------------------------------------- 4 · pieza sin tomas: igual que antes
if (DL / "H72-LEAN" / "ad1").is_dir():
    s = material("H72-LEAN", "ad1")
    chk("H72 ad1 (VO + b-roll en la raíz, ninguna toma): sin línea de TOMAS ni aviso de spec, como antes",
        "TOMAS a-roll" not in s and espera(s) is None and s.startswith("- En `ad1/`: 28 archivo(s): VO-H72-ad1.mp3"),
        f"→ {s[:120]}")

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
