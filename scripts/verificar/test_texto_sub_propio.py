# -*- coding: utf-8 -*-
"""`texto_vs_cara_final`: el subtítulo propio se reconoce POR DÓNDE VA, no sólo por lo que dice (Ola 1 · ítem 4a, 14-11).

    .venv-voz/Scripts/python.exe -X utf8 scripts/verificar/test_texto_sub_propio.py

⛔ POR QUÉ EXISTE. El gate separa el subtítulo de las otras capas por TEXTO (`sobrante` ≤ 2 / `es_del_sub` contra el
evento del ASS de ese instante). Una CARD o PLACA que repite lo que dice la voz se tomaba por «subtítulo» aunque esté a
cientos de px de donde el ASS pone el sub, y su renglón vecino (la otra línea de la MISMA card) «chocaba» contra ella:
«TEXTO SOBRE TEXTO» falso, no declarable, que sólo salía con un `--visto` del coordinador después de mirar cuadros.
Arreglo (en el control): una línea que coincide con el texto del sub pero cae LEJOS de su caja ASS (centro fuera de la
caja ± un renglón) no es el sub: vuelve al resto y se agrupa con su card. El sub real, leído en su lugar, no cambia.

CASOS REALES (entregables en disco, SÓLO LECTURA; `--sin-vistos` = lo que marca el gate sin el «visto» del coordinador)
  R1  H71-LEAN ad4 39,0-40,0 s — card «¿Y si a mí no me / funciona?» (y1558-1672); sub real «no te funciona» en y1197-1345.
      Antes: «caja1 subtítulo «funciona?» … caja2 texto «Y sia mi no me» (holgura -2px)» (visto 10-11 del coordinador).
  R2  H72-LEAN ad1 42,2-43,6 s — placa de oferta arriba «3x2 / Envío gratis / 3 cuotas…» (y30-260); sub en y1274-1421.
      Antes: «caja1 subtítulo «3x2» … caja2 texto «Envio gratis» (holgura 8px)» (visto 11-11).
NO SE AFLOJA (líneas de OCR REALES de los logs, por la función `separar_sub`)
  N1  H74 ad4 12-11 17:45 — cartel en y1040 con el sub «Mi ventilador» (caja ASS y1028-1138) ENCIMA: el OCR fundió las dos
      capas en «CMi vqntiladapas» (y1050-1176). Choque VERDADERO (se arregló moviendo el cartel a y1330): sigue «texto».
  N2  el sub real leído EN SU LUGAR sigue siendo el sub («no te funciona» y1197-1345, H71 ad4).
  N3  R71-ad2 07-10 — rótulo «DÍA 30» fundido con el sub («LINDIA30.J0») sobre la caja del sub: sigue «texto».
  N4  la misma card de R1, pero puesta DONDE va el sub: es el sub (no se mueve nada de lugar por texto).
"""
import os
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO = Path(__file__).resolve().parents[2]
GATE = REPO / "scripts" / "verificar" / "texto_vs_cara_final.py"
VENV = REPO / ".venv-voz" / "Scripts" / "python.exe"
ENV = {**os.environ, "PYTHONUTF8": "1"}


def gate(proy, pieza, desde, hasta):
    r = subprocess.run([str(VENV), "-X", "utf8", str(GATE), proy, pieza, "--sin-vistos", "--desde", str(desde),
                        "--hasta", str(hasta)], capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env=ENV, cwd=str(REPO))
    out = r.stdout + r.stderr
    return r.returncode, [ln.strip() for ln in out.splitlines() if "TEXTO SOBRE TEXTO" in ln]


def linea(txt, x0, x1, y0, y1, t=0.0):
    """una línea de OCR como las arma `lineas_de` (normalizada a 0-1)."""
    return {"t": t, "txt": txt, "x0": x0 / 1080, "x1": x1 / 1080, "y0": y0 / 1920, "y1": y1 / 1920, "con": 0.9}


def main():
    res = []
    for nom, proy, pieza, d, h in (("R1", "H71-LEAN", "ad4", 38.4, 40.6), ("R2", "H72-LEAN", "ad1", 41.6, 44.2)):
        rc, tst = gate(proy, pieza, d, h)
        res.append((rc == 0 and not tst, f"{nom} {proy} {pieza} {d}-{h} s sin «visto»: rc {rc}"
                    + "".join(f"\n          {ln[:190]}" for ln in tst)))

    sys.path.insert(0, str(GATE.parent))
    try:
        import texto_vs_cara_final as T
        sep = T.separar_sub
    except Exception as ex:  # noqa: BLE001
        res.append((False, f"N1-N4 `texto_vs_cara_final.separar_sub` no existe ({type(ex).__name__})"))
        sep = None
    if sep is not None:
        pal = set()
        # N1: H74 ad4 17:45 — evento ASS que da la caja y1028-1138 x137-943 (yb 1138, fs 100, 13 letras)
        ev = [(0.0, 1.07, "Mi ventilador", 540.0, 1138.0, 100.0)]
        fund = linea("CMi vqntiladapas", 180, 902, 1050, 1176)
        pro, _ = sep([fund], ev, pal)
        res.append((fund not in pro, "N1 H74 ad4: «CMi vqntiladapas» (cartel + sub fundidos) sigue siendo OTRA capa"))
        # R1 en datos: sub real + card de 2 renglones (H71 ad4, evento «no te funciona» \pos(540,1345) fs 134)
        ev = [(38.95, 39.81, "no te funciona", 540.0, 1345.0, 134.0)]
        real = linea("no te funciona", 200, 880, 1210, 1340, 39.2)
        c1 = linea("Y sia mi no me", 304, 738, 1558, 1612, 39.2)
        c2 = linea("funciona?", 298, 576, 1610, 1672, 39.2)
        pro, lej = sep([real, c1, c2], ev, pal)
        res.append((real in pro, "N2 el sub real leído en su lugar sigue siendo el sub"))
        res.append((c2 not in pro and c2 in lej, "N2b el renglón «funciona?» de la card (265 px debajo del sub) NO es el sub"))
        # N3: «DÍA 30» fundido con el sub (R71-ad2): mismo lugar, otro texto, con dígitos
        ev = [(16.5, 17.3, "en un mes", 540.0, 1450.0, 120.0)]
        r71 = linea("LINDIA30.J0", 300, 780, 1330, 1450, 16.8)
        pro, _ = sep([r71], ev, pal)
        res.append((r71 not in pro, "N3 R71-ad2: «LINDIA30.J0» (rótulo fundido con el sub) sigue siendo OTRA capa"))
        # N4: la card de R1 puesta donde va el sub → es el sub (el lugar manda, no se aflojó por texto)
        c2b = linea("funciona?", 298, 576, 1230, 1330, 39.2)
        pro, _ = sep([c2b], [(38.95, 39.81, "no te funciona", 540.0, 1345.0, 134.0)], pal)
        res.append((c2b in pro, "N4 el mismo texto EN el lugar del sub sigue contando como sub"))

    for ok, msg in res:
        print(f"  {'✓' if ok else '✗'} {msg}")
    print("\n" + "=" * 60)
    if all(ok for ok, _ in res):
        print("OK — el subtítulo propio se reconoce por dónde va; los choques reales siguen en rojo.")
        return 0
    print("!! FALLA — ver arriba.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
