# -*- coding: utf-8 -*-
"""sub_encima_cartel.py — SUB ENCIMA DEL CARTEL (01-11, Leandro sobre H66-R4 ad2: «el fondo del cartel tapa el sub, poné el sub
ADELANTE nada más»).

    python scripts/componer/sub_encima_cartel.py <tanda> <pieza> [--dry] [--forzar]
    (rc 0 = quemado o no aplica · rc 1 = NO SOPORTADO / falta algo / ffmpeg falló)

OPCIÓN POR PIEZA, declarada como DATO en `_edicion.json[<pieza>]` (o en `_default` para toda la tanda):

    "sub_encima_cartel": true          (default: false = el orden de siempre, la caja del cartel ENCIMA del sub)

CÓMO (lo arma `editar.py` en el paso `cartel`; este script es el ÚLTIMO eslabón de ese paso):
  1. la cadena de rótulos + carteles (`rotulo_dia.py` / `texto_pantalla.py`) parte de la BASE SIN SUBTÍTULOS — la misma que quema
     `subs.py`: `edit/av_nosubs.mp4`, o `av_nosubs_detras.mp4` si el master.ass trae presets «detrás» — en vez de `final.mp4`.
     Las salidas y sidecars se llaman igual que siempre (`final_rot_N.mp4`, `final_txt_N.*`, `final_txt.mp4/.json/.png`).
  2. ESTE script quema `edit/master.ass` sobre `final_txt.mp4` con el MISMO filtro y codificador que `subs.py`
     (`subtitles=…:fontsdir=edit/fonts`, `venc(job.crf o 18)`, yuv420p, audio copiado) y reemplaza `final_txt.mp4`.
  → base · cartel · sub, cada capa UNA sola vez (el sub NO se quema dos veces: sin sombra/borde acumulado fuera de la caja) y las
    mismas generaciones de codificado que el orden de siempre. `final.mp4` sigue siendo «sólo subtítulos» (lo usan los gates que
    miden el sub contra `av_nosubs` y el cartel por diferencia `final_txt − final`).
  Idempotente: deja `edit/_sub_encima_marca.json` con el mtime de `final_txt.mp4`; si final_txt no cambió desde la marca, no vuelve
  a quemar (`--forzar` sí). Re-correr el paso `cartel` rehace final_txt desde la base, así que vuelve a quemar.

NO SOPORTADO (rc 1, se dice; el paso `cartel` queda en rojo — nunca sale el orden viejo en silencio): subtítulo de Remotion
(`estilo` robles, o ugc-dinamico sin `"motor": "ass"`) · falta `edit/master.ass` o la base.
Lo respetan: `editar.py` (`--desde subs|cartel`, `--hasta fx`), `fx` / `post_fx` / cards (parten de `final_txt.mp4`), `parche_ventana.py`
(misma inversión dentro de la ventana) y el completo (`hook_mas_cuerpo*.py` toma el entregable / `final_sinmusica`).
Copia previa del motor: `_backup-motor/2026-11-01-sub-encima-cartel/`.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
EDIC = Path(__file__).resolve().parents[2]
SKILL = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll")
CLAVE = "sub_encima_cartel"
MARCA = "_sub_encima_marca.json"


def activo(cfg_pieza):
    """¿La pieza declara el sub encima del cartel? Sólo `true` explícito (default = orden de siempre)."""
    return (cfg_pieza or {}).get(CLAVE) is True


def base_sin_subs(edit):
    """La base que quema `subs.py` (`_BASE`): `av_nosubs_detras.mp4` si el master.ass trae presets «detrás», si no `av_nosubs.mp4`."""
    edit = Path(edit)
    ass = edit / "master.ass"
    det = edit / "av_nosubs_detras.mp4"
    try:
        if det.exists() and ass.exists() and ",PresetDetras," in ass.read_text(encoding="utf-8", errors="replace"):
            return det
    except OSError:
        pass
    return edit / "av_nosubs.mp4"


def motivo_no_soportado(cfg_pieza, edit):
    """None si se puede; si no, el motivo (texto)."""
    est = str((cfg_pieza or {}).get("estilo") or "").lower()
    # mismo criterio que editar.py (paso subs): robles = siempre Remotion · ugc-dinamico = Remotion salvo `"motor": "ass"`
    if est == "robles" or (est == "ugc-dinamico" and ((cfg_pieza or {}).get("motor") or "remotion") != "ass"):
        return (f"el subtítulo de esta pieza lo quema Remotion (estilo {est}): no hay un master.ass que re-quemar encima del cartel "
                f"(sacá `{CLAVE}` o usá `\"motor\": \"ass\"`)")
    edit = Path(edit)
    if not (edit / "master.ass").exists():
        return "falta edit/master.ass (correr el paso `subs` antes)"
    if not base_sin_subs(edit).exists():
        return f"falta la base sin subtítulos {base_sin_subs(edit).name}"
    return None


def crf_job(edit):
    try:
        return json.loads((Path(edit) / "job.json").read_text(encoding="utf-8")).get("crf", 18)
    except Exception:
        return 18


def filtro_ass(edit):
    """El MISMO `-vf` que `subs.py` (rutas con «:» escapado)."""
    edit = Path(edit)
    assp = (edit / "master.ass").as_posix().replace(":", "\\:")
    fd = (edit / "fonts").as_posix().replace(":", "\\:")
    return f"subtitles='{assp}':fontsdir='{fd}'"


def quemar(edit, src, dst, crf=None):
    """master.ass sobre `src` → `dst` (mismo filtro/codificador que subs.py). Devuelve (rc, stderr_cola)."""
    if str(SKILL) not in sys.path:
        sys.path.insert(0, str(SKILL))
    from venc import venc
    crf = crf_job(edit) if crf is None else crf
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(src), "-vf", filtro_ass(edit), *venc(crf), "-pix_fmt", "yuv420p",
           "-c:a", "copy", str(dst)]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode, (r.stderr or "")[-1200:]


def _tanda(t):
    p = Path(t)
    if p.is_dir():
        return p.resolve()
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    import tanda_nombre as _TN
    return _TN.dl_dir(t)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    dry, forzar = "--dry" in argv, "--forzar" in argv
    pos = [a for a in argv if not a.startswith("--")]
    if len(pos) != 2:
        print(__doc__)
        return 2
    tanda = _tanda(pos[0])
    pieza = pos[1]
    if not tanda or not Path(tanda).is_dir():
        print(f"!! sub_encima_cartel: no encuentro la tanda {pos[0]}")
        return 1
    edit = Path(tanda) / pieza / "edit"
    try:
        ed = json.loads((Path(tanda) / "_edicion.json").read_text(encoding="utf-8"))
    except Exception:
        ed = {}
    cfg_p = {**(ed.get("_default") or {}), **(ed.get(pieza) or {})}
    if not activo(cfg_p) and not forzar:
        print(f"   – {pieza}: sin `{CLAVE}: true` — nada que hacer (orden de siempre)")
        return 0
    mot = motivo_no_soportado(cfg_p, edit)
    if mot:
        print(f"   !! {pieza}: {CLAVE} NO SOPORTADO — {mot}")
        return 1
    ft = edit / "final_txt.mp4"
    if not ft.exists():
        print(f"   !! {pieza}: {CLAVE}: falta {ft.name} (el paso `cartel` tiene que dejarlo, dibujado sobre {base_sin_subs(edit).name})")
        return 1
    marca = edit / MARCA
    m = {}
    try:
        m = json.loads(marca.read_text(encoding="utf-8")) if marca.exists() else {}
    except Exception:
        m = {}
    if not forzar and m.get("mtime_ns") == ft.stat().st_mtime_ns:
        print(f"   = {pieza}: sub ya quemado encima del cartel en {ft.name} (marca al día) — no se repite")
        return 0
    print(f"   sub encima del cartel: master.ass → {ft.name} (cartel dibujado sobre {base_sin_subs(edit).name})" + ("  [DRY]" if dry else ""))
    if dry:
        return 0
    tmp = edit / "_final_txt_sub_encima.tmp.mp4"
    rc, err = quemar(edit, ft, tmp)
    if rc != 0 or not tmp.exists() or tmp.stat().st_size < 10_000:
        print(f"   !! {pieza}: {CLAVE}: ffmpeg falló (rc {rc}): {err}")
        tmp.unlink(missing_ok=True)
        return 1
    os.replace(tmp, ft)
    marca.write_text(json.dumps({"mtime_ns": ft.stat().st_mtime_ns, "base": base_sin_subs(edit).name, "crf": crf_job(edit)},
                                ensure_ascii=False), encoding="utf-8")
    print(f"OK -> {ft} (sub encima del cartel)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
