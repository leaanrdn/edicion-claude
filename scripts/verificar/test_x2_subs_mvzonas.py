# -*- coding: utf-8 -*-
"""test_x2_subs_mvzonas.py — X2 (auditoría 24-10): subs.py con el último sub DESPUÉS del fin de mv_zonas.
Job sintético mínimo (video negro 1080x1920 de 6 s). Usa la skill de EDICION_AROLL (o ~/.claude/skills/edicion-aroll).
  - ORIGINAL (la skill viva): rc != 0 «no tiene altura medida»  ·  COPIA parcheada: rc 0, final.mp4, aviso «hereda».
  - un hueco ENTRE zonas sigue siendo ROJO en la copia.
Uso: EDICION_AROLL=<copia> PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_x2_subs_mvzonas.py [--original <skill>]"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
SKILL = Path(os.environ.get("EDICION_AROLL") or EDIC / "_skill_copia" / "edicion-aroll")
ORIG = Path(sys.argv[sys.argv.index("--original") + 1]) if "--original" in sys.argv else Path.home() / ".claude" / "skills" / "edicion-aroll"
RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))
T = Path(tempfile.mkdtemp(prefix="test_x2_"))


def pieza(nombre, zonas, t_fin_sub):
    ed = T / nombre / "edit"
    ed.mkdir(parents=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=black:s=1080x1920:r=30:d=6",
                    "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "6", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", str(ed / "av_nosubs.mp4")], check=True)
    pal = ["hola", "esto", "es", "una", "prueba", "de", "subtitulo", "final"]
    ws = [{"text": w, "s": round(0.3 + i * (t_fin_sub - 0.3) / len(pal), 3), "e": round(0.3 + (i + 0.8) * (t_fin_sub - 0.3) / len(pal), 3), "take": 0}
          for i, w in enumerate(pal)]
    (ed / "timeline.json").write_text(json.dumps({"words": ws, "out_end": 6.0}), encoding="utf-8")
    (ed / "job.json").write_text(json.dumps({"mv_zonas": zonas, "estilo": "montserrat2"}), encoding="utf-8")
    return ed / "job.json"


def correr(skill, job):
    return subprocess.run([sys.executable, str(skill / "subs.py"), str(job)], capture_output=True, text=True, encoding="utf-8",
                          errors="replace", cwd=str(job.parent))


# zonas hasta 3 s; el último sub cae en ~5,5 s
j1 = pieza("fin", [[0, 3.0, 400]], 5.6)
if (ORIG / "subs.py").exists() and ORIG.resolve() != SKILL.resolve():
    r = correr(ORIG, j1)
    chk("skill ORIGINAL: rojo «no tiene altura medida»", r.returncode != 0 and "no tiene altura medida" in (r.stdout + r.stderr),
        f"rc={r.returncode} {(r.stdout + r.stderr)[-300:]}")
r = correr(SKILL, j1)
chk("copia: renderiza (rc 0, final.mp4)", r.returncode == 0 and (j1.parent / "final.mp4").exists(), f"rc={r.returncode} {(r.stdout + r.stderr)[-400:]}")
chk("copia: AVISA que hereda la última altura", "hereda la última altura" in r.stdout, r.stdout[-300:])

# hueco ENTRE zonas: sigue rojo
j2 = pieza("hueco", [[0, 1.0, 400], [4.0, 6.0, 400]], 5.6)
r = correr(SKILL, j2)
chk("copia: un hueco ENTRE zonas sigue en rojo", r.returncode != 0 and "no tiene altura medida" in (r.stdout + r.stderr), f"rc={r.returncode} {(r.stdout + r.stderr)[-300:]}")

for n, e, x in RES:
    print(f"{e:6} {n}" + (f"  [{x}]" if e == "FALLA" else ""))
shutil.rmtree(T, ignore_errors=True)
sys.exit(1 if any(e == "FALLA" for _, e, _ in RES) else 0)
