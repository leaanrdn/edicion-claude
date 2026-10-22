"""Nombra el chat SOLO (Leandro 19-10: «no quiero tener que poner /rename ni nada»).

UserPromptSubmit: si el prompt nombra una cola `…/_SIGUIENTE-SESION.md`, lee en esa cola
«el próximo es «<H> · chat <N>»» (línea «Chats:») y devuelve `sessionTitle` (mismo efecto que /rename).
Cualquier falla → no imprime nada (nunca frena el prompt).
"""
import json
import re
import sys
from pathlib import Path

DL = Path("C:/Users/user/Downloads")


def main():
    try:
        datos = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}")
    except Exception:
        return
    prompt = datos.get("prompt") or ""
    m = re.search(r"([^\s`\"'«»]*_SIGUIENTE-SESION\.md)", prompt)
    if not m:
        return
    rel = m.group(1).replace("\\", "/")
    cands = [Path(rel)]
    if rel.lower().startswith("downloads/"):
        cands.append(DL / rel[len("downloads/"):])
    cands += [DL / rel, DL / "EdicionClaude" / rel]
    cola = next((c for c in cands if c.is_file()), None)
    if cola is None:
        return
    try:
        texto = cola.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return
    t = re.search(r"pr[oó]ximo (?:es|chat:?)\s*«([^»]{3,60})»", texto)
    if not t:
        return
    titulo = t.group(1).strip()
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "UserPromptSubmit",
            "sessionTitle": titulo,
            "additionalContext": (
                f"Este chat YA se nombró solo: «{titulo}» (hook nombre_chat.py). Anotalo en la línea «Chats:» "
                "de la cola y dejá escrito el próximo («el próximo es «<H> · chat <N+1>»»). "
                "NO le pidas a Leandro /rename."
            ),
        }
    }))  # ensure_ascii: el «·» viaja como · sin depender de la consola (cp1252)


if __name__ == "__main__":
    main()
