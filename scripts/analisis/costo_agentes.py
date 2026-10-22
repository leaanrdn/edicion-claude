# -*- coding: utf-8 -*-
"""costo_agentes.py — AUDITORÍA de costo de los agentes de una sesión, medida sobre sus transcripciones.

    python scripts/analisis/costo_agentes.py <carpeta subagents/ de la sesión> [--json salida.json]

Por agente: pasos (mensajes del asistente), tokens por paso (usage real: input + cache_creation +
cache_read + output) y su «costo equivalente» en tokens de input (cache_read ×0,1 · cache_creation ×1,25 ·
output ×5, la relación de precios de la API). Cada paso se reparte entre las CATEGORÍAS de sus tool calls:

  LEER_DOC   leer .md de reglas/cola/historial/runbook/imprevistos/spec (Read, cat, sed, grep sobre .md/.json de guion)
  MAPEO      transcribir, qa_clips_generados, que_dice, mover/listar clips
  CONTROL    los gates (qa_*, aire_bloques, subs_vs_guion, cuadro_intruso, freezedetect, capa_vs_persona, …)
  PIPELINE   editar.py, build/subs/fx, texto_pantalla, hook_pip_founder, aplicar_zonas, ffmpeg de composición
  DOC_OUT    escribir cola/historial/imprevistos (.md)
  CONFIG     editar job/_edicion/compose (.json) o scripts (.py)
  OTRO

Además: DOCS LEÍDOS → tokens que agregó cada lectura (≈ chars/4 del resultado) × pasos que quedaron después
(el costo de RE-LEERLO en cada paso). Es la base medida de la optimización «ficha de pieza».
Nació el 27-09 para la auditoría pedida por Leandro (no fallo > tokens > tiempo).
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

CTRL = r"qa_cortes|aire_bloques|subs_vs_guion|qa_final_video|qa_caption_face|qa_contraste|cuadro_intruso|freezedetect|capa_vs_persona|sub_vs_cabeza|ver_freeze|cortes_al_compas|qa_orden|qa_subs|revisar_fix|test_cortes|ebur128|loudnorm.*print"
MAPEO = r"qa_clips_generados|que_dice|transcribir|whisper|\bmv\b.*\.mp4|Move-Item"
PIPE = r"editar\.py|build\.py|build_av|subs\.py|fx_pass|texto_pantalla|hook_pip_founder|aplicar_zonas|aplicar_cards|insert_recuadro|alinear_modos|matte_pip|ffmpeg|remap_compose|parchar_job|elegir_musica|normalizar_ancla|anclar"


def categoria(name, inp):
    s = json.dumps(inp, ensure_ascii=False)
    fp = inp.get("file_path", "") or ""
    cmd = inp.get("command", "") or ""
    if name in ("Read",):
        if re.search(r"\.(md|txt)$|_bloques-.*\.json|_edicion\.json|_SIGUIENTE|_HISTORIAL", fp):
            return "LEER_DOC"
        return "LEER_OTRO"
    if name in ("Edit", "Write"):
        return "DOC_OUT" if fp.endswith(".md") else "CONFIG"
    if name in ("Grep", "Glob"):
        return "LEER_DOC" if re.search(r"\.md|IMPREVISTOS|reglas|guiones", s) else "OTRO"
    if name in ("Bash", "PowerShell"):
        if re.search(CTRL, cmd):
            return "CONTROL"
        if re.search(MAPEO, cmd):
            return "MAPEO"
        if re.search(PIPE, cmd):
            return "PIPELINE"
        if re.search(r"\b(cat|sed|head|tail|grep|less)\b.*\.(md|json)", cmd):
            return "LEER_DOC"
        return "OTRO"
    return "OTRO"


def analizar(p):
    pasos, doc_reads = [], []
    res_len = {}
    lines = []
    for l in p.read_text(encoding="utf-8", errors="replace").splitlines():
        if not l.strip():
            continue
        try:
            lines.append(json.loads(l))
        except json.JSONDecodeError:
            pass   # línea a medio escribir (la sesión en curso): se saltea
    # (28-09) una transcripción ABIERTA termina en una línea truncada y tiraba toda la medición
    for d in lines:
        m = d.get("message") or {}
        if d.get("type") == "user" and isinstance(m.get("content"), list):
            for c in m["content"]:
                if c.get("type") == "tool_result":
                    cont = c.get("content")
                    txt = json.dumps(cont, ensure_ascii=False) if not isinstance(cont, str) else cont
                    res_len[c.get("tool_use_id")] = len(txt)
    # ⛔ UNA respuesta de la API se guarda en VARIAS líneas (una por bloque: thinking, texto, tool_use), cada
    # una con el MISMO `usage` → contar por línea la duplicaba/triplicaba. Se agrupa por `message.id`.
    grupos, orden = {}, []
    for d in lines:
        m = d.get("message") or {}
        if d.get("type") != "assistant" or not m.get("usage"):
            continue
        mid = m.get("id") or d.get("uuid")
        if mid not in grupos:
            grupos[mid] = {"u": m["usage"], "tools": [], "ts": d.get("timestamp")}
            orden.append(mid)
        grupos[mid]["tools"] += [c for c in (m.get("content") or []) if c.get("type") == "tool_use"]
    for mid in orden:
        g = grupos[mid]
        u = g["u"]
        raw = u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("output_tokens", 0)
        eq = u.get("input_tokens", 0) + 1.25 * u.get("cache_creation_input_tokens", 0) + 0.1 * u.get("cache_read_input_tokens", 0) + 5 * u.get("output_tokens", 0)
        tools = g["tools"]
        cats = [categoria(t["name"], t.get("input") or {}) for t in tools] or ["TEXTO"]
        pasos.append((raw, eq, cats, g["ts"]))
        for t, c in zip(tools, cats):
            if c == "LEER_DOC":
                doc_reads.append((len(pasos), res_len.get(t["id"], 0) // 4,
                                  (t.get("input") or {}).get("file_path") or (t.get("input") or {}).get("command", "")[:60]))
    return pasos, doc_reads


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta")
    ap.add_argument("--json")
    a = ap.parse_args()
    out = {}
    for p in sorted(Path(a.carpeta).glob("agent-*.jsonl")):
        meta = p.with_suffix("").with_suffix(".meta.json")
        desc = ""
        if meta.exists():
            mj = json.loads(meta.read_text(encoding="utf-8"))
            desc = mj.get("description") or mj.get("agentType") or ""
        pasos, docs = analizar(p)
        if not pasos:
            continue
        n = len(pasos)
        cat_raw, cat_eq, cat_n = defaultdict(float), defaultdict(float), defaultdict(int)
        for raw, eq, cats, _ in pasos:
            for c in cats:
                cat_raw[c] += raw / len(cats); cat_eq[c] += eq / len(cats); cat_n[c] += 1
        # costo inducido por docs: tokens del doc × pasos restantes, a precio cache_read (0,1)
        inducido = sum(tk * (n - i) for i, tk, _ in docs)
        doc_tk = sum(tk for _, tk, _ in docs)
        tot_raw = sum(x[0] for x in pasos); tot_eq = sum(x[1] for x in pasos)
        t0, t1 = pasos[0][3], pasos[-1][3]
        out[p.stem] = dict(desc=desc, pasos=n, tokens=tot_raw, eq=tot_eq, t0=t0, t1=t1,
                           cat={c: dict(n=cat_n[c], tokens=round(cat_raw[c]), eq=round(cat_eq[c])) for c in cat_n},
                           docs_leidos=len(docs), docs_tokens=doc_tk, docs_inducido_raw=inducido)
        print(f"\n=== {p.stem[-17:]} · {desc} · {n} pasos · {tot_raw/1e6:.2f} M tokens · eq {tot_eq/1e3:.0f}k · {t0} → {t1}")
        for c in sorted(cat_n, key=lambda c: -cat_raw[c]):
            print(f"   {c:9} {cat_n[c]:4} llamadas · {cat_raw[c]/1e3:8.0f}k tok ({100*cat_raw[c]/tot_raw:4.1f} %) · eq {cat_eq[c]/1e3:6.0f}k")
        print(f"   docs leídos: {len(docs)} lecturas · {doc_tk/1e3:.1f}k tokens de contexto · re-leídos → {inducido/1e3:.0f}k tokens")
    if a.json:
        Path(a.json).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
