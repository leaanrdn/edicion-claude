"""Default del `fx` de una pieza SIN `fx` explícito en su `_edicion.json` (20-10, Leandro: «NUNCA LUZ en los videos»).

Regla: `reglas/TRANSICIONES-RITMO-SONIDO.md` § «Luz: dónde va (20-10)».
  - pieza NUEVA  → FX_NUEVO  = `--every 0 --solo-apertura`  (cero luces en las costuras; la apertura queda; las luces de
                   SALTO DE PLANO dentro de la voz las pone `fx_pass.plan_luces(saltos=…)`, aunque diga --every 0).
  - pieza YA EDITADA antes del corte → FX_VIEJO = `--every 1 --solo-apertura` (no cambia si se re-renderiza por una corrección).
  - `fx` explícito en el `_edicion.json` (de la pieza o de `_default`) → NO pasa por acá: no cambia nunca.

ÚNICA fuente: la usan `editar.py` (paso fx), `cierre_pieza.luces_reales`, `bordes_broll.luces_fx`, `parche_ventana.luces_de`
y `apertura_editor.fx_de`. Si cambia el criterio, cambia acá.

CRITERIO «ya editada» (cualquiera de estos, el primero que aparezca):
  1. marcador `edit/_luz_default.txt` («viejo»|«nuevo») — lo escribe `editar.py` la 1.ª vez que decide (estable para siempre);
  2. la carpeta `edit/` fue CREADA antes de CORTE (en Windows `st_ctime` = fecha de creación: un rebuild/re-render NO la mueve,
     a diferencia del mtime de timeline.json/final.mp4 que sí se pisan);
  3. `edit/timeline.json`, `edit/final.mp4` o el entregable (si se pasa) con mtime anterior a CORTE;
  Sin `edit/` → pieza nueva.
Riesgo conocido: una pieza vieja re-bajada del Drive con fechas nuevas se vería «nueva» → declarar su `fx` en `_edicion.json`.
"""
import os
import sys
import time
from pathlib import Path

FX_VIEJO = "--every 1 --solo-apertura"
FX_NUEVO = "--every 0 --solo-apertura"
CORTE = time.mktime((2026, 10, 20, 18, 50, 0, 0, 0, -1))   # hora local de la máquina de Leandro
MARCADOR = "_luz_default.txt"


def _mt(p):
    try:
        return Path(p).stat().st_mtime
    except OSError:
        return None


def ya_editada(edit, entregable=None):
    """True si la pieza se editó antes de CORTE (ver criterio arriba). `edit` = carpeta `<pieza>/edit`."""
    edit = Path(edit)
    if not edit.exists():
        return False
    try:
        m = (edit / MARCADOR).read_text(encoding="utf-8").strip().lower()
        if m in ("viejo", "nuevo"):
            return m == "viejo"
    except OSError:
        pass
    if sys.platform == "win32":
        try:
            if edit.stat().st_ctime < CORTE:
                return True
        except OSError:
            pass
    cand = [_mt(edit / "timeline.json"), _mt(edit / "final.mp4")]
    if entregable:
        cand.append(_mt(entregable))
    return any(t is not None and t < CORTE for t in cand)


def fx_por_defecto(edit, entregable=None):
    return FX_VIEJO if ya_editada(edit, entregable) else FX_NUEVO


def saltos_activos(edit, entregable=None):
    """¿rige la luz de SALTO DE PLANO (excepción (a)) en esta pieza? Sólo en las NUEVAS: una pieza ya editada puede traer un
    `salto_plano` viejo en su timeline y re-renderizarla por una corrección NO debe sumarle una luz (lo ya editado queda como vino).
    `editar.py` pasa `--saltos-luz` a fx_pass cuando esto da True; los gates que replican las luces del fx usan la misma función."""
    return not ya_editada(edit, entregable)


def fijar_marcador(edit, entregable=None):
    """Escribe `edit/_luz_default.txt` la 1.ª vez (decisión estable). No pisa uno existente. Devuelve el valor."""
    edit = Path(edit)
    v = "viejo" if ya_editada(edit, entregable) else "nuevo"
    try:
        if edit.exists() and not (edit / MARCADOR).exists():
            (edit / MARCADOR).write_text(v + "\n", encoding="utf-8")
    except OSError:
        pass
    return v
