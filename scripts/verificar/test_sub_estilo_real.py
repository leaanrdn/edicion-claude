# -*- coding: utf-8 -*-
"""test_sub_estilo_real.py — 16-11 (HERRAMIENTA A2): `texto_min_vs_sub` daba ROJO «ASS evento Sub con \\fs112 < sub» (H29 ad3 fs112 vs
134, H29 ad6 fs115, H49 ad10 fs102: 2 % de entrada, 60 % sigue tras «arreglar») sin que hubiera NINGÚN texto más chico que el subtítulo.
Causa en la herramienta: `subs.py` quema TODOS los subs al tamaño uniforme GFS (`\\fs{GFS}` en cada evento cuando una palabra larga no
entra a SUB) pero escribía el `Style: Sub` (y `KCaja`) con el SUB PEDIDO. Cada lector del estilo (texto_min_vs_sub, texto_estandar.
sub_tinta_px, aplicar_zonas_pip._alto_sub, texto_vs_cara_final.leer_ass sin \\fs, exportar_editor) veía un sub que no existe.
Arreglo: el Style lleva el tamaño QUEMADO (GFS). El quemado no cambia (cada evento ya trae su \\fs).
Forma copiada de test_x2_subs_mvzonas.py (job sintético mínimo: video negro 1080x1920 de 6 s + timeline + job, corre subs.py de la skill).
Uso: "C:/Program Files/Python312/python.exe" -P scripts/verificar/test_sub_estilo_real.py   (exit 0 = pasa)
     EDICION_AROLL=<copia> para probar una copia de la skill."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
SKILL = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll")
RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))
T = Path(tempfile.mkdtemp(prefix="test_sub_estilo_"))


def pieza(nombre, estilo, pal):
    ed = T / nombre / "edit"
    ed.mkdir(parents=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=black:s=1080x1920:r=30:d=6",
                    "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "6", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", str(ed / "av_nosubs.mp4")], check=True)
    ws = [{"text": w, "s": round(0.3 + i * 5.2 / len(pal), 3), "e": round(0.3 + (i + 0.8) * 5.2 / len(pal), 3), "take": 0}
          for i, w in enumerate(pal)]
    (ed / "timeline.json").write_text(json.dumps({"words": ws, "out_end": 6.0}), encoding="utf-8")
    (ed / "job.json").write_text(json.dumps({"mv_zonas": [[0, 6.0, 400]], "estilo": estilo}), encoding="utf-8")
    return ed / "job.json"


def correr(job):
    return subprocess.run([sys.executable, "-P", str(SKILL / "subs.py"), str(job)], capture_output=True, text=True, encoding="utf-8",
                          errors="replace", cwd=str(job.parent))


def estilos(ass):
    return {p[0].strip(): float(p[2]) for p in (ln[6:].split(",") for ln in ass.read_text(encoding="utf-8").splitlines()
                                               if ln.startswith("Style:")) if len(p) > 2}


def fs_eventos(ass, sty):
    out = []
    for ln in ass.read_text(encoding="utf-8").splitlines():
        if ln.startswith("Dialogue:"):
            p = ln[9:].split(",", 8)
            if len(p) == 9 and p[3].strip() == sty and "\\p1" not in p[8]:
                out += [float(m) for m in re.findall(r"\\fs(\d+(?:\.\d+)?)", p[8])]
    return out


# palabra larga («electroencefalográficamente») → no entra a SUB 134 → GFS < SUB en TODO el video
LARGA = ["Esto", "es", "electroencefalográficamente", "de", "la", "edad"]
for nombre, estilo, kc in (("blanca", "montserrat2", None), ("karaoke", "4", "KCaja")):
    job = pieza(nombre, estilo, LARGA)
    r = correr(job)
    ass = job.parent / "master.ass"
    if r.returncode != 0 or not ass.exists():
        chk(f"{nombre}: subs.py renderiza", False, f"rc={r.returncode} {(r.stdout + r.stderr)[-400:]}")
        continue
    st, fs = estilos(ass), fs_eventos(ass, "Sub")
    chk(f"{nombre}: la palabra larga achica el sub (eventos con \\fs < 134)", bool(fs) and max(fs) < 134, f"fs={sorted(set(fs))}")
    chk(f"{nombre}: Style Sub = tamaño QUEMADO (= \\fs de los eventos)", bool(fs) and st.get("Sub") == max(fs),
        f"Style Sub {st.get('Sub')} · eventos {sorted(set(fs))}")
    if kc:
        fk = fs_eventos(ass, kc) or fs
        chk(f"{nombre}: Style {kc} = tamaño QUEMADO", kc in st and st[kc] == max(fk), f"Style {kc} {st.get(kc)} · eventos {sorted(set(fk))}")
    g = subprocess.run([sys.executable, "-P", str(EDIC / "scripts" / "verificar" / "texto_min_vs_sub.py"), str(T), nombre],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    chk(f"{nombre}: texto_min_vs_sub VERDE (ningún texto menor que el sub)", g.returncode == 0, (g.stdout + g.stderr)[-300:])

# palabras cortas → GFS = SUB: el Style no cambia (134) y no hay \fs en los eventos (byte a byte como antes)
job = pieza("corta", "montserrat2", ["Hola", "esto", "es", "una", "prueba", "corta"])
r = correr(job)
ass = job.parent / "master.ass"
if r.returncode == 0 and ass.exists():
    chk("corta: Style Sub sigue en 134 y sin \\fs", estilos(ass).get("Sub") == 134 and not fs_eventos(ass, "Sub"),
        f"Style {estilos(ass).get('Sub')} · {fs_eventos(ass, 'Sub')}")
else:
    chk("corta: subs.py renderiza", False, f"rc={r.returncode} {(r.stdout + r.stderr)[-400:]}")

for n, e, x in RES:
    print(f"{e:6} {n}" + (f"  [{x}]" if e == "FALLA" else ""))
shutil.rmtree(T, ignore_errors=True)
print("\nTODO PASA" if not any(e == "FALLA" for _, e, _ in RES) else "\nHAY FALLAS")
sys.exit(1 if any(e == "FALLA" for _, e, _ in RES) else 0)
