# -*- coding: utf-8 -*-
"""interprete.py — re-ejecuta el script con el Python que SÍ tiene sus módulos, en vez de caer con ImportError.

    import sys; sys.path.insert(0, r"<raíz>/scripts/comun")
    from interprete import asegurar
    asegurar("torch", "truststore")          # ANTES de importar esos módulos

Por qué (05-10, R72): en Git Bash `python` es el venv de video-use, que no tiene `torch` (banco_para_doc),
`truststore`/`google.genai` (leer_frames) ni `reportlab` (pdf_auditoria). Cada script fallaba con un
traceback y había que adivinar el intérprete (Python312 o .venv-voz) — una vuelta por script. Con esto se
llama con cualquier `python` y se relanza solo. Orden de prueba: el actual → .venv-voz → Python312.
"""
import importlib.util
import os
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CANDIDATOS = (RAIZ / ".venv-voz" / "Scripts" / "python.exe", Path(r"C:\Program Files\Python312\python.exe"))


def _tiene(py, modulos):
    codigo = "import importlib.util as u,sys;sys.exit(0 if all(u.find_spec(m) for m in sys.argv[1:]) else 1)"
    try:
        return subprocess.run([str(py), "-c", codigo, *modulos], capture_output=True, timeout=60).returncode == 0
    except Exception:  # noqa: BLE001
        return False


def asegurar(*modulos, motor=False):
    """`motor=True` (08-10): probar Python312 ANTES que .venv-voz — el mismo intérprete que `editar.py` usa para los pasos
    (`_py_con_cv2`). Para scripts que corren pasos del motor (render_ugc, split_aroll): en .venv-voz rembg muere sin cuDNN."""
    if all(importlib.util.find_spec(m) for m in modulos):
        return
    if os.environ.get("_INTERPRETE_REEJECUTADO"):
        sys.exit(f"faltan {', '.join(modulos)} también en {sys.executable}")
    for py in (CANDIDATOS[::-1] if motor else CANDIDATOS):
        if py.exists() and str(py).lower() != str(Path(sys.executable)).lower() and _tiene(py, modulos):
            r = subprocess.run([str(py), str(Path(sys.argv[0]).resolve()), *sys.argv[1:]],
                               env={**os.environ, "PYTHONUTF8": "1", "_INTERPRETE_REEJECUTADO": "1"})
            sys.exit(r.returncode)
    sys.exit(f"ningún Python con {', '.join(modulos)} (probados: {sys.executable}, "
             + ", ".join(str(p) for p in CANDIDATOS) + ")")
