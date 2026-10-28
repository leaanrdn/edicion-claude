# -*- coding: utf-8 -*-
"""BANDERA NON-STOP (28-10, control de gasto). La prende el coordinador cuando Leandro dice «NON-STOP» y la apaga al
terminar. Mientras está prendida:
  · `.claude/hooks/candados.py` rechaza Workflows de revisión / refutación / verificación;
  · la barra del medidor muestra «NON-STOP»;
  · si además `relevo` = probar|on, al llegar al CORTE de contexto en un punto seguro el coordinador se RELEVA solo
    (`scripts/sistema/relevo_chat.py`): `probar` simula y anota; `on` lanza el chat nuevo (`claude -p`).
Vence sola a las 24 h (o a las --horas que se pidan), así nunca queda prendida de un día para el otro.

La bandera vive FUERA del repo (`~/.claude/control_contexto/nonstop.json`): la ven todas las sesiones y worktrees
y no ensucia git. También vale el archivo vacío del diseño original `analisis/_tiempos/nonstop.on` (24 h).

Uso:
  python scripts/sistema/nonstop.py on [--horas 14] [--relevo off|probar|on]
  python scripts/sistema/nonstop.py off
  python scripts/sistema/nonstop.py estado
"""
import datetime as _dt
import json
import os
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
RUTA = Path(os.environ.get("NONSTOP_FLAG") or os.path.expanduser("~/.claude/control_contexto/nonstop.json"))
LEGADO = REPO / "analisis" / "_tiempos" / "nonstop.on"
HORAS_DEFECTO = 24
MODOS_RELEVO = ("off", "probar", "on")


def estado():
    """dict de la bandera vigente, o None si está apagada o vencida."""
    ahora = _dt.datetime.now()
    try:
        with open(RUTA, encoding="utf-8") as f:
            d = json.load(f)
        hasta = _dt.datetime.fromisoformat(d.get("hasta") or "")
        if hasta > ahora:
            d.setdefault("relevo", "off")
            return d
    except (OSError, ValueError, TypeError):
        pass
    if not os.environ.get("NONSTOP_FLAG"):
        try:
            if ahora.timestamp() - LEGADO.stat().st_mtime < HORAS_DEFECTO * 3600:
                return {"desde": "", "hasta": "", "relevo": "off", "origen": str(LEGADO)}
        except OSError:
            pass
    return None


def activo():
    return estado() is not None


def modo_relevo():
    d = estado()
    m = (d or {}).get("relevo", "off")
    return m if d and m in MODOS_RELEVO else "off"


def prender(horas=HORAS_DEFECTO, relevo="off"):
    ahora = _dt.datetime.now()
    d = {"desde": ahora.isoformat(timespec="seconds"),
         "hasta": (ahora + _dt.timedelta(hours=horas)).isoformat(timespec="seconds"),
         "relevo": relevo if relevo in MODOS_RELEVO else "off"}
    RUTA.parent.mkdir(parents=True, exist_ok=True)
    tmp = RUTA.with_suffix(".tmp")
    tmp.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, RUTA)
    return d


def apagar():
    for p in (RUTA, LEGADO if not os.environ.get("NONSTOP_FLAG") else None):
        if p is None:
            continue
        try:
            p.unlink()
        except OSError:
            pass


def main(a):
    if not a or a[0] == "estado":
        d = estado()
        print(f"NON-STOP prendido hasta {d.get('hasta') or '(24 h desde el archivo)'} · relevo {d.get('relevo')}"
              if d else "NON-STOP apagado")
        return 0
    if a[0] == "on":
        horas = float(a[a.index("--horas") + 1]) if "--horas" in a else HORAS_DEFECTO
        relevo = a[a.index("--relevo") + 1] if "--relevo" in a else "off"
        if relevo not in MODOS_RELEVO:
            print(f"--relevo debe ser {' | '.join(MODOS_RELEVO)}")
            return 2
        d = prender(horas, relevo)
        print(f"NON-STOP prendido hasta {d['hasta']} · relevo {d['relevo']}")
        return 0
    if a[0] == "off":
        apagar()
        print("NON-STOP apagado")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
