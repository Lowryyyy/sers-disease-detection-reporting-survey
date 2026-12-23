# -*- coding: utf-8 -*-
"""
10_build_docx.py
Build the submission DOCX from manuscript/manuscript_final.md:
  - title, authors, affiliation, correspondence block
  - headings, paragraphs with **bold** / *italic* inline markup
  - figures and tables embedded at [[FIG:n]] / [[TBL:n]] markers (sequential)
  - three-line tables with captions and italic notes
  - numbered references with italic journal names and "et al."
  - 12 pt Times New Roman, 1.5 line spacing, justified, line numbers, page numbers

Usage: python 10_build_docx.py
"""
import os
import re

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MS = os.path.join(ROOT, "manuscript")
FIGDIR = os.path.join(ROOT, "figures")
FIG_FILES = {1: "fig1_flow.png", 2: "fig2_profile.png", 3: "fig3_formats.png",
             4: "fig4_reporting.png", 5: "fig5_cascade.png", 6: "fig6_fulltext.png",
             7: "fig7_framework.png"}
FONT = "Times New Roman"
AUTHORS = "Yazhou Du, Feng Luan"
AFFIL = "Xinjiang Second Medical College, Karamay 834000, Xinjiang, China"
CORR = "Correspondence: Feng Luan, e-mail: 18699001034@163.com"
EQUAL = "These authors contributed equally: Yazhou Du, Feng Luan."
EMAILS = "E-mail addresses: Yazhou Du, 20217007062@zut.edu.cn; Feng Luan, 18699001034@163.com."
ORCIDS = ("ORCID iDs: Yazhou Du, https://orcid.org/0009-0002-4398-1289; "
          "Feng Luan, https://orcid.org/0009-0002-5436-4494.")
HEADER = "Manuscript submitted for peer review"


def set_three_line(t):
    tblPr = t._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for tag, sz in (("w:top", 12), ("w:bottom", 12)):
        el = OxmlElement(tag)
        el.set(qn("w:val"), "single"); el.set(qn("w:sz"), str(sz))
        el.set(qn("w:space"), "0"); el.set(qn("w:color"), "000000")
        borders.append(el)
    for tag in ("w:left", "w:right", "w:insideH", "w:insideV"):
        el = OxmlElement(tag); el.set(qn("w:val"), "none")
        el.set(qn("w:space"), "0"); el.set(qn("w:color"), "auto")
        borders.append(el)
    tblPr.append(borders)
    for cell in t.rows[0].cells:
        tcPr = cell._tc.get_or_add_tcPr()
        tcB = OxmlElement("w:tcBorders")
        el = OxmlElement("w:bottom")
        el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "6")
        el.set(qn("w:space"), "0"); el.set(qn("w:color"), "000000")
        tcB.append(el)
        tcPr.append(tcB)


def add_page_number(doc):
    p = doc.sections[0].footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fld = OxmlElement("w:fldSimple"); fld.set(qn("w:instr"), "PAGE")
    run = OxmlElement("w:r"); t = OxmlElement("w:t"); t.text = "1"
    run.append(t); fld.append(run)
    p._p.append(fld)


def add_line_numbers(doc):
    sectPr = doc.sections[0]._sectPr
    ln = OxmlElement("w:lnNumType")
    ln.set(qn("w:countBy"), "1"); ln.set(qn("w:restart"), "continuous")
    ln.set(qn("w:distance"), "360")
    sectPr.append(ln)


def add_header(doc, text):
    hp = doc.sections[0].header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = hp.add_run(text)
    r.font.size = Pt(8); r.font.name = FONT; r.italic = True
    r.font.color.rgb = RGBColor(0x40, 0x40, 0x40)


def parse_inline(p, text, size=12, italic_base=False):
    """Render **bold** and *italic* inline markup."""
    tokens = re.split(r"(\*\*[^*]+\*\*|\*[^*\n]+\*)", text)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**") and len(tok) > 4:
            r = p.add_run(tok[2:-2]); r.bold = True
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            r = p.add_run(tok[1:-1]); r.italic = True
        else:
            r = p.add_run(tok)
        r.font.name = FONT; r.font.size = Pt(size)
        if italic_base:
            r.italic = True
    return p


JOURNAL_RE = re.compile(r"\. ([A-Z][^0-9]{2,90}?)\. (19|20)[0-9]{2}[;.]")


