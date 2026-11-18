# -*- coding: utf-8 -*-
"""concurrencia_piezas.py — ¿conviene editar 2 piezas a la vez o 3? Con lo YA registrado: cuánto tarda cada paso de
editar.py según cuántas piezas corrían a la vez, y cuánto RINDE el reloj (piezas cerradas por hora).

    python scripts/analisis/concurrencia_piezas.py                       # todo lo registrado (desde 21-10)
    python scripts/analisis/concurrencia_piezas.py --desde 2026-10-27    # sólo desde esa fecha (p. ej. tras un cambio de motor)
    python scripts/analisis/concurrencia_piezas.py --tanda H69 --md      # pasos de las tandas con «H69» en el nombre, en markdown
    python scripts/analisis/concurrencia_piezas.py --por edicion         # tabla de pasos por piezas EN EDICIÓN (no por pasos solapados)

Fuentes (sólo lee; corrido desde un worktree lee los datos del VIVO):
  · <Downloads>/*/_logs/_tiempos_pasos.jsonl y <Downloads>/*/*/_logs/… ← editar.py (pieza, paso, rc, ini, fin, seg). Es la
    duración EXACTA de cada paso. NO se usa `procesos.jsonl` para durar un editar.py: corrido en segundo plano queda con 0,1 s.
  · analisis/_tiempos/gpu_esperas.jsonl ← gpu_lock.py (espera del turno de GPU/Whisper; ts = fin de la espera).
  · analisis/_tiempos/maquina.jsonl ← muestreo_maquina.py (commit de RAM y GPU por segundo; es MANUAL: cubre sólo los
    ratos en que alguien lo lanzó).
  · analisis/_tiempos/ram_esperas.jsonl ← cierre_pieza.py (desde 31-10): cada espera ≥ 3 s del cierre porque el commit de
    RAM estaba ≥ CIERRE_RAM_MAX (default = UMBRAL_COMMIT_PCT de scripts/comun/ram_commit.py: 85 % hasta el 10-11, 90 % después). Campo `modo`: «control» (o sin `modo`) = la espera VIEJA, ≤ 300 s por control y, en
    los carriles GPU/visión, en SERIE · «pieza» = la NUEVA (31-10 noche): UNA fila por invocación con la espera compartida
    (≤ CIERRE_ESPERA_RAM_S, 30) · «reintento» = control que murió por falta de RAM y se re-corrió en serie.
    La sección «Antes / después del arreglo» parte en la 1.ª fila «pieza»/«reintento» (o en --arreglo-ram).
  · analisis/_tiempos/cierre_colgados.jsonl ← el vigía de cierre_pieza.py (control sin avance → se mata y reintenta).
  · <tanda>/<pieza>/edit/timeline.json (out_end = largo de la pieza en s, para normalizar: un hook de 6 s no es un cuerpo de 40 s).

Dos concurrencias:
  · PASO (máquina): cuántas piezas DISTINTAS tenían un paso de editar.py corriendo durante este paso (promedio pesado por
    tiempo, redondeado; 1 = sola). Mide la CONTENCIÓN (GPU, disco, CPU).
  · EDICIÓN (la que decide el coordinador ≈ editores vivos): una «sesión de pieza» va del 1.er al último paso con pausas
    ≤ --pausa min (15: el 95 % de las pausas entre pasos de una pieza dura < 4 min). Nivel = sesiones abiertas a la vez.
RENDIMIENTO (lo que decide), por nivel de EDICIÓN: piezas por hora por la ley de Little = k ÷ reloj MEDIO de una pieza
completa (sesión con `build` cuyo último paso es un `cierre` rc 0). «Cerradas por hora en cada nivel» NO sirve: cada tanda
se vacía 3→2→1 y el nivel bajo se lleva las colas. 3 a la vez rinde más que 2 si k ÷ reloj es mayor, aunque cada paso
tarde más. El intervalo 10-90 % del cociente sale de un bootstrap por DÍA (las piezas de una tanda no son independientes).
Cuelgues (paso ≥ --cuelgue s, 300) van APARTE: no entran a las medianas; se cuentan por hora de cada nivel y se
clasifican por CAUSA: vigía (fila en cierre_colgados) · espera por RAM medida (ram_esperas) · espera por RAM inferida
(paso del cierre con commit ≥ 85 % en ≥ 90 % de sus primeros 300 s muestreados) · otra · sin muestreo.
Pruebas/sombras (tanda que empieza con «_») cargan la máquina (cuentan para la concurrencia) pero no entran a las tablas.
Pasos triviales (job, anclar, test_cortes, diagnostico_rojo…) y corridas < 1 s (no-op / caché) no entran a las medianas.
"""
import argparse
import bisect
import datetime as dt
import json
import math
import random
import re
import statistics as st
import sys
from collections import Counter, defaultdict
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass

