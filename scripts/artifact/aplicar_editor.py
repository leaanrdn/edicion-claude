# -*- coding: utf-8 -*-
"""aplicar_editor.py — trae los RETOQUES que Leandro hizo en el editor (Artifact) a los archivos del motor y re-renderiza
por la ruta más corta. Plan: `~/.claude/plans/no-se-si-un-goofy-goblet.md` § 3.

    python scripts/artifact/aplicar_editor.py <T> <pieza> <cambios.json> [--seco] [--sin-render] [--sin-entregar]

Flujo en la sesión: Leandro dice «aplicá R74 ad2» → Claude `ArtifactData get cambios/ad2` → guarda el cuerpo en
`Downloads/<T>/_editor/cambios_<pieza>.json` → corre esto → `estado_reno.py <T>`. Claude no mira nada más.

Compara por `id` contra lo exportado (`_editor/<pieza>.json`) y traduce SÓLO lo que cambió:
  b-roll  → `edit/split.json` `planos[]` (piezas con split) o `job.inserts`/`job.broll` (b-roll horneado en el build)
  texto   → `job.presets` ({preset, desde/hasta = 3 palabras de borde, textos, acento}); los no tocados quedan verbatim
  color   → `job.colores` [{s, color}] (s = inicio de la palabra en timeline.json; `subs.py` engancha por tiempo)
  cartel  → `_edicion.json` → cartel / `--desde`/`--hasta` de cartel_opts / `cartel_auto: false`
  zoom    → `edit/zooms.json`
  encuadre→ `edit/encuadres.json` [{t0,t1,escala,x,y}] (V7: tamaño/posición del a-roll; lo aplica `zoom_tramos.py` ANTES del zoom, sólo a-roll)
  tramos  → `_editor/ajustes_tramos.json` (+ `scripts/comun/tramos_sentido_correcciones.jsonl` con el texto alrededor)
Ruta (la más corta que cubre todo):
  b-roll        → `editar.py <T> <p> --desde build` (build + split_aroll + subs + cartel + fx + cierre); con zooms:
                  `--hasta qa_build` → `zoom_tramos.py --aplicar` (desde el av_nosubs nuevo) → `--desde subs`
  zoom          → `zoom_tramos.py --aplicar` → `editar.py --desde subs`
  texto/color/cartel → `editar.py --desde subs`
  sólo tramos   → nada que renderizar
Después: `entregar.py <T> <p> muestra --sufijo retoques`. Gate en rojo → no entrega y dice cuál (lo informa editar.py).
`--seco` = muestra el diff y los comandos, sin escribir nada. Respaldo de todo archivo que pisa: `edit/_backup-editor/<stamp>/`.
"""
import argparse
import difflib
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
for sub in ("", "comun", "cerebro", "verificar", "artifact"):
    sys.path.insert(0, str(EDIC / "scripts" / sub) if sub else str(EDIC / "scripts"))
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402
import linea_tiempo as LT  # noqa: E402
import tramos_sentido as TS  # noqa: E402
from exportar_editor import _fuente, _j, estilos_sub  # noqa: E402
import apertura_editor as AP  # noqa: E402  (V8b)
import entradas_editor as EN  # noqa: E402  (V9c: luz / whip al arrancar un b-roll)
import audio_editor as AE  # noqa: E402  (V19c: sonidos sueltos + cambiar música)

BANCO = Path(r"C:/Users/user/Downloads/BANCO CLIPS MENTRA LABS")
CAJA_INSERT = [0.16, 0.51, 0.84, 0.82]      # la del INSERT-IMAGEN de jj1 (split_aroll.py)
PY = r"C:/Program Files/Python312/python.exe"


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def r30(t):
    return round(round(float(t) * 30) / 30, 3)


def _pal_norm(x):
    """(V6) estilo por palabra comparable: [(w normalizada | n.º, color, escala, font)] sin entradas vacías, ordenado."""
    out = []
    for e in (x.get("pal") or []):
        if not (e.get("color") or e.get("font") or (e.get("escala") not in (None, 1, 1.0))):
            continue
        out.append((TS.norm(e.get("w") or "") if not x.get("cartel") else e.get("k"), str(e.get("color") or ""),
                    float(e.get("escala") or 1), str(e.get("font") or "")))
    return sorted(out, key=str)


ENT_TEXTO = ("corte", "fundido", "sube", "baja", "pop", "revela", "derecha", "izquierda")  # V9c (+V11a lados, +V21 «baja»): entradas de un texto preset (`presets_texto.ENTRADAS`)
ENT_CARTEL = ("corte", "fundido", "sube", "baja", "derecha", "izquierda")                # V9c (+V11a, +V21): entradas de un cartel (overlay: `texto_pantalla --entrada`)
ENT_SUB = ("corte", "fundido", "sube", "baja", "pop", "derecha", "izquierda")            # V9c (+V11a, +V21): entradas de una frase del subtítulo (`subs.py` sub_entrada)
SAL_TEXTO = ("corte", "fundido", "baja", "sube", "derecha", "izquierda")                 # V10a (+V11a, +V21 «sube»): salidas de un texto preset (`presets_texto` `_SAL`)
SAL_CARTEL = ("corte", "fundido", "baja", "sube", "derecha", "izquierda")                # V10a (+V11a, +V21): salidas de un cartel (`texto_pantalla --salida`)
SAL_SUB = ("corte", "fundido", "baja", "sube", "derecha", "izquierda")                   # V10a (+V11a, +V21): salidas de una frase del subtítulo (`subs.py` sub_salida)
SAL_BROLL = ("corte", "luz")                                     # V10a: salida de un b-roll (luz al volver al a-roll; el whip no se ofrece)
ENT_MS = (30, 1500)


def ent_norm(e):
    """V9c: entrada {tipo, ms} → (tipo, ms) comparable, o None si no pide nada (= la de siempre)."""
    if not isinstance(e, dict) or not e.get("tipo") or e.get("tipo") in ("original", "como_esta"):
        return None
    return (str(e["tipo"]), int(round(float(e.get("ms") or 0))))


def _rg_norm(l):
    """(V21) renglones extra de un texto → tuplas comparables ([] y ausente son lo mismo)."""
    return [(r.get("lado"), str(r.get("texto") or "").strip(), int(r.get("n") or 1)) for r in (l or []) if isinstance(r, dict)]


def mismo(a, b, campos):
    # dx/dy ausente = 0 · escala ausente = 1 · caja ausente = None (V5) · pal = estilo por palabra (V6)
    v = lambda x, k: (x.get(k) or 0) if k in ("dx", "dy") else (x.get(k) or 1) if k == "escala" else _pal_norm(x) if k == "pal" else (100 if x.get(k) is None else x.get(k)) if k == "sombra" else (x.get(k) is not False) if k == "oculta_sub" else ent_norm(x.get(k)) if k in ("entrada", "salida") else _rg_norm(x.get(k)) if k == "renglones" else x.get(k)  # noqa: E731  (V21: renglones ausente = [] · V8a: sombra ausente = 100 · V9a: oculta_sub ausente = True · V9c: entrada ausente = None)
    return all(v(a, k) == v(b, k) for k in campos)


def diff_lista(orig, nuevo, campos):
    """→ (quedan, cambian, nuevos, quitados) por id."""
    o = {x["id"]: x for x in orig}
    n = {x["id"]: x for x in nuevo}
    quedan = [n[i] for i in n if i in o and mismo(o[i], n[i], campos)]
    cambian = [n[i] for i in n if i in o and not mismo(o[i], n[i], campos)]
    nuevos = [n[i] for i in n if i not in o]
    quitados = [o[i] for i in o if i not in n]
    return quedan, cambian, nuevos, quitados


def _ventana(clave):
    idx = _j(BANCO / "_INDICE_GEMINI.json", {}) or {}
    mv = (idx.get(clave) or {}).get("mejor_ventana_2s") or {}
    try:
        from banco_medios import segundos
        return round(segundos(mv.get("desde"), 0.0), 2)
    except Exception:  # noqa: BLE001
        return 0.0


# ---------- b-roll ----------
ENT_BROLL = ("corte", "luz", "whip", "asienta")      # V9c: entradas de un b-roll (luz/whip → fx/av_nosubs; asienta → sólo INSERT)


def ent_insert_cambia(ob, b):
    """(V9c) ¿cambió cómo ENTRA un INSERT (corte ↔ asienta, o los ms)? Sólo cuenta si la página mandó `entrada` y el modo es insert."""
    if b.get("modo") != "insert" or "entrada" not in b:
        return False
    a, n = ent_norm(ob.get("entrada")) if ob else None, ent_norm(b.get("entrada"))
    a = a if a and a[0] in ("corte", "asienta") else None
    n = n if n and n[0] in ("corte", "asienta") else None
    return a != n


