# -*- coding: utf-8 -*-
"""PDF de INFORME por secciones — el hermano GENÉRICO de pdf_reno / pdf_auditoria / pdf_analisis.

Presenta cualquier análisis largo como deck legible: portada con KPIs e índice, secciones
numeradas (párrafos, tablas, bullets, callouts) y FICHAS (cards) con renglones etiquetados
(p. ej. las 5 dimensiones de un winner). El contenido vive ENTERO en el config JSON — acá
solo hay tipografía y layout, para que el próximo informe sea escribir un JSON y nada más.

    python pdf_informe.py analisis/_pdf-winners-dimensiones.json

Config:
    { "titulo", "subtitulo", "meta"?, "out",
      "kpis"?:   [{"n","label"}],
      "aviso"?:  "texto en caja",
      "indice"?: ["1 · …", …],
      "secciones": [ {"tipo": …} … ] }

Tipos de sección:
    parrafos  {titulo?, items:[str]}
    tabla     {titulo?, header:[…], filas:[[…]], anchos:[mm…], nota?, negrita_col?}
    cards     {titulo?, items:[{titulo, meta?, lineas:[[LABEL, texto]]}]}
    bullets   {titulo?, numerado?, items:[str]}
    callout   {titulo, texto}
    salto     {}

Reglas de la casa: los símbolos que Poppins no tiene (★ ✓ ⚠ → …) se SUSTITUYEN solos y se
reportan al final — en una tabla va la PALABRA, no el símbolo [[pdf-glifo-que-falta]]. El
texto admite <b>…</b>; no usar «&» crudo (reportlab lo parsea como entidad).
"""
import json, sys
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                KeepTogether, PageBreak)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
sys.stdout.reconfigure(encoding="utf-8")

FONTS = Path(r"C:\Users\user\Downloads\EdicionClaude\fonts\Poppins")
pdfmetrics.registerFont(TTFont("Pop",   str(FONTS / "Poppins-Regular.ttf")))
pdfmetrics.registerFont(TTFont("PopB",  str(FONTS / "Poppins-Bold.ttf")))
pdfmetrics.registerFont(TTFont("PopSB", str(FONTS / "Poppins-SemiBold.ttf")))

# --- guard de glifos (mismo que pdf_reno.py): lo que Poppins no tiene se sustituye y se avisa
_CMAP = set(pdfmetrics.getFont("Pop").face.charToGlyph)
_SUST = {"★": "•", "☆": "•", "●": "•", "◆": "•", "■": "•", "▪": "•", "▸": "›",
         "→": "->", "⇒": "=>", "✓": "OK", "✔": "OK", "✗": "×", "✘": "×", "⚠": "(!)",
         "♂": "H", "♀": "M"}
_FALTAN = set()


def g(t):
    if not isinstance(t, str) or t.isascii():
        return t
    out = []
    for ch in t:
        if ch.isascii() or ord(ch) in _CMAP:
            out.append(ch)
        else:
            out.append(_SUST.get(ch, "?")); _FALTAN.add(ch)
    return "".join(out)


INK  = colors.HexColor("#1a1a1a"); MUT = colors.HexColor("#666666")
ACC  = colors.HexColor("#0F6E56"); BG  = colors.HexColor("#F4F1EA")
LINE = colors.HexColor("#DDD8CC")
W = 176 * mm                                   # ancho útil A4 con márgenes de 17

st_t    = ParagraphStyle("t",    fontName="PopB",  fontSize=21, leading=25, textColor=INK)
st_s    = ParagraphStyle("s",    fontName="Pop",   fontSize=10, leading=14.5, textColor=MUT)
st_h    = ParagraphStyle("h",    fontName="PopB",  fontSize=13.5, leading=17, textColor=INK,
                         spaceBefore=4, spaceAfter=2)
st_h2   = ParagraphStyle("h2",   fontName="PopSB", fontSize=10.5, leading=14, textColor=ACC,
                         spaceBefore=6, spaceAfter=2)
st_card = ParagraphStyle("card", fontName="PopB",  fontSize=10.5, leading=13.5, textColor=INK)
st_b    = ParagraphStyle("b",    fontName="Pop",   fontSize=8.8, leading=12.6, textColor=INK)
st_bs   = ParagraphStyle("bs",   fontName="Pop",   fontSize=8.3, leading=11.8, textColor=INK)
st_tc   = ParagraphStyle("tc",   fontName="Pop",   fontSize=7.4, leading=10, textColor=INK)
st_tcb  = ParagraphStyle("tcb",  fontName="PopSB", fontSize=7.4, leading=10, textColor=INK)
st_tch  = ParagraphStyle("tch",  fontName="PopSB", fontSize=7.4, leading=10, textColor=colors.white)
st_note = ParagraphStyle("note", fontName="Pop",   fontSize=7.6, leading=10.6, textColor=MUT)
st_kn   = ParagraphStyle("kn",   fontName="PopB",  fontSize=17, leading=19, textColor=ACC)
st_kl   = ParagraphStyle("kl",   fontName="Pop",   fontSize=7.2, leading=9.6, textColor=MUT)

P  = lambda x, s=st_b:  Paragraph(g(x), s)
C  = lambda x, s=st_tc: Paragraph(g(x), s)
CH = lambda x: Paragraph(g(x), st_tch)


