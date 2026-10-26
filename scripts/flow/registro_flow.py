"""Registro de una sesión de Google Flow: tokens por PASO, procesos y tiempos (0 tokens: lee la transcripción).

Por qué existe (Leandro 26-10: «registra uso de tokens, cada paso, procesos, así tenemos mediciones y registros»):
cada sesión que maneja Flow (piloto Claude in Chrome) tiene que dejar cuánto costó cada envío, para comparar contra
Flow a mano y contra una extensión propia. Misma unidad que `costo_*.py` (`transcripts_claude.mensajes/unidades`:
pasos por `message.id`, CRUDO = in+cw+cr+out, EQ = in + 1,25·cw + 0,1·cr + 5·out).

Deja:
  - en pantalla: totales, reparto por tipo de paso (chrome · shell · archivos · otro · texto) y los 5 pasos más caros
  - una fila en `analisis/_flow/registro.jsonl` (idempotente por sesión + ventana)

Uso:
    python scripts/flow/registro_flow.py <sesion-id|ruta.jsonl> [--desde HH:MM] [--hasta HH:MM] [--envios N]
                                         [--nota "…"] [--seco]
"""
import argparse, json, sys
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
import transcripts_claude as TC  # noqa: E402  (UNA lectura de transcripciones, misma unidad que costo_*.py)

REGISTRO = RAIZ / "analisis" / "_flow" / "registro.jsonl"


def ruta_de(x):
    p = Path(x)
    if p.suffix == ".jsonl" and p.exists():
        return p
    hits = sorted((Path.home() / ".claude" / "projects").glob(f"*/{x}.jsonl"))
    if not hits:
        sys.exit(f"no encuentro la transcripción de {x}")
    return hits[0]


def herramientas_por_id(p):
    """message.id → nombres de herramientas usadas en esa respuesta (una respuesta ocupa varias líneas)."""
    H = defaultdict(list)
    for linea in p.open(encoding="utf-8", errors="replace"):
        try:
            d = json.loads(linea)
        except ValueError:
            continue
        m = d.get("message") or {}
        if d.get("type") != "assistant" or not m.get("id"):
            continue
        for c in m.get("content") or []:
            if isinstance(c, dict) and c.get("type") == "tool_use":
                H[m["id"]].append(c.get("name", "?"))
    return H


def tipo_de(nombres):
    if not nombres:
        return "texto"
    if any(n.startswith("mcp__claude-in-chrome__") for n in nombres):
        return "chrome"
    if any(n in ("Bash", "PowerShell") for n in nombres):
        return "shell"
    if any(n in ("Read", "Edit", "Write", "Grep", "Glob") for n in nombres):
        return "archivos"
    return "otro"


def corto(n):
    return n.replace("mcp__claude-in-chrome__", "chrome:")


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # consola cp1252 de Windows
    ap = argparse.ArgumentParser()
    ap.add_argument("sesion")
    ap.add_argument("--desde", help="HH:MM (hora local, mismo día de la sesión)")
    ap.add_argument("--hasta", help="HH:MM")
    ap.add_argument("--envios", type=int, default=0, help="envíos a Flow en la ventana (para EQ por envío)")
    ap.add_argument("--nota", default="")
    ap.add_argument("--seco", action="store_true")
    a = ap.parse_args()

    p = ruta_de(a.sesion)
    H = herramientas_por_id(p)
    msgs = TC.mensajes(p)
    if a.desde:
        msgs = [m for m in msgs if m["ts"].strftime("%H:%M") >= a.desde]
    if a.hasta:
        msgs = [m for m in msgs if m["ts"].strftime("%H:%M") <= a.hasta]
    if not msgs:
        sys.exit("sin pasos en esa ventana")

    U = TC.unidades(msgs)
    por_tipo = defaultdict(lambda: {"pasos": 0, "eq": 0.0, "crudo": 0})
    por_herr = defaultdict(int)
    filas = []
    for m in msgs:
        u1 = TC.unidades([m])
        nombres = H.get(m["id"], [])
        t = tipo_de(nombres)
        por_tipo[t]["pasos"] += 1
        por_tipo[t]["eq"] += u1["eq"]
        por_tipo[t]["crudo"] += u1["crudo"]
        for n in nombres:
            por_herr[corto(n)] += 1
        filas.append((u1["eq"], m["ts"].strftime("%H:%M:%S"), ",".join(corto(n) for n in nombres) or "texto"))

    t0, t1 = msgs[0]["ts"], msgs[-1]["ts"]
    minutos = round((t1 - t0).total_seconds() / 60, 1)
    print(f"sesión {p.stem[:8]} · {t0:%Y-%m-%d %H:%M} → {t1:%H:%M} · {minutos} min · {U['pasos']} pasos")
    print(f"CRUDO {U['crudo']/1e6:.2f} M · EQ {U['eq']/1e6:.2f} M · salida {U['out']/1e3:.1f} k")
    if a.envios:
        print(f"por envío ({a.envios}): EQ {U['eq']/a.envios/1e3:.0f} k · {U['pasos']/a.envios:.1f} pasos")
    for t, v in sorted(por_tipo.items(), key=lambda kv: -kv[1]["eq"]):
        print(f"  {t:9s} {v['pasos']:4d} pasos · EQ {v['eq']/1e6:.2f} M ({100*v['eq']/U['eq']:.0f} %)")
    print("  herramientas: " + " · ".join(f"{k} {v}" for k, v in sorted(por_herr.items(), key=lambda kv: -kv[1])[:8]))
    print("  pasos más caros:")
    for eq, hora, nom in sorted(filas, reverse=True)[:5]:
        print(f"    {hora} EQ {eq/1e3:.0f} k · {nom[:70]}")

    fila = {"sesion": p.stem, "fecha": f"{t0:%Y-%m-%d}", "desde": f"{t0:%H:%M}", "hasta": f"{t1:%H:%M}",
            "minutos": minutos, "pasos": U["pasos"], "crudo": U["crudo"], "eq": round(U["eq"]),
            "envios": a.envios, "eq_por_envio": round(U["eq"] / a.envios) if a.envios else None,
            "por_tipo": {t: {"pasos": v["pasos"], "eq": round(v["eq"])} for t, v in por_tipo.items()},
            "herramientas": dict(por_herr), "nota": a.nota}
    if a.seco:
        return
    REGISTRO.parent.mkdir(parents=True, exist_ok=True)
    viejas = REGISTRO.read_text(encoding="utf-8").splitlines() if REGISTRO.exists() else []
    clave = (fila["sesion"], fila["desde"], fila["hasta"])
    viejas = [l for l in viejas if l.strip() and tuple(json.loads(l).get(k) for k in ("sesion", "desde", "hasta")) != clave]
    REGISTRO.write_text("\n".join(viejas + [json.dumps(fila, ensure_ascii=False)]) + "\n", encoding="utf-8")
    print(f"→ {REGISTRO.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