def broll_split(e, D, C, o, avisos):
    S = _j(e / "split.json", {}) or {}
    planos = S.get("planos") or []
    es_broll = lambda x: x.get("modo") in ("full", "split", "insert") and "_titular_bajo" not in str(x.get("clip", ""))  # noqa: E731
    fijos = [x for x in planos if not es_broll(x)]
    viejos = [x for x in planos if es_broll(x)]

    def plano_orig(b):
        cand = [x for x in viejos if Path(str(x.get("clip", ""))).name.lower() == b["clip"].lower()]
        if not cand:
            return None
        return min(cand, key=lambda x: abs(float(x["t0"]) - (b["t0"] - o)))
    origs = {x["id"]: x for x in D["broll"]}
    out = []
    for b in sorted(C["broll"], key=lambda x: x["t0"]):
        ob = origs.get(b["id"])
        po = plano_orig(ob) if ob else None
        if ob and po and mismo(ob, b, ("t0", "t1", "modo", "clip", "caja")) and not ent_insert_cambia(ob, b):
            out.append(po)
            continue
        if b.get("_clip_abs"):                               # (V19b) venía horneado en el build (job.inserts): mismo clip, desde su inicio
            clip, ini = b["_clip_abs"], 0
        elif po and b.get("banco") and Path(str(po.get("clip", ""))).name.lower() == Path(b["banco"]).name.lower():
            clip, ini = po.get("clip"), po.get("in", 0)      # (V19b) mismo clip del banco, sólo cambió el modo: conserva su `in`
        elif b.get("banco"):
            clip, ini = (BANCO / b["banco"]).as_posix(), _ventana(b["banco"])
        elif po:
            clip, ini = po.get("clip"), po.get("in", 0)
        else:
            avisos.append(f"!! b-roll {b['id']} sin clip (ni del banco ni original): se saltea")
            continue
        if ob and po and abs(ob["t0"] - b["t0"]) < 0.005 and abs(ob["t1"] - b["t1"]) < 0.005:
            t0_, t1_ = po["t0"], po["t1"]             # sólo cambió el clip o el modo: los tiempos del plano, tal cual
        else:
            t0_, t1_ = r30(b["t0"] - o), r30(b["t1"] - o)
        p = {"t0": t0_, "t1": t1_, "modo": b["modo"], "clip": clip, "in": ini, "_por": "editor de retoques"}
        if po and po.get("modo") == b["modo"]:
            for k in ("bn", "delta", "push", "caja", "foco_y", "zoom_aroll", "zoom_ancla", "mv", "apertura"):
                if k in po:
                    p[k] = po[k]
        # 07-11 (réplicas «como la ref»): espejo / mosaico / reuso_ref son del CLIP → se heredan sólo si el clip sigue siendo el
        # mismo (del plano original o, en ad3-tipo, del `broll_fx` del job); el mosaico sólo en modo full (split_aroll)
        fxp = (dict(b["_fx_plano"]) if b.get("_clip_abs") and b.get("_fx_plano") else
               {k: po[k] for k in ("espejo", "mosaico", "mosaico_in", "reuso_ref") if k in po}
               if po and Path(str(po.get("clip", ""))).name.lower() == Path(str(clip)).name.lower() else {})
        if fxp.get("mosaico") and b["modo"] != "full":
            fxp.pop("mosaico"); fxp.pop("mosaico_in", None)
            avisos.append(f"b-roll {b['id']}: pasó a {b['modo']} → pierde el MOSAICO de la ref (va sólo a pantalla completa)")
        if isinstance(fxp.get("espejo"), list) and not fxp.get("mosaico"):
            fxp["espejo"] = bool(fxp["espejo"][0])   # sin mosaico queda el clip del 1.er cuadrante con SU espejo
        p.update(fxp)
        if b["modo"] == "insert" and b.get("caja"):      # (V5) caja movida/escalada en el monitor: [x0,y0,x1,y1] 0-1 (split_aroll)
            p["caja"] = [round(float(v), 4) for v in b["caja"]]
            p.setdefault("foco_y", 0.5)
        en_i = ent_norm(b.get("entrada")) if b["modo"] == "insert" else None   # (V9c) cómo entra el insert (split_aroll `apertura` s)
        if en_i and en_i[0] == "corte":
            p["apertura"] = 0
        elif en_i and en_i[0] == "asienta":
            p["apertura"] = round(max(0.05, min(1.0, (en_i[1] or 200) / 1000.0)), 3)
        if b["modo"] == "insert" and "caja" not in p:
            p.update({"caja": CAJA_INSERT, "foco_y": 0.5})
            avisos.append(f"insert {b['id']} con la caja por defecto {CAJA_INSERT} (la de jj1): mirar en la MUESTRA")
        out.append(p)
    S2 = dict(S)
    S2["planos"] = sorted(fijos + out, key=lambda x: float(x["t0"]))
    return {"split.json": S2}


def broll_inserts(e, D, C, tl, o, job, avisos):
    ins = job.get("inserts") or {}
    bro = dict(job.get("broll") or {})
    # mismo orden que LT._inserts_job → una entrada de job por resultado
    entradas = [(t, en) for t in tl["takes"] for en in ins.get(t.get("m"), [])]
    res = LT._inserts_job(e.parent, tl, o)
    por_res = []
    for (t, en), r in zip(entradas, res):
        por_res.append((t, en, r))
    origs = {x["id"]: x for x in D["broll"]}

    def entrada_orig(ob):
        for t, en, r in por_res:
            if abs(r["t0"] - ob["t0"]) < 0.02 and abs(r["t1"] - ob["t1"]) < 0.02:
                return t, en
        return None, None
    nuevo = {}
    for b in sorted(C["broll"], key=lambda x: x["t0"]):
        ob = origs.get(b["id"])
        t_o, en_o = entrada_orig(ob) if ob else (None, None)
        if ob and en_o is not None and mismo(ob, b, ("t0", "t1", "modo", "clip")):
            nuevo.setdefault(t_o["m"], []).append(en_o)
            continue
        if b["modo"] != "full":
            avisos.append(f"!! b-roll {b['id']} modo {b['modo']}: esta pieza hornea el b-roll en el build (sólo «full»); "
                          "split/insert necesita split.json → se aplica como full")
        t0, t1 = b["t0"] - o, b["t1"] - o
        tk = next((t for t in tl["takes"] if float(t["out0"]) - 0.02 <= t0 < float(t["out1"])), None)
        if tk is None:
            avisos.append(f"!! b-roll {b['id']} {t0:.2f}: fuera de toda toma, se saltea")
            continue
        if t1 > float(tk["out1"]) + 0.02:
            avisos.append(f"!! b-roll {b['id']} cruza el corte de toma {tk['out1']:.2f}: el build lo corta en la toma")
        if b.get("_clip_abs"):                           # (V19b) venía de split.json (ruta absoluta) y vuelve a pantalla completa
            clave = f"ed_{b['id']}"[:24]
            bro[clave] = b["_clip_abs"]
        elif b.get("banco"):
            clave = f"ed_{b['id']}"[:24]
            bro[clave] = b["banco"]                      # relativa a broll_dir (= el banco)
        elif en_o is not None:
            clave = en_o[2]
        else:
            avisos.append(f"!! b-roll {b['id']} sin clip: se saltea")
            continue
        ols = round(_fuente(tk, t0 - float(tk["out0"])), 3)
        nuevo.setdefault(tk["m"], []).append([ols, round(t1 - t0, 3), clave, True])
    usadas = {en[2] for v in nuevo.values() for en in v}
    fx = job.get("broll_fx") or {}
    # 07-11: los cuadrantes de un MOSAICO «como la ref» (broll_fx[ix].mosaico) también son ix usados (si no, se podaban)
    usadas |= {str(q) for ix in list(usadas) for q in ((fx.get(str(ix)) or {}).get("mosaico") or []) if q is not None}
    job2 = dict(job)
    job2["inserts"] = nuevo
    job2["broll"] = {k: v for k, v in bro.items() if k in usadas or not k.startswith("ed_")}
    if fx:   # 07-11: `broll_fx` viaja con el job; sólo se cae lo de un ix que ya no está en `broll` (build.py lo frenaría)
        job2["broll_fx"] = {k: v for k, v in fx.items() if k in job2["broll"]}
        if len(job2["broll_fx"]) != len(fx):
            avisos.append(f"broll_fx: se quitaron {sorted(set(fx) - set(job2['broll_fx']))} (su ix ya no está en `broll`)")
    return {"job": job2}


def broll_hibrido(e, D, C, tl, o, job, avisos):
    """(V19b, 11-10) Pieza con b-roll HORNEADO en el build (`job.inserts`, ad3). Sin split/insert en `cambios`: horneado como
    siempre (`broll_inserts`, idéntico a antes). Con split/insert: TODO el b-roll (full incluidos, con su mismo clip desde el
    inicio) pasa a `split.json` (`broll_split`) y `job.inserts` se vacía; el build corre `split_aroll` como en ad2.
    Devuelve (job2, split.json | None)."""
    if not any(b.get("modo") in ("split", "insert") for b in C["broll"]):
        return broll_inserts(e, D, C, tl, o, job, avisos)["job"], None        # sin split/insert: horneado como siempre
    # (probado en R74V19S: dejar los full horneados y sumar split_aroll encima rompe `bordes_broll` — su base sin b-roll
    # `av_nosubs_prebroll.mp4` ya los trae — y no hay base limpia que medir) → TODO el b-roll pasa a split.json; el build
    # queda sin cutaways y es la misma ruta que ad2. Las entradas del job se vacían; `job.broll` queda (inofensivo).
    origs = {x["id"]: x for x in D["broll"]}
    ins = job.get("inserts") or {}
    entradas = [(t, en) for t in tl["takes"] for en in ins.get(t.get("m"), [])]
    res = LT._inserts_job(e.parent, tl, o)
    bs = []
    for b in sorted(C["broll"], key=lambda x: x["t0"]):
        ob = origs.get(b["id"])
        b2 = dict(b)
        if ob and str(ob.get("fuente", "")).startswith("job.inserts") and ob["clip"].lower() == b["clip"].lower():
            for (t, en), r in zip(entradas, res):
                if abs(r["t0"] - ob["t0"]) < 0.02 and abs(r["t1"] - ob["t1"]) < 0.02:
                    q = Path(str((job.get("broll") or {}).get(en[2], en[2])))
                    b2["_clip_abs"] = (q if q.is_absolute() else Path(job.get("broll_dir") or BANCO) / q).as_posix()
                    # 07-11: el `broll_fx` del ix (espejo / mosaico / reuso_ref «como la ref») pasa al plano de split.json,
                    # con los cuadrantes del mosaico como rutas absolutas (split_aroll no conoce los ix del job)
                    fxj = dict((job.get("broll_fx") or {}).get(str(en[2])) or {})
                    if fxj.get("mosaico"):
                        def _abs(ix):
                            r = Path(str((job.get("broll") or {}).get(str(ix), ix)))
                            return (r if r.is_absolute() else Path(job.get("broll_dir") or BANCO) / r).as_posix()
                        fxj["mosaico"] = [_abs(x) for x in fxj["mosaico"]]
                    if fxj:
                        b2["_fx_plano"] = fxj
                    break
        bs.append(b2)
    job2 = dict(job)
    job2["inserts"] = {}
    avisos.append("ad3-tipo (b-roll horneado): con un split/insert TODO el b-roll de la pieza pasa a split.json (full incluidos)")
    return job2, broll_split(e, D, {**C, "broll": bs}, o, avisos)["split.json"]


