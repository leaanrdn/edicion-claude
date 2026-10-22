# -*- coding: utf-8 -*-
"""test_gemini_rotacion.py — prueba SIN red de la rotación de `scripts/comun/gemini.py` (cliente simulado).

    .venv-voz/Scripts/python.exe scripts/verificar/test_gemini_rotacion.py

Casos: 429 con retryDelay -> rota a otra clave sin esperar · todas en 429 -> espera el retryDelay y lo anota
(«ESPERA POR CUOTA») · 503 -> espera corta creciente y reintenta · 402 (créditos) -> esa clave muere, no se espera ·
presupuesto agotado -> SinCapacidad · un modelo no pedido NO se usa. Sale 1 si algún caso falla.
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import gemini  # noqa: E402

LLAMADAS = []


class _Resp:
    text = '{"ok": true}'


class _Models:
    def __init__(self, guion):
        self.guion = guion

    def generate_content(self, model, contents, config):
        paso = self.guion.pop(0) if self.guion else None
        LLAMADAS.append((model, paso))
        if isinstance(paso, Exception):
            raise paso
        return _Resp()


def correr(claves, guion_por_clave, **kw):
    """guion_por_clave: {indice_clave: [Exception|None, ...]} (lista de resultados de esa clave, en orden)."""
    LLAMADAS.clear()
    log = []
    gemini.claves = lambda: claves

    class Cli:
        def __init__(self, api_key, http_options=None):
            self.models = _Models(guion_por_clave[claves.index(api_key)])
    gemini.genai.Client = Cli
    t = time.time()
    try:
        r = gemini.preguntar(["hola"], esquema=None, log=log.append, **kw)
    except gemini.SinCapacidad as e:
        r = e
    return r, log, time.time() - t


def main():
    fallos = []

    def check(nombre, ok, detalle=""):
        print(("ok   " if ok else "FALLA"), nombre, detalle)
        if not ok:
            fallos.append(nombre)

    # 1. 429 con retryDelay en la clave 1 -> rota a la 2 SIN esperar
    e429 = Exception("429 RESOURCE_EXHAUSTED. {'error': {'details': [{'retryDelay': '40s'}]}}")
    r, log, dt = correr(["k1", "k2"], {0: [e429], 1: [None]}, modelos=["m1"])
    check("429 -> rota de clave sin esperar", isinstance(r, dict) and r["clave"] == 2 and dt < 2, f"{dt:.1f}s {r.get('porque') if isinstance(r, dict) else r}")

    # 2. todas en 429 con retryDelay 3 s -> espera ~3 s y lo anota
    e3 = Exception("429 RESOURCE_EXHAUSTED. Please retry in 3.0s")
    r, log, dt = correr(["k1", "k2"], {0: [e3, None], 1: [e3, None]}, modelos=["m1"])
    check("todas en 429 -> espera el retryDelay y lo anota",
          isinstance(r, dict) and 2.5 <= dt < 8 and any("ESPERA POR CUOTA" in l for l in log) and "ESPERA POR CUOTA" in r["porque"],
          f"{dt:.1f}s · {r['porque'] if isinstance(r, dict) else r}")

    # 3. 503 -> espera corta (5 s) y reintenta
    e503 = Exception("503 UNAVAILABLE. This model is currently experiencing high demand")
    r, log, dt = correr(["k1", "k2"], {0: [e503], 1: [None]}, modelos=["m1"])
    check("503 -> espera corta y sigue", isinstance(r, dict) and 4 <= dt < 9 and r["tiempos"]["espera_sobrecarga"] >= 5, f"{dt:.1f}s")

    # 4. 402 -> la clave muere (no se espera) y se usa la otra
    e402 = Exception("402 RESOURCE_EXHAUSTED. Your prepayment credits are depleted")
    r, log, dt = correr(["k1", "k2"], {0: [e402, None], 1: [None]}, modelos=["m1"])
    check("402 -> clave muerta, sin espera", isinstance(r, dict) and r["clave"] == 2 and dt < 2, f"{dt:.1f}s")

    # 5. presupuesto agotado
    r, log, dt = correr(["k1"], {0: [e3, None]}, modelos=["m1"], presupuesto=1)
    check("presupuesto corto -> SinCapacidad sin esperar de más", isinstance(r, gemini.SinCapacidad) and dt < 2, f"{dt:.1f}s")

    # 6. sólo el modelo pedido: si todas las claves están muertas NO se prueba otro modelo
    r, log, dt = correr(["k1", "k2"], {0: [e402], 1: [e402]}, modelos=["m1"])
    check("sin capacidad -> SinCapacidad y sólo se llamó al modelo pedido",
          isinstance(r, gemini.SinCapacidad) and {m for m, _ in LLAMADAS} == {"m1"}, str(sorted({m for m, _ in LLAMADAS})))

    print("TODO OK" if not fallos else f"FALLARON: {', '.join(fallos)}")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
