# -*- coding: utf-8 -*-
"""test_tipeo_mitad.py — 15-11 23:0x (Leandro: «que cola flow tenga menos tiempo de pausa (mitad al menos), porque cuando escribe
el prompt hasta enviar a generar tarda muchisimo»).
Medido en H77 ref6: armado→clic 65–71 s = prompt 55–59 s (tipeo carácter por carácter, `TIPEO` de content.js) + pausa 10–11 s.
Calcula el tiempo ESPERADO del tipeo con la fórmula de `escribirRealista` (ritmo ms·U(0.4,1.6), pausa de frase, salto de línea,
typos) leyendo los números de `TIPEO` del content.js VIVO, sobre los prompts reales de `H77/_flow/cola.json`:
(1) el modelo reproduce lo medido con los números viejos (15 ms, 45 s, [20,70], [40,160], [120,280]) → 45–65 s
(2) con los números de hoy, el tipeo esperado ≤ la MITAD del viejo
(3) la pausa entre envíos por defecto (selectores-v2.json / content.js) sigue ≥ el piso de 4 s del background
Copia la forma de test_cartel_viejo_sin_cartel.py (chk + RES).  Uso: python -P scripts/verificar/test_tipeo_mitad.py"""
import json
import re
import sys
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
CONTENT = EDIC / "scripts" / "flow" / "extension-v2" / "content.js"
COLA = Path(r"C:\Users\user\Downloads\H77\_flow\cola.json")
RES = []


def chk(n, ok, d=""):
    RES.append((n, "PASA" if ok else "FALLA", d))


def media(r):
    return (r[0] + r[1]) / 2


def tipeo_de_content():
    s = CONTENT.read_text(encoding="utf-8")
    b = re.search(r"const TIPEO = \{(.*?)\n  \};", s, re.S).group(1)
    num = lambda k: float(re.search(rf"\b{k}:\s*([\d.]+)", b).group(1))  # noqa: E731
    par = lambda k: [float(x) for x in re.search(rf"\b{k}:\s*\[([\d.]+),\s*([\d.]+)\]", b).groups()]  # noqa: E731
    nl = [float(x) for x in re.search(r"c === '\\n'\) d \+= azar\(\[([\d.]+),\s*([\d.]+)\]\)", s).groups()]
    teclas = re.findall(r"\b([a-zñ]):\s*'", b)
    return {"ms": num("ms"), "presupuesto_s": num("presupuesto_s"), "error": num("error"),
            "pausaFrase": par("pausaFrase"), "pausaError": par("pausaError"), "nl": nl, "teclas": set(teclas)}


def esperado_s(texto, t):
    """Tiempo esperado (s) de escribirRealista para `texto` con los números `t` (misma fórmula que content.js)."""
    import unicodedata
    chars = list(texto.replace("\r\n", "\n").replace("\r", "\n"))
    ms = min(t["ms"], t["presupuesto_s"] * 1000 / max(1, len(chars)))
    tot = 0.0
    for c in chars:
        base = unicodedata.normalize("NFD", c.lower())[:1]
        if base in t["teclas"]:
            tot += t["error"] * (ms + media(t["pausaError"]) + ms * 0.8 + media(t["pausaError"]))
        d = ms * 1.0  # 0.4 + U(0,1)·1.2 → media 1.0
        if re.match(r"[ ,;:.!?…]", c):
            d += media(t["pausaFrase"])
        if c == "\n":
            d += media(t["nl"])
        tot += d
    return tot / 1000


VIEJO = {"ms": 15, "presupuesto_s": 45, "error": 0.02, "pausaFrase": [20, 70], "pausaError": [40, 160], "nl": [120, 280]}


def main():
    t = tipeo_de_content()
    viejo = dict(VIEJO, teclas=t["teclas"])
    cola = json.loads(COLA.read_text(encoding="utf-8"))
    items = cola.get("items", cola) if isinstance(cola, dict) else cola
    prompts = [i.get("prompt_video") or i.get("prompt_imagen") for i in items if i.get("prompt_video") or i.get("prompt_imagen")]
    chk("hay prompts reales en la cola", len(prompts) > 0, len(prompts))
    ev = [esperado_s(p, viejo) for p in prompts]
    en = [esperado_s(p, t) for p in prompts]
    mv, mn = sum(ev) / len(ev), sum(en) / len(en)
    print(f"prompts {len(prompts)} · {min(map(len, prompts))}–{max(map(len, prompts))} car. · tipeo esperado viejo {mv:.1f} s · hoy {mn:.1f} s")
    chk("el modelo reproduce lo medido con los números viejos (45–65 s)", 45 <= mv <= 65, f"{mv:.1f} s")
    chk("tipeo de hoy ≤ la mitad del viejo", mn <= mv / 2, f"{mn:.1f} s vs {mv / 2:.1f} s")
    s = CONTENT.read_text(encoding="utf-8")
    pe = [float(x) for x in re.search(r"T\.pausa_entre_envios_s \|\| \[([\d.]+),\s*([\d.]+)\]", s).groups()]
    chk("pausa entre envíos por defecto ≥ piso 4 s y ≤ la mitad de [8,25]", pe[0] >= 4 and media(pe) <= media([8, 25]) / 2 + 0.01, pe)

    falla = [x for x in RES if x[1] == "FALLA"]
    for n, v, d in RES:
        print(f"{v:5}  {n}" + (f"  ({d})" if d != "" else ""))
    print(f"\n{len(RES) - len(falla)}/{len(RES)} pasan")
    sys.exit(1 if falla else 0)


if __name__ == "__main__":
    main()
