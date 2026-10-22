#!/usr/bin/env python
"""LINEA DE TIEMPO de una referencia: en que PALABRA / frase / parte del guion entra y sale cada cosa.

(Leandro 02-10: «¿se registra el MOMENTO de cada cosa que registras?»). Sin modelo, sin GPU, sin APIs:
solo cruza lo que ya esta en `<ref>.json` con el transcript (`words[]` text/start/end).

Uso
    python scripts/verificar/linea_de_tiempo.py Downloads/R68 [--ref jj1]
        -> lee  <R>/_referencias/_analisis/<ref>.json  +  <R>/_referencias/edit/transcripts/<ref>.json
        -> agrega la clave `eventos` al .json (el resto no se toca) y la seccion «## LINEA DE TIEMPO» al .md
    python scripts/verificar/linea_de_tiempo.py --json analisis/verdad-referencias/R68-jj1.json \
        --transcript Downloads/R68/_referencias/edit/transcripts/jj1.json --out analisis/verdad-referencias/_linea-de-tiempo
        -> modo prueba: no toca el origen, escribe <out>/<ref>.json y <out>/<ref>.md

API: construir(ref_json: dict, transcript_json: dict) -> list[evento]
Evento: orden, t, t_fin, tipo, que, donde, guion{palabra, dt, idx_palabra, frase, parte, en_silencio}, guion_fin{...}

ENGANCHE (lo hace el coordinador cuando el otro agente termine con analizar_referencias.py) — UNA linea,
despues de la fusion final, antes de escribir el .json/.md de cada referencia:
    import linea_de_tiempo; d["eventos"] = linea_de_tiempo.construir(d, transcript)
(o, sin tocar ese archivo, al final de la corrida:  subprocess.run([sys.executable, "scripts/verificar/linea_de_tiempo.py", carpeta]) ).
LEERLO en `scripts/guion/ficha_pieza.py`:
    ev = json.load(open(f"{T}/_referencias/_analisis/{ref}.json", encoding="utf8")).get("eventos", [])
    por_parte = [e for e in ev if (e["guion"] or {}).get("parte") == "hook"]   # hook | cuerpo | cta | None
    linea = f'{e["orden"]:02d} «{e["guion"]["palabra"]}» ({e["t"]:.2f} s) {e["tipo"]} — {e["que"]}'
"""
import argparse
import json
import re
import sys
from pathlib import Path

CTA_RE = re.compile(r"\b(link|enlace|abajo|descuento|oferta)\b", re.I)
FIN_ORACION = re.compile(r"[.?!…]+[\"')»]*$")
TRANS_TIPO = {"luz": "luz", "barra_luz": "barra", "barra": "barra", "disolvencia": "disolvencia",
              "whip": "whip", "zoom": "zoom"}
PRIORIDAD = {"salida": 0, "insert_sale": 0, "cartel_sale": 0, "forma_sale": 0, "musica_sale": 0,
             "transicion": 1, "apertura": 2, "plano_entra": 3, "endcard_entra": 3, "insert_entra": 3,
             "cartel_entra": 4, "forma_entra": 4, "subtitulo_cambia_altura": 5, "musica_entra": 5}


# ---------------------------------------------------------------- transcript
def _palabras(tr):
    out = []
    for w in (tr or {}).get("words", []):
        if w.get("type", "word") != "word":
            continue
        out.append({"text": w["text"].strip(), "start": float(w["start"]), "end": float(w["end"])})
    return out


def _oraciones(ws):
    """-> lista de (i0, i1) inclusive por oracion."""
    out, i0 = [], 0
    for i, w in enumerate(ws):
        if FIN_ORACION.search(w["text"]) or i == len(ws) - 1:
            out.append((i0, i))
            i0 = i + 1
    return out


