# -*- coding: utf-8 -*-
"""test_huerfana_subs.py — (14-11) la pasada de HUÉRFANAS de subs.py no deja un cartel de UNA palabra a mitad de oración
cuando REPARTIR con los dos carteles anteriores lo resuelve.

Caso real: H73-LEAN ad5 tras fundir números (14-11): «el tres por dos» pasó a ser UN token «3x2» y el chunker armó
«el 3x2 es | solamente hasta | hoy.» → «hoy.» quedó solo 0,34 s (antes: «el tres por dos | es solamente | hasta hoy»).
Las 3 reglas de la pasada no alcanzaban: (1) «solamente hasta hoy.» no entra en un renglón, (2) el anterior tiene 2
palabras (robar deja otra huérfana), (3) lo que sigue es otra oración. Falta repartir con el ANTE-anterior:
  3+2+1 → 2+2+2   («el 3x2 | es solamente | hasta hoy.»)
  2+2+1 → 3+2     (el ante-anterior tiene lugar: «a b c | d e»)
Además: un texto sin huérfanas sale IGUAL (control de no-cambio), y la pasada no cruza un punto ni una pausa > 0,5 s.

Uso: PYTHONIOENCODING=utf-8 python -P -X utf8 scripts/verificar/test_huerfana_subs.py   (rc 0 = verde)
     EDICION_AROLL=<copia de la skill> para probar una copia."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SKILL = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll")
RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))
T = Path(tempfile.mkdtemp(prefix="test_huerf_"))
_BASE = None


def _video(ed):
    global _BASE
    if _BASE is None:
        _BASE = T / "_base.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=black:s=1080x1920:r=30:d=8",
                        "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "8", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", str(_BASE)], check=True)
    shutil.copy(_BASE, ed / "av_nosubs.mp4")


def carteles(nombre, palabras, job=None):
    """palabras = [(texto, s, e), …] (take 0). Devuelve la lista de carteles (texto) que escribe subs.py en master.ass."""
    ed = T / nombre / "edit"
    ed.mkdir(parents=True)
    _video(ed)
    ws = [{"text": w, "s": s, "e": e, "take": 0} for w, s, e in palabras]
    (ed / "timeline.json").write_text(json.dumps({"words": ws, "out_end": 8.0}), encoding="utf-8")
    (ed / "job.json").write_text(json.dumps(job or {"estilo": "2", "mv": 470}), encoding="utf-8")
    env = dict(os.environ, SUBS_SIN_QUEMAR="1", PYTHONIOENCODING="utf-8")
    r = subprocess.run([sys.executable, "-X", "utf8", str(SKILL / "subs.py"), str(ed / "job.json")], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", cwd=str(ed), env=env)
    ass = ed / "master.ass"
    if r.returncode != 0 or not ass.exists():
        return None, (r.stdout + r.stderr)[-600:]
    out = []
    L = ass.read_text(encoding="utf-8").splitlines()
    n = len(next(l for l in L if l.startswith("Format:") and "Text" in l and "Start" in l).split(":", 1)[1].split(","))
    for l in L:
        if not l.startswith("Dialogue:"):
            continue
        f = l.split(":", 1)[1].split(",", n - 1)            # el texto lleva comas (\pos(540,1450)): se corta por el Format
        if f[3].strip() != "Sub":
            continue
        t = " ".join(re.sub(r"\{[^}]*\}", "", f[-1]).replace(chr(92) + "N", " ").split())
        if t and (not out or out[-1] != t):
            out.append(t)
    return out, ""


def tiempos(texto, t0=0.3, paso=0.32):
    """palabras seguidas, sin pausas (< 0,5 s entre una y otra)."""
    return [(w, round(t0 + i * paso, 3), round(t0 + i * paso + paso * 0.9, 3)) for i, w in enumerate(texto.split())]


# 1) H73-LEAN ad5 (palabras y tiempos reales del timeline, corridos a 0,3 s): 3+2+1 → 2+2+2
AD5 = [("Mentra", 34.327, 34.607), ("y", 34.607, 34.787), ("el", 34.787, 34.967), ("3x2", 34.967, 35.507),
       ("es", 35.507, 35.767), ("solamente", 35.767, 36.167), ("hasta", 36.167, 36.607), ("hoy.", 36.607, 36.787),
       ("Toca", 36.947, 37.127), ("el", 37.127, 37.287), ("link", 37.287, 37.467), ("de", 37.467, 37.687)]
AD5 = [("Usá", 33.9, 34.2), ("hoy.", 34.2, 34.3)] + AD5        # una oración antes, para que «Mentra» no arranque el video
AD5 = [(w, round(s - 33.6, 3), round(e - 33.6, 3)) for w, s, e in AD5]
cs, err = carteles("ad5", AD5)
chk("ad5 corre", cs is not None, err)
if cs:
    chk("ad5: «hoy» no queda solo a mitad de oración", "hoy" not in cs, f"{cs}")
    chk("ad5: «hasta hoy» junto (como antes de fundir el número) y «3x2» en cifra",
        "hasta hoy" in cs and any("3x2" in c for c in cs), f"{cs}")

# 2) 2+2+1 → 3+2: el chunker corta «El oído | siempre zumba» por caracteres (SUBCAP 13) y «fuerte» queda solo
cs, err = carteles("221", [("Hola.", 0.1, 0.3)] + tiempos("el oído siempre zumba fuerte.", t0=0.4) + [("Listo.", 2.3, 2.6)])
chk("2+2+1 corre", cs is not None, err)
if cs:
    chk("2+2+1: «fuerte» no queda solo a mitad de oración", "fuerte" not in cs, f"{cs}")
    chk("2+2+1: «El oído siempre | zumba fuerte»", "El oído siempre" in cs and "zumba fuerte" in cs, f"{cs}")

# 3) NO-CAMBIO: sin huérfanas la pasada nueva no toca nada (lista = salida de subs.py ANTES del arreglo, 14-11)
cs, err = carteles("igual", tiempos("me cuesta dormir de noche. el pitido no para."))
chk("no-cambio corre", cs is not None, err)
if cs:
    chk("no-cambio: carteles de siempre", cs == ["Me cuesta", "dormir de noche", "El pitido", "no para"], f"{cs}")

# 4) no cruza un PUNTO: «Sí.» sola entre dos puntos es su propia oración (no es huérfana) y no se reparte
cs, err = carteles("punto", tiempos("me pasa todos los días. Sí. tal cual."))
chk("punto corre", cs is not None, err)
if cs:
    chk("punto: carteles de siempre («Sí» sola)", cs == ["Me pasa todos", "los días", "Sí", "Tal cual"], f"{cs}")

# 5) no cruza una PAUSA > 0,5 s: «a b | c d | <pausa> e» no se reparte
_p = tiempos("el pitido no para", t0=0.3) + [("nunca.", 2.2, 2.5)]
cs, err = carteles("pausa", _p)
chk("pausa corre", cs is not None, err)
if cs:
    chk("pausa: «nunca» después de 0,8 s de silencio no se pega", cs[-1] == "nunca", f"{cs}")

for n, e, x in RES:
    print(f"{e:6} {n}" + (f"  [{x}]" if e == "FALLA" else ""))
shutil.rmtree(T, ignore_errors=True)
print("VERDE" if all(e == "PASA" for _, e, _ in RES) else "ROJO")
sys.exit(1 if any(e == "FALLA" for _, e, _ in RES) else 0)
