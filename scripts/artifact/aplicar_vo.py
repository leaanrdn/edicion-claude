# -*- coding: utf-8 -*-
"""aplicar_vo.py — V20b APLICADOR del MODO VO del editor de retoques (11-10): vuelve los `cambios` de una pieza «VO sobre b-roll»
(`<proy>/<p>/storyboard.json` + `titulos_marca.json`) a SU ORIGEN. Lo llama `aplicar_editor.py` solo cuando la pieza es VO
(`cambios.vo` o `Downloads/_EDITOR/<T>-<p>.json` con `vo:true`); las piezas a-roll no pasan por acá.

    python scripts/artifact/aplicar_editor.py <T> <p> <cambios.json> [--seco] [--sin-render] [--sin-entregar]
        [--exportado <T-p.json>]  (default Downloads/_EDITOR/<T>-<p>.json: lo que la página mostró)  [--sin-reexportar]

Contrato de lo exportado: docstring de `vo_editor.py`. Tabla cambio → origen:
  beat b<i> clip            → storyboard.beats[i].clip (+ se quita `in`: el motor elige la entrada)   · `in` movido → beats[i].in
  beat b<i> borde t0/t1     → storyboard.beats[i].t (= tiempo de la VOZ original: se deshace la poda de silencios con timeline.removed)
  música archivo / vol_db   → storyboard.music / music_lufs (= −14 + vol_db)
  ins<k> caja / tiempos / clip / entrada(asienta|corte) → titulos_marca.insert[k] lado·cy·cx / t0·t1 / clip·in / t_ent·apertura
  logo<k> caja / tiempos    → titulos_marca.logo[k] ancho·cy·cx / t0·t1
  cartel t<k>l<r> texto, color y fuente por palabra → titulos[k].lineas[r].partes (hex "#RRGGBB" OK) · fs → lineas[r].escala (×)
                    x,y → lineas[r].dx,dy (px) · desde → lineas[r].ret (y titulos[k].t0) · hasta → titulos[k].t1
                    entrada (izq/der/abajo/arriba ← izquierda/derecha/sube/fundido) → lineas[r].dir · ms → titulos[k].t_ent · salida ms → salida
  sub: color de una palabra → subs.colores_palabra[norm(palabra)] (afecta TODAS las apariciones; blanco = quitar)
       subs_pos (una sola altura para toda la pieza) → subs.base_y (= y + 34) · escala / sub_estilo.fs → subs.size
  quitar ins<k> / logo<k> / línea de título → se borra de la config.
Lo que NO vuelve se AVISA con «!! no soportado» (nunca se ignora en silencio). Ruta mínima: sólo marca → `titulos_marca.py` sobre
`edit/av_nosubs.mp4`; beats/música → `editar.py --desde build --hasta qa_build` + marca. Salida = el siguiente `edit/vN.mp4` (nunca
pisa uno); respaldo de storyboard / titulos_marca / master_palabras.ass en `edit/_backup-editor/<stamp>/`.
"""
import copy
import difflib
import json
import re
import shutil
import subprocess
import sys
import time
import unicodedata
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
BANCO = DL / "BANCO CLIPS MENTRA LABS"
PY = r"C:/Program Files/Python312/python.exe"
PYV = str(EDIC / ".venv-voz" / "Scripts" / "python.exe")
sys.path.insert(0, str(EDIC / "scripts"))
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402

TOL = 0.011
K_TOP = 1.34                      # = vo_editor.CAJA_TOP_K
ENT_INV = {"izquierda": "izq", "derecha": "der", "sube": "abajo", "baja": "arriba", "fundido": "arriba"}   # inversa de vo_editor.ENTRADA (V21: «baja» = viene de arriba; «fundido» no existe en la marca: se aproxima con «baja»)
SAL_INV = {"sube": "arriba", "baja": "abajo", "izquierda": "izq", "derecha": "der"}                         # inversa de vo_editor.SALIDA (V21): hacia dónde SE VA la línea
DORADO, BLANCO = "#C1914C", "#E8EDF5"
NOMBRE_COLOR = {"dorado": DORADO, "amarillo": "#FFFF00", "blanco": None}
FONT_CLASE = {"RedHatDisplay.ttf": "rh", "InstrumentSerif-Italic.ttf": "serif", "InstrumentSerif-Regular.ttf": "serifR"}


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def _j(p, d=None):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return d