# ---------- texto / color / cartel / zoom ----------
def _bordes_txt(W, i0, i1):
    limpia = lambda s: s.strip('.,;:!?…"«»“”¿¡')  # noqa: E731
    a = [limpia(w["text"]) for w in W[i0:min(i1, i0 + 2) + 1]]
    b = [limpia(w["text"]) for w in W[max(i0, i1 - 2):i1 + 1]]
    return " ".join(x for x in a if x), " ".join(x for x in b if x)


def presets_job(D, C, job):
    orig_job = job.get("presets") or []
    origs = {p["id"]: (p, orig_job[int(p["id"][1:])] if p["id"][1:].isdigit() and int(p["id"][1:]) < len(orig_job) else None)
             for p in D["presets"]}
    W = D["words"]
    out = []
    for p in sorted(C["presets"], key=lambda x: x["t0"]):
        op, oj = origs.get(p["id"], (None, None))
        if op and oj and mismo(op, p, CAMPOS_PRE):
            out.append(oj)
            continue
        i0 = next((w["i"] for w in W if w["e"] > p["t0"] + 0.02), 0)
        i1 = max((w["i"] for w in W if w["s"] < p["t1"] - 0.02), default=i0)
        desde, hasta = _bordes_txt(W, i0, i1)
        x = dict(oj or {})
        x.update({"preset": p["preset"], "desde": desde, "hasta": hasta, "textos": p.get("textos") or []})
        if p.get("acento") and p["acento"] != "blanco":
            x["acento"] = p["acento"]
        else:
            x.pop("acento", None)
        for k in ("dx", "dy"):              # (11-10) arrastrado en el monitor: px de 1080 / 1920 (`presets_texto.correr`)
            if p.get(k):
                x[k] = int(p[k])
            else:
                x.pop(k, None)
        if p.get("escala") and abs(float(p["escala"]) - 1) > 0.005:   # (V5) factor 0,5-2 sobre los tamaños del preset (`presets_texto.cfg_de`)
            x["escala"] = round(float(p["escala"]), 2)
        else:
            x.pop("escala", None)
        if p.get("sombra") is not None and abs(float(p["sombra"]) - 100) > 0.5:   # (V8a) halo de ESTE texto: factor 0-2,2 (`presets_texto` `_SMUL`)
            x["sombra"] = round(float(p["sombra"]) / 100, 3)
        else:
            x.pop("sombra", None)
        if p.get("oculta_sub") is False:   # (V9a) el texto NO oculta al subtítulo → `subs.py` lo deja debajo (default: oculta)
            x["oculta_sub"] = False
        else:
            x.pop("oculta_sub", None)
        en_ = ent_norm(p.get("entrada"))   # (V9c) cómo ENTRA este texto → `presets_texto` `_ENT` (sin la clave: la animación del preset)
        if en_ and en_[0] in ENT_TEXTO:
            x["entrada"] = {"tipo": en_[0], "ms": max(ENT_MS[0], min(ENT_MS[1], en_[1] or (90 if en_[0] == "pop" else 200)))}
        else:
            x.pop("entrada", None)
        sa_ = ent_norm(p.get("salida"))    # (V10a) cómo SALE este texto → `presets_texto` `_SAL` (sin la clave: de golpe, como siempre)
        if sa_ and sa_[0] in SAL_TEXTO and sa_[0] != "corte":
            x["salida"] = {"tipo": sa_[0], "ms": max(ENT_MS[0], min(ENT_MS[1], sa_[1] or 200))}
        else:
            x.pop("salida", None)
        rg_ = [{"lado": r["lado"], "texto": str(r["texto"]).strip(), **({"n": int(r["n"])} if int(r.get("n") or 1) > 1 else {})}
               for r in (p.get("renglones") or []) if r.get("lado") in ("arriba", "abajo") and str(r.get("texto") or "").strip()]
        if rg_:                        # (V21) renglones extra (el «+» del borde de la caja) → `presets_texto` `renglones`
            x["renglones"] = rg_
        else:
            x.pop("renglones", None)
        pc_ = _palabras_color(p)       # (V6) color por palabra DENTRO del renglón → `presets_texto` `palabras_color`
        if pc_:
            x["palabras_color"] = pc_
        else:
            x.pop("palabras_color", None)
        out.append(x)
    return out


CAMPOS_PRE = ("t0", "t1", "preset", "textos", "acento", "dy", "dx", "escala", "pal", "sombra", "oculta_sub", "entrada", "salida", "renglones")
HEX_COLOR = {"blanco": "#FFFFFF", "amarillo": "#FFFF00", "dorado": "#E09C24"}      # los de la página (vista previa) = los de presets_texto.json
COLORES_PRESET = ("blanco", "amarillo", "dorado")


def _palabras_color(p):
    out = []
    for e in (p.get("pal") or []):
        c, w = e.get("color"), (e.get("w") or "").strip()
        if c and w:
            out.append({"w": w, "color": c if c in COLORES_PRESET else str(c).upper()})
    return out


def mv_zonas_job(C, job, o):
    """(11-10) subtítulos arrastrados en el monitor → `job.mv_zonas` [[t0, t1, mv]] (mv = 1920 − y, tiempos de timeline).
    Las zonas de la página van PRIMERO (subs.py toma la primera que contiene al chunk); las que el job ya tenía se guardan
    una vez en `_mv_zonas_base` para que re-aplicar no las duplique ni las pierda."""
    base = job.get("_mv_zonas_base", job.get("mv_zonas") or [])
    nuevas = []
    for z in (C.get("subs_pos") or []):
        n = [round(float(z["t0"]) - o, 3), round(float(z["t1"]) - o, 3), int(1920 - int(z["y"]))]
        if z.get("x") is not None:          # (V4) centro X en px de 1080 → 4.º elemento de la zona (`\pos(x,y)`)
            n.append(int(round(float(z["x"]))))
        nuevas.append(n)
    return nuevas, base


def colores_job(D, C, o):
    W = D["words"]
    return [{"s": round(W[c["i"]]["s"] - o, 3), "color": c["color"], "_palabra": W[c["i"]]["text"]}
            for c in sorted(C.get("colores") or [], key=lambda c: c["i"]) if 0 <= c["i"] < len(W) and c["color"] != "blanco"]


def palabras_job(D, C, o):
    """(V4) `palabras` [{i, color?, font?, escala?}] → job `palabras_estilo` [{s, color?, font?, escala?}] (s = tiempo de la
    palabra en el timeline; subs.py las engancha por tiempo, no por índice)."""
    W = D["words"]
    out = []
    por_i = {c["i"]: dict(c) for c in (C.get("palabras") or [])}
    # (V5) escala de un BLOQUE de subtítulo (`subs_pos[].escala`, para el alcance de la zona) → `escala` de cada palabra del
    # alcance, multiplicada por la propia si la tiene. Manda la zona más angosta que cubre el inicio del subtítulo (como en la página).
    zonas = [z for z in (C.get("subs_pos") or []) if z.get("escala") and abs(float(z["escala"]) - 1) > 1e-6]
    if zonas:
        for s in D.get("subs") or []:
            cub = [z for z in (C.get("subs_pos") or []) if s["t0"] >= z["t0"] - 0.01 and s["t0"] < z["t1"] - 0.001]
            z = min(cub, key=lambda z: z["t1"] - z["t0"]) if cub else None
            f = float(z.get("escala") or 1) if z else 1.0
            if abs(f - 1) < 1e-6:
                continue
            for i, w in enumerate(W):
                if s["t0"] - 0.08 <= w["s"] < s["t1"] - 0.02:
                    e = por_i.setdefault(i, {"i": i})
                    e["escala"] = round(float(e.get("escala") or 1) * f, 3)
    for c in sorted(por_i.values(), key=lambda c: c["i"]):
        if not 0 <= c["i"] < len(W):
            continue
        x = {"s": round(W[c["i"]]["s"] - o, 3)}
        if c.get("color") and c["color"] != "blanco":
            x["color"] = c["color"]
        if c.get("font"):
            x["font"] = c["font"]
        if c.get("escala") is not None and abs(float(c["escala"]) - 1) > 1e-6:
            x["escala"] = round(float(c["escala"]), 3)
        if len(x) > 1:
            x["_palabra"] = W[c["i"]]["text"]
            out.append(x)
    return out


_CLAVES_EST = (("estilo", "estilo"), ("sub", "fs"), ("sub_x", "x"))


def sub_estilo_job(C, job, job2):
    """(V4) `sub_estilo` {estilo, fs, x} → job `estilo` / `sub` / `sub_x`. Lo que el job tenía se guarda UNA vez en
    `_sub_estilo_base` (como `_mv_zonas_base`): si Leandro vuelve a «el de la pieza» (null) se restaura. Devuelve True si cambia."""
    se = C.get("sub_estilo") or {}
    pedido = {k: se[c] for k, c in _CLAVES_EST if se.get(c) is not None}
    claves = [k for k, _ in _CLAVES_EST] + ["font"]
    base = job.get("_sub_estilo_base")
    if base is None:
        base = {k: job[k] for k in claves if k in job}
    if not pedido and "_sub_estilo_base" not in job:
        return False
    # (V4, nota del agente B) `cfg()` pone el job POR ENCIMA del estilo: si Leandro cambia de estilo, el `sub` y el `font`
    # que el job fijaba para el estilo viejo se QUITAN (manda el del estilo nuevo, como en la vista previa de la página).
    if "estilo" in pedido and pedido["estilo"] != base.get("estilo", "montserrat2"):
        pedido_sin = {k for k in ("sub", "font") if k not in pedido}
    else:
        pedido_sin = set()
    for k in claves:
        if k in pedido:
            job2[k] = pedido[k]
        elif k in pedido_sin:
            job2.pop(k, None)
        elif k in base:
            job2[k] = base[k]
        else:
            job2.pop(k, None)
    if pedido:
        job2["_sub_estilo_base"] = base
    else:
        job2.pop("_sub_estilo_base", None)
    return True


