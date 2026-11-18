"""Copia el análisis de refs ya analizadas a la carpeta de SU tanda (06-11, réplicas de Lean).

Uso:  python -P scripts/verificar/copiar_analisis_tanda.py <carpeta_refs> REF [REF ...]
      python -P scripts/verificar/copiar_analisis_tanda.py ../REPLICAS-LEAN S15 S21 S23

La tanda de cada ref sale del guión: la línea `REFERENCIA: <REF>` en `guiones/H*/*.md`. Destino:
`Downloads/<T>-LEAN/_referencias/_analisis/` (+ `_planos/<REF>_*`), que es donde `config_base` y
`planos_vs_prompts` buscan el análisis. Antes se hacía a mano con cp en cada LISTO (5 veces el 06-11).
Corre antes `hoja_contacto_planos.py` para que las hojas viajen también.
"""
import re
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]  # EdicionClaude


def tanda_de(ref):
    for g in sorted((RAIZ / "guiones").glob("H*/*.md")):
        if re.search(rf"^REFERENCIA:\s*{re.escape(ref)}\b", g.read_text(encoding="utf-8"), re.M):
            return g.parent.name
    return None


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    src = Path(a[0]).resolve() / "_referencias" / "_analisis"
    rc = 0
    for ref in a[1:]:
        t = tanda_de(ref)
        if not t:
            print(f"{ref}: sin tanda (ningún guión con «REFERENCIA: {ref}»)")
            rc = 1
            continue
        dst = RAIZ.parent / f"{t}-LEAN" / "_referencias" / "_analisis"
        (dst / "_planos").mkdir(parents=True, exist_ok=True)
        base = [src / f"{ref}{s}" for s in (".json", ".md", "_PLANOS.json")]
        falta = [p.name for p in base if not p.exists()]
        if falta:
            print(f"{ref}: falta {', '.join(falta)} en {src}")
            rc = 1
            continue
        for p in base:
            shutil.copy2(p, dst / p.name)
        n = 0
        for p in (src / "_planos").glob(f"{ref}_*"):
            if not p.is_file():   # 07-11: `<ref>_POR-ESPACIO/` (carpeta) rompía con PermissionError en O03
                continue
            shutil.copy2(p, dst / "_planos" / p.name)
            n += 1
        hojas = sorted(x.name for x in (dst / "_planos").glob(f"{ref}_HOJA*"))
        print(f"{ref} → {t}: 3 archivos + {n} cuadros" + (f" · hojas {hojas[0]} … {hojas[-1]}" if hojas else ""))
    return rc


if __name__ == "__main__":
    sys.exit(main())