def norm(s):
    s = unicodedata.normalize("NFD", str(s).lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def es_vo(T, p, C, exportado=None):
    if C.get("vo"):
        return True
    f = Path(exportado) if exportado else DL / "_EDITOR" / f"{T}-{p}.json"
    return bool((_j(f, {}) or {}).get("vo"))


def src_de_out(removed, t):
    """tiempo de SALIDA (sin silencios) → tiempo de la VOZ original (suma lo podado antes)."""
    s = float(t)
    for a, b in sorted(removed or []):
        if s >= a - 1e-9:
            s += b - a
    return s


def _clip_abs(banco):
    return (BANCO / banco).as_posix()


def _diff(nombre, viejo, nuevo):
    a = json.dumps(viejo, ensure_ascii=False, indent=1).splitlines()
    b = json.dumps(nuevo, ensure_ascii=False, indent=1).splitlines()
    d = list(difflib.unified_diff(a, b, nombre, nombre + " (nuevo)", n=1, lineterm=""))
    n = sum(1 for x in d if x.startswith(("+", "-")) and not x.startswith(("+++", "---")))
    print(f"--- {nombre}: {n} líneas cambian")
    for x in d[:90]:
        print("   " + x)
    if len(d) > 90:
        print(f"   … {len(d) - 90} líneas más")


def _ent_igual(a, b):
    a, b = a or {"tipo": "corte"}, b or {"tipo": "corte"}
    return a.get("tipo") == b.get("tipo") and (a.get("ms") or 0) == (b.get("ms") or 0)


def _pal_n(pal):
    return [(str(e.get("w")), str(e.get("color") or "").upper(), e.get("font") or "", round(float(e.get("escala") or 1), 2)) for e in (pal or [])]


def _estilo_color(c):
    """color de la página (hex o nombre) → valor de la config de marca (None = blanco, 'dorado' o '#RRGGBB')."""
    if c is None:
        return None
    c = str(c)
    if c.lower() in NOMBRE_COLOR:
        c = NOMBRE_COLOR[c.lower()]
        if c is None:
            return None
    c = c.upper()
    return None if c == BLANCO else "dorado" if c == DORADO else c


def _hex_sub(c):
    """color de una palabra del sub (nombre o hex) → '#RRGGBB' | None (= blanco, se quita)."""
    if c is None:
        return None
    c = str(c)
    if c.lower() in NOMBRE_COLOR:
        return NOMBRE_COLOR[c.lower()]
    return c.upper() if c.startswith("#") else None


# ---------------------------------------------------------------- traducción
def traducir(T, p, C, D, sb, cfg, tl, avisos):
    """→ (sb2, cfg2, resumen[]) sin tocar disco. `sb` = storyboard, `cfg` = titulos_marca.json, `tl` = edit/timeline.json."""
    sb2, cfg2 = copy.deepcopy(sb), copy.deepcopy(cfg)
    res = []
    removed = tl.get("removed") or []
    bt = [b["out"] for b in tl["beats"]]
    Db = {b["id"]: b for b in D["broll"]}
    Cb = {b["id"]: b for b in C.get("broll", [])}

    # ---- beats
    for bid in Db:
        if bid not in Cb:
            if Db[bid].get("capa"):
                continue
            avisos.append(f"!! no soportado: quitar el b-roll {bid} (los beats cubren toda la voz: cambialo por otro clip)")
    for bid, b in Cb.items():
        if bid not in Db and not b.get("capa"):
            avisos.append(f"!! no soportado: b-roll nuevo {bid} en una pieza VO (los 16 beats ya cubren la voz: cambiá el clip de uno)")
    beats = sorted([b for b in Db.values() if b.get("beat") is not None and not b.get("capa")], key=lambda b: b["beat"])
    nuevo_t = {}
    for o in beats:
        n = Cb.get(o["id"])
        if not n:
            continue
        i = o["beat"]
        if n.get("modo", "full") != "full":
            avisos.append(f"!! no soportado: {o['id']} como {n['modo']} (en una pieza VO cada beat es b-roll a pantalla completa)")
        for k in ("entrada", "salida"):
            if not _ent_igual(o.get(k), n.get(k)):
                avisos.append(f"!! no soportado: {k} «{(n.get(k) or {}).get('tipo')}» del b-roll {o['id']} (la pieza VO corta en seco entre beats)")
        if n.get("clip") != o.get("clip"):
            rel = n.get("banco")
            if not rel:
                hit = next(iter(BANCO.rglob(n["clip"])), None)
                rel = hit.relative_to(BANCO).as_posix() if hit else None
            if not rel or not (BANCO / rel).exists():
                avisos.append(f"!! no soportado: el clip {n.get('clip')} de {o['id']} no está en el banco")
            else:
                sb2["beats"][i]["clip"] = _clip_abs(rel)
                sb2["beats"][i].pop("in", None)
                # 07-11: espejo / mosaico / reuso_ref «como la ref» eran del clip VIEJO → con otro clip no se heredan
                _fx = [k for k in ("espejo", "mosaico", "mosaico_in", "reuso_ref") if sb2["beats"][i].pop(k, None) is not None]
                res.append(f"beat {i}: clip {o['clip']} → {n['clip']} (sin `in`: el motor elige la entrada)"
                           + (f" · sin {', '.join(_fx)} (eran del clip anterior, «como la ref»)" if _fx else ""))
        elif n.get("in") is not None and o.get("in") is not None and abs(float(n["in"]) - float(o["in"])) > 0.005:
            sb2["beats"][i]["in"] = round(float(n["in"]), 3)
            res.append(f"beat {i}: entrada del clip {o['in']} → {n['in']}")
        if i == 0 and abs(n["t0"] - o["t0"]) > TOL:
            avisos.append("!! no soportado: mover el INICIO del primer b-roll (la pieza arranca en 0)")
        if i == len(beats) - 1 and abs(n["t1"] - o["t1"]) > TOL:
            avisos.append("!! no soportado: mover el FINAL del último b-roll (lo marca el fin de la voz)")
        if i > 0:
            ant = Cb.get(f"b{i - 1}")
            c0 = abs(n["t0"] - o["t0"]) > TOL
            c1 = bool(ant) and abs(ant["t1"] - Db[f"b{i - 1}"]["t1"]) > TOL
            if c0 or c1:
                if c0 and c1 and abs(n["t0"] - ant["t1"]) > TOL:
                    avisos.append(f"!! borde entre b{i - 1} y b{i}: los dos lados cambiaron distinto; se usa el inicio de b{i} ({n['t0']:.2f})")
                nuevo_t[i] = n["t0"] if c0 else ant["t1"]
    for i, t in nuevo_t.items():
        s = round(src_de_out(removed, t), 2)
        res.append(f"beat {i}: borde {bt[i][0]:.3f} → {t:.3f} s (salida) = t {sb['beats'][i]['t']} → {s} (voz)")
        sb2["beats"][i]["t"] = s
    for i, b in enumerate(sb2["beats"]):
        if i and b["t"] <= sb2["beats"][i - 1]["t"] + 0.2:
            avisos.append(f"!! borde del beat {i} deja un b-roll de < 0,2 s")

    # ---- música
    mu, mo = C.get("musica"), D.get("musica") or {}
    if mu and mu.get("archivo") and mu["archivo"] != mo.get("archivo"):
        hit = next(iter((EDIC / "MUSIC").rglob(mu["archivo"])), None)
        if hit:
            sb2["music"] = hit.relative_to(EDIC / "MUSIC").as_posix()
            res.append(f"música: {sb.get('music')} → {sb2['music']}")
        else:
            avisos.append(f"!! no soportado: música «{mu['archivo']}» no está en MUSIC/")
    if mu and mu.get("vol_db") is not None and mo.get("vol_db") is not None and abs(float(mu["vol_db"]) - float(mo["vol_db"])) > 0.05:
        sb2["music_lufs"] = round(-14.0 + float(mu["vol_db"]), 2)
        res.append(f"música: volumen {mo['vol_db']} → {mu['vol_db']} dB sobre la voz (music_lufs {sb2['music_lufs']})")

    # ---- capas insert / logo
    quitar_ins, quitar_logo = [], []
    for bid, o in Db.items():
        if not o.get("capa"):
            continue
        n = Cb.get(bid)
        og = o.get("origen") or {}
        es_logo = "logo" in og
        k = og.get("logo") if es_logo else og.get("insert")
        lista = cfg2.get("logo" if es_logo else "insert") or []
        if n is None:
            (quitar_logo if es_logo else quitar_ins).append(k)
            res.append(f"{bid}: quitado de la config")
            continue
        e = lista[k]
        if n.get("modo", "insert") != "insert":
            avisos.append(f"!! no soportado: {bid} como {n['modo']} (es una capa de marca)")
        c0, c1 = n.get("caja"), o.get("caja")
        if c0 and c1 and max(abs(a - b) for a, b in zip(c0, c1)) > 0.002:
            w, h = (c0[2] - c0[0]) * 1080, (c0[3] - c0[1]) * 1920
            cx, cy = round((c0[0] + c0[2]) / 2 * 1080), round((c0[1] + c0[3]) / 2 * 1920)
            if es_logo:
                e["ancho"] = round(w)
                e["cy"] = cy
                if abs(h - w * (c1[3] - c1[1]) * 1920 / ((c1[2] - c1[0]) * 1080)) > 12:
                    avisos.append(f"!! {bid}: el logo conserva su proporción (se usó el ancho {round(w)} px)")
            else:
                e["lado"] = round(w)
                e["cy"] = cy
                if abs(w - h) > 12:
                    avisos.append(f"!! {bid}: el insert es cuadrado (se usó el ancho {round(w)} px)")
            if abs(cx - 540) > 1:
                e["cx"] = cx
            else:
                e.pop("cx", None)
            res.append(f"{bid}: caja → {'ancho' if es_logo else 'lado'} {round(w)} · centro ({cx}, {cy})")
        for lado_t, clave in (("t0", "t0"), ("t1", "t1")):
            if abs(n[lado_t] - o[lado_t]) > TOL:
                e[clave] = round(float(n[lado_t]), 3)
                e.pop({"t0": "desde_palabra", "t1": "hasta_palabra"}[clave], None)
                res.append(f"{bid}: {clave} {o[lado_t]} → {n[lado_t]}")
        if not es_logo and n.get("clip") != o.get("clip"):
            rel = n.get("banco")
            if rel and (BANCO / rel).exists():
                e["clip"] = _clip_abs(rel)
                e["in"] = 0
                res.append(f"{bid}: clip → {n['clip']}")
            else:
                avisos.append(f"!! no soportado: el clip {n.get('clip')} de {bid} no está en el banco")
        if not _ent_igual(o.get("entrada"), n.get("entrada")):
            ne = n.get("entrada") or {"tipo": "corte"}
            if es_logo:
                avisos.append(f"!! no soportado: entrada del logo ({ne.get('tipo')}); el logo siempre entra desde arriba con opacidad")
            elif ne.get("tipo") == "asienta":
                e.pop("apertura", None)
                if ne.get("ms"):
                    e["t_ent"] = round(ne["ms"] / 1000, 3)
                res.append(f"{bid}: entrada «se asienta» {ne.get('ms')} ms")
            elif ne.get("tipo") == "corte":
                e["apertura"] = None
                res.append(f"{bid}: entrada en seco (sin wipe)")
            else:
                avisos.append(f"!! no soportado: entrada «{ne.get('tipo')}» del insert (sólo «se asienta» o «corte»)")
        if not _ent_igual(o.get("salida"), n.get("salida")):
            avisos.append(f"!! no soportado: salida del {bid} (la capa sale con su fundido)")
    for k in sorted(set(quitar_ins), reverse=True):
        cfg2["insert"].pop(k)
    for k in sorted(set(quitar_logo), reverse=True):
        cfg2["logo"].pop(k)
    for bid, n in Cb.items():
        if bid not in Db and n.get("capa"):
            avisos.append(f"!! no soportado: capa nueva {bid} (insert/logo nuevos se agregan en titulos_marca.json)")

    # ---- carteles (líneas de título)
    Dc = {c["id"]: c for c in D.get("carteles", [])}
    Cc = {c["id"]: c for c in C.get("presets", []) if c.get("cartel")}
    for c in C.get("presets", []):
        if not c.get("cartel") and c["id"] not in Dc:
            avisos.append(f"!! no soportado: texto con preset «{c.get('preset')}» (la marca sólo tiene sus títulos)")
    for cid, n in Cc.items():
        if cid not in Dc and not (n.get("origen") or {}).get("nuevo"):
            avisos.append(f"!! no soportado: texto nuevo {cid} (agregá una línea en titulos_marca.json)")
    borrar = []
    por_tit = {}
    for cid, o in Dc.items():
        og = o["origen"]
        por_tit.setdefault(og["titulo"], []).append(cid)
    for k, ids in por_tit.items():
        tit = cfg2["titulos"][k]
        tit0 = cfg["titulos"][k]
        t0_old = float(tit0["t0"]) if "t0" in tit0 else float(bt[tit0["beats"][0]][0])
        desde_f, hasta_c = {}, []
        for cid in ids:
            o = Dc[cid]
            r = o["origen"]["linea"]
            ln = tit["lineas"][r]
            ln0 = tit0["lineas"][r]
            n = Cc.get(cid)
            if n is None:
                borrar.append((k, r))
                res.append(f"{cid}: línea quitada del título {k}")
                continue
            if (n.get("cartel") or "marca") != "marca":
                avisos.append(f"!! no soportado: estilo «{n['cartel']}» en {cid} (la marca sólo tiene su estilo)")
            if n.get("oculta_sub"):
                avisos.append(f"!! no soportado: «ocultar subtítulo» en {cid} (el sub de marca se dibuja aparte)")
            texto = n.get("texto") if n.get("texto") is not None else "\n".join(n.get("textos") or [])
            if texto != o["texto"] or _pal_n(n.get("pal")) != _pal_n(o.get("pal")):
                ln["partes"] = _partes(texto, n.get("pal") or [], ln0["partes"], o, cid, avisos)
                res.append(f"{cid}: texto/colores/fuentes → {ln['partes']}")
            fs_o, fs_n = float(o["fs"]), float(n["fs"]) if n.get("fs") is not None else float(o["fs"])
            y_o, y_n = float(o["y"]), float(n["y"]) if n.get("y") is not None else float(o["y"])
            x_o, x_n = float(o.get("x") or 540), float(n["x"]) if n.get("x") is not None else float(o.get("x") or 540)
            if abs(fs_n - fs_o) > 0.5:
                ln["escala"] = round(ln0.get("escala", 1.0) * fs_n / fs_o, 4)
                res.append(f"{cid}: tamaño {fs_o:g} → {fs_n:g} (escala ×{fs_n / fs_o:.3f})")
            if abs(fs_n - fs_o) > 0.5 or abs(y_n - y_o) > 0.5:
                dy = round((y_n + K_TOP * fs_n) - (y_o + K_TOP * fs_o))
                ln["dy"] = int(ln0.get("dy", 0) + dy)
                res.append(f"{cid}: y {y_o:g} → {y_n:g} (dy {ln['dy']:+d} px)")
            if abs(x_n - x_o) > 0.5:
                ln["dx"] = int(ln0.get("dx", 0) + round(x_n - x_o))
                res.append(f"{cid}: x {x_o:g} → {x_n:g} (dx {ln['dx']:+d} px)")
            # entrada / salida
            if not _ent_igual(o.get("entrada"), n.get("entrada")):
                ne, oe = n.get("entrada") or {}, o.get("entrada") or {}
                if ne.get("tipo") != oe.get("tipo"):
                    d_ = ENT_INV.get(ne.get("tipo"))
                    if d_:
                        ln["dir"] = d_
                        res.append(f"{cid}: entrada {oe.get('tipo')} → {ne.get('tipo')} (dir «{d_}»)")
                        if ne.get("tipo") == "fundido":
                            avisos.append(f"!! aproximado: «fundido» en {cid} — la marca no tiene entrada sólo-fundido; se aplicó «baja» (viene de arriba)")
                    else:
                        avisos.append(f"!! no soportado: entrada «{ne.get('tipo')}» en {cid} (hay izquierda, derecha, sube, baja)")
                if ne.get("ms") and ne.get("ms") != oe.get("ms"):
                    tit["t_ent"] = round(ne["ms"] / 1000, 3)
                    res.append(f"{cid}: entrada {ne['ms']} ms (afecta a todo el título {k})")
            if not _ent_igual(o.get("salida"), n.get("salida")):
                ns, os_ = n.get("salida") or {}, o.get("salida") or {}
                if ns.get("tipo") in SAL_INV:        # V21: sube / baja / lados = hacia dónde se va la línea (`dir_sal`)
                    if SAL_INV[ns["tipo"]] != ln.get("dir_sal"):
                        ln["dir_sal"] = SAL_INV[ns["tipo"]]
                        res.append(f"{cid}: salida {os_.get('tipo')} → {ns['tipo']} (dir_sal «{ln['dir_sal']}»)")
                elif ns.get("tipo") in (None, "fundido", "corte"):
                    if ln.pop("dir_sal", None):
                        res.append(f"{cid}: salida {os_.get('tipo')} → fundido (sin dir_sal)")
                else:
                    avisos.append(f"!! no soportado: salida «{ns.get('tipo')}» en {cid} (la marca sale con fundido, sube, baja o a un lado)")
                if ns.get("ms") and ns.get("ms") != os_.get("ms"):
                    tit["salida"] = round(ns["ms"] / 1000, 3)
                    res.append(f"{cid}: salida {ns['ms']} ms (afecta a todo el título {k})")
            # tiempos
            if abs(float(n["t0"]) - float(o["desde"])) > TOL:
                desde_f[r] = float(n["t0"])
            if abs(float(n["t1"]) - float(o["hasta"])) > TOL:
                hasta_c.append(float(n["t1"]))
        if desde_f:
            rets0 = {r: float(l.get("ret", 0.0)) for r, l in enumerate(tit0["lineas"])}
            absol = {r: desde_f.get(r, t0_old + rets0[r]) for r in rets0 if (k, r) not in borrar}
            t0_new = min(absol.values())
            tit["t0"] = round(t0_new, 3)        # `beats` se queda: titulos_marca usa t0/t1 absolutos si están y `beats` para el que falte
            for r, v in absol.items():
                tit["lineas"][r]["ret"] = round(v - t0_new, 3)
            res.append(f"título {k}: desde {t0_old:.3f} → {t0_new:.3f}; ret " + ", ".join(f"l{r}={tit['lineas'][r]['ret']}" for r in absol))
        if hasta_c:
            if max(hasta_c) - min(hasta_c) > TOL:
                avisos.append(f"!! título {k}: líneas con distinto «hasta» ({', '.join(f'{x:.2f}' for x in hasta_c)}); el título termina junto: se usa {max(hasta_c):.2f}")
            tit["t1"] = round(max(hasta_c), 3)
            res.append(f"título {k}: hasta → {tit['t1']}")
        # V21: LÍNEAS NUEVAS del título (el «+» del borde de la caja de una línea): cartel con origen {nuevo:true, titulo:k, ref:<línea r>, lado}.
        # Va al FINAL de `lineas` (no corre a las demás) con `dy`/`dx`/`escala` para quedar donde la página la muestra; mismo estilo que la de referencia.
        esc_t = cfg2.get("escala_titulos", 1.2)
        for cid, n in Cc.items():
            og = n.get("origen") or {}
            if cid in Dc or not og.get("nuevo") or og.get("titulo") != k:
                continue
            rr = int(og.get("ref", 0))
            ref, o_ref = tit["lineas"][rr], Dc.get(f"t{k}l{rr}")
            texto = n.get("texto") if n.get("texto") is not None else "\n".join(n.get("textos") or [])
            if not str(texto).strip() or o_ref is None:
                continue
            ln_n = {"partes": _partes(str(texto).strip(), n.get("pal") or [], ref["partes"], o_ref, cid, avisos), "dir": ref.get("dir", "izq"), "ret": 0.0}
            if ref.get("dir_sal"):
                ln_n["dir_sal"] = ref["dir_sal"]
            idx = len(tit["lineas"])
            tt0 = float(tit["t0"]) if "t0" in tit else float(bt[tit["beats"][0]][0])
            ln_n["ret"] = round(max(0.0, float(n["t0"]) - tt0), 3)
            fs_def = float(o_ref["fs"])
            fs_n = float(n["fs"]) if n.get("fs") is not None else fs_def
            if abs(fs_n - fs_def) > 0.5:
                ln_n["escala"] = round(fs_n / fs_def, 4)
            base_def = tit.get("base_y", 460) + int(idx * tit.get("interlinea", 110) * esc_t)     # donde titulos_marca la pondría por su índice
            dy_n = round((float(n["y"]) + K_TOP * fs_n) - base_def)
            if dy_n:
                ln_n["dy"] = int(dy_n)
            dx_n = round(float(n.get("x") or 540) - 540)
            if dx_n:
                ln_n["dx"] = int(dx_n)
            ent_n = (n.get("entrada") or {}).get("tipo")
            if ent_n in ENT_INV:
                ln_n["dir"] = ENT_INV[ent_n]
            sal_n = (n.get("salida") or {}).get("tipo")
            if sal_n in SAL_INV:
                ln_n["dir_sal"] = SAL_INV[sal_n]
            if abs(float(n["t1"]) - float(tit.get("t1", n["t1"]))) > 0.05:
                avisos.append(f"!! línea nueva {cid}: el título termina junto (hasta {tit.get('t1')}); su «hasta» no se aplica")
            tit["lineas"].append(ln_n)
            res.append(f"{cid}: línea NUEVA en el título {k} ({og.get('lado')} de la línea {rr}): {ln_n['partes']} dy {ln_n.get('dy', 0):+d} px")
    for k, r in sorted(borrar, reverse=True):
        cfg2["titulos"][k]["lineas"].pop(r)
    cfg2["titulos"] = [t for t in cfg2["titulos"] if t["lineas"]]

    # ---- subtítulo
    sbs = cfg2.setdefault("subs", {})
    se = C.get("sub_estilo") or {}
    for k_, v_ in se.items():
        if k_ in ("fs",) or v_ in (None, False, ""):
            continue
        if k_ in ("entrada", "salida") and not v_:
            continue
        if k_ == "estilo" and v_ in ("marca", None):
            continue
        avisos.append(f"!! no soportado: sub_estilo.{k_}={v_!r} (el sub de marca es una palabra, Red Hat Display 800, fija)")
    Wd = D["words"]
    cp = dict(sbs.get("colores_palabra") or {})
    for e in (C.get("palabras") or []):
        i = e.get("i")
        if i is None or not 0 <= i < len(Wd):
            continue
        w = Wd[i]["text"]
        if e.get("font") or (e.get("escala") is not None and abs(float(e["escala"]) - 1) > 1e-6):
            avisos.append(f"!! no soportado: fuente/escala de la palabra «{w}» del sub (sólo el color)")
        if "color" in e:
            hx = _hex_sub(e["color"])
            clave = norm(w)
            igual = sum(1 for q in Wd if norm(q["text"]) == clave)
            if hx is None:
                if clave in cp:
                    cp.pop(clave)
                    res.append(f"sub: «{w}» sin color")
            elif cp.get(clave) != hx:
                cp[clave] = hx
                res.append(f"sub: «{w}» → {hx}" + (f" (¡se colorean las {igual} apariciones!)" if igual > 1 else ""))
                if igual > 1:
                    avisos.append(f"!! la palabra «{w}» aparece {igual} veces: el color de marca es por palabra, se colorean todas")
    rs_ = [{"t0": round(float(r["t0"]), 3), "t1": round(float(r["t1"]), 3), "lado": r["lado"], "texto": str(r["texto"]).strip(),
            **({"n": int(r["n"])} if int(r.get("n") or 1) > 1 else {})}
           for r in sorted(C.get("sub_renglones") or [], key=lambda r: (r["t0"], r.get("lado", ""))) if r.get("lado") in ("arriba", "abajo") and str(r.get("texto") or "").strip()]
    if rs_ != (sbs.get("renglones") or []):      # V21: renglones extra del sub (texto EXTRA, no voz) → `subs.renglones` de titulos_marca
        if rs_:
            sbs["renglones"] = rs_
        else:
            sbs.pop("renglones", None)
        res.append(f"sub: {len(rs_)} renglón(es) extra → subs.renglones")
    if cp != (sbs.get("colores_palabra") or {}):
        sbs["colores_palabra"] = cp
    zs = C.get("subs_pos") or []
    if zs:
        ys = {round(float(z["y"])) for z in zs if z.get("y") is not None}
        cub = sum(float(z["t1"]) - float(z["t0"]) for z in zs)
        if len(ys) == 1 and cub >= 0.95 * float(D["dur"]):
            by = ys.pop() + 34
            if by != sbs.get("base_y", 1384):
                sbs["base_y"] = by
                res.append(f"sub: base_y → {by}")
        elif ys:
            avisos.append("!! no soportado: subtítulo a distinta altura por tramo (la marca usa UNA altura para toda la pieza)")
        escs = {round(float(z.get("escala") or 1), 3) for z in zs}
        if len(escs) == 1 and abs(next(iter(escs)) - 1) > 0.005:
            sbs["size"] = round(sbs.get("size", 96) * next(iter(escs)))
            res.append(f"sub: tamaño → {sbs['size']}")
        elif len(escs) > 1:
            avisos.append("!! no soportado: tamaño de sub distinto por tramo (la marca usa uno solo)")
        if any(z.get("x") is not None and abs(float(z["x"]) - 540) > 1 for z in zs):
            avisos.append("!! no soportado: mover el sub en horizontal (queda centrado)")
    if se.get("fs") is not None and round(float(se["fs"])) != round(float((D.get("estilo") or {}).get("sub") or sbs.get("size", 96))):
        sbs["size"] = round(float(se["fs"]))
        res.append(f"sub: tamaño → {sbs['size']}")

    # ---- el resto del contrato a-roll que acá no tiene destino
    for clave, nombre in (("zooms", "zoom"), ("encuadres", "encuadre"), ("sfx", "sonidos sueltos"), ("luces_ms", "duración de luces"),
                          ("cortes_video", "cortes de video"), ("sub_entradas", "entrada por frase del sub"), ("sub_salidas", "salida por frase del sub")):
        if C.get(clave) and C.get(clave) != D.get(clave):
            avisos.append(f"!! no soportado: {nombre} en una pieza VO (cambios.{clave} se ignora)")
    if C.get("apertura") and C.get("apertura") != D.get("apertura"):
        avisos.append("!! no soportado: apertura en una pieza VO")
    if (C.get("ajustes_tramos") or {}) != (D.get("ajustes_tramos") or {}) and any((C.get("ajustes_tramos") or {}).get(x) for x in ("partir", "unir")):
        avisos.append("!! tramos de sentido: no se registran en una pieza VO")
    return sb2, cfg2, res


def _partes(texto, pal, partes0, o, cid, avisos):
    """Reconstruye `partes` de una línea desde el texto y los estilos por palabra de la página."""
    toks = texto.split()
    por_k = {int(e["k"]): e for e in pal if e.get("k") is not None}
    clase0 = {}
    for txt, _c, cl in partes0:
        for w in txt.split():
            clase0[w] = cl
    est, ult = [], None
    base_esc = {int(e["k"]): float(e.get("escala") or 1) for e in o.get("pal", []) if e.get("k") is not None}
    for i, w in enumerate(toks):
        e = por_k.get(i)
        if e is None:
            e = ult or {}
        ult = e
        cl = FONT_CLASE.get(e.get("font"))
        if e.get("font") and cl is None:
            avisos.append(f"!! no soportado: la fuente {e['font']} de «{w}» en {cid} (la marca tiene Red Hat Display, Instrument Serif Italic/Regular)")
        cl = cl or clase0.get(w) or "rh"
        if cl == "rh" and clase0.get(w) == "RH":
            cl = "RH"
        esc_n = round(float(e.get("escala") or 1), 2) if e.get("k") is not None else 1.0
        if e.get("k") is not None and abs(esc_n - round(base_esc.get(i, 1.0), 2)) > 0.01:
            avisos.append(f"!! no soportado: escala por palabra en «{w}» ({cid}); el tamaño sale de la fuente elegida")
        est.append((_estilo_color(e.get("color")), cl, w))
    partes = []
    for col, cl, w in est:
        if partes and partes[-1][1] == col and partes[-1][2] == cl:
            partes[-1][0] += " " + w
        else:
            partes.append([w, col, cl])
    for q in partes[:-1]:
        q[0] += " "
    return partes


# ---------------------------------------------------------------- ejecución
def siguiente_v(e):
    n = max([int(re.sub(r"\D", "", q.stem) or 0) for q in e.glob("v[0-9]*.mp4") if re.fullmatch(r"v\d+", q.stem)] + [0])
    return n + 1


def correr(cmd, seco, **kw):
    print("   $ " + " ".join(f'"{c}"' if " " in str(c) else str(c) for c in cmd))
    if seco:
        return 0
    env = {**__import__("os").environ, "PYTHONUTF8": "1"}
    return subprocess.run([str(c) for c in cmd], **kwargs_sin_ventana(), env=env, cwd=str(EDIC), **kw).returncode


def aplicar(T, p, cambios, seco=False, sin_render=False, sin_entregar=False, exportado=None, sin_reexportar=False):
    sys.stdout.reconfigure(encoding="utf-8")
    r = _dlx(T, True) / p
    e = r / "edit"
    C = _j(cambios)
    fD = Path(exportado) if exportado else DL / "_EDITOR" / f"{T}-{p}.json"
    D = _j(fD)
    if not C or not D:
        print(f"!! falta {cambios if not C else fD} (correr exportar_editor.py --global {T}/{p})")
        return 2
    if C.get("estado") != "listo":
        print(f"aviso: la pieza está en «{C.get('estado')}» (Leandro no tocó «Listo para aplicar»)")
    fsb, fcfg, ftl = r / "storyboard.json", r / "titulos_marca.json", e / "timeline.json"
    sb, cfg, tl = _j(fsb), _j(fcfg), _j(ftl)
    if not (sb and cfg and tl):
        print(f"!! faltan storyboard.json / titulos_marca.json / edit/timeline.json en {r}")
        return 2
    avisos = []
    sb2, cfg2, res = traducir(T, p, C, D, sb, cfg, tl, avisos)
    cambia_sb, cambia_cfg = sb2 != sb, cfg2 != cfg
    print(f"== {T}/{p} (VO) · storyboard: {'CAMBIA' if cambia_sb else 'igual'} · titulos_marca: {'CAMBIA' if cambia_cfg else 'igual'}")
    for x in res:
        print("   · " + x)
    if cambia_sb:
        _diff(f"{T}/{p}/storyboard.json", sb, sb2)
    if cambia_cfg:
        _diff(f"{T}/{p}/titulos_marca.json", cfg, cfg2)
    for x in avisos:
        print("   " + x)
    n = siguiente_v(e)
    nuevo = e / f"v{n}.mp4"
    ed_py = [PY, str(EDIC / "editar.py"), T, p]
    pasos = []
    if cambia_sb:
        pasos.append(("editar", ed_py + ["--desde", "build", "--hasta", "qa_build"]))
    if cambia_sb or cambia_cfg:
        pasos.append(("marca", [PYV, str(EDIC / "scripts" / "presets" / "titulos_marca.py"), str(e / "av_nosubs.mp4"), str(fcfg), str(nuevo)]))
        pasos.append(("cierre", ed_py + ["--solo", "cierre"]))
    print("   ruta: " + (" → ".join(s for s, _ in pasos) if pasos else "nada que renderizar") + (f" → {nuevo.relative_to(DL)}" if pasos else ""))
    if seco or not pasos:
        for s, cmd in pasos:
            print("   " + s + ": " + " ".join(f'"{c}"' if " " in str(c) else str(c) for c in cmd))
        return 0
    stamp = time.strftime("%Y%m%d-%H%M%S")
    bk = e / "_backup-editor" / stamp
    bk.mkdir(parents=True, exist_ok=True)
    for f in (fsb, fcfg, e / "master_palabras.ass", e / "job.json"):
        if f.exists():
            shutil.copy2(f, bk / f.name)
    for f, nv, viejo in ((fsb, sb2, sb), (fcfg, cfg2, cfg)):
        if nv != viejo:
            f.write_text(json.dumps(nv, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"   escrito {f.relative_to(DL)} (respaldo en {bk.relative_to(DL)})")
    if sin_render:
        return 0
    fin = DL / "FINAL CLAUDE" / f"{T}-{p}.mp4"        # el cierre mide ESTE archivo: se pone la v nueva y, si queda en rojo, se repone la anterior
    previo = bk / "FINAL-previo.mp4"
    tenia_fin = fin.exists()
    if tenia_fin:
        shutil.copy2(fin, previo)

    def reponer():
        if tenia_fin:
            shutil.copy2(previo, fin)
        else:
            fin.unlink(missing_ok=True)

    for s, cmd in pasos:
        if s == "cierre":
            shutil.copy2(nuevo, e / "final_marca.mp4")
            shutil.copy2(str(nuevo) + ".palabras.json", e / "final_marca.mp4.palabras.json")
            fin.parent.mkdir(exist_ok=True)
            shutil.copy2(nuevo, fin)
        t0 = time.time()
        rc = correr(cmd, False)
        print(f"   [{s}] rc {rc} en {time.time() - t0:.0f} s")
        if rc:
            if s == "cierre":
                reponer()
            print(f"!! ROJO: falló «{s}» (rc {rc}): no se entrega. Ver `pieza_info.py {T} {p} rojo`. Los archivos de origen ya están escritos (respaldo en {bk.relative_to(DL)}); {nuevo.name} queda en edit/.")
            return rc
    inf = _j(r / "_INFORME.json", {}) or {}
    ver = str(inf.get("veredicto_cierre"))
    print(f"   cierre: {ver}")
    if ver != "OK":
        reponer()
        print("!! cierre NO está en OK: no se entrega (ver `pieza_info.py … rojo`).")
        return 3
    if sin_entregar:
        reponer()
        print(f"   (sin entregar: {nuevo.name} queda en edit/; FINAL CLAUDE intacto)")
    else:
        pref = next((re.sub(r"v\d+\.mp4$", "", m.name) for m in sorted(DL.glob(f"MUESTRA-*-{p}-v[0-9]*.mp4")) if m.name.startswith("MUESTRA-")), f"MUESTRA-{T}-{p}-")
        dst = DL / f"{pref}v{n}.mp4"
        shutil.copy2(nuevo, dst)
        print(f"   entregado: {dst.name} y FINAL CLAUDE/{fin.name}")
    (fD.parent / f"aplicado_{T}-{p}.json").write_text(json.dumps({"fecha": time.strftime("%Y-%m-%d %H:%M"), "v": n, "cambios": C},
                                                                  ensure_ascii=False), encoding="utf-8")
    if not sin_reexportar:
        correr([PY, str(EDIC / "scripts" / "artifact" / "exportar_editor.py"), "--global", f"{T}/{p}", "--rapido"], False)
    print(f"OK · {T}/{p} retocada → v{n} · siguiente: `python scripts/estado/estado_reno.py {T}`")
    return 0
