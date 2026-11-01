# -*- coding: utf-8 -*-
"""test_caja_seleccion_video.py — 01-11 (HERRAMIENTA, H67-R3 ad4): punta a punta de la CAJA DE SELECCIÓN sobre un clip sintético
(1080×1920, 30 fps, 2 s): `texto_pantalla.py --caja-seleccion pasa` quema el cartel + la caja en `final_txt.mp4` y el gate
`scripts/verificar/caja_seleccion.py` lo mide en el VIDEO:
  · fondo de tono medio, cian sin halo → ROJO de contraste (1,3:1 < 3, medido 01-11) · con `--caja-seleccion-sombra si` → OK
  · fondo oscuro, sin halo → OK
  · un corte de a-roll DENTRO de la ventana → ROJO; con `--caja-seleccion-desde <corte>` → sin ese rojo
  · otra pieza de la renovada también con caja → ROJO (un solo video por renovada)
  · el cierre registra el gate (NO declarable, etapa texto).
Uso: python scripts/verificar/test_caja_seleccion_video.py   (exit 0 = pasa; ~1-2 min)"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
TP = EDIC / "texto_pantalla.py"
GATE = EDIC / "scripts" / "verificar" / "caja_seleccion.py"
FUENTE = EDIC / "fonts" / "InstrumentSerif" / "InstrumentSerif-Italic.ttf"
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
ENV = {**os.environ, "PYTHONUTF8": "1"}
fallas = []


def chk(n, ok, extra=""):
    ok = bool(ok)
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if not ok and str(extra) else ""))
    if not ok:
        fallas.append(n)


T = Path(tempfile.mkdtemp(prefix="test_caja_sel_vid_"))
OPTS = "--estilo sombra --sombra nube --rojas no --lado abajo --desde 0 --hasta 1.8 --caja-seleccion pasa"


def armar(nombre, fondo, extra=(), ed_extra=None):
    """Tanda T/<nombre>/ con ad4: final.mp4 sintético → final_txt.mp4 con la caja. → (tdir, rc, salida)."""
    td = T / nombre
    e = td / "ad4" / "edit"
    e.mkdir(parents=True)
    ed = {"ad4": {"cartel": [{"texto": "¿También te pasa?", "opts": OPTS + "".join(" " + x for x in extra)}]}}
    ed.update(ed_extra or {})
    (td / "_edicion.json").write_text(json.dumps(ed, ensure_ascii=False), encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"gradients=s=1080x1920:d=2:r=30:c0={fondo[0]}:c1={fondo[1]}:speed=0",
                    "-f", "lavfi", "-i", "sine=f=220:d=2", "-shortest", "-pix_fmt", "yuv420p", "-c:a", "aac", str(e / "final.mp4")],
                   check=True, creationflags=NO_WINDOW)
    r = subprocess.run([sys.executable, str(TP), "¿También te pasa?", "--video", "final.mp4", "--out-video", "final_txt.mp4",
                        *OPTS.split(), "--fuente", str(FUENTE), "--y-manual", "1500", "--sin-hueco", *extra],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(e), creationflags=NO_WINDOW, env=ENV)
    return td, r.returncode, r.stdout + r.stderr


def gate(td):
    r = subprocess.run([sys.executable, str(GATE), str(td), "ad4"], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", cwd=str(EDIC), creationflags=NO_WINDOW, env=ENV)
    return r.returncode, r.stdout + r.stderr


try:
    td, rc, o = armar("medio", ("0x6a7f8f", "0xc9b79c"))
    chk("tono medio: el cartel con caja se quema (rc 0)", rc == 0 and (td / "ad4" / "edit" / "final_txt.mp4").exists(), o[-500:])
    rc, o = gate(td)
    chk("tono medio, cian sin halo: gate ROJO de contraste", rc == 1 and "contraste del trazo" in o and "ROJO" in o, o[-500:])
    chk("el rojo sugiere el halo", "--caja-seleccion-sombra si" in o, o[-300:])

    td, rc, o = armar("halo", ("0x6a7f8f", "0xc9b79c"), extra=("--caja-seleccion-sombra", "si"))
    rc, o = gate(td)
    m = re.search(r"contraste ([\d.]+):1", o)
    chk("tono medio CON halo: gate OK (≥ 3:1)", rc == 0 and ": OK" in o and m and float(m.group(1)) >= 3.0, o[-500:])

    # un corte de a-roll a 1,00 s dentro de la ventana 0-1,8 → ROJO
    e = td / "ad4" / "edit"
    (e / "timeline.json").write_text(json.dumps({"takes": [{"i": 0, "out0": 0.0, "out1": 1.0, "cut0": 0.0},
                                                          {"i": 1, "out0": 1.0, "out1": 2.0, "cut0": 0.0}]}), encoding="utf-8")
    rc, o = gate(td)
    chk("corte a 1,00 dentro de la caja: ROJO con la salida --caja-seleccion-desde 1.00",
        rc == 1 and "CRUZA 1 corte" in o and "--caja-seleccion-desde 1.00" in o, o[-500:])

    td2, rc, o = armar("desde", ("0x6a7f8f", "0xc9b79c"), extra=("--caja-seleccion-sombra", "si", "--caja-seleccion-desde", "1.0"))
    shutil.copy(e / "timeline.json", td2 / "ad4" / "edit" / "timeline.json")
    rc, o = gate(td2)
    chk("la caja que aparece EN el corte (--caja-seleccion-desde 1.0): sin rojo de corte", rc == 0 and "CRUZA" not in o, o[-500:])

    td, rc, o = armar("oscuro", ("0x101418", "0x1c2026"))
    rc, o = gate(td)
    chk("fondo oscuro, sin halo: gate OK", rc == 0 and ": OK" in o, o[-500:])

    ed = json.loads((td / "_edicion.json").read_text(encoding="utf-8"))
    ed["ad5"] = {"cartel": [{"texto": "Otra", "opts": "--estilo sombra --caja-seleccion Otra"}]}
    (td / "_edicion.json").write_text(json.dumps(ed, ensure_ascii=False), encoding="utf-8")
    rc, o = gate(td)
    chk("otra pieza de la renovada con caja: ROJO (UN SOLO VIDEO)", rc == 1 and "UN SOLO VIDEO" in o, o[-500:])

    # el cierre la registra como NO declarable, en la etapa texto
    cp = (EDIC / "scripts" / "verificar" / "cierre_pieza.py").read_text(encoding="utf-8")
    nd = re.search(r"NO_DECLARABLES = \{(.*?)\}", cp, re.S)
    et = re.search(r'"texto":\s*\{(.*?)\}', cp, re.S)
    chk("cierre: caja_seleccion en NO_DECLARABLES", nd and '"caja_seleccion"' in nd.group(1))
    chk("cierre: caja_seleccion en la ETAPA texto", et and '"caja_seleccion"' in et.group(1))
    chk("cierre: se registra el script (nuevos.append)", '("caja_seleccion", csel_)' in cp)
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