AQUI = Path(__file__).resolve().parents[2]
# corrido desde un worktree (.claude/worktrees/<x>): los DATOS son los del vivo, no la copia vieja del worktree
EDIC = AQUI.parents[2] if (AQUI.parent.name == "worktrees" and AQUI.parents[1].name == ".claude") else AQUI
DOWN = EDIC.parent
TIEMPOS = EDIC / "analisis" / "_tiempos"
TRIVIAL = re.compile(r"^(job|anclar|test_cortes|listar|diagnostico_rojo.*)$")
CON_CIERRE = re.compile(r"^(cierre|etapa_)")   # pasos que corren cierre_pieza.py (y su espera por RAM)
CAUSAS = ["vigía", "espera RAM (medida)", "espera RAM (inferida)", "otra, commit ≥ 85 %", "otra, commit < 85 %",
          "sin muestreo, cierre 5-6,5 min", "sin muestreo"]
ORDEN = ["transcribir", "build", "qa_build", "subs", "qa_subs", "cartel", "fx", "qa_final", "etapa_av", "etapa_texto", "cierre"]
NIVELES = (1, 2, 3, 4)          # 4 = «4+»
MIN_SEG = 1.0                   # corrida más corta = no-op / caché


def ts(s):
    return dt.datetime.strptime(s[:19], "%Y-%m-%d %H:%M:%S").timestamp()


def fecha(t):
    return dt.datetime.fromtimestamp(t).strftime("%Y-%m-%d")


def niv(x):
    return min(max(1, int(x + 0.5)), NIVELES[-1])


def rot(k):
    return f"{k}+" if k == NIVELES[-1] else str(k)


# ─────────────────────────────────────────────────────────── lectura

def leer_jsonl(p):
    try:
        with open(p, encoding="utf-8", errors="replace") as fh:
            for ln in fh:
                try:
                    yield json.loads(ln)
                except Exception:  # noqa: BLE001
                    continue
    except OSError:
        return


def leer_pasos():
    archivos = sorted(set(DOWN.glob("*/_logs/_tiempos_pasos.jsonl")) | set(DOWN.glob("*/*/_logs/_tiempos_pasos.jsonl")))
    filas = []
    for f in archivos:
        tdir = f.parent.parent
        for d in leer_jsonl(f):
            p = d.get("pieza")
            if not p or p == "-":
                continue
            try:
                a = ts(d["ini"])
                seg = float(d["seg"]) if d.get("seg") is not None else ts(d["fin"]) - a
            except Exception:  # noqa: BLE001
                continue
            filas.append({"tanda": tdir.name, "tdir": tdir, "pieza": p, "clave": (tdir.name, p),
                          "paso": d.get("paso") or "?", "rc": d.get("rc"), "a": a, "b": a + max(seg, 0.0), "seg": seg,
                          "prueba": tdir.name.startswith("_")})
    filas.sort(key=lambda r: r["a"])
    return filas


_LARGO = {}


def largo(tdir, pieza):
    k = (str(tdir), pieza)
    if k not in _LARGO:
        v = None
        try:
            v = float(json.loads((tdir / pieza / "edit" / "timeline.json").read_text(encoding="utf-8")).get("out_end") or 0)
        except Exception:  # noqa: BLE001
            pass
        _LARGO[k] = v if v and 2 <= v <= 600 else None
    return _LARGO[k]


# ─────────────────────────────────────────────────────────── escaleras (nivel en el tiempo)

def escalera(intervalos):
    """[(a, b)] → (T, N): N[i] intervalos abiertos desde T[i] hasta T[i+1]."""
    ev = sorted([(a, 1) for a, b in intervalos if b > a] + [(b, -1) for a, b in intervalos if b > a])
    T, N, n = [], [], 0
    for t, s in ev:
        n += s
        if T and T[-1] == t:
            N[-1] = n
        else:
            T.append(t)
            N.append(n)
    return T, N


def nivel_en(esc, t):
    T, N = esc
    i = bisect.bisect_right(T, t) - 1
    return N[i] if 0 <= i < len(N) else 0


def promedio(esc, a, b):
    if b <= a:
        return nivel_en(esc, a)
    T, N = esc
    i = max(bisect.bisect_right(T, a) - 1, 0)
    tot = 0.0
    while i < len(T) and T[i] < b:
        x0 = max(a, T[i])
        x1 = min(b, T[i + 1]) if i + 1 < len(T) else b
        if x1 > x0 and T[i] <= x0:
            tot += N[i] * (x1 - x0)
        i += 1
    return tot / (b - a)


