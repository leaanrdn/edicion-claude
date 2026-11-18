# -*- coding: utf-8 -*-
"""plan_edicion.py — PLAN DE EDICION liviano por renovada y por video (PLAYGROUND, 20-10).

    python scripts/plan/plan_edicion.py --armar   <T> [--tipo GENERICO|FOUNDER|REPLICA] [--anterior <T0>] [--tipografias] [--forzar]
    python scripts/plan/plan_edicion.py --validar <T>
    python scripts/plan/plan_edicion.py --aplicar <T> [pieza] [--dry]

⚠ 24-10: este módulo es el PLAN VIEJO (guiones/<T>/PLAN-EDICION.md) y su --validar no lo llama nadie. El plan VIGENTE es
Downloads/<T>/_PLAN-EDICION.md y se valida con `scripts/plan/variedad_tanda.py <T>` (gate de variedad, N1).
El plan es UN archivo: guiones/<T>/PLAN-EDICION.md (tablas). Fila «TODA LA RENOVADA» + una fila por video
(celda vacia = hereda la renovada). Cambiar algo = cambiar UNA palabra de una celda y correr --aplicar.
Los nombres salen de scripts/plan/catalogo_plan.json (DATOS; una entrada nueva = una receta/recurso nuevo).
--aplicar traduce nombres -> campos que el motor ya lee (_edicion.json / edit/job.json) y dice desde que paso de
editar.py hay que re-correr SOLO lo que cambio. No renderiza nada.
"""
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
CAT = json.loads((Path(__file__).with_name("catalogo_plan.json")).read_text(encoding="utf-8"))
COLS = ["video", "receta", "animacion", "cartel", "tipografia_sub", "tipografia_texto", "destacados", "musica", "material"]
REN_CAMPOS = ["tipografia_sub", "tipografia_texto", "prompts_broll", "musica"]
PASOS = ["build", "subs", "cartel", "fx"]          # orden de editar.py (los que un cambio de plan puede tocar)
VACIO = {"", "·", "-", "—", "–"}


def norm(s):
    s = unicodedata.normalize("NFD", str(s or "")).encode("ascii", "ignore").decode().strip().upper()
    s = re.sub(r"\s+", "-", s)
    return "" if s in VACIO else s


# ---------------------------------------------------------------- tanda / archivos
def resolver(T):
    if Path(T).is_absolute() and Path(T).is_dir():
        return Path(T)
    cands = [DL / T, DL / "FOUNDER" / T] + sorted((DL / "FOUNDER").glob(f"*{T}*")) + sorted(DL.glob(f"{T}*"))
    for c in cands:
        if c.is_dir() and (c / "_edicion.json").exists():
            return c
    for c in cands:
        if c.is_dir():
            return c
    sys.exit(f"!! no encuentro la tanda {T} en {DL}")


def plan_path(tdir):
    return EDIC / "guiones" / tdir.name / "PLAN-EDICION.md"


def piezas(tdir):
    ed = tdir / "_edicion.json"
    ks = []
    if ed.exists():
        ks = [k for k in json.loads(ed.read_text(encoding="utf-8")) if re.fullmatch(r"(ad|c)\d+", k)]
    if not ks:
        ks = [d.name for d in tdir.iterdir() if d.is_dir() and re.fullmatch(r"(ad|c)\d+", d.name)]
    return sorted(ks, key=lambda k: int(re.sub(r"\D", "", k)))