def rule():
    return Table([[""]], colWidths=[W], rowHeights=[0.6],
                 style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), LINE)]))


def tbl(data, widths, header=True):
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    est = [("ROWBACKGROUNDS", (0, 1 if header else 0), (-1, -1), [colors.white, BG]),
           ("GRID", (0, 0), (-1, -1), 0.4, LINE),
           ("VALIGN", (0, 0), (-1, -1), "TOP"),
           ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
           ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]
    if header:
        est.insert(0, ("BACKGROUND", (0, 0), (-1, 0), ACC))
    t.setStyle(TableStyle(est))
    return t


def caja(flow, fondo=BG, borde=ACC):
    """caja de insight: barra de acento a la izquierda + fondo crema."""
    t = Table([["", flow]], colWidths=[2 * mm, W - 2 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), borde), ("BACKGROUND", (1, 0), (1, -1), fondo),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (1, 0), (1, -1), 8), ("RIGHTPADDING", (1, 0), (1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    return t


def kpi_row(items):
    celdas, anchos = [], []
    w = (W - (len(items) - 1) * 3 * mm) / len(items)
    for k in items:
        box = Table([[Paragraph(g(k["n"]), st_kn)], [Paragraph(g(k["label"]), st_kl)]],
                    colWidths=[w - 6 * mm])
        box.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), BG),
                                 ("LEFTPADDING", (0, 0), (-1, -1), 7),
                                 ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                                 ("TOPPADDING", (0, 0), (0, 0), 6),
                                 ("BOTTOMPADDING", (0, -1), (-1, -1), 6)]))
        celdas.append(box); anchos.append(w)
        celdas.append(""); anchos.append(3 * mm)
    t = Table([celdas[:-1]], colWidths=anchos[:-1])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
    return t


def sec_titulo(txt):
    return [Spacer(1, 4), P(txt, st_h), rule(), Spacer(1, 6)]


def build(cfg):
    S = [P(cfg["titulo"], st_t), P(cfg["subtitulo"], st_s), Spacer(1, 6), rule(), Spacer(1, 8)]
    if cfg.get("meta"):
        S += [P(cfg["meta"], st_note), Spacer(1, 6)]
    if cfg.get("kpis"):
        S += [kpi_row(cfg["kpis"]), Spacer(1, 8)]
    if cfg.get("aviso"):
        S += [caja(P(cfg["aviso"], st_bs)), Spacer(1, 8)]
    if cfg.get("indice"):
        S += [P("Qué hay adentro", st_h2)]
        S += [P("&nbsp;&nbsp;%s" % x, st_b) for x in cfg["indice"]]

    for sec in cfg["secciones"]:
        tipo = sec["tipo"]
        if tipo == "salto":
            S.append(PageBreak()); continue
        if sec.get("titulo") and tipo != "callout":
            S += sec_titulo(sec["titulo"])
        if tipo == "parrafos":
            for x in sec["items"]:
                S += [P(x, st_b), Spacer(1, 3)]
        elif tipo == "tabla":
            data = [[CH(h) for h in sec["header"]]]
            for fila in sec["filas"]:
                data.append([C("<b>%s</b>" % c, st_tcb) if i == sec.get("negrita_col", 0)
                             else C(c) for i, c in enumerate(fila)])
            S += [tbl(data, [a * mm for a in sec["anchos"]]), Spacer(1, 4)]
            if sec.get("nota"):
                S += [P(sec["nota"], st_note), Spacer(1, 4)]
        elif tipo == "cards":
            for it in sec["items"]:
                card = [P(it["titulo"], st_card)]
                if it.get("meta"):
                    card += [P(it["meta"], st_note)]
                card += [Spacer(1, 2)]
                for lab, txt in it["lineas"]:
                    card.append(Paragraph(
                        '<font name="PopSB" color="#0F6E56">%s</font>&nbsp;&nbsp;%s'
                        % (g(lab), g(txt)), st_bs))
                card += [Spacer(1, 3), rule(), Spacer(1, 6)]
                S.append(KeepTogether(card))
        elif tipo == "bullets":
            for i, x in enumerate(sec["items"], 1):
                pre = "<b>%d.</b>&nbsp;" % i if sec.get("numerado") else "•&nbsp;"
                S += [P(pre + x, st_b), Spacer(1, 2.5)]
        elif tipo == "callout":
            cuerpo = [Paragraph('<font name="PopSB" color="#0F6E56">%s</font>' % g(sec["titulo"]),
                                st_bs), Spacer(1, 2), P(sec["texto"], st_bs)]
            S += [caja(cuerpo), Spacer(1, 6)]

    out = Path(cfg["out"])
    doc = SimpleDocTemplate(str(out), pagesize=A4,
                            leftMargin=17 * mm, rightMargin=17 * mm,
                            topMargin=15 * mm, bottomMargin=14 * mm,
                            title=cfg["titulo"], author="EdicionClaude")
    doc.build(S)
    print("OK ->", out)
    if _FALTAN:
        print("glifos sustituidos (Poppins no los tiene):", " ".join(sorted(_FALTAN)))


if __name__ == "__main__":
    cfg_path = Path(sys.argv[1])
    base = Path(r"C:\Users\user\Downloads\EdicionClaude")
    cfg = json.loads((cfg_path if cfg_path.is_absolute() else base / cfg_path).read_text(encoding="utf-8"))
    build(cfg)
