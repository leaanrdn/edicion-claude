"""Resume los reporte.json de rehook_broll.py y escribe Downloads/<T>/_REHOOK-INFORME.json.

Uso: python scripts/rehook/resumen_rehook.py <plan.json> [--informe <ruta>]
Imprime por pieza: cortes (s) y ms al ataque, textos del sub repuesto, verificacion (cuadros, audio, OCR, cara) y avisos.
"""
import json
import os
import sys

DL = os.path.join(os.path.expanduser("~"), "Downloads")
plan = json.load(open(sys.argv[1], encoding="utf8"))
out_path = sys.argv[sys.argv.index("--informe") + 1] if "--informe" in sys.argv else os.path.join(DL, "R72", "_REHOOK-INFORME.json")
res = []
for pz in plan["piezas"]:
    p = os.path.join(DL, pz["T"], "_rehook_work", pz["h"], "reporte.json")
    if not os.path.exists(p):
        res.append({"h": pz["h"], "T": pz["T"], "estado": "SIN REPORTE"})
        continue
    r = json.load(open(p, encoding="utf8"))
    v = r.get("verificacion", {})
    cortes = [{"b": i + 1, "clip": b["clip"], "desde": b["desde_hN"], "hasta": b["hasta_hN"], "dur": b["dur"],
               "clip_desde": b["clip_desde"], "ms_al_ataque_corte_final": b["corte"]["ms_al_ataque"],
               "tipo": b["corte"]["tipo"], "mueve_ms_vs_plan": b["corte"]["mueve_ms"],
               "ms_tras_fin_anterior": b["corte"].get("ms_tras_fin_anterior"), "aviso": b["aviso"]}
              for i, b in enumerate(r["broll"])]
    st = r["subs"]["estilo"]
    avisos = []
    if v.get("dif_cuadros"):
        avisos.append(f"duracion difiere {v['dif_cuadros']} cuadros")
    if not v.get("audio_identico"):
        avisos.append("AUDIO NO IDENTICO")
    if v.get("sub_tapa_cabeza_cuello_en"):
        avisos.append(f"sub cae sobre cabeza/cuello (Haar) en t={v['sub_tapa_cabeza_cuello_en']}")
    for o in v.get("sub_ocr", []):
        if o["ratio"] < 0.8:
            avisos.append(f"OCR salida t={o['t']}: esperado {o['esperado']!r} leyo {o['ocr_salida']!r}")
    d = {"T": pz["T"], "h": pz["h"], "salida": r.get("salida"), "cortes": cortes,
         "sub_repuesto": [f"{c['t0']}-{c['t1']} {c['texto']}" for c in r["subs"]["cartelas"]],
         "sub_karaoke": [f"{c['t0']}-{c['t1']} {c['texto']}" for c in r["subs"].get("eventos_karaoke", [])],
         "ajustes_post_render": r["subs"].get("ajustes_post_render"),
         "sub_estilo": {k: st[k] for k in ("familia", "size", "cap_objetivo", "cap_render", "yc_objetivo", "acento", "blanco",
                                           "contorno", "mayusculas")},
         "verificacion": {k: v[k] for k in v if k != "sub_ocr"}, "avisos": avisos}
    res.append(d)
    print(f"== {pz['T']} {pz['h']}  {r.get('salida')}")
    for c in cortes:
        print(f"   b{c['b']} {c['desde']}-{c['hasta']}s ({c['dur']}s) {c['clip']} | ataque +{c['ms_al_ataque_corte_final']} ms "
              f"[{c['tipo']}, mueve {c['mueve_ms_vs_plan']} ms]" + (f" ⚠ {c['aviso']}" if c["aviso"] else ""))
    print("   sub: " + " / ".join(d["sub_repuesto"]))
    print(f"   estilo: {d['sub_estilo']}")
    print(f"   verif: {d['verificacion']}")
    for a in avisos:
        print("   ⚠", a)
json.dump({"_que_es": "Resumen del rehook R72/R73 (rehook_broll.py)", "piezas": res}, open(out_path, "w", encoding="utf8"),
          ensure_ascii=False, indent=1, default=str)
print("->", out_path)
