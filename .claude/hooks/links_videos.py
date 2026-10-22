# -*- coding: utf-8 -*-
"""links_videos.py — hook Stop: ninguna respuesta nombra un video/archivo sin su LINK azul.

Nace 20-10 21:25 (Leandro, 6.ª vez: «siempre que te refieras a un video, vas a hacerlo en azul (link) PARA QUE PUEDA
ACCEDER. mil veces te dije lo mismo, revisa la raiz del problema»). Causa raíz: la regla vivía sólo como TEXTO en la
memoria (`docs-con-link-clickeable.md`); nada la controlaba, y el modelo trata «ad3 v4», «la v2», «el hook v3» como
NOMBRES y no como archivos (y si la versión todavía no existe, no linkea la vigente).

Qué hace: lee la última respuesta (los textos del asistente desde el último mensaje de Leandro), busca renglones que
nombran un video (`adN vN`, `vN`, `.mp4`, `MUESTRA-`, `completo`) SIN un link markdown `](…)` en ese renglón, y si hay,
bloquea el cierre del turno con la lista → el modelo reescribe con los links (`preview_con_sonido.py` → `../_PREVIEW/…`).
Si la versión nombrada todavía no existe: linkear la vigente que se cambia. 0 tokens si está bien. Nunca bloquea 2 veces
seguidas (stop_hook_active).
"""
import json
import re
import sys

# «H60-V1» (nota del artifact) no es video · «completo» sólo pegado a una pieza («ad3 completo», «ad3-completo»): «luz en
# todos los completos» es una idea, no un archivo, y bloquearla hacía responder 2 veces lo mismo (Leandro 22-10)
PAT = re.compile(r"\bad\d+\s*v\d+\b|(?<![-\w])v\d+\b|\.mp4\b|MUESTRA-|\bad\d+[\s-]*completos?\b", re.I)


def textos_ultima_respuesta(path):
    filas = []
    with open(path, encoding="utf-8") as f:
        for l in f:
            try:
                filas.append(json.loads(l))
            except Exception:
                pass
    ini = 0
    for i, d in enumerate(filas):          # último mensaje REAL de Leandro (no tool_result ni aviso de agente)
        if d.get("type") != "user":
            continue
        c = d.get("message", {}).get("content")
        if isinstance(c, str):
            txt = c
        elif isinstance(c, list):
            if any(isinstance(x, dict) and x.get("type") == "tool_result" for x in c):
                continue
            txt = " ".join(x.get("text", "") for x in c if isinstance(x, dict))
        else:
            continue
        ini = i   # todo mensaje que abre un turno (Leandro, aviso de agente, notificación): sólo se revisa ESTE turno
    out = []
    for d in filas[ini + 1:]:
        if d.get("type") == "assistant":
            for x in d.get("message", {}).get("content", []) or []:
                if isinstance(x, dict) and x.get("type") == "text":
                    out.append(x["text"])
    return "\n".join(out)


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")   # consola cp1252 de Windows: sin esto se cae al imprimir «⛔»
    except Exception:
        pass
    try:
        e = json.load(sys.stdin)
    except Exception:
        return
    if e.get("stop_hook_active") or not e.get("transcript_path"):
        return
    try:
        txt = textos_ultima_respuesta(e["transcript_path"])
    except Exception:
        return
    malos, en_codigo = [], False
    for r in txt.splitlines():
        if r.strip().startswith("```"):
            en_codigo = not en_codigo
            continue
        if en_codigo or "](" in r or r.rstrip().endswith(":"):   # «…los 4 hooks:» = encabezado de una lista con links
            continue
        if r.lstrip().startswith("|") and not re.search(r"\bad\d|\.mp4", r, re.I):   # encabezado/separador de tabla
            continue
        if PAT.search(r):
            malos.append(r.strip()[:140])
    if malos:
        print(json.dumps({"decision": "block", "reason":
              "⛔ LINKS (Leandro 20-10, 6.ª vez): estos renglones nombran un video/archivo SIN link azul. ⛔ Leandro YA VIO "
              "tu respuesta: NO la repitas entera (22-10: «respondés 2 veces lo mismo»). Mandá SÓLO estos renglones "
              "corregidos, con el link de cada uno (`preview_con_sonido.py` → `[x.mp4](../_PREVIEW/x.mp4)`; si la versión "
              "aún no existe, linkeá la vigente que se cambia), bajo «Links:». Si un renglón NO nombra un video, contestá "
              "sólo «—» (nada más):\n- "
              + "\n- ".join(malos[:12])}, ensure_ascii=False))


if __name__ == "__main__":
    main()
