"""md (con imágenes relativas) → HTML → PDF con Edge headless. Uso: md_pdf.py <archivo.md>"""
import subprocess
import sys
from pathlib import Path

import markdown

md = Path(sys.argv[1]).resolve()
# Leandro 30-10: cada clip con la oración del hook donde va, el tramo en dorado (reescribe el .md gemelo)
if "PROMPTS-FLOW" in md.name.upper():
    sys.path.insert(0, str(Path(__file__).parent))
    from oracion_por_clip import aplicar  # noqa: E402
    _n, _faltan = aplicar(md)
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"oraciones: {_n} clips" + "".join(f"\n  ⚠ {f}" for f in _faltan))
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
