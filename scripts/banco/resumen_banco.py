# -*- coding: utf-8 -*-
"""Resumen del banco DESDE EL ÍNDICE LOCAL (tarea 3 de `BANCO CLIPS MENTRA LABS/_SIGUIENTE-SESION.md`).
No mira imágenes ni mueve nada: lee `_INDICE_LOCAL/*.jsonl` tal como estén (sirve con la corrida a medias)
y escribe una PROPUESTA de descarte/cuarentena para que Leandro decida.

    python scripts/banco/resumen_banco.py                 # → _RESUMEN_BANCO.md + _RESUMEN_BANCO.json
    python scripts/banco/resumen_banco.py --dup 0.95      # umbral de duplicado (coseno SigLIP, cuadro a cuadro)

Criterios (del spec y de la cola):
  texto quemado  ocr.tiene_texto                      → se lee la lista con criterio (el OCR trae basura)
  noche          siglip.noche ≥ 0,55                  → AVISO, no veredicto
  exterior       siglip.exterior ≥ 0,55               → AVISO (regla: ninguna escena en la calle)
  quieto         retención score < 0,10 y avance < 3 %/s
  boca que habla cara.habla_probable                  → b-roll mudo con boca en movimiento = a-roll sin sonido
  duplicado      coseno SigLIP ≥ umbral en los 3 cuadros (mín. de los 3, no la media)
"""
import argparse
import base64
import collections
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import indexar_local as il  # noqa: E402

import difflib
import re

# ⚠ Medido el 2026-09-24 sobre los 716: 214 clips con texto (30 %), y el grueso era LA ETIQUETA DEL FRASCO
# (MENTRA 89 · 60ML 73 · LABS 57 · CLARIDAD 36 · BIENESTAR 28…). Eso no es un defecto. Se separa en:
#   marca   todo lo leído es etiqueta (con tolerancia a errores del OCR: «MENIRA», «SIENESTAR»)
#   numeros sólo cifras/hora/fecha corta (relojes, calendarios) → se mira con criterio, no se descarta
#   ajeno   cualquier otra cosa (inglés, CTA quemado, activos de la fórmula vieja) → cuarentena
MARCA = ["MENTRA", "LABS", "MENTRALABS", "60ML", "ML", "CLARIDAD", "BIENESTAR", "ENERGIA", "ENFOQUE",
         "RENDIMIENTO", "DESCANSO", "EQUILIBRIO", "INDUSTRIA", "ARGENTINA", "INDUSTRIAARGENTINA", "GOTERO",
         # 2ª pasada: están en la etiqueta real (decenas de clips de frasco/real y unboxing)
         "SUPLEMENTO", "ALIMENTARIO", "LIQUIDO", "OIDOS"]
_MARCA_LARGO = sorted(MARCA, key=len, reverse=True)


def _es_marca(tok):
    if any(difflib.SequenceMatcher(None, tok, m).ratio() >= 0.75 or (len(tok) >= 3 and tok in m) for m in MARCA):
        return True
    resto = tok                                   # el OCR pega palabras: «SUPLEMENTOALIMENTARIOLIQUIDO»
    for m in _MARCA_LARGO:
        resto = resto.replace(m, "")
    return len(resto) <= 2


def _parece_marca(tok):
    return max(difflib.SequenceMatcher(None, tok, m).ratio() for m in MARCA) >= 0.5


def clase_texto(textos):
    """→ (clase, tokens). ⚠ La 2ª pasada (2026-09-24) separó la ETIQUETA DEFORMADA («MENIHA», «SLENENTAR»):
    puede ser el motor inventando letras (defecto) o el OCR leyendo mal una etiqueta chica en movimiento —
    sin mirar no se sabe, así que va a la capa 2 (Gemini), no a cuarentena."""
    ajeno, deform, nums = [], [], []
    for t in textos:
        for tok in re.findall(r"[A-ZÁÉÍÓÚÑ0-9:]+", t.upper()):
            if len(tok) <= 2 and not tok.isdigit():
                continue                                   # basura del OCR («BS», «RM»)
            if re.fullmatch(r"[0-9:]+(AM|PM)?", tok):
                nums.append(tok)
            elif _es_marca(tok):
                continue
            elif _parece_marca(tok):
                deform.append(tok)
            else:
                ajeno.append(tok)
    if ajeno:
        return "ajeno", ajeno
    if deform:
        return "deformada", deform
    return ("numeros" if nums else "marca"), nums