_LOOK = ("silueta_fuerza", "silueta_crece", "karaoke", "karaoke_color", "karaoke_caja", "caja", "caja_color", "shadow_style", "sub_bord", "sub_shadow")
_PAL_KB = ("naranja", "azul", "amarillo", "rosa", "verde", "rojo")     # paleta estándar del kbold (subs.py KCAJA_PALETA)


def _bgr(c, defecto="&H00FFFF"):
    """'#RRGGBB' → '&HBBGGRR' (ASS). Ya en &H… o vacío → tal cual / defecto."""
    c = (c or "").strip()
    if len(c) == 7 and c[0] == "#":
        return "&H" + (c[5:7] + c[3:5] + c[1:3]).upper()
    return c if c.upper().startswith("&H") else defecto


def sub_look_job(C, job, job2, avisos):
    """(V8a) `sub_estilo.{sombra,karaoke,karaoke_color,kbold,caja,caja_color}` → claves del job que subs.py YA entiende
    (`silueta_fuerza` [+ `silueta_crece` si >1], `karaoke`, `karaoke_color`, `karaoke_caja`, `caja`, `caja_color`, y con caja:
    `shadow_style` off + `sub_bord` 14 + `sub_shadow` 0 como el estilo «caja»). Lo que el job tenía se guarda UNA vez en
    `_sub_look_base` (null = no estaba): todo null/100 → se restaura. Devuelve True si cambia."""
    se = C.get("sub_estilo") or {}
    som = se.get("sombra")
    som = None if som is None or abs(float(som) - 100) < 0.5 else float(som)
    kb, kar, caja = se.get("kbold"), se.get("karaoke"), se.get("caja")
    if not (som is not None or kb or kar is not None or caja is not None):
        if "_sub_look_base" not in job:
            return False
        for k in _LOOK:
            job2.pop(k, None)
        job2.update(job["_sub_look_base"])
        job2.pop("_sub_look_base", None)
        return True
    base = job.get("_sub_look_base")
    if base is None:
        base = {k: job[k] for k in _LOOK if k in job}
    for k in _LOOK:
        job2.pop(k, None)
    job2.update(base)
    if som is not None:      # base: fuerza que la pieza tiene hoy (job > estilo > 0,8 si presets / 1,0)
        est = job2.get("estilo") or "montserrat2"
        cat = {x["id"]: x for x in estilos_sub()[0]}
        fb = base.get("silueta_fuerza")
        if fb is None:
            fb = (cat.get(est) or {}).get("silueta_fuerza")
        if fb is None:
            fb = 0.8 if (job.get("presets") or est == "presets") else 1.0
        f = round(float(fb) * som / 100, 3)
        job2["silueta_fuerza"] = f
        if f > 1.0:
            job2["silueta_crece"] = True
        if som < 100 and f < 1.0:
            avisos.append(f"sombreado {som:.0f} % → silueta_fuerza {f}: qa_contraste_render (y FOUNDER: silueta_fuerza ≥ 1,0) puede quedar en ROJO — "
                          f"queda declarado, no se esconde")
    if caja:
        if kb:
            avisos.append("recuadro de toda la frase + kbold: se aplica el recuadro (el kbold se ignora)")
        cc = se.get("caja_color")
        job2.update({"caja": True, "caja_color": cc if cc in _PAL_KB + ("blanco", "negro") else _bgr(cc, "&HFFFFFF"),
                     "shadow_style": "off", "sub_bord": 14, "sub_shadow": 0, "karaoke_caja": ""})
        if kar:
            job2.update({"karaoke": True, "karaoke_color": _bgr(se.get("karaoke_color"))})
        else:
            job2["karaoke"] = False
    else:
        if caja is False:
            job2["caja"] = False
        if kb:
            job2.update({"karaoke": True, "karaoke_color": "&HFFFFFF",
                         "karaoke_caja": kb if kb in _PAL_KB else _bgr(kb, "rosa")})
        elif kar is True:
            job2.update({"karaoke": True, "karaoke_color": _bgr(se.get("karaoke_color")), "karaoke_caja": ""})
        elif kar is False:
            job2.update({"karaoke": False, "karaoke_caja": ""})
    job2["_sub_look_base"] = base
    return True


def sub_entrada_job(C, job, job2, o, avisos):
    """(V9c) ENTRADA del subtítulo: `sub_estilo.entrada` {tipo, ms} (toda la pieza) y `sub_entradas` [{t0, t1, entrada}] (por tramo;
    «corte» = de golpe aunque la pieza tenga otra) → job `sub_entrada` / `sub_entrada_zonas` (`subs.py`). Sin las claves no toca el job.
    Devuelve True si cambia."""
    ant = (job2.get("sub_entrada"), job2.get("sub_entrada_zonas"))
    g = ent_norm((C.get("sub_estilo") or {}).get("entrada"))
    if g and g[0] in ENT_SUB and g[0] != "corte":
        job2["sub_entrada"] = {"tipo": g[0], "ms": max(ENT_MS[0], min(ENT_MS[1], g[1] or (90 if g[0] == "pop" else 150)))}
    else:
        job2.pop("sub_entrada", None)
    zs = []
    for z in sorted(C.get("sub_entradas") or [], key=lambda z: (z["t1"] - z["t0"], z["t0"])):    # el tramo más angosto primero (subs.py toma el primero que contiene la frase)
        e = ent_norm(z.get("entrada"))
        if e and e[0] in ENT_SUB:
            zs.append([round(float(z["t0"]) - o, 3), round(float(z["t1"]) - o, 3), e[0],
                       0 if e[0] == "corte" else max(ENT_MS[0], min(ENT_MS[1], e[1] or (90 if e[0] == "pop" else 150)))])
    if zs:
        job2["sub_entrada_zonas"] = zs
    else:
        job2.pop("sub_entrada_zonas", None)
    return ant != (job2.get("sub_entrada"), job2.get("sub_entrada_zonas"))


def sub_salida_job(C, job, job2, o, avisos):
    """(V10a) SALIDA del subtítulo, espejo de `sub_entrada_job`: `sub_estilo.salida` {tipo, ms} (toda la pieza) y `sub_salidas`
    [{t0, t1, salida}] (por tramo; «corte» = de golpe aunque la pieza tenga otra) → job `sub_salida` / `sub_salida_zonas` (`subs.py`).
    Sin las claves no toca el job. Devuelve True si cambia."""
    ant = (job2.get("sub_salida"), job2.get("sub_salida_zonas"))
    g = ent_norm((C.get("sub_estilo") or {}).get("salida"))
    if g and g[0] in SAL_SUB and g[0] != "corte":
        job2["sub_salida"] = {"tipo": g[0], "ms": max(ENT_MS[0], min(ENT_MS[1], g[1] or (90 if g[0] == "pop" else 150)))}
    else:
        job2.pop("sub_salida", None)
    zs = []
    for z in sorted(C.get("sub_salidas") or [], key=lambda z: (z["t1"] - z["t0"], z["t0"])):
        e = ent_norm(z.get("salida"))
        if e and e[0] in SAL_SUB:
            zs.append([round(float(z["t0"]) - o, 3), round(float(z["t1"]) - o, 3), e[0],
                       0 if e[0] == "corte" else max(ENT_MS[0], min(ENT_MS[1], e[1] or (90 if e[0] == "pop" else 150)))])
    if zs:
        job2["sub_salida_zonas"] = zs
    else:
        job2.pop("sub_salida_zonas", None)
    return ant != (job2.get("sub_salida"), job2.get("sub_salida_zonas"))


def sub_renglones_job(C, job, job2, o, avisos):
    """(V21) RENGLÓN EXTRA del subtítulo (el «+» del borde de la caja): `sub_renglones` [{t0, t1, lado: arriba|abajo, texto, n?}] (tiempos de la
    página) → job `sub_renglones` [[t0, t1, lado, texto, n]] (tiempos de timeline). Es texto extra, NO voz: el subtítulo sigue en UN renglón.
    Sin la clave (ni en C ni en el job) no toca nada. Devuelve True si cambia."""
    ant = job2.get("sub_renglones")
    rs = []
    for r in sorted(C.get("sub_renglones") or [], key=lambda r: (r["t0"], r.get("lado", ""), int(r.get("n") or 1))):
        if r.get("lado") in ("arriba", "abajo") and str(r.get("texto") or "").strip() and float(r["t1"]) > float(r["t0"]):
            rs.append([round(float(r["t0"]) - o, 3), round(float(r["t1"]) - o, 3), r["lado"], str(r["texto"]).strip(), int(r.get("n") or 1)])
    if rs:
        job2["sub_renglones"] = rs
    else:
        job2.pop("sub_renglones", None)
    return ant != job2.get("sub_renglones")


def _txt_cartel(c):
    t = c.get("texto")
    return t if t is not None else "\n".join(c.get("textos") or [])


def separar_textos(C, D):
    """(V6) TEXTO EN PANTALLA unificado: `presets[]` trae los dos estilos; el que lleva `cartel` (variante de texto_pantalla.py)
    es un CARTEL. → (presets, carteles). Lo viejo se sigue leyendo: `C.cartel` {texto, desde, hasta, x?, y?, fs?} cuando
    `presets[]` no trae ningún elemento-cartel."""
    pres = [e for e in (C.get("presets") or []) if not e.get("cartel")]
    cars = [e for e in (C.get("presets") or []) if e.get("cartel")]
    leg = C.get("cartel")
    if leg and not cars:
        o = (D.get("cartel") or {})
        cars = [{"id": "c0", "cartel": leg.get("estilo") or o.get("estilo") or "blanca", "textos": [leg["texto"]], "t0": leg["desde"],
                 "t1": leg["hasta"], "x": leg.get("x"), "y": leg.get("y"), "fs": leg.get("fs")}]
    return pres, cars