def segundos_por_nivel(esc, ventanas):
    """{nivel: s} integrando la escalera dentro de las ventanas [(t0, t1)] (sólo nivel ≥ 1)."""
    T, N = esc
    out = Counter()
    for t0, t1 in ventanas:
        i = max(bisect.bisect_right(T, t0) - 1, 0)
        while i < len(T) - 1 and T[i] < t1:
            x0, x1 = max(T[i], t0), min(T[i + 1], t1)
            if x1 > x0 and N[i] > 0:
                out[min(N[i], NIVELES[-1])] += x1 - x0
            i += 1
    return out


def unir(intervalos):
    out = []
    for a, b in sorted(intervalos):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [tuple(x) for x in out]


def recortar(intervalos, t0, t1):
    return [(max(a, t0), min(b, t1)) for a, b in intervalos if min(b, t1) > max(a, t0)]


def dentro(t, ventanas):
    return any(a <= t <= b for a, b in ventanas)


# ─────────────────────────────────────────────────────────── sesiones de pieza

def sesiones(filas, pausa_s):
    por = defaultdict(list)
    for r in filas:
        por[r["clave"]].append(r)
    out = []
    for v in por.values():
        grupos, cur, fin = [], [v[0]], v[0]["b"]
        for r in v[1:]:
            if r["a"] - fin > pausa_s:
                grupos.append(cur)
                cur = []
            cur.append(r)
            fin = max(fin, r["b"])
        grupos.append(cur)
        for g in grupos:
            utiles = [r for r in g if not TRIVIAL.match(r["paso"])]
            ult = utiles[-1] if utiles else None
            out.append({"clave": g[0]["clave"], "tanda": g[0]["tanda"], "tdir": g[0]["tdir"], "pieza": g[0]["pieza"],
                        "a": g[0]["a"], "b": max(r["b"] for r in g), "pasos": g, "prueba": g[0]["prueba"],
                        "build": any(r["paso"] == "build" for r in g),
                        "verde": bool(ult) and ult["paso"] == "cierre" and ult["rc"] == 0})
    return out


# ─────────────────────────────────────────────────────────── estadística

def pct(v, q):
    if not v:
        return None
    s = sorted(v)
    k = (len(s) - 1) * q
    i = int(math.floor(k))
    j = min(i + 1, len(s) - 1)
    return s[i] + (s[j] - s[i]) * (k - i)


def med(v):
    return st.median(v) if v else None


def f1(x, nd=1):
    return "—" if x is None else f"{x:.{nd}f}".replace(".", ",")


def tabla(cab, filas, md):
    if md:
        out = ["| " + " | ".join(cab) + " |", "|" + "|".join("---" for _ in cab) + "|"]
        out += ["| " + " | ".join(str(c) for c in f) + " |" for f in filas]
        return "\n".join(out)
    anchos = [max(len(str(c)) for c in col) for col in zip(cab, *filas)] if filas else [len(c) for c in cab]
    lin = lambda f: "  ".join(str(c).ljust(w) if i == 0 else str(c).rjust(w) for i, (c, w) in enumerate(zip(f, anchos)))
    return "\n".join([lin(cab), "  ".join("-" * w for w in anchos)] + [lin(f) for f in filas])


# ─────────────────────────────────────────────────────────── main

