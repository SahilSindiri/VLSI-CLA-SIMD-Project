"""Minimal report builder: black left-aligned text, bold numbered headings, labelled figures/tables."""
import os
from PIL import Image
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (Image as RLImage, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer,
                                Table, TableStyle)

BLACK = colors.black
BODY = ParagraphStyle("body", fontName="Times-Roman", fontSize=10.5, leading=14, alignment=TA_LEFT,
                      textColor=BLACK, spaceAfter=5)
BUL = ParagraphStyle("bul", parent=BODY, leftIndent=14, bulletIndent=4, spaceAfter=2)
H = [ParagraphStyle(f"h{i}", fontName="Times-Bold", fontSize=s, leading=s + 4, alignment=TA_LEFT,
                    textColor=BLACK, spaceBefore=b, spaceAfter=4)
     for i, (s, b) in enumerate(((17, 14), (13.5, 10), (11.5, 8)))]
CAP = ParagraphStyle("cap", parent=BODY, fontName="Times-Bold", fontSize=9.5, leading=12, spaceAfter=9)
MONO = ParagraphStyle("mono", parent=BODY, fontName="Courier", fontSize=8.5, leading=10.5)
TITLE = ParagraphStyle("title", parent=H[0], fontSize=22, leading=28, spaceBefore=60)

TMP = None


def trim_white(path, out_dir):
    im = Image.open(path).convert("RGB")
    g = im.convert("L")
    w, h = g.size
    px = g.load()
    top = 80 if h > 200 else 0
    last = top
    for y in range(h - 1, top, -1):
        row_dark = any(px[x, y] < 120 for x in range(0, w, 3))
        if row_dark:
            last = y
            break
    if last < h - 40 and _is_white_bg(im):
        im = im.crop((0, 0, w, min(h, last + 25)))
        out = os.path.join(out_dir, "trim_" + os.path.basename(path))
        im.save(out)
        return out
    return path


def _is_white_bg(im):
    w, h = im.size
    return im.getpixel((w // 2, h - 5)) == (255, 255, 255)


class Doc:
    def __init__(self, path, title):
        self.path = path
        self.story = []
        self.n = [0, 0, 0]
        self.fig = 0
        self.tab = 0
        self.title = title
        self.tmp = os.path.join(os.path.dirname(path), ".img")
        os.makedirs(self.tmp, exist_ok=True)

    def head(self, level, text):
        self.n[level] += 1
        for j in range(level + 1, 3):
            self.n[j] = 0
        num = ".".join(str(x) for x in self.n[:level + 1])
        self.story.append(Paragraph(f"{num}{'.' if level == 0 else ''} {text}", H[level]))
        return num

    def h1(self, t):
        return self.head(0, t)

    def h2(self, t):
        return self.head(1, t)

    def h3(self, t):
        return self.head(2, t)

    def raw_heading(self, t, level=0):
        self.story.append(Paragraph(t, H[level]))

    def p(self, text):
        self.story.append(Paragraph(text, BODY))

    def bullets(self, items):
        for it in items:
            self.story.append(Paragraph(it, BUL, bulletText="•"))
        self.story.append(Spacer(1, 3))

    def numbered(self, items):
        for i, it in enumerate(items, 1):
            self.story.append(Paragraph(it, BUL, bulletText=f"{i}."))
        self.story.append(Spacer(1, 3))

    def mono(self, text):
        esc = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        self.story.append(Paragraph(esc.replace("\n", "<br/>").replace(" ", "&nbsp;"), MONO))

    def figure(self, path, caption, width_mm=170, max_h_mm=225):
        if not os.path.exists(path):
            self.p(f"<i>[missing figure: {os.path.basename(path)}]</i>")
            return
        path = trim_white(path, self.tmp)
        w, h = Image.open(path).size
        W = width_mm * mm
        Hh = W * h / w
        if Hh > max_h_mm * mm:
            Hh = max_h_mm * mm
            W = Hh * w / h
        self.fig += 1
        img = RLImage(path, width=W, height=Hh)
        img.hAlign = "LEFT"
        self.story.append(KeepTogether([img, Spacer(1, 3),
                                        Paragraph(f"Figure {self.fig}: {caption}", CAP)]))
        return self.fig

    def table(self, rows, caption, col_widths=None):
        self.tab += 1
        data = [[Paragraph(str(c), ParagraphStyle("tc", parent=BODY, fontSize=9, leading=11,
                                                  fontName="Times-Bold" if i == 0 else "Times-Roman"))
                 for c in r] for i, r in enumerate(rows)]
        t = Table(data, colWidths=col_widths, hAlign="LEFT", repeatRows=1)
        t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, BLACK), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                               ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e6e6e6"))]))
        self.story.append(KeepTogether([Paragraph(f"Table {self.tab}: {caption}", CAP), t, Spacer(1, 8)]))

    def page(self):
        self.story.append(PageBreak())

    def build(self):
        def footer(c, d):
            c.saveState()
            c.setFont("Times-Roman", 9)
            c.setFillColor(BLACK)
            c.drawString(18 * mm, 10 * mm, self.title)
            c.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Page {d.page}")
            c.restoreState()

        doc = SimpleDocTemplate(self.path, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                                topMargin=16 * mm, bottomMargin=18 * mm, title=self.title,
                                author="Sahil Sindiri (2025102065)")
        doc.build(self.story, onFirstPage=footer, onLaterPages=footer)
