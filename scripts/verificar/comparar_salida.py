#!/usr/bin/env python
"""comparar_salida.py A B — compara dos snapshots de una pieza (ONE-SHOT F0).

A y B pueden ser:
  - una carpeta de pieza viva  (<tanda>/<pieza>, con edit/final.mp4, edit/master.ass, edit/*.json)
  - un snapshot de congelar_base.py (final.mp4, master.ass, edit/*.json, _INFORME.json, _etapas.json, framemd5_*.txt, logs/)
  - una carpeta con *.log de gates (p. ej. _pg/_tmp/velo/adv/par_antesA_h50_cierre_logs)
Compara: (a) framemd5 de video y audio del final, (b) eventos de master.ass, (c) edit/*.json,
(d) veredicto por gate (_INFORME.json, _etapas.json, logs de gates, tabla de cierre).
Ruido ignorado: tiempos, rutas absolutas, timestamps, *tiempos.txt, *_vram.txt, *_ctl.tsv.
rc 0 = idéntico · 1 = difiere · 2 = error de uso/entrada.
Uso: comparar_salida.py A B [--json] [--solo video,ass,json,veredictos] [--detalle] [--max N]
"""
import argparse
import difflib
import json
import re
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

RUIDO_ARCHIVOS = ("tiempos.txt", "_vram.txt", "_ctl.tsv")
# claves cuyo valor es ruido (tiempos de corrida, fechas, rutas, conteos de llamadas)
RUIDO_CLAVES = {
    "fecha", "timestamp", "ts", "generado", "generated", "mtime", "elapsed", "tiempo", "tiempo_total",
    "duration_ms", "llamadas", "entregable", "ruta", "path", "created", "updated", "hora", "t_total",
    "tanda_dir", "dir", "out", "cwd",
}
# JSON de edit/ que NO se comparan como "relevantes" (se tratan aparte o son caché)
JSON_EXCLUIR = {"_etapas.json", "cabeza.json", "pieza.json", "oneshot_layout.json",
                 "oneshot_bordes.json", "pieza_bordes.json", "_oneshot.json"}      # los 3 últimos: artefactos NUEVOS de ONE-SHOT (F2/F3/F4), no salida del motor
RX_RUTA = re.compile(r"[A-Za-z]:[\\/][^\"'\s,;]*|/c/Users/[^\"'\s,;]*")
RX_TIEMPO = [
    (re.compile(r"\b\d+(\.\d+)? s\b"), "<t>s"),
    (re.compile(r"\[whisper\][^\n]*"), "[whisper]"),
    (re.compile(r"whisper [a-z]+ \w* ?\d+ s|caché"), "<src>"),
    (re.compile(r"esperé \d+ s"), "esperé"),
    (re.compile(r"\d{2}:\d{2}:\d{2}"), "<h>"),
    (re.compile(r"\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}(:\d{2})?"), "<ts>"),
]
RX_FILA_CIERRE = re.compile(r"^\s*(✓|✗|~~|!!)\s+(\S+(?:\([^)]*\))?)\s+(\w+)\s*(.*)$")
RX_ROJO = re.compile(r"\bROJO\b|✗|\bFALLA\b|\bFALL[OÓ]\b|NO SOPORTADO|Traceback")


def sin_ventana():
    if sys.platform == "win32":
        return {"creationflags": 0x08000000}
    return {}


def norm_texto(t):
    t = RX_RUTA.sub("<ruta>", t.replace("\r", ""))
    out = []
    for l in t.splitlines():
        if l.startswith("logs:") or "log completo" in l:
            continue
        for rx, sub in RX_TIEMPO:
            l = rx.sub(sub, l)
        out.append(l.rstrip())
    return out


