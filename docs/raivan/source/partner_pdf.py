"""Render a RAIVAN Markdown document to a PDF in the company-brief house style.

Usage: python partner_pdf.py <in.md> <out.pdf>   (needs reportlab)

Supported Markdown (deliberately small):
  front matter between '---' lines: title, kicker, tag (footer label), watermark, compact (yes)
  ## heading (gold rule) · ### sub-heading · paragraphs · '- ' bullets (indent 2 spaces for a sub-bullet) · '1. ' numbered
  | tables | (first row = header) · '> ' callout band · <!-- pagebreak -->
  inline **bold** and *italic*
"""
import re
import sys

from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

F = "/System/Library/Fonts/Supplemental/"
for name, file in [("Geo", "Georgia"), ("Geo-B", "Georgia Bold"), ("Geo-I", "Georgia Italic"),
                   ("Geo-BI", "Georgia Bold Italic")]:
    pdfmetrics.registerFont(TTFont(name, F + file + ".ttf"))
pdfmetrics.registerFontFamily("Geo", normal="Geo", bold="Geo-B", italic="Geo-I", boldItalic="Geo-BI")

NAVY, NAVY2 = HexColor("#0E1A2E"), HexColor("#16263F")
GOLD, GOLD_L = HexColor("#B8923A"), HexColor("#F4EEDF")
INK, MUTED, LINE = HexColor("#1F2430"), HexColor("#5A6070"), HexColor("#D8D2C2")
W, H = A4
M = 18 * mm
HEADER_H, HEADER_S, FOOTER_H = 34 * mm, 16 * mm, 16 * mm
CONTACT = "For a confidential discussion:  90012 91215   ·   contact@raivanglobal.com"

body = ParagraphStyle("body", fontName="Geo", fontSize=9.6, leading=14, textColor=INK, spaceAfter=5)
kicker = ParagraphStyle("kicker", fontName="Geo-B", fontSize=9, leading=12, textColor=GOLD, spaceAfter=2)
title = ParagraphStyle("title", fontName="Geo-B", fontSize=18, leading=22, textColor=NAVY, spaceAfter=6)
h2 = ParagraphStyle("h2", fontName="Geo-B", fontSize=13, leading=16, textColor=NAVY, spaceBefore=10, spaceAfter=2,
                    keepWithNext=1)
h3 = ParagraphStyle("h3", fontName="Geo-B", fontSize=10, leading=13, textColor=GOLD, spaceBefore=6, spaceAfter=3,
                    keepWithNext=1)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=11, bulletIndent=0, spaceAfter=3,
                        bulletFontSize=6, bulletColor=GOLD)
sub = ParagraphStyle("sub", parent=bullet, leftIndent=24, bulletIndent=13)
number = ParagraphStyle("number", parent=body, leftIndent=14, bulletIndent=0, spaceAfter=3,
                        bulletFontName="Geo-B", bulletColor=NAVY)
cell = ParagraphStyle("cell", parent=body, fontSize=8.6, leading=11.8, spaceAfter=0)
cellh = ParagraphStyle("cellh", parent=cell, fontName="Geo-B", textColor=NAVY)
leadin = ParagraphStyle("leadin", parent=body, keepWithNext=1)
band_s = ParagraphStyle("band", parent=body, textColor=white, fontSize=10, leading=14.5, spaceAfter=0)


def inline(text):
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", text)
    return text.replace("&lt;br/&gt;", "<br/>")


def rule():
    t = Table([[""]], colWidths=[28 * mm], rowHeights=[2])
    t.setStyle(TableStyle([("LINEBELOW", (0, 0), (-1, -1), 1.4, GOLD), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    t.hAlign = "LEFT"
    t.keepWithNext = 1
    return t


def table(rows):
    rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    rows = [r for r in rows if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
    ncol = max(len(r) for r in rows)
    rows = [r + [""] * (ncol - len(r)) for r in rows]
    lens = [max(min(len(r[i]), 60) for r in rows) + 6 for i in range(ncol)]
    total = W - 2 * M
    widths = [total * n / sum(lens) for n in lens]
    data = [[Paragraph(inline(c), cellh if i == 0 else cell) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), GOLD_L), ("LINEBELOW", (0, 0), (-1, 0), 0.8, GOLD),
        ("LINEBELOW", (0, 1), (-1, -1), 0.4, LINE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4)]))
    return [t, Spacer(1, 6)]


def band(text):
    t = Table([[Paragraph(inline(text), band_s)]], colWidths=[W - 2 * M])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), NAVY2), ("LINEBEFORE", (0, 0), (0, -1), 3, GOLD),
                           ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                           ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10)]))
    return [Spacer(1, 3), t, Spacer(1, 7)]


def compact():
    """Tighter type for one-page sheets (front matter 'compact: yes')."""
    for st in (body, bullet, number):
        st.fontSize, st.leading, st.spaceAfter = 9, 12.4, 2.5
    cell.fontSize, cell.leading = 8.2, 10.8
    h2.spaceBefore = 6