def problemas_gemini(v):
    """Lo que Gemini ve y rompe una regla de la casa → lista de motivos (vacía = el clip está limpio)."""
    es3d = str(v.get("estilo", "")).startswith("3d")
    m = []
    if v.get("noche") is True and not es3d:                  # el 3D oscuro/GOLDEN está exento
        m.append("noche")
    if v.get("calle") is True or (v.get("exterior") is True and not es3d):
        m.append("calle" if v.get("calle") is True else "exterior")
    tv = str(v.get("texto_visible") or "").strip()
    if tv and clase_texto([tv])[0] == "ajeno":
        m.append(f"texto «{tv[:40]}»")
    m += [e for e in v.get("elementos_problema") or [] if e in ("logo-ajeno", "marca-de-agua", "interfaz-grafica")]
    if any(p.get("boca_se_mueve_como_hablando") for p in v.get("personas") or []):
        m.append("habla")
    gb = v.get("gotero_en_boca") or {}
    m += [f"gotero: {x}" for x in ("lengua_afuera", "gotas_cayendo", "cabeza_atras") if gb.get(x)]
    # ⚠ «ámbar» casi siempre es el VIDRIO del frasco cerrado (22 de 25, 2026-09-24). La regla del líquido
    # ROSA sólo aplica con el gotero AFUERA: se exige que el color hable del gotero o que la descripción lo
    # muestre fuera (levanta el gotero · gotas · pipeta · mostrando el líquido).
    col = str((v.get("frasco_mentra") or {}).get("liquido_color", "")).lower().replace("á", "a")
    desc = str(v.get("descripcion", "")).lower()
    afuera = "gotero" in col or re.search(r"levanta\w* el gotero|gotas|pipeta|mostrando el l[ií]quido", desc)
    if ("ambar" in col or "dorado" in col or "amarillo" in col) and "no visible" not in col and afuera:
        m.append("líquido ámbar (gotero afuera)")
    if v.get("pasa_algo") == "no":
        m.append("no pasa nada")
    return m


UMBRAL_NOCHE = 0.55
UMBRAL_EXTERIOR = 0.55


def ok(modulo, clips):
    h = il.hechos(modulo)
    return {k: r["datos"] for k, r in h.items() if k in clips and not r.get("error") and "datos" in r}


def embeddings(clips):
    out = {}
    for k, r in il.hechos("siglip").items():
        if k in clips and not r.get("error") and "datos" in r:
            d = r["datos"]
            e = np.frombuffer(base64.b64decode(d["emb_b64"]), dtype=np.float16).astype(np.float32)
            e = e.reshape(-1, d["emb_dim"])
            out[k] = e / np.linalg.norm(e, axis=1, keepdims=True)
    return out


