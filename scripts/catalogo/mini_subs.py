"""mini_subs.py — quema subs.py de VERDAD sobre una ventana corta de un a-roll ya entregado (catálogo de recursos, 13-10).

    python scripts/catalogo/mini_subs.py <salida_dir> '<json con claves extra del job>' [--ent R70/ad2] [--a 0.5] [--b 5.5]

Copia (sólo lectura del original) `av_nosubs.mp4`, `timeline.json`, `job.json` de la pieza, recorta la ventana [a, b] s del
TIMELINE (tiempo de salida de la pieza, sin prefijo), desplaza las palabras y corre `subs.py` con las claves extra
pisando el job (p. ej. {"sub_entrada": {"tipo": "pop", "ms": 400}, "estilo": "montserrat2"} o {"presets": [...]}).
Deja <salida_dir>/edit/final.mp4 (con subs quemados) y master.ass. Nunca toca el original.
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

SUBS = Path.home() / ".claude" / "skills" / "edicion-aroll" / "subs.py"


def main():
    args = [x for x in sys.argv[1:]]
    if len(args) < 2:
        sys.exit(__doc__)
    out = Path(args[0]).resolve()
    extra = json.loads(args[1])
    g = lambda f, d: args[args.index(f) + 1] if f in args else d
    ent = Path(r"C:\Users\user\Downloads") / g("--ent", "R70/ad2") / "edit"
    a, b = float(g("--a", 0.5)), float(g("--b", 5.5))
    tl0 = json.loads((ent / "timeline.json").read_text(encoding="utf-8"))
    job0 = json.loads((ent / "job.json").read_text(encoding="utf-8"))
    pre = 0.0
    pj = ent / "prefijo_sufijo.json"
    if pj.exists():
        pre = float(json.loads(pj.read_text(encoding="utf-8")).get("pre", {}).get("dur", 0))   # av_nosubs = prefijo + timeline
    ed = out / "edit"
    if out.exists():
        shutil.rmtree(out)
    ed.mkdir(parents=True)
    if (ent / "fonts").exists():
        shutil.copytree(ent / "fonts", ed / "fonts")
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{pre + a:.3f}", "-i", str(ent / "av_nosubs.mp4"),
                        "-t", f"{b - a:.3f}", "-c:v", "libx264", "-crf", "14", "-g", "30", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", str(ed / "av_nosubs.mp4")], capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr[-800:])
    ws = [{**w, "s": round(w["s"] - a, 3), "e": round(w["e"] - a, 3)} for w in tl0["words"] if w["s"] >= a - 1e-6 and w["e"] <= b + 1e-6]
    tks = [{**t, "out0": max(0.0, t["out0"] - a), "out1": min(b - a, t["out1"] - a)} for t in tl0.get("takes", [])
           if t.get("out1", 0) > a and t.get("out0", 0) < b]
    tl = {**tl0, "words": ws, "takes": tks, "out_end": round(b - a, 3)}
    (ed / "timeline.json").write_text(json.dumps(tl, ensure_ascii=False), encoding="utf-8")
    job = {**job0, "root": str(out), **extra}
    job.pop("takes", None)
    (ed / "job.json").write_text(json.dumps(job, ensure_ascii=False, indent=1), encoding="utf-8")
    env = {**os.environ, "PYTHONUTF8": "1"}
    r = subprocess.run([sys.executable, str(SUBS), str(ed / "job.json")], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env=env, cwd=str(ed))
    print(r.stdout[-600:])
    if r.returncode:
        sys.exit(f"!! subs.py falló:\n{r.stderr[-1500:]}")
    print("OK", ed / "final.mp4", "· palabras:", " ".join(w["text"] for w in ws))


if __name__ == "__main__":
    main()