def detectar_material(tdir, p, ecfg, tipo="GENERICO"):
    """Material en disco de UN video -> {'croma','pip','split','broll'} (editable en la columna 'material').
    FOUNDER: la toma de Gonza se recorta (RVM/SAM) y se parte sola -> croma/pip/split/broll siempre disponibles
    (el b-roll sale del banco). GENERICO: hace falta el archivo (croma/pip/split) o el b-roll en disco."""
    m = set()
    pd_ = tdir / p
    if tipo == "FOUNDER":
        return {"broll", "pip", "croma", "split"} if (pd_ / "01.mp4").exists() or pd_.exists() else set()
    pat = re.compile(r"croma|chroma|green|verde|keyed", re.I)
    if (pd_ / "edit" / "compose.json").exists():
        try:
            cj = json.loads((pd_ / "edit" / "compose.json").read_text(encoding="utf-8"))
            for pp in cj.get("pips", []) or []:
                m.add("pip")
                if pp.get("mask"):
                    m.add("croma")
        except Exception:  # noqa: BLE001
            pass
    if (pd_ / "edit" / "split.json").exists():
        m.add("split")
    if (ecfg.get(p) or {}).get("verdes_auto"):
        m.add("croma")
    if pd_.exists():
        for f in pd_.rglob("*"):
            if "edit" in f.parts or "_old" in f.parts or not f.is_file():
                continue
            if pat.search(f.name):
                m.update({"croma", "pip"})
            if "pip" in f.name.lower():
                m.add("pip")
            if "split" in f.name.lower():
                m.add("split")
        if any((pd_ / d).is_dir() and any((pd_ / d).iterdir()) for d in ("b-roll", "broll")):
            m.add("broll")
    for d in (tdir / "_BROLL", tdir / "BROLL", tdir.parent / (tdir.name + "-CRUDOS") / "BROLL"):
        if d.is_dir() and any(d.iterdir()):
            m.add("broll")
    if list(tdir.glob("*.mp4")):                      # b-roll suelto en la raiz de la tanda (H39, H35...)
        m.add("broll")
    return m


# ---------------------------------------------------------------- leer / escribir el .md
def leer_plan(path):
    txt = path.read_text(encoding="utf-8")
    pl = {"tanda": "", "tipo": "GENERICO", "anterior": "", "ren": {}, "videos": []}
    m = re.search(r"^#\s*PLAN-EDICION\s*·\s*(\S+)", txt, re.M)
    pl["tanda"] = m.group(1) if m else path.parent.name
    for k in ("tipo", "anterior"):
        m = re.search(rf"^{k}:\s*(.*)$", txt, re.M | re.I)
        if m:
            tok = (m.group(1).split() or [""])[0]
            pl[k] = norm(tok) if k == "tipo" else ("" if norm(tok) == "" else tok)
    sec = None
    head = None
    for ln in txt.splitlines():
        if ln.startswith("## "):
            sec = "ren" if "RENOVADA" in ln.upper() else "vid" if "VIDEO" in ln.upper() else None
            head = None
            continue
        if not ln.startswith("|") or sec is None:
            continue
        cel = [c.strip() for c in ln.strip().strip("|").split("|")]
        if set("".join(cel)) <= set("-: "):
            continue
        if sec == "ren":
            if cel[0].lower() != "campo":
                pl["ren"][cel[0].lower()] = norm(cel[1]) if len(cel) > 1 else ""
        else:
            if head is None:
                head = [c.lower() for c in cel]
                continue
            row = {h: (cel[i] if i < len(cel) else "") for i, h in enumerate(head)}
            pl["videos"].append({k: (row.get(k, "") if k == "video" else norm(row.get(k, ""))) for k in COLS})
    return pl


def escribir_plan(path, pl):
    L = [f"# PLAN-EDICION · {pl['tanda']}", "",
         f"tipo: {pl['tipo']}   (GENERICO | FOUNDER | REPLICA)",
         f"anterior: {pl.get('anterior') or '—'}   (renovada anterior: ningun video repite su receta+animacion+cartel)", "",
         "Celda vacia (·) = hereda «TODA LA RENOVADA». Cambiar algo = cambiar UNA palabra y correr "
         "`python scripts/plan/plan_edicion.py --aplicar <T>`. Nombres validos: `scripts/plan/catalogo_plan.json`.", "",
         "## TODA LA RENOVADA", "", "| campo | valor |", "|---|---|"]
    for k in REN_CAMPOS:
        L.append(f"| {k} | {pl['ren'].get(k) or '·'} |")
    L += ["", "## POR VIDEO", "", "| " + " | ".join(COLS) + " |", "|" + "---|" * len(COLS)]
    for v in pl["videos"]:
        L.append("| " + " | ".join((v.get(c) or "·") for c in COLS) + " |")
    L.append("")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(L), encoding="utf-8")


