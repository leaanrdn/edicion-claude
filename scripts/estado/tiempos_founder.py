# -*- coding: utf-8 -*-
"""tiempos_founder.py — cuánto TARDÓ cada paso de un proyecto FOUNDER (0 tokens). Leandro 06-10: «registrá los tiempos
que te lleva cada paso».

    python scripts/estado/tiempos_founder.py FOUNDER/FOUNDER-R4-MADRE                       # informe → <proy>/_TIEMPOS.md
    python scripts/estado/tiempos_founder.py FOUNDER/FOUNDER-R4-MADRE --marca "guión limpio"          # empieza un paso
    python scripts/estado/tiempos_founder.py FOUNDER/FOUNDER-R4-MADRE --marca "guión limpio" --fin    # termina un paso
        [--hora "06-10 20:07"] [--nota "…"]   (hora explícita = reconstruido de un log; sin ella, ahora)

DOS FUENTES:
1. PASOS DEL PROYECTO (transcribir crudos, guión, esperar a Leandro, cortar, volteo, fichas…): REGISTRO EXPLÍCITO en
   `<proy>/_tiempos.jsonl`, una línea por evento (inicio/fin). ⛔ No se miden por fecha de archivo: Edit/Write RE-CREAN
   el archivo (Windows: ctime = mtime = la última edición), y un JSON corregido a mano decía «1,5 h» de transcripción cuando
   fueron 20 s (medido 06-10). El coordinador marca cada paso al empezar y al terminar.
2. (24-10, vigente) PIEZAS: `<proy>/_logs/_tiempos_pasos.jsonl` (lo escribe editar.py, EXACTO) + `analisis/_tiempos/gpu_esperas.jsonl`:
   por pieza y por paso, reloj, corridas (re-trabajo), rc≠0 y espera de GPU. `--sin-escribir` = sólo mostrar.
   (Lo de abajo, por archivos de las herramientas, es el método VIEJO y ya no se usa:) `edit/job.json`
   (arranque) · `edit/_compose/av_nosubs_ORIGINAL.mp4` (build hecho) · `_compose/compuesto_sin_texto.mp4` (composición) ·
   `edit/final.mp4` (texto + cierre) · `FINAL CLAUDE/<proy>-adN.mp4` (entrega). La duración del agente (su aviso) va con --marca.
"""
import json
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[2]
DL = Path(__file__).resolve().parents[3]          # .../Downloads
sys.path[:0] = [str(RAIZ / "scripts" / "comun"), str(Path(__file__).resolve().parent)]
import tanda_nombre as _TN
import tiempos_procesos as _TP                    # pertenece() con los alias (FOUNDER-H60-RENOVADA-4 = H59)
from collections import defaultdict


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def ts_de(s):
    if not s:
        return datetime.now().timestamp()
    for fmt in ("%d-%m %H:%M:%S", "%d-%m %H:%M"):
        try:
            d = datetime.strptime(s, fmt)
            return d.replace(year=datetime.now().year).timestamp()
        except ValueError:
            pass
    sys.exit(f"!! --hora «{s}»: usar «DD-MM HH:MM[:SS]»")


def hhmm(t):
    return datetime.fromtimestamp(t).strftime("%d-%m %H:%M") if t else "—"


def dur(a, b):
    if not a or not b or b < a:
        return "—"
    m = (b - a) / 60
    if m < 1:
        return f"{(b - a):.0f} s"
    return f"{m:.0f} min" if m < 90 else f"{m / 60:.1f} h"


def mod(p):
    try:
        return Path(p).stat().st_mtime
    except OSError:
        return None


