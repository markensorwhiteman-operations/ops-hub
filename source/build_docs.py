import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from docs_content import DOCS
from policies_content import P as _POL
from playbooks_content import B as _PB
from policies2_content import Q as _Q2
from ra2_content import R as _R2
from tt_content import T as _TT
from packs_content import K as _PK
from commercial_content import C as _CM
from salesmkt_content import S as _SM
from finance_content import F as _FN
from training_content import TR as _TRN
NEW = set(d['id'] for d in _R2 + _TT + _PK + _CM + _SM + _FN + _TRN)
DOCS = DOCS + _R2 + _POL + _Q2 + _PK + _CM + _SM + _FN + _TRN + _PB + _TT
CATMAP = {'skills-matrix': 'Training', 'induction': 'Training', 'cash-visibility': 'Finance'}
for _d in DOCS:
    if _d['id'] in CATMAP: _d['cat'] = CATMAP[_d['id']]
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join(os.path.dirname(__file__), "site")
os.makedirs(os.path.join(OUT, "docs"), exist_ok=True)
INK = RGBColor(0x11, 0x18, 0x27); BLUE = RGBColor(0x1E, 0x40, 0xAF); GREY = RGBColor(0x55, 0x5F, 0x6D)

def band(s):
    return "g" if s <= 4 else "y" if s <= 9 else "a" if s <= 15 else "r"
FILL = {"g": "C6EFCE", "y": "FFEB9C", "a": "F8CBAD", "r": "FF9B9B", "h": "E8EDF5"}

def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexcol); tcPr.append(shd)

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr(); h = OxmlElement("w:tblHeader"); h.set(qn("w:val"), "true"); trPr.append(h)

def set_widths(t, ws):
    t.autofit = False
    grid = t._tbl.tblGrid
    for i, gc in enumerate(grid.findall(qn("w:gridCol"))):
        if i < len(ws): gc.set(qn("w:w"), str(int(ws[i] * 567)))
    for row in t.rows:
        for i, w in enumerate(ws):
            if i < len(row.cells): row.cells[i].width = Cm(w)

def auto_widths(head, rows, total):
    lens = []
    for i in range(len(head)):
        m = max([len(str(head[i]))] + [len(str(r[i])) for r in rows if i < len(r)])
        lens.append(max(3, min(m, 60)) ** 0.75)
    s = sum(lens); return [total * l / s for l in lens]

def setc(cell, text, bold=False, size=9, align=None, color=None):
    cell.text = ""
    p = cell.paragraphs[0]; r = p.add_run(str(text)); r.bold = bold; r.font.size = Pt(size)
    if color: r.font.color.rgb = color
    if align: p.alignment = align
    p.paragraph_format.space_after = Pt(0)

