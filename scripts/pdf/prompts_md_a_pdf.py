"""md (con imágenes relativas) → HTML → PDF con Edge headless. Uso: prompts_md_a_pdf.py <archivo.md>

ANTES de renderizar corre `scripts/verificar/gate_prompts_flow.py` (01-11: cámara «Static camera»/«Slow push-in» ·
imagen = CUADRO 0 · analogías): con un ROJO sale rc 1 y NO hay PDF (los amarillos se listan y el PDF sale igual).
"""
import argparse
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
_ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
_ap.add_argument("md", help="el .md de prompts (gemelo del PDF)")
md = Path(_ap.parse_args().md).resolve()   # 01-11: «--help» ya no se toma como ruta (IMPREVISTOS 2788)
# Leandro 30-10: cada clip con la oración del hook donde va, el tramo en dorado (reescribe el .md gemelo)
if "PROMPTS-FLOW" in md.name.upper():
    sys.path.insert(0, str(Path(__file__).parent))
    from oracion_por_clip import aplicar  # noqa: E402
    _n, _faltan = aplicar(md)
    print(f"oraciones: {_n} clips" + "".join(f"\n  ⚠ {f}" for f in _faltan))

# 01-11 (HERRAMIENTA gate-prompts): gate determinista ANTES de renderizar; después de `aplicar` (usa la oración)
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verificar"))
try:
    from gate_prompts_flow import revisar, formatear, ROJO  # noqa: E402
    _hall, _nclips = revisar(md)
except Exception as _e:  # noqa: BLE001 — un gate que no corre NO deja pasar el PDF en silencio
    print(f"⛔ gate_prompts_flow no pudo leer {md.name}: {_e} → sin PDF (correr el gate a mano para ver el detalle)")
    sys.exit(2)
_rojos = [h for h in _hall if h["nivel"] == ROJO]
if _hall:
    print(f"gate_prompts_flow: {_nclips} clips · rojos {len(_rojos)} · amarillos {len(_hall) - len(_rojos)}")
    for _h in _hall:
        print("  " + formatear(_h))
if _rojos:
    print("⛔ ROJO en el gate de prompts → NO se renderiza el PDF. Corregir el .md (o declarar en la sección del clip "
          "«EXCEPCIÓN DECLARADA: <motivo>» para analogía / «CUADRO 0 DECLARADO: <motivo>» para cuadro 0) y volver a correr.")
    sys.exit(1)

import markdown  # noqa: E402 — después del gate: un rojo frena aunque falte el módulo

html =markdown.markdown(md.read_text(encoding="utf-8"), extensions=["tables", "fenced_code"])
# cada prompt = UN párrafo (no <pre>): así el triple clic en el visor de PDF lo selecciona ENTERO
import re  # noqa: E402
ANCHO = 735   # px útiles de la página (A4 a 96 dpi menos márgenes)


# Leandro 20-10: los renglones mínimos de color según la herramienta (la etiqueta que va antes del prompt)
COLOR = {"nano": "#FF6A00", "veo": "#8B00FF"}   # naranja chillón = Nanobanana Pro · morado = Veo 3.1


def _prompt(m):
    etiqueta = m.group(1) or ""
    t = m.group(3).strip().replace("\n", " ")
    color = next((c for k, c in COLOR.items() if k in (m.group(2) or "").lower()), "#555")
    # Leandro 19-10: debajo, el MISMO prompt en UN solo renglón (letra mínima) para copiarlo de un clic triple
    fs = min(11, ANCHO / (0.6 * max(len(t), 1)))   # Consolas: ancho de letra ≈ 0,6 × tamaño
    # Leandro 19-10: 4 copias seguidas (más margen para apuntar con el mouse); cada una = su propio párrafo
    una = f"<p class='una' style='font-size:{fs:.2f}px;color:{color}'>{t}</p>"
    return etiqueta + f"<p class='prompt'>{t}</p>" + una * 4 + "<div style='height:10px'></div>"


html = re.sub(r"(<p>([^<]*)</p>\s*)?<pre><code[^>]*>(.*?)</code></pre>", _prompt, html, flags=re.S)
css = ("body{font-family:Segoe UI,Arial;font-size:12px;margin:28px;color:#111}"
       "table{border-collapse:collapse;margin:8px 0}td,th{border:1px solid #ccc;padding:4px;vertical-align:top}"
       "td img{width:150px;display:block}"
       ".prompt{background:#f4f4f4;padding:8px;font-size:11px;font-family:Consolas,monospace;margin-bottom:2px}"
       ".una{white-space:nowrap;overflow:hidden;font-family:Consolas,monospace;margin:0;padding:1px 0;color:#555}"
       ".oracion{font-size:13px;margin:4px 0 8px;padding:6px 8px;border-left:3px solid #B8860B;background:#fffaf0}"
       "h2{border-top:1px solid #ddd;padding-top:10px;margin-top:18px}")
out_html = md.with_suffix(".html")
out_html.write_text(f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>{html}</body></html>",
                    encoding="utf-8")
pdf = md.with_suffix(".pdf")
edge = next(p for p in [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"] if Path(p).exists())
import tempfile, time  # 21-10: Edge vuelve (rc 0) ANTES de escribir el PDF → esperarlo antes de borrar el .html
if pdf.exists():
    pdf.unlink()
subprocess.run([edge, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}",
                "--user-data-dir=" + tempfile.mkdtemp(prefix="edge_pdf_"),
                out_html.as_uri()], capture_output=True, timeout=120)
_t0 = time.time()
while time.time() - _t0 < 90 and not (pdf.exists() and pdf.stat().st_size > 0):
    time.sleep(1)
time.sleep(1)
out_html.unlink()
print(pdf, pdf.stat().st_size if pdf.exists() else "NO SE CREÓ")