def _partes(ws, ors, dur):
    """-> (hook_fin_s, cta_ini_s | None)."""
    if not ws:
        return None, None
    fin1 = ws[ors[0][1]]["end"]
    hook_fin = fin1 if fin1 <= 6.0 else 3.0
    cta_ini = None
    for (a, b) in ors:
        if ws[a]["start"] < 0.7 * max(dur, ws[-1]["end"]):
            continue
        if any(CTA_RE.search(w["text"]) for w in ws[a:b + 1]):
            cta_ini = ws[a]["start"]
            break
    return hook_fin, cta_ini


def _guion(ws, ors, t, hook_fin, cta_ini):
    if not ws:
        return None
    # palabra que suena en t; si no hay, la mas cercana
    idx, best = 0, 1e9
    for i, w in enumerate(ws):
        if w["start"] - 0.03 <= t <= w["end"] + 0.03:
            idx, best = i, 0.0
            break
        d = min(abs(t - w["start"]), abs(t - w["end"]))
        if d < best:
            idx, best = i, d
    w = ws[idx]
    if best == 0.0:
        dt = round(t - w["start"], 2)
    else:
        dt = round(t - (w["start"] if w["start"] > t else w["end"]), 2)
    fr = next(((a, b) for a, b in ors if a <= idx <= b), (idx, idx))
    frase = " ".join(x["text"] for x in ws[fr[0]:fr[1] + 1])
    parte = "cuerpo"
    if t < hook_fin:
        parte = "hook"
    elif cta_ini is not None and t >= cta_ini:
        parte = "cta"
    return {"palabra": re.sub(r"^[¿¡\W]+|[\W]+$", "", w["text"]) or w["text"], "dt": dt, "idx_palabra": idx,
            "frase": frase, "parte": parte, "en_silencio": best > 0.0 and abs(dt) > 0.15}


# ---------------------------------------------------------------- eventos
def _pct(caja):
    if not caja or len(caja) != 4:
        return None
    x0, y0, x1, y1 = caja
    return f"x{round(x0 * 100)}-{round(x1 * 100)} % y{round(y0 * 100)}-{round(y1 * 100)} %"