def carteles_orig(D):
    cs = D.get("carteles")
    if cs is None:
        cs = [D["cartel"]] if D.get("cartel") else []
    return [{"id": c.get("id") or f"c{k}", "cartel": c.get("estilo") or "blanca", "textos": [c["texto"]], "t0": c["desde"], "t1": c["hasta"],
             "x": c.get("x"), "y": c.get("y"), "fs": c.get("fs"), "pal": c.get("pal") or [], "entrada": c.get("entrada"), "salida": c.get("salida")} for k, c in enumerate(cs)]


def cartel_cambia(o, n):
    """¿el cartel `n` (de la página) difiere del exportado `o` (None = es nuevo)? x/y/fs ausentes = no tocados."""
    if o is None:
        return True
    if (_txt_cartel(o) != _txt_cartel(n) or abs(float(o["t0"]) - float(n["t0"])) > 0.01 or abs(float(o["t1"]) - float(n["t1"])) > 0.01
            or (o.get("cartel") or "blanca") != (n.get("cartel") or "blanca") or not mismo(o, n, ("pal", "entrada", "salida"))):
        return True
    return any(n.get(k) is not None and abs(float(n[k]) - float(o.get(k) if o.get(k) is not None else d)) > 0.5
               for k, d in (("x", 540), ("y", 0), ("fs", 0)))


def _opts_cartel(o, c):
    import re
    pares = [("estilo", c.get("cartel") or "blanca"), ("desde", c["t0"]), ("hasta", c["t1"])]
    if c.get("y") is not None:              # (11-10) arrastrado en el monitor → `texto_pantalla.py --y-manual`
        pares.append(("y-manual", int(c["y"])))
    if c.get("x") is not None:              # (V5) centro X en px de 1080 → `--x-manual`
        pares.append(("x-manual", int(c["x"])))
    if c.get("fs") is not None:             # (V5) tamaño de la letra → `--fs` (con `--ancho-pct 0` manda el fs)
        pares.append(("fs", int(c["fs"])))
        pares.append(("ancho-pct", 0))
    pal = []                                # (V6) estilo por palabra → `--palabras-estilo` (JSON sin espacios; i = n.º de palabra)
    for e in (c.get("pal") or []):
        d = {}
        if e.get("color"):
            d["color"] = HEX_COLOR.get(e["color"], str(e["color"]).upper())
        if e.get("escala") not in (None, 1, 1.0):
            d["escala"] = round(float(e["escala"]), 2)
        if e.get("font"):
            d["font"] = e["font"]
        if d and e.get("k") is not None:
            pal.append({"i": int(e["k"]), **d})
    pal.sort(key=lambda d: d["i"])
    o = re.sub(r"\s*--palabras-estilo\s+\S+", "", o).strip()
    o = re.sub(r"\s*--entrada(-ms)?\s+\S+", "", o).strip()          # (V9c) cómo ENTRA el cartel → `--entrada fundido|sube --entrada-ms N`
    en_ = ent_norm(c.get("entrada"))
    if en_ and en_[0] in ENT_CARTEL and en_[0] != "corte":
        pares.append(("entrada", en_[0]))
        pares.append(("entrada-ms", max(ENT_MS[0], min(ENT_MS[1], en_[1] or 250))))
    o = re.sub(r"\s*--salida(-ms)?\s+\S+", "", o).strip()           # (V10a) cómo SALE el cartel → `--salida fundido|baja --salida-ms N`
    sa_ = ent_norm(c.get("salida"))
    if sa_ and sa_[0] in SAL_CARTEL and sa_[0] != "corte":
        pares.append(("salida", sa_[0]))
        pares.append(("salida-ms", max(ENT_MS[0], min(ENT_MS[1], sa_[1] or 250))))
    if pal:
        pares.append(("palabras-estilo", json.dumps(pal, separators=(",", ":"), ensure_ascii=True)))
    for k, v in pares:
        v = v if isinstance(v, str) else f"{float(v):g}"
        o = re.sub(rf"--{k}\s+\S+", lambda _m, k=k, v=v: f"--{k} {v}", o) if re.search(rf"--{k}\s", o) else (o + f" --{k} {v}").strip()
    return o


def cartel_edicion(ed, p, cars, D):
    ed2 = json.loads(json.dumps(ed))
    pc = ed2.setdefault(p, {})
    pc["cartel_auto"] = False
    if not cars:
        pc.pop("cartel", None)
        return ed2
    o = pc.get("cartel")                    # opts de partida de cada cartel exportado (--banda, --tapar-cabeza, …)
    base = {f"c{k}": x.get("opts", "--banda arriba") for k, x in enumerate(o)} if isinstance(o, list) else {"c0": pc.get("cartel_opts", "")}
    lista = [{"texto": _txt_cartel(c), "opts": _opts_cartel(base.get(c["id"], "--banda arriba"), c)} for c in sorted(cars, key=lambda c: c["t0"])]
    if len(lista) == 1:                     # uno solo: la forma de siempre (`cartel` string + `cartel_opts`)
        pc["cartel"], pc["cartel_opts"] = lista[0]["texto"], lista[0]["opts"]
    else:                                   # varios: editar.py los encadena (lista de {texto, opts})
        pc["cartel"] = lista
        pc.pop("cartel_opts", None)
    return ed2


def zooms_json(C, o):
    out = []
    for z in sorted(C.get("zooms") or [], key=lambda z: z["t0"]):
        x = {"t0": r30(z["t0"] - o), "t1": r30(z["t1"] - o), "f": round(float(z["f"]), 2), "tipo": z.get("tipo", "progresivo")}
        if z.get("dir") == "out":
            x["dir"] = "out"
        out.append(x)
    return out


def _enc_norm(lst):
    """(V7) encuadres comparables: [(t0, t1, escala, x, y)] sin los que están en el default (100 %, centro)."""
    out = []
    for z in (lst or []):
        e, x, y = float(z.get("escala", 1)), float(z.get("x", 540)), float(z.get("y", 960))
        if abs(e - 1) < 1e-6 and abs(x - 540) < 0.5 and abs(y - 960) < 0.5:
            continue
        out.append((round(float(z["t0"]), 3), round(float(z["t1"]), 3), round(e, 3), round(x), round(y)))
    return sorted(out)


def encuadres_json(C, o):
    return [{"t0": r30(t0 - o), "t1": r30(t1 - o), "escala": e, "x": x, "y": y} for t0, t1, e, x, y in _enc_norm(C.get("encuadres"))]


# ---------- tramos ----------
def ajustes(T, p, D, C):
    a_n = C.get("ajustes_tramos") or {"partir": [], "unir": []}
    a_o = D.get("ajustes_tramos") or {"partir": [], "unir": []}
    if sorted(a_n.get("partir", [])) == sorted(a_o.get("partir", [])) and sorted(a_n.get("unir", [])) == sorted(a_o.get("unir", [])):
        return None
    W = D["words"]
    nuevos = []
    for tipo in ("partir", "unir"):
        for i in set(a_n.get(tipo, [])) - set(a_o.get(tipo, [])):
            if 0 <= i < len(W) - 1:
                ctx = " ".join(w["text"] for w in W[max(0, i - 4):i + 1]) + " | " + " ".join(w["text"] for w in W[i + 1:i + 5])
                nuevos.append({"fecha": time.strftime("%Y-%m-%d"), "tanda": T, "pieza": p, "tipo": tipo, "i": i, "contexto": ctx})
    return a_n, nuevos


# ---------- main ----------
SIN_NVENC = False          # V8b — NO-OP desde 11-10 (el motor ya no se cae con la apertura estándar; ver fx_pass.py)


def correr(cmd, seco):
    print("   $ " + " ".join(f'"{c}"' if " " in str(c) else str(c) for c in cmd))
    if seco:
        return 0
    # V8b: la apertura ESTÁNDAR (scale eval=frame) hace caer a ffmpeg 8.1 con h264_nvenc (segfault 139): se re-hace con libx264
    env = {**__import__("os").environ, "PYTHONUTF8": "1", **({"EDICION_NO_NVENC": "1"} if SIN_NVENC else {})}
    r = subprocess.run([str(c) for c in cmd], **kwargs_sin_ventana(), env=env)
    return r.returncode