def duplicados(emb, umbral):
    ks = sorted(emb)
    if len(ks) < 2:
        return [], []
    n_fr = min(e.shape[0] for e in emb.values())
    E = np.stack([emb[k][:n_fr] for k in ks])            # clips x cuadros x dim
    sims = np.stack([E[:, i] @ E[:, i].T for i in range(n_fr)])  # cuadros x clips x clips
    smin = sims.min(axis=0)                                # el par tiene que parecerse en TODOS los cuadros
    np.fill_diagonal(smin, -1)
    iu = np.triu_indices(len(ks), 1)
    dist = smin[iu]
    pares = [(ks[i], ks[j], round(float(smin[i, j]), 4)) for i, j in zip(*iu) if smin[i, j] >= umbral]
    return sorted(pares, key=lambda p: -p[2]), dist


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dup", type=float, default=0.95)
    a = ap.parse_args()
    clips = {il.rel(p) for p in il.clips_del_banco()}
    meta, ret, ocr, cara, sig = (ok(m, clips) for m in ("meta", "retencion", "ocr", "cara", "siglip"))

    todo_texto = {k: [t["texto"] for t in d["textos"]] for k, d in ocr.items() if d.get("tiene_texto")}
    clases = {k: clase_texto(v) for k, v in todo_texto.items()}
    # ⚠ Texto ajeno FIRME = conf ≥0,85 y presente en ≥2 de los 5 cuadros (el quemado persiste; la lectura
    # suelta de un cuadro es casi siempre el OCR sobre una etiqueta chica o una textura) → cuarentena.
    # El resto del ajeno va a la capa 2, igual que la etiqueta deformada.
    firme = lambda k: [t["texto"] for t in ocr[k]["textos"] if t["conf"] >= 0.85 and len(set(t["en_t"])) >= 2
                       and clase_texto([t["texto"]])[0] == "ajeno"]
    texto = {k: firme(k)[:6] for k, (c, _) in clases.items() if c == "ajeno" and firme(k)}
    ajeno_suelto = {k: toks[:6] for k, (c, toks) in clases.items() if c == "ajeno" and not firme(k)}
    texto_num = {k: todo_texto[k][:6] for k, (c, _) in clases.items() if c == "numeros"}
    deformada = {k: toks[:6] for k, (c, toks) in clases.items() if c == "deformada"}
    texto_marca = sorted(k for k, (c, _) in clases.items() if c == "marca")
    # ⚠ Medido 2026-09-24: 277 de 716 salían «noche», ~190 eran 3D (circulacion, cerebro-nervio, 3d) — el
    # render sobre fondo oscuro / GOLDEN está EXENTO de la regla (escena vs. render). Sólo cuenta escena real.
    # En UGC sí coincide con la luma medida: luma <60 → 28/28 noche; luma ≥120 → 0/54.
    noche = {k: d["zero_shot"]["noche"] for k, d in sig.items()
             if d["zero_shot"].get("noche", 0) >= UMBRAL_NOCHE and d["zero_shot"].get("render3d", 0) < 0.5}
    exterior = {k: d["zero_shot"]["exterior"] for k, d in sig.items()
                if d["zero_shot"].get("exterior", 0) >= UMBRAL_EXTERIOR}
    # ⚠ Dos casos distintos (medido sobre 275 clips: 80 quietos enteros, sólo 29 sin ninguna ventana útil):
    # el clip quieto ENTERO pero con una ventana de 2 s que retiene NO se descarta — se usa ese tramo.
    quietos = {k: d for k, d in ret.items()
               if d.get("total") and d["total"].get("score", 1) < 0.10 and d["total"].get("avance", 99) < 3.0}
    mv_ok = lambda d: d.get("mejor_ventana") and (d["mejor_ventana"]["score"] >= 0.10
                                                  or d["mejor_ventana"]["avance"] >= 3.0)
    quieto = {k: d["total"] for k, d in quietos.items() if not mv_ok(d)}
    tramo = {k: d["mejor_ventana"] for k, d in quietos.items() if mv_ok(d)}
    habla = {k: d for k, d in cara.items() if d.get("habla_probable")}
    emb = embeddings(clips)
    pares, dist = duplicados(emb, a.dup)

    cobertura = {m: len(x) for m, x in (("meta", meta), ("retencion", ret), ("ocr", ocr), ("cara", cara),
                                         ("siglip", sig))}
    motivos = {}
    for nombre, grupo in (("texto", texto), ("noche", noche), ("exterior", exterior), ("quieto", quieto),
                          ("habla", habla)):
        for k in grupo:
            motivos.setdefault(k, []).append(nombre)
    for x, y, s in pares:
        motivos.setdefault(y, []).append(f"dup≈{x.rsplit('/', 1)[-1][:40]} ({s})")

    L = [f"# Resumen del banco — desde el índice local", "",
         f"Clips en el banco: **{len(clips)}** · cobertura por módulo: "
         + " · ".join(f"{m} {n}" for m, n in cobertura.items()), "",
         "⚠ **Es una PROPUESTA. No se movió nada.** Noche/exterior son avisos de SigLIP, no veredictos; "
         "el OCR trae basura (se lee con criterio).", ""]
    if len(dist):
        q = np.percentile(dist, [50, 99, 99.9])
        L += [f"Distribución del coseno mínimo entre pares ({len(dist)} pares): mediana {q[0]:.3f} · "
              f"p99 {q[1]:.3f} · p99,9 {q[2]:.3f} · umbral usado {a.dup}", ""]

    def seccion(tit, d, fmt):
        L.extend([f"## {tit} — {len(d)}", ""])
        for k in sorted(d):
            L.append(f"- `{k}` — {fmt(d[k])}")
        L.append("")

    seccion("Texto AJENO quemado, FIRME (conf ≥0,85 en ≥2 de 5 cuadros)", texto,
            lambda v: " · ".join(f"«{t}»" for t in v))
    seccion("Texto ajeno SUELTO (un solo cuadro → capa 2 Gemini, no a cuarentena)", ajeno_suelto,
            lambda v: " · ".join(f"«{t}»" for t in v))
    seccion("Sólo números / hora (reloj, calendario — mirar con criterio, no va a cuarentena)", texto_num,
            lambda v: " · ".join(f"«{t}»" for t in v))
    seccion("Etiqueta DEFORMADA o mal leída (→ capa 2 Gemini, no a cuarentena)", deformada,
            lambda v: " · ".join(f"«{t}»" for t in v))
    L.extend([f"Sólo etiqueta del frasco (no es defecto): **{len(texto_marca)}** clips.", ""])
    seccion("Noche (aviso SigLIP ≥0,55)", noche, lambda v: f"{v:.2f}")
    seccion("Exterior (aviso SigLIP ≥0,55)", exterior, lambda v: f"{v:.2f}")
    seccion("Quietos SIN tramo útil (clip y mejor ventana 2 s: retención <0,10 y avance <3 %/s)", quieto,
            lambda v: f"score {v.get('score')} · avance {v.get('avance')}")
    L.append("> No van a cuarentena: quietos enteros pero con UNA ventana de 2 s que retiene → se usa ese tramo.\n")
    seccion("Quietos con tramo útil (usar sólo la ventana)", tramo,
            lambda v: f"{v['desde']}–{v['hasta']} s · score {v['score']} · avance {v['avance']}")
    seccion("Boca que habla (mediapipe)", habla,
            lambda v: f"variación {v.get('boca_variacion')} · a cámara {v.get('mira_camara_frac')}")
    L.extend([f"## Duplicados probables (SigLIP ≥{a.dup} en los 3 cuadros) — {len(pares)} pares", ""])
    L += [f"- `{x}` ≈ `{y}` — {s}" for x, y, s in pares] + [""]
    # ---- propuesta POR CERTEZA (2026-09-24) — lo firme se puede apartar sin mirar; lo demás, no
    luma = lambda k: (ret.get(k, {}).get("total") or {}).get("luma", 999)
    noche_firme = sorted(k for k in noche if luma(k) < 60)          # UGC luma <60 → 28/28 noche
    aroll = sorted(k for k in habla if "HOOKANIM" in k or "_ritmo" in k)   # a-roll con lipsync guardado en el banco
    dup_ident = [(x, y) for x, y, s in pares if s >= 0.999]
    # mismo clip re-publicado con prefijo de tema (`CEREBRO__…`). Sin prefijo en ninguno de los dos = dos TOMAS
    # distintas del mismo prompt («… (1).mp4»): no es duplicado. Leandro 2026-09-24: queda el RECORTE.
    pref = lambda k: re.match(r"^[A-Z_]+__", k.rsplit("/", 1)[-1])
    dup_gen = [(x, y, s) for x, y, s in pares if s < 0.999 and (pref(x) or pref(y))]
    firme_set = set(texto) | set(noche_firme) | set(aroll) | {y for _, y in dup_ident}
    L.extend(["## PROPUESTA POR CERTEZA", "",
              f"**A · FIRME, se puede apartar sin mirar — {len(firme_set)} clips**: texto ajeno firme {len(texto)} · "
              f"noche real con luma <60 {len(noche_firme)} · a-roll con lipsync dentro del banco {len(aroll)} · "
              f"copias byte-idénticas {len(dup_ident)}", "",
              f"**B · DECIDE LEANDRO — {len(dup_gen)} pares de misma generación**: la copia con prefijo de tema suele "
              "ser la toma ENTERA (6/8 s nativos) y la plana un RECORTE — no son basura, son dos versiones.", ""]
             + [f"- `{x}` ↔ `{y}` ({s})" for x, y, s in dup_gen] +
             ["", f"**C · A MIRAR (capa 2 Gemini)**: etiqueta deformada + texto suelto {len(deformada) + len(ajeno_suelto)} · "
              f"noche real con luma ≥60 {len(noche) - len(noche_firme)} · exterior {len(exterior)} · "
              f"boca que habla (sin los a-roll) {len(habla) - len(aroll)} · quietos sin tramo {len(quieto)}", ""])
    # ---- CAPA 2: lo que vio Gemini sobre el grupo C → confirmado (con qué) o despejado
    C = (set(deformada) | set(ajeno_suelto) | set(noche) | set(exterior) | set(habla) | set(quieto)) - firme_set
    gf = il.BANCO / "_INDICE_GEMINI.json"
    gem = json.loads(gf.read_text(encoding="utf-8")) if gf.exists() else {}
    confirmado, despejado, sin_gemini = {}, [], []
    for k in sorted(C):
        v = gem.get(k)
        if not v or "descripcion" not in v:
            sin_gemini.append(k)
            continue
        m = problemas_gemini(v)
        if m:
            confirmado[k] = m
        else:
            despejado.append(k)
    # el RESTO del banco (ni firme ni grupo C): Gemini puede ver lo que el índice local no (marca de agua, logos)
    resto_mal = {k: problemas_gemini(gem[k]) for k in sorted(clips - C - firme_set)
                 if "descripcion" in gem.get(k, {}) and problemas_gemini(gem[k])}
    resto_mirado = sum(1 for k in clips - C - firme_set if "descripcion" in gem.get(k, {}))
    L.extend(["## CAPA 2 — lo que vio Gemini sobre el grupo C", "",
              f"Confirmado **{len(confirmado)}** · despejado **{len(despejado)}** · sin mirar todavía **{len(sin_gemini)}**",
              "", "### Confirmado (Gemini ve el problema)", ""]
             + [f"- `{k}` — {', '.join(v)}" for k, v in confirmado.items()]
             + ["", "### Despejado (Gemini no ve ningún problema: se usa normal)", ""]
             + [f"- `{k}`" for k in despejado] + [""]
             + [f"## CAPA 2 — el RESTO del banco: Gemini ve problemas en **{len(resto_mal)}** de "
                f"{resto_mirado} mirados (de {len(clips - C - firme_set)})", ""]
             + [f"- `{k}` — {', '.join(v)}" for k, v in resto_mal.items()] + [""])
    # ---- PERSONAS (ArcFace): misma persona entre clips + género. Medido 2026-09-24 sobre 99 clips con
    # género en el nombre: coincide 89 (90 %); los errores son voto dividido (0,6-0,67) o la cara más grande
    # es OTRA persona («she glances at him»). Por eso: género «dudoso» entre 0,34 y 0,66, y fuera el 3D (el
    # detector ve «caras» en renders y los mete en grupos de personas reales).
    arc = {k: r["datos"] for k, r in il.hechos("arcface").items() if k in clips and "datos" in r
           and r["datos"].get("caras") and (sig.get(k, {}).get("zero_shot", {}).get("render3d", 0) < 0.5)}
    genero = {k: ("dudoso" if 0.34 <= d["genero_frac_hombre"] <= 0.66 else d["genero"]) for k, d in arc.items()}
    grupos_p = []
    if len(arc) > 1:
        from arcface_banco import emb_de
        ks = sorted(arc)
        E = np.stack([emb_de(arc[k]) for k in ks])
        E /= np.linalg.norm(E, axis=1, keepdims=True)
        S = E @ E.T
        par = list(range(len(ks)))

        def raiz(i):
            while par[i] != i:
                par[i] = par[par[i]]
                i = par[i]
            return i
        for i in range(len(ks)):
            for j in range(i + 1, len(ks)):
                if S[i, j] >= 0.50:      # 0,45 separa bien pares, pero encadenado mezclaba géneros
                    par[raiz(i)] = raiz(j)
        gg = {}
        for i in range(len(ks)):
            gg.setdefault(raiz(i), []).append(ks[i])
        for v in gg.values():
            if len(v) > 1:
                gs = {genero[k] for k in v} - {"dudoso"}
                grupos_p.append({"clips": v, "genero": gs.pop() if len(gs) == 1 else "MEZCLADO (revisar)"})
        grupos_p.sort(key=lambda x: -len(x["clips"]))
    L.extend([f"## PERSONAS (ArcFace) — {len(arc)} clips con cara real · género: "
              + " · ".join(f"{g} {n}" for g, n in collections.Counter(genero.values()).most_common()), "",
              "Un grupo = la misma persona en varios clips: **no usar dos del mismo grupo en una pieza** salvo que "
              "sea el avatar de esa pieza. El género sirve para que el b-roll de situación respete al avatar.", ""])
    for n, gp in enumerate(grupos_p, 1):
        L.append(f"- **P{n:02d}** ({gp['genero']}, {len(gp['clips'])}): " + " · ".join(f"`{k}`" for k in gp["clips"]))
    L.append("")
    L.extend([f"## Todos los motivos juntos — {len(motivos)} clips", ""])
    L += [f"- `{k}` — {', '.join(v)}" for k, v in sorted(motivos.items(), key=lambda kv: (-len(kv[1]), kv[0]))]

    il.BANCO.joinpath("_RESUMEN_BANCO.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    il.BANCO.joinpath("_RESUMEN_BANCO.json").write_text(json.dumps(
        {"cobertura": cobertura, "texto": texto, "texto_numeros": texto_num, "etiqueta_deformada": deformada, "ajeno_suelto": ajeno_suelto,
         "capa2": sorted(set(deformada) | set(ajeno_suelto)), "A_firme": sorted(firme_set), "C_confirmado": confirmado, "C_despejado": despejado,
         "C_sin_gemini": sin_gemini, "genero": genero, "personas": grupos_p,
         "B_misma_generacion": dup_gen,"texto_marca": texto_marca, "noche": noche, "exterior": exterior, "quieto": quieto,
         "quieto_con_tramo": tramo, "habla": sorted(habla), "duplicados": pares, "motivos": motivos}, ensure_ascii=False, indent=1),
        encoding="utf-8")
    print(f"cobertura {cobertura}")
    print(f"texto ajeno firme {len(texto)} (+{len(ajeno_suelto)} suelto · {len(texto_num)} números ·{len(deformada)} etiqueta deformada ·{len(texto_marca)} sólo etiqueta) · noche {len(noche)} · exterior {len(exterior)} · quieto {len(quieto)} (+{len(tramo)} con tramo) · "
          f"habla {len(habla)} · pares dup {len(pares)} · propuesta {len(motivos)}")
    print("→ _RESUMEN_BANCO.md")


if __name__ == "__main__":
    main()
