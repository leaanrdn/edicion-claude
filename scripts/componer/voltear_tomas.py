# -*- coding: utf-8 -*-
"""voltear_tomas.py — voltea (hflip) las tomas de un proyecto FOUNDER cuyo crudo viene ESPEJADO (cámara selfie).

    python scripts/componer/voltear_tomas.py <PROYECTO> [adN …] [--motivo "<cómo se midió>"]

Nació 10-10 (FOUNDER H21): se había hecho A MANO en R3-GOTAS, R4-MADRE, R4-SUSC y R4-JOACO
(`ffmpeg -vf hflip`, libx264 crf 15, audio copiado). Regla: `reglas/FOUNDER-GRABACION-REAL.md` §0.

  · voltea `<PROYECTO>/adN/NN.mp4` EN SU LUGAR (libx264 crf 15, preset medium, audio copiado);
  · marca cada clip volteado en `adN/_volteado.json` → correrlo dos veces NO lo vuelve a espejar;
  · `tomas_founder.py` re-corta ESPEJADO: la marca guarda el mtime de cada clip volteado, y un clip re-cortado
    (otro mtime) se vuelve a voltear;
  · escribe/actualiza `<PROYECTO>/_ESPEJO.md` con el motivo.
<PROYECTO> = ruta (absoluta, relativa al cwd o relativa a Downloads/).
"""
import json, os, subprocess, sys, time
from pathlib import Path

DOWNLOADS = Path(r"C:\Users\user\Downloads")


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def proyecto(arg):
    for p in (Path(arg), DOWNLOADS / arg, _dlx(arg)):
        if p.is_dir():
            return p.resolve()
    sys.exit(f"!! no existe el proyecto: {arg}")


def main():
    args = sys.argv[1:]
    # ⛔⛔ 14-10 (Leandro): «los crudos JAMÁS vienen en espejo… el espejo lo hacés vos en edición, es error tuyo». Voltear
    # por «crudo de selfie» ESPEJA el entregable (H21-H32, cuerpos ESCÉPTICOS/MADRE). Bloqueado: sólo con
    # --pedido-leandro "<cita>" (Leandro pide voltear UNA toma concreta). Copia previa _backup-motor/2026-10-14-sin-espejo/.
    if "--pedido-leandro" not in args:
        sys.exit("voltear_tomas: BLOQUEADO (14-10) — los crudos NUNCA vienen espejados; no se voltea nada. "
                 "Sólo con --pedido-leandro \"<cita>\" si Leandro lo pide para una toma concreta.")
    i = args.index("--pedido-leandro")
    del args[i:i + 2]
    motivo = ""
    if "--motivo" in args:
        i = args.index("--motivo")
        motivo = args[i + 1]
        del args[i:i + 2]
    if not args:
        sys.exit(__doc__)
    P = proyecto(args[0])
    piezas = args[1:] or sorted((d.name for d in P.iterdir() if d.is_dir() and d.name[:2] == "ad" and d.name[2:].isdigit()),
                                key=lambda s: int(s[2:]))
    total = 0
    for ad in piezas:
        d = P / ad
        marca = d / "_volteado.json"
        hechos = json.loads(marca.read_text(encoding="utf-8")) if marca.exists() else {}
        for clip in sorted(d.glob("[0-9][0-9].mp4")):
            m = hechos.get(clip.name)
            if m and abs(clip.stat().st_mtime - m) < 2:
                continue
            tmp = clip.with_name(clip.stem + "._flip.mp4")
            r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(clip), "-vf", "hflip", "-c:v", "libx264",
                                "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy",
                                "-movflags", "+faststart", str(tmp)], capture_output=True, text=True)
            if r.returncode or not tmp.exists():
                sys.exit(f"!! ffmpeg falló en {clip}: {r.stderr[-400:]}")
            os.replace(tmp, clip)
            hechos[clip.name] = clip.stat().st_mtime
            total += 1
            print(f"  volteado {ad}/{clip.name}")
        marca.write_text(json.dumps(hechos, indent=1), encoding="utf-8")
    nota = P / "_ESPEJO.md"
    linea = f"- {time.strftime('%d-%m %H:%M')} · {total} clip(s) volteados ({', '.join(piezas)})" + (f" · {motivo}" if motivo else "")
    cab = ("# Crudos ESPEJADOS — clips de adN/ VOLTEADOS con `scripts/componer/voltear_tomas.py`\n\n"
           "⛔ Re-correr `tomas_founder.py` los vuelve a cortar ESPEJADOS → correr `voltear_tomas.py` de nuevo (la marca "
           "`adN/_volteado.json` detecta el clip nuevo). Los gates contra el CRUDO ven la imagen invertida (esperado).\n\n")
    previo = nota.read_text(encoding="utf-8") if nota.exists() else cab
    nota.write_text(previo.rstrip("\n") + "\n" + linea + "\n", encoding="utf-8")
    print(f"OK {total} clip(s) volteados · {nota}")


if __name__ == "__main__":
    main()