def mostrar_diff(nombre, viejo, nuevo):
    a = json.dumps(viejo, ensure_ascii=False, indent=1).splitlines()
    b = json.dumps(nuevo, ensure_ascii=False, indent=1).splitlines()
    d = [x for x in difflib.unified_diff(a, b, nombre, nombre + " (nuevo)", n=1, lineterm="")]
    print(f"--- {nombre}: {sum(1 for x in d if x.startswith(('+', '-')) and not x.startswith(('+++', '---')))} líneas cambian")
    for x in d[:80]:
        print("   " + x)
    if len(d) > 80:
        print(f"   … {len(d) - 80} líneas más")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("cambios")
    ap.add_argument("--seco", action="store_true", help="sólo diff + comandos; no escribe nada")
    ap.add_argument("--sin-render", action="store_true", help="escribe los archivos del motor pero no renderiza")
    ap.add_argument("--sin-entregar", action="store_true")
    ap.add_argument("--prueba", action="store_true", help="piloto: no suma las correcciones de tramo al registro global")
    ap.add_argument("--exportado", help="(piezas VO) el <T>-<p>.json que mostró la página; default Downloads/_EDITOR/<T>-<p>.json")
    ap.add_argument("--sin-reexportar", action="store_true", help="(piezas VO) no re-exportar la pieza a _EDITOR al terminar")
    a = ap.parse_args()
    T, p = a.tanda, a.pieza
    r = _dlx(T, True) / p
    e = r / "edit"
    C = _j(a.cambios) or _j(DL / a.cambios)
    # (V20b, 11-10) pieza VO sobre b-roll (storyboard.json + titulos_marca.json): su propio camino → scripts/artifact/aplicar_vo.py
    import aplicar_vo as VO  # noqa: E402
    if C and VO.es_vo(T, p, C, a.exportado):
        return VO.aplicar(T, p, a.cambios if _j(a.cambios) else str(DL / a.cambios), seco=a.seco, sin_render=a.sin_render,
                          sin_entregar=a.sin_entregar, exportado=a.exportado, sin_reexportar=a.sin_reexportar)
    D = _j(_dlx(T) / "_editor" / f"{p}.json")
    if not C or not D:
        sys.exit(f"!! falta {a.cambios if not C else f'_editor/{p}.json (correr exportar_editor.py)'}")
    if C.get("pieza") and C["pieza"] != p:
        sys.exit(f"!! los cambios son de {C['pieza']}, no de {p}")
    if C.get("estado") != "listo":
        print(f"aviso: la pieza está en «{C.get('estado')}» (Leandro no tocó «Listo para aplicar»)")
    tl = LT._tl(T, p)
    o = LT._off(tl)
    job = _j(e / "job.json", {}) or {}
    ed = _j(_dlx(T) / "_edicion.json", {}) or {}
    avisos, escribir = [], {}

    # (V6) un texto con estilo «cartel · <variante>» viaja en `presets[]` con la clave `cartel`: se separa acá
    pres_c, cars = separar_textos(C, D)
    C = {**C, "presets": pres_c}
    bq, bc, bn, bx = diff_lista(D["broll"], C["broll"], ("t0", "t1", "modo", "clip", "caja"))
    pq, pc, pn, px = diff_lista(D["presets"], C["presets"], CAMPOS_PRE)
    zq, zc, zn, zx = diff_lista(D["zooms"], C["zooms"], ("t0", "t1", "f", "tipo", "dir"))
    cambia_broll = bool(bc or bn or bx)
    _od = {x["id"]: x for x in D["broll"]}
    if any(ent_insert_cambia(_od.get(b_["id"]), b_) for b_ in C["broll"]):
        cambia_broll = True                          # (V9c) un insert cambia cómo entra (`apertura` en split.json) → rebuild
    # (V19b) piezas con b-roll horneado (ad3): split/insert salen de split.json (broll_hibrido); ya no se ignoran en silencio
    cambia_pre = bool(pc or pn or px)
    cambia_zoom = bool(zc or zn or zx)
    enc_n = _enc_norm(C.get("encuadres"))
    cambia_enc = enc_n != _enc_norm(D.get("encuadres"))
    hay_enc = bool(enc_n)
    for t0_, t1_, e_, x_, y_ in enc_n:      # (V7) avisos: lo que el encuadre NO toca / cómo convive con el zoom
        if any(b_["t0"] < t1_ and b_["t1"] > t0_ for b_ in C["broll"]):
            avisos.append(f"!! encuadre {t0_:.2f}-{t1_:.2f}: el b-roll (full/split/insert) que cae adentro NO se encuadra (sólo el a-roll)")
        if any(z_["t0"] < t1_ and z_["t1"] > t0_ for z_ in C["zooms"]):
            avisos.append(f"!! encuadre {t0_:.2f}-{t1_:.2f} se superpone con un zoom: el zoom se MULTIPLICA sobre el encuadre (se acerca desde ese tamaño)")
    cambia_col = bool(C.get("colores"))
    orig_c = {c["id"]: c for c in carteles_orig(D)}
    cambia_cartel = len(orig_c) != len(cars) or any(cartel_cambia(orig_c.get(c["id"]), c) for c in cars)
    if C.get("cortes_video"):
        avisos.append(f"!! cortes_video sin efecto por sí solos: {len(C['cortes_video'])} corte(s) de video en {C['cortes_video']} — el motor no quita ni parte tramos de video (sólo delimitan los tramos de `encuadres`)")
    if cambia_cartel and len(cars) > 1 and (ed.get(p) or {}).get("rotulos"):
        avisos.append("!! la pieza lleva `rotulos` y editar.py no admite rótulos + lista de carteles: se escribe la lista igual, ese paso quedará en rojo")
    aj = ajustes(T, p, D, C)
    # (11-10, piloto R74P) b-rolls que se pisan → split_aroll corta DESPUÉS de escribir y rebuildear: se frena ANTES
    bs = sorted(C["broll"], key=lambda x: x["t0"])
    pisan = [(a_, b_) for a_, b_ in zip(bs, bs[1:]) if b_["t0"] < a_["t1"] - 0.02]
    malos_t = [x for x in C["presets"] + cars + C["zooms"] + C["broll"] if x["t1"] - x["t0"] < 0.2]
    # (11-10, piloto) el preset REEMPLAZA al subtítulo en su tramo: si no dice todas las palabras, subs_vs_guion → FALTA
    falta_txt = []
    for p_ in C["presets"]:
        if p_.get("oculta_sub") is False:       # (V9a) no reemplaza al subtítulo: el sub dice lo que falte
            continue
        dichas = [TS.norm(w["text"]) for w in D["words"] if w["s"] >= p_["t0"] - 0.05 and w["e"] <= p_["t1"] + 0.05]
        escrito = " " + " ".join(TS.norm(x) for t_ in (p_.get("textos") or []) for x in t_.split()) + " "
        f_ = [w for w in dichas if w and f" {w} " not in escrito]
        if f_:
            falta_txt.append((p_, f_))
    for p_, f_ in falta_txt:
        print(f"!! texto {p_['id']} no dice «{' '.join(f_[:5])}» (reemplaza al subtítulo en {p_['t0']:.2f}-{p_['t1']:.2f})")
    if pisan or malos_t or falta_txt:
        for a_, b_ in pisan:
            print(f"!! b-roll {b_['id']} ({b_['t0']:.2f}) se pisa con {a_['id']} (hasta {a_['t1']:.2f})")
        for x in malos_t:
            print(f"!! {x['id']} dura {x['t1'] - x['t0']:.2f} s (< 0,2)")
        print("!! NADA SE ESCRIBIÓ: corregir en el editor (la página lo marca en Avisos) y volver a aplicar")
        return 3
    print(f"== {T}/{p} · b-roll: {len(bq)} igual, {len(bc)} cambia, {len(bn)} nuevo, {len(bx)} quitado · "
          f"textos: {len(pc)}/{len(pn)}/{len(px)} · zooms: {len(zc)}/{len(zn)}/{len(zx)} · encuadres: {len(enc_n)}{' (cambian)' if cambia_enc else ''} · "
          f"colores: {len(C.get('colores') or [])} · palabras: {len(C.get('palabras') or [])} · "
          f"sub_estilo: {C.get('sub_estilo') or '-'} · carteles: {len(cars)} ({'cambian' if cambia_cartel else 'igual'}) · "
          f"tramos: {'ajustados' if aj else 'igual'}")
    if C.get("notas"):
        print(f"   NOTA de Leandro: {C['notas']}")

    job2 = json.loads(json.dumps(job))
    if cambia_broll:
        mec = D.get("mecanismo")
        if job.get("inserts"):
            # (V19b) b-roll horneado en el build (ad3): full horneado + split/insert por split.json (antes: split → full SIN AVISO)
            job2, S_h = broll_hibrido(e, D, C, tl, o, job2, avisos)
            if S_h is not None:
                escribir[e / "split.json"] = S_h
        elif mec == "split" or (e / "split.json").exists():
            escribir[e / "split.json"] = broll_split(e, D, C, o, avisos)["split.json"]
        elif mec == "inserts":
            job2 = broll_inserts(e, D, C, tl, o, job2, avisos)["job"]
        else:
            # pieza sin b-roll previo: se arranca un split.json (split_aroll lo compone en el build)
            escribir[e / "split.json"] = broll_split(e, {**D, "broll": []}, C, o, avisos)["split.json"]
    if cambia_pre:
        job2["presets"] = presets_job(D, C, job)
        if not job2["presets"]:
            job2.pop("presets")
    if cambia_col:
        job2["colores"] = colores_job(D, C, o)
    elif "colores" in job2 and not C.get("colores"):
        job2.pop("colores")
        cambia_col = True
    if C.get("palabras") or any(z.get("escala") for z in (C.get("subs_pos") or [])):
        pal = palabras_job(D, C, o)
        if pal:
            job2["palabras_estilo"] = pal
        else:
            job2.pop("palabras_estilo", None)
    elif "palabras_estilo" in job2:           # Leandro quitó los estilos por palabra
        job2.pop("palabras_estilo")
    cambia_pal = job2.get("palabras_estilo") != job.get("palabras_estilo")
    _ke = ("estilo", "sub", "sub_x", "font", "_sub_estilo_base")
    ant_est = {k: job2.get(k) for k in _ke}
    sub_estilo_job(C, job, job2)
    cambia_estilo = ant_est != {k: job2.get(k) for k in _ke}
    if sub_look_job(C, job, job2, avisos):         # V8a: sombreado / palabra activa / recuadro del subtítulo
        cambia_estilo = True
    if sub_entrada_job(C, job, job2, o, avisos):   # V9c: cómo ENTRA cada frase del subtítulo
        cambia_estilo = True
    if sub_salida_job(C, job, job2, o, avisos):    # V10a: cómo SALE cada frase del subtítulo
        cambia_estilo = True
    if sub_renglones_job(C, job, job2, o, avisos):  # V21: renglones extra del subtítulo (el «+» del borde de la caja)
        cambia_estilo = True
    nuevas_mv, base_mv = mv_zonas_job(C, job, o)
    cambia_subpos = bool(nuevas_mv) or "_mv_zonas_base" in job
    if nuevas_mv:
        job2["_mv_zonas_base"] = base_mv
        job2["mv_zonas"] = nuevas_mv + base_mv
    elif "_mv_zonas_base" in job:           # Leandro devolvió los subtítulos a su lugar
        job2.pop("_mv_zonas_base")
        if base_mv:
            job2["mv_zonas"] = base_mv
        else:
            job2.pop("mv_zonas", None)
    # V9a: carteles que ocultan el subtítulo mientras están → job `ocultar_sub` [[t0,t1],…] (lo recorta `subs.py`).
    # Sin ningún cartel con `oculta_sub: true` y sin la clave en el job, nada cambia.
    ocu_n = [[round(float(c["t0"]), 3), round(float(c["t1"]), 3)] for c in sorted(cars, key=lambda c: c["t0"]) if c.get("oculta_sub")]
    cambia_ocu = ocu_n != [[round(float(a_), 3), round(float(b_), 3)] for a_, b_ in (job.get("ocultar_sub") or [])]
    if cambia_ocu:
        if ocu_n:
            job2["ocultar_sub"] = ocu_n
        else:
            job2.pop("ocultar_sub", None)
    if job2 != job:
        escribir[e / "job.json"] = job2
    if cambia_cartel:
        escribir[_dlx(T) / "_edicion.json"] = cartel_edicion(ed, p, cars, D)
    # V8b: apertura → flags de fx_pass dentro de `fx` de _edicion.json (pieza); sin la clave `apertura`, nada cambia
    cambia_ap = False
    if C.get("apertura"):
        ap0 = AP.leer(AP.fx_de(escribir.get(_dlx(T) / "_edicion.json", ed), p))   # la VIGENTE (no la exportada): volver al original también cuenta
        ap1 = AP.normalizar(C["apertura"], ap0)
        if not AP.iguales(ap0, ap1):
            edf = _dlx(T) / "_edicion.json"
            ed3 = json.loads(json.dumps(escribir.get(edf, ed)))
            fx_ant = AP.fx_de(ed3, p)
            fx_nuevo, copiados = AP.escribir(fx_ant, ap1)
            if fx_nuevo != fx_ant:
                ed3.setdefault(p, {})["fx"] = fx_nuevo
                escribir[edf] = ed3
                cambia_ap = True
                if not a.seco:
                    AP.copiar(copiados)
                avisos.append(f"apertura: {ap0['tipo']}→{ap1['tipo']} · sonido {ap1['sfx']} · vol {ap1['sfx_vol']:g} · fx = «{fx_nuevo}»")
                if ap1["tipo"] == "agresiva" and (abs(ap1["zoom"] - ap0["zoom"]) > 1e-6 or ap1["frames"] != ap0["frames"]):
                    avisos.append("!! zoom y cuadros de la apertura sólo cuentan en «estándar»: la agresiva fija 2,85× / 0,30 s (se ignoran)")
                if abs(ap1["leak_speed"] - ap0["leak_speed"]) > 1e-6 and not AP.hay_luces(fx_nuevo):
                    avisos.append("!! velocidad de la luz: esta pieza no lleva luces entre cortes (--every 0): no se nota")
    # V9c: ENTRADA de cada b-roll. luz → flags de fx_pass en el `fx` de _edicion.json (`--cuts … --every 1`); whip → `whip_espejo.py`
    # sobre av_nosubs.mp4 (paso WHIP, antes de subs); insert «asienta/corte» ya se resolvió arriba (`apertura` de split.json).
    # Sin la clave `entrada` en ningún b-roll, nada de esto corre (job, _edicion.json y video idénticos).
    cambia_luz = cambia_whip = False
    whips_des = []
    hay_sal = any("salida" in b_ for b_ in C["broll"])    # (V10a) SALIDA del b-roll: luz al volver al a-roll (en su t1); el whip no se ofrece
    if any("entrada" in b_ for b_ in C["broll"]) or hay_sal or C.get("luces_ms"):
        edf_ = _dlx(T) / "_edicion.json"
        fx_act = AP.fx_de(escribir.get(edf_, ed), p, e)    # 20-10: default según pieza nueva/editada (scripts/comun/fx_default.py)
        luces_v, whips_v = EN.luces_vigentes(e, fx_act), EN.leer_whips(e)
        sel = {}
        for b_ in C["broll"]:
            ob_ = _od.get(b_["id"])
            en_ = ent_norm(b_.get("entrada")) if "entrada" in b_ else (ent_norm(ob_.get("entrada")) if ob_ else None)
            sel[b_["id"]] = en_[0] if en_ and en_[0] in ("luz", "whip") else "corte"
        # ⛔ 20-10 (Leandro: «NUNCA luz en los videos… luces al arrancar b-roll: se sacan»; reglas/TRANSICIONES-RITMO-SONIDO.md § Luz:
        # dónde va): el editor de retoques YA NO agrega luz al ARRANCAR un b-roll (`entrada` = luz). Se pide → entra de golpe (corte)
        # y se avisa. Las luces que ya estaban en la pieza (luces_v) siguen como vinieron. Las de SALIDA (V10a) no se tocan acá.
        # (una luz que YA estaba en ese t0 se conserva: lo ya editado queda como vino)
        luz_des = [r30(b_["t0"] - o) for b_ in C["broll"] if sel[b_["id"]] == "luz" and EN.cerca(luces_v, r30(b_["t0"] - o))]
        _pidieron_luz = [b_["id"] for b_ in C["broll"] if sel[b_["id"]] == "luz" and not EN.cerca(luces_v, r30(b_["t0"] - o))]
        if _pidieron_luz:
            avisos.append(f"!! luz al arrancar un b-roll ({', '.join(map(str, _pidieron_luz))}): ya no se pone (regla 20-10 «nunca luz») → entra de golpe")
        whips_des = [r30(b_["t0"] - o) for b_ in C["broll"] if sel[b_["id"]] == "whip"]
        viejos_ = [x["t0"] - o for x in D["broll"]]
        if hay_sal:        # (V10a) las luces que hoy caen en el FIN de un b-roll pasan a depender de su `salida`
            viejos_ += [x["t1"] - o for x in D["broll"]]
            for b_ in C["broll"]:
                ob_ = _od.get(b_["id"])
                sa_ = ent_norm(b_.get("salida")) if "salida" in b_ else (ent_norm(ob_.get("salida")) if ob_ else None)
                t_s = r30(b_["t1"] - o)
                if sa_ and sa_[0] == "luz" and not EN.cerca(whips_des, t_s):
                    luz_des.append(t_s)
        luces_des = sorted([t for t in luces_v if not EN.cerca(viejos_, t) and not EN.cerca(whips_des, t)] + luz_des)

        def _igual(x, y):
            x, y = sorted(x), sorted(y)
            return len(x) == len(y) and all(abs(a_ - b_) <= EN.TOL for a_, b_ in zip(x, y))
        cambia_luz, cambia_whip = not _igual(luces_des, luces_v), not _igual(whips_des, whips_v)
        # V19d: DURACIÓN POR LUZ (ms). Contrato: b-roll `entrada`/`salida` = {"tipo":"luz","ms":N} · luz de corte `cambios.luces_ms` = [{"t":s,"ms":N}]
        # (t en segundos de la PÁGINA, como t0/t1 de los b-rolls). `ms` ausente = no se toca · 0/null = vuelve a la de siempre (≈417 ms) ·
        # fuera de 150-900 se recorta (con aviso). Va a fx como `--luz-ms T=MS …`. Sin esas claves: el fx queda como estaba (video idéntico).
        def _snap(t):
            c_ = [x_ for x_ in luces_des if abs(x_ - t) <= EN.TOL]
            return min(c_, key=lambda x_: abs(x_ - t)) if c_ else None
        ms_act = EN.ms_vigentes(fx_act)
        ms_des = {}
        for t_, m_ in ms_act.items():
            s_ = _snap(t_)
            if s_ is not None:
                ms_des[s_] = m_
        ms_defs = EN.ms_defecto(luces_des, AP.leer(fx_act)["leak_speed"] or 2.4)      # {t: ms de siempre} (A ≈417 · B ≈353)
        ms_def = round(1001.0 / (AP.leer(fx_act)["leak_speed"] or 2.4))
        reqs_ = []
        for b_ in C["broll"]:
            for clave_, tt_ in (("entrada", b_["t0"] - o), ("salida", b_["t1"] - o)):
                v_ = b_.get(clave_)
                if isinstance(v_, dict) and v_.get("tipo") == "luz" and "ms" in v_:
                    reqs_.append((r30(tt_), v_["ms"]))
        for z_ in C.get("luces_ms") or []:
            if isinstance(z_, dict) and "t" in z_ and "ms" in z_:
                reqs_.append((float(z_["t"]) - o, z_["ms"]))
        for t_, m_ in reqs_:
            s_ = _snap(t_)
            if s_ is None:
                avisos.append(f"!! luz de {m_} ms en {t_:.2f}: ahí no hay luz (se ignora)")
                continue
            try:
                m_ = float(m_ or 0)
            except (TypeError, ValueError):
                m_ = 0.0
            if m_ <= 0 or abs(m_ - ms_defs.get(s_, ms_def)) < 0.5:
                ms_des.pop(s_, None)
                continue
            mc_ = min(EN.LUZ_MS_MAX, max(EN.LUZ_MS_MIN, m_))
            if mc_ != m_:
                avisos.append(f"!! luz en {s_:.2f}: {m_:g} ms fuera de {EN.LUZ_MS_MIN}-{EN.LUZ_MS_MAX} → {mc_:g} ms")
            ms_des[s_] = int(round(mc_))
        k_ant_ = {round(t_, 2): int(round(m_)) for t_, m_ in ms_act.items() if _snap(t_) is not None}
        k_des_ = {round(t_, 2): int(round(m_)) for t_, m_ in ms_des.items()}
        cambia_ms = k_ant_ != k_des_
        cambia_luz = cambia_luz or cambia_ms
        if cambia_luz or (cambia_whip and luces_des):
            ed4 = json.loads(json.dumps(escribir.get(edf_, ed)))
            fx_n = EN.escribir_fx(fx_act, luces_des, whips_des, ms_des)
            ed4.setdefault(p, {})["fx"] = fx_n
            escribir[edf_] = ed4
            avisos.append(f"b-roll · luces en {', '.join(f'{t:.2f}' for t in luces_des) or 'ninguna'} · fx = «{fx_n}»")
            if ms_des:
                avisos.append("luces con duración propia: " + ", ".join(f"{t:.2f}→{m} ms" for t, m in sorted(ms_des.items())) + " (las demás, la de siempre: 417 ms la A · 353 ms la B)")
        secas = EN.separacion_ok(luces_des)
        for t in secas:
            avisos.append(f"!! luz en {t:.2f}: queda a menos de 2 s de la anterior → fx_pass la deja SECA (regla: nunca dos luces a < 2 s)")
        if whips_des:
            avisos.append(f"b-roll · whip espejo en {', '.join(f'{t:.2f}' for t in whips_des)} (va sin luz y sin sonido; cambia ~0,2 s del b-roll que entra)")
            if len(whips_des) > 3 or (len(whips_des) >= 3 and len(whips_des) == len(C["broll"])):
                avisos.append("!! whip en casi todos los b-rolls: es un ACENTO para los giros narrativos, no el estilo de la pieza")
    # 11-10: ya NO se fuerza libx264 con la apertura estándar: fx_pass.py cierra la cadena con `setsar=1` (arregla el
    # segfault de h264_nvenc) y, si igual se cae, reintenta solo con libx264. SIN_NVENC queda como no-op (nunca se pone en True).
    if cambia_zoom:
        escribir[e / "zooms.json"] = zooms_json(C, o)
    if cambia_enc:
        escribir[e / "encuadres.json"] = encuadres_json(C, o)
        if not cambia_zoom and not (e / "zooms.json").exists():
            escribir[e / "zooms.json"] = []         # zoom_tramos.py lee siempre zooms.json (vacío = sólo encuadre)
    if aj:
        f = _dlx(T) / "_editor" / "ajustes_tramos.json"
        todo = _j(f, {}) or {}
        todo[p] = aj[0]
        escribir[f] = todo
    # V19c: «+ Sonido» / mover / borrar / volumen (`cambios.sfx`) y «Cambiar música» (`cambios.musica`). Sin esas claves, nada de esto corre.
    cambia_sfx = cambia_mus = False
    mus_pedida = None
    if "sfx" in C or C.get("musica"):
        edf_a = _dlx(T) / "_edicion.json"
        ed_a = json.loads(json.dumps(escribir.get(edf_a, ed)))
        sb_cfg = (ed_a.get(p) or {}).get("sonido_broll", (ed_a.get("_default") or {}).get("sonido_broll", True))
        pa = AE.plan(C, D, e, p, AP.fx_de(ed_a, p), sb_cfg, float(D.get("dur") or 0), avisos)
        cambia_sfx, cambia_mus, mus_pedida = pa["cambia_sfx"], pa["cambia_mus"], pa["musica"]
        if pa["fx"] is not None or pa["sb"] is not None:
            if pa["fx"] is not None:
                ed_a.setdefault(p, {})["fx"] = pa["fx"]
            if pa["sb"] is not None:
                ed_a.setdefault(p, {})["sonido_broll"] = pa["sb"]
            escribir[edf_a] = ed_a
            if not a.seco:
                AP.copiar(pa["copiados"])
        if cambia_sfx:
            escribir[e / "sfx_retoques.json"] = pa["sfx_ret"]
            avisos.append(f"sonidos: {len(pa['sfx_ret']['agregar'])} agregado(s) · existentes tocados: {', '.join(pa['sfx_ret']['existentes']) or 'ninguno'}"
                          + (f" · fx = «{pa['fx']}»" if pa["fx"] is not None else ""))
        if cambia_mus:
            avisos.append(f"música: «{(D.get('musica') or {}).get('ruta')}» → «{mus_pedida[0]}» · {mus_pedida[1]:+g} dB sobre la voz "
                          f"(music_lufs {AE.VOZ_LUFS + mus_pedida[1]:g})")

    for f, nuevo in escribir.items():
        mostrar_diff(str(f.relative_to(DL)), _j(f, {} if f.suffix == ".json" else None), nuevo)
    for x in avisos:
        print("   " + x)

    # ruta
    pasos = []
    ed_py = [PY, str(EDIC / "editar.py"), T, p]
    hay_zooms = bool(C.get("zooms")) or hay_enc       # (V7) el encuadre también va por el paso ZOOM (zoom_tramos.py)
    hay_whip = bool(whips_des)                 # (V9c) el paso WHIP se repite tras todo lo que rehace av_nosubs.mp4 (build, ZOOM)
    if cambia_broll:
        if hay_zooms or hay_whip:
            pasos += [ed_py + ["--desde", "build", "--hasta", "qa_build"]] + (["ZOOM"] if hay_zooms else []) + (["WHIP"] if hay_whip else []) + [ed_py + ["--desde", "subs"]]
        else:
            pasos += [ed_py + ["--desde", "build"]]
    elif cambia_zoom or cambia_enc:
        pasos += ["ZOOM"] + (["WHIP"] if hay_whip else []) + [ed_py + ["--desde", "subs"]]
    elif cambia_whip:                          # V9c: sólo cambian los whips → se re-hacen desde la base sin whip y siguen subs + fx
        pasos += ["WHIP", ed_py + ["--desde", "subs"]]
    elif cambia_pre or cambia_col or cambia_cartel or cambia_ocu or cambia_subpos or cambia_pal or cambia_estilo:
        pasos += [ed_py + ["--desde", "subs"]]
    elif cambia_ap or cambia_luz:              # V8b/V9c: sólo la apertura o las luces → solo el paso fx (editar.py hace fx + cierre)
        pasos += [ed_py + ["--desde", "fx"]]
    if cambia_sfx and not pasos:               # V19c: sólo sonidos sueltos → el paso fx los pone (fx_pass + sonido_broll + sfx_retoques) y cierra
        pasos += [ed_py + ["--desde", "fx"]]
    if cambia_mus:                             # V19c: la música vive en av_nosubs.mp4 (la hornea el build): se re-mezcla ANTES de zoom/whip y se vuelve a quemar desde subs
        pasos.insert(0, "MUSICA_JOB" if cambia_broll else "MUSICA")      # con build el job parcheado alcanza; sin build, atajo musica_cambiar.py
        for i_, s_ in enumerate(pasos):
            if isinstance(s_, list) and s_[-2:] == ["--desde", "fx"]:
                pasos[i_] = ed_py + ["--desde", "subs"]
        if not any(isinstance(s_, list) and s_[-2:-1] == ["--desde"] and s_[-1] in ("build", "subs") for s_ in pasos):
            pasos.append(ed_py + ["--desde", "subs"])
    if not pasos:
        print("ruta: nada que renderizar" + (" (sólo tramos)" if aj else ""))
    if a.seco:
        print("--seco: NO se escribió nada. Comandos que correría:")
        for s in pasos:
            if s in ("MUSICA", "MUSICA_JOB"):
                print(f"   musica_cambiar.py {T} {p} --archivo «{mus_pedida[0]}» --vol-db {mus_pedida[1]:g}" + (" --solo-job" if s == "MUSICA_JOB" else ""))
                continue
            print("   " + ("zoom_tramos.py --aplicar" if s == "ZOOM" else f"whip_espejo.py --en {' '.join(f'{t:g}' for t in sorted(whips_des)) or '(ninguno: se restaura la base sin whip)'}" if s == "WHIP" else " ".join(s[1:])))
        return 0

    stamp = time.strftime("%Y%m%d-%H%M%S")
    bk = e / "_backup-editor" / stamp
    for f, nuevo in escribir.items():
        if f.exists():
            bk.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, bk / f.name)
        f.write_text(json.dumps(nuevo, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"   escrito {f.relative_to(DL)}" + (f" (respaldo en {bk.relative_to(DL)})" if (bk / f.name).exists() else ""))
    if aj and aj[1] and not a.prueba:
        with open(TS.CORRECCIONES, "a", encoding="utf-8") as fh:
            for x in aj[1]:
                fh.write(json.dumps(x, ensure_ascii=False) + "\n")
        print(f"   {len(aj[1])} correcciones de tramo → {TS.CORRECCIONES.name}")
    if a.sin_render or not pasos:
        return 0
    for s in pasos:
        if s in ("MUSICA", "MUSICA_JOB"):
            rc = correr([PY, str(EDIC / "scripts" / "componer" / "musica_cambiar.py"), T, p, "--archivo", mus_pedida[0],
                         "--vol-db", f"{mus_pedida[1]:g}"] + (["--solo-job"] if s == "MUSICA_JOB" else []), False)
            if rc == 2 and s == "MUSICA":              # sin spine.wav / av_nosubs: no hay atajo → ruta completa con el job ya parcheado
                print("   música: sin atajo en esta pieza → se rehace desde build")
                rc = correr([PY, str(EDIC / "scripts" / "componer" / "musica_cambiar.py"), T, p, "--archivo", mus_pedida[0],
                             "--vol-db", f"{mus_pedida[1]:g}", "--solo-job"], False)
                if not rc:
                    rc = correr(ed_py + ["--desde", "build"], False)      # (el paso `--desde subs` que sigue repite subs+fx: raro, sólo sin spine.wav)
        elif s == "ZOOM":
            viejo = e / "av_nosubs_sin_zoom.mp4"
            if cambia_broll and viejo.exists():
                viejo.unlink()                       # el build dejó un av_nosubs nuevo: el respaldo viejo ya no sirve
            rc = correr([PY, str(EDIC / "scripts" / "componer" / "zoom_tramos.py"), str(e), str(e / "zooms.json"), "--aplicar"], False)
            for n in ("_cabeza_cuello.json", "_rasgos_cara.json"):
                (e / n).unlink(missing_ok=True)
        elif s == "WHIP":
            rc = EN.aplicar_whips(e, whips_des, correr, PY)
        else:
            rc = correr(s, False)
        if rc:
            print(f"!! ROJO: falló «{s if s in ('ZOOM', 'WHIP', 'MUSICA', 'MUSICA_JOB') else ' '.join(s[2:])}» (rc {rc}): no se entrega. Ver `pieza_info.py {T} {p} rojo`.")
            return rc
    if not a.sin_entregar:
        correr([PY, str(EDIC / "scripts" / "entregar.py"), T, p, "muestra", "--sufijo", "retoques"], False)
    (_dlx(T) / "_editor" / f"aplicado_{p}.json").write_text(json.dumps({"fecha": time.strftime("%Y-%m-%d %H:%M"), "cambios": C},
                                                                       ensure_ascii=False), encoding="utf-8")
    print(f"OK · {T}/{p} retocada · siguiente: `python scripts/estado/estado_reno.py {T}`")
    return 0


if __name__ == "__main__":
    sys.exit(main())
