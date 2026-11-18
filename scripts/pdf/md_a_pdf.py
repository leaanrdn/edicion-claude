# -*- coding: utf-8 -*-
"""md_a_pdf.py — INFORME en Markdown → PDF con el formato de la casa (Edge headless, sin IA, sin tokens).

    python scripts/pdf/md_a_pdf.py <informe.md> [--out <x.pdf>]

Por qué (03-11, Leandro: «que los pdf regulares se fabriquen sin uso de Claude»): los informes (ANÁLISIS, ESTADO,
DECISIONES, investigaciones) se armaban escribiendo CÓDIGO reportlab a mano cada vez — el de Foco-visual-ViNet-v2
fueron ~900 renglones y varias vueltas de render para sacar páginas en blanco. Ahora el informe es SÓLO el texto:
se escribe el .md y esto (o la fábrica, `fabrica.py`, que lo corre sola al guardar) lo dibuja.

Qué entiende del .md (Markdown normal + 4 convenciones):
  · el 1.er `# Título` = portada; el párrafo que lo sigue = bajada (gris, más grande)
  · `## Sección` / `### Sub` · tablas · listas · **negrita** · `código` · bloques ``` (monoespaciado)
  · `> texto` = recuadro de aviso (borde de color); `> **Título.** texto` le pone título
  · `![pie de foto](ruta/relativa.jpg)` = figura centrada con su pie (la ruta, relativa al .md)
  · `<!-- salto -->` = salto de página · `<!-- pdf -->` en los 3 primeros renglones = la fábrica lo arma sola
Al pie de cada página: el título y «n / N» (fitz, después de Edge). El PDF sale al lado del .md con su nombre.
NO es para prompts de Flow (ésos: `prompts_md_a_pdf.py`, con su gate y sus 4 renglones para copiar).
"""
import argparse
import html as H
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001 — pythonw sin consola
    pass

EDGE = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"]
FUENTE_PIE = r"C:\Windows\Fonts\segoeui.ttf"
ACENTO = "#2a78d6"

CSS = f"""
@page {{ size: A4; margin: 16mm 16mm 18mm 16mm; }}
body {{ font-family: 'Segoe UI', Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #1a1a1a; }}
h1 {{ font-size: 24pt; line-height: 1.15; margin: 0 0 6pt; color: #111; }}
p.bajada {{ font-size: 12.5pt; color: #555; margin: 0 0 14pt; }}
h2 {{ font-size: 15pt; color: {ACENTO}; border-top: 1.2pt solid #d8dde3; padding-top: 8pt; margin: 18pt 0 6pt;
      break-after: avoid; }}
h3 {{ font-size: 12pt; margin: 12pt 0 4pt; break-after: avoid; }}
p {{ margin: 0 0 7pt; }}
ul, ol {{ margin: 0 0 8pt; padding-left: 18pt; }}
li {{ margin: 0 0 2pt; }}
table {{ border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 9.5pt; break-inside: auto; }}
th {{ background: #eef2f6; text-align: left; font-weight: 600; }}
th, td {{ border: 0.6pt solid #cfd6de; padding: 3.5pt 5pt; vertical-align: top; }}
tr {{ break-inside: avoid; }}
blockquote {{ margin: 8pt 0 10pt; padding: 7pt 10pt; border-left: 3pt solid {ACENTO}; background: #f3f7fc;
              break-inside: avoid; }}
blockquote p:last-child {{ margin-bottom: 0; }}
code {{ font-family: Consolas, monospace; font-size: 9pt; background: #f2f2f2; padding: 0 2pt; }}
pre {{ background: #f4f4f4; padding: 7pt 9pt; white-space: pre-wrap; break-inside: avoid; }}
pre code {{ background: none; padding: 0; }}
figure {{ margin: 8pt 0 12pt; text-align: center; break-inside: avoid; }}
figure img {{ max-width: 100%; max-height: 120mm; width: auto; }}  /* 120 mm: entra con texto arriba; sin tope, una
                                                                        figura alta salta de página y deja medio hueco */
figcaption {{ font-size: 9pt; color: #666; margin-top: 3pt; }}
img {{ max-width: 100%; }}
.salto {{ break-after: page; }}
"""