def _crudos(d):
    ev = []
    pl = d.get("planos") or []
    for i, p in enumerate(pl):
        comp, quien = p.get("composicion"), p.get("quien")
        sig = pl[i + 1] if i + 1 < len(pl) else None
        desc = p.get("desc") or ""
        ap, sa = p.get("apertura"), p.get("salida")
        if quien == "placa":
            ev.append(dict(t=p["t0"], tipo="endcard_entra", que=f"placa/endcard — {desc}", donde=None, t_fin=p["t1"]))
        elif comp == "insert":
            ev.append(dict(t=p["t0"], tipo="insert_entra", que=desc, donde=_pct(p.get("caja")), t_fin=p["t1"],
                           _mod=ap.get("tipo") if isinstance(ap, dict) else None))
            if not sig or sig.get("composicion") != "insert":
                ev.append(dict(t=p["t1"], tipo="insert_sale", que=desc, donde=_pct(p.get("caja")),
                               _mod=sa.get("tipo") if isinstance(sa, dict) else "seco"))
        else:
            q = {"aroll": "A-ROLL", "broll": "B-ROLL"}.get(quien, str(quien))
            donde = f"costura {round(p['costura'] * 100)} %" if p.get("costura") else None
            ev.append(dict(t=p["t0"], tipo="plano_entra", que=f"{q} {comp or ''} — {desc}".replace("  ", " "),
                           donde=donde, t_fin=p["t1"]))
        if isinstance(ap, dict) and comp != "insert":
            ev.append(dict(t=ap.get("t", p["t0"]), tipo="apertura", que=f"apertura {ap.get('tipo')}", donde=None,
                           _mod=ap.get("tipo")))
        if isinstance(sa, dict):
            ev.append(dict(t=sa.get("t", p["t1"]), tipo="salida", que=f"salida {sa.get('tipo')}", donde=None,
                           _mod=sa.get("tipo")))
        for ti in p.get("texto_insert") or []:  # rotulos propios del insert (verdad)
            ev.append(dict(t=ti["t0"], tipo="cartel_entra", que=f"«{ti['texto']}»", donde=None, t_fin=ti["t1"]))
            ev.append(dict(t=ti["t1"], tipo="cartel_sale", que=f"«{ti['texto']}»", donde=None))
    for o in d.get("overlays") or []:
        forma = o.get("tipo") in ("flecha", "circulo", "forma", "subrayado", "marco") and not o.get("texto")
        k = "forma" if forma else "cartel"
        que = f"{o.get('tipo')}" + (f" «{o['texto']}»" if o.get("texto") else "")
        ev.append(dict(t=o["t0"], tipo=f"{k}_entra", que=que, donde=_pct(o.get("caja")), t_fin=o["t1"]))
        ev.append(dict(t=o["t1"], tipo=f"{k}_sale", que=que, donde=_pct(o.get("caja"))))
    vistos_ap = {round(e["t"], 1) for e in ev if e["tipo"] == "apertura"}
    for tr in d.get("transiciones") or []:
        tp = tr.get("tipo")
        if tp == "apertura":
            if round(tr["t"], 1) in vistos_ap:
                continue
            ev.append(dict(t=tr["t"], tipo="apertura", que="apertura", donde=None, _mod=None))
        else:
            ev.append(dict(t=tr["t"], tipo="transicion", que=f"{TRANS_TIPO.get(tp, tp)}"
                           + (f" ({tr['dur']} s)" if tr.get("dur") else ""), donde=None))
    st = d.get("subtitulo") or {}
    prev = None
    for tr in sorted(st.get("tramos") or [], key=lambda x: (x["t0"], x["t1"] - x["t0"])):
        if prev is not None and abs(tr["y"] - prev) > 0.03 and tr["t1"] - tr["t0"] > 0.3:
            ev.append(dict(t=tr["t0"], tipo="subtitulo_cambia_altura",
                           que=f"subtitulo y {round(prev * 100)} % -> {round(tr['y'] * 100)} %", donde=f"y{round(tr['y'] * 100)} %"))
        if tr["t1"] - tr["t0"] > 0.3:
            prev = tr["y"]
    if d.get("musica"):
        mu = d.get("_musica") or {}
        ev.append(dict(t=float(mu.get("entra_s", 0.0)), tipo="musica_entra",
                       que="musica (entrada no medida: se asume desde el inicio)" if "entra_s" not in mu else "musica", donde=None))
        if not mu.get("parcial") and d.get("dur_s"):
            ev.append(dict(t=float(mu.get("sale_s", d["dur_s"])), tipo="musica_sale", que="musica", donde=None))
    return ev


def construir(ref_json, transcript_json):
    ws = _palabras(transcript_json)
    dur = float(ref_json.get("dur_s") or 0)
    ors = _oraciones(ws) if ws else []
    hook_fin, cta_ini = _partes(ws, ors, dur) if ws else (None, None)
    ev = _crudos(ref_json)
    ev.sort(key=lambda e: (round(e["t"], 3), PRIORIDAD.get(e["tipo"], 9)))
    out = []
    for n, e in enumerate(ev, 1):
        mod = e.pop("_mod", None)
        if mod and e["tipo"] in ("insert_entra", "insert_sale"):
            e["que"] += f" [{'apertura' if e['tipo'] == 'insert_entra' else 'salida'} {mod}]"
        e["t"] = round(e["t"], 2)
        e["orden"] = n
        e["guion"] = _guion(ws, ors, e["t"], hook_fin, cta_ini) if ws else None
        if e.get("t_fin") is not None:
            e["t_fin"] = round(e["t_fin"], 2)
            e["guion_fin"] = _guion(ws, ors, e["t_fin"], hook_fin, cta_ini) if ws else None
        out.append(e)
    return out


