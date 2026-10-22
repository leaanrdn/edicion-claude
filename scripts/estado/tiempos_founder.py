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
2. PIEZAS (FASE A/B/C + entrega): por los archivos que crean las HERRAMIENTAS (nadie los edita a mano): `edit/job.json`
   (arranque) · `edit/_compose/av_nosubs_ORIGINAL.mp4` (build hecho) · `_compose/compuesto_sin_texto.mp4` (composición) ·
   `edit/final.mp4` (texto + cierre) · `FINAL CLAUDE/<proy>-adN.mp4` (entrega). La duración del agente (su aviso) va con --marca.
"""
import json
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DL = Path(__file__).resolve().parents[3]          # .../Downloads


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


def cre(p):
    try:
        return Path(p).stat().st_ctime
    except OSError:
        return None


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


def piezas(proy):
    out = []
    for ad in sorted(proy.glob("ad*/"), key=lambda p: int("".join(ch for ch in p.name if ch.isdigit()) or 0)):
        e = ad / "edit"
        job = cre(e / "job.json")
        build = cre(e / "_compose" / "av_nosubs_ORIGINAL.mp4")
        comp = cre(e / "_compose" / "compuesto_sin_texto.mp4")
        fin = mod(e / "final.mp4")
        ent = mod(DL / "FINAL CLAUDE" / f"{proy.name}-{ad.name}.mp4")
        out.append((ad.name, job, build, comp, fin, ent))
    return out


def informe(proy):
    L = [f"# {proy.name} — tiempos por paso", "",
         f"> `scripts/estado/tiempos_founder.py` · actualizado {datetime.now():%d-%m %H:%M}. Pasos del proyecto = registro "
         "explícito (`_tiempos.jsonl`); piezas = archivos de las herramientas.", "",
         "| paso | empezó | terminó | tardó | nota |", "|---|---|---|---|---|"]
    tot = 0
    for paso, a, b, nota in pasos(proy):
        L.append(f"| {paso} | {hhmm(a)} | {hhmm(b)} | {dur(a, b)} | {nota} |")
        if a and b and not paso.lower().startswith("espera"):
            tot += b - a
    L.append(f"| **trabajo del proyecto (sin las «espera…»)** | | | **{dur(1, 1 + tot) if tot else '—'}** | |")
    L += ["", "| pieza | arranque | FASE A build | FASE B composición | FASE C texto+cierre | entrega | TOTAL |",
          "|---|---|---|---|---|---|---|"]
    for ad, job, build, comp, fin, ent in piezas(proy):
        L.append(f"| {ad} | {hhmm(job)} | {dur(job, build)} | {dur(build, comp)} | {dur(comp, fin)} | {hhmm(ent)} | "
                 f"{dur(job, ent or fin)} |")
    return "\n".join(L) + "\n"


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
