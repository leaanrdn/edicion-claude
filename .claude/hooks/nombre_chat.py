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


def ya_hablo(transcript, prompt):
    """19-10 y 24-10 (×3: «H63-V2 · chat 2» → «REFORMAS · chat 1», «H63-V2 · chat 1» → «chat 4», «chat 3» → «chat 5»): cada
    mensaje que citaba la cola RE-nombraba la sesión. Sólo se nombra en el 1.er mensaje: si la transcripción ya tiene un
    mensaje de Leandro distinto de éste, no se toca. (Bloques que empiezan con «<» = del sistema, no cuentan.)"""
    if not transcript:
        return False
    actual = prompt.strip()
    try:
        with open(transcript, encoding="utf-8", errors="replace") as fh:
            for linea in fh:
                if '"user"' not in linea:
                    continue
                d = json.loads(linea)
                if d.get("type") != "user" or d.get("isMeta"):
                    continue
                c = (d.get("message") or {}).get("content")
                textos = [c] if isinstance(c, str) else [b.get("text") or "" for b in (c or []) if isinstance(b, dict) and b.get("type") == "text"]
                if any(t.strip() and not t.lstrip().startswith("<") and t.strip() != actual for t in textos):
                    return True
    except Exception:
        return False
    return False


def main():
    try:
        datos = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}")
    except Exception:
        return
    prompt = datos.get("prompt") or ""
    m = re.search(r"([^\s`\"'«»]*_SIGUIENTE-SESION\.md)", prompt)
    if not m or ya_hablo(datos.get("transcript_path"), prompt):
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
    # el ÚLTIMO «el próximo es…»: la línea «Chats:» acumula los viejos (30-10: tomaba el 1.º → nombre repetido)
    ts = list(re.finditer(r"pr[oó]ximo (?:es|chat:?)\s*«([^»]{3,60})»", texto))
    t = ts[-1] if ts else None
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
