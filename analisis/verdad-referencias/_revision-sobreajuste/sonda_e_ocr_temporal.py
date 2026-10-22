"""Sonda E (revision de sobreajuste, solo lectura de R68 y sus JSON ya escritos): ¿el OCR de pocos cuadros pierde textos que el OCR
completo (2 fps) si ve? Version TEMPORAL: una pista del OCR completo (>= 2 observaciones, sin subtitulo) cuenta como leida solo si el
sistema leyo un texto parecido (razon >= 0,7) con tiempo DENTRO de la pista (+-0,6 s). eventos_vs_verdad.chequeo_textos compara contra
TODOS los textos del video sin mirar el tiempo.
Uso: .venv-voz/Scripts/python.exe <este archivo> <dir_E> <dir_ocr_completo> [--cuadro-rep]
Sin rutas dentro.
"""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
import eventos_video as ev  # noqa: E402
import eventos_vs_verdad as evv  # noqa: E402

tev = ev.tev


def main(argv):
    dE, dO = Path(argv[0]), Path(argv[1])
    tot = {"pistas": 0, "leidas_sin_tiempo": 0, "leidas_con_tiempo": 0}
    for i in range(1, 8):
        k = f"R68-jj{i}"
        E = json.loads((dE / f"{k}.json").read_text(encoding="utf-8"))
        ocr = json.loads((dO / f"jj{i}.json").read_text(encoding="utf-8"))
        pistas = evv.pistas_completas(ocr, E)
        sub = E["eventos"]["subtitulo"]
        subd = {"hay": bool(sub.get("hay")), "h_letra": sub.get("h_letra"), "y_centro": sub.get("y_centro")}
        bl = [b for b in tev.a_bloques(E["eventos"].get("_lineas_ocr") or []) if tev.texto_valido(b["txt"])
              and not (subd["hay"] and subd["h_letra"] and ev._es_del_subtitulo(b, subd))]
        mios = [(b["t"], b["txt"]) for b in bl]
        for e in E["eventos"]["elementos"]:
            mios += [(t["t"], t["texto"]) for t in e.get("textos", [])]
        sin_t, con_t, perdidas = 0, 0, []
        for p in pistas:
            a = any(ev.difflib_ratio(p["texto"], m) >= 0.7 for _, m in mios)
            b = any(ev.difflib_ratio(p["texto"], m) >= 0.7 and p["t0"] - 0.6 <= t <= p["t1"] + 0.6 for t, m in mios)
            sin_t += a
            con_t += b
            if not b:
                perdidas.append((round(p["t0"], 1), round(p["t1"], 1), p["texto"][:34], round(p.get("h", 0), 3)))
        if len(argv) > 2:       # dir_verdad: resumen sobre los planos `placa` (endcard) de la verdad
            v = json.loads((Path(argv[2]) / f"{k}.json").read_text(encoding="utf-8"))
            for pl in v["planos"]:
                if pl["quien"] != "placa":
                    continue
                dentro = [p for p in pistas if p["t0"] >= pl["t0"] - 0.3 and p["t1"] <= pl["t1"] + 0.6]
                leidas = [p for p in dentro if any(ev.difflib_ratio(p["texto"], m) >= 0.7 and p["t0"] - 0.6 <= t <= p["t1"] + 0.6 for t, m in mios)]
                print(f"    PLACA {pl['t0']}-{pl['t1']}: pistas de texto={len(dentro)} leidas en su tiempo={len(leidas)} "
                      f"no leidas={[p['texto'][:22] for p in dentro if p not in leidas][:6]}")
        # misma cuenta pero con textos DISTINTOS (OCR repite variantes de una misma etiqueta): textos normalizados unicos por ref
        todos_u = {tev.norm(p["texto"]) for p in pistas}
        perd_u = {tev.norm(x[2]) for x in perdidas}
        perd_u_real = {tev.norm(p["texto"]) for p in pistas if p["t0"] is not None and (round(p["t0"], 1), round(p["t1"], 1), p["texto"][:34], round(p.get("h", 0), 3)) in set(perdidas)}
        # un texto cuenta como perdido si NINGUNA de sus apariciones fue leida en su tiempo
        leidos_u = {tev.norm(p["texto"]) for p in pistas if (round(p["t0"], 1), round(p["t1"], 1), p["texto"][:34], round(p.get("h", 0), 3)) not in set(perdidas)}
        print(f"    textos DISTINTOS: {len(todos_u)}; sin ninguna aparicion leida en su tiempo: {len(perd_u_real - leidos_u)}")
        tot.setdefault("unicos", 0)
        tot.setdefault("unicos_no_leidos", 0)
        tot["unicos"] += len(todos_u)
        tot["unicos_no_leidos"] += len(perd_u_real - leidos_u)
        tot["pistas"] += len(pistas)
        tot["leidas_sin_tiempo"] += sin_t
        tot["leidas_con_tiempo"] += con_t
        print(f"{k}: pistas={len(pistas)} leidas SIN mirar tiempo={sin_t} leidas CON tiempo={con_t} perdidas_temporales={len(perdidas)}")
        for x in perdidas[:14]:
            print("    ", x)
    print("TOTAL", tot, f"-> recall sin tiempo {tot['leidas_sin_tiempo'] / tot['pistas']:.3f} | con tiempo {tot['leidas_con_tiempo'] / tot['pistas']:.3f}")


if __name__ == "__main__":
    main(sys.argv[1:])
