# -*- coding: utf-8 -*-
"""musica_ref_pendiente.py — ¿hay referencias SIN MEDIR que cambian la música de alguna pieza? (14-11, Ola 1 · ítem 5)
+ qué música le toca a la pieza según SU referencia (16-11: parcial → sin música de fondo, `pista_de_ref`)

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

    MRP.pista_de_ref(r)              -> "referencias/…wav" | "" | None   (r = `_musica.json` referencias[x])
    MRP.piezas_musica(mj)            -> {pieza: pista | ""}   pieza → música de SU referencia, con la regla de abajo

REGLA (Leandro 16-11, H77 ad1/ad5 «quitalo» · «dejarlo sin musica de fondo»): referencia con música PARCIAL (menos de
`decisiones/musica_ref.json` fraccion_min_cama de sus tramos con «Music») → la réplica va SIN música de fondo (""),
nunca con la pista sin voz ENTERA de cama (lo que hacía `musica_referencias.py`: marcaba «⚠ PARCIAL» y la ponía igual;
en H77 eran rumble, vasos, hielo y voz filtrada de la ref, levantados por la normalización a −32 LUFS). La ref SIN
música sigue yendo al montón por tono (None). `piezas_musica` DERIVA de `referencias` + `mapa`, así un `_musica.json`
escrito antes del 16-11 también sale bien sin re-medir. Una sola regla para el que escribe (`musica_referencias.py`) y
los que leen (`editar.py`, `prellenar_edicion.py`, `ficha_pieza.py`, `armar_storyboard.py`, `pieza_info.py`,
`entregar.py`). Test: scripts/verificar/test_musica_ref_parcial.py.
"""
from pathlib import Path

VIDEO = {".mp4", ".mov", ".m4a", ".mp3", ".wav", ".webm", ".mkv"}   # = musica_referencias.VIDEO (lo que mide)


def _frac_min():
    try:
        from comun import decisiones
    except ImportError:                     # importado con scripts/comun en el path (musica_referencias.py)
        import decisiones
    return float(decisiones.valor("musica_ref", "fraccion_min_cama"))


def pista_de_ref(r):
    """Música que le toca a la pieza que replica la referencia `r` (`_musica.json` referencias[x]):
    su pista sin voz (ruta relativa a MUSIC/) · "" = SIN música de fondo (ref PARCIAL, Leandro 16-11) ·
    None = la ref no tiene música (→ montón por tono, Leandro 30-09)."""
    if not r or not r.get("musica") or not r.get("archivo"):
        return None
    frac = r.get("fraccion_con_musica")
    parcial = r.get("parcial") if frac is None else frac < _frac_min()
    return "" if parcial else r["archivo"]


def piezas_musica(mj):
    """{pieza: pista | ""} de un `_musica.json` (dict). Las piezas del `mapa` se derivan con `pista_de_ref`; lo que no
    se puede derivar (pieza sin ref medida) queda como venía en `piezas`."""
    mj = mj or {}
    refs, out = mj.get("referencias") or {}, dict(mj.get("piezas") or {})
    for p, ref in (mj.get("mapa") or {}).items():
        if ref in refs:
            v = pista_de_ref(refs[ref])
            if v is None:
                out.pop(p, None)
            else:
                out[p] = v
    return out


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
