#!/usr/bin/env python
"""sistema_vs_auditoria.py — mide el JSON que arma el sistema contra la VERDAD auditada a ojo (solo texto).

Uso:
  python scripts/verificar/sistema_vs_auditoria.py <sistema.json> <verdad.json> [--json salida.json]
  python scripts/verificar/sistema_vs_auditoria.py --carpetas <dir_sistema> <dir_verdad> [--json salida.json]

Los dos JSON usan el MISMO esquema (analisis/verdad-referencias/README.md). El modo carpeta empareja por
nombre de archivo (R68-jj1.json en las dos) y imprime una tabla metricas x referencias + TOTAL.
Solo se evalua hasta `auditado_hasta_s` de la verdad (si existe).

Metricas (cada una num/den y lista de fallos; «nm» = NO MEDIDO: el sistema no trae el campo -> cuenta como
fallo, distinto de «medido mal»):
  cortes_P / cortes_R   limites de plano, +-0,25 s; los cortes del sistema dentro de cortes_falsos_scene = falsos
  composicion / quien   por plano de la verdad, el plano del sistema con mayor solape temporal
  costura               error abs <= 0,05 (se imprime el error medio)
  caja                  IoU >= 0,6
  medio / bn            sobre planos donde la verdad no es null
  tipo                  tipo_imagen en 8 clases VISUALES (persona_muda = habla_a_camara; selfie = selfie_espejo; endcard = placa)
  trans_P / trans_R     +-0,4 s;   trans_tipo = tipo igual entre las emparejadas
  overlays              solape temporal + mismo tipo (recall: cada overlay de la verdad)
  overlays_P            precision: overlays del sistema que emparejan UNO a UNO (mayor solape, mismo tipo) con uno de
                        la verdad / total del sistema (solo los que empiezan antes de auditado_hasta_s). El recall solo
                        engana: un sistema que emite todo texto que ve da R alto y P bajisima
  sub_estilo / sub_y (|dy|<=0,05) / sub_fija
  musica                igual
  estructura            |d broll_hasta_s| <= 2,0 s
Esquema v2 (02-10, `scripts/comun/esquema_referencia.py`): primera metrica cortes_R (recall de limites de plano); vocabularios
viejos mapeados al nuevo; fuera de lista = `formato` (no fallo); `ap_R/ap_P/ap_tipo` = aperturas del plano que entra (separadas
de trans_*: luz/barra_luz/disolvencia = efecto sobre los DOS planos); `manos_desc` = objeto+accion por palabras clave.
R69 (control ciego) se omite salvo `--incluir-control`. Cada celda es num/den; al pie, que cuenta cada denominador.
Codigo de salida 0 siempre (es un medidor, no un gate), salvo JSON invalido (2).
"""
import json
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
import esquema_referencia as ESQ  # noqa: E402

TOL_CORTE = 0.25
TOL_TRANS = 0.4
TOL_COSTURA = 0.05
IOU_MIN = 0.6
TOL_Y = 0.05
TOL_BROLL = 2.0
TOL_APERTURA = 0.4
MIN_KW_MANOS = 0.5      # fraccion de palabras clave (objeto+accion) de la verdad que debe estar en el desc del sistema

# 02-10 (esquema v2): PRIMERA metrica = recall de limites de plano. Los vocabularios viejos (verdad v1, Gemma/Qwen/Gemini)
# se pasan al nuevo con `esquema_referencia.normalizar`; un valor que sigue fuera de lista = ERROR DE FORMATO (metrica
# `formato`), no fallo: se excluye de la metrica del campo. `ap_*` (aperturas del plano que entra) van separadas de
# `trans_*` (luz / barra_luz / disolvencia, que modifican los DOS planos).
METRICAS = ["cortes_R", "cortes_P", "composicion", "quien", "costura", "caja", "medio", "bn", "tipo", "manos_desc",
            "ap_R", "ap_P", "ap_tipo", "trans_P", "trans_R", "trans_tipo", "overlays", "overlays_P",
            "sub_estilo", "sub_y", "sub_fija", "musica", "estructura", "formato"]
