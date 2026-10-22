# -*- coding: utf-8 -*-
"""eval_elegir_broll.py — mide `elegir_broll.py` contra el feedback MANUAL de Leandro de una auditoría de b-roll.

    python scripts/verificar/eval_elegir_broll.py analisis/auditoria-broll/R4.json analisis/auditoria-broll/_feedback_db/feedback
           [--propuestas analisis/auditoria-broll/R4-eval-propuestas.json] [--correr] [--api]

Con `--correr` corre `scripts/banco/elegir_lote.py` sobre TODAS las filas marcadas (un servidor de Gemma para el lote;
~40-90 s por frase) y guarda las propuestas; sin él, sólo puntúa propuestas ya guardadas.
Métricas (Leandro 07-10: «auditoría muestreo + feedback manual yo»):
  MALO REPETIDO  filas «no pega» + clips reemplazados el 07-10: ¿el elegidor vuelve a proponer ESE clip en su top 3? (objetivo 0)
  ACIERTO        filas «pega»: ¿el clip que Leandro aprobó está en el top 3? (cota baja: hay equivalentes)
  MEJOR SERÍA    filas con «mejor sería» que nombra una ruta del banco: ¿está en el top 3?
  SIN B-ROLL     cuántas veces dice SIN B-ROLL y en qué filas (para revisar contra lo que pidió).
"""
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[2]


def main():
    a = sys.argv[1:]
    src, fb_dir = Path(a[0]), Path(a[1])
    prop = src.with_name(src.stem + "-eval-propuestas.json")
    if "--propuestas" in a:
        prop = Path(a[a.index("--propuestas") + 1])
    if "--modelo" in a:      # bench-local 14-10: rerank con otro GGUF (llama_local.MODELOS_ALT); sin el flag, la E4B de siempre
        __import__("os").environ["LLAMA_LOCAL_MODELO"] = a[a.index("--modelo") + 1]
    filas = {r["id"].replace(".", "_"): r for r in json.loads(src.read_text(encoding="utf-8"))["filas"]}
    fb = {}
    for p in fb_dir.glob("*.json"):
        d = json.loads(p.read_text(encoding="utf-8"))
        fb[p.stem] = d.get("data", d)
    # 07-10: el id es pieza+t0; si otra sesión re-editó la pieza, los t0 corren (ad3 8,83 → 8,63) y el feedback viejo
    # no encuentra su fila → se re-ubica por PIEZA + CLIP con el t0 más cercano (≤ 1,5 s).
    norm0 = lambda s: (s or "").replace("\\", "/").split("BANCO CLIPS MENTRA LABS/")[-1].lower()  # noqa: E731
    for k in [k for k in fb if k not in filas]:
        v = fb[k]
        cands = [(abs(r["t0"] - float(v.get("t0") or 0)), rid) for rid, r in filas.items()
                 if norm0(r.get("clip")) == norm0(v.get("clip")) and
                 f"{r['proyecto'].replace('FOUNDER-R4-', '')}-{r['pieza']}" == v.get("pieza")]
        cands.sort()
        if cands and cands[0][0] <= 1.5 and cands[0][1] not in fb:
            fb[cands[0][1]] = fb.pop(k)
            print(f"(re-ubicado) {k} → {cands[0][1]}")
    marcadas = [k for k, v in fb.items() if v.get("pega") and k in filas]
    if "--correr" in a:
        ids = [filas[k]["id"] for k in marcadas]
        cmd = [sys.executable, str(RAIZ / "scripts" / "banco" / "elegir_lote.py"), str(src), *ids, "--out", str(prop),
               "--sin-ledger"]
        if "--api" in a:
            cmd.append("--api")
        subprocess.run(cmd, env={**__import__("os").environ, "PYTHONUTF8": "1"})
    P = {x["id"].replace(".", "_"): x for x in json.loads(prop.read_text(encoding="utf-8"))} if prop.exists() else {}
    if not P:
        sys.exit(f"sin propuestas en {prop} (correr con --correr)")
    norm = lambda s: (s or "").replace("\\", "/").split("BANCO CLIPS MENTRA LABS/")[-1].lower()  # noqa: E731
    malos = rep = acierto = n_si = mejor_n = mejor_ok = sinb = 0
    det = []
    for k, v in fb.items():
        x = P.get(k)
        if not x:
            continue
        top = [norm(c["clip"]) for c in x.get("clips", [])[:3]]
        if x.get("sin_broll"):
            sinb += 1
            det.append(f"SIN B-ROLL  {k}  «{(x.get('frase') or '')[:50]}» (Leandro: {v.get('pega')})")
        actual = norm(filas.get(k, {}).get("clip"))
        if v.get("pega") == "no" or "viejo" in k:
            malos += 1
            if actual in top:
                rep += 1
                det.append(f"MALO REPETIDO  {k}  {actual}")
        elif v.get("pega") == "si":
            n_si += 1
            acierto += actual in top
        m = (v.get("mejor") or "")
        rutas = [w.strip(".,()") for w in m.split() if ".mp4" in w]
        if rutas:
            mejor_n += 1
            mejor_ok += any(norm(r) in top for r in rutas)
    print(f"MALO REPETIDO: {rep}/{malos} (objetivo 0) · ACIERTO (pega en top 3): {acierto}/{n_si} · "
          f"MEJOR SERÍA en top 3: {mejor_ok}/{mejor_n} · SIN B-ROLL: {sinb}")
    for d in det:
        print("  " + d)


if __name__ == "__main__":
    main()
