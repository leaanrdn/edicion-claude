# -*- coding: utf-8 -*-
"""placa_png.py — una PLACA de `remotion/src/Placas.tsx` (comparacion · lista · titulo…) como PNG RGBA (fondo transparente),
para usarla en `split.json` → `placas` o como `insert`. Nace en H49 ad6 (FIRMA COMPARA: el motor no tiene pizarra).
Remotion dibuja sólo la capa (video "" = fondo transparente) y `still` saca UN cuadro del instante `--t` de la placa.

    python scripts/componer/placa_png.py --tipo comparacion --out ad6/edit/placas/compara_a.png --t 0.5 \
        --caja 80,1030,1000,1590 \
        --datos '{"a":{"titulo":"Pastilla","linea":"pasa por el estómago"},"b":{"titulo":"Gotas","linea":"debajo de la lengua"}}'

--t: segundos desde que entra la placa (ritmo: entra 0,1 · escalón 0,5 → a entra a 0,1 y b a 0,6; con --t 0,5 sólo se ve a;
con --t 1,6 se ven las dos). --tema '{"acento":"#C8941E",…}' pisa campos del tema «robles» de la casa (paleta Mentra).
"""
import argparse, json, shutil, subprocess, sys, tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
REM = EDIC / "remotion"
FUENTES = [("Roboto SemiBold", "Roboto/static/Roboto-SemiBold.ttf", "normal"),
           ("Roboto ExtraBold", "Roboto/static/Roboto-ExtraBold.ttf", "normal"),
           ("Roboto Black", "Roboto/static/Roboto-Black.ttf", "normal"),
           ("Roboto Mono Medium", "RobotoMono/static/RobotoMono-Medium.ttf", "normal"),
           ("Instrument Serif", "InstrumentSerif/InstrumentSerif-Italic.ttf", "normal")]
TEMA = {"acento": "#C8941E", "tarjeta": "#FFFFFF", "texto": "#1A1A1A", "texto2": "#5B6270", "borde": "#E3E8EF",
        "ok": "#43A047", "no": "#E53935", "fondo_full": "claro", "radio": 22, "estilo": "robles",
        "f": {"semi": "Roboto SemiBold", "bold": "Roboto ExtraBold", "black": "Roboto Black",
              "serif": "Instrument Serif", "mono": "Roboto Mono Medium"}}
DISENO = {"comparacion": [920, 560]}
# «videomm»: fila ✓ con tinte neutro y sin borde azul (el «robles» trae azul #0052FF fuera de la paleta Mentra)
FUENTES_VMM = [("Montserrat", "Montserrat/static/Montserrat-SemiBold.ttf", "600"),
               ("Montserrat", "Montserrat/static/Montserrat-Bold.ttf", "700"),
               ("Montserrat", "Montserrat/static/Montserrat-ExtraBold.ttf", "800"),
               ("Anton", "Anton/Anton-Regular.ttf", "normal")]
TEMA_VMM = {"acento": "#C8941E", "tarjeta": "#FFFFFF", "texto": "#1A1A1A", "texto2": "#4A4F5A", "borde": "transparent",
            "ok": "#C8941E", "no": "#E53935", "fondo_full": "video", "radio": 44, "estilo": "videomm",
            "f": {"semi": "Montserrat", "bold": "Montserrat", "black": "Anton", "serif": "Montserrat", "mono": "Montserrat"}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tipo", default="comparacion")
    ap.add_argument("--datos", required=True)
    ap.add_argument("--caja", required=True, help="x0,y0,x1,y1")
    ap.add_argument("--t", type=float, default=1.6)
    ap.add_argument("--diseno", default=None, help="w,h (default por tipo)")
    ap.add_argument("--tema", default="{}")
    ap.add_argument("--estilo", default="robles", choices=["robles", "videomm"])
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    caja = [int(x) for x in a.caja.split(",")]
    dis = [int(x) for x in a.diseno.split(",")] if a.diseno else DISENO[a.tipo]
    vmm = a.estilo == "videomm"
    tema = {**(TEMA_VMM if vmm else TEMA), **json.loads(a.tema)}
    pub = Path(tempfile.mkdtemp(prefix="placa_png_"))
    fuentes = []
    for fam, rel, w in (FUENTES_VMM if vmm else FUENTES):
        src = EDIC / "fonts" / rel
        if not src.exists():
            sys.exit(f"!! falta la fuente {src}")
        shutil.copy2(src, pub / src.name)
        fuentes.append({"family": fam, "archivo": src.name, "weight": w})
    placa = {"id": "p1", "tipo": a.tipo, "modo": "insert", "t0": 0, "t1": 30, "caja": caja, "diseno": dis,
             "ritmo": {"entra": 0.1, "escalon": 0.5, "cuenta": 0.6, "sale": 0.1}, "datos": json.loads(a.datos),
             "fondo": "ninguno", "transicion": "corte"}
    props = {"video": "", "base": "", "fps": 30, "width": 1080, "height": 1920, "duracion_s": 31, "fuentes": fuentes,
             "halo": {"bord": 0, "blur": 16, "op": 0.3, "shad": 0, "shad_op": 0, "modo": "difusa"},
             "renglones": [], "placas": [placa], "tema": tema}
    pp = pub / "props.json"
    pp.write_text(json.dumps(props, ensure_ascii=False), encoding="utf-8")
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["node", str(REM / "node_modules" / "@remotion" / "cli" / "remotion-cli.js"), "still", "src/index.ts",
           "UgcDinamico", str(out), f"--props={pp}", f"--public-dir={pub}", f"--frame={int(round(a.t * 30))}",
           "--image-format=png", "--log=error", "--timeout=120000"]
    r = subprocess.run(cmd, cwd=str(REM), capture_output=True, text=True, encoding="utf-8", errors="replace")
    shutil.rmtree(pub, ignore_errors=True)
    if r.returncode or not out.exists():
        sys.exit("!! remotion still falló:\n" + (r.stderr or r.stdout)[-1500:])
    print(f"OK {out}")


if __name__ == "__main__":
    main()
