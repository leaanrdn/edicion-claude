# -*- coding: utf-8 -*-
"""sub_encima_cartel.py — ORDEN DE CAPAS: primero el CARTEL, después el SUB (01-11 15:1x, Leandro: «primero cartel, luego subs»;
nació el 01-11 sobre H66-R4 ad2: «el fondo del cartel tapa el sub, poné el sub ADELANTE nada más»).

    python scripts/componer/sub_encima_cartel.py <tanda> <pieza> [--dry]
    (rc 0 = quemado o no aplica · rc 1 = NO SOPORTADO / falta algo / ffmpeg falló / la cadena del cartel no corrió)

DEFAULT ENCENDIDO (01-11 15:1x). `_edicion.json[<pieza>]` (o `_default`):

    sin la clave                      → orden NUEVO: base · cartel · sub encima (salvo los casos de abajo, que lo dicen)
    "sub_encima_cartel": false        → orden VIEJO: base · sub · cartel encima (la caja del cartel tapa el sub)
    "sub_encima_cartel": true         → orden NUEVO forzado (pieza entregada en el orden viejo → pasa al nuevo; imposible = ROJO)

ÚNICA FUENTE DE VERDAD = `decidir(cfg_pieza, edit)` (la leen `editar.py`, `parche_ventana.py`, `texto_vs_cara_final.py` y este
script). Sin la clave, el orden VIEJO queda — y se DICE en el log, nunca en silencio — cuando:
  · el subtítulo lo quema REMOTION (`estilo` robles, o ugc-dinamico sin `"motor": "ass"`): no hay master.ass que re-quemar;
  · la pieza ya está ENTREGADA en el orden viejo (`edit/final_txt.mp4` SIN `edit/_sub_encima_marca.json`, o la marca dice
    «viejo»): toda corrección (`editar.py --desde subs|cartel`, `parche_ventana.py`) conserva el orden con que se entregó;
  · falta `edit/master.ass` o la base sin subtítulos;
  · `final.mp4` NO es el quemado de subs.py sobre la base (su audio no es el de la base: `prefijo_sufijo --sin-fuentes`,
    `sfx_presets`, una mezcla a mano): partir de la base perdería eso.
  Con `true` explícito cualquiera de esos casos (salvo «entregada») es ROJO (el paso no corre), como antes.

CÓMO (lo arma `editar.py` en el paso `cartel`; este script es el ÚLTIMO eslabón de ese paso):
  0. `editar.py` escribe la MARCA con el orden decidido ANTES de la cadena (`fijar_orden`): un corte a mitad no deja la pieza
     «sin marca» (= vieja) y la próxima corrida sigue en el mismo orden.
  1. la cadena de rótulos + carteles (`rotulo_dia.py` / `texto_pantalla.py`) parte de la BASE SIN SUBTÍTULOS — la misma que quema
     `subs.py`: `edit/av_nosubs.mp4`, o `av_nosubs_detras.mp4` si el master.ass trae presets «detrás» — en vez de `final.mp4`.
     Las salidas y sidecars se llaman igual que siempre (`final_rot_N.mp4`, `final_txt_N.*`, `final_txt.mp4/.json/.png`).
  2. ESTE script quema `edit/master.ass` sobre `final_txt.mp4` con el MISMO filtro y codificador que `subs.py`
     (`subtitles=…:fontsdir=edit/fonts`, `venc(job.crf o 18)`, yuv420p, audio copiado) y reemplaza `final_txt.mp4`.
  → base · cartel · sub, cada capa UNA sola vez (el sub NO se quema dos veces) y las MISMAS generaciones de codificado que el orden
    viejo (2 hasta final_txt). `final.mp4` sigue siendo «sólo subtítulos» (lo usan los gates que miden el sub contra `av_nosubs`
    y el cartel por diferencia `final_txt − final`).
  Sin cartel ni rótulos no hay orden que decidir: el paso no quema nada (los íconos solos van sobre final.mp4, como siempre).
  MARCA `edit/_sub_encima_marca.json`: {"orden": "nuevo"|"viejo", "mtime_ns": <de final_txt al quemar>, …}. Si final_txt no cambió
  desde la marca, no se vuelve a quemar; si la marca está «pendiente» y final_txt NO cambió desde que se armó el paso (la cadena
  del cartel no corrió), NO se quema (evita el sub doble) y sale rc 1.
Lo respetan: `editar.py` (`--desde subs|cartel`, `--hasta fx`), `fx` / `post_fx` / cards (parten de `final_txt.mp4`), `parche_ventana.py`
(misma inversión dentro de la ventana; cambiar el orden de una entregada por ventana = `true`/`false` explícito) y el completo
(`hook_mas_cuerpo*.py` toma el entregable / `final_sinmusica`).
Copias previas del motor: `_backup-motor/2026-11-01-sub-encima-cartel/` · `_backup-motor/2026-11-01-sub-encima-default/`.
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
NUEVO, VIEJO = "nuevo", "viejo"
DEFAULT = True      # 01-11 15:1x (Leandro: «primero cartel, luego subs»): sin la clave, el sub va ENCIMA del cartel


def explicito(cfg_pieza):
    """True / False si la pieza (o `_default`) declara la clave con un booleano; None si no la declara (o no es booleano)."""
    v = (cfg_pieza or {}).get(CLAVE)
    return v if isinstance(v, bool) else None


def activo(cfg_pieza, edit=None):
    """¿Sub ENCIMA del cartel? Sin `edit`: lo declarado, con el DEFAULT (sólo `false` explícito lo apaga). Con `edit`: el orden
    EFECTIVO de `decidir` (pieza entregada, Remotion, base…)."""
    if edit is None:
        e = explicito(cfg_pieza)
        return DEFAULT if e is None else e
    d = decidir(cfg_pieza, edit, procedencia=False)
    return d["orden"] == NUEVO and not d["rojo"]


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


def es_remotion(cfg_pieza):
    est = str((cfg_pieza or {}).get("estilo") or "").lower()
    # mismo criterio que editar.py (paso subs): robles = siempre Remotion · ugc-dinamico = Remotion salvo `"motor": "ass"`
    return est == "robles" or (est == "ugc-dinamico" and ((cfg_pieza or {}).get("motor") or "remotion") != "ass")


def motivo_no_soportado(cfg_pieza, edit):
    """None si el orden nuevo se puede armar; si no, el motivo (texto)."""
    if es_remotion(cfg_pieza):
        est = str((cfg_pieza or {}).get("estilo") or "").lower()
        return f"subtítulo de Remotion (estilo {est}): no hay un master.ass que re-quemar encima del cartel"
    edit = Path(edit)
    if not (edit / "master.ass").exists():
        return "falta edit/master.ass (correr el paso `subs` antes)"
    if not base_sin_subs(edit).exists():
        return f"falta la base sin subtítulos {base_sin_subs(edit).name}"
    return None


def audio_huella(mp4):
    """MD5 de los PAQUETES de audio (sin decodificar, ~0,1 s): subs.py copia el audio de la base (`-c:a copy`)."""
    try:
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-map", "0:a:0", "-c", "copy", "-f", "md5", "-"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    except Exception:  # noqa: BLE001
        return None
    return r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else None


def motivo_procedencia(edit):
    """None si `final.mp4` es el quemado de subs.py sobre la base (mismo audio, paquete a paquete); si no, el motivo. Partir de la
    base perdería lo que se le hizo a final.mp4 DESPUÉS de `subs` (prefijo/sufijo sin fuentes, pops de presets, mezcla a mano)."""
    edit = Path(edit)
    fm, base = edit / "final.mp4", base_sin_subs(edit)
    if not fm.exists() or not base.exists():
        return None
    a, b = audio_huella(fm), audio_huella(base)
    if a is None or b is None or a == b:
        return None
    return (f"final.mp4 no sale de {base.name} (su audio es otro: algo lo rehízo después de `subs` — prefijo_sufijo sin fuentes, "
            f"sfx_presets, mezcla a mano); dibujar el cartel sobre la base lo perdería")


def leer_marca(edit):
    try:
        m = json.loads((Path(edit) / MARCA).read_text(encoding="utf-8"))
        return m if isinstance(m, dict) else {}
    except Exception:  # noqa: BLE001
        return {}


def orden_en_disco(edit):
    """El orden con que QUEDÓ la pieza: «nuevo» / «viejo» según la marca (las marcas del 01-11 sin «orden» = nuevo); sin marca,
    «viejo» si hay `final_txt.mp4` (entregada antes del default) y None si no (pieza sin cartel hecho = nueva)."""
    edit = Path(edit)
    m = leer_marca(edit)
    if m:
        return m.get("orden") if m.get("orden") in (NUEVO, VIEJO) else NUEVO
    return VIEJO if (edit / "final_txt.mp4").exists() else None


def decidir(cfg_pieza, edit, procedencia=True):
    """ÚNICA fuente de verdad del orden de capas del paso cartel. → dict:
    orden «nuevo»|«viejo» · motivo (texto para el log) · rojo (True = `true` explícito imposible: el paso NO corre) ·
    explicito (True/False/None) · entregada (orden en disco: «nuevo»|«viejo»|None).
    `procedencia=False` saltea el chequeo de audio final.mp4 ↔ base (parche_ventana, gates)."""
    edit = Path(edit)
    exp = explicito(cfg_pieza)
    prev = orden_en_disco(edit)
    raw = (cfg_pieza or {}).get(CLAVE)
    nota = f" (`{CLAVE}`: «{raw}» no es true/false: se ignora)" if raw is not None and exp is None else ""
    d = {"explicito": exp, "entregada": prev, "rojo": False}
    if exp is False:
        return {**d, "orden": VIEJO, "motivo": f"`\"{CLAVE}\": false` explícito"}
    mot = motivo_no_soportado(cfg_pieza, edit)
    if not mot and exp is None and prev == VIEJO:
        return {**d, "orden": VIEJO, "motivo": "pieza ya ENTREGADA en el orden viejo (final_txt.mp4 sin marca, o marca «viejo»): "
                                               f"conserva su orden; `\"{CLAVE}\": true` la pasa al nuevo" + nota}
    if not mot and procedencia:
        mot = motivo_procedencia(edit)
    if mot:
        if exp is True:
            return {**d, "orden": NUEVO, "rojo": True,
                    "motivo": f"{mot} (sacá `{CLAVE}` o, con Remotion, usá `\"motor\": \"ass\"`)"}
        return {**d, "orden": VIEJO, "motivo": mot + nota}
    if exp is True:
        return {**d, "orden": NUEVO, "motivo": f"`\"{CLAVE}\": true` explícito"
                + (" — la pieza estaba en el orden VIEJO: pasa al nuevo" if prev == VIEJO else "")}
    return {**d, "orden": NUEVO, "motivo": ("pieza ya en el orden nuevo (marca)" if prev == NUEVO else "pieza nueva: DEFAULT") + nota}


def texto_orden(dec):
    """La línea VISIBLE del log (nunca en silencio)."""
    if dec["orden"] == NUEVO:
        return f"orden de capas NUEVO (cartel → sub ENCIMA): {dec['motivo']}"
    return f"orden viejo (sub → cartel encima): {dec['motivo']}"


def fijar_orden(edit, orden):
    """Escribe la marca con el orden decidido ANTES de la cadena del cartel (lo llama `editar.py`, nunca en seco). En «nuevo» queda
    PENDIENTE con el mtime previo de final_txt: este script quema sólo si la cadena rehízo final_txt."""
    edit = Path(edit)
    ft = edit / "final_txt.mp4"
    m = {"orden": orden}
    if orden == NUEVO:
        m.update({"pendiente": True, "ft_previo_ns": ft.stat().st_mtime_ns if ft.exists() else 0})
    (edit / MARCA).write_text(json.dumps(m, ensure_ascii=False), encoding="utf-8")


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
    dry = "--dry" in argv
    if "--forzar" in argv:
        print("   ⚠ sub_encima_cartel: `--forzar` ya no existe (re-quemar sobre un final_txt que YA tiene el sub = sub doble): "
              "re-correr el paso `cartel` (`editar.py <T> <p> --desde cartel --hasta fx`)")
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
    # editar.py ya decidió (con el chequeo de procedencia) y dejó la marca: acá alcanza con lo que dice el disco
    dec = decidir(cfg_p, edit, procedencia=False)
    if dec["rojo"]:
        print(f"   !! {pieza}: `{CLAVE}: true` NO SOPORTADO — {dec['motivo']}")
        return 1
    if dec["orden"] != NUEVO:
        print(f"   – {pieza}: {texto_orden(dec)} — nada que quemar")
        return 0
    ft = edit / "final_txt.mp4"
    if not ft.exists():
        print(f"   !! {pieza}: {CLAVE}: falta {ft.name} (el paso `cartel` tiene que dejarlo, dibujado sobre {base_sin_subs(edit).name})")
        return 1
    m = leer_marca(edit)
    if not m:
        print(f"   !! {pieza}: {CLAVE}: {ft.name} SIN marca = hecho en el orden viejo (ya trae el sub): no se quema encima (sub doble) "
              f"— re-correr el paso `cartel` (`editar.py <T> {pieza} --desde cartel --hasta fx`)")
        return 1
    if m.get("mtime_ns") == ft.stat().st_mtime_ns:
        print(f"   = {pieza}: sub ya quemado encima del cartel en {ft.name} (marca al día) — no se repite")
        return 0
    if m.get("pendiente") and m.get("ft_previo_ns") == ft.stat().st_mtime_ns:
        print(f"   !! {pieza}: {CLAVE}: {ft.name} no cambió desde que se armó el paso (la cadena del cartel no corrió o falló): "
              f"NO se quema (sería un sub doble sobre el final_txt anterior)")
        return 1
    if not m.get("pendiente"):
        print(f"   !! {pieza}: {CLAVE}: {ft.name} cambió desde la marca y nadie la dejó pendiente (¿otro script lo rehízo?): no se quema "
              f"a ciegas — re-correr el paso `cartel`")
        return 1
    print(f"   sub encima del cartel: master.ass → {ft.name} (cartel dibujado sobre {base_sin_subs(edit).name})" + ("  [DRY]" if dry else ""))
    if dry:
        return 0
    tmp = edit / "_final_txt_sub_encima.tmp.mp4"
    rc, err = quemar(edit, ft, tmp)
    if rc != 0 or not tmp.exists() or tmp.stat().st_size < 10_000:
        que = f"ffmpeg falló (rc {rc})" if rc else f"la salida falta o pesa < 10 KB ({tmp.stat().st_size if tmp.exists() else 0} B)"
        print(f"   !! {pieza}: {CLAVE}: {que}: {err}")
        tmp.unlink(missing_ok=True)
        return 1
    os.replace(tmp, ft)
    (edit / MARCA).write_text(json.dumps({"orden": NUEVO, "mtime_ns": ft.stat().st_mtime_ns, "base": base_sin_subs(edit).name,
                                          "crf": crf_job(edit)}, ensure_ascii=False), encoding="utf-8")
    print(f"OK -> {ft} (sub encima del cartel)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
