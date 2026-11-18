# -*- coding: utf-8 -*-
"""musica_ref_pendiente.py — ¿hay referencias SIN MEDIR que cambian la música de alguna pieza? (14-11, Ola 1 · ítem 5)

    sys.path.insert(0, "<EdicionClaude>/scripts"); from comun import musica_ref_pendiente as MRP
    MRP.sin_medir(tdir)              -> [Path]   videos de `<T>/_referencias/` sin `_musica.json`
    MRP.afectadas(ed, piezas)        -> [pieza]  las que NO tienen "music" propia en `_edicion.json`
    MRP.linea(tdir, piezas)          -> "MÚSICA: …" el aviso, con el comando que lo resuelve

REGLA (Leandro 30-09): la pieza que replica una referencia va con LA MÚSICA DE ESA REFERENCIA sin voz; la mide
`scripts/musica/musica_referencias.py` (→ `_referencias/_musica.json`). Pero la medición SÓLO cambia la música de una
pieza que no la trae escrita: con "music" propia en `_edicion.json` (también "" = sin música) esa gana siempre
(`editar.Cfg.get`). Por eso (revisión real 14-11 B.7) «!! MÚSICA: N referencias sin medir» en CADA corrida de H74, con
todas las piezas con su "music", era ruido que nadie podía resolver desde la corrida. Ahora el aviso sale sólo donde se
puede actuar:
  · `scripts/guion/prellenar_edicion.py` — al DECIDIR la música: si la pieza no tiene y las referencias no están
    medidas, NO pone una del montón a ciegas (después nadie la saca): avisa una vez con el comando.
  · `editar.aviso_musica_referencias` — sólo si alguna pieza de ESA corrida no tiene "music" (la medición le cambia
    la música a esa pieza ahora).
Test: scripts/verificar/test_musica_ref_pendiente.py.
"""
from pathlib import Path

VIDEO = {".mp4", ".mov", ".m4a", ".mp3", ".wav", ".webm", ".mkv"}   # = musica_referencias.VIDEO (lo que mide)


def sin_medir(tdir):
    """Videos de `<tdir>/_referencias/` cuando todavía no hay `_musica.json`; [] si ya están medidos o no hay refs."""
    refs = Path(tdir) / "_referencias"
    if not refs.is_dir() or (refs / "_musica.json").exists():
        return []
    return sorted(p for p in refs.iterdir() if p.is_file() and p.suffix.lower() in VIDEO)


def afectadas(ed, piezas):
    """Piezas a las que la medición les cambia la música: sin clave "music" propia en `_edicion.json`."""
    return [p for p in piezas
            if "music" not in ((ed or {}).get(p) if isinstance((ed or {}).get(p), dict) else {})]


def linea(tdir, piezas):
    n = len(sin_medir(tdir))
    return (f"MÚSICA: {n} referencia(s) sin medir y {', '.join(piezas)} sin \"music\" propia → "
            f".venv-voz/Scripts/python scripts/musica/musica_referencias.py {tdir}   "
            f"(una vez por tanda; la pieza va con la música de SU referencia, Leandro 30-09)")