def efectivo(pl, v):
    e = dict(v)
    for k in ("tipografia_sub", "tipografia_texto", "musica"):
        e[k] = v.get(k) or pl["ren"].get(k, "")
    e["prompts_broll"] = pl["ren"].get("prompts_broll", "")
    return e


# ---------------------------------------------------------------- --armar
def armar(T, tipo=None, anterior=None, tipografias=False, forzar=False):
    tdir = resolver(T)
    path = plan_path(tdir)
    if path.exists() and not forzar:
        sys.exit(f"!! {path} ya existe (se edita a mano). --forzar lo rehace.")
    tipo = norm(tipo) or ("FOUNDER" if "FOUNDER" in tdir.name.upper() else "REPLICA" if re.search(r"REF|REPLICA", tdir.name.upper()) else "GENERICO")
    ed = json.loads((tdir / "_edicion.json").read_text(encoding="utf-8")) if (tdir / "_edicion.json").exists() else {}
    prev = None
    if anterior:
        pp = plan_path(resolver(anterior))
        prev = leer_plan(pp) if pp.exists() else None
        if prev is None:
            print(f"   ⚠ la renovada anterior {anterior} no tiene PLAN-EDICION.md: no se puede garantizar «distinta de la anterior»")
    prev_combo = {(v["receta"], v["animacion"], v["cartel"]) for v in (prev["videos"] if prev else [])}
    prev_rec = {v["video"]: v["receta"] for v in (prev["videos"] if prev else [])}
    ren = {"tipografia_sub": "MONTSERRAT", "tipografia_texto": "ESTANDAR", "prompts_broll": "ACTING", "musica": ""}   # musica vacia = no se toca la que ya tiene cada pieza
    pl = {"tanda": tdir.name, "tipo": tipo, "anterior": anterior or "", "ren": ren, "videos": []}
    rec_names = list(CAT["recetas"])
    uso, vistos = Counter(), set()
    ult_rec = ult_anim = ult_cartel = ""
    ia = ic = 0
    for i, p in enumerate(piezas(tdir)):
        mat = detectar_material(tdir, p, ed, tipo)
        v = {c: "" for c in COLS}
        v["video"] = p
        v["material"] = "-".join(sorted(mat)).replace("-", " ") if mat else ""
        if tipo == "REPLICA":                                      # replica: NO lleva receta (se copia la referencia)
            v["receta"] = "REPLICA"
            pl["videos"].append(v)
            continue
        el = [r for r in rec_names if tipo in CAT["recetas"][r]["aplica"] and set(CAT["recetas"][r]["requiere"]) <= mat]
        if tipo == "FOUNDER":
            el = [r for r in el if r != "A"]
        if not el:
            v["receta"] = "PENDIENTE"
            pl["videos"].append(v)
            continue
        el.sort(key=lambda r: (uso[r], r == prev_rec.get(p), r == ult_rec, (rec_names.index(r) - i) % len(rec_names)))
        r = el[0]
        rc = CAT["recetas"][r]
        pool = CAT["rotacion_animacion_apertura"] if rc["sub"] == "apertura" else CAT["rotacion_animacion_libre"]
        cpool = CAT["rotacion_cartel"]
        cartel = {"mayuscula_sin_sub": "MAYUSCULA"}.get(rc["cartel"])          # 12-11: ninguna receta es SIN (29-10)
        anim = None
        for k in range(len(pool)):                                # primera animacion que no repite combinacion
            a = pool[(ia + k) % len(pool)]
            ctest = cartel or cpool[ic % len(cpool)]
            if (r, a, ctest) not in vistos and (r, a, ctest) not in prev_combo and a != ult_anim:
                anim, ia = a, ia + k + 1
                break
        if anim is None:
            anim = pool[ia % len(pool)]
            ia += 1
        if cartel is None:
            for k in range(len(cpool)):
                c = cpool[(ic + k) % len(cpool)]
                if c != ult_cartel and (r, anim, c) not in vistos and (r, anim, c) not in prev_combo:
                    cartel, ic = c, ic + k + 1
                    break
            if cartel is None:
                cartel = cpool[ic % len(cpool)]
                ic += 1
        uso[r] += 1
        vistos.add((r, anim, cartel))
        ult_rec, ult_anim, ult_cartel = r, anim, (cartel if cartel != "SIN" else ult_cartel)
        v.update({"receta": r, "animacion": anim, "cartel": cartel,
                  "destacados": "CURADO" if r == "FC" else "NINGUNO"})
        if tipografias:
            v["tipografia_sub"] = CAT["rotacion_tipografia_sub"][i % len(CAT["rotacion_tipografia_sub"])]
            v["tipografia_texto"] = CAT["rotacion_tipografia_texto"][i % len(CAT["rotacion_tipografia_texto"])]
        pl["videos"].append(v)
    escribir_plan(path, pl)
    print(f"✅ {path}  ({len(pl['videos'])} videos, tipo {tipo})")
    rc = validar(T, quiet=True)
    print("   validar:", "VERDE" if rc == 0 else "ROJO (correr --validar)")
    return 0


