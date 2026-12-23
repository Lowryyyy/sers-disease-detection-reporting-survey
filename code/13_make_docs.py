# -*- coding: utf-8 -*-
"""
13_make_docs.py
Build the cover letter, the response-to-previous-reviews document and the
Supplementary Material DOCX (Supplementary Tables S1-S4 + codebook summary).

Usage: python 13_make_docs.py
"""
import json
import os
import re

import pandas as pd
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")
RESP = os.path.join(ROOT, "response")
MS = os.path.join(ROOT, "manuscript")
NOTES = os.path.join(ROOT, "notes")
FONT = "Times New Roman"


def new_doc():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    for a in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
        setattr(sec, a, Cm(2.4))
    st = doc.styles["Normal"]
    st.font.name = FONT; st.font.size = Pt(11.5)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    st.paragraph_format.space_after = Pt(8)
    st.paragraph_format.line_spacing = 1.25
    st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for lvl, size in [(1, 14), (2, 12)]:
        h = doc.styles[f"Heading {lvl}"]
        h.font.name = FONT; h.font.size = Pt(size); h.font.bold = True
        h.font.color.rgb = RGBColor(0, 0, 0)
        h.paragraph_format.space_before = Pt(12); h.paragraph_format.space_after = Pt(4)
        h.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    return doc


def add_rich(p, text, size=None):
    for tok in re.split(r"(\*\*[^*]+\*\*|\*[^*\n]+\*)", text):
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**") and len(tok) > 4:
            r = p.add_run(tok[2:-2]); r.bold = True
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            r = p.add_run(tok[1:-1]); r.italic = True
        else:
            r = p.add_run(tok)
        r.font.name = FONT
        if size:
            r.font.size = Pt(size)
    return p


def md_to_doc(md_path, out_path, title=None):
    doc = new_doc()
    lines = open(md_path, encoding="utf-8").read().split("\n")
    if title:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(title); r.bold = True; r.font.size = Pt(15); r.font.name = FONT
    buf = []
    for ln in lines:
        if ln.startswith("# "):
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(ln[2:].strip()); r.bold = True; r.font.size = Pt(15); r.font.name = FONT
            continue
        if ln.startswith("## "):
            if buf:
                add_rich(doc.add_paragraph(), " ".join(buf)); buf = []
            doc.add_heading(ln[3:].strip(), level=1)
            continue
        if ln.startswith("### "):
            if buf:
                add_rich(doc.add_paragraph(), " ".join(buf)); buf = []
            doc.add_heading(ln[4:].strip(), level=2)
            continue
        if ln.startswith("- "):
            if buf:
                add_rich(doc.add_paragraph(), " ".join(buf)); buf = []
            p = doc.add_paragraph(style="List Bullet")
            add_rich(p, ln[2:].strip())
            continue
        if not ln.strip():
            if buf:
                add_rich(doc.add_paragraph(), " ".join(buf)); buf = []
            continue
        if ln.strip() == "---":
            if buf:
                add_rich(doc.add_paragraph(), " ".join(buf)); buf = []
            continue
        buf.append(ln.strip())
    if buf:
        add_rich(doc.add_paragraph(), " ".join(buf))
    doc.save(out_path)
    print("saved", out_path)


def set_three_line(t):
    tblPr = t._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for tag, sz in (("w:top", 12), ("w:bottom", 12)):
        el = OxmlElement(tag); el.set(qn("w:val"), "single"); el.set(qn("w:sz"), str(sz))
        el.set(qn("w:space"), "0"); el.set(qn("w:color"), "000000"); borders.append(el)
    for tag in ("w:left", "w:right", "w:insideH", "w:insideV"):
        el = OxmlElement(tag); el.set(qn("w:val"), "none"); el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "auto"); borders.append(el)
    tblPr.append(borders)
    for cell in t.rows[0].cells:
        tcPr = cell._tc.get_or_add_tcPr(); tcB = OxmlElement("w:tcBorders")
        el = OxmlElement("w:bottom"); el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "6")
        el.set(qn("w:space"), "0"); el.set(qn("w:color"), "000000"); tcB.append(el); tcPr.append(tcB)