# ---------- localizar partes de un "snapshot" ----------
def resolver(p):
    p = Path(p)
    d = {"raiz": p, "mp4": None, "ass": None, "jsons": {}, "informe": None, "etapas": None,
         "fm_v": None, "fm_a": None, "logs": None, "cierre_txt": []}
    if not p.is_dir():
        return d
    ed = p / "edit"
    for c in (p / "final.mp4", ed / "final.mp4"):
        if c.exists():
            d["mp4"] = c
            break
    for c in (p / "master.ass", ed / "master.ass"):
        if c.exists():
            d["ass"] = c
            break
    if ed.is_dir():
        for j in sorted(ed.glob("*.json")):
            if j.name not in JSON_EXCLUIR and not j.name.startswith("_etapas"):
                d["jsons"][j.name] = j
    if (p / "_INFORME.json").exists():
        d["informe"] = p / "_INFORME.json"
    for c in (p / "_etapas.json", ed / "_etapas.json"):
        if c.exists():
            d["etapas"] = c
            break
    if (p / "framemd5_video.txt").exists():
        d["fm_v"] = p / "framemd5_video.txt"
    if (p / "framemd5_audio.txt").exists():
        d["fm_a"] = p / "framemd5_audio.txt"
    # logs de gates: snapshot/logs/, pieza viva <tanda>/_logs/<pieza>_cierre/, o la carpeta misma
    for c in (p / "logs", p.parent / "_logs" / f"{p.name}_cierre"):
        if c.is_dir() and any(c.glob("*.log")):
            d["logs"] = c
            break
    if d["logs"] is None and any(p.glob("*.log")) and d["mp4"] is None and d["ass"] is None:
        d["logs"] = p
    for c in list(p.glob("cierre*.txt")) + list(p.glob("*_cierre.txt")) + list((p / "logs").glob("cierre*.txt")):
        d["cierre_txt"].append(c)
    return d


# ---------- framemd5 ----------
def framemd5(mp4, stream):
    """stream 'v' o 'a' -> (lista de (t_seg, md5), error)"""
    mapa = ["-map", "0:v:0", "-an"] if stream == "v" else ["-map", "0:a:0", "-vn"]
    cmd = ["ffmpeg", "-v", "error", "-nostdin", "-threads", "1", "-i", str(mp4)] + mapa + ["-f", "framemd5", "-"]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, **sin_ventana())
    except FileNotFoundError:
        return None, "ffmpeg no está en PATH"
    if r.returncode != 0:
        return None, (r.stderr or "ffmpeg falló")[:200]
    return parse_framemd5(r.stdout), None


def parse_framemd5(txt):
    tb = (1, 1)
    out = []
    for l in txt.splitlines():
        if l.startswith("#tb"):
            m = re.search(r"(\d+)/(\d+)", l)
            if m:
                tb = (int(m.group(1)), int(m.group(2)))
        elif l and not l.startswith("#"):
            f = [x.strip() for x in l.split(",")]
            if len(f) >= 6:
                out.append((round(int(f[2]) * tb[0] / tb[1], 4), f[5]))
    return out


def cargar_fm(d, stream):
    f = d["fm_v" if stream == "v" else "fm_a"]
    if f:
        return parse_framemd5(f.read_text(encoding="utf-8", errors="replace")), None
    if d["mp4"]:
        return framemd5(d["mp4"], stream)
    return None, "sin mp4 ni framemd5"


def rangos(ts, paso):
    """agrupa tiempos consecutivos en rangos [(ini, fin)]"""
    out = []
    for t in sorted(ts):
        if out and t - out[-1][1] <= paso * 1.5:
            out[-1][1] = t
        else:
            out.append([t, t])
    return out


def cmp_video(a, b, max_n):
    res = {}
    for st, nombre in (("v", "video"), ("a", "audio")):
        fa, ea = cargar_fm(a, st)
        fb, eb = cargar_fm(b, st)
        if fa is None or fb is None:
            res[nombre] = {"estado": "sin_datos", "error": ea or eb}
            continue
        da, db = dict(fa), dict(fb)
        solo_a = sorted(set(da) - set(db))
        solo_b = sorted(set(db) - set(da))
        dist = sorted(t for t in da if t in db and da[t] != db[t])
        paso = 1 / 30 if st == "v" else 0.021
        malos = sorted(set(dist) | set(solo_a) | set(solo_b))
        r = {"n_a": len(fa), "n_b": len(fb), "distintos": len(dist), "solo_en_a": len(solo_a),
             "solo_en_b": len(solo_b), "estado": "igual" if not malos else "difiere",
             "tramos_distintos_s": [[round(x, 3), round(y, 3)] for x, y in rangos(malos, paso)[:max_n]]}
        res[nombre] = r
    return res


# ---------- ASS ----------
def eventos_ass(path):
    ev, est = [], []
    if not path:
        return None
    for l in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        if l.startswith("Dialogue:"):
            ev.append(norm_texto(l)[0])
        elif l.startswith("Style:"):
            est.append(l.strip())
    return ev, est