def parse(md):
    meta, lines = {}, md.splitlines()
    if lines and lines[0].strip() == "---":
        end = lines.index("---", 1)
        for ln in lines[1:end]:
            k, _, v = ln.partition(":")
            meta[k.strip()] = v.strip()
        lines = lines[end + 1:]
    if meta.get("compact") == "yes":
        compact()
    story, para, i = [], [], 0

    def flush():
        if para:
            text = " ".join(para)
            style = leadin if text.endswith((":", ":**")) else body
            story.append(Paragraph(inline(text), style))
            para.clear()

    if meta.get("kicker"):
        story.append(Paragraph(inline(meta["kicker"]).upper(), kicker))
    if meta.get("title"):
        story.append(Paragraph(inline(meta["title"]), title))
    while i < len(lines):
        ln = lines[i].rstrip()
        s = ln.strip()
        if not s:
            flush()
        elif s == "<!-- pagebreak -->":
            flush(); story.append(PageBreak())
        elif s.startswith("## "):
            flush(); story += [Paragraph(inline(s[3:]), h2), rule()]
        elif s.startswith("### "):
            flush(); story.append(Paragraph(inline(s[4:]), h3))
        elif s.startswith("|"):
            flush()
            block = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i]); i += 1
            story += table(block)
            continue
        elif s.startswith("> "):
            flush()
            block = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                block.append(lines[i].strip()[1:].strip()); i += 1
            story += band(" ".join(block))
            continue
        elif s.startswith("- ") and ln.startswith("  "):
            flush(); story.append(Paragraph(inline(s[2:]), sub, bulletText="–"))
        elif s.startswith("- "):
            flush(); story.append(Paragraph(inline(s[2:]), bullet, bulletText="▪"))
        elif re.match(r"\d+\. ", s):
            flush()
            n, _, rest = s.partition(". ")
            story.append(Paragraph(inline(rest), number, bulletText=f"{n}."))
        else:
            para.append(s)
        i += 1
    flush()
    return meta, story


def build(src, out):
    with open(src, encoding="utf-8") as fh:
        meta, story = parse(fh.read())
    tag, mark = meta.get("tag", "Confidential"), meta.get("watermark")

    def footer(c, doc):
        c.setFillColor(NAVY); c.rect(0, 0, W, FOOTER_H, stroke=0, fill=1)
        c.setStrokeColor(GOLD); c.line(0, FOOTER_H, W, FOOTER_H)
        c.setFillColor(white); c.setFont("Geo", 8.6); c.drawString(M, 6.4 * mm, CONTACT)
        c.setFillColor(GOLD); c.setFont("Geo-I", 8)
        c.drawRightString(W - M, 6.4 * mm, f"{tag}  ·  {doc.page}")
        if mark:
            c.saveState(); c.setFillColor(HexColor("#B8923A"), alpha=0.10); c.setFont("Geo-B", 54)
            c.translate(W / 2, H / 2); c.rotate(35); c.drawCentredString(0, 0, mark); c.restoreState()

    def header(c, doc, tall):
        c.saveState()
        hh = HEADER_H if tall else HEADER_S
        c.setFillColor(NAVY); c.rect(0, H - hh, W, hh, stroke=0, fill=1)
        c.setStrokeColor(GOLD); c.setLineWidth(1.2); c.line(0, H - hh, W, H - hh)
        if tall:
            c.setFillColor(white); c.setFont("Geo-B", 22); c.drawCentredString(W / 2, H - 17 * mm, "RAIVAN  ASSURANCE")
            c.setFillColor(GOLD); c.setFont("Geo-I", 10)
            c.drawCentredString(W / 2, H - 24 * mm, "A Legacy of Service, a Continuing Commitment.")
        else:
            c.setFillColor(white); c.setFont("Geo-B", 13); c.drawString(M, H - 10 * mm, "RAIVAN  ASSURANCE")
            c.setFillColor(GOLD); c.setFont("Geo-I", 8.6)
            c.drawRightString(W - M, H - 10 * mm, "A Legacy of Service, a Continuing Commitment.")
        footer(c, doc)
        c.restoreState()

    doc = BaseDocTemplate(out, pagesize=A4, title=meta.get("title", "RAIVAN Assurance"),
                          author="RAIVAN Assurance", leftMargin=M, rightMargin=M)
    fh = lambda hh: H - hh - FOOTER_H - 16 * mm
    f1 = Frame(M, FOOTER_H + 8 * mm, W - 2 * M, fh(HEADER_H), id="f1", leftPadding=0, rightPadding=0,
               topPadding=0, bottomPadding=0)
    f2 = Frame(M, FOOTER_H + 8 * mm, W - 2 * M, fh(HEADER_S), id="f2", leftPadding=0, rightPadding=0,
               topPadding=0, bottomPadding=0)
    doc.addPageTemplates([
        PageTemplate(id="first", frames=[f1], onPage=lambda c, d: header(c, d, True), autoNextPageTemplate="later"),
        PageTemplate(id="later", frames=[f2], onPage=lambda c, d: header(c, d, False))])
    doc.build(story)
    print("wrote", out)


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
