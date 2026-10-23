# -*- coding: utf-8 -*-
"""estado_pdf.py — el ESTADO de las renovadas en un PDF fijo de Downloads/, con links que se abren (21-10, Leandro:
«quiero que hagas un pdf del estado, y lo vas actualizando, así lo tengo presente y no se pierde entre el chat.
obviamente con los links»).

Uso:  python scripts/estado/estado_pdf.py H36 H45 H46 H49 --notas ../ESTADO-NOTAS.md --out ../ESTADO-FOUNDER
  · base = `reporte_estado.py <H…>` (tablas por renovada + documentos debajo).
  · `--notas` (md que completa el COORDINADOR): todo lo que esté antes de la 1.ª fila de tabla va ARRIBA del PDF
    (en curso, preguntas a Leandro); cada fila `| H36 ad1 | estado | video | qué falta |` PISA esa pieza (celda vacía =
    queda la del reporte). Filas de piezas que el reporte no tiene se agregan al final de su renovada.
  · sale `<out>.pdf` + `<out>.md` gemelo. Los links del PDF son file:/// absolutos (se abren desde el visor);
    los del .md son relativos al workspace (los mismos del chat).
Actualizar = editar las notas y volver a correr (0 tokens de lectura).
"""
import argparse
import html
import re
import subprocess
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]          # EdicionClaude/
FILA = re.compile(r"^\|\s*((?:H\d+ \S+)|(?:Cuerpo [^|]+?))\s*\|(.*)\|\s*$")


def reporte(hs):
    r = subprocess.run([sys.executable, str(RAIZ / "scripts/estado/reporte_estado.py"), *hs],
                       capture_output=True, text=True, encoding="utf-8", cwd=RAIZ)
    if r.returncode:
        sys.exit(r.stderr)
    return r.stdout


def leer_notas(p):
    arriba, filas = [], {}
    if not p:
        return "", filas
    en_tabla = False
    for l in Path(p).read_text(encoding="utf-8").splitlines():
        m = FILA.match(l)
        if m:
            en_tabla = True
            filas[m.group(1).strip()] = [c.strip() for c in m.group(2).split("|")]
        elif not en_tabla:
            arriba.append(l)
    return "\n".join(arriba).strip(), filas


def aplicar(md, filas):
    usadas, out = set(), []
    lineas = md.splitlines()
    # 4.ª celda en las notas = columna «rojos aceptados» EN la tabla (Leandro 22-10: «los rojos EN LA TABLA, no aparte»)
    extra = any(len(v) > 3 for v in filas.values())
    en_pieza = False
    for i, l in enumerate(lineas):
        m = FILA.match(l)
        if extra and l.startswith("| pieza |"):
            l, en_pieza = l + " rojos aceptados |", True
        elif extra and en_pieza and re.match(r"^\|(-+\|)+$", l):
            l = l + "---|"
        elif not l.startswith("|"):
            en_pieza = False
        if m and m.group(1).strip() in filas:
            k = m.group(1).strip()
            base = [c.strip() for c in m.group(2).split("|")]
            base += [""] * (len(filas[k]) - len(base))
            nueva = filas[k] + [""] * (len(base) - len(filas[k]))
            l = "| " + k + " | " + " | ".join(n or b for n, b in zip(nueva, base)) + " |"
            usadas.add(k)
        elif m and extra and en_pieza:
            l = l + " |"
        out.append(l)
        # al final de cada tabla, las filas de notas de esa H que el reporte no trae
        sig = lineas[i + 1] if i + 1 < len(lineas) else ""
        if m and not FILA.match(sig):
            h = m.group(1).split()[0]
            for k, v in filas.items():
                if k not in usadas and (k.startswith(h + " ") or (k.startswith("Cuerpo") and v and v[-1].startswith(h))):
                    out.append("| " + k + " | " + " | ".join(v) + " |")
                    usadas.add(k)
    return "\n".join(out)


def _uri(u):
    u = u.strip("<>")
    if re.match(r"^[a-z]+:", u):
        return u
    return (RAIZ / u).resolve().as_uri()


def _ruta(u):
    """Leandro 21-10: «que sean links completos desde C:» → el texto visible es la ruta entera de Windows."""
    u = u.strip("<>")
    return u if re.match(r"^[a-z]+:", u) else str((RAIZ / u).resolve())


def _inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\((&lt;.*?&gt;|[^)\s]+)\)",
               lambda m: (f"<a href='{_uri(html.unescape(m.group(2)))}'>"
                          f"{html.escape(_ruta(html.unescape(m.group(2))))}</a>"), t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    return t


