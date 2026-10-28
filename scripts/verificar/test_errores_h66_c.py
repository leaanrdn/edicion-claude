# -*- coding: utf-8 -*-
"""test_errores_h66_c.py — bloque C de los errores H66 (28-10): checklist --cx · marco_pip desplazar_x · stock --adoptar
describe al índice · costo --seco-cierre no escribe · cola compartida · muestra_rojo · hook FOUNDER corto. Todo en tempdir."""
import ast
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
TMP = Path(tempfile.mkdtemp(prefix="test_h66c_"))
for p in ("scripts/componer", "scripts/banco", "scripts/estado", "scripts/verificar", "scripts/comun", "scripts/analisis", ""):
    sys.path.insert(0, str(EDIC / p))
NW = 0x08000000
fallas = []


def chk(n, ok):
    print(("PASA " if ok else "FALLA"), n)
    if not ok:
        fallas.append(n)


def mp4(p, dur=2, color="blue"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c={color}:s=1080x1920:r=30:d={dur}",
                    "-pix_fmt", "yuv420p", str(p)], capture_output=True, creationflags=NW)
    return p


# ---- C1 checklist --cx
import checklist_placa as CP  # noqa: E402
cx, banda = CP.cx_auto((347, 702), 103)
chk("cx auto: persona x347-702 (H66 ad6) → lado derecho, centro de la banda libre", banda == (732, 1080) and cx == 906)
cx2, _ = CP.cx_auto((60, 1020), 103)
chk("cx auto: no entra al costado → None (sale 2)", cx2 is None)
out = TMP / "chk.mp4"
r = subprocess.run([sys.executable, str(EDIC / "scripts/componer/checklist_placa.py"), "--out", str(out), "--dur", "0.5",
                    "--items", "@0.0@9", "--h", "1920", "--cx", "850"], capture_output=True, creationflags=NW)
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "0.4", "-i", str(out), "-frames:v", "1", "-f", "rawvideo", "-pix_fmt",
                      "gray", "-"], capture_output=True, creationflags=NW).stdout
if len(raw) >= 1080 * 1920:
    fila = raw[960 * 1080:961 * 1080]
    xs = [x for x in range(1080) if fila[x] > 60]
    chk("--cx 850: el casillero queda alrededor de x=850 (no en 540)", bool(xs) and 780 < min(xs) and max(xs) < 920)
else:
    chk("--cx 850 renderiza", False)

# ---- C1 marco_pip desplazar_x (la función se saca del fuente: marco_pip corre al importarse)
src = (EDIC / "scripts/componer/marco_pip.py").read_text(encoding="utf-8")
fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == "desplazar")
ns = {}
exec(compile(ast.Module(body=[fn], type_ignores=[]), "marco_pip", "exec"), ns)
chk("desplazar_x ausente → sin filtro (nada cambia)", ns["desplazar"]({}, 1080, 1920) == "")
fl = ns["desplazar"]({"desplazar_x": 451}, 1080, 1920)
chk("desplazar_x 451 → par 452 + smear a la izquierda (receta de ad5)",
    fl == ",pad=1532:1920:452:0,fillborders=left=452:mode=smear,crop=1080:1920:0:0")
img = TMP / "half.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=black:s=540x1920:d=0.2", "-f", "lavfi", "-i",
                "color=c=white:s=540x1920:d=0.2", "-filter_complex", "[0][1]hstack,format=yuv420p", str(img)],
               capture_output=True, creationflags=NW)
for d, esperado in ((300, (0,)), (-300, (0,))):   # x=100 sigue negro; x=700: negro si +300, blanco si −300
    g = subprocess.run(["ffmpeg", "-v", "error", "-i", str(img), "-vf", "scale=1080:1920" + ns["desplazar"]({"desplazar_x": d}, 1080, 1920)
                        + ",format=gray", "-frames:v", "1", "-f", "rawvideo", "-"], capture_output=True, creationflags=NW).stdout
    ok = len(g) >= 1080 * 1920 and (g[960 * 1080 + 700] > 128) == (d < 0) and abs(g[960 * 1080 + 100] - esperado[0]) < 40
    chk(f"desplazar_x {d:+d}: el corte negro/blanco se corre {d:+d} px y el borde vacío se estira", ok)

