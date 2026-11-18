# -*- coding: utf-8 -*-
"""test_cierre_colectar.py — la pasada «colectar» del cierre arma los MISMOS comandos que la pasada real (12-11).

Copia la forma de test_bajadas_a_pieza.py (chk + fallas + exit 1). Lo que rompía:
  `cierre_pieza.main()` corre la pasada 1 («colectar») con stdout a un `io.StringIO`. Todo módulo que hace
  `sys.stdout.reconfigure(...)` al importarse (`fx_pass` de la skill, `prellenar_edicion`) revienta ahí con AttributeError.
  En `luces_reales` eso cae en el `except` → «no pude calcular las luces» → la pasada colectar programa `cuadro_intruso`
  SIN `--luz`; la pasada real (stdout de verdad) lo arma CON `--luz` → la clave no coincide → cuadro_intruso corre DOS
  veces (una en paralelo, con los argumentos equivocados, tirada; otra en serie). H70 ad4: luces 5.267/10.033/16.233/23.9.
Ahora: la pasada colectar traga stdout con un StringIO que acepta `reconfigure` (`cierre_pieza._StdoutTragado`).
No ejecuta ningún gate: `_ejecutar_paralelo` y `_ejecutar` se reemplazan por un freno antes de correr nada.
"""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
DL = EDIC.parent

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


import cierre_pieza as C  # noqa: E402
import editar  # noqa: E402


class _Alto(Exception):
    pass


def _alto(*_a, **_k):
    raise _Alto()


def colectar(tanda, pieza):
    """argv que la pasada «colectar» de main() arma para cada label (sin ejecutar nada)."""
    visto = {}
    orig = (C.correr, C._ejecutar_paralelo, C._ejecutar)

    def espia(argv, label, cwd=None, logdir=None):
        if C._MODO == "colectar":
            visto.setdefault(label, [str(a) for a in argv])
            return 0, ""
        raise _Alto()
    C.correr, C._ejecutar_paralelo, C._ejecutar = espia, _alto, _alto
    try:
        C.main([str(tanda), pieza])
    except _Alto:
        pass
    finally:
        C.correr, C._ejecutar_paralelo, C._ejecutar = orig
        C._MODO = "serie"
    return visto


T = DL / "H70-LEAN"
if (T / "ad4" / "edit" / "timeline.json").exists():
    sys.modules.pop("fx_pass", None)        # como en una corrida real: fx_pass se importa por 1.ª vez DENTRO de colectar
    v = colectar(T, "ad4")
    luz = C.luces_reales(editar.Cfg(T), "ad4", T / "ad4" / "edit" / "timeline.json")
    chk("H70 ad4 con stdout real: luces_reales = 4 cortes con luz", len(luz) == 4, f"→ {luz}")
    ci = v.get("cuadro_intruso")
    chk("pasada colectar de main(): programa cuadro_intruso", ci is not None, f"→ labels {sorted(v)[:8]}…")
    if ci is not None:
        esperado = ",".join(f"{t:.3f}" for t in luz)
        chk("pasada colectar: cuadro_intruso lleva `--luz` con las MISMAS luces que la pasada real",
            "--luz" in ci and ci[ci.index("--luz") + 1] == esperado, f"→ {ci[2:]}")

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
