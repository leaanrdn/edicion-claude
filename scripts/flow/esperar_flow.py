# -*- coding: utf-8 -*-
"""esperar_flow.py — espera a que Flow termine de generar y TERMINA (para que avise). Para usar con Bash `run_in_background`.

25-11 (CHIARA V3, B12): el aviso que armé a mano contaba con `grep -c "generando"` los renglones de `puente_flow.py mirar`, y el
ENCABEZADO «Tarjetas: 50 (0 generando · …)» también dice «generando» → nunca llegaba a 0, el clip salió y Leandro lo bajó solo.
Acá el número sale del encabezado, no de contar renglones. Además: cuando la cola FRENA por el falso «aparecieron N tarjetas y
pedí 2» (tarjetas de error viejas de rechazos en la parte de arriba de Flow), el clip igual sale → se espera en Flow, no en la cola.

    python -P scripts/flow/esperar_flow.py [--tope 600] [--cada 15]
    python -P scripts/flow/esperar_flow.py --probar     (test del parser)

Sale (código 0) cuando vio ≥1 generando y después 0 generando, e imprime las primeras tarjetas: las nuevas «lista» van a bajarse
a mano (Chrome, 720p) a `<T>/flow/_variantes/<id>__vN.mp4`. Código 2 = tope sin terminar · 3 = desafío/aviso de cuenta en Flow.
"""
import argparse
import re
import subprocess
import sys
import time
from pathlib import Path

PUENTE = Path(__file__).resolve().parent / "puente_flow.py"


def generando(texto: str):
    """N de «Tarjetas: X (N generando …)»; None si no está el encabezado."""
    m = re.search(r"Tarjetas:\s*\d+\s*\((\d+)\s+generando", texto)
    return int(m.group(1)) if m else None


def desafio(texto: str) -> bool:
    m = re.search(r"^Desafío:\s*(.+)$", texto, re.M)
    return bool(m and m.group(1).strip().lower() not in ("no", ""))


def mirar() -> str:
    r = subprocess.run([sys.executable, "-P", str(PUENTE), "mirar"], capture_output=True, text=True, encoding="utf-8",
                       errors="ignore")
    return r.stdout


def probar() -> None:
    assert generando("Tarjetas: 50 (0 generando · 45 listas · 5 con error · 5 ❤) — muestro 30\n 1 video error") == 0
    assert generando("Tarjetas: 50 (2 generando · 43 listas)\n 1 video  generando 7 %\n 2 video  generando 6 %") == 2
    assert generando("Puente apagado") is None
    assert desafio("Desafío: sí, captcha") and not desafio("Desafío: no")
    print("ok")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("--tope", type=int, default=600)
    p.add_argument("--cada", type=int, default=15)
    p.add_argument("--probar", action="store_true")
    a = p.parse_args()
    if a.probar:
        return probar()
    vio, t0 = False, time.time()
    while time.time() - t0 < a.tope:
        tx = mirar()
        if desafio(tx):
            print("⛔ Flow muestra un desafío/aviso de cuenta: frenar y avisarle a Leandro")
            sys.exit(3)
        g = generando(tx)
        if g:
            vio = True
        elif g == 0 and vio:
            print("✓ Flow terminó de generar. Primeras tarjetas:")
            print("\n".join(l[:140] for l in tx.splitlines() if re.match(r"\s+[1-6]\s+(video|imagen)", l)))
            return
        time.sleep(a.cada)
    print(f"⏱ tope {a.tope} s sin terminar (vio generando: {vio})")
    sys.exit(2)


if __name__ == "__main__":
    main()
