# -*- coding: utf-8 -*-
"""BARRA DE ESTADO del medidor de uso (statusLine de Claude Code; 28-10). No entra al contexto: 0 tokens.

Muestra: gasto de HOY de todas las sesiones (M de EQ_MODELO y % ESTIMADO del plan semanal), el de ESTE chat y el
proceso actual contra su vara. Lee las transcripciones de forma incremental (`scripts/comun/medidor_uso.py`).
Apagar: sacar «statusLine» de `.claude/settings.json` (o MEDIDOR_OFF=1). Ante cualquier error imprime algo corto.
"""
import importlib.util
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def main():
    if os.environ.get("MEDIDOR_OFF"):
        return
    try:
        d = json.load(sys.stdin)
    except ValueError:
        d = {}
    sp = importlib.util.spec_from_file_location("medidor_uso_sl", os.path.join(RAIZ, "scripts", "comun", "medidor_uso.py"))
    mu = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(mu)
    est = mu.escanear()
    print(mu.linea_estado(d.get("session_id"), est))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        main()
    except Exception as e:  # noqa: BLE001
        print(f"medidor: sin datos ({type(e).__name__})")
