# -*- coding: utf-8 -*-
"""test_caja_seleccion.py — 01-11 (HERRAMIENTA, OK de Leandro 01-11 19:0x, H67-R3 ad4): la CAJA DE SELECCIÓN del paso cartel
(`texto_pantalla.py --caja-seleccion PALABRA`) y las piezas puras del gate `scripts/verificar/caja_seleccion.py`.
Cubre: lo NO SOPORTADO sale en ROJO (sin --video, eventual, estilo con fondo, fases, color raro, palabra ausente o repetida) ·
la geometría (marco = tinta REAL ± pad, origen PAR, 2 cuadros de pop + la fija, manijas, dentro del cuadro, sin pisar letras) ·
el aire a las vecinas (`_sel_partes`: 29 px de tinta; con halo 37) · sin el flag no cambia nada · `pedidas` · `choca_cara` ·
`cortes_dentro` con un timeline falso. Render con `--solo-plan` sobre un clip sintético de 1 s (sin overlay de ffmpeg).
Uso: python scripts/verificar/test_caja_seleccion.py   (exit 0 = pasa)"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
TP = EDIC / "texto_pantalla.py"
FUENTE = EDIC / "fonts" / "InstrumentSerif" / "InstrumentSerif-Italic.ttf"
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
fallas = []


def chk(n, ok, extra=""):
    ok = bool(ok)
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if not ok and str(extra) else ""))
    if not ok:
        fallas.append(n)


T = Path(tempfile.mkdtemp(prefix="test_caja_sel_"))
VID = T / "base.mp4"
BASE = ["¿También te pasa?", "--estilo", "sombra", "--sombra", "nube", "--rojas", "no", "--fuente", str(FUENTE),
        "--lado", "abajo", "--desde", "0", "--hasta", "0.9", "--y-manual", "1500", "--sin-hueco"]


def tp(*args, out="c.png", video=True):
    v = ["--video", str(VID), "--solo-plan"] if video else []
    r = subprocess.run([sys.executable, str(TP), *args, *v, "--out", str(T / out)], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", cwd=str(T), creationflags=NO_WINDOW,
                       env={**os.environ, "PYTHONUTF8": "1"})
    return r.returncode, r.stdout + r.stderr


def sidecar(out):
    try:
        return json.loads((T / out).with_suffix(".json").read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}


try:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "color=c=0x6a7f8f:s=1080x1920:d=1:r=30",
                    "-pix_fmt", "yuv420p", str(VID)], check=True, creationflags=NO_WINDOW)

    # ── lo NO SOPORTADO = ROJO, nunca una caja a medias ──
    rc, o = tp(*BASE, "--caja-seleccion", "pasa", video=False)
    chk("sin --video: ROJO NO SOPORTADO", rc != 0 and "NO SOPORTADO" in o and "falta --video" in o, o[-400:])
    rc, o = tp(*BASE, "--caja-seleccion", "pasa", "--eventual")
    chk("texto eventual: ROJO (el eventual jamás lleva caja)", rc != 0 and "TEXTO EVENTUAL" in o, o[-400:])
    rc, o = tp("¿También te pasa?", "--estilo", "negra", "--caja-seleccion", "pasa", "--sin-hueco")
    chk("estilo con FONDO (negra): ROJO", rc != 0 and "tiene FONDO" in o, o[-400:])
    rc, o = tp(*BASE, "--caja-seleccion", "pasa", "--fases", "si")
    chk("--fases si: ROJO", rc != 0 and "UNA fase" in o, o[-400:])
    rc, o = tp(*BASE, "--caja-seleccion", "pasa", "--caja-seleccion-color", "violetita")
    chk("color no entendido: frena", rc != 0 and "no entendido" in o, o[-400:])
    rc, o = tp(*BASE, "--caja-seleccion-color", "#FF0000")
    chk("un --caja-seleccion-* sin la palabra: ROJO", rc != 0 and "falta la palabra" in o, o[-400:])
    rc, o = tp(*BASE, "--caja-seleccion", "nunca")
    chk("palabra que no está: ROJO", rc != 0 and "no está en el cartel" in o, o[-400:])
    rc, o = tp("Te pasa y te pasa", "--estilo", "sombra", "--sombra", "nube", "--rojas", "no", "--fuente", str(FUENTE),
               "--lado", "abajo", "--desde", "0", "--hasta", "0.9", "--y-manual", "1500", "--sin-hueco", "--caja-seleccion", "pasa")
    chk("palabra repetida: ROJO (va en UNA)", rc != 0 and "2 veces" in o, o[-400:])
    rc, o = tp(*BASE, "--caja-seleccion", "pasa", "--caja-seleccion-desde", "0.8")
    chk("ventana de menos de 3 cuadros: ROJO", rc != 0 and "demasiado corta" in o, o[-400:])

    # ── caso H67-R3 ad4: geometría ──
    rc, o = tp(*BASE, "--caja-seleccion", "pasa", out="ok.png")
    sc = sidecar("ok.png").get("caja_seleccion") or {}
    chk("ad4 (Instrument Serif Italic, nube, abajo): rc 0 + sidecar con la caja", rc == 0 and bool(sc), o[-600:])
    if sc:
        ti, ma = sc["tinta"], sc["marco"]
        chk("marco = tinta REAL ± 18 (pad de la muestra)",
            all(abs(ma[i] - (ti[i] - 18)) < 0.6 for i in (0, 1)) and all(abs(ma[i] - (ti[i] + 18)) < 0.6 for i in (2, 3)), f"{ti} {ma}")
        chk("token con la puntuación pegada («pasa?»)", sc.get("token") == "pasa?", sc.get("token"))
        chk("origen de las capas PAR (overlay yuv420 trunca a par)", sc["png_xy"][0] % 2 == 0 and sc["png_xy"][1] % 2 == 0, sc["png_xy"])
        chk("2 cuadros de pop + la fija (3 PNG en disco)", len(sc["pngs"]) == 3 and all(Path(p).exists() for p in sc["pngs"]), sc["pngs"])
        chk("exterior = marco ± media manija (9)", abs(sc["exterior"][0] - (ma[0] - 9)) < 0.6 and abs(sc["exterior"][3] - (ma[3] + 9)) < 0.6)
        chk("dentro del cuadro, no pisa letras, tinta verificada ≥ 95 %",
            sc["dentro_cuadro"] and sc["pisa_letras_px"] == 0 and sc["verificada"] >= 0.95, f"{sc['pisa_letras_px']} {sc['verificada']}")
        chk("color y grosor de la muestra (#1FB5FF · 4 · manija 18), sin halo", sc["color"] == "#1FB5FF" and sc["grosor"] == 4
            and sc["manija"] == 18 and sc["sombra"] is False)
        chk("ventana = el cartel quieto hasta su --hasta", abs(sc["desde"] - 0.0) < 1e-6 and abs(float(sc["hasta"]) - 0.9) < 1e-6,
            f"{sc['desde']} {sc['hasta']}")
        from PIL import Image
        import numpy as np
        fij = np.asarray(Image.open(sc["pngs"][-1]).convert("RGBA")).astype(int)
        ox, oy = sc["png_xy"]
        cx, cy = int(round((ma[0] + ma[2]) / 2)) - ox, int(round(ma[1])) + 1 - oy     # mitad del lado de arriba, adentro del trazo
        chk("trazo de arriba opaco y cian", fij[cy, cx, 3] >= 250 and abs(fij[cy, cx, :3] - [31, 181, 255]).max() <= 6, fij[cy, cx])
        mx, my = int(round(ma[0])) - ox, int(round(ma[1])) - oy                         # centro de la manija de arriba-izq
        chk("manija blanca en la esquina", fij[my, mx, 3] >= 250 and fij[my, mx, :3].min() >= 245, fij[my, mx])
        mid = fij[cy + 30, cx]
        chk("SIN relleno (adentro del marco, transparente)", mid[3] == 0, mid)
        fs_sel = (sidecar("ok.png").get("caja_seleccion_fs") or {})
        chk("el aire a las vecinas no agranda el renglón (fs baja, no sube)", not fs_sel or fs_sel["con_caja"] <= fs_sel["sin_caja"], fs_sel)

    # ── sin el flag: nada cambia ──
    rc, o = tp(*BASE, out="sin.png")
    chk("sin --caja-seleccion: sidecar SIN caja y sin capas caja_sel_*", rc == 0 and "caja_seleccion" not in sidecar("sin.png")
        and not list(T.glob("caja_sel_sin*")), o[-400:])

    # ── halo opcional ──
    rc, o = tp(*BASE, "--caja-seleccion", "pasa", "--caja-seleccion-sombra", "si", out="halo.png")
    sh = sidecar("halo.png").get("caja_seleccion") or {}
    chk("--caja-seleccion-sombra si: halo en el sidecar, aire 37 px, sin pisar letras",
        rc == 0 and sh.get("sombra") is True and sh.get("pisa_letras_px") == 0 and "aire de 37 px" in o, o[-600:])

    # ── piezas puras ──
    import texto_pantalla as TPM
    from PIL import ImageFont
    f = ImageFont.truetype(str(FUENTE), 117)
    TPM.CAJA_SEL_ESP = ("pasa", 29.0)
    p = TPM._sel_partes(f, "¿También te pasa?")
    gap_i = (p[3] + p[5] + f.getbbox(p[1])[0]) - f.getbbox(p[0])[2] if p else None
    chk("_sel_partes: abre 29 px de tinta a la vecina de la izquierda", p is not None and abs(gap_i - 29) < 1.0, gap_i)
    chk("_sel_partes: palabra al final del renglón = sin aire a la derecha", p is not None and p[6] == 0.0, p and p[6])
    chk("_sel_partes: palabra repetida o ausente = None (no abre aire)", TPM._sel_partes(f, "pasa y pasa") is None
        and TPM._sel_partes(f, "otra cosa") is None)
    w_con = TPM._largo(f, None, "¿También te pasa?")
    TPM.CAJA_SEL_ESP = None
    w_sin = TPM._largo(f, None, "¿También te pasa?")
    chk("_largo cuenta el aire (más ancho con la caja)", w_con > w_sin + 10, f"{w_con} vs {w_sin}")

    import caja_seleccion as G
    ed = {"ad4": {"cartel": [{"texto": "a", "opts": "--estilo sombra"}, {"texto": "¿También te pasa?",
                                                                         "opts": "--estilo sombra --caja-seleccion pasa"}]},
          "ad5": {"cartel": "X", "cartel_opts": "--caja-seleccion=X"}, "ad6": {"cartel": [{"texto": "b", "opts": ""}]}}
    chk("pedidas: el ÚLTIMO cartel de la lista = final_txt", [n for n, _ in G.pedidas(ed, "ad4")] == ["final_txt"], G.pedidas(ed, "ad4"))
    chk("pedidas: cartel_opts (forma vieja) y --flag=valor", [n for n, _ in G.pedidas(ed, "ad5")] == ["final_txt"])
    chk("pedidas: sin el flag = nada", G.pedidas(ed, "ad6") == [])
    chk("choca_cara: caja sobre la cara > 0 · lejos = 0", G.choca_cara((400, 500, 600, 640), (420, 520, 200, 260)) > 0
        and G.choca_cara((300, 1500, 700, 1650), (420, 520, 200, 260)) == 0)
    chk("choca_cara: el margen de pelo (10 %) cuenta", G.choca_cara((400, 480, 600, 515), (420, 520, 200, 260)) > 0)
    e = T / "edit"
    e.mkdir()
    (e / "timeline.json").write_text(json.dumps({"takes": [{"i": 0, "out0": 0.0, "out1": 1.2, "cut0": 0.0},
                                                          {"i": 1, "out0": 1.2, "out1": 4.0, "cut0": 0.0}]}), encoding="utf-8")
    chk("cortes_dentro: el corte de 1,20 dentro de 0-3,15 → [1.2]", G.cortes_dentro(e, 0.0, 3.15) == [1.2], G.cortes_dentro(e, 0.0, 3.15))
    chk("cortes_dentro: la caja que APARECE en el corte (desde 1,2) = sin cortes", G.cortes_dentro(e, 1.2, 3.15) == [])
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
