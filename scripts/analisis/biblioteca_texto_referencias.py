#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""biblioteca_texto_referencias.py  (migrado 22-10)

Junta todos los `texto_ref.json` que dejó `analizar_texto_referencia.py` (uno por referencia)
y saca las estadísticas de TODO el corpus: tipos y curvas de entrada/salida, easings, sincronía con la
palabra, relación con la cabeza, altura, tamaño de letra, mayúsculas, karaoke, colores de destacado y los
5 «estilos» más repetidos con ejemplos. Sólo datos medidos; no cambia ninguna regla.

Uso (desde Downloads/EdicionClaude, con .venv-voz):
  PYTHONUTF8=1 ./.venv-voz/Scripts/python.exe scripts/analisis/biblioteca_texto_referencias.py \
      [--dir analisis/texto_ref]

Salida: <dir>/BIBLIOTECA-TEXTO-REFERENCIAS.md y .json
"""
import argparse
import colorsys
import json
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

DIR_DEF = Path(__file__).resolve().parents[2] / "analisis" / "texto_ref"   # 22-10: migrado del PLAYGROUND

# Estándar de la casa (reglas/SUBS-CARTELES-OVERLAYS.md; sólo para el cuadro comparativo, a 1080 px de ancho)
CASA = {
    "sub_estilo": "montserrat2 (Montserrat Bold, sentence-case, sin contorno, silueta oscura, sin karaoke); "
                  "kbold/karaoke de caja o color (naranja/amarillo/azul) si hay ≤4 b-rolls o ninguno",
    "sub_y": "AL MEDIO del cuadro (≈50 %), movido sólo para no tapar cabeza/cuello del que habla",
    "texto_pantalla": "Montserrat Bold/SemiBold fs 66; ascendente 49 px, alto de «x» 35 px, interlínea 85 px, "
                      "margen lateral 148 px por lado, bloque ≤ 784 px (72,6 %)",
    "preset_chica_px": 60,
    "preset_grande_px": 144,
    "ascendente_px": 49,
    "color": "blanco; sin amarillo salvo pedido; cajas de esquinas redondeadas",
    "entrada_preset": "chica: sube ~10 % con fundido; GRANDE: desenfocada→nítida con pop 106 % y subida; "
                      "salida animada sólo si hay hueco",
    "cabeza": "jamás sobre cabeza ni cuello del que habla (el hook verbatim puede pisar el pelo)",
    "entrada_vs_palabra": "el cartel entra con su frase (anclado a la palabra); lectura mínima letras/20, piso 0,5 s",
}


# ------------------------------------------------------------------ utilidades
def pct(vals, p):
    vals = sorted(vals)
    if not vals:
        return None
    if len(vals) == 1:
        return vals[0]
    k = (len(vals) - 1) * p / 100.0
    f = int(k)
    c = min(f + 1, len(vals) - 1)
    return vals[f] + (vals[c] - vals[f]) * (k - f)


def res(vals, nd=1):
    """n, mediana, p10, p90"""
    vals = [v for v in vals if v is not None]
    if not vals:
        return {"n": 0}
    r = lambda x: round(x, nd)
    return {"n": len(vals), "mediana": r(statistics.median(vals)), "p10": r(pct(vals, 10)),
            "p90": r(pct(vals, 90))}


def fmt(r, u=""):
    if not r or not r.get("n"):
        return "—"
    return f"{r['mediana']}{u} (p10 {r['p10']}{u} · p90 {r['p90']}{u}) n={r['n']}"


def nombre_color(hexa):
    try:
        h = hexa.lstrip("#")
        r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    except Exception:
        return "?"
    hh, s, v = colorsys.rgb_to_hsv(r, g, b)
    hh *= 360
    if v < 0.18:
        return "negro"
    if s < 0.18:
        return "blanco" if v > 0.8 else "gris"
    if hh < 15 or hh >= 345:
        return "rojo"
    if hh < 40:
        return "naranja"
    if hh < 70:
        return "amarillo"
    if hh < 165:
        return "verde"
    if hh < 255:
        return "azul"
    if hh < 290:
        return "violeta"
    return "rosa"


def familia(tipo):
    """tipo compuesto → familia simple (prioridad: corte, pop/escala, desliza, fundido)."""
    if not tipo:
        return "n/m"
    comp = tipo.split("+")
    if tipo.startswith("corte") or comp == ["corte"]:
        return "corte"
    if "suma_palabras" in comp:
        return "suma_palabras"
    if "pop" in comp or "escala" in comp:
        return "escala/pop"
    if any(c.startswith(("sube", "baja", "entra", "sale")) for c in comp):
        return "desliza"
    if any(c.startswith("fundido") for c in comp):
        return "fundido"
    return comp[0]


def banda(y):
    if y is None:
        return "?"
    return "arriba (<33 %)" if y < 33 else ("medio (33-66 %)" if y <= 66 else "abajo (>66 %)")


def cuenta(c, total=None, top=None):
    tot = total if total is not None else sum(c.values())
    filas = c.most_common(top)
    return [{"valor": k, "n": v, "pct": round(100 * v / tot, 1) if tot else 0} for k, v in filas]


def tabla(filas, cols):
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for f in filas:
        out.append("| " + " | ".join(str(x) for x in f) + " |")
    return "\n".join(out)


# ------------------------------------------------------------------ carga
def cargar(d):
    refs = []
    for p in sorted(d.glob("*/texto_ref.json")):
        if p.parent.name.startswith("_"):
            continue
        try:
            j = json.loads(p.read_text(encoding="utf8"))
        except Exception as e:  # noqa
            print("no leo", p, e, file=sys.stderr)
            continue
        refs.append((p.parent.name, p.parent, j))
    return refs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(DIR_DEF))
    a = ap.parse_args()
    d = Path(a.dir)
    refs = cargar(d)
    if not refs:
        print("sin texto_ref.json en", d)
        return 1

    evs = []          # eventos aplanados con contexto
    por_ref = {}
    for stem, carpeta, j in refs:
        tipo_por_id = {t.get("id"): t for t in (j.get("tipografia") or []) if isinstance(t, dict)}
        evl = j.get("eventos") or []
        con_cara = sum(1 for e in evl if (e.get("espacio") or {}).get("caras", 0) > 0)
        frac_cara = con_cara / len(evl) if evl else 0
        tv = "con_persona (cara en cuadro)" if frac_cara >= 0.3 else "sin_persona (b-roll/placas)"
        sub = j.get("subtitulo_texto_en_video") or {}
        por_ref[stem] = {"dur_s": j.get("dur_s"), "n_eventos": len(evl), "tipo_video": tv,
                         "frac_con_cara": round(frac_cara, 2),
                         "sub_hay": bool(sub.get("hay")), "sub_y": sub.get("y_centro"),
                         "sub_altura_fija": sub.get("altura_fija"), "sub_h_letra": sub.get("h_letra"),
                         "sub_mayusculas": sub.get("mayusculas"), "sub_estilo": sub.get("estilo"),
                         "sub_karaoke": sub.get("karaoke"),
                         "n_overlays": len(j.get("overlays_texto_en_video") or []),
                         "karaoke_hay": bool(j.get("karaoke")) and any(isinstance(k, dict) for k in j["karaoke"])}
        for e in evl:
            ent, sal = e.get("entrada") or {}, e.get("salida") or {}
            esp = e.get("espacio") or {}
            tip = tipo_por_id.get(e.get("id")) or {}
            rec = tip.get("recorte")
            rec_abs = str((carpeta / rec).as_posix()) if rec and (carpeta / rec).exists() else None
            res_ = e.get("resaltado") or {}
            sy = e.get("sync") or {}
            evs.append({
                "ref": stem, "tipo_video": tv, "id": e.get("id"), "texto": e.get("texto"),
                "t": e.get("t_entrada") if e.get("t_entrada") is not None else e.get("t_vista0"),
                "ent_med": bool(ent.get("medible")), "ent_tipo": ent.get("tipo") if ent.get("medible") else None,
                "ent_cuadros": ent.get("dur_cuadros") if ent.get("medible") else None,
                "ent_easing": ent.get("easing") if ent.get("medible") else None,
                "sal_med": bool(sal.get("medible")), "sal_tipo": sal.get("tipo") if sal.get("medible") else None,
                "sal_cuadros": sal.get("dur_cuadros") if sal.get("medible") else None,
                "sal_easing": sal.get("easing") if sal.get("medible") else None,
                "ent_vs_pal": sy.get("entrada_vs_palabra_ms") if (sy.get("score") or 0) >= 0.5 else None,
                "sal_vs_pal": sy.get("salida_vs_palabra_ms") if (sy.get("score") or 0) >= 0.5 else None,
                "visible_s": e.get("visible_s"),
                "relacion": esp.get("relacion"), "holgura": esp.get("holgura_px"),
                "y": esp.get("centro_y_pct"), "ancho": esp.get("ancho_pct"),
                "alto_letra": esp.get("alto_letra_px"), "lineas": esp.get("lineas"),
                "destaca": bool(res_.get("destaca")), "color_dest": nombre_color(res_.get("color")) if res_.get("destaca") else None,
                "mayus": tip.get("mayusculas"), "caja": tip.get("caja_de_fondo"),
                "estilo_letra": tip.get("estilo_letra"),
                "familia": ((tip.get("familia_tinta") or [[None]])[0] or [None])[0] if tip else None,
                "color_letra": nombre_color(tip.get("color_letra")) if tip.get("color_letra") else None,
                "contorno_px": tip.get("contorno_oscuro_px"), "recorte": rec_abs,
                "advertencia": ent.get("advertencia"),
            })

    N = len(evs)
    ent_ok = [e for e in evs if e["ent_med"]]
    sal_ok = [e for e in evs if e["sal_med"]]

    # ---- tipos de entrada / salida
    def dist_tipos(lst, kt, kc):
        c = Counter(e[kt] for e in lst)
        filas = []
        for tipo, n in c.most_common():
            cu = [e[kc] for e in lst if e[kt] == tipo and e[kc] is not None]
            filas.append({"tipo": tipo, "n": n, "pct": round(100 * n / len(lst), 1), "cuadros": res(cu, 1)})
        return filas

    ent_tipos = dist_tipos(ent_ok, "ent_tipo", "ent_cuadros")
    sal_tipos = dist_tipos(sal_ok, "sal_tipo", "sal_cuadros")

    def dist_fam(lst, kt, kc):
        grp = defaultdict(list)
        for e in lst:
            grp[familia(e[kt])].append(e)
        filas = []
        for f, l in sorted(grp.items(), key=lambda x: -len(x[1])):
            filas.append({"familia": f, "n": len(l), "pct": round(100 * len(l) / len(lst), 1),
                          "cuadros": res([x[kc] for x in l if x[kc] is not None], 1)})
        return filas

    ent_fam, sal_fam = dist_fam(ent_ok, "ent_tipo", "ent_cuadros"), dist_fam(sal_ok, "sal_tipo", "sal_cuadros")

    def dist_comp(lst, kt):
        c = Counter()
        for e in lst:
            for comp in (e[kt] or "").split("+"):
                c[comp] += 1
        return cuenta(c, len(lst))

    ent_comp, sal_comp = dist_comp(ent_ok, "ent_tipo"), dist_comp(sal_ok, "sal_tipo")

    # ---- easings
    def easings(lst, k):
        c = Counter(e[k] for e in lst if e[k] and not str(e[k]).startswith("n/a"))
        return cuenta(c)

    ent_eas, sal_eas = easings(ent_ok, "ent_easing"), easings(sal_ok, "sal_easing")

    # ---- sincronía con la palabra
    def sincro(k):
        v = [e[k] for e in evs if e[k] is not None]
        if not v:
            return {"n": 0}
        r = res(v, 0)
        r["pct_antes_de_la_palabra(<-30ms)"] = round(100 * sum(1 for x in v if x < -30) / len(v), 1)
        r["pct_justo(±30ms)"] = round(100 * sum(1 for x in v if -30 <= x <= 30) / len(v), 1)
        r["pct_despues(>30ms)"] = round(100 * sum(1 for x in v if x > 30) / len(v), 1)
        return r

    sync_ent, sync_sal = sincro("ent_vs_pal"), sincro("sal_vs_pal")

    # ---- cabeza
    rel = Counter(e["relacion"] for e in evs if e["relacion"])
    rel_dist = cuenta(rel)
    rel_hold = {k: res([e["holgura"] for e in evs if e["relacion"] == k and e["holgura"] is not None], 0) for k in rel}

    # ---- altura / tamaño por tipo de video
    tipos_video = sorted({e["tipo_video"] for e in evs})
    altura = {}
    tamano = {}
    for tv in tipos_video + ["TODOS"]:
        l = [e for e in evs if tv == "TODOS" or e["tipo_video"] == tv]
        altura[tv] = {"y_pct": res([e["y"] for e in l if e["y"] is not None], 1),
                      "bandas": cuenta(Counter(banda(e["y"]) for e in l if e["y"] is not None)),
                      "n_eventos": len(l), "n_refs": len({e["ref"] for e in l})}
        tamano[tv] = {"alto_letra_px_1080": res([e["alto_letra"] for e in l if e["alto_letra"]], 0),
                      "ancho_pct": res([e["ancho"] for e in l if e["ancho"] is not None], 1),
                      "lineas": cuenta(Counter(e["lineas"] for e in l if e["lineas"]))}
    sub_y = res([r["sub_y"] * 100 for r in por_ref.values() if r["sub_y"] is not None], 1)
    sub_h = res([r["sub_h_letra"] * 1920 for r in por_ref.values() if r["sub_h_letra"]], 0)
    sub_fija = sum(1 for r in por_ref.values() if r["sub_altura_fija"])
    sub_hay = sum(1 for r in por_ref.values() if r["sub_hay"])
    sub_may = sum(1 for r in por_ref.values() if r["sub_hay"] and r["sub_mayusculas"])

    # ---- mayúsculas / caja / familia / color / contorno (eventos con recorte tipográfico)
    tip_evs = [e for e in evs if e["mayus"] is not None]
    mayus = {"n": len(tip_evs), "mayusculas_pct": round(100 * sum(1 for e in tip_evs if e["mayus"]) / max(1, len(tip_evs)), 1),
             "caja_de_fondo_pct": round(100 * sum(1 for e in tip_evs if e["caja"]) / max(1, len(tip_evs)), 1)}
    estilo_letra = cuenta(Counter(e["estilo_letra"] for e in tip_evs if e["estilo_letra"]))
    familias = cuenta(Counter(e["familia"] for e in tip_evs if e["familia"]), top=8)
    color_letra = cuenta(Counter(e["color_letra"] for e in tip_evs if e["color_letra"]))
    contorno = res([e["contorno_px"] for e in tip_evs if e["contorno_px"] is not None], 0)

    # ---- karaoke
    kar_evs = sum(1 for e in ent_ok if e["ent_tipo"] and "suma_palabras" in e["ent_tipo"])
    kar_refs = sorted({e["ref"] for e in ent_ok if e["ent_tipo"] and "suma_palabras" in e["ent_tipo"]} |
                      {s for s, r in por_ref.items() if r["karaoke_hay"] or r["sub_karaoke"]})

    # ---- destacados
    dest = [e for e in evs if e["destaca"]]
    dest_col = cuenta(Counter(e["color_dest"] for e in dest))
    dest_info = {"eventos_con_destacado": len(dest), "pct_eventos": round(100 * len(dest) / N, 1),
                 "refs_con_destacado": len({e["ref"] for e in dest}), "colores": dest_col}

    # ---- lectura
    lect = res([e["visible_s"] for e in evs if e["visible_s"] is not None], 2)

    # ---- los 5 estilos (combinaciones)
    def clave(e):
        ef = e["ent_tipo"] if e["ent_med"] else "n/m"      # entrada: tipo exacto (compuesto)
        sf = familia(e["sal_tipo"]) if e["sal_med"] else "n/m"
        return (ef, sf, banda(e["y"]),
                "destacado de color" if e["destaca"] else "sin destacado")

    def moda(l, k, si, no):
        v = [x[k] for x in l if x[k] is not None]
        if not v:
            return "sin medir"
        n = sum(1 for x in v if x)
        return f"{si} ({n}/{len(v)} medidos)" if n * 2 > len(v) else f"{no} ({len(v) - n}/{len(v)} medidos)"

    # se agrupa sólo con eventos medibles en entrada y salida
    grp = defaultdict(list)
    for e in evs:
        if e["ent_med"] and e["sal_med"] and e["y"] is not None:
            k = clave(e)
            # caja/mayús sin tipografía medida se agrupan en «?»: se prefiere los que sí tienen
            grp[k].append(e)
    ranking = sorted(grp.items(), key=lambda kv: (-len({x["ref"] for x in kv[1]}), -len(kv[1])))
    estilos = []
    for k, l in ranking[:5]:
        ejemplos, vistos = [], set()
        for e in sorted(l, key=lambda x: (x["recorte"] is None, x["ref"])):
            if e["ref"] in vistos:
                continue
            vistos.add(e["ref"])
            ejemplos.append({"ref": e["ref"], "segundo": round(e["t"], 2) if e["t"] is not None else None,
                             "texto": (e["texto"] or "")[:60], "recorte_png": e["recorte"]})
            if len(ejemplos) == 3:
                break
        cajas, mays = moda(l, "caja", "con caja", "sin caja"), moda(l, "mayus", "MAYÚSCULAS", "minúsculas")
        colores = Counter(x["color_letra"] for x in l if x["color_letra"])
        estilos.append({"estilo": f"entrada {k[0]} → salida {k[1]} | {k[2]} | {k[3]} | {cajas} | {mays}"
                                  + (f" | letra {colores.most_common(1)[0][0]}" if colores else ""),
                        "entrada": k[0], "salida": k[1], "altura": k[2], "destacado": k[3], "caja": cajas, "mayusculas": mays,
                        "n_eventos": len(l), "n_refs": len({x["ref"] for x in l}),
                        "cuadros_entrada": res([x["ent_cuadros"] for x in l if x["ent_cuadros"] is not None], 1),
                        "ejemplos": ejemplos})

    # ---- comparación con el estándar de la casa (datos)
    p_ent_corte = next((f["pct"] for f in ent_fam if f["familia"] == "corte"), 0)
    p_ent_pop = next((f["pct"] for f in ent_fam if f["familia"] == "escala/pop"), 0)
    p_ent_desl = next((f["pct"] for f in ent_fam if f["familia"] == "desliza"), 0)
    p_ent_fund = next((f["pct"] for f in ent_fam if f["familia"] == "fundido"), 0)
    p_cara = round(100 * sum(1 for e in evs if e["relacion"] in ("SOBRE_LA_CARA", "sobre_la_cara", "sobre_el_cuello", "SOBRE_EL_CUELLO")) /
                   max(1, sum(1 for e in evs if e["relacion"])), 1)
    p_sin = round(100 * sum(1 for e in evs if e["relacion"] == "sin_cara") / max(1, sum(1 for e in evs if e["relacion"])), 1)
    ay = altura["TODOS"]["y_pct"]
    comp = {
        "casa": CASA,
        "datos_referencias": {
            "n_refs": len(refs), "n_eventos": N,
            "sub_y_mediana_pct": sub_y, "sub_h_letra_px_1080": sub_h,
            "sub_mayusculas_en_refs_con_sub": f"{sub_may}/{sub_hay}", "sub_altura_fija": f"{sub_fija}/{sub_hay}",
            "texto_y_mediana_pct": ay, "alto_letra_px": tamano["TODOS"]["alto_letra_px_1080"],
            "entrada_corte_pct": p_ent_corte, "entrada_escala_pop_pct": p_ent_pop,
            "entrada_desliza_pct": p_ent_desl, "entrada_fundido_solo_pct": p_ent_fund,
            "pct_texto_sobre_cara_o_cuello": p_cara, "pct_sin_cara_en_cuadro": p_sin,
            "mayusculas_pct": mayus["mayusculas_pct"], "caja_pct": mayus["caja_de_fondo_pct"],
            "destacado_pct": dest_info["pct_eventos"], "color_letra": color_letra[:4],
        },
    }

    out = {"n_refs": len(refs), "n_eventos": N, "n_eventos_entrada_medible": len(ent_ok), "n_eventos_salida_medible": len(sal_ok),
           "referencias": por_ref,
           "entrada": {"por_tipo": ent_tipos, "por_familia": ent_fam, "componentes": ent_comp,
                       "cuadros_global": res([e["ent_cuadros"] for e in ent_ok if e["ent_cuadros"] is not None], 1),
                       "easings": ent_eas},
           "salida": {"por_tipo": sal_tipos, "por_familia": sal_fam, "componentes": sal_comp,
                      "cuadros_global": res([e["sal_cuadros"] for e in sal_ok if e["sal_cuadros"] is not None], 1),
                      "easings": sal_eas},
           "sincronia_ms": {"entrada_vs_inicio_palabra": sync_ent, "salida_vs_inicio_palabra": sync_sal},
           "cabeza": {"relacion": rel_dist, "holgura_px": rel_hold},
           "altura_por_tipo_de_video": altura, "tamano_por_tipo_de_video": tamano,
           "subtitulo_por_ref": {"y_centro_pct": sub_y, "alto_letra_px_1080": sub_h, "altura_fija": f"{sub_fija}/{sub_hay}",
                                 "mayusculas": f"{sub_may}/{sub_hay}"},
           "tipografia": {"mayus_y_caja": mayus, "estilo_letra": estilo_letra, "familias_1a_opcion": familias,
                          "color_letra": color_letra, "contorno_oscuro_px": contorno},
           "karaoke": {"eventos_que_suman_palabras": kar_evs, "refs_con_karaoke_o_suma": kar_refs},
           "destacados": dest_info, "tiempo_en_pantalla_s": lect,
           "estilos_top5": estilos, "comparacion_con_la_casa": comp}
    (d / "BIBLIOTECA-TEXTO-REFERENCIAS.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf8")

    # ------------------------------------------------------------ markdown
    L = []
    L.append("# Biblioteca de texto de las referencias\n")
    L.append(f"Corpus: **{len(refs)} referencias**, **{N} eventos de texto** ({len(ent_ok)} con entrada medible, {len(sal_ok)} con salida medible). "
             "Generado sin Claude (`analizar_texto_referencia.py` por referencia + `biblioteca_texto_referencias.py`). "
             "Curvas medidas a 30 cuadros/s sobre los píxeles de la letra; altura/tamaño en px sobre 1080×1920. "
             "Sólo datos: no cambia ninguna regla.\n")
    L.append("Referencias: " + ", ".join(f"{s} ({r['tipo_video'].split(' ')[0]})" for s, r in por_ref.items()) + "\n")

    L.append("## 1. Entrada del texto\n")
    L.append(f"Duración global (cuadros): {fmt(out['entrada']['cuadros_global'])}\n")
    L.append("### Por familia\n")
    L.append(tabla([(f["familia"], f["n"], f"{f['pct']} %", fmt(f["cuadros"])) for f in ent_fam], ["familia", "n", "%", "cuadros (mediana · p10 · p90)"]))
    L.append("\n### Por tipo exacto (compuesto)\n")
    L.append(tabla([(f["tipo"], f["n"], f"{f['pct']} %", fmt(f["cuadros"])) for f in ent_tipos[:20]], ["tipo", "n", "%", "cuadros"]))
    L.append("\n### Componentes (un evento puede tener varios: fundido+sube+escala…)\n")
    L.append(tabla([(c["valor"], c["n"], f"{c['pct']} %") for c in ent_comp], ["componente", "n", "% de eventos"]))
    L.append("\n## 2. Salida del texto\n")
    L.append(f"Duración global (cuadros): {fmt(out['salida']['cuadros_global'])}\n")
    L.append(tabla([(f["familia"], f["n"], f"{f['pct']} %", fmt(f["cuadros"])) for f in sal_fam], ["familia", "n", "%", "cuadros"]))
    L.append("\n### Por tipo exacto\n")
    L.append(tabla([(f["tipo"], f["n"], f"{f['pct']} %", fmt(f["cuadros"])) for f in sal_tipos[:20]], ["tipo", "n", "%", "cuadros"]))
    L.append("\nNota: «corte» en la salida incluye el texto que es REEMPLAZADO por el siguiente en el mismo lugar (cambio de frase), que no es una animación de salida propia.\n")

    L.append("## 3. Easings (curva de movimiento/escala/opacidad)\n")
    L.append("Entrada: " + (", ".join(f"{c['valor']} {c['n']} ({c['pct']} %)" for c in ent_eas) or "—"))
    L.append("\nSalida: " + (", ".join(f"{c['valor']} {c['n']} ({c['pct']} %)" for c in sal_eas) or "—") + "\n")

    L.append("## 4. Sincronía con la palabra (ms; negativo = el texto entra ANTES de que se diga)\n")
    L.append(tabla([("entrada − inicio de la palabra", fmt(sync_ent, " ms"), sync_ent.get("pct_antes_de_la_palabra(<-30ms)"), sync_ent.get("pct_justo(±30ms)"), sync_ent.get("pct_despues(>30ms)")),
                    ("salida − inicio de la palabra", fmt(sync_sal, " ms"), sync_sal.get("pct_antes_de_la_palabra(<-30ms)"), sync_sal.get("pct_justo(±30ms)"), sync_sal.get("pct_despues(>30ms)"))],
                   ["medida", "mediana · p10 · p90", "% antes", "% justo ±30", "% después"]))
    L.append(f"\nSólo eventos con alineación texto↔palabras ≥ 0,5. Tiempo en pantalla de cada texto (s): {fmt(lect, ' s')}\n")

    L.append("## 5. Posición respecto de la cabeza\n")
    L.append(tabla([(c["valor"], c["n"], f"{c['pct']} %", fmt(rel_hold.get(c["valor"]), " px")) for c in rel_dist], ["relación", "n", "%", "holgura (px)"]))
    L.append("\n## 6. Altura (y del centro, % del cuadro) por tipo de video\n")
    for tv in tipos_video + ["TODOS"]:
        al = altura[tv]
        L.append(f"- **{tv}** ({al['n_refs']} refs, {al['n_eventos']} eventos): y {fmt(al['y_pct'], ' %')} · bandas: " +
                 ", ".join(f"{b['valor']} {b['pct']} %" for b in al["bandas"]))
    L.append(f"\nSubtítulo corrido de cada referencia (`texto_en_video`): y centro {fmt(sub_y, ' %')}; altura fija en {sub_fija}/{sub_hay} refs con subtítulo.\n")

    L.append("## 7. Tamaño de letra\n")
    for tv in tipos_video + ["TODOS"]:
        t = tamano[tv]
        L.append(f"- **{tv}**: alto de letra {fmt(t['alto_letra_px_1080'], ' px')} · ancho del bloque {fmt(t['ancho_pct'], ' %')} · renglones: " +
                 ", ".join(f"{c['valor']} → {c['pct']} %" for c in t["lineas"]))
    L.append(f"\nSubtítulo corrido (alto de letra por ref, aprox. px sobre 1920): {fmt(sub_h, ' px')}\n")

    L.append("## 8. Mayúsculas, caja, tipografía, color, contorno\n")
    L.append(f"Sobre {mayus['n']} eventos con recorte tipográfico: MAYÚSCULAS {mayus['mayusculas_pct']} % · caja de fondo {mayus['caja_de_fondo_pct']} %. "
             f"Subtítulo corrido en mayúsculas: {sub_may}/{sub_hay} refs.")
    L.append("\n- estilo de letra: " + ", ".join(f"{c['valor']} {c['pct']} %" for c in estilo_letra))
    L.append("- color de letra: " + ", ".join(f"{c['valor']} {c['pct']} %" for c in color_letra))
    L.append("- familia (1.ª opción del modelo, SUGERENCIA, varía entre corridas): " + ", ".join(f"{c['valor']} ×{c['n']}" for c in familias))
    L.append(f"- contorno oscuro: {fmt(contorno, ' px')}\n")

    L.append("## 9. Karaoke y destacados\n")
    L.append(f"- Eventos que van sumando palabras (`suma_palabras`): {kar_evs}. Referencias con karaoke/suma: {', '.join(kar_refs) or 'ninguna medida'}.")
    L.append(f"- Destacados de color dentro del texto: {dest_info['eventos_con_destacado']} eventos ({dest_info['pct_eventos']} %) en {dest_info['refs_con_destacado']} refs; colores: " +
             (", ".join(f"{c['valor']} {c['pct']} %" for c in dest_col) or "—") + "\n")

    L.append("## 10. Los 5 «estilos» más repetidos\n")
    L.append("Combinación = tipo EXACTO de entrada → familia de salida | banda de altura | destacado de color; caja, mayúsculas y color de letra son la moda de los eventos con recorte tipográfico medido (≤6 por referencia). Ordenados por cantidad de referencias distintas y luego de eventos.\n")
    for i, s in enumerate(estilos, 1):
        L.append(f"### Estilo {i}: {s['estilo']}\n")
        L.append(f"{s['n_eventos']} eventos en {s['n_refs']} referencias · entrada {fmt(s['cuadros_entrada'], ' cuadros')}\n")
        for ex in s["ejemplos"]:
            png = f" · recorte: `{ex['recorte_png']}`" if ex["recorte_png"] else " · (sin recorte png)"
            L.append(f"- {ex['ref']} @ {ex['segundo']} s «{ex['texto']}»{png}")
        L.append("")

    L.append("## 11. Cómo se compara con nuestro estándar\n")
    dr = comp["datos_referencias"]
    L.append("Fuente del estándar: `reglas/SUBS-CARTELES-OVERLAYS.md`. Sólo datos, sin cambiar reglas.\n")
    filas = [
        ("Subtítulo: estilo", CASA["sub_estilo"], f"mayúsculas en {dr['sub_mayusculas_en_refs_con_sub']} refs con sub; altura fija en {dr['sub_altura_fija']}; karaoke/suma en {len(kar_refs)} refs"),
        ("Subtítulo: altura", CASA["sub_y"], f"y centro mediana {fmt(sub_y, ' %')}"),
        ("Texto en pantalla: altura", "arriba de la cabeza (hook) / banda del subtítulo; nunca sobre cabeza o cuello", f"y mediana {fmt(ay, ' %')}; sobre cara/cuello {dr['pct_texto_sobre_cara_o_cuello']} % de los eventos con relación medida, sin persona {dr['pct_sin_cara_en_cuadro']} %"),
        ("Texto en pantalla: tamaño", f"ascendente {CASA['ascendente_px']} px · presets {CASA['preset_chica_px']} / {CASA['preset_grande_px']} px", f"alto de letra {fmt(dr['alto_letra_px'], ' px')}"),
        ("Entrada", CASA["entrada_preset"], f"corte seco {dr['entrada_corte_pct']} % · escala/pop {dr['entrada_escala_pop_pct']} % · desliza {dr['entrada_desliza_pct']} % · fundido solo {dr['entrada_fundido_solo_pct']} %; duración {fmt(out['entrada']['cuadros_global'], ' cuadros')}"),
        ("Sincronía con la voz", CASA["entrada_vs_palabra"], f"entrada vs palabra {fmt(sync_ent, ' ms')}"),
        ("Color / caja", CASA["color"], f"letra {', '.join(c['valor'] + ' ' + str(c['pct']) + '%' for c in color_letra[:3])}; caja {dr['caja_pct']} %; mayúsculas {dr['mayusculas_pct']} %; destacado de color {dr['destacado_pct']} % de los eventos"),
        ("Cabeza", CASA["cabeza"], f"{dr['pct_texto_sobre_cara_o_cuello']} % de los textos con persona caen sobre cara/cuello"),
    ]
    L.append(tabla(filas, ["aspecto", "estándar de la casa", "referencias (medido)"]))
    L.append("\n### Lectura (parecidos y diferencias, sólo datos)\n")
    for t in comp_texto(dr, sync_ent, ay, sub_y):
        L.append("- " + t)
    L.append("\n## Límites\n")
    L.append("- Los subtítulos que cambian de frase cuentan como eventos: en esos, el «escala/pop» puede ser el renglón nuevo y no una animación propia; el porcentaje de escala/pop sobreestima la animación deliberada.\n"
             "- El OCR ubica el evento a 2 fps; la entrada se busca 1 muestra antes. `rmse` alto = fondo que se mueve; una «escala» puede ser un renglón que aparece (ver `advertencia` en cada texto_ref.json).\n"
             "- «Tipo de video» = con persona si ≥30 % de los textos tienen una cara en cuadro (YuNet); no distingue quién habla.\n"
             "- La familia tipográfica es una sugerencia del modelo ONNX local. Los colores de destacado son aproximados por proporción de caracteres.\n"
             "- Tipografía (mayúsculas, caja, color) sólo está medida en los ≤6 recortes por referencia.\n")
    (d / "BIBLIOTECA-TEXTO-REFERENCIAS.md").write_text("\n".join(L), encoding="utf8")
    print(f"OK {len(refs)} refs · {N} eventos → {d / 'BIBLIOTECA-TEXTO-REFERENCIAS.md'}")
    return 0


def comp_texto(dr, sync_ent, ay, sub_y):
    t = []
    ent_main = max([("corte seco", dr["entrada_corte_pct"]), ("escala/pop", dr["entrada_escala_pop_pct"]),
                    ("desliza", dr["entrada_desliza_pct"]), ("fundido solo", dr["entrada_fundido_solo_pct"])], key=lambda x: x[1])
    t.append(f"Entrada: lo más usado en las referencias es {ent_main[0]} ({ent_main[1]} %); el estándar de presets es fundido+subida (chica) / pop 106 % (GRANDE): "
             f"escala/pop aparece en {dr['entrada_escala_pop_pct']} % y desliza en {dr['entrada_desliza_pct']} %.")
    if sync_ent.get("n"):
        t.append(f"Sincronía: el texto entra a una mediana de {sync_ent['mediana']} ms de la palabra "
                 f"({'antes' if sync_ent['mediana'] < 0 else 'después'}); {sync_ent.get('pct_antes_de_la_palabra(<-30ms)')} % entra antes de que se diga.")
    if sub_y.get("n"):
        t.append(f"Altura: el subtítulo de las referencias está a y≈{sub_y['mediana']} % (estándar: al medio, ≈50 %); el texto en pantalla a y≈{ay['mediana']} %.")
    t.append(f"Cabeza: {dr['pct_texto_sobre_cara_o_cuello']} % de los textos con persona en cuadro caen sobre cara/cuello en las referencias; en la casa es regla dura no tapar cabeza ni cuello (diferencia a tener en cuenta al replicar).")
    t.append(f"Estilo: caja de fondo {dr['caja_pct']} %, mayúsculas {dr['mayusculas_pct']} %, destacado de color {dr['destacado_pct']} % de los textos; "
             "el estándar es blanco, sin amarillo salvo pedido, cajas redondeadas y sentence-case en el subtítulo.")
    return t


if __name__ == "__main__":
    sys.exit(main())
