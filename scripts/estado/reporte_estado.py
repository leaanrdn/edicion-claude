"""Reporte de ESTADO por renovada en markdown, a 0 tokens (Leandro 21-10).

Una tabla por renovada con TODAS sus piezas (hooks adN + cuerpo): pieza · estado · video · qué falta.
Debajo de cada tabla, los documentos (PDF/.md) de Downloads/PRODUCCIÓN/<H..>/.

Uso:  python scripts/estado/reporte_estado.py [H36 H45 ...]
      sin argumentos = las renovadas de «Para editar» de RENOVADAS-REGISTRO.md
      --sin-preview  = linkea el mp4 de FINAL CLAUDE tal cual (no crea copia con sonido)

Video = el -vK MAYOR de FINAL CLAUDE (si no hay versión, el nombre sin versión); si no hay, MUESTRA-*.
Estado: ✅ entregado/cierre OK sin pendiente · ⏳ informe parcial · ❓ hay pendiente_leandro · ⏸ sin entregable.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

DL = Path(__file__).resolve().parents[3]
WS = DL / "EdicionClaude"
FINAL = DL / "FINAL CLAUDE"
PROD = DL / "PRODUCCIÓN"
SIN_PREVIEW = "--sin-preview" in sys.argv


def registro():
    """(lista de H «Para editar», texto de la fila de cada H)"""
    txt = (WS / "RENOVADAS-REGISTRO.md").read_text(encoding="utf-8")
    sec = re.split(r"^## ", txt, flags=re.M)
    filas = {}
    orden = []
    for s in sec:
        if s.startswith("Para editar"):
            for ln in s.splitlines():
                m = re.match(r"\|\s*(H\d+)\s*\|", ln)
                if m:
                    filas[m.group(1)] = ln
                    orden.append(m.group(1))
    return orden, filas


def carpetas_hook(h):
    out = []
    for base in (DL / "FOUNDER", DL):
        if base.is_dir():
            for d in sorted(base.iterdir()):
                if d.is_dir() and re.match(rf"(FOUNDER-)?{h}(?!\d)", d.name) and "CRUDOS" not in d.name:
                    out.append(d)
    return out


def num(p):
    return int(re.search(r"\d+", p.name).group())


def link_video(src):
    rel = None
    if not SIN_PREVIEW:
        try:
            from preview_con_sonido import preview
            src = preview(src)
        except Exception as e:  # noqa: BLE001
            print(f"!! preview {src.name}: {e}", file=sys.stderr)
    import os
    rel = os.path.relpath(src, WS).replace(os.sep, "/").replace(" ", "%20")
    return rel


def mejor_version(patron_base, extra_variante=False):
    """Busca <base>(-vK)?.mp4 en FINAL CLAUDE; devuelve [(etiqueta, path)] (una por variante)."""
    if not FINAL.is_dir():
        return []
    grupos = {}
    rx = re.compile(rf"^({patron_base}{'(?:-[A-Za-z0-9_-]+?)?' if extra_variante else ''})(?:-v(\d+))?\.mp4$")
    for f in FINAL.glob("*.mp4"):
        m = rx.match(f.name)
        if m and ".src_cards" not in f.name:
            k = int(m.group(2) or 0)
            cur = grupos.get(m.group(1))
            if cur is None or k > cur[0] or (k == cur[0] and f.stat().st_mtime > cur[1].stat().st_mtime):
                grupos[m.group(1)] = (k, f)
    return [(f.stem, f) for k, f in sorted(grupos.values(), key=lambda t: t[1].name)]


def muestras(h, n):
    out = []
    for f in sorted(DL.glob("MUESTRA-*.mp4")):
        if re.search(rf"{h}(?!\d)", f.name) and re.search(rf"ad{n}(?!\d)", f.name):
            out.append((f.stem, f))
    return out


def flow_headings(h):
    """({adN con clips de Flow}, ¿cuerpo en Flow?) leyendo los docs *BROLL*.md de PRODUCCIÓN."""
    ads, cuerpo = set(), False
    for d in PROD.glob(f"{h}*") if PROD.is_dir() else []:
        for md in d.glob("*BROLL*.md"):
            for ln in md.read_text(encoding="utf-8", errors="ignore").splitlines():
                if not ln.startswith("## "):
                    continue
                t = ln[3:].strip()
                if re.match(r"(C\d+|CUERPO)", t):
                    cuerpo = True
                    continue
                m = (re.match(rf"{h}[ -]?(?:ad)?0*(\d+)", t) or re.match(r"H0*(\d+)-[a-z]\b", t))
                if m:
                    ads.add(int(m.group(1)))
    return ads, cuerpo


def informe(pdir):
    f = pdir / "_INFORME.json"
    if f.exists():
        try:
            return json.loads(f.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            return {"_roto": True}
    return None


def corto(x, n=120):
    if isinstance(x, (list, tuple)):
        x = " · ".join(str(i) for i in x)
    x = re.sub(r"\s+", " ", str(x)).replace("|", "/").strip()
    return x if len(x) <= n else x[: n - 1] + "…"


def estado(inf, hay_video, flow):
    if inf is None or inf.get("_roto"):
        return ("✅" if hay_video else "⏸"), ("sin _INFORME.json" if hay_video else "")
    if inf.get("parcial"):
        return "⏳", corto(inf.get("falta") or inf.get("quede_en") or "parcial")
    pend = inf.get("pendiente_leandro")
    if pend:
        return "❓", corto(pend)
    ok = str(inf.get("veredicto_cierre", "")).upper().startswith("OK") or inf.get("entregable")
    if ok and hay_video:
        return "✅", ""
    return "⏸", corto(inf.get("falta") or inf.get("quede_en") or "")


def fila(nombre, pdir, vids, flow, defecto="sin entregable"):
    inf = informe(pdir) if pdir else None
    est, falta = estado(inf, bool(vids), flow)
    if not vids and not falta:
        falta = "espera clips de Flow" if flow else defecto
    if vids:
        links = " · ".join(f"[{s}]({link_video(p)})" for s, p in vids)
    else:
        links = "—"
    return f"| {nombre} | {est} | {links} | {falta} |"


def docs(h):
    out = []
    if not PROD.is_dir():
        return out
    for d in sorted(PROD.iterdir()):
        if d.is_dir() and re.match(rf"{h}(?!\d)", d.name):
            grupos = {}
            for f in d.iterdir():
                if f.suffix.lower() in (".pdf", ".md") and f.is_file():
                    m = re.match(r"^(.*?)(?:-v(\d+))?$", f.stem)
                    k = (m.group(1), f.suffix.lower())
                    v = int(m.group(2) or 0)
                    if k not in grupos or v > grupos[k][0]:
                        grupos[k] = (v, f)
            for _, f in sorted(grupos.values(), key=lambda t: t[1].name):
                out.append(f"[{f.name}](<../PRODUCCIÓN/{d.name}/{f.name}>)")
    return out


def reporte(h, fila_reg):
    carpetas = carpetas_hook(h)
    ads_flow, cuerpo_flow = flow_headings(h)
    pzs = {}
    for c in carpetas:
        for d in c.iterdir():
            if d.is_dir() and re.fullmatch(r"ad\d+", d.name):
                pzs.setdefault(num(d), (c, d))
    filas = []
    defecto = "sin entregable"
    if not ads_flow and not cuerpo_flow and fila_reg:  # sin doc de Flow: razón = «estado real» del registro
        defecto = corto(fila_reg.strip().strip("|").split("|")[-1], 120)
    for n in sorted(pzs):
        c, d = pzs[n]
        vids = mejor_version(rf"{re.escape(c.name)}-ad{n}") or mejor_version(rf"[\w-]*{h}(?!\d)[\w-]*-ad{n}") or muestras(h, n)
        filas.append(fila(f"{h} ad{n}", d, vids, n in ads_flow, defecto))
    # cuerpo(s) desde el registro
    cuerpos = re.findall(r"FOUNDER-CUERPO-[A-Z0-9-]+", fila_reg or "")
    for cu in dict.fromkeys(cuerpos):
        pdir = DL / "FOUNDER" / cu / "ad1"
        vids = mejor_version(rf"{re.escape(cu)}-ad1", extra_variante=True)
        if not vids:
            sal = pdir / "_salidas"
            if sal.is_dir():
                vids = [(f.stem, f) for f in sorted(sal.glob("*.mp4"), key=lambda f: f.stat().st_mtime)[-1:]]
        filas.append(fila(cu.replace("FOUNDER-", "").title().replace("Cuerpo-", "Cuerpo "), pdir if pdir.exists() else None, vids, cuerpo_flow))
    titulo = re.sub(r"^FOUNDER-", "", carpetas[0].name) if carpetas else h
    o = [f"### {h} · {titulo}", "", "| pieza | estado | video | qué falta / por qué |", "|---|---|---|---|"] + filas
    d = docs(h)
    o += ["", "Documentos: " + (" · ".join(d) if d else "—"), ""]
    return "\n".join(o)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    orden, filas = registro()
    hs = [a.upper() for a in args] or orden
    for h in hs:
        print(reporte(h, filas.get(h)))


if __name__ == "__main__":
    main()