def cmp_ass(a, b, max_n):
    ea, eb = eventos_ass(a["ass"]), eventos_ass(b["ass"])
    if ea is None or eb is None:
        return {"estado": "sin_datos"}
    r = {"eventos_a": len(ea[0]), "eventos_b": len(eb[0]), "estilos_distintos": ea[1] != eb[1]}
    dif = [x for x in difflib.unified_diff(ea[0], eb[0], "A", "B", n=0, lineterm="") if x[:1] in "+-" and x[:3] not in ("+++", "---")]
    r["lineas_distintas"] = len(dif)
    r["muestra"] = dif[:max_n]
    r["estado"] = "igual" if not dif and not r["estilos_distintos"] else "difiere"
    return r


# ---------- JSON ----------
def aplanar(o, pre=""):
    out = {}
    if isinstance(o, dict):
        for k, v in o.items():
            if str(k).lower() in RUIDO_CLAVES:
                continue
            out.update(aplanar(v, f"{pre}.{k}" if pre else str(k)))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            out.update(aplanar(v, f"{pre}[{i}]"))
        if not o:
            out[pre] = []
    else:
        if isinstance(o, float):
            o = round(o, 4)
        elif isinstance(o, str):
            o = RX_RUTA.sub("<ruta>", o)
        out[pre] = o
    return out


def cmp_json(a, b, max_n):
    res = {}
    for n in sorted(set(a["jsons"]) | set(b["jsons"])):
        if n not in a["jsons"] or n not in b["jsons"]:
            res[n] = {"estado": "falta_en_" + ("A" if n not in a["jsons"] else "B")}
            continue
        try:
            fa = aplanar(json.loads(a["jsons"][n].read_text(encoding="utf-8")))
            fb = aplanar(json.loads(b["jsons"][n].read_text(encoding="utf-8")))
        except Exception as e:  # json roto
            res[n] = {"estado": "error", "error": str(e)[:120]}
            continue
        ks = sorted(set(fa) | set(fb))
        dif = [k for k in ks if fa.get(k, "<falta>") != fb.get(k, "<falta>")]
        res[n] = {"estado": "igual" if not dif else "difiere", "campos_distintos": len(dif),
                  "muestra": [f"{k}: {str(fa.get(k, '<falta>'))[:40]} -> {str(fb.get(k, '<falta>'))[:40]}" for k in dif[:max_n]]}
    return res


# ---------- veredictos ----------
def veredicto_log(txt):
    if RX_ROJO.search(txt):
        return "rojo"
    if re.search(r"verde|\bOK\b", txt):
        return "verde"
    return "?"


def veredictos(d, detalle):
    v, det = {}, {}
    if d["informe"]:
        try:
            inf = json.loads(d["informe"].read_text(encoding="utf-8"))
            v["_INFORME.veredicto_cierre"] = str(inf.get("veredicto_cierre"))
            v["_INFORME.rojos_aceptados"] = str(sorted(map(str, inf.get("rojos_aceptados") or [])))
        except Exception:
            v["_INFORME"] = "ilegible"
    if d["etapas"]:
        try:
            for k, x in json.loads(d["etapas"].read_text(encoding="utf-8")).items():
                v[f"_etapas.{k}"] = str(x)
        except Exception:
            v["_etapas"] = "ilegible"
    if d["logs"]:
        for f in sorted(d["logs"].glob("*.log")):
            t = f.read_text(encoding="utf-8", errors="replace")
            v[f"gate.{f.stem}"] = veredicto_log(t)
            if detalle:
                det[f"gate.{f.stem}"] = norm_texto(t)
    for c in d["cierre_txt"]:
        for l in c.read_text(encoding="utf-8", errors="replace").splitlines():
            m = RX_FILA_CIERRE.match(l)
            if m:
                v[f"cierre.{m.group(2)}"] = m.group(3)
    return v, det


