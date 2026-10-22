# -*- coding: utf-8 -*-
"""PDF de ANÁLISIS DE COMPETENCIA — hermano de pdf_reno.py y pdf_auditoria.py.

Presenta N anuncios ajenos desglosados: tablero comparativo, tabla de hooks, una card por
anuncio (ficha + 4 miniaturas + estructura + b-roll + comunicación) y el cierre con patrones
y qué robar.

    python pdf_analisis.py analisis/_pdf-competencia-<fecha>.json

Las miniaturas salen de la carpeta que indique `img_dir` (4 por anuncio: <ID>_1..4.jpg).
"""
import json, sys
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                KeepTogether, PageBreak, Image)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
sys.stdout.reconfigure(encoding="utf-8")

FONTS = Path(r"C:\Users\user\Downloads\EdicionClaude\fonts\Poppins")
pdfmetrics.registerFont(TTFont("Pop",   str(FONTS / "Poppins-Regular.ttf")))
pdfmetrics.registerFont(TTFont("PopB",  str(FONTS / "Poppins-Bold.ttf")))
pdfmetrics.registerFont(TTFont("PopSB", str(FONTS / "Poppins-SemiBold.ttf")))

INK  = colors.HexColor("#1a1a1a"); MUT = colors.HexColor("#666666")
ACC  = colors.HexColor("#0F6E56"); BG  = colors.HexColor("#F4F1EA")
LINE = colors.HexColor("#DDD8CC")

st_t   = ParagraphStyle("t",   fontName="PopB",  fontSize=22, leading=26, textColor=INK)
st_s   = ParagraphStyle("s",   fontName="Pop",   fontSize=10, leading=14.5, textColor=MUT)
st_h   = ParagraphStyle("h",   fontName="PopB",  fontSize=12.5, leading=16, textColor=INK,
                        spaceBefore=3, spaceAfter=2)
st_h2  = ParagraphStyle("h2",  fontName="PopSB", fontSize=10.5, leading=14, textColor=ACC,
                        spaceBefore=6, spaceAfter=2)
st_b   = ParagraphStyle("b",   fontName="Pop",   fontSize=8.7, leading=12.4, textColor=INK)
st_bs  = ParagraphStyle("bs",  fontName="Pop",   fontSize=8.1, leading=11.4, textColor=INK)
st_tc  = ParagraphStyle("tc",  fontName="Pop",   fontSize=7.3, leading=9.8, textColor=INK)
st_tcb = ParagraphStyle("tcb", fontName="PopSB", fontSize=7.3, leading=9.8, textColor=INK)
st_tch = ParagraphStyle("tch", fontName="PopSB", fontSize=7.3, leading=9.8, textColor=colors.white)
st_note= ParagraphStyle("note",fontName="Pop",   fontSize=7.4, leading=10.2, textColor=MUT)

P  = lambda x, s=st_b:  Paragraph(x, s)
C  = lambda x, s=st_tc: Paragraph(x, s)
CH = lambda x: Paragraph(x, st_tch)


def tbl(data, widths):
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), ACC),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, BG]),
        ("GRID", (0, 0), (-1, -1), 0.4, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def rule():
    return Table([[""]], colWidths=[176 * mm], rowHeights=[0.6],
                 style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), LINE)]))


def tiras(img_dir, vid, n=4, w=34 * mm):   # 34mm deja entrar DOS cards por página
    """fila de miniaturas del anuncio; alto proporcional 16:9 vertical (9:16)."""
    fotos = []
    for i in range(1, n + 1):
        p = Path(img_dir) / f"{vid}_{i}.jpg"
        if p.exists():
            fotos.append(Image(str(p), width=w, height=w * 16 / 9))
    if not fotos:
        return Spacer(1, 1)
    t = Table([fotos], colWidths=[w + 2 * mm] * len(fotos))
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
    return t


def build(cfg):
    out = Path(cfg["out"])
    img_dir = cfg["img_dir"]
    S = [P(cfg["titulo"], st_t), P(cfg["subtitulo"], st_s), Spacer(1, 6), rule(), Spacer(1, 8)]

    # ---- tablero
    S += [P("Los %d anuncios" % len(cfg["ads"]), st_h2)]
    data = [[CH("#"), CH("Marca"), CH("Dur."), CH("c/min"), CH("Formato"), CH("Quién habla")]]
    for a in cfg["ads"]:
        data.append([C("<b>%s</b>" % a["id"], st_tcb), C(a["marca"]), C(a["dur"]),
                     C("<b>%s</b>" % a["cmin"], st_tcb), C(a["formato"]), C(a["voz"])])
    S += [tbl(data, [10 * mm, 22 * mm, 14 * mm, 14 * mm, 74 * mm, 40 * mm]), Spacer(1, 8)]

    # ---- hooks
    S += [P(cfg["hooks_titulo"], st_h2)]
    data = [[CH("#"), CH("Hook textual (0-3 s)"), CH("Familia")]]
    for a in cfg["ads"]:
        data.append([C("<b>%s</b>" % a["id"], st_tcb), C("“%s”" % a["hook"]), C("<b>%s</b>" % a["familia"], st_tcb)])
    S += [tbl(data, [10 * mm, 118 * mm, 46 * mm]), Spacer(1, 6)]
    S += [P(cfg["hooks_nota"], st_b), PageBreak()]

    # ---- una card por anuncio
    for a in cfg["ads"]:
        card = [P("%s · %s — %s" % (a["id"], a["marca"], a["titulo"]), st_h),
                P("<b>Formato:</b> %s &nbsp;·&nbsp; <b>Duración:</b> %s &nbsp;·&nbsp; "
                  "<b>Cortes:</b> %s (%s/min) &nbsp;·&nbsp; <b>Voz:</b> %s"
                  % (a["formato"], a["dur"], a["cortes"], a["cmin"], a["voz"]), st_note),
                Spacer(1, 3), tiras(img_dir, a["id"]), Spacer(1, 3)]
        for lab, txt in a["bloques"]:
            card.append(Paragraph('<font name="PopSB" color="#0F6E56">%s</font> %s' % (lab, txt), st_bs))
        card.append(Spacer(1, 9))
        S.append(KeepTogether(card))

    # ---- cierre
    S += [PageBreak(), P(cfg["cierre_titulo"], st_h), Spacer(1, 4)]
    for tit, txt in cfg["cierre"]:
        S += [P(tit, st_h2), P(txt, st_b)]

    doc = SimpleDocTemplate(str(out), pagesize=A4,
                            leftMargin=17 * mm, rightMargin=17 * mm,
                            topMargin=15 * mm, bottomMargin=14 * mm,
                            title=cfg["titulo"], author="EdicionClaude")
    doc.build(S)
    print("OK ->", out)


if __name__ == "__main__":
    cfg_path = Path(sys.argv[1])
    base = Path(r"C:\Users\user\Downloads\EdicionClaude")
    cfg = json.loads((cfg_path if cfg_path.is_absolute() else base / cfg_path).read_text(encoding="utf-8"))
    build(cfg)