def a_html(texto):
    import markdown
    texto = re.sub(r"<!--\s*salto\s*-->", '<div class="salto"></div>', texto)
    cuerpo = markdown.markdown(texto, extensions=["tables", "fenced_code", "sane_lists"])
    # portada: el párrafo que sigue al primer h1 es la bajada
    cuerpo = re.sub(r"(</h1>\s*)<p>", r'\1<p class="bajada">', cuerpo, count=1)
    # imagen sola en su párrafo → figura con el alt como pie
    def _fig(m):
        alt = H.unescape(m.group(2))
        pie = f"<figcaption>{H.escape(alt)}</figcaption>" if alt.strip() else ""
        return f"<figure>{m.group(1)}{pie}</figure>"
    cuerpo = re.sub(r'<p>(<img[^>]*?alt="([^"]*)"[^>]*>)</p>', _fig, cuerpo)
    m = re.search(r"<h1>(.*?)</h1>", cuerpo, re.S)
    titulo = H.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else ""
    return cuerpo, titulo


def pie_de_pagina(pdf, titulo):
    """«título · n / N» abajo de cada página (Edge sin encabezado ni pie)."""
    import fitz
    doc = fitz.open(pdf)
    n = len(doc)
    for i, pg in enumerate(doc, 1):
        r = pg.rect
        kw = dict(fontsize=7.5, color=(0.45, 0.45, 0.45), fontname="segoe", fontfile=FUENTE_PIE)
        if titulo:
            pg.insert_text((45, r.height - 22), titulo[:90], **kw)
        num = f"{i} / {n}"
        pg.insert_text((r.width - 45 - 4.2 * len(num), r.height - 22), num, **kw)
    tmp = Path(pdf).with_suffix(".tmp.pdf")
    doc.save(tmp, garbage=3, deflate=True)
    doc.close()
    tmp.replace(pdf)
    return n


def renderizar(md, out=None, pie=True):
    """pie=False: sin «título · n / N» (la portada que fabrica.py pega delante de otros PDF: su «1 / 1» mentía)."""
    md = Path(md).resolve()
    out = Path(out).resolve() if out else md.with_suffix(".pdf")
    cuerpo, titulo = a_html(md.read_text(encoding="utf-8"))
    # el .html va AL LADO del .md: así las imágenes relativas resuelven igual que en el .md
    tmp_html = md.with_name(f".{md.stem}.render.html")
    tmp_html.write_text(f"<!doctype html><html lang='es'><head><meta charset='utf-8'><title>{H.escape(titulo)}</title>"
                        f"<style>{CSS}</style></head><body>{cuerpo}</body></html>", encoding="utf-8")
    edge = next((p for p in EDGE if Path(p).exists()), None)
    if not edge:
        sys.exit("⛔ no encontré Microsoft Edge (lo usa para dibujar el PDF)")
    tmp_pdf = out.with_name(f".{out.stem}.render.pdf")   # se escribe aparte: el PDF viejo queda hasta que el nuevo está entero
    tmp_pdf.unlink(missing_ok=True)
    try:
        subprocess.run([edge, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={tmp_pdf}",
                        "--user-data-dir=" + tempfile.mkdtemp(prefix="edge_pdf_"), tmp_html.as_uri()],
                       capture_output=True, timeout=180, **kwargs_sin_ventana())
        t0 = time.time()   # Edge vuelve (rc 0) antes de terminar de escribir (IMPREVISTO 21-10 de prompts_md_a_pdf)
        ultimo = -1
        while time.time() - t0 < 90:
            tam = tmp_pdf.stat().st_size if tmp_pdf.exists() else 0
            if tam > 0 and tam == ultimo:
                break
            ultimo = tam
            time.sleep(1)
    finally:
        tmp_html.unlink(missing_ok=True)
    if not (tmp_pdf.exists() and tmp_pdf.stat().st_size > 0):
        sys.exit(f"⛔ Edge no escribió el PDF de {md.name}")
    if pie:
        paginas = pie_de_pagina(tmp_pdf, titulo)
    else:
        import fitz
        with fitz.open(tmp_pdf) as d:
            paginas = d.page_count
    tmp_pdf.replace(out)
    return out, paginas


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("md")
    ap.add_argument("--out")
    a = ap.parse_args()
    pdf, n = renderizar(a.md, a.out)
    print(f"{pdf} · {n} páginas")
