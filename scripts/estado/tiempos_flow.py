# -*- coding: utf-8 -*-
"""tiempos_flow.py — cuánto TARDA cada PROCESO de Cola Flow (Google Flow), no la lista de punta a punta (0 tokens).

Leandro 27-10: «si vas a contabilizar el tiempo hazlo bien. no desde el primer request hasta el ultimo. sino lo que
tarda cada proceso» (entre medio él no estaba y la máquina corría otras cosas). Fuente: las horas que la extensión
anota por ítem (`puente_flow.py estado --json` → items[].horas: inicio · envio_imagen · imagenes_listas · elegida ·
envio_video · videos_listos · bajado · fin).

    python scripts/estado/tiempos_flow.py              # la lista que tiene la extensión ahora
    python scripts/estado/tiempos_flow.py --items      # además, ítem por ítem
    python scripts/estado/tiempos_flow.py --json

Procesos de la máquina: preparar imagen · generar imagen (Flow) · preparar video · generar video (Flow) · bajar.
Aparte: elegir (Leandro) y lo que sobra del reloj (límite, pausas, quieto). Con «a la vez 1», preparar video arranca
en el último fin de otro ítem si es posterior a la elección (hasta ahí esperaba turno, no preparaba).
"""
import argparse
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass
try:
    from sistema.sin_ventana import kwargs_sin_ventana
except Exception:  # noqa: BLE001
    def kwargs_sin_ventana(**_):
        return {"creationflags": 0x08000000} if sys.platform == "win32" else {}

PUENTE = RAIZ / "scripts" / "flow" / "puente_flow.py"
ELEGIR = "elegir (Leandro)"
ORDEN = ["preparar imagen", "generar imagen (Flow)", ELEGIR, "preparar video · UGC", "preparar video · b-roll",
         "generar video (Flow) · UGC", "generar video (Flow) · b-roll", "bajar"]


def hora(s):
    return datetime.strptime(s, "%Y-%m-%d %H:%M:%S") if s else None


def dur(s):
    s = int(round(s))
    if s >= 3600:
        return f"{s // 3600} h {s % 3600 // 60:02d} min"
    return f"{s // 60}:{s % 60:02d}"


def leer_estado():
    r = subprocess.run([sys.executable, str(PUENTE), "estado", "--json"], capture_output=True, timeout=60,
                       **kwargs_sin_ventana())
    txt = r.stdout.decode("utf-8", "replace")
    if "{" not in txt:
        sys.exit(f"✗ el puente no devolvió estado: {txt.strip()[:200]}")
    return json.loads(txt[txt.index("{"):])


def fases(it, otros_fin, uno_a_la_vez):
    """[(proceso, desde, hasta)] de un ítem."""
    h = it.get("horas") or {}
    t = {k: hora(h.get(k)) for k in ("inicio", "envio_imagen", "imagenes_listas", "elegida",
                                      "envio_video", "videos_listos", "fin")}
    clase = "UGC" if it.get("tipo") == "video_aroll" else "b-roll"
    f = []
    if t["inicio"] and t["envio_imagen"]:
        f.append(("preparar imagen", t["inicio"], t["envio_imagen"]))
    if t["envio_imagen"] and t["imagenes_listas"]:
        f.append(("generar imagen (Flow)", t["envio_imagen"], t["imagenes_listas"]))
    if t["imagenes_listas"] and t["elegida"]:
        f.append((ELEGIR, t["imagenes_listas"], t["elegida"]))
    if t["envio_video"]:
        desde = t["elegida"] or t["inicio"]
        if uno_a_la_vez and desde:
            antes = [x for x in otros_fin if desde < x <= t["envio_video"]]
            if antes:
                desde = max(antes)
        if desde:
            f.append((f"preparar video · {clase}", desde, t["envio_video"]))
        if t["videos_listos"]:
            f.append((f"generar video (Flow) · {clase}", t["envio_video"], t["videos_listos"]))
            if t["fin"]:
                f.append(("bajar", t["videos_listos"], t["fin"]))
    elif t["elegida"] and t["fin"]:
        f.append(("bajar", t["elegida"], t["fin"]))  # imagen sola: se baja la elegida
    return [x for x in f if x[2] >= x[1]]