# ---------------------------------------------------------------- --validar
def rojos_cartel(n, r, rc, c):
    """Rojos del cartel de UN video (12-11, Leandro «cambialo»: manda SUBS-CARTELES-OVERLAYS § 29-10 20:2x, cartel en
    TODOS los videos; las recetas A/C/D/FA ya no son «nunca»). Lo usa `validar`; test: test_plan_cartel_siempre.py."""
    out = []
    if c in ("SIN", ""):
        out.append(f"{n}: sin cartel — la regla 29-10 pide cartel/texto estático en TODOS los videos (receta {r})")
    elif rc["cartel"] == "mayuscula_sin_sub" and c != "MAYUSCULA":
        out.append(f"{n}: la receta {r} es cartel MAYUSCULA")
    return out


def validar(T, quiet=False):
    tdir = resolver(T)
    path = plan_path(tdir)
    if not path.exists():
        sys.exit(f"!! falta {path} (--armar)")
    pl = leer_plan(path)
    rojos, avisos = [], []
    tipo = pl["tipo"]
    if tipo not in ("GENERICO", "FOUNDER", "REPLICA"):
        rojos.append(f"tipo «{tipo}» no existe")
    tip = CAT["tipografias"]
    for k in ("tipografia_sub", "tipografia_texto"):
        x = pl["ren"].get(k)
        if x and x not in tip:
            rojos.append(f"renovada: {k} «{x}» no esta en el catalogo")
    if pl["ren"].get("prompts_broll") and pl["ren"]["prompts_broll"] not in CAT["prompts_broll"]:
        rojos.append(f"renovada: prompts_broll «{pl['ren']['prompts_broll']}» no esta en el catalogo")
    if pl["ren"].get("musica") and pl["ren"]["musica"] not in CAT["musica"]:
        rojos.append(f"renovada: musica «{pl['ren']['musica']}» no esta en el catalogo")
    prev = None
    if pl.get("anterior") and norm(pl["anterior"]):
        try:
            pp = plan_path(resolver(pl["anterior"]))
            prev = leer_plan(pp) if pp.exists() else None
        except SystemExit:
            prev = None
        if prev is None:
            avisos.append(f"renovada anterior «{pl['anterior']}» sin PLAN-EDICION.md: «distinta de la anterior» NO verificable")
    prev_combo = {(v["receta"], v["animacion"], v["cartel"]) for v in (prev["videos"] if prev else [])}
    combos = {}
    ult_cartel = None
    for v in pl["videos"]:
        n, e = v["video"], efectivo(pl, v)
        mat = set(v["material"].split("-")) if v["material"] else set()
        mat = {m.lower() for m in re.split(r"[-\s]+", v["material"]) if m}
        for col, cat in (("animacion", CAT["animaciones"]), ("cartel", CAT["carteles"]), ("destacados", CAT["destacados"]),
                         ("tipografia_sub", tip), ("tipografia_texto", tip), ("musica", CAT["musica"])):
            if v[col] and v[col] not in cat:
                rojos.append(f"{n}: {col} «{v[col]}» no esta en el catalogo")
        for col in ("tipografia_sub", "tipografia_texto"):
            x = e[col]
            if x in tip and tip[x].get("texto") and col == "tipografia_texto" and not (EDIC / tip[x]["texto"]).exists():
                rojos.append(f"{n}: la tipografia de texto {x} no tiene archivo ({tip[x]['texto']})")
            if x in tip and col == "tipografia_sub" and not tip[x].get("familia") and x != "ESTANDAR":
                rojos.append(f"{n}: la tipografia del sub {x} no tiene familia en el motor")
            if x in tip and col == "tipografia_sub" and tip[x].get("familia") and not (EDIC / "fonts" / tip[x]["familia"]).is_dir():
                rojos.append(f"{n}: la tipografia del sub {x} no tiene carpeta en fonts/")
        if tipo == "REPLICA" or v["receta"] == "REPLICA":
            if v["receta"] not in ("REPLICA", ""):
                rojos.append(f"{n}: una REPLICA no lleva receta (se replica la referencia)")
            continue
        r = v["receta"]
        if r == "PENDIENTE" or not r:
            rojos.append(f"{n}: sin receta (falta material en disco para cualquiera, o celda vacia)")
            continue
        if r not in CAT["recetas"]:
            rojos.append(f"{n}: receta «{r}» no esta en el catalogo")
            continue
        rc = CAT["recetas"][r]
        if tipo not in rc["aplica"]:
            rojos.append(f"{n}: la receta {r} no va en {tipo}")
        if tipo == "FOUNDER" and r == "A":
            rojos.append(f"{n}: FOUNDER no usa la receta A")
        falta = set(rc["requiere"]) - mat
        if falta:
            rojos.append(f"{n}: la receta {r} necesita {', '.join(sorted(falta))} y el video no lo tiene (columna material)")
        an = v["animacion"]
        fam = CAT["animaciones"].get(an, {}).get("familia")
        if not an:
            rojos.append(f"{n}: sin animacion de subtitulo (una sola por video)")
        if re.search(r"[+,/]", v["animacion"]):
            rojos.append(f"{n}: UNA sola animacion de sub por video")
        dest = v["destacados"] or "NINGUNO"
        if an and str(CAT["animaciones"].get(an, {}).get("edicion", {}).get("estilo")) == "caja":   # k-bold SÍ (Leandro 11-11)
            rojos.append(f"{n}: {an} lleva FONDO detrás del sub — prohibido desde 11-11 (Leandro: «no nos manejamos más con subtítulos con fondo»)")
        if fam in ("karaoke", "kbold"):
            if dest != "NINGUNO":
                rojos.append(f"{n}: {an} (karaoke/k-bold) no lleva destacados ni textos eventuales")
            if rc["hook_grande"] or rc["texto_eventual"] or rc["sub"] == "apertura":
                rojos.append(f"{n}: la receta {r} lleva HOOK/destacados/placas -> el sub va con APERTURA, no {an} (karaoke/k-bold son solo animaciones de subtitulo)")
        if rc["texto_eventual"] and dest == "NINGUNO" and r == "FC":
            avisos.append(f"{n}: FC sin destacados")
        c = v["cartel"]
        rojos += rojos_cartel(n, r, rc, c)
        if c and c != "SIN" and c == ult_cartel:
            rojos.append(f"{n}: mismo estilo de cartel ({c}) que el video anterior")
        if c and c != "SIN":
            ult_cartel = c
        k = (r, an, c)
        if k in combos:
            rojos.append(f"{n}: combinacion receta+animacion+cartel {k} repetida con {combos[k]}")
        combos[k] = n
        if k in prev_combo:
            rojos.append(f"{n}: la combinacion {k} ya la uso la renovada anterior")
    sal = [f"validar {pl['tanda']}: " + ("VERDE" if not rojos else f"ROJO ({len(rojos)})")]
    sal += [f"  ✗ {x}" for x in rojos] + [f"  ⚠ {x}" for x in avisos]
    if not quiet or rojos:
        print("\n".join(sal))
    return 1 if rojos else 0


