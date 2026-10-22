# -*- coding: utf-8 -*-
"""auditoria_broll.py — arma el SET DE AUDITORÍA de los b-roll de una o más tandas FOUNDER (Leandro marca en una página
web si cada b-roll PEGA con lo que dice la voz).

    PYTHONUTF8=1 python scripts/verificar/auditoria_broll.py FOUNDER/FOUNDER-R4-MADRE FOUNDER/FOUNDER-R4-SUSC \
        --out analisis/auditoria-broll/R4          (rutas relativas a Downloads; --out relativo al proyecto)

Salida: `<out>.json` (una fila por elección: id, proyecto, pieza, t0, t1, modo, clip, frase_tapada, oracion, sistema{…},
frame, corregido_0710, estado) + `<out>_frames/*.jpg` (360 px, cuadro del ENTREGABLE en el medio del tramo).
Se puede RE-CORRER: toma la descripción vigente de `_INDICE_GEMINI.json` (si no hay → «SIN DESCRIPCIÓN»).
Lectura de tramos: `hoja_broll.usos` (compose.json + split.json + _broll_extra.json). Las elecciones ya REEMPLAZADAS el
07-10 (el clip viejo sólo vive en `_CORRECCIONES-07-10.md` / `_BROLL-USADOS.md`) entran como filas `estado: reemplazado`.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoja_broll import usos  # noqa: E402

DL = Path(__file__).resolve().parents[3]
PROY = Path(__file__).resolve().parents[2]
BANCO = DL / "BANCO CLIPS MENTRA LABS"
FINAL = DL / "FINAL CLAUDE"


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def cargar(n):
    p = BANCO / n
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def clave(c, claves, stems):
    """ruta absoluta/relativa → clave del banco ('/' y con .mp4); None si no está."""
    c = c.strip().replace("\\", "/")
    b = str(BANCO).replace("\\", "/") + "/"
    if c.startswith(b):
        c = c[len(b):]
    for cand in (c, c + ".mp4"):
        if cand in claves:
            return cand
    s = re.sub(r"\.mp4$", "", c)
    if s in stems:
        return stems[s]
    base = s.split("/")[-1]
    hit = [k for k in claves if k.endswith("/" + base + ".mp4")]
    return hit[0] if len(hit) == 1 else None


def sistema(k, G, L):
    g, l = G.get(k) or {}, L.get(k) or {}
    desc = (g.get("descripcion") or "").strip()
    fp = (l.get("pose") or {}).get("frac_con_persona")
    fc = (l.get("cara") or {}).get("frac_con_cara")
    if g.get("personas") is not None or g.get("cantidad_personas") is not None:
        hay = bool(g.get("personas")) or bool(g.get("cantidad_personas"))
    elif fp is not None or fc is not None:
        hay = bool((fp or 0) > 0.1 or (fc or 0) > 0.1)
    else:
        hay = None
    return {"descripcion": desc or "SIN DESCRIPCIÓN", "sirve_para": g.get("sirve_para"),
            "estilo": g.get("estilo"), "real_o_3d": g.get("real_o_3d"), "hay_persona": hay,
            "frac_persona": fp, "frac_cara": fc, "texto_visible": g.get("texto_visible"),
            "es_endcard": g.get("es_endcard"), "modelo": g.get("_modelo")}


def frase(W, t0, t1):
    idx = [i for i, w in enumerate(W) if w["s"] < t1 - 0.05 and w["e"] > t0 + 0.05]
    if not idx:
        return "", ""
    fr = " ".join(W[i]["text"] for i in idx)
    fin = lambda i: W[i]["text"].rstrip()[-1:] in ".?!" or (i + 1 < len(W) and W[i + 1]["s"] - W[i]["e"] > 0.45)
    a, b = idx[0], idx[-1]
    while a > 0 and not fin(a - 1) and idx[0] - a < 25:
        a -= 1
    while b < len(W) - 1 and not fin(b) and b - idx[-1] < 25:
        b += 1
    return fr, " ".join(W[i]["text"] for i in range(a, b + 1))


def frame(video, t, dest):
    if not video.exists():
        return False
    dest.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1",
                    "-vf", "scale=360:-2", "-q:v", "3", str(dest)], capture_output=True)
    return dest.exists()


def reemplazos(proy):
    """filas REEMPLAZADO 07-10 de _BROLL-USADOS.md → [{pieza,t0,t1,viejo,nota}]; `viejo` es la clave cruda."""
    out = []
    f = proy / "_BROLL-USADOS.md"
    if not f.exists():
        return out
    for ln in f.read_text(encoding="utf-8").splitlines():
        if "REEMPLAZADO 07-10" not in ln:
            continue
        c = [x.strip() for x in ln.strip().strip("|").split("|")]
        if len(c) < 5:
            continue
        m = re.match(r"([\d.]+)-([\d.]+)", c[1])
        if not m:
            continue
        clip, nota = c[2], c[4]
        nuevo = None
        mm = re.search(r"~~(.+?)~~", clip)
        # «antes <ruta>» con o sin «.mp4» (07-10: «antes alivio/ugc/she_glances_at_him_w_1783639420261;» sin extensión
        # caía al 3.er caso y la tarjeta «clip viejo» mostraba el clip NUEVO)
        ma = re.search(r"antes ([^\s;,)]+?)(?:\.mp4)?(?=[\s;,)]|$)", clip + " " + nota)
        if mm:  # ~~viejo~~ REEMPLAZADO … [→ nuevo]
            viejo = mm.group(1)
            mn = re.search(r"→\s*(\S+\.mp4)", clip)
            nuevo = mn.group(1) if mn else None
        elif ma:  # la columna del clip ya es el NUEVO; el viejo está en «antes …»
            viejo, nuevo = ma.group(1), clip
            if not viejo.lower().endswith(".mp4"):
                viejo += ".mp4"
        else:  # REEMPLAZADO en la nota: la columna del clip es el VIEJO
            viejo = clip
        out.append({"pieza": c[0], "t0": float(m.group(1)), "t1": float(m.group(2)), "viejo": viejo, "nuevo": nuevo,
                    "nota": nota, "frase_md": c[1]})
    return out


def main():
    a = sys.argv[1:]
    if "--out" not in a:
        sys.exit(__doc__)
    out = (PROY / a[a.index("--out") + 1]).resolve()
    proys = [_dlx(x, True) for x in a if x != "--out" and x != a[a.index("--out") + 1]]
    G, L = cargar("_INDICE_GEMINI.json"), cargar("_INDICE_LOCAL.json")
    claves = set(G) | set(L)
    stems = {re.sub(r"\.mp4$", "", k): k for k in claves}
    fdir = Path(str(out) + "_frames")
    filas, imprev = [], []
    for proy in proys:
        reps = reemplazos(proy)
        for adp in sorted(proy.glob("ad*")):
            ad, e = adp.name, adp / "edit"
            if not (e / "timeline.json").exists():
                imprev.append(f"{proy.name}/{ad}: sin timeline.json")
                continue
            W = json.loads((e / "timeline.json").read_text(encoding="utf-8")).get("words", [])
            video = FINAL / f"{proy.name}-{ad}.mp4"
            if not video.exists():
                video = e / "final.mp4"
                imprev.append(f"{proy.name}/{ad}: sin entregable en FINAL CLAUDE (uso {video.name})")
            pr = [r for r in reps if r["pieza"] == ad]
            for t0, t1, modo, src in usos(e):
                partes = [s.strip() for s in re.split(r"\s\+\s", src)]
                ks = [clave(p, claves, stems) for p in partes]
                k0 = ks[0]
                fr, orac = frase(W, t0, t1)
                fid = f"{proy.name.replace('FOUNDER-', '')}-{ad}-{t0:.2f}"
                fila = {"id": fid, "proyecto": proy.name, "pieza": ad, "t0": t0, "t1": t1, "modo": modo,
                        "clip": k0 or partes[0], "clip_en_banco": k0 is not None, "frase_tapada": fr, "oracion": orac,
                        "sistema": sistema(k0, G, L) if k0 else {"descripcion": "SIN DESCRIPCIÓN", "hay_persona": None},
                        "estado": "vigente"}
                if len(partes) > 1:
                    fila["clips"] = [k or p for k, p in zip(ks, partes)]
                    fila["sistema_otros"] = [sistema(k, G, L) if k else None for k in ks[1:]]
                if frame(video, (t0 + t1) / 2, fdir / f"{fid}.jpg"):
                    fila["frame"] = str(fdir / f"{fid}.jpg")
                for r in pr:
                    if r["t0"] < t1 + 0.2 and r["t1"] > t0 - 0.2:
                        fila["corregido_0710"] = {"malo": r["viejo"], "reemplazo": fila["clip"], "nota": r["nota"]}
                filas.append(fila)
            for r in pr:
                kv = clave(r["viejo"], claves, stems) if r["viejo"] else None
                fr, orac = frase(W, r["t0"], r["t1"])
                filas.append({"id": f"{proy.name.replace('FOUNDER-', '')}-{ad}-{r['t0']:.2f}-viejo", "proyecto": proy.name,
                              "pieza": ad, "t0": r["t0"], "t1": r["t1"], "modo": None, "clip": kv or r["viejo"],
                              "clip_en_banco": kv is not None, "frase_tapada": fr or r["frase_md"], "oracion": orac,
                              "sistema": sistema(kv, G, L) if kv else {"descripcion": "SIN DESCRIPCIÓN", "hay_persona": None},
                              "estado": "reemplazado", "frame": None,
                              "corregido_0710": {"malo": r["viejo"], "reemplazo": r["nuevo"], "nota": r["nota"]}})
    for f in filas:  # viejo sin «nuevo» explícito → el clip vigente que cubre ese tramo
        c = f.get("corregido_0710")
        if f["estado"] == "reemplazado" and c and not c["reemplazo"]:
            v = [g["clip"] for g in filas if g["estado"] == "vigente" and g["proyecto"] == f["proyecto"]
                 and g["pieza"] == f["pieza"] and g["t0"] < f["t1"] + 0.3 and g["t1"] > f["t0"] - 0.3]
            c["reemplazo"] = v[0] if len(v) == 1 else (v or None)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.with_suffix(".json").write_text(json.dumps({"filas": filas, "avisos": imprev}, ensure_ascii=False, indent=1),
                                        encoding="utf-8")
    por = {}
    for f in filas:
        por.setdefault(f"{f['proyecto']}/{f['pieza']}", [0, 0, 0])
        p = por[f"{f['proyecto']}/{f['pieza']}"]
        p[0] += 1
        p[1] += f["sistema"]["descripcion"] == "SIN DESCRIPCIÓN"
        p[2] += f["estado"] == "reemplazado"
    print(f"{len(filas)} filas → {out.with_suffix('.json')}")
    print(" · ".join(f"{k}: {v[0]}" for k, v in por.items()))
    print(f"SIN DESCRIPCIÓN: {sum(v[1] for v in por.values())} · reemplazadas: {sum(v[2] for v in por.values())} · "
          f"frames: {sum(1 for f in filas if f.get('frame'))}")
    for i in imprev:
        print("aviso:", i)


if __name__ == "__main__":
    main()