DEN = {  # que cuenta el denominador de cada metrica
    "cortes_R": "cortes (limites de plano) de la verdad", "cortes_P": "cortes detectados por el sistema",
    "composicion": "planos de la verdad", "quien": "planos de la verdad", "costura": "planos de la verdad con costura",
    "caja": "planos de la verdad con caja", "medio": "planos de la verdad con medio", "bn": "planos de la verdad con bn",
    "tipo": "planos de la verdad (valor valido del sistema)", "manos_desc": "planos `manos` de la verdad",
    "ap_R": "aperturas/salidas no secas de la verdad", "ap_P": "aperturas/salidas no secas del sistema",
    "ap_tipo": "aperturas emparejadas", "trans_R": "transiciones de la verdad", "trans_P": "transiciones del sistema",
    "trans_tipo": "transiciones de la verdad", "overlays": "overlays de la verdad",
    "overlays_P": "overlays del sistema (sin los que son texto_insert de la verdad)",
    "sub_estilo": "1 por referencia con subtitulo", "sub_y": "idem", "sub_fija": "idem", "musica": "1 por referencia",
    "estructura": "1 por referencia", "formato": "elementos del sistema (planos+transiciones+overlays) sin valor fuera de lista"}

# `tipo` (02-10): tipo_imagen en 8 clases VISUALES (el modelo no ve si la persona de un plano habla: persona_muda y habla_a_camara
# son la misma clase «persona»; selfie y selfie_espejo, «selfie»; endcard = «placa»), igual que `banco_c_comun.A_VISUAL`.
A_VISUAL = {"3d": "3d", "2d": "2d", "selfie": "selfie", "selfie_espejo": "selfie", "pov": "pov", "producto": "producto",
            "endcard": "placa", "persona_muda": "persona", "habla_a_camara": "persona", "otro": "otro"}


def cargar(path):
    try:
        with open(path, encoding="utf8") as f:
            return json.load(f)
    except Exception as e:  # noqa: BLE001
        print(f"JSON invalido: {path}: {e}", file=sys.stderr)
        sys.exit(2)


def nuevo():
    return {"num": 0, "den": 0, "nm": 0, "fallos": [], "err": []}


def anota(m, ok, nombre, detalle="", err=None):
    m["den"] += 1
    if err is not None:
        m["err"].append(err)
    if ok:
        m["num"] += 1
    else:
        m["fallos"].append(f"{nombre}: {detalle}" if detalle else nombre)


def no_medido(m, nombre):
    m["den"] += 1
    m["nm"] += 1
    m["fallos"].append(f"{nombre}: no medido")


def vacio(v):
    return v is None


def recorta(planos, T):
    out = []
    for p in planos or []:
        if T is not None and p["t0"] >= T:
            continue
        q = dict(p)
        if T is not None:
            q["t1"] = min(p["t1"], T)
        out.append(q)
    return out


def solape(a, b):
    return max(0.0, min(a["t1"], b["t1"]) - max(a["t0"], b["t0"]))


def mejor(p, planos):
    best, bo = None, 0.0
    for q in planos:
        o = solape(p, q)
        if o > bo:
            best, bo = q, o
    return best


def iou(a, b):
    ix = max(0.0, min(a[2], b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[3], b[3]) - max(a[1], b[1]))
    i = ix * iy
    u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i
    return i / u if u > 0 else 0.0


def empareja(a, b, tol):
    """greedy por cercania; devuelve lista de (i, j)."""
    pares = sorted(((abs(x - y), i, j) for i, x in enumerate(a) for j, y in enumerate(b) if abs(x - y) <= tol))
    ua, ub, out = set(), set(), []
    for _, i, j in pares:
        if i in ua or j in ub:
            continue
        ua.add(i)
        ub.add(j)
        out.append((i, j))
    return out