def cmp_veredictos(a, b, detalle, max_n):
    va, da = veredictos(a, detalle)
    vb, db = veredictos(b, detalle)
    if not va and not vb:
        return {"estado": "sin_datos"}
    dif = {k: [va.get(k, "<falta>"), vb.get(k, "<falta>")] for k in sorted(set(va) | set(vb))
           if va.get(k, "<falta>") != vb.get(k, "<falta>")}
    r = {"gates_a": len(va), "gates_b": len(vb), "distintos": dif,
         "rojos_a": sorted(k for k, x in va.items() if x == "rojo"),
         "rojos_b": sorted(k for k, x in vb.items() if x == "rojo"),
         "estado": "igual" if not dif else "difiere"}
    if detalle:
        td = {}
        for k in sorted(set(da) & set(db)):
            if da[k] != db[k]:
                td[k] = [x for x in difflib.unified_diff(da[k], db[k], n=0, lineterm="")
                         if x[:1] in "+-" and x[:3] not in ("+++", "---")][:max_n]
        r["texto_distinto"] = td
        if td:
            r["estado"] = "difiere"
    return r


# ---------- main ----------
def resumen(res):
    L = []
    for sec in ("video", "audio"):
        r = res.get("video", {}).get(sec)
        if r is None:
            continue
        if r["estado"] == "sin_datos":
            L.append(f"{sec}: sin datos ({r.get('error')})")
        elif r["estado"] == "igual":
            L.append(f"{sec}: IGUAL ({r['n_a']} cuadros/paquetes)")
        else:
            L.append(f"{sec}: DIFIERE — {r['distintos']} distintos, +{r['solo_en_a']}/-{r['solo_en_b']}; tramos s: {r['tramos_distintos_s']}")
    a = res.get("ass")
    if a:
        L.append("ass: " + ("sin datos" if a["estado"] == "sin_datos" else
                            f"{a['estado'].upper()} ({a['eventos_a']} vs {a['eventos_b']} eventos, {a['lineas_distintas']} líneas)"))
        for m in a.get("muestra", [])[:4]:
            L.append("   " + m[:140])
    for n, r in (res.get("json") or {}).items():
        L.append(f"json {n}: {r['estado'].upper()}" + (f" ({r['campos_distintos']} campos)" if "campos_distintos" in r else ""))
        for m in r.get("muestra", [])[:3]:
            L.append("   " + m)
    v = res.get("veredictos")
    if v:
        if v["estado"] == "sin_datos":
            L.append("veredictos: sin datos")
        else:
            L.append(f"veredictos: {v['estado'].upper()} ({v['gates_a']} vs {v['gates_b']} gates; rojos A={len(v['rojos_a'])} B={len(v['rojos_b'])})")
            for k, x in v["distintos"].items():
                L.append(f"   {k}: {x[0]} -> {x[1]}")
            for k, x in (v.get("texto_distinto") or {}).items():
                L.append(f"   texto {k}: {x[:2]}")
    return L


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("a")
    ap.add_argument("b")
    ap.add_argument("--json", action="store_true", help="imprime el resultado completo en JSON")
    ap.add_argument("--solo", default="video,ass,json,veredictos")
    ap.add_argument("--detalle", action="store_true", help="también diff de texto (normalizado) de los logs de gates")
    ap.add_argument("--max", type=int, default=12, help="máx. de ítems por lista")
    a = ap.parse_args()
    for p in (a.a, a.b):
        if not Path(p).is_dir():
            print(f"ERROR: no existe la carpeta {p}", file=sys.stderr)
            return 2
    sel = set(a.solo.split(","))
    A, B = resolver(a.a), resolver(a.b)
    res = {}
    if "video" in sel and (A["mp4"] or A["fm_v"]) and (B["mp4"] or B["fm_v"]):
        res["video"] = cmp_video(A, B, a.max)
    if "ass" in sel and (A["ass"] or B["ass"]):
        res["ass"] = cmp_ass(A, B, a.max)
    if "json" in sel and (A["jsons"] or B["jsons"]):
        res["json"] = cmp_json(A, B, a.max)
    if "veredictos" in sel:
        res["veredictos"] = cmp_veredictos(A, B, a.detalle, a.max)
    estados = []
    for k, v in res.items():
        if k == "video":
            estados += [x["estado"] for x in v.values()]
        elif k == "json":
            estados += [x["estado"] for x in v.values()]
        else:
            estados.append(v["estado"])
    if not estados:
        print("ERROR: nada comparable en A/B", file=sys.stderr)
        return 2
    difiere = any(e not in ("igual", "sin_datos") for e in estados)
    res["identico"] = not difiere
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        print(("DIFIERE" if difiere else "IDÉNTICO") + f" · {a.a} vs {a.b}")
        for l in resumen(res):
            print(l)
    return 1 if difiere else 0


if __name__ == "__main__":
    sys.exit(main())
