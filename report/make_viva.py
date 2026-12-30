"""Turn docs/viva-guide.md into Project_GroupNN_Viva_Guide.docx with the report's styles."""
import re

from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor

from docx_helpers import HERE, code, doc, field, table

import sys
SRC = HERE.parent / "docs" / (sys.argv[1] if len(sys.argv) > 1 else "viva-guide.md")
OUT = HERE.parent / (sys.argv[2] if len(sys.argv) > 2 else "Project_GroupNN_Viva_Guide.docx")
VIVA = SRC.name == "viva-guide.md"
INLINE = re.compile(r"(\*\*.+?\*\*|`[^`]+`|\*[^*]+\*)")


def runs(p, text, size=None):
    for part in INLINE.split(text):
        if not part:
            continue
        if part.startswith("**"):
            r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith("`"):
            r = p.add_run(part[1:-1]); r.font.name = "Consolas"; r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
        elif part.startswith("*"):
            r = p.add_run(part[1:-1]); r.italic = True
        else:
            r = p.add_run(part)
        if size:
            r.font.size = Pt(size)
    return p


def md_table(lines):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines if not re.match(r"^\|[\s\-|]+\|$", l.strip())]
    head, body = rows[0], rows[1:]
    longest = [max(len(r[i]) for r in rows) for i in range(len(head))]
    w = [max(2.2, 16.6 * x / sum(longest)) for x in longest]
    w = [x * 16.6 / sum(w) for x in w]
    t = table(head, body, w, size=9)


# table() renders **bold** but not `code`, so strip backticks inside tables
lines = SRC.read_text(encoding="utf-8").split("\n")
i = 0
while i < len(lines):
    l = lines[i]
    s = l.strip()
    if s.startswith("```"):
        j = i + 1
        while not lines[j].strip().startswith("```"):
            j += 1
        code("\n".join(x.strip() and x[len(l) - len(l.lstrip()):] for x in lines[i + 1:j]))
        i = j + 1
        continue
    if s.startswith("|"):
        j = i
        while j < len(lines) and lines[j].strip().startswith("|"):
            j += 1
        md_table([x.replace("`", "") for x in lines[i:j]])
        i = j
        continue
    m = re.match(r"^(#+) (.*)", s)
    if m:
        level = len(m.group(1))
        if level == 1:
            doc.add_paragraph(m.group(2), style="Title")
        else:
            h = doc.add_heading(m.group(2), level - 1)
            if level == 2 and i > 5:
                h.paragraph_format.page_break_before = VIVA and m.group(2).startswith(("3.", "6.", "7."))
    elif re.match(r"^\d+\. ", s):
        p = runs(doc.add_paragraph(), s)          # typed numbers, so every list starts at 1
        p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(0.7), Cm(-0.6)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = s.rstrip("*").endswith(":")
    elif s.startswith("- "):
        p = runs(doc.add_paragraph(style="List Bullet"), s[2:])
        if l.startswith(" "):
            p.paragraph_format.left_indent = Cm(1.6)
    elif s:
        runs(doc.add_paragraph(), s)
    i += 1

f = doc.sections[0].footer.paragraphs[0]
f.alignment = WD_ALIGN_PARAGRAPH.RIGHT
f.add_run(f"Healthcare Information Exchange System: {'viva guide' if VIVA else 'two-PC test guide'}   |   Page ")
field(f, "PAGE", "1")
for r in f.runs:
    r.font.size = Pt(9)
doc.core_properties.title = "Healthcare Information Exchange System: " + ("viva guide" if VIVA else "two-PC test guide")
doc.save(OUT)
print(OUT)