# ---------------------------------------------------------------- --aplicar
def _setopt(opts, flag, val):
    """pone/quita `--flag val` en un string de opciones de texto_pantalla."""
    opts = re.sub(rf"\s*{flag}\s+\S+", "", opts or "").strip()
    return (opts + f" {flag} {val}").strip() if val else opts


def aplicar(T, solo=None, dry=False):
    tdir = resolver(T)
    path = plan_path(tdir)
    if not path.exists():
        sys.exit(f"!! falta {path}")
    if validar(T, quiet=True):
        validar(T)
        sys.exit("!! el plan esta en ROJO: no se aplica")
    pl = leer_plan(path)
    edp = tdir / "_edicion.json"
    ed = json.loads(edp.read_text(encoding="utf-8")) if edp.exists() else {"_default": {}}
    cambios_ed = False
    print(f"aplicar {pl['tanda']} {'(dry)' if dry else ''}")
    for v in pl["videos"]:
        p = v["video"]
        if solo and p != solo:
            continue
        e = efectivo(pl, v)
        pc = ed.setdefault(p, {})
        job_p = tdir / p / "edit" / "job.json"
        job = json.loads(job_p.read_text(encoding="utf-8")) if job_p.exists() else None
        epatch, jpatch, pasos, notas = {}, {}, set(), []
        plan_ant = pc.get("_plan", {}) if isinstance(pc.get("_plan"), dict) else {}
        plan_nue = {k: e.get(k) for k in ("receta", "animacion", "cartel", "tipografia_sub", "tipografia_texto", "destacados", "musica", "prompts_broll") if e.get(k)}
        if v["receta"] and v["receta"] != "REPLICA":
            if plan_ant.get("receta") != v["receta"]:
                pasos.add("build")
                notas.append(f"receta {v['receta']}: {CAT['recetas'][v['receta']]['texto']}  -> va a la FICHA/DECISIONES (el motor no tiene campo)")
        if v["animacion"]:
            a = CAT["animaciones"][v["animacion"]]
            epatch.update(a["edicion"])
            jpatch.update(a["job"])
            if v["animacion"].startswith("KBOLD") and a["edicion"]["estilo"] == "4":
                jpatch["karaoke_caja"] = None
        if e["tipografia_sub"]:
            fam = CAT["tipografias"][e["tipografia_sub"]]["familia"]
            jpatch["font"] = fam                                   # None (ESTANDAR) borra la clave
        if e["musica"] and pc.get("tono") != CAT["musica"][e["musica"]]["tono"]:
            epatch["tono"] = CAT["musica"][e["musica"]]["tono"]
            notas.append("musica: tono cambiado; si hay `music` explicito, correr elegir_musica.py para re-elegir pista")
            pasos.add("build")
        # cartel
        if v["cartel"] or e["tipografia_texto"]:
            tgt = pc.get("cartel_opts")
            lista = isinstance(pc.get("cartel"), list) and pc["cartel"] and isinstance(pc["cartel"][0], dict)
            if v["cartel"] == "SIN" and (pc.get("cartel") or lista):
                pc["_cartel_plan_off"] = {"cartel": pc.pop("cartel"), "cartel_opts": pc.pop("cartel_opts", None)}
                notas.append("receta sin cartel: el cartel anterior queda guardado en `_cartel_plan_off`")
                pasos.add("cartel")
                cambios_ed = True
            elif v["cartel"] != "SIN":
                est = CAT["carteles"].get(v["cartel"], {}).get("estilo") if v["cartel"] else None
                fuente = CAT["tipografias"][e["tipografia_texto"]]["texto"] if e["tipografia_texto"] else None
                if lista:
                    it = pc["cartel"][0]
                    n_o = it.get("opts", "")
                    n_o = _setopt(n_o, "--estilo", est) if est else n_o
                    if e["tipografia_texto"]:
                        n_o = _setopt(n_o, "--fuente", fuente)
                    if n_o != it.get("opts"):
                        it["opts"] = n_o
                        pasos.add("cartel")
                        cambios_ed = True
                elif pc.get("cartel"):
                    n_o = tgt or "--banda arriba --desde 0 --hasta 3.0"
                    n_o = _setopt(n_o, "--estilo", est) if est else n_o
                    if e["tipografia_texto"]:
                        n_o = _setopt(n_o, "--fuente", fuente)
                    if n_o != tgt:
                        pc["cartel_opts"] = n_o
                        pasos.add("cartel")
                        cambios_ed = True
                elif est:
                    notas.append(f"cartel {v['cartel']}: el video no tiene `cartel` (TEXTO HOOK del guion) -> el estilo queda en el plan")
        if v["destacados"] and v["destacados"] != "NINGUNO":
            epatch["presets_f"] = 1.2
            notas.append(f"destacados {v['destacados']}: sin campo en el motor (se arma con presets_texto/ugc_dinamico --plan); lectura unica: el texto eventual REEMPLAZA al sub")
        # aplicar parches
        for k, val in epatch.items():
            if pc.get(k) != val:
                pc[k] = val
                pasos.add("subs" if k in ("estilo", "karaoke", "presets_f") else "build")
                cambios_ed = True
        jcambio = False
        if job is not None:
            for k, val in jpatch.items():
                if val is None:
                    if k in job:
                        del job[k]
                        jcambio = True
                        pasos.add("subs")
                elif job.get(k) != val:
                    job[k] = val
                    jcambio = True
                    pasos.add("subs")
        elif jpatch:
            notas.append("sin edit/job.json todavia: correr `--aplicar` de nuevo despues del paso `job` (sub_entrada/revela/karaoke_caja/font van al job)")
        if plan_ant != plan_nue:
            pc["_plan"] = plan_nue
            cambios_ed = True
        if jcambio and not dry:
            job_p.write_text(json.dumps(job, ensure_ascii=False, indent=1), encoding="utf-8")
        if pasos:
            primero = min(pasos, key=PASOS.index)
            cmd = f"python editar.py {tdir.name} {p} --desde {primero}"
        else:
            cmd = "(nada cambio: no hay que re-correr)"
        print(f"  {p}: {v['receta'] or '·'} | {v['animacion'] or '·'} | cartel {v['cartel'] or '·'}  ->  {cmd}")
        for n_ in notas:
            print(f"      · {n_}")
    if cambios_ed and not dry:
        bak = edp.with_name("_edicion.json.bak_plan")
        if edp.exists() and not bak.exists():
            bak.write_text(edp.read_text(encoding="utf-8"), encoding="utf-8")
        edp.write_text(json.dumps(ed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"  escrito {edp} (copia previa: {bak.name})")
    return 0


def main():
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ("--armar", "--validar", "--aplicar"):
        print(__doc__)
        return 2
    opt = lambda f: a[a.index(f) + 1] if f in a and a.index(f) + 1 < len(a) else None  # noqa: E731
    T = a[1]
    if a[0] == "--armar":
        return armar(T, opt("--tipo"), opt("--anterior"), "--tipografias" in a, "--forzar" in a)
    if a[0] == "--validar":
        return validar(T)
    # VIGENTE 20-10: Leandro dio «pasalo» SÓLO a --armar y --validar; --aplicar sigue en PLAYGROUND (sin probar con render).
    if "--dry" not in a:
        print("--aplicar NO está habilitado en el vigente (Leandro 20-10: sólo --armar/--validar). Usá --dry para ver qué cambiaría.")
        return 2
    resto = [x for x in a[2:] if not x.startswith("--")]
    return aplicar(T, resto[0] if resto else None, True)


if __name__ == "__main__":
    sys.exit(main())