def _sin_tildes(s):
    s = unicodedata.normalize("NFD", (s or "").lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


_STOP = {"close", "manos", "mano", "persona", "con", "sobre", "para", "desde", "hacia", "entre", "una", "uno", "unas", "unos",
         "del", "los", "las", "que", "por", "sin", "dos", "abierta", "frente", "mesa", "fondo"}


def kw_manos(desc):
    """palabras clave (objeto + accion) de un desc de manos: raiz de 5 letras, sin el prefijo ni stopwords."""
    t = _sin_tildes(desc).replace(ESQ.PREFIJO_MANOS, " ")
    out = []
    for w in re.findall(r"[a-z]{4,}", t):
        if w not in _STOP and w[:5] not in out:
            out.append(w[:5])
    return out


def aperturas_de(doc):
    """[(t, tipo, plano_t0)] de apertura/salida NO secas (apertura = efecto del plano que entra o sale)."""
    out = []
    for p in doc.get("planos") or []:
        a = ESQ.apertura_tipo(p.get("apertura"))
        if a not in (None, "seco"):
            out.append((p["t0"], a))
        s = ESQ.apertura_tipo(p.get("salida"))
        if s not in (None, "seco"):
            out.append((p["t1"], s))
    for x in doc.get("aperturas_sueltas") or []:
        out.append((x["t"], x["tipo"]))
    return out


def medir(sis, ver):
    M = {k: nuevo() for k in METRICAS}
    sis_tiene_ap = (sis.get("transiciones") is not None
                    or any("apertura" in p or "salida" in p for p in sis.get("planos") or []))
    sis, _ = ESQ.normalizar(sis)
    ver, _ = ESQ.normalizar(ver)
    # valores de la VERDAD fuera de lista (R69 sin resolver) = `revisar`: fuera del puntaje, no fallos del sistema
    for p in ver.get("planos") or []:
        if p.get("tipo_imagen") not in ESQ.TIPO_IMAGEN:
            p["revisar"] = True
    if ver.get("transiciones") is not None:
        ver["transiciones"] = [x for x in ver["transiciones"] if x.get("tipo") in ESQ.TRANSICION]
    if ver.get("overlays") is not None:
        ver["overlays"] = [o for o in ver["overlays"] if o.get("tipo") in ESQ.OVERLAY_TIPO]
    # errores de formato del sistema: fuera de lista tras mapear. No son fallos de la metrica del campo.
    err_fmt = ESQ.validar(sis)
    n_el = len(sis.get("planos") or []) + len(sis.get("transiciones") or []) + len(sis.get("overlays") or [])
    for x in err_fmt:
        M["formato"]["fallos"].append(x)
    M["formato"]["den"] = n_el
    M["formato"]["num"] = max(0, n_el - len(err_fmt))
    T = ver.get("auditado_hasta_s")
    vp = recorta(ver.get("planos"), T)
    sp = recorta(sis.get("planos"), T)

    # 1 cortes
    vc = [p["t0"] for p in vp[1:]]
    sc = [p["t0"] for p in sp[1:]]
    falsos = ver.get("cortes_falsos_scene") or []
    es_falso = [any(a - 1e-6 <= t <= b + 1e-6 for a, b in falsos) for t in sc]
    sc_ok = [t for t, f in zip(sc, es_falso) if not f]
    pares = empareja(vc, sc_ok, TOL_CORTE)
    for t, f in zip(sc, es_falso):
        if f:
            M["cortes_P"]["den"] += 1
            M["cortes_P"]["fallos"].append(f"corte del sistema {t:.2f}: falso (scene score)")
    ms = {j for _, j in pares}
    for j, t in enumerate(sc_ok):
        anota(M["cortes_P"], j in ms, f"corte sis {t:.2f}", "sin corte real +-0,25 s")
    mv = {i for i, _ in pares}
    for i, t in enumerate(vc):
        anota(M["cortes_R"], i in mv, f"corte real {t:.2f}", "el sistema no lo ve")
    if not sp:
        for m in (M["cortes_P"],):
            m["nm"] = 0

    # 2-4 por plano de la verdad
    for p in vp:
        et = f"{p['t0']:.2f}-{p['t1']:.2f}"
        q = mejor(p, sp)
        for campo, met in (("composicion", "composicion"), ("quien", "quien")):
            if q is None or vacio(q.get(campo)):
                no_medido(M[met], et)
            else:
                anota(M[met], q[campo] == p[campo], et, f"sis={q[campo]} verdad={p[campo]}")
        if p.get("costura") is not None:
            if q is None or vacio(q.get("costura")):
                no_medido(M["costura"], et)
            else:
                e = abs(q["costura"] - p["costura"])
                anota(M["costura"], e <= TOL_COSTURA, et, f"sis={q['costura']} verdad={p['costura']} err={e:.2f}", err=e)
        if p.get("caja") is not None:
            if q is None or vacio(q.get("caja")):
                no_medido(M["caja"], et)
            else:
                v = iou(q["caja"], p["caja"])
                anota(M["caja"], v >= IOU_MIN, et, f"IoU={v:.2f}", err=1 - v)
        for campo in ("medio", "bn"):
            if p.get(campo) is None:
                continue
            if q is None or vacio(q.get(campo)):
                no_medido(M[campo], et)
            else:
                anota(M[campo], q[campo] == p[campo], et, f"sis={q[campo]} verdad={p[campo]}")
        if p.get("tipo_imagen") is not None and not p.get("revisar"):
            if q is None or vacio(q.get("tipo_imagen")):
                no_medido(M["tipo"], et)
            elif ESQ.clase_visual(q["tipo_imagen"]) is None:
                pass    # valor fuera de lista: error de formato (ya contado en `formato`), no fallo
            else:
                a, b = ESQ.clase_visual(q["tipo_imagen"]), ESQ.clase_visual(p["tipo_imagen"])
                anota(M["tipo"], a == b, et, f"sis={q['tipo_imagen']} verdad={p['tipo_imagen']}")
        if p.get("tipo_imagen") == "manos" and not p.get("revisar"):
            kw = kw_manos(p.get("desc"))
            if q is None or vacio(q.get("desc")):
                no_medido(M["manos_desc"], et)
            elif kw:
                t = _sin_tildes(q["desc"])
                hit = [k for k in kw if k in t]
                anota(M["manos_desc"], len(hit) / len(kw) >= MIN_KW_MANOS, et,
                      f"palabras clave {len(hit)}/{len(kw)} ({'/'.join(kw)}); sis={str(q['desc'])[:50]}")

    # 5 transiciones
    # 4b aperturas (efecto que solo modifica al plano que entra/sale) — aparte de las transiciones
    va = [x for x in aperturas_de(ver) if T is None or x[0] <= T]
    sa = [x for x in aperturas_de(sis) if T is None or x[0] <= T]
    if not sis_tiene_ap:
        for t, k in va:
            no_medido(M["ap_R"], f"{t:.2f} {k}")
            no_medido(M["ap_tipo"], f"{t:.2f} {k}")
    else:
        pa = empareja([x[0] for x in va], [x[0] for x in sa], TOL_APERTURA)
        mv, ms = {i for i, _ in pa}, {j for _, j in pa}
        for i, (t, k) in enumerate(va):
            anota(M["ap_R"], i in mv, f"apertura real {t:.2f} {k}", "el sistema no la ve")
        for j, (t, k) in enumerate(sa):
            anota(M["ap_P"], j in ms, f"apertura sis {t:.2f} {k}", "no existe en la verdad")
        for i, j in pa:
            anota(M["ap_tipo"], sa[j][1] == va[i][1], f"apertura {va[i][0]:.2f}", f"sis={sa[j][1]} verdad={va[i][1]}")
        for i, (t, k) in enumerate(va):
            if i not in mv:
                M["ap_tipo"]["den"] += 1
                M["ap_tipo"]["fallos"].append(f"apertura {t:.2f}: no detectada")

    vt = [x for x in (ver.get("transiciones") or []) if T is None or x["t"] <= T]
    st_raw = sis.get("transiciones")
    if st_raw is not None:   # tipos fuera de lista = error de formato, no transicion fallada
        st_raw = [x for x in st_raw if x.get("tipo") in ESQ.TRANSICION]
    if st_raw is None:
        for x in vt:
            no_medido(M["trans_R"], f"{x['t']:.2f} {x['tipo']}")
            no_medido(M["trans_tipo"], f"{x['t']:.2f} {x['tipo']}")
    else:
        st = [x for x in st_raw if T is None or x["t"] <= T]
        pares = empareja([x["t"] for x in vt], [x["t"] for x in st], TOL_TRANS)
        mv = {i for i, _ in pares}
        ms = {j for _, j in pares}
        for j, x in enumerate(st):
            anota(M["trans_P"], j in ms, f"trans sis {x['t']:.2f} {x['tipo']}", "no existe en la verdad")
        for i, x in enumerate(vt):
            anota(M["trans_R"], i in mv, f"trans real {x['t']:.2f} {x['tipo']}", "el sistema no la ve")
        for i, j in pares:
            anota(M["trans_tipo"], st[j]["tipo"] == vt[i]["tipo"], f"trans {vt[i]['t']:.2f}",
                  f"sis={st[j]['tipo']} verdad={vt[i]['tipo']}")
        for i, x in enumerate(vt):
            if i not in mv:
                M["trans_tipo"]["den"] += 1
                M["trans_tipo"]["fallos"].append(f"trans {x['t']:.2f}: no detectada")

    # 6 overlays
    vo = [o for o in (ver.get("overlays") or []) if T is None or o["t0"] < T]
    so_raw = sis.get("overlays")
    for o in vo:
        et = f"{o['t0']:.2f}-{o['t1']:.2f} {o['tipo']}"
        if so_raw is None:
            no_medido(M["overlays"], et)
            continue
        c = [s for s in so_raw if solape(o, s) > 0]
        if not c:
            anota(M["overlays"], False, et, "el sistema no lo ve")
        else:
            anota(M["overlays"], any(s.get("tipo") == o["tipo"] for s in c), et,
                  f"visto pero tipo sis={[s.get('tipo') for s in c]}")

    # 6b overlays: precision (emparejo 1 a 1: tres rotulos iguales al mismo tiempo no valen por tres)
    if so_raw is not None:
        # el texto que entra y sale con su insert (texto_insert de la verdad) no es overlay: no cuenta como falso del sistema
        tins = [{"t0": ti["t0"] - 0.3, "t1": ti["t1"] + 0.3} for p in vp for ti in p.get("texto_insert") or []]
        sov = [s for s in so_raw if (T is None or s["t0"] < T) and not any(solape(s, w) > 0 for w in tins)]
        cand = sorted(((-solape(o, s), i, j) for i, o in enumerate(vo) for j, s in enumerate(sov)
                       if solape(o, s) > 0 and s.get("tipo") == o["tipo"]))
        uo, us = set(), set()
        for _, i, j in cand:
            if i in uo or j in us:
                continue
            uo.add(i)
            us.add(j)
        for j, s in enumerate(sov):
            anota(M["overlays_P"], j in us, f"overlay sis {s['t0']:.2f}-{s['t1']:.2f} {s.get('tipo')}",
                  "sin overlay de la verdad (mismo tipo, solape)")

    # 7 subtitulo
    vs, ss = ver.get("subtitulo") or {}, sis.get("subtitulo")
    if vs.get("hay"):
        if not ss or vacio(ss.get("estilo")):
            no_medido(M["sub_estilo"], "subtitulo")
        else:
            anota(M["sub_estilo"], ss["estilo"] == vs["estilo"], "subtitulo", f"sis={ss['estilo']} verdad={vs['estilo']}")
        if vs.get("y_centro") is not None:
            if not ss or vacio(ss.get("y_centro")):
                no_medido(M["sub_y"], "subtitulo")
            else:
                e = abs(ss["y_centro"] - vs["y_centro"])
                anota(M["sub_y"], e <= TOL_Y, "subtitulo", f"sis={ss['y_centro']} verdad={vs['y_centro']}", err=e)
        if vs.get("altura_fija") is not None:
            if not ss or vacio(ss.get("altura_fija")):
                no_medido(M["sub_fija"], "subtitulo")
            else:
                anota(M["sub_fija"], ss["altura_fija"] == vs["altura_fija"], "subtitulo",
                      f"sis={ss['altura_fija']} verdad={vs['altura_fija']}")

    # 8 musica / estructura
    if ver.get("musica") is not None:
        if vacio(sis.get("musica")):
            no_medido(M["musica"], "musica")
        else:
            anota(M["musica"], sis["musica"] == ver["musica"], "musica", f"sis={sis['musica']} verdad={ver['musica']}")
    ve, se = ver.get("estructura") or {}, sis.get("estructura") or {}
    if ve.get("broll_hasta_s") is not None:
        if vacio(se.get("broll_hasta_s")):
            no_medido(M["estructura"], "broll_hasta_s")
        else:
            e = abs(se["broll_hasta_s"] - ve["broll_hasta_s"])
            anota(M["estructura"], e <= TOL_BROLL, "broll_hasta_s", f"sis={se['broll_hasta_s']} verdad={ve['broll_hasta_s']}", err=e)
    return M


def celda(m):
    if m["den"] == 0:
        return "-"
    s = f"{m['num']}/{m['den']}"
    if m["nm"]:
        s += f" nm{m['nm']}"
    return s


def suma(Ms):
    tot = {k: nuevo() for k in METRICAS}
    for M in Ms:
        for k in METRICAS:
            for c in ("num", "den", "nm"):
                tot[k][c] += M[k][c]
            tot[k]["err"] += M[k]["err"]
    return tot


def tabla(res):
    refs = list(res)
    tot = suma(res.values())
    ancho = 11
    lineas = ["metrica".ljust(13) + "".join(r[-7:].rjust(ancho) for r in refs) + "TOTAL".rjust(ancho + 4) + "  pct"]
    for k in METRICAS:
        fila = k.ljust(13) + "".join(celda(res[r][k]).rjust(ancho) for r in refs) + celda(tot[k]).rjust(ancho + 4)
        t = tot[k]
        fila += f"  {100 * t['num'] / t['den']:.0f}%" if t["den"] else "   -"
        if t["err"] and k in ("costura", "sub_y", "estructura"):
            fila += f"  (err medio {sum(t['err']) / len(t['err']):.2f})"
        lineas.append(fila)
    lineas.append("nm = NO MEDIDO (el sistema no trae el campo; cuenta como fallo). `formato` = valores fuera de lista (no son fallos).")
    lineas.append("denominadores: " + " · ".join(f"{k}={DEN[k]}" for k in METRICAS if tot[k]["den"]))
    return "\n".join(lineas), tot


def detalle(M, tope=12):
    out = []
    for k in METRICAS:
        f = M[k]["fallos"]
        if f:
            out.append(f"  [{k}] {len(f)} fallos" + ("" if len(f) <= tope else f" (primeros {tope})"))
            out += [f"      - {x}" for x in f[:tope]]
    return "\n".join(out)


JUEZ_R69 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "analisis", "verdad-referencias", "_juez", "juez_R69.json")