def add_simple_table(doc, caption, header, rows, note=None, fs=8.5):
    p = doc.add_paragraph()
    r = p.add_run(caption); r.bold = True; r.font.size = Pt(9.5); r.font.name = FONT
    p.paragraph_format.space_after = Pt(2)
    t = doc.add_table(rows=1 + len(rows), cols=len(header))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_three_line(t)
    for j, h in enumerate(header):
        c = t.cell(0, j); c.text = ""
        rr = c.paragraphs[0].add_run(str(h)); rr.bold = True; rr.font.size = Pt(fs); rr.font.name = FONT
    for i, row in enumerate(rows, 1):
        for j, v in enumerate(row):
            c = t.cell(i, j); c.text = ""
            rr = c.paragraphs[0].add_run(str(v)); rr.font.size = Pt(fs); rr.font.name = FONT
    if note:
        p = doc.add_paragraph()
        r = p.add_run(note); r.italic = True; r.font.size = Pt(8); r.font.name = FONT
        p.paragraph_format.space_after = Pt(8)
    else:
        doc.add_paragraph()
    return t


def main():
    # 1) cover letter
    md_to_doc(os.path.join(RESP, "cover_letter_analytical_methods.md"),
              os.path.join(RESP, "Cover_Letter_Analytical_Methods.docx"),
              title="Cover letter — Analytical Methods (RSC)")

    # 2) response to previous reviews
    md_to_doc(os.path.join(RESP, "response_to_previous_reviews.md"),
              os.path.join(RESP, "Response_to_Previous_Reviews.docx"))

    # 3) supplementary material
    doc = new_doc()
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Supplementary Material"); r.bold = True; r.font.size = Pt(15); r.font.name = FONT
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("The verifiability gap in SERS biosensors for disease detection: an audited survey of 1,499 studies and a minimum reporting framework")
    r.italic = True; r.font.size = Pt(10.5); r.font.name = FONT
    doc.add_paragraph()

    # S1 specimen matrix
    ds = pd.read_csv(os.path.join(DATA, "matrix_disease_specimen.csv"))
    cols = [c for c in ds.columns if c != "disease_system"]
    rows = [[r.disease_system] + [int(r[c]) for c in cols] for _, r in ds.iterrows()]
    add_simple_table(doc, "Table S1. Disease system by primary specimen class (all included records).",
                     ["Disease system"] + cols, rows,
                     "Note: counts of the single primary specimen class per record (priority order: tissue, blood, exosome/EV, saliva, urine, other biofluid, cells, microbial culture, food/water/environment, not stated). 'Other clinical' comprises recovered clinical applications without one of the nine organ/disease systems (mainly TDM, toxicology and reproductive/obstetric diagnostics).", fs=7.5)

    # S2 fresh double coding
    ag = pd.read_csv(os.path.join(DATA, "coding_agreement.csv"))
    keep = ["recognition_format", "recognition_element", "intent", "metric_reported", "lod_reported",
            "validation_any", "validation_external", "validation_internal", "reference_standard",
            "internal_standard", "rsd_reported", "blinded", "ci_reported", "preprocessing_reported",
            "sample_size_mentioned", "clinical_specimen"]
    nil = "-"
    rows = []
    for _, r in ag.iterrows():
        rows.append([r.label.replace("_", " "), int(r.n), f"{r.k_EF:.2f} ({r.k_EF_ci95})", f"{r['agree_EF_%']:.1f}",
                     f"{r.k_rule_E:.2f}", f"{r.k_rule_F:.2f}",
                     (f"{r['rule_%']:.1f}" if "rule_%" in r else nil),
                     (f"{r['coder_E_%']:.1f}" if "coder_E_%" in r else nil),
                     (f"{r['coder_F_%']:.1f}" if "coder_F_%" in r else nil)])
    add_simple_table(doc, f"Table S2. Fresh independent double coding of a random sample of the final corpus (n = {int(ag.n.iloc[0])}): inter-coder and rule-versus-coder agreement.",
                     ["Field / reporting item", "n", "κ E–F (95% CI)", "Agreement E–F (%)", "κ rule–E", "κ rule–F",
                      "Rule (%)", "Coder E (%)", "Coder F (%)"], rows,
                     "Note: coders E and F were two independent large language model agents, blinded to the rule labels and to each other; both coded recognition format, recognition element, intent, the clinical-specimen flag and all 12 reporting items. Bootstrap 95% CIs (2,000 resamples) are shown for inter-coder κ. For recognition format/element/intent the rule/coder percentage columns are not applicable. Rule element uses the aptamer-first precedence rule; coders assigned the most prominent stated element.", fs=7.2)
    cf = pd.read_csv(os.path.join(DATA, "coding_confusion_format.csv"), index_col=0)
    ct = cf.reset_index()
    rows = [[str(r.iloc[0])] + [int(x) for x in r.iloc[1:].tolist()] for _, r in ct.iterrows()]
    add_simple_table(doc, "Table S3. Recognition-format confusion: rule-based label versus coder consensus.",
                     list(cf.reset_index().columns), rows,
                     "Note: 'discordant' = coders disagreed with each other; 'consensus' columns show the shared coder label.")
    rel = json.load(open(os.path.join(DATA, "reliability_fresh.json"), encoding="utf-8"))
    cal = rel["calibration"]
    p = doc.add_paragraph()
    add_rich(p, f"Calibration of the rule-based 'undetermined' group (n = {cal['n_rule_undetermined']}): coder E assigned "
                f"{cal['E'].get('label-free', 0)} to label-free, {cal['E'].get('labeled', 0)} to labelled and "
                f"{cal['E'].get('undetermined', 0)} to undetermined; coder F assigned {cal['F'].get('label-free', 0)}, "
                f"{cal['F'].get('labeled', 0)} and {cal['F'].get('undetermined', 0)}, respectively; {cal['both_label_free']} were assigned to label-free by both. "
                "Applying the coders' label-free share to the rule-undetermined group gives an approximate coder-calibrated label-free share of primary studies (Section 4.2).", size=9)
    doc.add_paragraph()

    # S4 fulltext items
    fts = json.load(open(os.path.join(DATA, "fulltext_summary.json"), encoding="utf-8"))
    fti = fts.get("ft_items", {})
    names = {"ft_laser_wavelength": "Excitation wavelength", "ft_power": "Laser power",
             "ft_integration_time": "Integration time", "ft_linear_range": "Linear range / calibration",
             "ft_substrate": "Substrate description", "ft_data_availability": "Data-availability statement",
             "ft_ethics_approval": "Ethics approval"}
    rows = [[names.get(k, k), int(v["n"]), f"{v['%']:.1f}"] for k, v in fti.items()]
    add_simple_table(doc, f"Table S4. Additional items detected in full texts (n = {fts['retrieved']} open-access primary studies; census).",
                     ["Item", "n", "%"], rows,
                     "Note: keyword-based detection in full text; exploratory.")

    # S5 framework item-level mapping
    fm = json.load(open(os.path.join(NOTES, "framework_mapping.json"), encoding="utf-8"))
    rows = []
    for it in fm["items"]:
        prim = "; ".join(f"{x.get('source')}: {x.get('locator')}" for x in it.get("primary", [])[:3])
        sec = "; ".join(f"{x.get('source')}: {x.get('locator')}" for x in it.get("secondary", [])[:2])
        caveat = str(it.get("caveat", ""))
        if len(caveat) > 230:
            caveat = caveat[:227] + "…"
        rows.append([it.get("code"), it.get("item"), prim, sec, caveat])
    add_simple_table(doc, "Table S5. Item-level mapping of the proposed framework to existing guidance.",
                     ["Code", "Item", "Primary mapping (verified locators)", "Secondary / contextual mapping", "Caveat"],
                     rows, "Note: verified against the published guidance listed in the text (GAP 2020; ICH Q2(R2) 2023/2025; Eurachem MV 2025 and QAC 2026; STARD 2015; TRIPOD+AI 2024; STARD-AI 2025; QUADAS-2 2011; PROBAST 2019; CLAIM 2024). GAP has no item numbers; A1 and A2 are mapped at section/parameter level. QUADAS-2 and PROBAST are appraisal tools, not reporting checklists, and map to constructs in C1–C5.", fs=6.4)

    # S6 screening validation
    ea = json.load(open(os.path.join(DATA, "extended_analyses.json"), encoding="utf-8"))
    sv = ea.get("screening_validation", {})
    if sv:
        rows = []
        pa = sv.get("pre_adjudication_included")
        if pa:
            rows.append(["Pre-adjudication candidate audit", pa["n"], f"{pa['ineligible']} ineligible ({pa['ineligible_%']}%)",
                         f"LLM screening removed {pa['ineligible'] - pa['ineligible_retained_in_final']} of {pa['ineligible']}; {pa['ineligible_retained_in_final']} retained",
                         "Independent audit of a random sample of the 1,973 rule-included candidates"])
        fi = sv.get("final_included")
        if fi:
            rows.append(["Final corpus audit", fi["n"], f"{fi['ineligible']} ineligible ({fi['ineligible_%']}%)",
                         f"Estimated {int(fi['est_fp'])} false positives in 1,503 records", f"95% CI {fi['ci95_ineligible'][0]}–{fi['ci95_ineligible'][1]}%; 0 non-SERS, 0 non-human-only"])
        ue = sv.get("unscreened_excluded")
        if ue:
            rows.append(["Unscreened exclusions audit", ue["n"], f"{ue['eligible']} eligible ({ue['eligible_%']}%)",
                         f"Estimated {int(ue['est_missed'])} missed among {ue['pool']} unscreened exclusions", f"95% CI {ue['ci95_eligible'][0]}–{ue['ci95_eligible'][1]}%; the 2 eligible records in the 200-record sample were in a recall batch and were recovered"])
        sm = sv.get("summary", {})
        if sm:
            rows.append(["Overall screening performance", "—", f"Estimated sensitivity {sm['estimated_sensitivity_%']}%",
                         f"Estimated PPV {sm['estimated_ppv_%']}%", f"Estimated TP {sm['estimated_true_positives']}, FP {sm['estimated_false_positives']}, missed {sm['estimated_missed_eligible']}"])
        add_simple_table(doc, "Table S6. Independent audit of the two-stage screening.", ["Audit", "Records", "Result", "Estimate", "Notes"], rows,
                         "Note: audits were performed by independent reviewers on random samples, judging title and abstract only. Pre-adjudication audit judged 37/200 candidate records ineligible; the LLM eligibility step removed most of them. The final-corpus audit and the unscreened-exclusion audit were drawn after adjudication; 11 records in the exclusion audit belonged to recall batch 06 and had already been screened and recovered, leaving 189 genuinely unscreened records (0 eligible).", fs=7.2)

    # S7 key proportions and completeness score
    rows = []
    for f, v in ea["format_shares_primary"].items():
        rows.append(["Recognition format: " + f, f"{v['k']}/{v['n']}", f"{v['pct']}%", f"{v['ci95'][0]}–{v['ci95'][1]}%"])
    for r in ea["cascade"]:
        rows.append(["Cascade: " + r["stage"], f"{r['k']}/{r['n']}", f"{r['pct_of_base']}%", f"{r['ci95'][0]}–{r['ci95'][1]}%"])
    ev = ea["external_validation"]
    rows.append(["External validation (diagnostic-intent)", f"{ev['k']}/{ev['n']}", f"{ev['pct']}%", f"{ev['ci95'][0]}–{ev['ci95'][1]}%"])
    for r in ea["fulltext"]["rows"]:
        rows.append(["Full text: " + r["item"], f"{r['fulltext']['k']}/{ea['fulltext']['n_retrieved']}", f"{r['fulltext']['pct']}%", f"{r['fulltext']['ci95'][0]}–{r['fulltext']['ci95'][1]}%"])
    add_simple_table(doc, "Table S7. Key proportions with Wilson 95% confidence intervals.", ["Quantity", "n/N", "Estimate", "95% CI"], rows,
                     "Note: Wilson score intervals. Cascade percentages are of the 1,128 diagnostic-intent primary studies; full-text percentages are of all 331 open-access primary studies.", fs=7.4)
    sc = ea["reporting_score"]
    rows = []
    o = sc["overall"]
    rows.append(["All primary studies", o["n"], f"{o['mean']} ({o['sd']})", f"{o['median']} ({o['q1']}–{o['q3']})"])
    for f, v in sc["by_format"].items():
        rows.append(["Format: " + f, v["n"], f"{v['mean']}", f"{v['median']} ({v['q1']}–{v['q3']})"])
    for it, v in sc["by_intent"].items():
        rows.append(["Intent: " + it, v["n"], f"{v['mean']}", f"{v['median']} ({v['q1']}–{v['q3']})"])
    ftv = sc["fulltext"]
    rows.append(["Full text (12 items)", ftv["n"], f"{ftv['mean']} ({ftv['sd']})", f"{ftv['median']} ({ftv['q1']}–{ftv['q3']})"])
    rows.append(["Abstract, same 12 items (full-text subset)", ftv["n"], f"{ftv['paired_abstract']['mean']}", f"{ftv['paired_abstract']['median']}"])
    add_simple_table(doc, "Table S8. Reporting completeness score (number of 12 abstract-level reporting items present; 0–12).", ["Group", "n", "Mean (SD)", "Median (IQR)"], rows,
                     "Note: scores count the 12 reporting flags; they measure reporting completeness, not study quality or risk of bias. Full-text score counts the 12 corresponding full-text detectors.", fs=7.4)

    # S9 earlier independent round C/D restricted to final corpus
    if "earlier_round_CD" in ea:
        er = ea["earlier_round_CD"]
        rows = [[r["item"], int(r["n"]), f"{r['k_CD']:.2f}", f"{r['agree_CD_%']:.1f}", f"{r['k_rule_C']:.2f}", f"{r['k_rule_D']:.2f}", f"{r['coderC_%']:.1f}", f"{r['coderD_%']:.1f}"] for r in er["items"]]
        add_simple_table(doc, f"Table S9. Earlier independent coding round (coders C and D) restricted to records retained in the final corpus (n = {er['n']}).",
                         ["Field / item", "n", "κ C–D", "Agreement C–D (%)", "κ rule–C", "κ rule–D", "Coder C (%)", "Coder D (%)"], rows,
                         "Note: replication of the reliability analysis on an earlier independent LLM coding round; only records that survived eligibility adjudication are included. Coders C and D coded the clinical-specimen flag and all 12 reporting items.", fs=7.2)

    # S6 codebook appendix
    doc.add_heading("Appendix. Codebook summary", level=1)
    for para in open(os.path.join(ROOT, "repo", "codebook.md"), encoding="utf-8").read().split("\n\n"):
        txt = para.strip()
        if not txt:
            continue
        if txt.startswith("# "):
            continue
        if txt.startswith("## "):
            doc.add_heading(txt[3:].strip(), level=2)
        elif txt.startswith("|"):
            continue
        else:
            add_rich(doc.add_paragraph(), txt.replace("\n", " "), size=10)

    out = os.path.join(MS, "Supplementary_Material.docx")
    doc.save(out)
    print("saved", out)


if __name__ == "__main__":
    main()