def main():
    ap = argparse.ArgumentParser(description="Pasos de editar.py y rendimiento según cuántas piezas corren a la vez.")
    ap.add_argument("--desde", help="AAAA-MM-DD (inclusive)")
    ap.add_argument("--hasta", help="AAAA-MM-DD (inclusive)")
    ap.add_argument("--tanda", help="sólo tandas cuyo nombre contiene esto (pasos); el rendimiento, en sus horas de edición")
    ap.add_argument("--md", action="store_true", help="tablas en markdown")
    ap.add_argument("--por", choices=("paso", "edicion"), default="paso",
                    help="concurrencia de la tabla de pasos: pasos solapados (máquina, default) o piezas en edición")
    ap.add_argument("--pausa", type=float, default=15, help="min de pausa que corta una sesión de pieza (15)")
    ap.add_argument("--cuelgue", type=float, default=300, help="s desde los que un paso es cuelgue (300)")
    ap.add_argument("--incluir-pruebas", action="store_true", help="las tandas «_…» (sombras, pruebas) también en las tablas")
    ap.add_argument("--arreglo-ram", help="«AAAA-MM-DD[ HH:MM]» desde cuándo corre la espera por RAM NUEVA (una por invocación);"
                                          " default: la 1.ª fila modo pieza/reintento de ram_esperas.jsonl")
    a = ap.parse_args()

    filas = leer_pasos()
    if not filas:
        print(f"Sin _tiempos_pasos.jsonl bajo {DOWN}")
        return 1
    t0 = ts(a.desde + " 00:00:00") if a.desde else filas[0]["a"] - 1
    t1 = ts(a.hasta + " 23:59:59") if a.hasta else max(r["b"] for r in filas) + 1
    tanda_ok = (lambda n: a.tanda.lower() in n.lower()) if a.tanda else (lambda n: True)
    vale = lambda r: (a.incluir_pruebas or not r["prueba"]) and tanda_ok(r["tanda"])

    # ── escaleras: máquina (pasos corriendo, por pieza distinta) y edición (sesiones abiertas)
    por_pieza = defaultdict(list)
    for r in filas:
        por_pieza[r["clave"]].append((r["a"], r["b"]))
    esc_m = escalera([iv for v in por_pieza.values() for iv in unir(v)])
    ses = sesiones(filas, a.pausa * 60)
    esc_e = escalera([(s["a"], s["b"]) for s in ses])
    for r in filas:
        r["cm"] = niv(promedio(esc_m, r["a"], r["b"]))
        r["ce"] = niv(promedio(esc_e, r["a"], r["b"]))
        r["len"] = largo(r["tdir"], r["pieza"])

    # ventanas de rendimiento: [t0, t1]; con --tanda, sólo las horas en que esa tanda tenía una pieza en edición
    ventanas = [(t0, t1)]
    if a.tanda:
        ventanas = unir([(max(s["a"], t0), min(s["b"], t1)) for s in ses if tanda_ok(s["tanda"]) and min(s["b"], t1) > max(s["a"], t0)])
        if not ventanas:
            print(f"Sin pasos de una tanda que contenga «{a.tanda}» entre {fecha(t0)} y {fecha(t1)}")
            return 1

    sel = [r for r in filas if vale(r) and t0 <= r["a"] <= t1 and not TRIVIAL.match(r["paso"])]
    clave_c = "cm" if a.por == "paso" else "ce"
    nombre_c = "pasos solapados (máquina)" if a.por == "paso" else "piezas en edición"

    # ── 1) tabla paso × concurrencia
    pasos = sorted({r["paso"] for r in sel}, key=lambda p: (ORDEN.index(p) if p in ORDEN else 99, p))
    filas_t, lent = [], defaultdict(list)       # lent[k] = [(peso, log(cociente vs nivel 1))]
    for p in pasos:
        rs = [r for r in sel if r["paso"] == p]
        buenos = [r for r in rs if MIN_SEG <= r["seg"] < a.cuelgue]
        if len(buenos) < 5:
            continue
        fila = [p]
        ref = None
        for k in NIVELES:
            g = [r for r in buenos if r[clave_c] == k]
            gn = [r["seg"] / r["len"] for r in g if r["len"]]
            c = sum(1 for r in rs if r[clave_c] == k and r["seg"] >= a.cuelgue)
            m_n = med(gn)
            if k == 1:
                ref = m_n
            elif ref and m_n and len(gn) >= 3:
                lent[k].append((min(len(gn), len([r for r in buenos if r[clave_c] == 1 and r["len"]])), math.log(m_n / ref)))
            fila.append(f"{len(g)}" + (f" ({c}c)" if c else ""))
            fila.append(f"{f1(med([r['seg'] for r in g]))} / {f1(pct([r['seg'] for r in g], .75))}")
            fila.append(f1(m_n, 2) + ("" if k == 1 or not (ref and m_n) else f" ×{f1(m_n / ref, 2)}"))
        filas_t.append(fila)
    cab = ["paso"]
    for k in NIVELES:
        cab += [f"n@{rot(k)}", f"med/p75 s @{rot(k)}", f"s/s video @{rot(k)}"]
    print(("## " if a.md else "") + f"Pasos de editar.py por concurrencia — {nombre_c}"
          + (f" · tandas «{a.tanda}»" if a.tanda else "") + f" · {fecha(t0)} → {fecha(min(t1, max(r['b'] for r in filas)))}")
    print()
    print(tabla(cab, filas_t, a.md))
    print()
    print("n = corridas ≥ 1 s y < cuelgue ((Nc) = cuelgues aparte) · med/p75 en s · s/s video = mediana de s por s de pieza"
          " (×N = cuántas veces la de 1 sola).")
    idx = {}
    for k in NIVELES[1:]:
        if lent[k]:
            w = sum(p for p, _ in lent[k])
            idx[k] = math.exp(sum(p * x for p, x in lent[k]) / w) if w else None
    print("Índice de lentitud (media geométrica pesada de los ×N, normalizado por largo): "
          + " · ".join(f"{rot(k)} a la vez ×{f1(v, 2)}" for k, v in idx.items() if v))
    print()

    # ── 2) horas de reloj por piezas en edición: cuelgues, esperas de GPU, RAM
    seg_niv = segundos_por_nivel(esc_e, ventanas)
    en_v = lambda t: t0 <= t <= t1 and dentro(t, ventanas)
    cuel_e, cuel_min = Counter(), Counter()
    for r in filas:
        if r["prueba"] or r["seg"] < a.cuelgue or not en_v((r["a"] + r["b"]) / 2):
            continue
        k = min(nivel_en(esc_e, (r["a"] + r["b"]) / 2), NIVELES[-1]) or 1
        cuel_e[k] += 1
        cuel_min[k] += r["seg"] / 60

    # esperas de GPU y máquina por nivel de edición
    esp_n, esp_s = Counter(), Counter()
    for d in leer_jsonl(TIEMPOS / "gpu_esperas.jsonl"):
        try:
            t = ts(d["ts"]) - float(d.get("espera_s") or 0) / 2
        except Exception:  # noqa: BLE001
            continue
        if not en_v(t):
            continue
        k = min(nivel_en(esc_e, t), NIVELES[-1])
        if k:
            esp_n[k] += 1
            esp_s[k] += float(d.get("espera_s") or 0)
    # esperas por RAM del cierre (cierre_pieza.py, desde 31-10; ts = fin de la espera)
    hay_ram = (TIEMPOS / "ram_esperas.jsonl").exists()
    ram_n, ram_s, ram_filas, ram_todas = Counter(), Counter(), [], []
    for d in leer_jsonl(TIEMPOS / "ram_esperas.jsonl"):
        try:
            e = float(d.get("espera_s") or 0)
            t = ts(d["ts"]) - e / 2
        except Exception:  # noqa: BLE001
            continue
        d["_t"], d["_modo"] = t, d.get("modo") or "control"
        ram_todas.append(d)
        if d["_modo"] == "reintento" and e < 3:      # un reintento sin espera no es una espera (se cuenta aparte)
            continue
        ram_filas.append((t, e, d.get("tanda"), d.get("pieza")))
        if not en_v(t):
            continue
        k = min(nivel_en(esc_e, t), NIVELES[-1])
        if k:
            ram_n[k] += 1
            ram_s[k] += e
    commit, gpu_u, muestras, serie = defaultdict(list), defaultdict(list), 0, []
    for d in leer_jsonl(TIEMPOS / "maquina.jsonl"):
        try:
            t = ts(d["ts"])
        except Exception:  # noqa: BLE001
            continue
        if d.get("commit_pct") is not None:
            serie.append((t, d["commit_pct"]))
        if not en_v(t):
            continue
        k = min(nivel_en(esc_e, t), NIVELES[-1])
        if not k:
            continue
        muestras += 1
        if d.get("commit_pct") is not None:
            commit[k].append(d["commit_pct"])
        if d.get("gpu_util") is not None:
            gpu_u[k].append(d["gpu_util"])

    filas_r = []
    for k in NIVELES:
        h = seg_niv.get(k, 0) / 3600
        if h <= 0:
            continue
        c85 = f"{round(100 * sum(c >= 85 for c in commit[k]) / len(commit[k]))} %" if commit[k] else "—"
        filas_r.append([f"{rot(k)} a la vez", f1(h), f"{cuel_e[k]} ({f1(cuel_e[k] / h, 2)})", f1(cuel_min[k] / h),
                        f"{esp_n[k]} · {f1(esp_s[k] / 60 / h)}",
                        f"{ram_n[k]} · {f1(ram_s[k] / 60 / h)}" if hay_ram else "—",
                        f"{f1(med(commit[k]))} / {f1(pct(commit[k], .9))} / {c85}", f1(med(gpu_u[k]), 0),
                        f1(len(commit[k]) / 3600)])
    print(("## " if a.md else "") + "Horas de reloj según piezas EN EDICIÓN (≈ editores vivos)")
    print()
    print(tabla(["nivel", "horas", "cuelgues (/h)", "min colgado /h", "esperas GPU n · min/h", "esperas RAM n · min/h",
                 "commit med/p90/≥85", "GPU % med", "h con muestreo"], filas_r, a.md))
    print()
    print(f"Muestreo de máquina (commit/GPU): {f1(muestras / 3600)} h dentro del período (`muestreo_maquina.py` es manual:"
          " sólo cubre los ratos en que alguien lo lanzó). Esperas RAM: "
          + (f"{len(ram_filas)} fila(s) en ram_esperas.jsonl." if hay_ram else "todavía sin ram_esperas.jsonl (se registra desde 31-10)."))
    print()

    # ── 2b) cuelgues por CAUSA: ¿la máquina se trabó o el cierre esperó RAM?
    serie.sort()
    ST = [x[0] for x in serie]
    vig = []
    for d in leer_jsonl(TIEMPOS / "cierre_colgados.jsonl"):
        try:
            vig.append(ts(d["cuando"]))
        except Exception:  # noqa: BLE001
            continue

    def causa(r):
        if any(r["a"] <= t <= r["b"] for t in vig):
            return "vigía"
        esp = sum(e for t, e, tn, p in ram_filas if r["a"] - 5 <= t <= r["b"] + 5
                  and (not tn or tn == r["tanda"]) and (not p or p == r["pieza"]))
        if esp >= min(240.0, 0.4 * r["seg"]):
            return "espera RAM (medida)"
        i, j = bisect.bisect_left(ST, r["a"]), bisect.bisect_right(ST, r["a"] + 300)
        c = [serie[x][1] for x in range(i, j)]
        if len(c) < 60:      # sin commit medido: un paso del cierre de 5-6,5 min tiene la FIRMA de 1 espera de 300 s
            return "sin muestreo, cierre 5-6,5 min" if CON_CIERRE.match(r["paso"]) and r["seg"] < 390 else "sin muestreo"
        alto = sum(x >= 85 for x in c) / len(c) >= 0.9
        if alto and CON_CIERRE.match(r["paso"]):
            return "espera RAM (inferida)"
        return "otra, commit ≥ 85 %" if alto else "otra, commit < 85 %"

    cz_n, cz_m = defaultdict(Counter), defaultdict(Counter)
    for r in filas:
        if r["prueba"] or r["seg"] < a.cuelgue or not en_v((r["a"] + r["b"]) / 2):
            continue
        k = min(nivel_en(esc_e, (r["a"] + r["b"]) / 2), NIVELES[-1]) or 1
        cz = causa(r)
        cz_n[cz][k] += 1
        cz_m[cz][k] += r["seg"] / 60
    if cz_n:
        filas_c = []
        for cz in CAUSAS:
            if not cz_n.get(cz):
                continue
            filas_c.append([cz] + [f"{cz_n[cz][k]} · {f1(cz_m[cz][k], 0)}" if cz_n[cz][k] else "—" for k in NIVELES]
                           + [f"{sum(cz_n[cz].values())} · {f1(sum(cz_m[cz].values()), 0)}"])
        print(("## " if a.md else "") + f"Cuelgues (pasos ≥ {a.cuelgue:.0f} s) por causa — n · min, según piezas en edición")
        print()
        print(tabla(["causa"] + [f"{rot(k)} a la vez" for k in NIVELES] + ["total"], filas_c, a.md))
        print()
        con_m = sum(sum(cz_n[cz].values()) for cz in CAUSAS if not cz.startswith("sin muestreo"))
        ram_c = sum(sum(cz_n[cz].values()) for cz in ("espera RAM (medida)", "espera RAM (inferida)"))
        print("RAM inferida = paso del cierre (cierre / etapa_*) con commit ≥ 85 % en ≥ 90 % de sus primeros 300 s: hasta el"
              " arreglo del 31-10 el cierre esperaba ≤ 300 s POR CONTROL a que baje la RAM (CIERRE_RAM_MAX) y en los carriles"
              " GPU las esperas se SUMABAN; el vigía no lo ve (no es un subproceso trabado). Desde el arreglo: ≤"
              " CIERRE_ESPERA_RAM_S (30) por invocación — ver «Antes / después»."
              + (f" Con muestreo: {ram_c} de {con_m} cuelgues son espera por RAM." if con_m else ""))
        print()

    # ── 2c) antes / después del arreglo de la espera por RAM (31-10 noche: una espera por invocación, no por control)
    corte = None
    if a.arreglo_ram:
        corte = ts((a.arreglo_ram + " 00:00:00")[:19] if len(a.arreglo_ram) <= 10 else (a.arreglo_ram + ":00")[:19])
        origen = f"--arreglo-ram {a.arreglo_ram}"
    else:
        nuevas = [d["_t"] for d in ram_todas if d["_modo"] in ("pieza", "reintento")]
        if nuevas:
            corte = min(nuevas) - 600          # la 1.ª fila nueva llega después de la 1.ª corrida con el arreglo
            origen = "1.ª fila modo pieza/reintento de ram_esperas.jsonl (−10 min)"
    print(("## " if a.md else "") + "Antes / después del arreglo de la espera por RAM (cierre y etapas)")
    print()
    if corte is None:
        print("Todavía no hay corridas con el arreglo (ninguna fila modo «pieza»/«reintento» en ram_esperas.jsonl; o pasar"
              " --arreglo-ram AAAA-MM-DD HH:MM). El antes/después real se ve con la próxima tanda editada.")
        print()
    else:
        filas_ad = []
        for paso in ("etapa_av", "etapa_texto", "cierre"):
            for nombre, cond in (("antes", lambda r: r["a"] < corte), ("después", lambda r: r["a"] >= corte)):
                g = [r for r in filas if r["paso"] == paso and vale(r) and en_v(r["a"]) and cond(r) and r["seg"] >= MIN_SEG]
                if not g:
                    continue
                cu = [r for r in g if r["seg"] >= a.cuelgue]
                ok = [r["seg"] for r in g if r["seg"] < a.cuelgue]
                por_n = {k: [r["seg"] for r in g if r["seg"] < a.cuelgue and min(r["ce"], NIVELES[-1]) == k] for k in (1, 2, 3)}
                filas_ad.append([paso, nombre, len(g), f"{f1(med(ok))} / {f1(pct(ok, .75))}",
                                 f"{len(cu)} ({f1(100 * len(cu) / len(g), 0)} %)", f1(sum(r['seg'] for r in cu) / 60, 0)]
                                + [f"{f1(med(por_n[k]))} (n {len(por_n[k])})" if por_n[k] else "—" for k in (1, 2, 3)])
        print(f"Corte: {dt.datetime.fromtimestamp(corte):%Y-%m-%d %H:%M} ({origen}).")
        print()
        if filas_ad:
            print(tabla(["paso", "período", "n", "med/p75 s (sin cuelgues)", f"≥ {a.cuelgue:.0f} s n (%)", "min colgado",
                         "med @1", "med @2", "med @3"], filas_ad, a.md))
            print()
        ant = [d for d in ram_todas if d["_modo"] == "control" and d["_t"] < corte]
        pie = [d for d in ram_todas if d["_modo"] == "pieza" and d["_t"] >= corte]
        rei = [d for d in ram_todas if d["_modo"] == "reintento" and d["_t"] >= corte]
        e_ = lambda d: float(d.get("espera_s") or 0)
        print(f"- Esperas por RAM ANTES (por control): {len(ant)} fila(s) · {f1(sum(map(e_, ant)) / 60)} min sumados"
              f" (los hilos se pisan: es suma, no reloj).")
        print(f"- DESPUÉS (una por invocación): {len(pie)} fila(s) · media {f1(sum(map(e_, pie)) / len(pie) if pie else None)} s"
              f" · {sum(1 for d in pie if d.get('vencida'))} vencida(s) (agotaron el presupuesto con la RAM alta).")
        salv = sum(1 for d in rei if not d.get("sin_ram_otra_vez"))
        print(f"- Reintentos por falta de RAM: {len(rei)} · {salv} salieron sin falta de RAM la 2.ª vez"
              f" · {len(rei) - salv} volvieron a morir por RAM (quedaron ROJO, como antes del arreglo).")
        print()

    # ── 3) pieza completa (1.er paso → cierre verde, con build) y RENDIMIENTO por la ley de Little (piezas/h = k ÷ reloj medio)
    por_k = defaultdict(list)
    for s in ses:
        if s["prueba"] or not s["build"] or not s["verde"] or not en_v(s["b"]) or not tanda_ok(s["tanda"]):
            continue
        utiles = [r for r in s["pasos"] if not TRIVIAL.match(r["paso"])]
        w = (s["b"] - s["a"]) / 60
        maq = min(sum(r["seg"] for r in s["pasos"]) / 60, w)
        por_k[niv(promedio(esc_e, s["a"], s["b"]))].append({
            "w": w, "maq": maq, "colg": sum(r["seg"] for r in s["pasos"] if r["seg"] >= a.cuelgue) / 60,
            "pasos": len(utiles), "builds": sum(r["paso"] == "build" for r in utiles),
            "rojos": sum(1 for r in utiles if r["rc"] not in (0, None)), "dia": fecha(s["b"]),
            "len": largo(s["tdir"], s["pieza"])})
    mean = lambda v: sum(v) / len(v) if v else None

    def little(k, g, sin_colg=False):
        w = mean([x["w"] - (x["colg"] if sin_colg else 0) for x in g])
        return 60 * k / w if w else None

    filas_s = []
    for k in NIVELES:
        g = por_k.get(k)
        if not g:
            continue
        filas_s.append([f"{rot(k)} a la vez", len(g), f"{f1(mean([x['w'] for x in g]))} / {f1(med([x['w'] for x in g]))}",
                        f1(mean([x["maq"] for x in g])), f1(mean([x["colg"] for x in g])),
                        f1(mean([x["w"] - x["maq"] for x in g])), f1(med([x["pasos"] for x in g]), 0),
                        f1(mean([x["builds"] for x in g]), 2), f1(mean([x["rojos"] for x in g]), 1),
                        f1(med([x["len"] for x in g if x["len"]])), f1(little(k, g), 2), f1(little(k, g, True), 2)])
    if filas_s:
        print(("## " if a.md else "") + "Pieza completa (1.er paso → cierre verde, con build) según piezas en edición")
        print()
        print(tabla(["nivel", "n", "reloj media/med min", "máquina media", "colgado media", "editor piensa media",
                     "pasos med", "builds media", "rc≠0 media", "largo med s", "piezas/h", "piezas/h sin cuelgues"],
                    filas_s, a.md))
        print()
        print("nivel = piezas en edición promedio durante la vida de la pieza · piezas/h = ley de Little (k ÷ reloj MEDIO:"
              " la media, no la mediana, porque los cuelgues son tiempo real) · «sin cuelgues» = restando los pasos ≥"
              f" {a.cuelgue:.0f} s · rc≠0 = pasos que salieron en rojo/error (re-corridas).")
        print()

    # ── 4) veredicto 2 vs 3 (bootstrap por DÍA: las piezas de una misma tanda no son independientes)
    print(("## " if a.md else "") + "Veredicto 2 vs 3")
    print()
    g2, g3 = por_k.get(2, []), por_k.get(3, [])
    if len(g2) < 5 or len(g3) < 5:
        print(f"Faltan piezas completas para comparar (con 2: {len(g2)} · con 3: {len(g3)}; hacen falta ≥ 5 en cada nivel).")
        return 0
    dias = sorted({x["dia"] for x in g2 + g3})
    por_dia = defaultdict(lambda: {2: [], 3: []})
    for k, g in ((2, g2), (3, g3)):
        for x in g:
            por_dia[x["dia"]][k].append(x)

    def cociente(ds, sin_colg=False):
        a2 = [x for d in ds for x in por_dia[d][2]]
        a3 = [x for d in ds for x in por_dia[d][3]]
        if not a2 or not a3:
            return None
        l2, l3 = little(2, a2, sin_colg), little(3, a3, sin_colg)
        return l3 / l2 if l2 and l3 else None

    rng = random.Random(7)
    muestras_b = [[rng.choice(dias) for _ in dias] for _ in range(2000)]
    inter = {}
    for sc in (False, True):
        boot = sorted(x for x in (cociente(m, sc) for m in muestras_b) if x)
        inter[sc] = (cociente(dias, sc), pct(boot, .1), pct(boot, .9)) if len(boot) >= 50 else (cociente(dias, sc), None, None)
    r, lo, hi = inter[False]
    r_sc, lo_sc, hi_sc = inter[True]
    d2, d3 = len({x["dia"] for x in g2}), len({x["dia"] for x in g3})
    h2, h3 = seg_niv.get(2, 0) / 3600, seg_niv.get(3, 0) / 3600
    print(f"- Piezas por hora (Little), 3 vs 2: ×{f1(r, 2)} (10-90 % bootstrap por día: {f1(lo, 2)} – {f1(hi, 2)};"
          f" {len(g2)} piezas en {d2} días con 2 · {len(g3)} en {d3} días con 3).")
    print(f"- Sin los cuelgues (techo si se elimina su causa; ver «por causa»): ×{f1(r_sc, 2)} ({f1(lo_sc, 2)} – {f1(hi_sc, 2)}).")
    if idx.get(3) and idx.get(2):
        print(f"- Cada paso de máquina (normalizado por largo) tarda ×{f1(idx[3] / idx[2], 2)} con 3 que con 2"
              f" (índice de lentitud por {nombre_c}).")
    if h2 and h3:
        print(f"- Cuelgues: {f1(cuel_e[2] / h2, 2)}/h con 2 · {f1(cuel_e[3] / h3, 2)}/h con 3"
              f" ({f1(cuel_min[2] / h2)} vs {f1(cuel_min[3] / h3)} min colgados por hora de reloj).")
    if commit[2] and commit[3]:
        p2 = 100 * sum(c >= 85 for c in commit[2]) / len(commit[2])
        p3 = 100 * sum(c >= 85 for c in commit[3]) / len(commit[3])
        print(f"- Commit de RAM ≥ 85 %: {p2:.0f} % del tiempo con 2 · {p3:.0f} % con 3 (muestreo: {f1(len(commit[2]) / 3600)} h"
              f" y {f1(len(commit[3]) / 3600)} h).")
    peor3 = h2 and h3 and cuel_e[3] / h3 > 1.3 * cuel_e[2] / h2
    if lo is not None and lo > 1.0:
        rec = "3 a la vez: rinde más aun con la contención"
    elif hi is not None and hi < 1.0:
        rec = "2 a la vez: con 3 la contención se come la ganancia"
    elif peor3:
        rec = ("2 a la vez: el rendimiento empata (el intervalo cruza ×1,0) y 3 trae más cuelgues y más RAM;"
               " con NO FALLAR > velocidad, a igual rendimiento gana el de menos riesgo")
    else:
        rec = "empate: el intervalo cruza ×1,0 y el riesgo es parecido; no hay base para cambiar la regla"
    decisivo = lo is not None and (lo > 1.0 or hi < 1.0)
    datos_ok = len(g2) >= 20 and len(g3) >= 20 and d2 >= 4 and d3 >= 4
    conf = "ALTA" if decisivo and datos_ok else "MEDIA" if decisivo or datos_ok else "BAJA"
    print(f"- Recomendación: {rec}. Confianza {conf}.")
    print("- Ojo: el nivel lo eligió el coordinador (no es un experimento al azar): tanda, día y estado del motor pueden"
          " diferir entre niveles. Para separarlo: alternar a propósito tandas con tope 2 y tope 3 y volver a correr esto.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