def a_html(md):
    out, tabla, lista = [], [], False

    def cerrar_tabla():
        if not tabla:
            return
        filas = [r for r in tabla if not re.match(r"^\|[\s\-|:]+\|$", r)]
        h = "<table>"
        for j, r in enumerate(filas):
            celdas = [c.strip() for c in r.strip().strip("|").split("|")]
            tag = "th" if j == 0 else "td"
            cls = ""
            if j and len(celdas) > 1:
                cls = {"✅": "ok", "⏳": "curso", "⏸": "frena", "❓": "duda", "🔴": "rojo"}.get(celdas[1][:1], "")
            h += f"<tr class='{cls}'>" + "".join(f"<{tag}>{_inline(c)}</{tag}>" for c in celdas) + "</tr>"
        out.append(h + "</table>")
        tabla.clear()

    for l in md.splitlines():
        if l.startswith("|"):
            tabla.append(l)
            continue
        cerrar_tabla()
        if re.match(r"^\s*[-*] ", l) or re.match(r"^\s*\d+\. ", l):
            if not lista:
                out.append("<ul>")
                lista = True
            out.append("<li>" + _inline(re.sub(r"^\s*([-*]|\d+\.) ", "", l)) + "</li>")
            continue
        if lista:
            out.append("</ul>")
            lista = False
        m = re.match(r"^(#{1,4}) (.*)", l)
        if m:
            n = len(m.group(1))
            out.append(f"<h{n}>{_inline(m.group(2))}</h{n}>")
        elif l.startswith(">"):
            out.append("<blockquote>" + _inline(l.lstrip("> ")) + "</blockquote>")
        elif l.strip():
            out.append("<p>" + _inline(l) + "</p>")
    cerrar_tabla()
    if lista:
        out.append("</ul>")
    return "\n".join(out)


CSS = ("body{font-family:Segoe UI,Arial;font-size:11.5px;margin:22px;color:#111}"
       "h1{font-size:20px;margin:0 0 4px}h2{font-size:15px;border-top:2px solid #222;padding-top:8px;margin-top:16px}"
       "h3{font-size:14px;margin:16px 0 4px;color:#000;border-top:2px solid #222;padding-top:8px}"
       "table{border-collapse:collapse;width:100%;margin:4px 0 6px}td,th{border:1px solid #bbb;padding:3px 5px;"
       "vertical-align:top}th{background:#222;color:#fff;text-align:left}"
       "td:first-child{white-space:nowrap;font-weight:600}td:nth-child(3){word-break:break-all;font-size:10px}td:nth-child(2){text-align:center}"
       "tr.ok td{background:#e9f8ec}tr.curso td{background:#fff6dd}tr.duda td{background:#fdecec}"
       "a{color:#0a66d8;text-decoration:none;font-weight:600}a:hover{text-decoration:underline}"
       "blockquote{border-left:4px solid #0a66d8;margin:6px 0;padding:4px 10px;background:#f1f6fd}"
       "code{font-family:Consolas,monospace;font-size:10.5px;background:#f2f2f2;padding:0 2px}"
       ".pie{color:#666;font-size:10px;margin-top:2px}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("hs", nargs="+")
    ap.add_argument("--notas")
    ap.add_argument("--out", required=True, help="ruta sin extensión (p. ej. ../ESTADO-FOUNDER)")
    ap.add_argument("--titulo", default=None)
    a = ap.parse_args()

    arriba, filas = leer_notas(a.notas)
    cuerpo = aplicar(reporte(a.hs), filas)
    hora = datetime.now().strftime("%d-%m %H:%M")
    titulo = a.titulo or ("ESTADO · " + " · ".join(a.hs))
    md = (f"# {titulo}\n\nActualizado {hora} · ✅ entregada · ⏳ en edición · ❓ entregada con algo a decidir · "
          f"⏸ no arrancada (dice por qué)\n\n" + (arriba + "\n\n" if arriba else "") + "## Renovadas\n\n" + cuerpo)

    out = (RAIZ / a.out).resolve() if not Path(a.out).is_absolute() else Path(a.out)
    out.with_suffix(".md").write_text(md, encoding="utf-8")
    h = out.with_suffix(".html")
    h.write_text(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{a_html(md)}</body></html>",
                 encoding="utf-8")
    pdf = out.with_suffix(".pdf")
    edge = next(p for p in [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"] if Path(p).exists())
    if pdf.exists():
        pdf.unlink()
    subprocess.run([edge, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}",
                    "--user-data-dir=" + tempfile.mkdtemp(prefix="edge_pdf_"), h.as_uri()],
                   capture_output=True, timeout=120)
    t0 = time.time()   # Edge vuelve antes de escribir el PDF (IMPREVISTOS 21-10)
    while time.time() - t0 < 90 and not (pdf.exists() and pdf.stat().st_size > 0):
        time.sleep(1)
    time.sleep(1)
    h.unlink()
    print(pdf if pdf.exists() else "NO SE CREÓ EL PDF")


if __name__ == "__main__":
    main()