def marcar(proy, paso, fin, hora, nota):
    ev = {"paso": paso, "evento": "fin" if fin else "inicio", "t": ts_de(hora), "hora": hora or None, "nota": nota or None}
    with open(proy / "_tiempos.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(ev, ensure_ascii=False) + "\n")
    print(f"  marcado: {paso} · {ev['evento']} · {hhmm(ev['t'])}")


def pasos(proy):
    p = proy / "_tiempos.jsonl"
    if not p.exists():
        return []
    abiertos, filas = {}, []
    for ln in p.read_text(encoding="utf-8").splitlines():
        if not ln.strip():
            continue
        ev = json.loads(ln)
        if ev["evento"] == "inicio":
            abiertos[ev["paso"]] = ev
        else:
            ini = abiertos.pop(ev["paso"], None)
            filas.append((ev["paso"], ini["t"] if ini else None, ev["t"], " · ".join(x for x in ((ini or {}).get("nota"), ev.get("nota")) if x)))
    for paso, ini in abiertos.items():
        filas.append((paso, ini["t"], None, (ini.get("nota") or "") + " (EN CURSO)"))
    return sorted(filas, key=lambda f: f[1] or f[2] or 0)


# Orden de los pasos de editar.py (los que no estén acá van después, por orden alfabético)
ORDEN_PASOS = ["job", "anclar", "build", "qa_build", "subs", "qa_subs", "cartel", "fx", "etapa_av", "etapa_texto",
               "cierre", "qa_final", "test_cortes"]


def pasos_editar(proy):
    """Filas de `<proy>/_logs/_tiempos_pasos.jsonl` (las escribe editar.py: pieza, paso, rc, ini, fin, seg). Las líneas
    rotas se saltean; las viejas sin `rc` cuentan como rc 0."""
    p = proy / "_logs" / "_tiempos_pasos.jsonl"
    out = []
    if p.exists():
        for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                f = json.loads(ln)
            except ValueError:
                continue
            if isinstance(f, dict) and f.get("paso"):
                out.append(f)
    return out


def esperas_gpu(proy):
    """Esperas de GPU/Whisper de esta tanda (`analisis/_tiempos/gpu_esperas.jsonl`, las escribe gpu_lock.py), por pieza.
    Sólo las filas que NOMBRAN la tanda (con su alias de Leandro, si lo tiene): las sin tanda no se pueden atribuir acá."""
    log = RAIZ / "analisis" / "_tiempos" / "gpu_esperas.jsonl"
    h = _TN.alias_carpeta(proy.name) or proy.name
    out = defaultdict(lambda: [0, 0.0])
    if log.exists():
        for ln in log.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                g = json.loads(ln)
            except ValueError:
                continue
            tn = g.get("tanda") or ""
            if _TP.pertenece(h, tn) or _TP.pertenece(proy.name, tn):
                q = out[g.get("pieza") or "-"]
                q[0] += 1
                q[1] += g.get("espera_s") or 0
    return out


def orden_pz(x):
    m = "".join(ch for ch in str(x) if ch.isdigit())
    return (0, int(m)) if m else (1, str(x))


def tabla_pasos(proy):
    """(filas por pieza, filas por pieza×paso) a partir de los pasos de editar.py. Cada fila de pieza:
    corridas, rc≠0, reloj (Σ seg), re-trabajo (Σ seg de todas las corridas de un paso menos la ÚLTIMA), arranque y fin."""
    por = defaultdict(lambda: defaultdict(list))
    for f in pasos_editar(proy):
        por[f.get("pieza") or "-"][f["paso"]].append(f)
    piezas, detalle = {}, []
    for pz in sorted(por, key=orden_pz):
        n = rc = 0
        reloj = retr = 0.0
        ini = fin = None
        for paso in sorted(por[pz], key=lambda s: (ORDEN_PASOS.index(s) if s in ORDEN_PASOS else 99, s)):
            fs = sorted(por[pz][paso], key=lambda f: f.get("ini") or "")
            seg = sum(f.get("seg") or 0 for f in fs)
            r = sum(1 for f in fs if f.get("rc") not in (None, 0))
            re_ = seg - (fs[-1].get("seg") or 0)
            detalle.append((pz, paso, len(fs), r, seg, re_))
            n += len(fs)
            rc += r
            reloj += seg
            retr += re_
            for f in fs:
                ini = min(ini, f["ini"]) if ini and f.get("ini") else (ini or f.get("ini"))
                fin = max(fin, f["fin"]) if fin and f.get("fin") else (fin or f.get("fin"))
        piezas[pz] = {"n": n, "rc": rc, "reloj": reloj, "retrabajo": retr, "ini": ini, "fin": fin}
    return piezas, detalle


def informe(proy):
    L = [f"# {proy.name} — tiempos por paso", "",
         f"> `scripts/estado/tiempos_founder.py` · actualizado {datetime.now():%d-%m %H:%M}. Pasos del proyecto = registro "
         "explícito (`_tiempos.jsonl`); piezas = `_logs/_tiempos_pasos.jsonl` (lo escribe editar.py, exacto) + "
         "`gpu_esperas.jsonl` (gpu_lock.py).", ""]
    marcas = pasos(proy)
    if marcas:
        L += ["| paso | empezó | terminó | tardó | nota |", "|---|---|---|---|---|"]
        tot = 0
        for paso, a, b, nota in marcas:
            L.append(f"| {paso} | {hhmm(a)} | {hhmm(b)} | {dur(a, b)} | {nota} |")
            if a and b and not paso.lower().startswith("espera"):
                tot += b - a
        L.append(f"| **trabajo del proyecto (sin las «espera…»)** | | | **{dur(1, 1 + tot) if tot else '—'}** | |")
        L.append("")
    piezas, detalle = tabla_pasos(proy)
    gpu = esperas_gpu(proy)
    if not piezas:
        L += ["_Sin `_logs/_tiempos_pasos.jsonl`: esta tanda se editó antes de que editar.py registrara los pasos._", ""]
        return "\n".join(L) + "\n"
    L += ["## Por pieza", "",
          "| pieza | corridas | rc≠0 | reloj de pasos | re-trabajo | espera GPU | arranque | último paso | entrega |",
          "|---|---|---|---|---|---|---|---|---|"]
    T = [0, 0, 0.0, 0.0, 0, 0.0]
    for pz, r in piezas.items():
        g = gpu.get(pz, [0, 0.0])
        ent = None
        if pz != "-":          # entrega: FINAL CLAUDE/<proy>-adN.mp4 o dentro de FINAL CLAUDE/<proy>/
            ent = mod(DL / "FINAL CLAUDE" / proy.name / f"{proy.name}-{pz}.mp4") or mod(DL / "FINAL CLAUDE" / f"{proy.name}-{pz}.mp4")
        L.append(f"| {pz} | {r['n']} | {r['rc'] or '—'} | {seg_txt(r['reloj'])} | {seg_txt(r['retrabajo'])} | "
                 f"{seg_txt(g[1]) + f' ({g[0]})' if g[0] else '—'} | {(r['ini'] or '—')[5:16]} | {(r['fin'] or '—')[5:16]} | {hhmm(ent)} |")
        T[0] += r["n"]
        T[1] += r["rc"]
        T[2] += r["reloj"]
        T[3] += r["retrabajo"]
        T[4] += g[0]
        T[5] += g[1]
    L.append(f"| **TOTAL** | **{T[0]}** | **{T[1]}** | **{seg_txt(T[2])}** | **{seg_txt(T[3])}** | "
             f"**{seg_txt(T[5]) + f' ({T[4]})' if T[4] else '—'}** | | | |")
    sin_pz = [(pz, v) for pz, v in gpu.items() if pz not in piezas]
    if sin_pz:
        L.append("")
        L.append("Esperas de GPU de piezas sin pasos registrados: " + ", ".join(f"{pz} {seg_txt(v[1])} ({v[0]})" for pz, v in sin_pz))
    L += ["", "## Por pieza y paso", "",
          "| pieza | paso | corridas | rc≠0 | reloj | re-trabajo |", "|---|---|---|---|---|---|"]
    for pz, paso, n, r, seg, re_ in detalle:
        L.append(f"| {pz} | {paso} | {n} | {r or '—'} | {seg_txt(seg)} | {seg_txt(re_) if n > 1 else '—'} |")
    L += ["", "reloj = Σ de las corridas del paso · re-trabajo = lo de las corridas anteriores a la última (un paso corrido "
          "1 vez no tiene) · rc≠0 = corridas que terminaron en rojo (un `qa_*` en rojo sale con rc≠0 sin ser un error del motor).",
          "Los pasos corren en paralelo entre piezas: el reloj de la tanda NO es la suma (ver `tiempos_procesos.py`, «sin atribuir»).", ""]
    return "\n".join(L) + "\n"


def seg_txt(s):
    return f"{s:.0f} s" if s < 90 else (f"{s / 60:.1f} min" if s < 5400 else f"{s / 3600:.1f} h")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    def opt(k):
        return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
    if "--marca" in sys.argv:
        proy = _dlx(sys.argv[1], True).resolve()
        marcar(proy, opt("--marca"), "--fin" in sys.argv, opt("--hora"), opt("--nota"))
        return
    if not args:
        sys.exit(__doc__)
    for rel in args:
        proy = _dlx(rel, True).resolve()
        txt = informe(proy)
        print(txt)
        if "--sin-escribir" not in sys.argv:
            (proy / "_TIEMPOS.md").write_text(txt, encoding="utf-8")


if __name__ == "__main__":
    main()