# ---- C2 stock --adoptar describe 3 cuadros al índice (lector simulado)
import stock_video as SV  # noqa: E402
clip = mp4(TMP / "audifonos.mp4")
idx = TMP / "_INDICE_GEMINI.json"
idx.write_text(json.dumps({"otro/x.mp4": {"descripcion": "queda"}, "stock/audifonos.mp4": {"tags": ["viejo"]}}), encoding="utf-8")
vistos = []


def lector(jpg, preg):
    from PIL import Image
    vistos.append(Image.open(jpg).size)
    m = len(vistos) == 2
    return {"descripcion": "Unos audífonos sobre una mesa.", "manos": m, "hay_persona": m, "personas": [],
            "objetos": ["audífonos"] + (["libro"] if m else []), "texto_visible": "", "_modelo": "mock"}


e = SV.describir_adoptado(clip, indice=idx, lector=lector)
d = json.loads(idx.read_text(encoding="utf-8"))
chk("3 cuadros a TAMAÑO REAL (no mosaico)", vistos == [(1080, 1920)] * 3)
chk("la mano de UN cuadro → hay_persona/solo_manos/manos", e and e["hay_persona"] and e["solo_manos"] and e["manos"])
chk("objetos de los 3 cuadros juntos y en la descripción", e["objetos"] == ["audífonos", "libro"] and "libro" in e["descripcion"])
chk("índice: entrada nueva fusionada, el resto intacto",
    d["otro/x.mp4"] == {"descripcion": "queda"} and d["stock/audifonos.mp4"]["tags"] == ["viejo"]
    and "local" not in d["stock/audifonos.mp4"]["_fuente"])
antes = idx.read_text(encoding="utf-8")
e2 = SV.describir_adoptado(clip, k="stock/z.mp4", indice=idx, lector=lambda j, p: {"_error": "429"})
chk("sin respuesta → None y el índice NO se toca (SIN_INDICE)", e2 is None and idx.read_text(encoding="utf-8") == antes)

# ---- C4 costo --seco-cierre no escribe
os.environ["EDICION_COSTOS_DIR"] = str(TMP / "costos")
(TMP / "costos").mkdir()
reg0 = {"HTEST": {"inicio": "2026-10-28 10:00:00"}}
(TMP / "costos" / "registro-edicion.json").write_text(json.dumps(reg0), encoding="utf-8")
import costo_edicion_tanda as CT  # noqa: E402
llamadas = []
CT.info_tanda = lambda t: {"arch": "HTEST", "clave": None, "ambiguo": False, "prefijo": "HTEST"}
CT.entregables = lambda i: []
CT.medir = lambda *a, **k: ({"pasos": 1, "tok": 1e6, "u": {"crudo": 1, "eq": 1, "eq_modelo": 1}, "piezas_set": {"ad1"}},
                            {"n": 1, "tok": 1e6, "u": {"crudo": 1, "eq": 1, "eq_modelo": 1}})
CT.informe = lambda *a, **k: "INFORME"
CT.u_json = lambda u: u
CT.cierre_extras = lambda info, t, seco: llamadas.append(seco)
sys.argv = ["x", "HTEST", "--cerrar", "--seco-cierre"]
CT.main()
chk("--seco-cierre: no escribe el informe ni cierra el registro",
    not (TMP / "costos" / "HTEST-costo-edicion.md").exists()
    and json.loads((TMP / "costos" / "registro-edicion.json").read_text(encoding="utf-8")) == reg0 and llamadas == [True])
sys.argv = ["x", "HTEST", "--cerrar"]
CT.main()
chk("--cerrar (sin seco) sí escribe", (TMP / "costos" / "HTEST-costo-edicion.md").exists()
    and "cierre" in json.loads((TMP / "costos" / "registro-edicion.json").read_text(encoding="utf-8"))["HTEST"])

