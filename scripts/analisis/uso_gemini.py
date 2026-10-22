# -*- coding: utf-8 -*-
"""uso_gemini.py — cuánto Gemini se usó, MEDIDO, y si alcanza para N renovadas por día.

    python scripts/analisis/uso_gemini.py                 # hoy (día de cuota = medianoche del Pacífico)
    python scripts/analisis/uso_gemini.py --dias 7        # los últimos 7 días de cuota
    python scripts/analisis/uso_gemini.py --renovadas 6   # meta de renovadas por día (default 6)

Lee `~/.gemini_uso/<día>.jsonl`, que escribe `scripts/comun/gemini.py` en CADA pedido de cualquier script que lo
importe (análisis de referencias, leer_frames, objeto_en_mano, inserts_referencia, indexar_gemini). Origen: Leandro
03-10 — «la intención de medir lo menos posible con gemini es por el tema de las cuotas diarias. pero si mides la
cantidad de uso diario exacto, puedes gestionarlo de acuerdo a 6 renovadas por día».

Imprime:
  1. por clave × modelo: pedidos aceptados (video/imagen/texto), rechazos por clase, tokens.
  2. TOPE DIARIO MEDIDO por clave × modelo: los aceptados de ese día antes del primer rechazo diario
     (`cuota_dia`: 429 por día o 402 sin crédito). Sin rechazo diario = «≥ N» (todavía no se tocó el techo).
  3. CONSUMO POR TANDA (campo `tanda`, sale del comando: Downloads/R70, guiones/H29…): pedidos aceptados.
  4. ¿ALCANZA? capacidad del día por modelo (suma de topes medidos de las claves vivas) contra
     consumo mediano por renovada × N. Lo que no tiene tope medido se dice «sin medir», no se inventa.
Las claves se nombran por su número (1-based en `~/.gemini_keys`), nunca por su valor.
"""
import json
import statistics
import sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import tanda_nombre as tn  # noqa: E402  (16-10: H<NN> y R<NN>; R76 == H29)


def _t(x):
    """nombre de tanda del registro -> canon (R76 y H29 suman juntas); '(sin tanda)' u otro, tal cual."""
    x = x or "(sin tanda)"
    return tn.canon(x) if tn.es_tanda(x) else x


USO = Path.home() / ".gemini_uso"


def leer(dias):
    filas = []
    for d in dias:
        f = USO / f"{d}.jsonl"
        if f.exists():
            filas += [json.loads(x) for x in f.read_text(encoding="utf-8").splitlines() if x.strip()]
    return filas