# ---------------------------------------------------------------- .md
def _s(x):
    return f"{x:.2f}".replace(".", ",")


ROT = {"insert_entra": "INSERT entra", "insert_sale": "INSERT sale", "cartel_entra": "CARTEL entra",
       "cartel_sale": "CARTEL sale", "forma_entra": "FORMA entra", "forma_sale": "FORMA sale",
       "transicion": "TRANSICION", "apertura": "APERTURA", "salida": "SALIDA", "plano_entra": "PLANO entra",
       "subtitulo_cambia_altura": "SUBTITULO", "musica_entra": "MUSICA entra", "musica_sale": "MUSICA sale",
       "endcard_entra": "ENDCARD entra"}


def linea_md(e):
    g = e.get("guion")
    pal = f"«{g['palabra']}»" + (f" ({'~' if g['en_silencio'] else ''}{_s(e['t'])} s" +
                                 (f", en silencio a {_s(abs(g['dt']))} s de la palabra" if g["en_silencio"] else "") + ")") if g else f"(sin transcript, {_s(e['t'])} s)"
    parte = (g or {}).get("parte") or "?"
    s = f"{e['orden']:02d} · {pal} · {parte} · {ROT.get(e['tipo'], e['tipo'])} — {e['que']}"
    if e.get("donde"):
        s += f" · {e['donde']}"
    if e.get("t_fin") is not None and e.get("guion_fin"):
        s += f" · sale en «{e['guion_fin']['palabra']}» ({_s(e['t_fin'])} s)"
    return s


def seccion_md(eventos):
    ls = ["## LINEA DE TIEMPO", "",
          "_Orden por tiempo; «palabra» = la que suena al entrar; `~` y «en silencio» = entra donde no se habla._", ""]
    ls += [linea_md(e) for e in eventos]
    return "\n".join(ls) + "\n"


def _poner_seccion(md, sec):
    m = re.search(r"\n?## LINEA DE TIEMPO.*?(?=\n## |\Z)", md, re.S)
    if m:
        return md[:m.start()].rstrip("\n") + "\n\n" + sec + md[m.end():]
    return md.rstrip("\n") + "\n\n" + sec


def _cargar(p):
    return json.loads(Path(p).read_text(encoding="utf8")) if p and Path(p).exists() else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta", nargs="?")
    ap.add_argument("--ref")
    ap.add_argument("--json")
    ap.add_argument("--transcript")
    ap.add_argument("--out")
    a = ap.parse_args()
    if a.json:
        d = _cargar(a.json)
        ev = construir(d, _cargar(a.transcript))
        out = Path(a.out or ".")
        out.mkdir(parents=True, exist_ok=True)
        nom = Path(a.json).stem
        (out / f"{nom}.json").write_text(json.dumps({"ref": d.get("ref"), "eventos": ev}, ensure_ascii=False, indent=1), encoding="utf8")
        (out / f"{nom}.md").write_text(f"# {nom}\n\n" + seccion_md(ev), encoding="utf8")
        print(nom, len(ev), "eventos")
        return
    base = Path(a.carpeta) / "_referencias"
    refs = [a.ref] if a.ref else sorted(p.stem for p in (base / "_analisis").glob("*.json") if not p.stem.startswith("_"))
    for r in refs:
        pj = base / "_analisis" / f"{r}.json"
        d = _cargar(pj)
        if not d:
            print(r, "sin analisis"); continue
        ev = construir(d, _cargar(base / "edit" / "transcripts" / f"{r}.json"))
        d["eventos"] = ev
        pj.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf8")
        pm = pj.with_suffix(".md")
        md = pm.read_text(encoding="utf8") if pm.exists() else f"# {r}\n"
        pm.write_text(_poner_seccion(md, seccion_md(ev)), encoding="utf8")
        print(r, len(ev), "eventos")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    main()
