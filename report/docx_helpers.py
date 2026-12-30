"""Small helpers around python-docx used by make_report.py."""
import re
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

HERE = Path(__file__).parent
BLUE = RGBColor(0x1F, 0x3A, 0x5F)
doc = Document()
s = doc.sections[0]
s.page_width, s.page_height = Cm(21), Cm(29.7)
s.left_margin = s.right_margin = Cm(2.2)
s.top_margin = s.bottom_margin = Cm(2)
S = doc.styles


def font(st, size, bold=None, color=None, name="Calibri"):
    st.font.name, st.font.size, st.font.bold = name, Pt(size), bold
    f = st.element.get_or_add_rPr().get_or_add_rFonts()
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        f.set(qn(a), name)
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        f.attrib.pop(qn(a), None)
    if color is not None:
        st.font.color.rgb = color


font(S["Normal"], 11)
S["Normal"].paragraph_format.space_after = Pt(6)
S["Normal"].paragraph_format.line_spacing = 1.08
for n, z, before, after in (("Title", 26, 0, 6), ("Heading 1", 15, 16, 5), ("Heading 2", 12, 9, 3)):
    font(S[n], z, True, BLUE)
    pf = S[n].paragraph_format
    pf.space_before, pf.space_after, pf.keep_with_next = Pt(before), Pt(after), True
border = S["Title"].element.pPr.find(qn("w:pBdr"))
if border is not None:
    S["Title"].element.pPr.remove(border)
font(S["Caption"], 9, False, RGBColor(0x44, 0x44, 0x44))
S["Caption"].font.italic = True
S["Caption"].paragraph_format.space_after = Pt(9)
for n in ("List Bullet", "List Number"):
    font(S[n], 11)
    S[n].paragraph_format.space_after = Pt(3)
code_style = S.add_style("Code", 1)
code_style.base_style = S["Normal"]
font(code_style, 9, name="Consolas")
code_style.paragraph_format.space_after = Pt(0)
code_style.paragraph_format.line_spacing = 1.0


def rich(p, text, size=None):
    """**bold** and [[to be added by the group]]"""
    for part in re.split(r"(\*\*.+?\*\*|\[\[.+?\]\])", text):
        if not part:
            continue
        r = p.add_run(part[2:-2] if part[:2] in ("**", "[[") else part)
        r.bold = True if part.startswith("**") else None
        if part.startswith("[["):
            r.font.highlight_color = WD_COLOR_INDEX.YELLOW
        if size:
            r.font.size = Pt(size)
    return p


def P(t, style=None):
    return rich(doc.add_paragraph(style=style), t)


def H(t, level=1):
    return doc.add_heading(t, level)


def bullets(*ts):
    for t in ts:
        P(t, "List Bullet")


def field(p, instr, shown=""):
    for kind, val in (("begin", None), (None, instr), ("separate", None), ("t", shown), ("end", None)):
        r = p.add_run()
        if kind == "t":
            r.text = val
            continue
        e = OxmlElement("w:instrText" if kind is None else "w:fldChar")
        if kind is None:
            e.set(qn("xml:space"), "preserve")
            e.text = val
        else:
            e.set(qn("w:fldCharType"), kind)
        r._r.append(e)


num = {"Figure": 0, "Table": 0}


def caption(kind, text, keep=False):
    num[kind] += 1
    p = doc.add_paragraph(style="Caption")
    p.add_run(kind + " ")
    field(p, f"SEQ {kind} \\* ARABIC", str(num[kind]))
    p.add_run(". ")
    rich(p, text)
    p.paragraph_format.keep_with_next = keep
    if kind == "Table":
        p.paragraph_format.space_after, p.paragraph_format.space_before = Pt(3), Pt(6)


def fig(name, text, width):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next, p.paragraph_format.space_after = True, Pt(3)
    p.add_run().add_picture(str(HERE / "figures" / f"{name}.png"), width=Cm(width))
    p._p.find(".//" + qn("wp:docPr")).set("descr", text)
    caption("Figure", text)


def table(head, rows, widths, text=None, size=9):
    if text:
        caption("Table", text, True)
    t = doc.add_table(rows=1 + len(rows), cols=len(head))
    t.style, t.alignment, t.autofit = "Table Grid", WD_TABLE_ALIGNMENT.CENTER, False
    for i, row in enumerate([head] + rows):
        tr = t.rows[i]._tr.get_or_add_trPr()
        tr.append(OxmlElement("w:cantSplit"))
        if i == 0:
            tr.append(OxmlElement("w:tblHeader"))
        for j, v in enumerate(row):
            c = t.cell(i, j)
            c.width = Cm(widths[j])
            p = c.paragraphs[0]
            pf = p.paragraph_format
            pf.space_after = pf.space_before = Pt(1)
            pf.line_spacing = 1.0
            rich(p, str(v), size)
            if i == 0:
                for r in p.runs:
                    r.bold = True
                e = OxmlElement("w:shd")
                for a, x in (("val", "clear"), ("color", "auto"), ("fill", "DCE6F1")):
                    e.set(qn("w:" + a), x)
                c._tc.get_or_add_tcPr().append(e)
            if i < len(rows) and (i == 0 or len(rows) < 9):
                pf.keep_with_next = True
    for j, w in enumerate(widths):
        t.columns[j].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def code(text):
    lines = text.strip("\n").split("\n")
    for i, l in enumerate(lines):
        p = doc.add_paragraph(l, style="Code")
        p.paragraph_format.left_indent = Cm(0.6)
        p.paragraph_format.keep_with_next = i < len(lines) - 1
    p.paragraph_format.space_after = Pt(8)