def union(iv):
    """Segundos cubiertos por los intervalos, sin contar dos veces lo superpuesto."""
    tot, ini, fin = 0.0, None, None
    for a, b in sorted(iv):
        if fin is None or a > fin:
            if fin is not None:
                tot += (fin - ini).total_seconds()
            ini, fin = a, b
        elif b > fin:
            fin = b
    if fin is not None:
        tot += (fin - ini).total_seconds()
    return tot


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--items", action="store_true", help="además, ítem por ítem")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    d = leer_estado()
    items = [it for it in d.get("items", []) if (it.get("horas") or {}).get("inicio")]
    if not items:
        print("sin ítems con horas en la lista de la extensión")
        return 1
    uno = (d.get("resumen") or {}).get("a_la_vez") == 1
    fines = {it["id"]: hora(it["horas"].get("fin")) for it in items}
    por_item = {it["id"]: fases(it, [f for i, f in fines.items() if f and i != it["id"]], uno) for it in items}

    todas = [x for fs in por_item.values() for x in fs]
    maq = [(x[1], x[2]) for x in todas if x[0] != ELEGIR]
    lea = [(x[1], x[2]) for x in todas if x[0] == ELEGIR]
    s_maq = union(maq)
    s_lea = union(maq + lea) - s_maq
    t0 = min(hora(it["horas"]["inicio"]) for it in items)
    t1 = max(x[2] for x in todas) if todas else t0
    s_reloj = (t1 - t0).total_seconds()
    s_resto = max(0.0, s_reloj - s_maq - s_lea)

    procesos = {}
    for n, x0, x1 in todas:
        procesos.setdefault(n, []).append((x1 - x0).total_seconds())

    if a.json:
        print(json.dumps({
            "piezas": sorted({it.get("pieza") for it in items if it.get("pieza")}),
            "a_la_vez_1": uno,
            "procesos": {n: {"n": len(v), "total_s": round(sum(v)), "prom_s": round(sum(v) / len(v)),
                             "min_s": round(min(v)), "max_s": round(max(v))} for n, v in procesos.items()},
            "maquina_s": round(s_maq), "esperando_leandro_s": round(s_lea), "resto_s": round(s_resto),
            "reloj_s": round(s_reloj),
            "items": {i: [[n, x0.strftime("%H:%M:%S"), x1.strftime("%H:%M:%S"), round((x1 - x0).total_seconds())]
                          for n, x0, x1 in fs] for i, fs in por_item.items()},
        }, ensure_ascii=False, indent=1))
        return 0

    piezas = ", ".join(sorted({it.get("pieza") for it in items if it.get("pieza")}))
    print(f"Cola Flow · {piezas} · {len(items)} ítems con horas · {'a la vez 1' if uno else 'varios a la vez'}")
    print(f"{'proceso':30} {'n':>3} {'total':>12} {'promedio':>9}  mín–máx")
    for n in ORDEN + sorted(set(procesos) - set(ORDEN)):
        v = procesos.get(n)
        if v:
            print(f"{n:30} {len(v):>3} {dur(sum(v)):>12} {dur(sum(v) / len(v)):>9}  {dur(min(v))}–{dur(max(v))}")
    print(f"— máquina trabajando (sin superponer): {dur(s_maq)}")
    print(f"— esperando a Leandro (elegir, con la máquina quieta): {dur(s_lea)}")
    print(f"— límite / pausas / quieto: {dur(s_resto)}")
    print(f"  (reloj de punta a punta {t0:%H:%M}–{t1:%H:%M} = {dur(s_reloj)}: sólo referencia, no es lo que tarda)")
    if a.items:
        for i, fs in por_item.items():
            print(f"  {i}: " + " · ".join(f"{n} {dur((x1 - x0).total_seconds())}" for n, x0, x1 in fs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