def add_hyperlink(p, url, text=None, size=9):
    """Append a real clickable hyperlink run to paragraph p."""
    text = text or url
    r_id = p.part.relate_to(url, RT.HYPERLINK, is_external=True)
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), r_id)
    run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), FONT); rFonts.set(qn("w:hAnsi"), FONT); rFonts.set(qn("w:cs"), FONT)
    rPr.append(rFonts)
    sz = OxmlElement("w:sz"); sz.set(qn("w:val"), str(int(round(size * 2)))); rPr.append(sz)
    color = OxmlElement("w:color"); color.set(qn("w:val"), "1F4E79"); rPr.append(color)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); rPr.append(u)
    run.append(rPr)
    t = OxmlElement("w:t"); t.set(qn("xml:space"), "preserve"); t.text = text
    run.append(t)
    h.append(run)
    p._p.append(h)


def add_reference(doc, text, size=9):
    """Reference paragraph with italic journal name, et al., and a clickable link."""
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    url = None
    m_url = re.search(r"\s(https?://\S+)\s*$", text)
    if m_url:
        url = m_url.group(1).rstrip(".")
        text = text[:m_url.start()].rstrip()
    m = JOURNAL_RE.search(text)
    segs = []
    if not m:
        segs = [(text, False)]
    else:
        journal = m.group(1)
        prefix = text[:m.start()]
        # keep ". " and the year/separator in the non-italic tail
        tail_start = m.start() + 2 + len(journal) + 2
        tail = text[tail_start:]
        segs.append((prefix, False))
        segs.append((". ", False))
        segs.append((journal + ". ", True))
        segs.append((tail, False))
    for seg, italic in segs:
        if not seg:
            continue
        for part in re.split(r"(et al\.)", seg):
            if not part:
                continue
            r = p.add_run(part)
            r.font.name = FONT; r.font.size = Pt(size)
            r.italic = italic or (part == "et al.")
    if url:
        r = p.add_run(" ")
        r.font.name = FONT; r.font.size = Pt(size)
        add_hyperlink(p, url, url, size=size)
    return p


