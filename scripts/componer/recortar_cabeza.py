# -*- coding: utf-8 -*-
"""recortar_cabeza.py — recorta la CABEZA (y opcionalmente la cola) de un clip de a-roll SIN pisar nada.

    python scripts/componer/recortar_cabeza.py <T> <pieza> "<clip>" --ss S [--cola S] [--dry]

Cuándo: `aire_bloques` ROJO «cabeza larga» / «ruido colgando» en clips con relleno (Omni 10 s, FOUNDER): el build deja
50-190 ms de aire porque Whisper da start 0,0 y el ataque real está después (`tomas_founder.ataque_real`; la voz real
suele entrar en env ≥ 66 dB). Receta de IMPREVISTOS (12-10, R74-ad1 «ataque_real … recorte SIN sobrescribir»):

  1. copia de respaldo del crudo en `<T>/_backup-<pieza>-crudos/<clip>.mp4` (si ya existe NO se toca);
  2. `ffmpeg -ss <S> [-t <dur−S−cola>]` (crf 14, yuvj420p, 30 fps, aac 44100) → `<T>/<pieza>/<clip>-rc.mp4`;
  3. el original se MUEVE a `<T>/<pieza>/_orig/`;
  4. el job (`edit/job.json`) apunta al `-rc` (`takes[].m`); copia `job.json.pre-rc` la 1.ª vez;
  5. se borra `edit/transcripts/<clip>.json` (el `-rc` se re-transcribe).

NUNCA pisa un archivo existente (`-rc`, respaldo ni `_orig/`): si algo ya existe, corta ANTES de tocar nada.
`--ss` = segundos a sacar del INICIO (ataque real − 0,03/0,06). `--cola` = segundos a sacar del FINAL.
Después: `python editar.py <T> <pieza> --solo transcribir` y `--desde build`.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
EXT = (".mp4", ".mov", ".webm")


def dur(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def main(argv):
    if len(argv) < 3 or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv and argv[0] in ("-h", "--help") else 2
    dry = "--dry" in argv
    argv = [a for a in argv if a != "--dry"]

    def val(f, d=None):
        return float(argv[argv.index(f) + 1]) if f in argv and argv.index(f) + 1 < len(argv) else d

    ss, cola = val("--ss"), val("--cola", 0.0)
    pos = []
    saltar = False
    for a in argv:
        if saltar:
            saltar = False
            continue
        if a in ("--ss", "--cola"):
            saltar = True
        elif not a.startswith("--"):
            pos.append(a)
    if ss is None or len(pos) < 3:
        print("!! faltan argumentos: <T> <pieza> \"<clip>\" --ss S")
        return 2
    T, pieza, clip = pos[:3]
    tanda = Path(T)
    if not tanda.is_absolute():
        for base in (Path.cwd(), EDIC, Path.home() / "Downloads"):
            if (base / T).is_dir():
                tanda = (base / T).resolve()
                break
    pdir = tanda / pieza
    if not pdir.is_dir():
        print(f"!! no existe {pdir}")
        return 2
    stem = Path(clip).stem if Path(clip).suffix.lower() in EXT else clip
    src = next((pdir / f"{stem}{e}" for e in EXT if (pdir / f"{stem}{e}").exists()), None)
    if src is None:
        print(f"!! no encuentro el clip «{stem}» en {pdir}")
        return 2
    if stem.endswith("-rc"):
        print(f"!! «{stem}» ya es un recorte (-rc): recortar desde el crudo de _orig/ o del respaldo, no encima")
        return 2
    nuevo = pdir / f"{stem}-rc.mp4"
    resp = tanda / f"_backup-{pieza}-crudos"
    orig_dir = pdir / "_orig"
    job_p = pdir / "edit" / "job.json"
    trans = pdir / "edit" / "transcripts" / f"{stem}.json"
    # ── todo lo que NO se puede pisar, antes de tocar nada
    choques = [p for p in (nuevo, orig_dir / src.name) if p.exists()]
    if choques:
        print("!! ya existe (no se pisa): " + ", ".join(str(c) for c in choques))
        return 3
    d = dur(src)
    largo = d - ss - cola
    if ss < 0 or cola < 0 or largo < 0.5:
        print(f"!! recorte absurdo: clip {d:.3f} s, --ss {ss}, --cola {cola} → quedarían {largo:.3f} s")
        return 2
    print(f"{stem}: {d:.3f} s → {largo:.3f} s (cabeza −{ss:.3f}, cola −{cola:.3f}) → {nuevo.name}")
    if dry:
        print("   [DRY] no se toca nada")
        return 0

    resp.mkdir(parents=True, exist_ok=True)
    if not (resp / src.name).exists():
        shutil.copy2(src, resp / src.name)
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-n", "-ss", f"{ss:.3f}", "-i", str(src)]
    if cola > 0:
        cmd += ["-t", f"{largo:.3f}"]
    cmd += ["-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuvj420p", "-r", "30", "-c:a", "aac", "-ar", "44100", str(nuevo)]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0 or not nuevo.exists() or nuevo.stat().st_size < 10_000:
        print(f"!! ffmpeg falló ({r.returncode}): {r.stderr[-300:]}")
        if nuevo.exists() and nuevo.stat().st_size < 10_000:
            nuevo.unlink()
        return 1
    orig_dir.mkdir(exist_ok=True)
    shutil.move(str(src), str(orig_dir / src.name))

    if job_p.exists():
        txt = job_p.read_text(encoding="utf-8")
        pre = job_p.with_name("job.json.pre-rc")
        if not pre.exists():
            pre.write_text(txt, encoding="utf-8")
        job = json.loads(txt)
        n = 0
        for t in job.get("takes", []):
            if t.get("m") == stem:
                t["m"] = f"{stem}-rc"
                n += 1
        job_p.write_text(json.dumps(job, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"   job.json: {n} take(s) apuntan ahora a «{stem}-rc»" + ("" if n else "  ⚠ ningún take usaba ese clip"))
    else:
        print("   (sin edit/job.json: nada que apuntar)")
    if trans.exists():
        trans.unlink()
        print(f"   transcript borrado: {trans.name} (se re-transcribe el -rc)")
    print(f"   respaldo: {resp / src.name} · original: {orig_dir / src.name}")
    print(f"   siguiente: python editar.py {tanda.name} {pieza} --solo transcribir  →  --desde build")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
