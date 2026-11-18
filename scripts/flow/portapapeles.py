# -*- coding: utf-8 -*-
"""portapapeles.py — turno del portapapeles entre las pestañas de Flow (11-11): todas pegan con ctrl+V y el
portapapeles de Windows es uno solo. Y el FRENO de todas (actividad inusual).

    python -P scripts/flow/portapapeles.py tomar <p1|p2>    # espera su turno (máx. 120 s) y lo toma por 75 s
    python -P scripts/flow/portapapeles.py soltar <p1|p2>   # lo libera apenas hiciste el ctrl+V
    python -P scripts/flow/portapapeles.py frenar <p1|p2> "<texto del aviso>"   # FRENO de TODAS las pestañas

12-11: pasó del scratchpad de cada sesión al repo. El lock y el freno quedan acá, al lado de `_SIGUE-FLOW.txt`;
`seguir_flow.py` (botón SEGUIR de Leandro) levanta el freno de acá. Test: `scripts/verificar/test_freno_flow.py`.

Si hay FRENO puesto, `tomar` imprime «FRENO …» y sale con 2: no pegues, no envíes nada más y reportá.

El turno vence solo a los 75 s (si alguien se olvida de soltarlo, el otro no queda trabado).
Imprime «TURNO OK <quien>»; si no lo consigue en 120 s imprime «SIN TURNO» y sale con 1 (no pegues).
"""
import json, os, sys, time
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from pathlib import Path
LOCK = Path(__file__).resolve().parent / "_portapapeles.lock"
FRENO = Path(__file__).resolve().parent / "_FRENO-FLOW.txt"
VENCE = 75.0   # 11-11 16:20: 40 s no alcanzó (p2 pegó tarde y p1 le pisó el texto)


def leer():
    try:
        return json.loads(LOCK.read_text(encoding="utf-8"))
    except Exception:
        return None


def tomar(quien):
    t0 = time.time()
    if FRENO.exists():
        print("FRENO: " + FRENO.read_text(encoding="utf-8").strip() + " → no pegues ni envíes nada; reportá")
        return 2
    while time.time() - t0 < 120:
        d = leer()
        ahora = time.time()
        if d is None or d.get("quien") == quien or ahora - d.get("t", 0) > VENCE:
            tmp = LOCK.with_suffix(f".{quien}.tmp")
            tmp.write_text(json.dumps({"quien": quien, "t": ahora}), encoding="utf-8")
            os.replace(tmp, LOCK)
            time.sleep(0.15)
            d2 = leer()
            if d2 and d2.get("quien") == quien:
                esperado = ahora - t0
                print(f"TURNO OK {quien}" + (f" (esperó {esperado:.0f} s)" if esperado > 1 else ""))
                return 0
        time.sleep(0.5)
    print("SIN TURNO (la otra pestaña lo tiene hace >120 s): no pegues; reintentá")
    return 1


def soltar(quien):
    d = leer()
    if d and d.get("quien") == quien:
        LOCK.write_text(json.dumps({"quien": "", "t": 0}), encoding="utf-8")
    print(f"TURNO LIBRE ({quien})")
    return 0


def frenar(quien, texto):
    FRENO.write_text(f"{time.strftime('%H:%M:%S')} {quien} vio: {texto}", encoding="utf-8")
    print("FRENO puesto para las 2 pestañas")
    return 0


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "frenar":
        sys.exit(frenar(sys.argv[2], sys.argv[3]))
    if len(sys.argv) != 3 or sys.argv[1] not in ("tomar", "soltar"):
        sys.exit(__doc__)
    sys.exit({"tomar": tomar, "soltar": soltar}[sys.argv[1]](sys.argv[2]))
