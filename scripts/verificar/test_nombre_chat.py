# -*- coding: utf-8 -*-
"""test_nombre_chat.py — el hook `nombre_chat.py` nombra la sesión SÓLO en su 1.er mensaje (24-10: re-nombró 3 sesiones).
Cola y transcripciones falsas en una carpeta temporal. Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_nombre_chat.py"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
HOOK = EDIC / ".claude" / "hooks" / "nombre_chat.py"
RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))
T = Path(tempfile.mkdtemp(prefix="test_nombre_chat_"))
cola = T / "_SIGUIENTE-SESION.md"
cola.write_text("Chats: «X · chat 1» = ayer. El próximo es «X · chat 2».\n", encoding="utf-8")
P1 = f"Seguí la cola {cola.as_posix()} desde el ESTADO."


def hook(prompt, filas=None):
    tr = None
    if filas is not None:
        tr = T / "tr.jsonl"
        tr.write_text("".join(json.dumps(f, ensure_ascii=False) + "\n" for f in filas), encoding="utf-8")
    r = subprocess.run([sys.executable, str(HOOK)], input=json.dumps({"prompt": prompt, "transcript_path": str(tr) if tr else None}),
                       capture_output=True, text=True, encoding="utf-8")
    try:
        return json.loads(r.stdout)["hookSpecificOutput"].get("sessionTitle")
    except Exception:
        return None


def u(*textos, meta=False):
    return {"type": "user", "isMeta": meta, "message": {"role": "user", "content": [{"type": "text", "text": t} for t in textos]}}


chk("sesión nueva (sin transcripción): se nombra", hook(P1) == "X · chat 2")
chk("sesión nueva (transcripción vacía): se nombra", hook(P1, []) == "X · chat 2")
chk("1.er mensaje ya escrito en la transcripción (+ bloque de sistema «<…»): se nombra",
    hook(P1, [u("<browser_instruction>…</browser_instruction>", P1)]) == "X · chat 2")
chk("2.º mensaje que cita la cola: NO re-nombra", hook(f"revisá si se añadió algo en {cola.as_posix()}", [u(P1)]) is None)
chk("mensaje de sistema/meta previo no cuenta como charla", hook(P1, [u("<system-reminder>x</system-reminder>"), u("algo", meta=True)]) == "X · chat 2")
chk("sesión continuada (resumen de /compact): NO re-nombra",
    hook(P1, [{"type": "user", "message": {"role": "user", "content": "This session is being continued from a previous conversation…"}}]) is None)
chk("transcripción ilegible: se comporta como antes (nombra)", hook(P1, None) == "X · chat 2")

for n, e, x in RES:
    print(f"{e:6} {n}" + (f"  [{x}]" if e == "FALLA" else ""))
shutil.rmtree(T, ignore_errors=True)
sys.exit(1 if any(e == "FALLA" for _, e, _ in RES) else 0)
