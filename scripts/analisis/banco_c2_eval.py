# -*- coding: utf-8 -*-
"""BANCO C2 - puntúa _banco/C2/gemma26b_<tarea>.json con EXACTAMENTE el mismo código que la E4B (banco_c_eval2.py).

    .venv-voz/Scripts/python.exe scripts/analisis/banco_c2_eval.py [overlays transiciones tipo actividad]

Redirige los nombres que lee banco_c_eval2 (gemma2_overlays/mezcla3/tipo3r/actividad.json) a los de C2; candidatos.json sigue siendo el de C.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, __import__("os").path.dirname(__file__))
import banco_c_comun as C  # noqa: E402
import banco_c_eval2 as E2  # noqa: E402

C2 = C.VERDAD / "_banco" / "C2"
_TR = "gemma26b_transiciones.json" if (C2 / "gemma26b_transiciones.json").exists() else "gemma26b_transiciones_dificil.json"
MAPA = {"gemma2_overlays.json": "gemma26b_overlays.json", "gemma2_mezcla3.json": _TR,
        "gemma2_tipo3r.json": "gemma26b_tipo.json" if (C2 / "gemma26b_tipo.json").exists() else "gemma26b_tipo_muestra.json",
        "gemma2_actividad.json": "gemma26b_actividad.json" if (C2 / "gemma26b_actividad.json").exists() else "gemma26b_actividad_muestra.json"}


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
    q = [a for a in argv if not a.startswith("--")] or ["overlays", "transiciones", "tipo", "actividad"]
    fn = {"overlays": E2.ev_overlays, "transiciones": E2.ev_mezcla, "tipo": E2.ev_tipo, "actividad": E2.ev_actividad}
    for t in q:
        print(f"===== {t}")
        for r in fn[t]():
            r["candidato"] = r["candidato"].replace("gemma-E4B", "26B-A4B")
            print(json.dumps(r, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