def aplicar_juez(ver, items):
    """Verdad R69 con los valores del juez local (`juez_verdad_local.py`) donde estado=resuelto; `revisar` queda fuera del puntaje."""
    v = json.loads(json.dumps(ver))
    for it in (items or {}).get("planos", []):
        p = next((p for p in v["planos"] if abs(p["t0"] - it["t"]) < 0.05), None)
        if p is None:
            continue
        if it["estado"] == "resuelto":
            p["tipo_imagen"], p["fuente"], p["confianza"] = it["valor"], it["fuente"], it["confianza"]
            p.pop("revisar", None)
        else:
            p["tipo_imagen"], p["revisar"] = "revisar", True
    for campo, lst, clave in (("overlays", "overlays", "t0"), ("transiciones", "transiciones", "t")):
        for it in (items or {}).get(lst, []):
            x = next((x for x in v.get(campo) or [] if abs(x[clave] - it["t"]) < 0.05), None)
            if x is None:
                continue
            x["tipo"] = it["valor"] if it["estado"] == "resuelto" else "revisar"
    return v


def main(argv):
    args =[a for a in argv if not a.startswith("--")]
    jout = argv[argv.index("--json") + 1] if "--json" in argv else None
    if jout in args:
        args.remove(jout)
    res, res_juez = {}, {}
    if "--carpetas" in argv:
        ds, dv = args[0], args[1]
        # La verdad se llama `R68-jj1.json`; `analizar_referencias.py` deja `jj1.json` (el nombre del video):
        # se acepta tambien el nombre sin el prefijo `<TANDA>-` (02-10).
        faltan = []
        for fn in sorted(os.listdir(dv)):
            if not fn.endswith(".json"):
                continue
            if fn.startswith("R69") and "--incluir-control" not in argv:
                continue   # R69 = control ciego: se puntua UNA sola vez y a proposito (--incluir-control)
            ps = next((p for p in (os.path.join(ds, fn), os.path.join(ds, fn.split("-", 1)[-1]))
                       if os.path.exists(p)), None)
            if ps is None:
                faltan.append(fn)
                continue
            res[fn[:-5]] = medir(cargar(ps), cargar(os.path.join(dv, fn)))
            if fn.startswith("R69") and os.path.exists(JUEZ_R69):
                items = cargar(JUEZ_R69).get(fn[:-5])
                res_juez[fn[:-5]] = medir(cargar(ps), aplicar_juez(cargar(os.path.join(dv, fn)), items))
        if faltan:
            print(f"(sin sistema para {len(faltan)} de la verdad: {', '.join(faltan[:8])})")
    else:
        sis, ver = cargar(args[0]), cargar(args[1])
        res[ver.get("ref", "ref")] = medir(sis, ver)
    txt, tot = tabla(res)
    print(txt)
    if res_juez:   # R69 de dos formas: sin y con los valores del juez local (fuente `juez_local_qwen3vl`)
        sin = {r: M for r, M in res.items() if r.startswith("R69")}
        print("\n=== R69 SIN los valores del juez (lo no decidido queda `revisar`, fuera del puntaje)")
        print(tabla(sin)[0])
        print("\n=== R69 CON los valores del juez local (solo clases con acierto >= 90 % en R68)")
        print(tabla(res_juez)[0])
    if "--carpetas" not in argv:
        print(detalle(next(iter(res.values()))))
    if jout:
        vol = {r: {k: {c: M[k][c] for c in ("num", "den", "nm", "fallos")} for k in METRICAS} for r, M in res.items()}
        vol["TOTAL"] = {k: {c: tot[k][c] for c in ("num", "den", "nm")} for k in METRICAS}
        with open(jout, "w", encoding="utf8") as f:
            json.dump(vol, f, ensure_ascii=False, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
