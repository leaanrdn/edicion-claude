# -*- coding: utf-8 -*-
"""elegir_lote.py — corre `elegir_broll.py` sobre VARIAS filas de una auditoría de b-roll con UN solo servidor de Gemma
local (llama.cpp) encendido para todo el lote, y deja las propuestas en un JSON + una tabla corta.

    python scripts/banco/elegir_lote.py analisis/auditoria-broll/R4.json <id1> <id2> … [--sexo F --edad 60]
           [--out analisis/auditoria-broll/R4-reemplazos.json] [--api]

Cada id es el de la fila (`R4-MADRE-ad3-8.83`, con «.» o «_»). Por fila arma: frase = `frase_tapada`, `--oracion`,
`--anterior` = el clip de la fila previa de la MISMA pieza (Leandro 07-10: clips seguidos cuentan algo distinto) y
`--ledger` = el proyecto (no repetir lo ya usado). Uso: correcciones de una auditoría (07-10, R4).
"""
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
PY = sys.executable


def main():
    a = sys.argv[1:]
    src = Path(a.pop(0))
    extra = []
    for f in ("--sexo", "--edad"):
        if f in a:
            i = a.index(f); extra += [f, a[i + 1]]; del a[i:i + 2]
    out = src.with_name(src.stem + "-reemplazos.json")
    if "--out" in a:
        i = a.index("--out"); out = Path(a[i + 1]); del a[i:i + 2]
    if "--modelo" in a:      # bench-local 14-10: otro GGUF para el rerank (los hijos `elegir_broll.py` heredan la variable)
        i = a.index("--modelo"); __import__("os").environ["LLAMA_LOCAL_MODELO"] = a[i + 1]; del a[i:i + 2]
    api = "--api" in a
    # --sin-ledger: para EVALUAR contra una auditoría (los clips del video están en su ledger y el elegidor los
    # descartaría como «ya usado»: «malo repetido» daría 0 por trampa)
    sin_ledger = "--sin-ledger" in a
    ids = [x.replace("_", ".") for x in a if x not in ("--api", "--sin-ledger")]
    filas = json.loads(src.read_text(encoding="utf-8"))["filas"]
    vigentes = sorted([r for r in filas if r.get("estado") != "reemplazado"], key=lambda r: (r["proyecto"], r["pieza"], r["t0"]))
    res = []

    def correr():
        for fid in ids:
            r = next((x for x in filas if x["id"].replace("_", ".") == fid), None)
            if not r:
                print(f"!! {fid}: no está en {src.name}")
                continue
            prev = [x for x in vigentes if x["proyecto"] == r["proyecto"] and x["pieza"] == r["pieza"] and x["t0"] < r["t0"] - 0.05]
            cmd = [PY, str(RAIZ / "scripts" / "banco" / "elegir_broll.py"), r.get("frase_tapada") or "",
                   "--oracion", r.get("oracion") or "", "--json", "-n", "3"] + extra + \
                  ([] if sin_ledger else ["--ledger", f"FOUNDER/{r['proyecto']}"])
            if prev:
                cmd += ["--anterior", prev[-1]["clip"]]
            if api:
                cmd.append("--api")
            p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                               env={**__import__("os").environ, "PYTHONUTF8": "1"})
            try:
                j = json.loads(p.stdout)
            except json.JSONDecodeError:
                j = {"error": (p.stdout + p.stderr)[-400:]}
            j.update({"id": r["id"], "frase": r.get("frase_tapada"), "clip_actual": r["clip"], "t0": r["t0"], "t1": r["t1"],
                      "anterior": prev[-1]["clip"] if prev else None})
            res.append(j)
            tops = " | ".join(c["clip"] for c in j.get("clips", [])[:3]) or ("SIN B-ROLL: " + j.get("motivo", "")
                                                                          if j.get("sin_broll") else j.get("error", "?")[:120])
            print(f"- {r['id']} «{(r.get('frase_tapada') or '')[:50]}» → {tops}", flush=True)

    if api:
        correr()
    else:
        import llama_local as ll
        with ll.servidor():
            correr()
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"→ {out}")


if __name__ == "__main__":
    main()