def main():
    a = sys.argv[1:]
    n_dias = int(a[a.index("--dias") + 1]) if "--dias" in a else 1
    meta = int(a[a.index("--renovadas") + 1]) if "--renovadas" in a else 6
    archivos = sorted(USO.glob("*.jsonl")) if USO.exists() else []
    if not archivos:
        print(f"sin registro todavía ({USO}): el uso se cuenta desde el 03-10, en cada pedido a Gemini")
        return 0
    ult = date.fromisoformat(archivos[-1].stem)
    dias = [(ult - timedelta(days=i)).isoformat() for i in range(n_dias)][::-1]
    filas = leer(dias)
    print(f"# Uso de Gemini — días de cuota {dias[0]} a {dias[-1]} · {len(filas)} pedidos registrados\n")

    # 1 · por clave × modelo
    por = defaultdict(lambda: defaultdict(int))
    tok = defaultdict(int)
    for f in filas:
        k = (f["dia"], f.get("clave"), f.get("modelo"))
        por[k][f["res"] if f["res"] != "ok" else f"ok_{f.get('tipo') or '?'}"] += 1
        tok[k] += f.get("tok") or 0
    print("| día | clave | modelo | aceptados (video/imagen/texto) | rechazos | tokens |")
    print("|---|---|---|---|---|---|")
    for k in sorted(por, key=lambda x: (x[0], x[1] or 0, x[2] or "")):
        c = por[k]
        ok = sum(v for x, v in c.items() if x.startswith("ok_"))
        det = "/".join(str(c.get(f"ok_{t}", 0)) for t in ("video", "imagen", "texto"))
        rech = ", ".join(f"{v}×{x}" for x, v in sorted(c.items()) if not x.startswith("ok_")) or "—"
        print(f"| {k[0]} | {k[1]} | {k[2]} | {ok} ({det}) | {rech} | {tok[k]:,} |".replace(",", "."))

    # 2 · tope diario medido
    tope = {}
    for d in dias:
        seq = defaultdict(list)
        for f in filas:
            if f["dia"] == d:
                seq[(f.get("clave"), f.get("modelo"))].append(f["res"])
        for k, rs in seq.items():
            ok_antes = 0
            for r in rs:
                if r == "cuota_dia":
                    tope.setdefault(k, []).append(("=", ok_antes))
                    break
                ok_antes += r == "ok"
            else:
                tope.setdefault(k, []).append(("≥", ok_antes))
    print("\n## Tope diario MEDIDO por clave × modelo (aceptados antes del primer rechazo diario)\n")
    for (cl, m), vs in sorted(tope.items(), key=lambda x: (x[0][1] or "", x[0][0] or 0)):
        # un rechazo diario SIN ningún aceptado antes no mide el techo: la clave ya venía agotada (uso no registrado,
        # p. ej. el día en que empezó el registro) o no tiene crédito (402). No es «tope 0».
        vs[:] = [x for x in vs if not (x[0] == "=" and x[1] == 0)] or [("agotada", 0)]
        if vs[0][0] == "agotada":
            print(f"- clave {cl} · {m}: AGOTADA al primer pedido registrado (techo sin medir)")
            continue
        exactos = [v for s, v in vs if s == "="]
        txt = (f"{min(exactos)}" + (f"-{max(exactos)}" if len(set(exactos)) > 1 else "")) if exactos else \
              f"≥ {max(v for _, v in vs)} (sin tocar el techo)"
        print(f"- clave {cl} · {m}: {txt}")

    # 3 · consumo por tanda
    por_tanda = defaultdict(int)
    for f in filas:
        if f["res"] == "ok":
            por_tanda[_t(f.get("tanda"))] += 1
    print("\n## Consumo por tanda (pedidos aceptados)\n")
    for t, n in sorted(por_tanda.items()):
        print(f"- {t}: {n}")

    # 3.bis · TOKENS POR TAREA de análisis/réplica de video (Leandro 03-10: «mide el uso de tokens en cada tarea que
    # corresponda análisis/réplica de video»). Gemini: de este registro. Claude: lo mide `costo_renovacion.py R<NN>`
    # (etapa REFERENCIAS), que se imprime aparte — son dos cuotas distintas y no se suman.
    tt = defaultdict(lambda: [0, 0, 0, 0, 0])     # pedidos ok · rechazados · tok_in · tok_out · tok total
    for f in filas:
        k = (_t(f.get("tanda")), f.get("tarea") or f.get("script") or "?")
        if f["res"] == "ok":
            tt[k][0] += 1
            tt[k][2] += f.get("tok_in") or 0
            tt[k][3] += f.get("tok_out") or 0
            tt[k][4] += f.get("tok") or 0
        else:
            tt[k][1] += 1
    print("\n## Tokens de GEMINI por tarea (análisis/réplica de video)\n")
    print("| tanda | tarea | pedidos ok | rechazados | tokens entrada | tokens salida | total |")
    print("|---|---|---|---|---|---|---|")
    for (t, ta), v in sorted(tt.items()):
        print(f"| {t} | {ta} | {v[0]} | {v[1]} | {v[2]:,} | {v[3]:,} | {v[4]:,} |".replace(",", "."))
    tandas = sorted({t for t, _ in tt if t[:1] in ("R", "H")})
    if tandas:
        print("\nTokens de CLAUDE de esas tareas: `python scripts/analisis/costo_renovacion.py "
              + " / ".join(tandas) + "` (etapa REFERENCIAS).")

    # 4 · ¿alcanza?
    reales = [n for t, n in por_tanda.items() if t != "(sin tanda)"]
    print(f"\n## ¿Alcanza para {meta} renovadas por día?\n")
    if not reales:
        print("- consumo por renovada: SIN MEDIR (todavía ninguna tanda registrada)")
        return 0
    cons = statistics.median(reales)
    nec = cons * meta
    cap = defaultdict(lambda: [0, False])
    for (cl, m), vs in tope.items():
        if vs and vs[0][0] == "agotada":
            cap[m][1] = True
            continue
        exactos = [v for s, v in vs if s == "="]
        if exactos:
            cap[m][0] += min(exactos)
        else:
            cap[m][0] += max(v for _, v in vs)
            cap[m][1] = True            # al menos una clave sin techo medido: la capacidad es un piso
    print(f"- consumo mediano por renovada: {cons:g} pedidos (n={len(reales)}) → {meta} renovadas = {nec:g} por día")
    for m, (c, piso) in sorted(cap.items()):
        estado = "ALCANZA" if c >= nec else ("todavía no se sabe (piso medido menor que lo necesario)" if piso else "NO ALCANZA")
        print(f"- {m}: capacidad {'≥ ' if piso else ''}{c} por día → {estado}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
