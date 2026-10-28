# -*- coding: utf-8 -*-
"""registrar_broll.py — deja ANOTADO de qué clip salió un b-roll que el editor COPIÓ/DERIVÓ (blur, crop, espejo, un cuadro PNG),
para que `broll_reuso_founder.py` (HOOKS FOUNDER: cada b-roll UNA vez en la vida) cuente el clip de ORIGEN como usado.

    python scripts/banco/registrar_broll.py <proy> <adN> <origen> --copia <ruta_copia> [--uso "fondo croma F1 (blur)"]
    python scripts/banco/registrar_broll.py <proy> <adN> <origen> --hacer <copia.mp4> --vf "boxblur=7:2" [--uso ...]   # hace la copia y la anota
    python scripts/banco/registrar_broll.py <proy> <adN> <origen> --cuadro <salida.png> --t 1.2 [--uso ...]            # saca UN cuadro PNG y lo anota
    python scripts/banco/registrar_broll.py <proy> <adN> --nuevo <clip>                                              # FLOW / clip nuevo local (sin origen)

27-10 22:xx (HERRAMIENTA, H66 ad4/ad5): los fondos con blur (`ad4/broll/h66-ad4-c1-blur.mp4`), los recortes (`ad5/broll/f1.mp4`)
y el PNG del insert del oído (`ad5/broll/oido_3d.png`) perdían el nombre del clip de origen y el índice de entregados
no los veía (`--donde` = 0). Escribe UNA fila en `<proy>/_BROLL-USADOS.md` (la crea si falta):
    | adN | <uso> · copia `<copia>` | `<origen>` |
El gate lee esa fila (origen con o sin extensión) y deja de avisar «COPIA SIN ORIGEN» para esa copia. Nunca pisa la copia
si ya existe (`--hacer`/`--cuadro` con salida existente = rc 2). Exit: 0 ok · 2 argumentos/archivo · 1 ffmpeg falló.
"""
import argparse
import subprocess
import sys
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass
try:
    from sistema.sin_ventana import kwargs_sin_ventana
except Exception:  # noqa: BLE001
    def kwargs_sin_ventana(detach=False):
        return {}
import broll_reuso_founder as BRF  # noqa: E402

CABEZA = ("# {proy} — b-roll usado (copias y derivados con su clip de origen)\n\n"
          "> Lo escribe `scripts/banco/registrar_broll.py` (27-10): lo lee `broll_reuso_founder.py` (HOOKS = cada b-roll una vez en la vida).\n\n"
          "| pieza | uso | clip de origen |\n|---|---|---|\n")


def rel(p, proy_dir):
    """Ruta corta para el ledger: relativa al banco, o al proyecto, o absoluta."""
    s = Path(p).resolve().as_posix() if Path(p).exists() else str(p).replace("\\", "/")
    b = BRF.es_del_banco(s)
    if b:
        return b
    try:
        return Path(s).resolve().relative_to(proy_dir.resolve()).as_posix()
    except (ValueError, OSError):
        return s


def ffmpeg(cmd):
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", *cmd], capture_output=True, text=True, **kwargs_sin_ventana())
    if r.returncode:
        print(r.stderr[-1500:])
    return r.returncode


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("proyecto")
    ap.add_argument("pieza")
    ap.add_argument("origen", nargs="?", help="clip del que salió (banco, _stock/, ruta absoluta)")
    ap.add_argument("--copia", help="la copia/derivado que usa la edición (ya hecha)")
    ap.add_argument("--hacer", help="hacer la copia con ffmpeg (-vf) y anotarla")
    ap.add_argument("--vf", default="", help="filtro ffmpeg para --hacer (p. ej. boxblur=7:2, hflip, crop=…)")
    ap.add_argument("--cuadro", help="sacar UN cuadro PNG del clip (para insert_oido / placa) y anotarlo")
    ap.add_argument("--t", type=float, default=0.0, help="segundo del cuadro para --cuadro")
    ap.add_argument("--nuevo", help="clip NUEVO local (Flow, grabado): se anota él mismo, sin origen")
    ap.add_argument("--uso", default="", help="qué es en el video (fondo croma F1, insert del oído…)")
    a = ap.parse_args(argv)
    proy_dir = BRF.dir_proyecto(a.proyecto)
    pz = a.pieza.lower()
    if not BRF.PIEZA_RE.match(pz):
        print(f"!! pieza «{a.pieza}» no es adN")
        return 2
    if a.nuevo:
        origen, copia, uso = a.nuevo, None, a.uso or "clip NUEVO (Flow/grabado)"
    else:
        if not a.origen or not (a.copia or a.hacer or a.cuadro):
            print("!! falta <origen> y una de --copia / --hacer / --cuadro (o --nuevo <clip>)")
            return 2
        origen = a.origen
        src = next((c for c in (Path(origen), proy_dir / origen, BRF.BANCO / origen) if c.is_file()), None)
        if src is None and not (a.copia and (BRF.es_del_banco(origen) or "_stock/" in origen.replace("\\", "/"))):
            print(f"!! no existe el clip de origen {origen}")   # con --copia alcanza la ruta (el medio pudo borrarse)
            return 2
        origen = str(src) if src else origen
        copia = a.copia or a.hacer or a.cuadro
        if (a.hacer or a.cuadro) and Path(copia).exists():
            print(f"!! {copia} ya existe: no se pisa (otro nombre, o --copia si ya está hecha)")
            return 2
        if a.hacer and ffmpeg(["-i", str(src), *(["-vf", a.vf] if a.vf else []), "-an", "-c:v", "libx264", "-crf", "16",
                               "-preset", "medium", "-pix_fmt", "yuv420p", str(copia)]):
            return 1
        if a.cuadro and ffmpeg(["-ss", f"{a.t}", "-i", str(src), "-frames:v", "1", str(copia)]):
            return 1
        uso = a.uso or ("cuadro PNG" if a.cuadro else ("derivado " + (a.vf or "")).strip())
        if len(Path(copia).stem) < 8:
            print(f"   ~ AVISO: «{Path(copia).name}» es un nombre genérico: la clave del gate es el NOMBRE y otra copia igual en otro "
                  f"proyecto daría «USADO» → mejor h<NN>-adN-<qué>{Path(copia).suffix}")
    led = proy_dir / "_BROLL-USADOS.md"
    o = rel(origen, proy_dir)
    fila = f"| {pz} | {uso.strip()}" + (f" · copia `{rel(copia, proy_dir)}`" if copia else "") + f" | `{o}` |\n"
    previo = led.read_text(encoding="utf8") if led.exists() else CABEZA.format(proy=proy_dir.name)
    if fila in previo:
        print(f"= ya estaba anotado en {led.name}: {fila.strip()}")
        return 0
    led.write_text(previo + ("" if previo.endswith("\n") else "\n") + fila, encoding="utf8")
    print(f"OK anotado en {led}: {fila.strip()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
