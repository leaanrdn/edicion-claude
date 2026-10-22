"""V8b — configuración de APERTURA del editor de retoques (lectura/escritura de los flags de fx_pass dentro de `fx`).

La apertura vive en el string `fx` de `_edicion.json` (`<pieza>.fx` o `_default.fx`), que editar.py parte con .split() y le
pasa a fx_pass.py. Este módulo lo LEE (→ dict `apertura`) y lo REESCRIBE sin tocar los demás flags.

  apertura = {tipo: agresiva|estandar, zoom, frames, leak_speed, sfx, sfx_vol}
  Defaults = los de fx_pass.py (agresiva · 1.20 · 4 · 2.4 · Fast Whoosh 10.WAV · 0.75).
  ⛔⛔ «El sonido de apertura jamás se quita»: no hay `off` ni volumen 0 (SFX_VOL_MIN); sólo el tipo, el zoom, la luz y el sonido.
  Con tipo=agresiva fx_pass IGNORA zoom y frames (el pre-paso apertura_agresiva.py fija 2,85x/0,30 s): la página lo avisa.
  `--apertura-sfx` va con ruta SIN espacios (editar.py parte `fx` por espacios): los .WAV con espacio se copian a SONIDOS/apertura/.
"""
import shutil
import sys
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
SND = EDIC / "SONIDOS"
SND_AP = SND / "apertura"
DEF = {"tipo": "agresiva", "zoom": 1.2, "frames": 4, "leak_speed": 2.4, "sfx": "Fast Whoosh 10.WAV", "sfx_vol": 0.75}
SFX_OFRECIDOS = ["Fast Whoosh 10.WAV", "Whoosh Large.WAV", "Ding.WAV"]
SFX_VOL_MIN = 0.2
FLAGS = ("--apertura", "--zoom", "--zoom-frames", "--leak-speed", "--apertura-sfx", "--sfx-vol")


def fx_de(ed, p, edit=None):
    """el string `fx` efectivo de la pieza (pieza > _default > default de editar.py).
    20-10 («nunca luz»): el default de editar.py depende de la pieza (nueva = `--every 0`, ya editada = `--every 1`;
    scripts/comun/fx_default.py). Con `edit` (carpeta `<pieza>/edit`) se calcula igual que el motor; sin él, el viejo."""
    ed = ed or {}
    dflt = "--every 1 --solo-apertura"
    if edit is not None:
        try:
            if str(EDIC / "scripts") not in sys.path:
                sys.path.insert(0, str(EDIC / "scripts"))
            from comun import fx_default as _fxd
            dflt = _fxd.fx_por_defecto(edit)
        except Exception:  # noqa: BLE001
            pass
    return str((ed.get(p) or {}).get("fx", (ed.get("_default") or {}).get("fx", dflt)))


def leer(fx):
    """fx (string) → apertura efectiva (defaults donde el fx no dice nada)."""
    a, t = dict(DEF), str(fx).split()
    for i, k in enumerate(t):
        v = t[i + 1] if i + 1 < len(t) else None
        try:
            if k == "--apertura" and v in ("agresiva", "estandar"):
                a["tipo"] = v
            elif k == "--zoom":
                a["zoom"] = float(v)
            elif k == "--zoom-frames":
                a["frames"] = int(float(v))
            elif k == "--leak-speed":
                a["leak_speed"] = float(v)
            elif k == "--sfx-vol":
                a["sfx_vol"] = float(v)
            elif k == "--apertura-sfx":
                a["sfx"] = v.replace("\\", "/").split("/")[-1].replace("_", " ") if v else a["sfx"]
                if v and not any(a["sfx"].lower() == s.lower() for s in SFX_OFRECIDOS):
                    a["sfx"] = v.replace("\\", "/").split("/")[-1]
        except (TypeError, ValueError):
            pass
    return a


def hay_luces(fx):
    """¿el fx pone luces en los cortes? (`--every 0` = ninguna → la velocidad de la luz no se nota)."""
    t = str(fx).split()
    return not ("--every" in t and t.index("--every") + 1 < len(t) and t[t.index("--every") + 1] == "0")


def sfx_archivo(nombre):
    """nombre mostrado ('Whoosh Large.WAV') → archivo real en SONIDOS (resuelve mayúsculas)."""
    for f in SND.iterdir():
        if f.is_file() and f.name.lower() == str(nombre).lower():
            return f
    return None


def iguales(a, b):
    return (a["tipo"] == b["tipo"] and abs(a["zoom"] - b["zoom"]) < 1e-6 and a["frames"] == b["frames"]
            and abs(a["leak_speed"] - b["leak_speed"]) < 1e-6 and a["sfx"].lower() == b["sfx"].lower()
            and abs(a["sfx_vol"] - b["sfx_vol"]) < 1e-6)


def normalizar(c, base):
    """lo que mandó la página → apertura válida (sin 'off', volumen > 0, sonido de la lista)."""
    a = dict(base)
    if c.get("tipo") in ("agresiva", "estandar"):
        a["tipo"] = c["tipo"]
    for k, lo, hi, cast in (("zoom", 1.0, 1.6, float), ("frames", 2, 12, int), ("leak_speed", 1.0, 5.0, float), ("sfx_vol", SFX_VOL_MIN, 1.0, float)):
        try:
            a[k] = min(hi, max(lo, cast(c[k]))) if c.get(k) is not None else a[k]
        except (TypeError, ValueError):
            pass
    if c.get("sfx") and sfx_archivo(c["sfx"]) and any(c["sfx"].lower() == s.lower() for s in SFX_OFRECIDOS):
        a["sfx"] = sfx_archivo(c["sfx"]).name
    return a


def escribir(fx, a):
    """fx con los flags de apertura reemplazados: sólo se agregan los que difieren del default de fx_pass.
    → (fx nuevo, [archivo copiado a SONIDOS/apertura/ si hizo falta])."""
    t, out, i = str(fx).split(), [], 0
    while i < len(t):
        if t[i] in FLAGS:
            i += 2
            continue
        out.append(t[i])
        i += 1
    if a["tipo"] != DEF["tipo"]:
        out += ["--apertura", a["tipo"]]
    if a["tipo"] == "estandar":                # con agresiva fx_pass ignora zoom y frames: no se escriben
        if abs(a["zoom"] - DEF["zoom"]) > 1e-6:
            out += ["--zoom", f"{a['zoom']:g}"]
        if a["frames"] != DEF["frames"]:
            out += ["--zoom-frames", str(a["frames"])]
    if abs(a["leak_speed"] - DEF["leak_speed"]) > 1e-6:
        out += ["--leak-speed", f"{a['leak_speed']:g}"]
    if abs(a["sfx_vol"] - DEF["sfx_vol"]) > 1e-6:
        out += ["--sfx-vol", f"{a['sfx_vol']:g}"]
    copiados = []
    if a["sfx"].lower() != DEF["sfx"].lower():
        f = sfx_archivo(a["sfx"])
        if f is not None:
            dest = f
            if " " in str(f):
                dest = SND_AP / f.name.replace(" ", "_")
                copiados.append((f, dest))
            out += ["--apertura-sfx", str(dest).replace("\\", "/")]
    return " ".join(out), copiados


def copiar(copiados):
    for src, dest in copiados:
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not dest.exists():
            shutil.copy2(src, dest)
