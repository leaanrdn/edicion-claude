"""eventos_vs_verdad.py - mide la salida de fusionar_eventos.py contra la VERDAD auditada (solo numeros).

Uso (PYTHONUTF8=1, `.venv-voz/Scripts/python.exe`):
    python scripts/verificar/eventos_vs_verdad.py <dir_E> <dir_verdad> <dir_ocr_completo> [--json salida.json]
        dir_E             `_paso-E/` (salida de fusionar_eventos.py; trae `eventos` dentro de cada JSON)
        dir_verdad        analisis/verdad-referencias (R68-jjN.json; solo los R68, R69 NO se abre)
        dir_ocr_completo  `_paso-A/_ocr/` (OCR a 2 cuadros/s cacheado: jjN.json)
Imprime:
  (ii)  elementos: EMPAREJAMIENTO 1 A 1 y con TIPO (overlay / insert / pip): recall y precision por tipo, error de t0 / t1, perdidos y falsos
        (un elemento del sistema empareja a lo sumo uno de la verdad; antes era muchos-a-uno y el recall salia inflado)
  (iii) textos CON TIEMPO: una pista del OCR completo (sin subtitulo) cuenta como leida solo si el sistema leyo ese texto DENTRO de su intervalo
        (+-0,6 s); tambien se imprime la cifra sin tiempo (la vieja) para ver cuanto inflaba
  (iv)  movimiento -> medio contra la verdad (matriz); planos cortos (< 0,9 s) y 3D que gira (por DATOS de la verdad: tipo_imagen 3d + medio video),
        nunca por nombre de video ni por tiempo
  (v)   transiciones: cada limite de plano de la verdad (seco o gradual segun `transiciones[]`) contra la salida medida del plano
  (vi)  reloj por etapa y cuadros de OCR contra el OCR completo
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eventos_video as ev  # noqa: E402

tev = ev.tev
TOL_EL = 0.5
SOLAPE_MIN = 0.3
RATIO_TXT = 0.7
TOL_TXT_T = 0.6          # un texto leido cuenta si cae a <= esto del intervalo de su pista
PLANO_CORTO = 0.9
TOL_TRANS = 0.5
CLASE = {"globo": "overlay", "sello": "overlay", "flecha": "overlay", "circulo": "overlay", "rotulo": "overlay", "overlay": "overlay",
         "insert": "insert", "pip": "pip"}


def cargar(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def elementos_verdad(v):
    """overlays + planos insert/pip de la verdad (los pip contiguos son UN elemento); solo antes de auditado_hasta_s."""
    T = v.get("auditado_hasta_s") or 1e9
    out = []
    for o in v.get("overlays") or []:
        if o["t0"] < T:
            out.append({"t0": o["t0"], "t1": o["t1"], "tipo": o["tipo"], "clase": CLASE.get(o["tipo"], "overlay"), "texto": o.get("texto")})
    pips = []
    for p in v["planos"]:
        if p["t0"] >= T:
            continue
        if p["composicion"] == "insert":
            out.append({"t0": p["t0"], "t1": min(p["t1"], T), "tipo": "insert", "clase": "insert", "texto": None})
        elif p["composicion"] == "pip":
            if pips and abs(pips[-1]["t1"] - p["t0"]) < 0.05:
                pips[-1]["t1"] = p["t1"]
            else:
                pips.append({"t0": p["t0"], "t1": p["t1"], "tipo": "pip", "clase": "pip", "texto": None})
    return out + pips


def solape(a, b):
    return max(0.0, min(a["t1"], b["t1"]) - max(a["t0"], b["t0"]))


def emparejar(ver, sis):
    """Asignacion 1 a 1 por solape decreciente entre elementos del MISMO tipo (overlay / insert / pip). -> {i_verdad: j_sistema}."""
    pares = sorted(((solape(o, e), i, j) for i, o in enumerate(ver) for j, e in enumerate(sis)
                    if o["clase"] == e["tipo"] and solape(o, e) >= SOLAPE_MIN), reverse=True)
    uv, us, asig = set(), set(), {}
    for _, i, j in pares:
        if i in uv or j in us:
            continue
        uv.add(i)
        us.add(j)
        asig[i] = j
    return asig


def chequeo_elementos(E, v):
    T = v.get("auditado_hasta_s") or 1e9
    sis = [e for e in E["eventos"]["elementos"] if e["t0"] < T]
    ver = elementos_verdad(v)
    asig = emparejar(ver, sis)
    r = {"verdad": len(ver), "sistema": len(sis), "emparejados": len(asig), "entrada_ok": 0, "salida_ok": 0, "err_t0": [], "err_t1": [], "perdidos": [],
         "falsos": [], "por_tipo": {}}
    for c in ("overlay", "insert", "pip"):
        r["por_tipo"][c] = {"verdad": sum(1 for o in ver if o["clase"] == c), "sistema": sum(1 for e in sis if e["tipo"] == c), "emparejados": 0,
                            "entrada_ok": 0, "salida_ok": 0}
    for i, o in enumerate(ver):
        if i not in asig:
            r["perdidos"].append(f"{o['t0']}-{o['t1']} {o['tipo']}")
            continue
        e = sis[asig[i]]
        e0, e1 = abs(e["t0"] - o["t0"]), abs(e["t1"] - min(o["t1"], T))
        r["err_t0"].append(e0)
        r["err_t1"].append(e1)
        r["entrada_ok"] += e0 <= TOL_EL
        r["salida_ok"] += e1 <= TOL_EL
        pt = r["por_tipo"][o["clase"]]
        pt["emparejados"] += 1
        pt["entrada_ok"] += e0 <= TOL_EL
        pt["salida_ok"] += e1 <= TOL_EL
    usados = set(asig.values())
    for j, e in enumerate(sis):
        if j not in usados:
            r["falsos"].append(f"{e['t0']}-{e['t1']} {e['tipo']} {e.get('fuente', '')} {[t['texto'][:16] for t in e.get('textos', [])][:2]}")
    return r


def observaciones_sistema(E):
    """Todo texto que leyeron los eventos CON su tiempo: [(texto, t)] sin el subtitulo. Usa `eventos.textos` si existe; si no, el OCR de un
    cuadro por plano + el de los elementos (JSON de la version anterior)."""
    ev_ = E["eventos"]
    if ev_.get("textos"):
        return [(t["texto"], t["t"]) for t in ev_["textos"]]
    sub = E["subtitulo"]
    subd = {"hay": bool(sub.get("hay")), "h_letra": ev_["subtitulo"].get("h_letra"), "y_centro": sub.get("y_centro")}
    out = []
    for b in tev.a_bloques(ev_.get("_lineas_ocr") or []):
        if tev.texto_valido(b["txt"]) and not (subd["hay"] and subd["h_letra"] and ev._es_del_subtitulo(b, subd)):
            out.append((b["txt"], b["t"]))
    for e in ev_["elementos"]:
        out += [(t["texto"], t.get("t", e["t0"])) for t in e.get("textos", [])]
    return out


def pistas_completas(ocr, E):
    """Pistas de texto (>= 2 observaciones a 2 cuadros/s) del OCR completo que NO son subtitulo."""
    ev_sub = E["eventos"]["subtitulo"]
    subd = {"hay": bool(ev_sub.get("hay")), "h_letra": ev_sub.get("h_letra"), "y_centro": ev_sub.get("y_centro")}
    bl = [b for b in tev.a_bloques(ocr["lineas"]) if tev.texto_valido(b["txt"])
          and not (subd["hay"] and ev._es_del_subtitulo(b, subd, E["eventos"].get("bandas_subtitulo")))]
    tracks = tev.a_tracks(bl, 0.5)
    return [t for t in tracks if t["n"] >= 2]


def chequeo_textos(E, ocr, v):
    obs = observaciones_sistema(E)
    pistas = pistas_completas(ocr, E)
    T = v.get("auditado_hasta_s") or 1e9
    pistas = [p for p in pistas if p["t0"] < T]
    en_tiempo = lambda p, m, t: ev.difflib_ratio(p["texto"], m) >= RATIO_TXT and p["t0"] - TOL_TXT_T <= t <= p["t1"] + TOL_TXT_T
    perd = [p for p in pistas if not any(en_tiempo(p, m, t) for m, t in obs)]
    perd_sin_t = [p for p in pistas if not any(ev.difflib_ratio(p["texto"], m) >= RATIO_TXT for m, _ in obs)]
    vt = [o for o in (v.get("overlays") or []) if o.get("texto") and o["t0"] < T]
    perd_v = [o["texto"] for o in vt if not any(ev.difflib_ratio(o["texto"], m) >= 0.6 and o["t0"] - TOL_TXT_T <= t <= o["t1"] + TOL_TXT_T for m, t in obs)]
    return {"pistas_ocr_completo": len(pistas), "perdidas": len(perd), "perdidas_sin_tiempo": len(perd_sin_t),
            "perdidas_lista": [f"{p['t0']:.1f}-{p['t1']:.1f} {p['texto'][:22]}" for p in perd][:12],
            "verdad_textos": len(vt), "verdad_perdidos": perd_v}


def pares_planos(E, v):
    """(plano del sistema con mayor solape, plano de la verdad) por cada plano de la verdad (el sistema puede tener otro numero)."""
    out = []
    for q in v["planos"]:
        c = [(solape(q, p), p) for p in E["planos"]]
        s, p = max(c, key=lambda x: x[0]) if c else (0, None)
        if p is not None and s > 0:
            out.append((p, q))
    return out


def chequeo_medio(E, v):
    T = v.get("auditado_hasta_s") or 1e9
    M = {}
    det = []
    cortos, giran = [], []
    for p, q in pares_planos(E, v):
        if q["t0"] >= T:
            continue
        if q.get("medio") is not None:
            got = p.get("medio")
            M[(q["medio"], got)] = M.get((q["medio"], got), 0) + 1
            if got != q["medio"]:
                det.append(f"{q['t0']}-{q['t1']} verdad={q['medio']} sis={got} mov={p.get('movimiento')}")
            if q["t1"] - q["t0"] < PLANO_CORTO:
                cortos.append({"plano": f"{q['t0']}-{q['t1']}", "verdad": q["medio"], "sis": got, "movimiento": p.get("movimiento")})
            if q.get("tipo_imagen") == "3d" and q["medio"] == "video":
                giran.append(p.get("movimiento") == "video")
        else:
            M[("null", p.get("movimiento"))] = M.get(("null", p.get("movimiento")), 0) + 1
    return {"matriz": {f"{k[0]}->{k[1]}": n for k, n in M.items()}, "errores": det, "planos_cortos": cortos,
            "3d_video": f"{sum(giran)}/{len(giran)}"}


def tev_ap(x):
    """¿La verdad trae una apertura / salida NO seca (str o dict)?"""
    t = x.get("tipo") if isinstance(x, dict) else x
    return t not in (None, "seco", "")


def chequeo_transiciones(E, v):
    """Cada limite entre dos planos de la verdad: seco o gradual (hay una transicion de la verdad a <= TOL_TRANS). La salida MEDIDA del plano que
    termina ahi debe decir seco / no-seco. Los planos del sistema son los de la base: sus limites coinciden con los de la verdad."""
    T = v.get("auditado_hasta_s") or 1e9
    tr = [x["t"] for x in v.get("transiciones") or []]
    r = {"secos": 0, "secos_ok": 0, "graduales": 0, "graduales_ok": 0, "secos_mal": [], "graduales_mal": []}
    lims = [x["t1"] for x in v["planos"][:-1]]
    for q in v["planos"][:-1]:
        if q["t1"] >= T:
            continue
        # la transicion es del limite de la verdad MAS CERCANO (03-10: R68-jj3 tiene limites en 6,6 y 7,1 y la barra de luz es del 7,1;
        # con la sola tolerancia el 6,6 contaba como gradual y un sistema que no ve el 7,1 cobraba alli una «transicion»)
        gradual = any(abs(q["t1"] - t) <= TOL_TRANS and min(lims, key=lambda b: abs(b - t)) == q["t1"] for t in tr)
        c = [p for p in E["planos"] if abs(p["t1"] - q["t1"]) <= 0.15]
        if not c:
            continue
        # una transicion marcada (el efecto toca a los dos planos: `transicion` con tipo None) cuenta como gradual
        _t = lambda x: (x or {}).get("tipo") or ("transicion" if (x or {}).get("transicion") else None)
        s = _t(c[0].get("salida"))
        a = None
        sig = [p for p in E["planos"] if abs(p["t0"] - q["t1"]) <= 0.15]
        if sig:
            a = _t(sig[0].get("apertura"))
        # (03-10) una APERTURA / SALIDA que la verdad tambien tiene en ese limite no es una transicion: el corte sigue siendo seco
        q_sig = next((x for x in v["planos"] if abs(x["t0"] - q["t1"]) <= 0.15), {})
        if tev_ap(q.get("salida")) and s != "transicion":
            s = None
        if tev_ap(q_sig.get("apertura")) and a != "transicion":
            a = None
        if gradual:
            r["graduales"] += 1
            if s not in (None, "seco") or a not in (None, "seco"):
                r["graduales_ok"] += 1
            else:
                r["graduales_mal"].append(f"{q['t1']} salida={s} apertura={a}")
        else:
            r["secos"] += 1
            if s in ("seco", None) and a in ("seco", None):
                r["secos_ok"] += 1
            else:
                r["secos_mal"].append(f"{q['t1']} salida={s} apertura={a}")
    return r


def aperturas_rapido(dB, dVid, dV, modulo=None, detalle=False):
    """Solo APERTURAS / SALIDAS (sin OCR, ~2 s por video): mide la pasada 2 de eventos_video sobre los planos de la base y las cuenta como
    sistema_vs_auditoria (ap_R / ap_P / ap_tipo, +-TOL_APERTURA). Para iterar un umbral sin correr fusionar_eventos entero."""
    import sistema_vs_auditoria as SVA
    mod = ev
    if modulo:
        from importlib.machinery import SourceFileLoader
        mod = SourceFileLoader("eventos_video_alt", modulo).load_module()
    tot = {"R": [0, 0], "P": [0, 0], "tipo": [0, 0], "transiciones_marcadas": 0}
    for f in sorted(dV.glob("R68-jj*.json")):
        b = dB / f.name
        vid = dVid / (f.stem + ".mp4")
        if not (b.exists() and vid.exists()):
            continue
        ver = SVA.ESQ.normalizar(cargar(f))[0]
        T = ver.get("auditado_hasta_s")
        planos = cargar(b)["planos"]
        fps, u8 = mod.decodificar(vid)
        med = mod.medir_planos(u8, fps, planos)
        del u8
        sis = {"planos": [dict(p, apertura=m["apertura"], salida=m["salida"]) for p, m in zip(planos, med)]}
        tot["transiciones_marcadas"] += sum(1 for m in med for x in (m["apertura"], m["salida"]) if (x or {}).get("transicion"))
        va = [x for x in SVA.aperturas_de(ver) if T is None or x[0] <= T]
        sa = [x for x in SVA.aperturas_de(sis) if T is None or x[0] <= T]
        pa = SVA.empareja([x[0] for x in va], [x[0] for x in sa], SVA.TOL_APERTURA)
        ok_t = sum(1 for i, j in pa if sa[j][1] == va[i][1])
        for k, num, den in (("R", len(pa), len(va)), ("P", len(pa), len(sa)), ("tipo", ok_t, len(va))):
            tot[k][0] += num
            tot[k][1] += den
        ms = {j for _, j in pa}
        print(f"{f.stem}: R {len(pa)}/{len(va)} P {len(pa)}/{len(sa)} tipo {ok_t}/{len(va)} · verdad {[(round(t, 2), k) for t, k in va]}", flush=True)
        if detalle:
            vt = [x[0] for x in va]
            for p, m in zip(planos, med):
                for cual, t, x in (("apertura", p["t0"], m["apertura"]), ("salida", p["t1"], m["salida"])):
                    x = x or {}
                    real = any(abs(t - v) <= SVA.TOL_APERTURA for v in vt)
                    if (x.get("tipo") not in (None, "seco") or x.get("transicion") or real) and (T is None or t <= T):
                        print(f"    {cual:8s} {t:7.2f} {str(x.get('tipo')):13s} {'VERDAD' if real else '      '} dur={x.get('duracion_s')} "
                              f"senal={x.get('senal')} trans={x.get('transicion')} {x.get('motivo') or ''} {p.get('composicion')}/{p.get('quien')} "
                              f"diag={x.get('diag')}")
    pct = lambda v: f"{v[0]}/{v[1]} ({round(100 * v[0] / v[1]) if v[1] else '-'} %)"
    print(f"TOTAL ap_R {pct(tot['R'])} · ap_P {pct(tot['P'])} · ap_tipo {pct(tot['tipo'])} · limites marcados transicion {tot['transiciones_marcadas']}")
    return tot


def main(argv):
    a = [x for x in argv]
    jout = None
    if "--json" in a:
        i = a.index("--json")
        jout = a[i + 1]
        del a[i:i + 2]
    if "--aperturas" in a:
        a.remove("--aperturas")
        modulo = None
        if "--modulo" in a:
            i = a.index("--modulo")
            modulo = a[i + 1]
            del a[i:i + 2]
        det = "--detalle" in a
        a = [x for x in a if x != "--detalle"]
        aperturas_rapido(*map(Path, a[:3]), modulo=modulo, detalle=det)
        return
    dE, dV, dO = map(Path, a[:3])
    tiempos = cargar(dE / "_tiempos.json") if (dE / "_tiempos.json").exists() else {}
    res = {}
    tot = {"verdad": 0, "entrada_ok": 0, "salida_ok": 0, "falsos": 0, "sistema": 0, "emparejados": 0, "e0": [], "e1": [], "pistas": 0, "perd": 0, "perd_sin_t": 0,
           "por_tipo": {c: {"verdad": 0, "sistema": 0, "emparejados": 0, "entrada_ok": 0, "salida_ok": 0} for c in ("overlay", "insert", "pip")},
           "trans": {"secos": 0, "secos_ok": 0, "graduales": 0, "graduales_ok": 0}}
    for f in sorted(dV.glob("R68-jj*.json")):
        ref = f.stem
        if not (dE / f.name).exists():
            continue
        E, V = cargar(dE / f.name), cargar(f)
        ocr = cargar(dO / (ref.split("-", 1)[1] + ".json"))
        r = {"elementos": chequeo_elementos(E, V), "textos": chequeo_textos(E, ocr, V), "medio": chequeo_medio(E, V), "transiciones": chequeo_transiciones(E, V)}
        T = tiempos.get(ref, {})
        n_ocr_completo = len({l["t"] for l in ocr["lineas"]})
        r["reloj"] = {"etapas_s": {k: v for k, v in T.items() if k.endswith("_s")}, "dur_video_s": T.get("dur_video_s"),
                      "cuadros_ocr_eventos": E["eventos"].get("_ocr_cuadros", 0) + E["eventos"].get("_ocr_cuadros_elementos", 0),
                      "cuadros_ocr_completo": n_ocr_completo, "seg_ocr_completo": round(ocr.get("seg", 0), 1)}
        res[ref] = r
        el = r["elementos"]
        for k in ("verdad", "entrada_ok", "salida_ok", "sistema", "emparejados"):
            tot[k] += el[k]
        tot["falsos"] += len(el["falsos"])
        tot["e0"] += el["err_t0"]
        tot["e1"] += el["err_t1"]
        for c, d in el["por_tipo"].items():
            for k in d:
                tot["por_tipo"][c][k] += d[k]
        tx = r["textos"]
        tot["pistas"] += tx["pistas_ocr_completo"]
        tot["perd"] += tx["perdidas"]
        tot["perd_sin_t"] += tx["perdidas_sin_tiempo"]
        for k in ("secos", "secos_ok", "graduales", "graduales_ok"):
            tot["trans"][k] += r["transiciones"][k]
        print(f"== {ref}")
        print(f"  (ii) elementos 1:1 verdad={el['verdad']} sis={el['sistema']} emparejados={el['emparejados']} entrada_ok={el['entrada_ok']} salida_ok={el['salida_ok']} "
              f"err_t0={[round(x, 2) for x in el['err_t0']]} err_t1={[round(x, 2) for x in el['err_t1']]}")
        if el["perdidos"]:
            print(f"       perdidos: {el['perdidos']}")
        if el["falsos"]:
            print(f"       falsos ({len(el['falsos'])}): {el['falsos'][:6]}")
        print(f"  (iii) pistas OCR completo={tx['pistas_ocr_completo']} perdidas EN SU TIEMPO={tx['perdidas']} (sin tiempo={tx['perdidas_sin_tiempo']}) | verdad textos={tx['verdad_textos']} perdidos={tx['verdad_perdidos']}")
        if tx["perdidas_lista"]:
            print(f"       {tx['perdidas_lista'][:6]}")
        md = r["medio"]
        print(f"  (iv) medio {md['matriz']} errores={md['errores'][:4]} | cortos={len(md['planos_cortos'])} 3d_video={md['3d_video']}")
        for x in md["planos_cortos"][:4]:
            print(f"       corto {x}")
        tr = r["transiciones"]
        print(f"  (v) limites: secos {tr['secos_ok']}/{tr['secos']} graduales {tr['graduales_ok']}/{tr['graduales']} {tr['secos_mal'][:3]} {tr['graduales_mal'][:3]}")
        rl = r["reloj"]
        print(f"  (vi) reloj {rl['etapas_s']} · OCR cuadros eventos={rl['cuadros_ocr_eventos']} vs completo={rl['cuadros_ocr_completo']} "
              f"(OCR completo {rl['seg_ocr_completo']} s)")
    m = lambda l: round(sum(l) / len(l), 2) if l else None
    print(f"TOTAL elementos 1:1: verdad={tot['verdad']} sis={tot['sistema']} emparejados={tot['emparejados']} entrada_ok={tot['entrada_ok']} salida_ok={tot['salida_ok']} "
          f"err medio t0={m(tot['e0'])} t1={m(tot['e1'])} falsos={tot['falsos']}")
    for c, d in tot["por_tipo"].items():
        R = f"{d['emparejados']}/{d['verdad']}" if d["verdad"] else "-"
        P = f"{d['emparejados']}/{d['sistema']}" if d["sistema"] else "-"
        print(f"   {c:8s} recall={R} precision={P} entrada_ok={d['entrada_ok']} salida_ok={d['salida_ok']}")
    print(f"TOTAL textos: pistas={tot['pistas']} perdidas en su tiempo={tot['perd']} ({tot['perd_sin_t']} sin mirar el tiempo) | "
          f"limites: secos {tot['trans']['secos_ok']}/{tot['trans']['secos']} graduales {tot['trans']['graduales_ok']}/{tot['trans']['graduales']}")
    if jout:
        Path(jout).write_text(json.dumps({"por_ref": res, "total": {k: v for k, v in tot.items() if k not in ("e0", "e1")}},
                                         ensure_ascii=False, indent=1, default=ev._json_np), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
