# -*- coding: utf-8 -*-
"""cola.py — la COLA de lo que hay que generar en Flow, derivada del doc de una tanda (sin modelo).

    python scripts/flow/cola.py <TANDA> [--piezas c5,c6] [--faltantes] [--seco] [--bajar-imagenes]

(0.7.2.13) Las imágenes elegidas NO se bajan por defecto: quedan en Flow y las derivadas y los videos las toman de ahí. Su
`destino` sigue en la cola (no se valida: que no exista en disco no es un error). `--bajar-imagenes` = la cola pide bajarlas.

Escribe `Downloads/<TANDA>/_flow/cola.json` (con `--seco` sólo imprime). Un ítem por cosa a generar:
  {"tanda","generado","items":[{id, pieza, carpeta, tipo, prompt_imagen, derivada_de, prompt_video, audioline,
   relleno, depende_de, destino, fonemas, aviso}], "banco":[…], "piezas":{…}}
  tipo = imagen (madre/derivada de un a-roll) | video_aroll | video_broll (imagen + Veo) | imagen_fija (placa/insert).
  `banco` = planos «BANCO, no se genera»/«DEL BANCO»: NO son ítems, se listan aparte (con aviso si falta el archivo).
Los ids (`flow_ids.py`): a-roll `c3-DOLOR-1-2` · faceless `c1-03` · b-roll del doc su `id` · imagen `c3-IMG-MedicaPip`.
Quien genera baja cada clip con ese nombre y la edición lo asigna DIRECTO (mapear_pieza / armar_storyboard).

Fuentes (se IMPORTAN los parsers, no se reescriben): `guiones/<T>/_bloques-*.json` (imagenes/mapa/relleno/broll_files),
el `*-avatar-bloques.md` generado por `armar_bloques.py` (el bloque de producción pegable), `_raw/broll-planos.json`
y, para faceless, `armar_storyboard.plan_de` (`_raw/c<N>-planos.md`). Saltea «BANCO», «ES EL MISMO CLIP QUE EL NN».
Un video depende de su imagen; una derivada («Sobre «X»: …») depende de su madre. Un a-roll con más de 115 fonemas
lleva `aviso` («no entra en 8 s»).

`--faltantes` excluye lo que YA está en disco (`<pieza>/`, `a-roll/`, `b-roll/`): primero por NOMBRE = id; si no, el mismo
asignador que el storyboard (`armar_storyboard.asignar_archivos`, sólo archivos SIN audio); el a-roll con
`mapear_pieza.py <T> <pieza> --ver` (FALTA / FINAL CORTADO; sin transcript no transcribe: `aviso: "sin verificar en disco"`).
Las imágenes madre entran si algún dependiente entra (cierre transitivo).
"""
import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
for _p in (EDIC, EDIC / "scripts" / "guion", EDIC / "scripts" / "verificar"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
sys.path.append(str(Path(__file__).resolve().parent))   # flow_ids

import flow_ids as fid                                   # noqa: E402
import armar_storyboard as ab                            # noqa: E402  (plan_de · asignar_archivos · media_de)
from fonemas import fonemas                              # noqa: E402
from qa_clips_generados import norm, dicho               # noqa: E402  (transcript de un clip)

TOPE_FON = 115
VIDEO, IMAGEN = ab.VIDEO, ab.IMAGEN


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def jload(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


# ------------------------------------------------------------------ fuentes
def carpeta_guiones(T):
    g = EDIC / "guiones" / Path(T).name
    if g.is_dir():
        return g
    c = sorted(p for p in (EDIC / "guiones").glob(Path(T).name + "*") if p.is_dir())
    if not c:
        sys.exit(f"!! no hay guiones/{T}")
    return c[0]


def cargar_spec(gdir):
    fs = sorted(gdir.glob("_bloques-*.json"))
    if not fs:
        sys.exit(f"!! no hay _bloques-*.json en {gdir}")
    spec = jload(fs[0])
    broll = list(spec.get("broll") or [])
    for f in spec.get("broll_files", []):
        broll += jload(gdir / f)
    return spec, broll


def md_bloques(gdir):
    fs = sorted(gdir.glob("*-avatar-bloques.md"))
    return fs[0].read_text(encoding="utf-8") if fs else ""


def seccion(md, n):
    """Texto de la sección `## N · …` del doc de bloques."""
    ms = list(re.finditer(r"^## (\d+) ·", md, re.M))
    for i, m in enumerate(ms):
        if int(m.group(1)) == n:
            return md[m.start(): ms[i + 1].start() if i + 1 < len(ms) else len(md)]
    return ""


def aroll_de_md(sec):
    """[(imagen, etiqueta, bloque de producción pegable, audioline)] en orden."""
    out = []
    for m in re.finditer(r"^▸ \*\*a-roll: ([^*]+)\*\*[^\n]*\n\*\*\[([^\]]+)\]\*\*[^`\n]*`(.*)`\s*$", sec, re.M):
        bl = m.group(3)
        a = re.search(r'Audioline: "(.*?)"\s+(?:Expresiones|ACCENT|At )', bl) or re.search(r'Audioline: "(.*?)"', bl)
        out.append((m.group(1).strip(), m.group(2).strip(), bl, a.group(1).strip() if a else ""))
    return out


def pieza_carpeta(tdir, cfg, n):
    for k, v in cfg.items():
        if isinstance(v, dict) and str(v.get("n", "")) == str(n) and (tdir / k).is_dir():
            return k
    cands = [d for d in (f"c{n}", f"ad{n}") if (tdir / d).is_dir()]
    if len(cands) == 2:   # conviven: la que tiene más archivos
        cands.sort(key=lambda d: -sum(1 for _ in (tdir / d).glob("*.*")))
    return cands[0] if cands else f"ad{n}"


# ------------------------------------------------------------------ disco
def es_hablado(f, pdir):
    """a-roll (no b-roll): tiene transcript en `edit/transcripts/` con ≥ 6 palabras (el mismo criterio que
    `mapear_pieza.es_mudo`). Los clips de Flow, b-roll incluido, traen pista de audio: no sirve `ffprobe`.
    Sin transcript no se sabe → se trata como b-roll posible (el asignador pide puntaje de nombre)."""
    if f.suffix.lower() in IMAGEN:
        return False
    tj = pdir / "edit" / "transcripts" / f"{f.stem}.json"
    if not tj.exists():
        return False
    try:
        t = dicho(tj) or ""
    except Exception:  # noqa: BLE001
        return False
    return len(norm(t).split()) >= 6 and not re.search(r"suscr[ií]b|subt[ií]tul|gracias por ver|amara\.org", t, re.I)


def archivos_pieza(pdir):
    out = []
    for d in (pdir, pdir / "a-roll", pdir / "b-roll", pdir / "broll"):
        if d.is_dir():
            out += [f for f in d.iterdir() if f.is_file() and f.suffix.lower() in VIDEO | IMAGEN
                    and not f.name.startswith(("_", "MUESTRA"))]
    return sorted(out, key=lambda f: f.name.lower())


def verificar_aroll(T, carpeta, pdir, n, items_aroll):
    """-> ({id: aviso|None} de los a-roll que FALTAN o vienen cortados, aviso_global|None)."""
    faltan, glob = {}, None
    exactos = {it["id"]: fid.buscar_por_id(archivos_pieza(pdir), it["id"]) for it in items_aroll}
    root_mp4 = list(pdir.glob("*.mp4")) if pdir.is_dir() else []
    if not root_mp4 and not any(exactos.values()):
        return {it["id"]: None for it in items_aroll}, None
    if not root_mp4:       # sólo en a-roll/: mapear_pieza --ver no los ve
        glob = "sin verificar en disco (a-roll sólo en a-roll/: `mapear_pieza --ver` mira la raíz)"
        return {it["id"]: None for it in items_aroll if not exactos[it["id"]]}, glob
    r = subprocess.run([sys.executable, str(EDIC / "scripts" / "verificar" / "mapear_pieza.py"), T, carpeta, "--ver"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env={**__import__("os").environ, "PYTHONUTF8": "1"}, timeout=600)
    txt = (r.stdout or "") + (r.stderr or "")
    por_id = {it["id"]: it for it in items_aroll}
    hallado = False
    for m in re.finditer(r"^FALTA: (.+?) «", txt, re.M):
        i = fid.id_aroll(n, m.group(1))
        if i in por_id:
            faltan[i] = None
            hallado = True
    for m in re.finditer(r"^FINAL CORTADO: (.+?) — ", txt, re.M):
        i = fid.id_aroll(n, m.group(1))
        if i in por_id:
            faltan[i] = "FINAL CORTADO en disco: el clip no dice las últimas palabras del bloque (no entró en 8 s)"
            hallado = True
    if not hallado and "LISTO PARA EDITAR" not in txt:
        glob = "sin verificar en disco (" + ((txt.strip().splitlines() or ["mapear_pieza sin salida"])[-1][:90]) + ")"
        return {k: None for k in por_id if not exactos[k]}, glob
    # lo que hay con nombre = id y no está en `faltan` está
    return {k: v for k, v in faltan.items() if not exactos[k] or v}, glob


# ------------------------------------------------------------------ armado de ítems
def item(id_, pieza, carpeta, tipo, **kw):
    # (BAJA 3) Flow baja las imágenes en .jpg: el destino ya lo dice (registrar_bajadas respeta lo que llegue y avisa si difiere)
    ext = ".mp4" if tipo in ("video_aroll", "video_broll") else ".jpg"
    sub = "a-roll/" if tipo == "video_aroll" else ""
    it = {"id": id_, "pieza": pieza, "carpeta": carpeta, "tipo": tipo, "prompt_imagen": None, "derivada_de": None,
          "prompt_video": None, "audioline": None, "relleno": None, "depende_de": [], "titulo": kw.pop("titulo", None),
          "etiqueta": kw.pop("etiqueta", None), "destino": f"Downloads/{{T}}/{carpeta}/{sub}{id_}{ext}",
          "fonemas": None, "aviso": None}
    it.update(kw)
    return it


def _sobre(prompt):
    m = re.match(r"\s*Sobre «([^»]+)»", prompt or "")
    return m.group(1).strip() if m else None


def items_aroll(T, n, pieza, carpeta, c, sec, avisos):
    """imágenes + bloques a-roll del creativo `c` (spec) con su sección del doc generado."""
    imgs = []   # (nombre, origen, prompt)
    if c.get("imagenes"):
        imgs = [(a, b, p) for a, b, p in c["imagenes"]]
    elif c.get("imagen"):
        imgs = [(c["imagen"], "madre", c.get("prompt", ""))]
    bloques = aroll_de_md(sec)
    if not imgs and not bloques:
        return []
    its, idimg = [], {}
    for nom, org, pr in imgs:
        idimg[nom] = fid.id_imagen(n, nom)
    for nom, org, pr in imgs:
        mad = _sobre(pr)
        mad_id = idimg.get(mad) if mad else None
        if mad and not mad_id:
            avisos.append(f"{pieza}: la imagen «{nom}» dice «Sobre «{mad}»» pero no existe esa imagen")
        its.append(item(idimg[nom], pieza, carpeta, "imagen", prompt_imagen=pr, derivada_de=mad_id,
                        depende_de=[mad_id] if mad_id else [], titulo=nom))
    relleno = c.get("relleno") or {}
    r_ini = c.get("relleno_inicio") or {}
    for nom, et, bl, au in bloques:
        rel = relleno.get(et) or None
        base = au
        if rel and base.endswith(rel.strip()):
            base = base[: -len(rel.strip())].strip()
        ri = r_ini.get(et) if isinstance(r_ini, dict) else None
        if ri and base.startswith(ri.strip()):
            base = base[len(ri.strip()):].strip()
        f = fonemas(base) if base else None
        aviso = f"no entra en 8 s (FINAL CORTADO probable): {f} fonemas > {TOPE_FON}" if f and f > TOPE_FON else None
        dep = [idimg[nom]] if nom in idimg else []
        if not dep:
            avisos.append(f"{pieza}: el bloque [{et}] usa la imagen «{nom}» que no está en el spec")
        its.append(item(fid.id_aroll(n, et), pieza, carpeta, "video_aroll", prompt_video=bl, audioline=base,
                        relleno=(rel or ri), depende_de=dep, fonemas=f, aviso=aviso, etiqueta=et, titulo=nom))
    return its


def items_broll_doc(n, pieza, carpeta, broll, avisos):
    """(items, banco) del `broll-planos.json` del creativo."""
    mios = [b for b in broll if str(b.get("id", "")).startswith(f"c{n}-")]
    ids = {b["id"] for b in mios}
    its, banco = [], []
    for b in mios:
        if b.get("banco"):
            banco.append({"id": b["id"], "pieza": pieza, "carpeta": carpeta, "titulo": b.get("titulo"),
                          "banco": b["banco"], "aviso": None})
            continue
        nano, veo = (b.get("nanobanana") or "").strip(), (b.get("veo") or "").strip()
        mad = _sobre(nano)
        if not mad:
            m = re.search(r"\bcon (\S+) de referencia", b.get("org", ""))
            mad = m.group(1) if m else None
        mad_id = None
        if mad:       # id exacto, o prefijo único («c5-P10» -> `c5-P10-SELFIE-MUJER-ESPIA`)
            hits = [i for i in sorted(ids) if i in (mad, f"c{n}-{mad}") or i.startswith((mad + "-", f"c{n}-{mad}-"))]
            mad_id = hits[0] if len(hits) == 1 else None
        if mad and not mad_id:
            avisos.append(f"{b['id']}: derivada de «{mad}» que no es un id de b-roll de la pieza")
        tipo = "video_broll" if veo else "imagen_fija"
        aviso = None
        if mad_id and any(x["id"] == mad_id for x in banco):
            aviso = f"su madre {mad_id} es DEL BANCO: no se genera, hay que bajarla del banco para usarla de referencia"
        its.append(item(b["id"], pieza, carpeta, tipo, prompt_imagen=nano, prompt_video=veo or None, derivada_de=mad_id,
                        depende_de=[mad_id] if mad_id else [], titulo=b.get("titulo"), aviso=aviso,
                        etiqueta=re.sub(r"^c\d+\s*", "", b.get("para", "")).strip("[] ")))
    return its, banco


def _prompt_de(cuerpo, clave):
    m = re.search(r"`" + clave + r":`\s*`(.*)`\s*$", cuerpo, re.M)
    return m.group(1).strip() if m else None


def items_faceless(T, n, pieza, carpeta, avisos):
    """(items, banco, clips_plan) de `_raw/c<N>-planos.md` vía `armar_storyboard.plan_de`."""
    clips, md = ab.plan_de(T, n)
    if not clips:
        avisos.append(f"{pieza}: no existe {md.relative_to(EDIC) if md else '_raw/c%d-planos.md' % n}")
        return [], [], []
    its, banco = [], []
    for c in clips:
        i = fid.id_faceless(n, c["num"])
        lin = c["linea"]
        if re.search(r"\*\*BANCO\b", lin):
            banco.append({"id": i, "pieza": pieza, "carpeta": carpeta, "titulo": c["titulo"], "banco": None, "aviso": None})
            continue
        if re.search(r"ES EL MISMO CLIP QUE EL", lin):
            continue
        nano, veo = _prompt_de(c["cuerpo"], "Nanobanana Pro"), _prompt_de(c["cuerpo"], "Veo 3\\.1")
        if not nano:
            avisos.append(f"{i}: el plano no tiene `Nanobanana Pro:` (¿falta el prompt?)")
        tipo = "video_broll" if (veo and c["medio"] != "IMAGEN") else "imagen_fija"
        if tipo == "video_broll" and not veo:
            tipo = "imagen_fija"
        its.append(item(i, pieza, carpeta, tipo, prompt_imagen=nano, prompt_video=veo if tipo == "video_broll" else None,
                        titulo=c["titulo"], etiqueta=c["etq"]))
    return its, banco, clips


# ------------------------------------------------------------------ faltantes
def presentes_broll(pdir, its_b, banco, plan_clips, n, hay_aroll=False):
    """-> (set de ids presentes, avisos). Nombre = id primero; si no, el asignador del storyboard.
    Pieza CON a-roll: se descartan los clips hablados (son a-roll). Pieza faceless: TODOS los archivos, igual que
    `armar_storyboard` (un b-roll de Veo con gente puede traer murmullo y transcribirse: R69-c2 clip 07)."""
    arch = [f for f in archivos_pieza(pdir) if not (hay_aroll and es_hablado(f, pdir))]
    avisos, pres = [], set()
    todos = its_b + banco
    for x in todos:
        if fid.buscar_por_id(arch, x["id"]):
            pres.add(x["id"])
    if plan_clips:                                 # faceless: el MISMO asignador que `armar_storyboard`
        ids = [fid.id_faceless(n, c["num"]) for c in plan_clips]
        asign, _, por_orden = ab.asignar_archivos(plan_clips, arch, ids=ids)
        for k, i in enumerate(ids):
            if k in asign:
                pres.add(i)
                if k in por_orden:
                    avisos.append((i, "presente POR ORDEN (el nombre del archivo no dice nada): confirmar"))
    else:                                          # compuestos: clips a medida desde el doc
        pseudo = [{"titulo": f"{x.get('titulo') or ''}", "cuerpo": " " + " ".join(
            str(x.get(k) or "") for k in ("prompt_imagen", "prompt_video", "banco")),
            "medio": "BANCO" if x in banco else ("IMAGEN" if x.get("tipo") == "imagen_fija" else "VIDEO")} for x in todos]
        ids = [x["id"] for x in todos]
        if pseudo and arch:
            asign, _, por_orden = ab.asignar_archivos(pseudo, arch, ids=ids)
            for k, i in enumerate(ids):
                if k in asign:
                    pres.add(i)
                    if k in por_orden:
                        avisos.append((i, "presente POR ORDEN (el nombre del archivo no dice nada): confirmar"))
    return pres, avisos


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda")
    ap.add_argument("--piezas", default="")
    ap.add_argument("--faltantes", action="store_true")
    ap.add_argument("--seco", action="store_true")
    ap.add_argument("--bajar-imagenes", dest="bajar_imagenes", action="store_true",
                    help="0.7.2.13: la extensión BAJA las imágenes elegidas (por defecto quedan en Flow)")
    a = ap.parse_args()
    T = Path(a.tanda).name
    gdir = carpeta_guiones(T)
    tdir = _dlx(T, True)
    spec, broll = cargar_spec(gdir)
    md = md_bloques(gdir)
    cfg = jload(tdir / "_edicion.json") if (tdir / "_edicion.json").exists() else {}
    quiero = {int(re.sub(r"\D", "", p)) for p in a.piezas.split(",") if re.sub(r"\D", "", p)}
    items, banco, avisos, piezas = [], [], [], {}
    resumen = []
    for k, c in sorted(spec["creativos"].items(), key=lambda kv: int(kv[0])):
        n = int(k)
        if quiero and n not in quiero:
            continue
        pieza = f"c{n}"
        carpeta = pieza_carpeta(tdir, cfg, n)
        piezas[pieza] = carpeta
        pdir = tdir / carpeta
        its_a, its_b, bnc, plan = [], [], [], []
        if c.get("raw_file") or c.get("raw"):
            its_b, bnc, plan = items_faceless(T, n, pieza, carpeta, avisos)
        else:
            its_a = items_aroll(T, n, pieza, carpeta, c, seccion(md, n), avisos)
        if not (c.get("raw_file") or c.get("raw")):
            b2, bnc = items_broll_doc(n, pieza, carpeta, broll, avisos)
            its_b += b2
        pres, av_b = set(), []
        faltan_aroll, glob_aroll = {}, None
        if a.faltantes:
            if pdir.is_dir():
                pres, av_b = presentes_broll(pdir, its_b, bnc, plan, n, hay_aroll=any(
                    x["tipo"] == "video_aroll" for x in its_a))
                ar = [x for x in its_a if x["tipo"] == "video_aroll"]
                if ar:
                    faltan_aroll, glob_aroll = verificar_aroll(T, carpeta, pdir, n, ar)
            else:
                faltan_aroll = {x["id"]: None for x in its_a if x["tipo"] == "video_aroll"}
        # --- filtrar
        incl = []
        for x in its_b:
            if a.faltantes and x["id"] in pres:
                continue
            incl.append(x)
        for x in its_a:
            if x["tipo"] != "video_aroll":
                continue
            if a.faltantes:
                if x["id"] not in faltan_aroll:
                    continue
                x["aviso"] = "; ".join(filter(None, [x["aviso"], faltan_aroll[x["id"]], glob_aroll]))
            incl.append(x)
        # imágenes: las que necesita algún ítem incluido (cierre transitivo)
        por_id = {x["id"]: x for x in its_a + its_b}
        need, pila = set(), [d for x in incl for d in x["depende_de"]]
        while pila:
            d = pila.pop()
            if d in need or d not in por_id:
                continue
            need.add(d)
            pila += por_id[d]["depende_de"]
        for x in its_a:
            if x["tipo"] == "imagen" and (not a.faltantes or x["id"] in need):
                if a.faltantes and fid.buscar_por_id(archivos_pieza(pdir), x["id"]):
                    x["aviso"] = "la imagen ya está en disco (se reusa)"
                incl.append(x)
        for i, msg in av_b:
            for x in incl:
                if x["id"] == i:
                    x["aviso"] = "; ".join(filter(None, [x["aviso"], msg]))
        # orden: imágenes, a-roll, b-roll (dependencias antes que dependientes)
        rank = {"imagen": 0, "video_aroll": 1}
        incl.sort(key=lambda x: (rank.get(x["tipo"], 2),))
        # banco: sólo lo que no está en disco
        bnc_out = []
        for bx in bnc:
            if a.faltantes and bx["id"] in pres:
                continue
            bx["aviso"] = "cubierto por banco en la edición (no se genera; no está en disco)"
            bnc_out.append(bx)
        for x in incl:
            x["destino"] = x["destino"].replace("{T}", T)
        items += incl
        banco += bnc_out
        resumen.append((pieza, carpeta, incl, bnc_out, glob_aroll, pdir.is_dir()))
    cola = {"tanda": T, "generado": time.strftime("%Y-%m-%dT%H:%M:%S"), "faltantes": a.faltantes,
            "piezas": piezas, "items": items, "banco": banco, "avisos": avisos}
    if a.bajar_imagenes:   # 0.7.2.13: por defecto la elegida queda en Flow
        cola["bajarImagenes"] = True
    # --- resumen de una pantalla
    print(f"# cola {T}" + (" --faltantes" if a.faltantes else "") + f" · {len(items)} ítems · {len(banco)} del banco"
          + (" · imágenes: se bajan" if a.bajar_imagenes else " · imágenes: quedan en Flow"))
    for pieza, carpeta, incl, bnc, glob, existe in resumen:
        por = {}
        for x in incl:
            por.setdefault(x["tipo"], []).append(x["id"].split("-", 1)[1])
        partes = [f"{t}: {' '.join(v)}" for t, v in por.items()]
        extra = f" · banco sin archivo: {' '.join(b['id'].split('-', 1)[1] for b in bnc)}" if bnc else ""
        nota = "" if existe or not a.faltantes else " [carpeta inexistente: todo falta]"
        print(f"- {pieza} ({carpeta}){nota}: {len(incl)} ítems" + (f" → {' | '.join(partes)}" if partes else "") + extra)
        if glob:
            print(f"    ⚠ a-roll: {glob}")
    for x in items:
        if x["aviso"] and ("no entra" in x["aviso"] or "CORTADO" in x["aviso"] or "POR ORDEN" in x["aviso"]):
            print(f"  ⚠ {x['id']}: {x['aviso'][:140]}")
    for m in avisos:
        print(f"  ⚠ {m}")
    if a.seco:
        print("(--seco: no se escribe nada)")
        return 0
    out = tdir / "_flow" / "cola.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(cola, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"OK -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