def table(doc, head, rows, size=9, widths=None, total=17.4):
    t = doc.add_table(rows=1, cols=len(head)); t.style = "Table Grid"
    for i, h in enumerate(head):
        setc(t.rows[0].cells[i], h, bold=True, size=size); shade(t.rows[0].cells[i], FILL["h"])
    repeat_header(t.rows[0])
    for r in rows:
        cells = t.add_row().cells
        for i, v in enumerate(r):
            setc(cells[i], v, size=size)
            if v == "" : cells[i].paragraphs[0].paragraph_format.space_after = Pt(10)
    set_widths(t, widths or auto_widths(head, rows, total))
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def build(d):
    doc = Document()
    st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10.5)
    sec = doc.sections[0]
    W = 26.1 if d.get("landscape") else 17.4
    if d.get("landscape"):
        sec.orientation = WD_ORIENT.LANDSCAPE; sec.page_width, sec.page_height = sec.page_height, sec.page_width
    for m in ("left_margin", "right_margin"): setattr(sec, m, Cm(1.8))
    sec.top_margin = Cm(1.6); sec.bottom_margin = Cm(1.6)
    fp = sec.footer.paragraphs[0]; fr = fp.add_run(d["title"] + "  |  Check against current legislation and your own site before use."); fr.font.size = Pt(8); fr.font.color.rgb = GREY
    t = doc.add_paragraph(); r = t.add_run(d["title"]); r.bold = True; r.font.size = Pt(18); r.font.color.rgb = INK
    m = doc.add_paragraph(); r = m.add_run(d["cat"] + "  ·  " + d["type"]); r.font.size = Pt(9); r.font.color.rgb = BLUE
    s = doc.add_paragraph(); r = s.add_run(d["summary"]); r.italic = True; r.font.color.rgb = GREY
    for b in d["blocks"]:
        k = b[0]
        if k == "h":
            p = doc.add_paragraph(); r = p.add_run(b[1]); r.bold = True; r.font.size = Pt(12.5); r.font.color.rgb = BLUE
            p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(4)
        elif k == "p":
            doc.add_paragraph(b[1])
        elif k == "note":
            p = doc.add_paragraph(); r = p.add_run(b[1]); r.italic = True; r.font.size = Pt(9.5); r.font.color.rgb = GREY
        elif k in ("ul", "ol"):
            for it in b[1]:
                p = doc.add_paragraph(it, style="List Bullet" if k == "ul" else "List Number"); p.paragraph_format.space_after = Pt(2)
        elif k == "fields":
            tb = doc.add_table(rows=0, cols=2); tb.style = "Table Grid"
            for f in b[1]:
                c = tb.add_row().cells; setc(c[0], f, bold=True, size=9); shade(c[0], FILL["h"]); setc(c[1], "", size=9)
                pass
            set_widths(tb, [6, W - 6])
            doc.add_paragraph().paragraph_format.space_after = Pt(2)
        elif k == "table":
            table(doc, b[1], b[2], total=W)
        elif k == "matrix":
            tb = doc.add_table(rows=6, cols=6); tb.style = "Table Grid"
            setc(tb.cell(0, 0), "Likelihood \\ Severity", bold=True, size=8); shade(tb.cell(0, 0), FILL["h"])
            for s_ in range(1, 6):
                setc(tb.cell(0, s_), str(s_), bold=True, size=9, align=WD_ALIGN_PARAGRAPH.CENTER); shade(tb.cell(0, s_), FILL["h"])
            for i, L in enumerate([5, 4, 3, 2, 1]):
                setc(tb.cell(i + 1, 0), str(L), bold=True, size=9, align=WD_ALIGN_PARAGRAPH.CENTER); shade(tb.cell(i + 1, 0), FILL["h"])
                for s_ in range(1, 6):
                    sc = L * s_; setc(tb.cell(i + 1, s_), str(sc), size=9, align=WD_ALIGN_PARAGRAPH.CENTER); shade(tb.cell(i + 1, s_), FILL[band(sc)])
            set_widths(tb, [3.4, 1.8, 1.8, 1.8, 1.8, 1.8])
            doc.add_paragraph().paragraph_format.space_after = Pt(2)
        elif k == "ra":
            head = ["No.", "Task", "Hazard", "Persons affected", "L", "S", "Score", "Control measures", "L", "S", "Score", "Further action / owner"]
            tb = table(doc, head, [], size=8, widths=[1])
            for i, (task, haz, who, l1, s1, ctl, l2, s2, act) in enumerate(b[1], 1):
                c = tb.add_row().cells
                vals = [i, task, haz, who, l1, s1, l1 * s1, ctl, l2, s2, l2 * s2, act]
                for j, v in enumerate(vals): setc(c[j], v, size=8)
                shade(c[6], FILL[band(l1 * s1)]); shade(c[10], FILL[band(l2 * s2)])
            ws = [0.9, 2.3, 3.6, 2.6, 0.8, 0.8, 1.1, 6.6, 0.8, 0.8, 1.1, 3.4]
            set_widths(tb, ws)
    return doc

def fname(t):
    t = t.replace(":", " -").replace("(", "").replace(")", "").replace("'", "").replace("/", " ")
    t = re.sub(r"[^A-Za-z0-9 ._-]", "", t); return re.sub(r"\s+", " ", t).strip() + ".docx"

index = []
for d in DOCS:
    fn = fname(d["title"]); build(d).save(os.path.join(OUT, "docs", fn))
    blocks = []
    for b in d["blocks"]:
        if b[0] == "ra":
            blocks.append(["ra", [list(r) for r in b[1]]])
        else:
            blocks.append(list(b))
    e = dict(id=d["id"], cat=d["cat"], type=d["type"], title=d["title"], summary=d["summary"], file="docs/" + fn, blocks=blocks)
    if d["id"] in NEW: e["new"] = 1
    index.append(e)
index += json.load(open(os.path.join(os.path.dirname(__file__), "extra_docs.json")))
for e in index: e["rev"] = "2026-12"

json.dump(index, open(os.path.join(OUT, "docs.json"), "w"), ensure_ascii=False, separators=(",", ":"))
print(len(index), "docs")