def main():
    md = open(os.path.join(MS, "manuscript_final.md"), encoding="utf-8").read()

    # ---- extract tables ----
    table_blocks, cap_table = {}, {}
    for m in re.finditer(r"\*\*Table (\d+)\.\*\*\s*([^\n]*)\n\n((?:\|.+\|\n)+)", md):
        n = int(m.group(1))
        cap_table[n] = f"Table {n}. {m.group(2).strip()}"
        lines = [l for l in m.group(3).strip().split("\n") if not re.fullmatch(r"\|[\s:\-|]+\|", l)]
        table_blocks[n] = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
    fig_legends = {}
    for m in re.finditer(r"\*\*Figure (\d+) \| (.+?)\*\*\s*(.*)", md):
        fig_legends[int(m.group(1))] = (m.group(2).strip().rstrip(".") + ". " + m.group(3).strip()).strip()
    refs = md.split("## References")[1]
    refs = refs.split("## Figure legends")[0]

    body = md.split("## References")[0]
    body = body.split("## Figure legends")[0]

    # ---- document ----
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    for a in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
        setattr(sec, a, Cm(2.0))
    st = doc.styles["Normal"]
    st.font.name = FONT; st.font.size = Pt(12)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    st.paragraph_format.space_after = Pt(6)
    st.paragraph_format.line_spacing = 1.5
    st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for lvl, size in [(1, 13.5), (2, 12)]:
        h = doc.styles[f"Heading {lvl}"]
        h.font.name = FONT; h.font.size = Pt(size); h.font.bold = True
        h.font.color.rgb = RGBColor(0, 0, 0)
        h.element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
        h.paragraph_format.space_before = Pt(12 if lvl == 1 else 8)
        h.paragraph_format.space_after = Pt(4)
        h.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    add_page_number(doc)
    add_line_numbers(doc)
    add_header(doc, HEADER)

    # ---- title block ----
    lines = body.split("\n")
    title = ""
    for ln in lines:
        if ln.startswith("# "):
            title = ln[2:].strip()
            break
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(title); r.bold = True; r.font.size = Pt(16); r.font.name = FONT
    p.paragraph_format.space_after = Pt(10)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Yazhou Du"); r.font.size = Pt(12); r.font.name = FONT
    r = p.add_run("1"); r.font.superscript = True; r.font.size = Pt(8.5); r.font.name = FONT
    r = p.add_run(", Feng Luan"); r.font.size = Pt(12); r.font.name = FONT
    r = p.add_run("1,*"); r.font.superscript = True; r.font.size = Pt(8.5); r.font.name = FONT
    p.paragraph_format.space_after = Pt(2)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("1"); r.font.superscript = True; r.font.size = Pt(8.5)
    r = p.add_run(AFFIL); r.font.size = Pt(10); r.font.name = FONT; r.italic = True
    p.paragraph_format.space_after = Pt(2)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(CORR); r.font.size = Pt(10); r.font.name = FONT
    p.paragraph_format.space_after = Pt(2)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(EQUAL); r.font.size = Pt(9); r.font.name = FONT; r.italic = True
    p.paragraph_format.space_after = Pt(2)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(EMAILS); r.font.size = Pt(9); r.font.name = FONT; r.italic = True
    p.paragraph_format.space_after = Pt(2)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(ORCIDS); r.font.size = Pt(9); r.font.name = FONT; r.italic = True
    p.paragraph_format.space_after = Pt(12)

    def add_table(rows, cap_text):
        p = doc.add_paragraph()
        r = p.add_run(cap_text); r.bold = True; r.font.size = Pt(9); r.font.name = FONT
        p.paragraph_format.space_after = Pt(2)
        note_rows, data_rows = [], []
        for row in rows:
            first = row[0].strip() if row else ""
            if first.lower().startswith("note") or (first.startswith("*") and not first.startswith("**")):
                note_rows.append(re.sub(r"^\*+\s*", "", " ".join(row).strip()).strip())
            else:
                data_rows.append(row)
        ncol = max(len(r) for r in data_rows)
        t = doc.add_table(rows=len(data_rows), cols=ncol)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_three_line(t)
        for i, row in enumerate(data_rows):
            for j in range(ncol):
                val = row[j] if j < len(row) else ""
                c = t.cell(i, j); c.text = ""
                pp = c.paragraphs[0]
                pp.paragraph_format.space_after = Pt(1)
                pp.paragraph_format.line_spacing = 1.0
                parse_inline(pp, val if val.strip() else "—", size=7.8)
                if i == 0:
                    for rr in pp.runs:
                        rr.bold = True
        for note in note_rows:
            p = doc.add_paragraph()
            r = p.add_run(note); r.italic = True; r.font.size = Pt(8); r.font.name = FONT
            p.paragraph_format.space_after = Pt(8)
        doc.add_paragraph()

    def add_figure(n):
        fp = os.path.join(FIGDIR, FIG_FILES[n])
        if not os.path.exists(fp):
            print("  !! missing figure:", fp); return
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(fp, width=Cm(16.8))
        cap = doc.add_paragraph()
        cap.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r1 = cap.add_run(f"Figure {n}."); r1.bold = True; r1.font.size = Pt(9); r1.font.name = FONT
        r2 = cap.add_run("  " + fig_legends.get(n, "")); r2.font.size = Pt(9); r2.font.name = FONT
        cap.paragraph_format.space_after = Pt(10)
    i, nlines = 0, len(lines)
    in_refs = False
    while i < nlines:
        ln = lines[i].rstrip()
        m = re.match(r"\[\[(FIG|TBL):(\d+)\]\]", ln.strip())
        if m:
            kind, num = m.group(1), int(m.group(2))
            if kind == "FIG":
                add_figure(num)
            elif num in table_blocks:
                add_table(table_blocks[num], cap_table.get(num, f"Table {num}."))
            else:
                print("  !! missing table data:", num)
            i += 1; continue
        if not ln.strip():
            i += 1; continue
        if ln.startswith("# "):
            i += 1; continue
        if ln.startswith("## References"):
            # references
            for rl in refs.split("\n"):
                rl = rl.strip()
                if re.match(r"^\[\d+\]", rl):
                    add_reference(doc, rl)
            i += 1
            while i < nlines and not lines[i].startswith("## "):
                i += 1
            continue
        if ln.startswith("## "):
            doc.add_heading(ln[3:].strip(), level=1)
        elif ln.startswith("### "):
            doc.add_heading(ln[4:].strip(), level=2)
        else:
            mm = re.search(r"\[\[(FIG|TBL):(\d+)\]\]", ln)
            if mm:
                pre = ln[:mm.start()].rstrip()
                if pre:
                    parse_inline(doc.add_paragraph(), pre)
            elif ln.startswith("|"):
                pass
            else:
                parse_inline(doc.add_paragraph(), ln)
        i += 1

    # ---- references (body was cut at "## References") ----
    doc.add_heading("References", level=1)
    for rl in refs.split("\n"):
        rl = rl.strip()
        if re.match(r"^\[\d+\]", rl):
            add_reference(doc, rl)

    out = os.path.join(ROOT, "manuscript", "Manuscript_SERS_reporting_survey.docx")
    doc.save(out)
    print("saved:", out)


if __name__ == "__main__":
    main()
