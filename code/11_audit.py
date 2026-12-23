# -*- coding: utf-8 -*-
"""
11_audit.py
Final structural and consistency audit of the assembled manuscript and DOCX.
"""
import json
import os
import re

import pandas as pd
from docx import Document

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MS = os.path.join(ROOT, "manuscript")
DATA = os.path.join(ROOT, "data")

md = open(os.path.join(MS, "manuscript_final.md"), encoding="utf-8").read()
body = md.split("## References")[0]
issues = []

# 1) citation placeholders left?
braces = re.findall(r"\{[a-z0-9_,]+\}", body)
print("leftover {keys}:", len(braces), braces[:5])
if braces:
    issues.append("leftover citation placeholders")

# 2) figure / table first order and text refs
def first_order(kind, n):
    seen = []
    for m in re.finditer(r"\[\[" + kind + r":(\d+)\]\]", body):
        if m.group(1) not in seen:
            seen.append(m.group(1))
    return seen, seen == [str(i) for i in range(1, n + 1)]

ff, okf = first_order("FIG", 7)
ft, okt = first_order("TBL", 6)
print("FIG order:", ff, okf, "| TBL order:", ft, okt)
print("FIG markers total:", body.count("[[FIG:"), "| TBL markers total:", body.count("[[TBL:"))
if not okf: issues.append("figure order")
if not okt: issues.append("table order")

tf = set(int(x) for x in re.findall(r"Figure\s+(\d+)", body))
tt = set(int(x) for x in re.findall(r"Table\s+(\d+)", body))
print("text figure refs:", sorted(tf), "| text table refs:", sorted(tt))
if tf != set(range(1, 8)): issues.append("figure refs set")
if tt != set(range(1, 7)): issues.append("table refs set")

# 3) citation order: first appearance should be 1..N
cits = []
for m in re.finditer(r"\[(\d+(?:[,-]\d+)*)\]", body):
    tok = m.group(1)
    for part in tok.split(","):
        if "-" in part:
            a, b = part.split("-"); cits.extend(range(int(a), int(b) + 1))
        else:
            cits.append(int(part))
first = []
for c in cits:
    if c not in first:
        first.append(c)
print("refs cited:", len(set(cits)), "| first-appearance sequential:",
      first == list(range(1, len(first) + 1)), "| max:", max(cits))
if first != list(range(1, len(first) + 1)):
    issues.append("citation order")

# 4) abstract: one paragraph, word count, no citations
abs_m = re.search(r"## Abstract\n(.*?)\*\*Keywords:", md, re.S)
abs_txt = abs_m.group(1).strip()
print("abstract words:", len(abs_txt.split()), "| paragraphs:", len([p for p in abs_txt.split("\n\n") if p.strip()]),
      "| citations:", len(re.findall(r"\[\d", abs_txt)))
if re.search(r"\[\d", abs_txt): issues.append("abstract citations")

# 5) DOCX checks
doc = Document(os.path.join(MS, "Manuscript_SERS_reporting_survey.docx"))
txt = "\n".join(p.text for p in doc.paragraphs)
print("DOCX: figures", len(doc.inline_shapes), "| tables", len(doc.tables), "| paragraphs", len(doc.paragraphs))
figcaps = [p.text[:45] for p in doc.paragraphs if re.match(r"^Figure \d+\.", p.text)]
tblcaps = [p.text[:45] for p in doc.paragraphs if re.match(r"^Table \d+\.", p.text)]
print("fig captions:", figcaps)
print("tbl captions:", tblcaps)
print("stray asterisks:", len(re.findall(r"\*(?!\*)", txt)))
print("stray markers [[:", txt.count("[["))
print("back matter once each:", {k: txt.count(k) for k in ["Author Contributions", "Funding", "Data Availability Statement",
                                                          "Ethics Statement", "Use of AI Tools", "Conflict of Interest"]})
# citation numbers in docx
ref_paras = [p.text for p in doc.paragraphs if re.match(r"^\[\d+\]", p.text)]
print("reference paragraphs in DOCX:", len(ref_paras), "| last:", ref_paras[-1][:70])

