# -*- coding: utf-8 -*-
"""BANCO C2 - puntúa _banco/C2/qwen25vl_<tarea>[_gb].json con EXACTAMENTE el mismo código que la E4B (banco_c_eval2.py).

    .venv-voz/Scripts/python.exe scripts/analisis/banco_c2_qwen25vl_eval.py [overlays overlays2 transiciones tipo actividad] [--gb]

Redirige los nombres que lee banco_c_eval2 (gemma2_overlays/mezcla3/tipo3r/actividad.json) a los de qwen25vl; candidatos.json sigue siendo el de C.
"""
import json
import sys

sys.path.insert(0, __import__("os").path.dirname(__file__))
import banco_c_comun as C  # noqa: E402
import banco_c_eval2 as E2  # noqa: E402

C2 = C.VERDAD / "_banco" / "C2"
SUF = "_gb" if "--gb" in sys.argv else ""
ACTUAL = {"overlays": "overlays"}
MAPA = {}


class Dir:
    def __truediv__(self, n):
        if n in MAPA:
            return C2 / MAPA[n]
        if n == "candidatos.json":
            return C.SALIDA / n
        return C2 / ("_no_existe_" + n)


E2.SALIDA = Dir()
E2.leer = lambda n: json.loads((E2.SALIDA / n).read_text(encoding="utf8"))


def main(argv):
    q = [a for a in argv if not a.startswith("--")] or ["overlays", "overlays2", "transiciones", "tipo", "actividad"]
    fn = {"overlays": E2.ev_overlays, "overlays2": E2.ev_overlays, "transiciones": E2.ev_mezcla, "tipo": E2.ev_tipo, "actividad": E2.ev_actividad}
    arch = {"overlays": "gemma2_overlays.json", "overlays2": "gemma2_overlays.json", "transiciones": "gemma2_mezcla3.json",
            "tipo": "gemma2_tipo3r.json", "actividad": "gemma2_actividad.json"}
    for t in q:
        MAPA.clear()
        MAPA[arch[t]] = f"qwen25vl_{t}{SUF}.json"
        print(f"===== {t}{SUF}")
        for r in fn[t]():
            r["candidato"] = r["candidato"].replace("gemma-E4B", "qwen25vl-7B")
            print(json.dumps(r, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
