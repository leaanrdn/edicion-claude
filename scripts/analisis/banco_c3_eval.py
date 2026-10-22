# -*- coding: utf-8 -*-
"""BANCO C3 - puntúa los JSON de banco_c3_llama.py (y los de C/C2 ya medidos) con EXACTAMENTE el mismo código que la E4B (banco_c_eval2.py).

    .venv-voz/Scripts/python.exe scripts/analisis/banco_c3_eval.py <modelo>... [--json]      (sin modelo = todos los existentes + C3)
    modelo : e4b · 26b · qwen25vl_nat · qwen25vl_gb (ya medidos en C/ y C2/) · cualquier <modelo> con _banco/C3/<modelo>_<tarea>.json

Imprime UNA línea por modelo: overlays 1 cuadro R/P · overlays 2 cuadros R/P · transiciones (alguno | dos_seguidos) R/P · tipo · actividad (>=1 clave)
· s por fila · VRAM del servidor · tamaño en disco. `--json` vuelca el resumen completo a _banco/C3/_resumen.json.
"""
import json
import sys

sys.path.insert(0, __import__("os").path.dirname(__file__))
import banco_c_comun as C  # noqa: E402
import banco_c_eval2 as E2  # noqa: E402

CC = C.VERDAD / "_banco" / "C"
C2 = C.VERDAD / "_banco" / "C2"
C3 = C.VERDAD / "_banco" / "C3"
TAREAS = ("overlays", "overlays2", "transiciones", "tipo", "actividad")
ARCH = {"overlays": "gemma2_overlays.json", "overlays2": "gemma2_overlays.json", "transiciones": "gemma2_mezcla3.json",
        "tipo": "gemma2_tipo3r.json", "actividad": "gemma2_actividad.json"}
EXISTENTES = {
    "e4b": {"overlays": CC / "gemma2_overlays.json", "transiciones": CC / "gemma2_mezcla3.json", "tipo": CC / "gemma2_tipo3r.json",
            "actividad": CC / "gemma2_actividad.json"},
    "26b": {"overlays": C2 / "gemma26b_overlays.json", "transiciones": C2 / "gemma26b_transiciones_dificil.json",
            "tipo": C2 / "gemma26b_tipo_muestra.json", "actividad": C2 / "gemma26b_actividad_muestra.json"},
    "qwen25vl_nat": {t: C2 / f"qwen25vl_{t}.json" for t in TAREAS},
    "qwen25vl_gb": {t: C2 / f"qwen25vl_{t}_gb.json" for t in TAREAS},
}
MAPA = {}


class Dir:
    def __truediv__(self, n):
        if n in MAPA:
            return MAPA[n]
        if n == "candidatos.json":
            return C.SALIDA / n
        return C3 / ("_no_existe_" + n)


E2.SALIDA = Dir()
E2.leer = lambda n: json.loads((E2.SALIDA / n).read_text(encoding="utf8"))
FN = {"overlays": E2.ev_overlays, "overlays2": E2.ev_overlays, "transiciones": E2.ev_mezcla, "tipo": E2.ev_tipo, "actividad": E2.ev_actividad}


def archivos(m):
    if m in EXISTENTES:
        return {t: p for t, p in EXISTENTES[m].items() if p.exists()}
    return {t: C3 / f"{m}_{t}.json" for t in TAREAS if (C3 / f"{m}_{t}.json").exists()}


def resumen(m):
    out = {"modelo": m}
    seg = filas = 0
    vram = tam = 0.0
    for t, p in archivos(m).items():
        MAPA.clear()
        MAPA[ARCH[t]] = p
        d = json.loads(p.read_text(encoding="utf8"))
        r = FN[t]()
        n = len(d["filas"])
        if t in ("overlays", "overlays2"):
            out[t] = f"R {r[0]['overlays']} P {r[0]['overlays_P']}"
        elif t == "transiciones":
            alg = next(x for x in r if "[alguno" in x["candidato"])
            dos = next(x for x in r if "[dos_seguidos" in x["candidato"])
            out[t] = f"alguno R {alg['trans_R']} P {alg['trans_P']} | dos R {dos['trans_R']} P {dos['trans_P']} (n={n})"
        elif t == "tipo":
            out[t] = f"{r[0]['visual8']}" + ("" if n == 128 else f" (muestra n={n})")
        else:
            out[t] = f">=1 clave {r[0]['>=1 clave']}" + ("" if n == 128 else f" (muestra n={n})")
        seg += d.get("segundos_total", sum(f.get("s", 0) for f in d["filas"]))
        filas += n
        info = d.get("info_carga", {})
        out[t + "_s_fila"] = d.get("s_por_fila")
        vram = max(vram, info.get("vram_servidor_pico_gb", 0))
        tam = info.get("tamano_disco_gb", tam)
    out["s_por_fila_global"] = round(seg / max(filas, 1), 2)
    out["vram_servidor_pico_gb"] = vram
    out["tamano_disco_gb"] = tam
    return out


def main(argv):
    ms = [a for a in argv if not a.startswith("--")] or list(EXISTENTES) + sorted({p.name.rsplit("_", 1)[0] for p in C3.glob("*_overlays.json")})
    todo = []
    for m in dict.fromkeys(ms):
        r = resumen(m)
        todo.append(r)
        print(json.dumps(r, ensure_ascii=False))
    if "--json" in argv:
        (C3 / "_resumen.json").write_text(json.dumps(todo, ensure_ascii=False, indent=1), encoding="utf8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
