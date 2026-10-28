"""agente_transcript.py — qué hizo un agente, leído de su transcript (.jsonl), sin abrirlo a mano (28-10, noche H67).

Dos usos:
  línea de tiempo (default): cada tool_use (USE), su resultado (RES), el texto del agente (TXT) y lo que recibió (USR)
  --ramas: separa el transcript por parentUuid; dos ramas vivas = DOS instancias del mismo agente
           (pasó 3 veces el 28-10 por un SendMessage a un agente de Workflow → IMPREVISTOS)

El agente se pasa por id (`a63b61a683c735df1`, alcanza el prefijo) o por ruta al .jsonl. Las horas salen en hora LOCAL.
  python scripts/sistema/agente_transcript.py a63b6 --desde 07:00 --ultimas 40
  python scripts/sistema/agente_transcript.py a63b6 --ramas --desde 07:00
"""
import argparse
import json
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

PROYECTOS = Path.home() / ".claude" / "projects"


def resolver(agente):
    p = Path(agente)
    if p.suffix == ".jsonl" and p.exists():
        return p
    hallados = sorted(PROYECTOS.glob(f"*/*/subagents/**/agent-{agente}*.jsonl"), key=lambda x: x.stat().st_mtime)
    if not hallados:
        sys.exit(f"no encuentro el transcript de «{agente}» bajo {PROYECTOS}")
    return hallados[-1]


def hora(d):
    ts = d.get("timestamp", "")
    try:
        return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone().strftime("%H:%M:%S")
    except ValueError:
        return ts[11:19]


def filas(d, ancho):
    t = d.get("type")
    c = (d.get("message") or {}).get("content")
    if isinstance(c, str) and t == "user":
        yield "USR", "", c[:ancho]
        return
    if not isinstance(c, list):
        return
    for b in c:
        bt = b.get("type")
        if bt == "tool_use":
            inp = b.get("input", {})
            s = inp.get("command") or inp.get("message") or inp.get("file_path") or json.dumps(inp, ensure_ascii=False)
            yield "USE", b.get("name"), str(s)[:ancho]
        elif bt == "tool_result":
            cc = b.get("content")
            if isinstance(cc, list):
                cc = " ".join(x.get("text", "") for x in cc if isinstance(x, dict))
            yield "RES", "", str(cc)[:ancho // 2]
        elif bt == "text":
            yield ("TXT" if t == "assistant" else "USR"), "", b.get("text", "")[:ancho]


def imprimir(d, ancho, desde):
    h = hora(d)
    if h < desde:
        return 0
    n = 0
    for tipo, nombre, s in filas(d, ancho):
        print(h, tipo, nombre, s.replace("\n", " | ")) if nombre else print(h, tipo, s.replace("\n", " | "))
        n += 1
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("agente", help="id del agente (o su prefijo) o ruta al .jsonl")
    ap.add_argument("--desde", default="00:00:00", help="hora LOCAL HH:MM[:SS] desde la que se muestra")
    ap.add_argument("--ancho", type=int, default=200)
    ap.add_argument("--ultimas", type=int, default=0, help="sólo las últimas N filas de la línea de tiempo")
    ap.add_argument("--ramas", action="store_true", help="separar por parentUuid (instancias duplicadas)")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    desde = a.desde if a.desde.count(":") == 2 else a.desde + ":00"
    f = resolver(a.agente)
    ent = []
    for line in open(f, encoding="utf-8"):
        try:
            ent.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    print(f"# {f}")
    if not a.ramas:
        if a.ultimas:
            import io
            from contextlib import redirect_stdout
            buf = io.StringIO()
            with redirect_stdout(buf):
                for d in ent:
                    imprimir(d, a.ancho, desde)
            print("\n".join(buf.getvalue().splitlines()[-a.ultimas:]))
        else:
            for d in ent:
                imprimir(d, a.ancho, desde)
        return
    ent = [d for d in ent if "uuid" in d]
    by = {d["uuid"]: d for d in ent}
    hijos = defaultdict(list)
    for d in ent:
        hijos[d.get("parentUuid")].append(d["uuid"])
    hojas = [d["uuid"] for d in ent if not hijos.get(d["uuid"])]
    print(f"entradas={len(ent)} hojas={len(hojas)}")
    for u, hs in hijos.items():
        if u and len(hs) > 1 and u in by and hora(by[u]) >= desde:
            print("BIFURCA en", hora(by[u]), u[:8], "→", [hora(by[h]) + ":" + h[:8] for h in hs])
    for h in hojas:
        cad, u = [], h
        while u and u in by:
            cad.append(by[u])
            u = by[u].get("parentUuid")
        cad.reverse()
        if hora(cad[-1]) < desde:
            continue
        print(f"\n=== RAMA hoja {h[:8]} (última {hora(cad[-1])}, {len(cad)} entradas)")
        for d in cad:
            imprimir(d, a.ancho, desde)


if __name__ == "__main__":
    main()
