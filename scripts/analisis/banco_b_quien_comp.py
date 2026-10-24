# -*- coding: utf-8 -*-
"""BANCO B · quien (aroll/broll/placa) y composicion (full/split_h/split_v/insert/pip) por plano, SIN Gemini.

    .venv-voz/Scripts/python.exe scripts/analisis/banco_b_quien_comp.py [--cortes] [--detalle] [--todo]

Ingredientes (todo local; caches de banco_b_features.py y banco_b_boca.py): YOLOv8n-pose (personas, PIP), mediapipe
(cara y apertura de boca contra la voz = banco_b_habla.combo), rembg u2net_human_seg (silueta, cache), OCR del sistema
(_paso-A/_ocr, local) y geometria contra el a-roll limpio (banco_b_geom, sobre `caja_sobre_aroll`).
Los umbrales son UNICOS para todas las referencias y se eligieron sobre R68 (R69 es el control ciego: no se toco).

Modos de frontera de plano:
  default   las fronteras de la VERDAD (aisla al clasificador de la segmentacion)
  --cortes  las fronteras que detecta transiciones_video.detectar() (el sistema real, sin verdad)
Escribe _banco/B/sistema[_cortes]/<ref>.json en el esquema de la verdad para `sistema_vs_auditoria.py`.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import banco_b_habla as H  # noqa: E402
from banco_b_agregar import FPS_G, agregar_plano, cargar_cache  # noqa: E402
from banco_b_comun import BANCO, REFS, VERDAD, VIDEOS, guardar, hasta_de, planos_verdad, verdad  # noqa: E402
from banco_b_geom import bandas, cambio_vs_aroll, seam_cobertura  # noqa: E402
from caja_sobre_aroll import caja_de_plano, decodificar  # noqa: E402

# --- umbrales (unicos, sobre R68) -------------------------------------------------------------------------------
U_HABLA = 0.835        # banco_b_habla.combo: AUC 0,99, 91/92 (LOO 91/92) sobre R68
PERS_MIN = 0.05        # area de la persona mas grande para contar "hay persona"
COV_AROLL = 0.08       # cambio contra el a-roll limpio por debajo del cual el plano ES a-roll sin nada encima
T_BANDA = 0.25         # fraccion de columnas/filas cambiadas para contar una banda
PLACA_LINEAS = 5       # lineas de OCR persistentes (texto de la IMAGEN) sin persona para ser una placa
SEAM_COB, SEAM_MARG, SEAM_FRAC = 0.78, 0.21, (0.45, 0.62)
SEAM_CONS = 0.82      # cobertura de costura dura exigida EN la costura de consenso (a-roll arriba coincide)
STD_MIN = 18.0        # la parte que "coincide" con el a-roll debe tener textura (no un fondo oscuro liso)


def ocr_lineas(ref):
    p = VERDAD / "_paso-A" / "_ocr" / f"{ref.split('-')[-1]}.json"
    return json.loads(p.read_text(encoding="utf8"))["lineas"] if p.exists() else []


def texto_persistente(lineas, t0, t1, margen=0.12, ts=None):
    """(lineas distintas con >= 70 % de los cuadros de OCR del plano, bandas verticales distintas): texto de la IMAGEN
    (titulo, lista, boton), no del subtitulo, que cambia. `ts` = tiempos de los cuadros que SE leyeron con OCR (OCR por
    muestras): n = cuantos caen en el plano. Sin `ts` se asume OCR completo a 2 fps."""
    a, b = t0 + margen * (t1 - t0), t1 - margen * (t1 - t0)
    n = max(1, int(round((b - a) * 2))) if ts is None else max(1, sum(1 for t in ts if a <= t < b))
    por = {}
    for l in lineas:
        if a <= l["t"] < b:
            por.setdefault(l["txt"].strip().lower(), []).append(l)
    pers = [v for k, v in por.items() if len(v) >= max(2, 0.7 * n) and len(k) >= 3]
    bandas_y = {round(np.mean([(l["y0"] + l["y1"]) / 2 for l in v]) * 12) for v in pers}
    return len(pers), len(bandas_y)


def medir_planos(planos, fr_f, alfa, gris, S, lineas=None, ocr_fn=None, costuras=True):
    """Lista de dicts por plano con features + habla + texto persistente, desde datos EN MEMORIA (sin verdad ni rutas de R68).
    fr_f/alfa = banco_b_features.extraer · gris = cuadros grises a FPS_G · S = banco_b_habla.series_de.
    Texto de la imagen (placa): `lineas` = OCR completo a 2 fps, o `ocr_fn([(t0, t1), ...]) -> [(lineas, ts), ...]` (OCR por
    muestras: se llama SOLO con los planos sin persona, los unicos que pueden ser una placa)."""
    out = []
    for p in planos:
        m = agregar_plano(p, fr_f, alfa, gris, costuras=costuras)
        h = H.medir_plano(S, p["t0"], p["t1"])
        m["habla_combo"] = h.get("combo")
        m["hablando"] = bool(h.get("combo") is not None and h["combo"] > U_HABLA and h.get("cara_frac", 0) >= 0.4)
        m["txt_pers"], m["txt_filas"] = 0, 0
        if lineas is not None:
            m["txt_pers"], m["txt_filas"] = texto_persistente(lineas, p["t0"], p["t1"])
        out.append({**m, **{k: p.get(k) for k in ("quien", "composicion", "tipo_imagen", "desc", "costura", "caja")}})
    if lineas is None and ocr_fn is not None:
        sin = [i for i, q in enumerate(out) if not hay_persona(q)]
        for i, (lin, ts) in zip(sin, ocr_fn([(out[i]["t0"], out[i]["t1"]) for i in sin])):
            out[i]["txt_pers"], out[i]["txt_filas"] = texto_persistente(lin, out[i]["t0"], out[i]["t1"], ts=ts)
    return out


def medir_ref(ref, planos=None):
    """(lista de dicts por plano con features + habla + OCR, cuadros grises 5 fps) — la verdad de R68 y sus cachés (banco)."""
    planos = planos if planos is not None else planos_verdad(ref)
    fr_f, alfa = cargar_cache(ref)
    gris = decodificar(VIDEOS / f"{ref}.mp4", FPS_G, hasta_de(ref))
    S = H.series(ref)
    return medir_planos(planos, fr_f, alfa, gris, S, lineas=ocr_lineas(ref)), gris


def hay_persona(q):
    return bool((q["pers_frac"] >= 0.5 and (q["pers_area"] or 0) >= PERS_MIN) or q["cara_frac"] >= 0.5)


BOT_ESCRITORIO = 0.7   # 24-10 (R75 t8): persona sentada TRAS un escritorio/laptop: YOLO le da la caja hasta ~0,78 (el cuerpo de
                       # abajo está tapado), no hasta 1,0. Con la regla vieja (>= 0,9) el doctor de 10 planos no era a-roll «limpio»
                       # y el único limpio era una mujer de b-roll → todo el doctor «cambia 0,67: otro plano entero» → b-roll.
AREA_ESCRITORIO = 0.5  # ... pero sólo si ocupa el cuadro (>= 0,5 del alto) y la cara se ve en TODO el plano (una costura/split no).
CARA_ESCRITORIO = 0.9


def caja_hasta_abajo(q):
    """La caja de la persona llega hasta abajo del cuadro (no la corta una costura): >= 0,9; o, persona grande de cara siempre
    visible (sentada tras un escritorio), >= BOT_ESCRITORIO."""
    bot = q["pers_bot"] or 0
    return bool(bot >= 0.9 or (bot >= BOT_ESCRITORIO and (q["pers_area"] or 0) >= AREA_ESCRITORIO
                               and (q.get("cara_frac") or 0) >= CARA_ESCRITORIO))


def es_aroll_limpio(q):
    """Una sola persona que HABLA (>= 1 s: en menos la boca no se puede juzgar), de cuerpo grande y con la caja hasta
    abajo (no la corta una costura)."""
    return bool(q["hablando"] and q["t1"] - q["t0"] >= 1.0 and (q["pers_n"] or 0) <= 1.0 and caja_hasta_abajo(q)
                and (q["pers_area"] or 0) >= 0.2)


def refs_aroll(pm, gris, i, fps=FPS_G, k=3):
    """Cuadros limpios del a-roll tomados de OTROS planos que `es_aroll_limpio`, los mas cercanos en el tiempo."""
    cand = [j for j, q in enumerate(pm) if j != i and es_aroll_limpio(q)]
    t = (pm[i]["t0"] + pm[i]["t1"]) / 2
    cand.sort(key=lambda j: min(abs(pm[j]["t0"] - t), abs(pm[j]["t1"] - t)))
    out = []
    for j in cand[:k]:
        q = pm[j]
        for u in (0.2, 0.5, 0.8):
            out.append(gris[min(len(gris) - 1, max(0, int((q["t0"] + u * (q["t1"] - q["t0"])) * fps)))])
    return out


def textura_sin_cambio(gris, q, mask):
    """Desvio del gris del plano (cuadro central) en lo que NO cambia contra el a-roll: un fondo liso/oscuro 'coincide' con
    cualquier a-roll y no prueba nada."""
    f = gris[min(len(gris) - 1, int((q["t0"] + q["t1"]) / 2 * FPS_G))].astype(np.float32)
    m = ~mask
    return float(f[m].std()) if m.sum() > 50 else 0.0


def mejor_seam(gris, q):
    return max((seam_cobertura(gris, FPS_G, q["t0"], q["t1"], e, k=3, escalon=14, pct=25) + (e,) for e in ("h", "v")),
               key=lambda x: x[1] + 0.5 * x[2])


def seam_ok(s):
    return s[0] is not None and s[1] >= SEAM_COB and s[2] >= SEAM_MARG and SEAM_FRAC[0] <= s[0] <= SEAM_FRAC[1]


def clasificar_plano(pm, gris, i):
    """-> (resultado, g, textura): quien, composicion, costura, caja y la razon (para depurar)."""
    q = pm[i]
    r = {"quien": "broll", "composicion": "full", "costura": None, "caja": None, "razon": ""}
    persona = hay_persona(q)
    if not persona and q["txt_pers"] >= PLACA_LINEAS and q["txt_filas"] >= 3:
        r.update(quien="placa", razon=f"sin persona + {q['txt_pers']} lineas de texto fijas en {q['txt_filas']} bandas")
        return r, None, None
    refs = refs_aroll(pm, gris, i)
    g = cambio_vs_aroll(gris, FPS_G, q["t0"], q["t1"], refs) if refs else None
    if g is None:
        # no hay OTRO a-roll limpio con que comparar: ¿es a-roll por si mismo?
        if q["hablando"] and q["t1"] - q["t0"] >= 1.0 and (q["pers_n"] or 0) <= 1.0 and (q["pers_area"] or 0) >= 0.2 and caja_hasta_abajo(q):
            r.update(quien="aroll", razon="persona unica hablando (sin otro a-roll con que comparar)")
            return r, None, None
        s = mejor_seam(gris, q)
        if seam_ok(s):
            r.update(composicion="split_h" if s[3] == "h" else "split_v", costura=s[0],
                     razon=f"costura dura {s[3]} en {s[0]} (cob {s[1]:.2f} marg {s[2]:.2f}), sin a-roll")
        return r, None, None
    b = bandas(g["mask"], t=T_BANDA)
    cov = g["cov"]
    tex = textura_sin_cambio(gris, q, g["mask"])
    if q["hablando"] and cov < COV_AROLL and (q["pers_n"] or 0) <= 1.5:
        r.update(quien="aroll", razon=f"habla y no cambia contra el a-roll (cov {cov:.2f})")
        return r, g, tex
    h, v = b["h"], b["v"]
    if tex < STD_MIN:
        r["razon"] = f"lo que coincide con el a-roll es liso (std {tex:.0f}): no prueba nada"
    elif h and cov < 0.4 and (h[1] - h[0]) < 0.75 and (h[3] - h[2]) >= 0.85 and (h[0] <= 0.08 or h[1] >= 0.92):
        sc = h[0] if h[1] >= 0.92 else h[1]
        r.update(composicion="split_h", costura=round(float(sc), 3),
                 razon=f"franja {h[0]:.2f}-{h[1]:.2f} a todo el ancho contra el a-roll (std {tex:.0f})")
    elif v and cov < 0.4 and (v[1] - v[0]) < 0.75 and (v[3] - v[2]) >= 0.85 and (v[0] <= 0.08 or v[1] >= 0.92):
        sc = v[0] if v[1] >= 0.92 else v[1]
        r.update(composicion="split_v", costura=round(float(sc), 3), razon=f"franja vertical {v[0]:.2f}-{v[1]:.2f}")
    elif h and (h[3] - h[2]) >= 0.3 and h[2] > 0.02 and h[3] < 0.98 and (h[1] - h[0]) >= 0.12 and cov < 0.4:
        caja = [round(float(h[2]), 3), round(float(h[0]), 3), round(float(h[3]), 3), round(float(h[1]), 3)]
        # la caja fina: umbral RELATIVO al maximo (un insert que se parece al fondo cambia 30-50 % por fila) y sin el
        # primer cuarto del plano (la apertura crece; el estado estable es el que cuenta) = caja_sobre_aroll.caja_de_plano
        c2 = caja_de_plano(gris, FPS_G, q["t0"], q["t1"], refs)
        if c2 and (c2[2] - c2[0]) >= 0.3 and (c2[3] - c2[1]) >= 0.15 and c2[0] > 0.02 and c2[2] < 0.98:
            caja = c2
        r.update(composicion="insert", caja=caja, razon=f"recuadro con margenes x {caja[0]:.2f}-{caja[2]:.2f} y {caja[1]:.2f}-{caja[3]:.2f}")
    elif q["pip_frac"] >= 0.5:
        r.update(composicion="pip", caja=q["pip_caja"],
                 razon="persona chica pegada abajo-costado con otra figura mayor y el a-roll del video")
    else:
        # cambia (casi) todo: otro plano entero; puede ser un split SIN a-roll visible -> costura dura
        s = mejor_seam(gris, q)
        if cov > 0.4 and seam_ok(s):
            r.update(composicion="split_h" if s[3] == "h" else "split_v", costura=s[0],
                     razon=f"todo cambia + costura dura {s[3]} en {s[0]} (cob {s[1]:.2f} marg {s[2]:.2f})")
        else:
            r["razon"] = f"cambia {cov:.2f}: otro plano entero"
    return r, g, tex


def consenso_costura(pm, gris, res, gs, texs):
    """Los splits de UN video comparten la costura (el layout no cambia entre planos). Con >= 2 splits horizontales medidos
    contra el a-roll y de costura pareja, un plano cuyo cambio contra el a-roll cae SOLO debajo de esa costura (arriba coincide,
    abajo no) es el mismo split aunque el b-roll se parezca al fondo y la banda no destaque."""
    ss = [r["costura"] for r in res if r["composicion"] == "split_h" and r["costura"] and "contra el a-roll" in r["razon"]]
    if len(ss) < 2 or max(ss) - min(ss) > 0.06:
        return 0
    cons = float(np.median(ss))
    n = 0
    for i, (r, g, tex) in enumerate(zip(res, gs, texs)):
        if g is None or r["quien"] != "broll" or r["composicion"] not in ("full", "insert", "pip") or g["cov"] >= 0.4:
            continue
        H_ = g["mask"].shape[0]
        arriba = g["mask"][:int((cons - 0.04) * H_)].mean()
        debajo = g["mask"][int((cons + 0.04) * H_):]
        abajo = debajo.mean()
        ancho = float((debajo.mean(0) > 0.25).mean())      # un split cambia TODO el ancho debajo de la costura; un insert no
        # costura dura a todo lo ancho EN la costura de consenso (+-0,03): la prueba que le falta a un split cuyo b-roll se
        # parece al fondo del a-roll y deja poco cambio medible
        sd = seam_cobertura(gris, FPS_G, pm[i]["t0"], pm[i]["t1"], "h", rango=(cons - 0.03, cons + 0.03), k=3, escalon=14, pct=25)
        if (arriba < 0.05 and abajo > 0.10 and (tex or 0) >= STD_MIN and (ancho >= 0.85 or sd[1] >= SEAM_CONS)):
            r.update(composicion="split_h", costura=round(cons, 3), caja=None,
                     razon=f"costura de consenso {cons:.2f}: arriba coincide ({arriba:.2f}), abajo cambia ({abajo:.2f})")
            n += 1
        else:
            r["razon"] += f" [consenso {cons:.2f}: arriba {arriba:.2f} abajo {abajo:.2f} ancho {ancho:.2f} seam {sd[1]:.2f} std {tex or 0:.0f}]"
    return n


def clasificar(pm, gris):
    """quien / composicion / costura / caja por plano desde las medidas `pm` (medir_planos) -> lista de dicts."""
    out = [clasificar_plano(pm, gris, i) for i in range(len(pm))]
    res, gs, texs = [o[0] for o in out], [o[1] for o in out], [o[2] for o in out]
    consenso_costura(pm, gris, res, gs, texs)
    final = []
    for q, c in zip(pm, res):
        final.append({"t0": q["t0"], "t1": q["t1"], **{k: c[k] for k in ("quien", "composicion", "costura", "caja")},
                      "_razon": c["razon"], "_hablando": q["hablando"], "_combo": q["habla_combo"]})
    return final


def clasificar_ref(ref, planos=None):
    pm, gris = medir_ref(ref, planos)
    return clasificar(pm, gris), pm


def planos_de_cortes(cortes, T):
    """Planos [{t0,t1}] desde los cortes de transiciones_video.detectar()['cortes'] hasta T s (sin verdad, sin tope fijo)."""
    ts = [0.0] + [t for t in cortes if 0.2 < t < T]
    lim = [ts[0]]
    for t in ts[1:]:
        if t - lim[-1] >= 0.25:                # un corte a < 0,25 s del anterior es el mismo (impulsos dobles por 30 fps)
            lim.append(t)
    lim.append(T)
    return [{"t0": a, "t1": b} for a, b in zip(lim, lim[1:])]


def planos_por_cortes(ref):
    """Fronteras que detecta el sistema SIN verdad: cortes de transiciones_video.detectar() (impulsos de diferencia).
    (modo del banco: el horizonte es `hasta_de(ref)`; la integración usa `planos_de_cortes` con la duración real)."""
    from transiciones_video import detectar
    d = detectar(VIDEOS / f"{ref}.mp4")
    return planos_de_cortes(d["cortes"], hasta_de(ref))


def main():
    cortes = "--cortes" in sys.argv
    out_dir = BANCO / ("sistema_cortes" if cortes else "sistema")
    for ref in REFS:
        planos = planos_por_cortes(ref) if cortes else None
        res, pm = clasificar_ref(ref, planos)
        v = verdad(ref)
        guardar(out_dir / f"{ref}.json", {"ref": ref, "dur_s": v["dur_s"],
                                           "planos": [{k: x[k] for k in ("t0", "t1", "quien", "composicion", "costura", "caja")} for x in res]})
        if "--detalle" in sys.argv and not cortes:
            for x, q in zip(res, pm):
                ok = x["quien"] == q["quien"] and x["composicion"] == q["composicion"]
                if not ok or "--todo" in sys.argv:
                    print(ref[-3:], f"{x['t0']:.1f}-{x['t1']:.1f}", "VERDAD", q["quien"][:2], q["composicion"], "| SIS", x["quien"][:2],
                          x["composicion"], x["costura"] or "", "|", x["_razon"], f"hab={x['_hablando']}")
    print("escrito", out_dir)


if __name__ == "__main__":
    main()