# ---- C5 cola compartida
import cola_actualizar as CA  # noqa: E402
DLc = TMP / "DL"
CA.DL = DLc
(DLc / "FOUNDER" / "FOUNDER-H98-R1-X").mkdir(parents=True)
(DLc / "FOUNDER" / "FOUNDER-H98-SOLA").mkdir(parents=True)
comp = DLc / "FOUNDER" / "FOUNDER-H98-H99" / "_SIGUIENTE-SESION.md"
comp.parent.mkdir(parents=True)
txt_c = "# cola\n\n| # | tarea | estado |\n|---|---|---|\n| 1 | ad1 de otra cosa | ⏳ |\n| 2 | ad1 FOUNDER-H98-R1-X editar | ⏳ |\n"
comp.write_text(txt_c, encoding="utf-8")
CA.estado = lambda T: {"piezas": [{"pieza": "ad1", "fase": "editando", "proximo": "editar.py"}]}
rc = CA.main([str(DLc / "FOUNDER" / "FOUNDER-H98-R1-X"), "--seco"])
chk("sin cola propia → usa la COMPARTIDA que la nombra (rc 0, seco no escribe)", rc == 0 and comp.read_text(encoding="utf-8") == txt_c)
rc = CA.main([str(DLc / "FOUNDER" / "FOUNDER-H98-R1-X")])
nuevo = comp.read_text(encoding="utf-8")
chk("compartida: sólo la fila que nombra la tanda cambia; la otra ad1 queda", "| 1 | ad1 de otra cosa | ⏳ |" in nuevo
    and "(auto)" in nuevo.split("| 2 |")[1] and len([x for x in nuevo.splitlines() if x.startswith("|")]) == 4)
rc = CA.main([str(DLc / "FOUNDER" / "FOUNDER-H98-SOLA")])
chk("sin cola propia ni compartida → rc 0 «sin cola propia»", rc == 0)

# ---- C6 muestra_rojo (Downloads falso; nunca pisa una MUESTRA existente)
import muestra_rojo as MR  # noqa: E402
td = DLc / "FOUNDER" / "FOUNDER-H98-R1-X"
(td / "_logs" / "ad1_cierre").mkdir(parents=True)
(td / "_logs" / "ad1_cierre" / "cartel_contraste.log").write_text(
    "ok final_txt_1\n     !!  1.10s    1.4:1  (caja)\n     !!  1.10s  repetido\n     !!  1.60s    1.4:1  (caja)\nROJO\n", encoding="utf-8")
mp4(td / "ad1" / "edit" / "final.mp4" if (td / "ad1" / "edit").mkdir(parents=True) is None else None, dur=2)
(DLc / "MUESTRA-FOUNDER-H98-R1-X-ad1-cartel_contraste.png").write_bytes(b"hecha a mano")
rc = MR.main([str(td), "ad1", "cartel_contraste", "--dl", str(DLc)])
auto = DLc / "MUESTRA-FOUNDER-H98-R1-X-ad1-cartel_contraste-auto.png"
from PIL import Image  # noqa: E402
chk("muestra_rojo: rc 0, NO pisa la hecha a mano, va con -auto",
    rc == 0 and (DLc / "MUESTRA-FOUNDER-H98-R1-X-ad1-cartel_contraste.png").read_bytes() == b"hecha a mano" and auto.exists())
chk("muestra_rojo: 2 cuadros (tiempos sin repetir) de 432×768 + rótulo", auto.exists() and Image.open(auto).size == (864, 798))
chk("tiempos: 1.er «NN.NNs» de cada «!!»", MR.tiempos("  !! 22.30s capa y 266-457\n !!  40.52s 1.4:1") == [(22.3, "capa y 266-457"), (40.52, "1.4:1")])
rc = MR.main([str(td), "ad1", "no_existe", "--dl", str(DLc)])
chk("gate sin log → rc 2", rc == 2)

# C8 (aviso de hook FOUNDER corto) se sacó 28-10: los hooks FOUNDER vienen GRABADOS, no se escriben (Leandro)
sys.exit(1 if fallas else 0)