# 6) key numbers vs data
summ = json.load(open(os.path.join(DATA, "analysis_summary.json"), encoding="utf-8"))
checks = {
    "1,499": "1,499" in txt,
    "1,354": "1,354" in txt,
    "1,129": "1,129" in txt,
    "787": "787" in txt,
    "341": "341" in txt,
    "90": "90" in txt,
    "14": "14" in txt,
    "22": "22" in txt,
    "5,091": "5,091" in txt,
    "58.2": "58.2" in txt,
    "22.6": "22.6" in txt,
    "49.2": "49.2" in txt,
    "20.7": "20.7" in txt,
    "332": "332" in txt,
    "333": "333" in txt,
    "120": "120" in txt,
    "176": "176" in txt,
}
for k, v in checks.items():
    if not v:
        issues.append("missing number " + k)
print("number spot checks:", {k: v for k, v in checks.items()})

# 7) table completeness in DOCX (catches truncated/empty tables such as a header-only Table 5)
for ti, t in enumerate(doc.tables, 1):
    nrows, ncols = len(t.rows), len(t.columns)
    cells = [c.text for row in t.rows for c in row.cells]
    bad = [c for c in cells if "<bound method" in c or not c.strip()]
    expected = {1: 12, 2: 15, 3: 13, 4: 7, 5: 13, 6: 13}.get(ti)
    ok_rows = (expected is None) or (nrows == expected)
    print(f"table {ti}: {nrows} rows x {ncols} cols | expected rows {expected} | empty/bad cells {len(bad)}")
    if not ok_rows:
        issues.append(f"Table {ti} row count {nrows} != {expected}")
    if bad:
        issues.append(f"Table {ti} has {len(bad)} empty/bad cells")
if "<bound method" in txt:
    issues.append("pandas Series dump in DOCX text")
t5_text = " ".join(c.text for row in doc.tables[4].rows for c in row.cells)
if "<0.001" not in t5_text:
    issues.append("Table 5 p-values not formatted as <0.001")

# 8) flow and cascade arithmetic from the deposited data
flow = json.load(open(os.path.join(DATA, "flow.json"), encoding="utf-8"))
if "rule_excluded_total" in flow:
    net_excl = flow["rule_excluded_total"] - flow["recall_recovered"] + flow["llm_excluded_total"]
    if not (flow["included"] + net_excl == flow["unique_records"] == 6590):
        issues.append("flow arithmetic (two-stage)")
    if not (flow["included"] == 1499 and flow["check_sum"] == flow["unique_records"] == 6590):
        issues.append("flow check_sum")
else:
    excl_sum = (flow["excluded_no_abstract"] + flow["excluded_no_sers_term"] +
                flow["excluded_no_disease_system"] + flow["excluded_food_water_environment"] +
                flow["excluded_preprint"] + flow["excluded_nonresearch"] + flow["excluded_non_sers"] +
                flow["excluded_nonhuman_application"] + flow["excluded_protocol"])
    if not (flow["included"] + excl_sum == flow["unique_records"] == 6590):
        issues.append("flow arithmetic")
    if not (flow["included"] == 1499 and flow["check_sum"] == flow["unique_records"] == 6590):
        issues.append("flow check_sum")
corpus = pd.read_csv(os.path.join(DATA, "corpus.csv"), keep_default_na=False)
prim = corpus[corpus.intent != "review"]
diag = prim[prim.intent == "diagnostic"]
sr = json.load(open(os.path.join(DATA, "screening_review.json"), encoding="utf-8"))
casc = diag[(~diag.id.astype(str).isin(sr.get("cascade_manual_exclude", []))) &
            diag.clinical_specimen.astype(bool) & diag.metric_reported.astype(bool) &
            diag.reference_standard.astype(bool) & diag.validation_any.astype(bool)]
if not (len(prim) == 1354 and len(corpus) == 1499 and len(casc) == 14 and len(diag) == 1129):
    issues.append(f"corpus/cascade arithmetic (primary={len(prim)}, corpus={len(corpus)}, cascade={len(casc)})")
ext = diag[diag.validation_external.astype(bool) &
           ~diag.id.astype(str).isin(sr.get("external_validation_manual_exclude", []))]
if not (len(ext) == 22):
    issues.append(f"external validation count ({len(ext)})")
if (prim.validation_external.astype(bool) & ~prim.validation_any.astype(bool)).any():
    issues.append("external validation not subset of any validation")
print("flow/cascade:", {"corpus": len(corpus), "primary": len(prim), "diagnostic": len(diag),
                        "cascade": len(casc), "external": len(ext),
                        "flow_sum": flow["included"] + (net_excl if "rule_excluded_total" in flow else excl_sum)})

print("\n=== ISSUES:", issues or "none ===")
