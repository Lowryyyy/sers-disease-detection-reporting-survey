# -*- coding: utf-8 -*-
"""
07_coding_agreement.py
Inter-coder agreement (Cohen's kappa) between two independent LLM-based coders
and the rule-based codebook labels, for the double-coded sample (n = 120).
Also derives a calibration of the rule-based 'undetermined' format group and
the element code (restricted to labelled/integrated records).

Usage: python 07_coding_agreement.py
Outputs: data/coding_agreement.csv, data/coding_agreement.json, data/coding_confusion_format.csv
"""
import json
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")

LABELS = ["recognition_format", "recognition_element", "intent", "validation_any", "lod_reported"]
VALID = {
    "recognition_format": {"labeled", "label-free", "mixed", "undetermined"},
    "recognition_element": {"antibody", "aptamer", "peptide", "DNA probe", "MIP", "enzyme", "none", "n/a"},
    "intent": {"review", "diagnostic", "other"},
    "validation_any": {"yes", "no"},
    "lod_reported": {"yes", "no"},
}


def kappa(a, b):
    cats = sorted(set(a) | set(b))
    n = len(a)
    if n == 0:
        return float("nan")
    po = sum(1 for x, y in zip(a, b) if x == y) / n
    pe = sum((sum(1 for x in a if x == c) / n) * (sum(1 for y in b if y == c) / n) for c in cats)
    if pe == 1:
        return 1.0
    return round((po - pe) / (1 - pe), 4)


def acc(a, b):
    return round(sum(x == y for x, y in zip(a, b)) / len(a) * 100, 1)


def main():
    A = pd.DataFrame(json.load(open(os.path.join(DATA, "coding_A.json"), encoding="utf-8")))
    B = pd.DataFrame(json.load(open(os.path.join(DATA, "coding_B.json"), encoding="utf-8")))
    R = pd.read_csv(os.path.join(DATA, "double_coding_rule_labels.csv"), dtype=str,
                    keep_default_na=False)
    for df in (A, B):
        df["id"] = df["id"].astype(str)
    for name, df in [("A", A), ("B", B)]:
        assert len(df) == 120 and df["id"].nunique() == 120, f"coder {name} incomplete"
        for lab, allowed in VALID.items():
            bad = set(df[lab].dropna().unique()) - allowed
            if bad:
                raise ValueError(f"coder {name} {lab}: invalid values {bad}")
    m = (R.rename(columns={l: l + "_R" for l in LABELS})
         .merge(A.rename(columns={l: l + "_A" for l in LABELS}), on="id")
         .merge(B.rename(columns={l: l + "_B" for l in LABELS}), on="id"))
    n_analysed = len(m)
    if n_analysed < 100:
        raise ValueError(f"too few double-coded records after re-screening: {n_analysed}")

    rows = []
    for lab in LABELS:
        a = m[lab + "_R"].astype(str); ca = m[lab + "_A"].astype(str); cb = m[lab + "_B"].astype(str)
        rows.append({"label": lab, "n": len(m),
                     "k_AB": kappa(list(ca), list(cb)), "agree_AB_%": acc(list(ca), list(cb)),
                     "k_rule_A": kappa(list(a), list(ca)), "k_rule_B": kappa(list(a), list(cb)),
                     "agree_rule_A_%": acc(list(a), list(ca)), "agree_rule_B_%": acc(list(a), list(cb))})
    out = pd.DataFrame(rows)

    # --- element agreement on the rule-applicable subset (rule codebook made element applicable:
    #     labelled, mixed or integrated assays; rule element != "n/a") ---
    app = m[m.recognition_element_R != "n/a"]
    union = m[(m.recognition_format_R.isin(["labeled", "mixed"])) |
              (m.recognition_format_A.isin(["labeled", "mixed"])) |
              (m.recognition_format_B.isin(["labeled", "mixed"]))]
    ea = [str(x) for x in app.recognition_element_R]
    eA = [str(x) for x in app.recognition_element_A]
    eB = [str(x) for x in app.recognition_element_B]
    elem_row = {"label": "recognition_element (rule-applicable subset)", "n": len(app),
                "k_AB": kappa(eA, eB), "agree_AB_%": acc(eA, eB),
                "k_rule_A": kappa(ea, eA), "k_rule_B": kappa(ea, eB),
                "agree_rule_A_%": acc(ea, eA), "agree_rule_B_%": acc(ea, eB)}
    out = pd.concat([out, pd.DataFrame([elem_row])], ignore_index=True)
    out.to_csv(os.path.join(DATA, "coding_agreement.csv"), index=False)

    # --- confusion: rule vs coder consensus (only when A == B; else 'discordant') ---
    cons = []
    for _, r in m.iterrows():
        cons.append(r.recognition_format_A if r.recognition_format_A == r.recognition_format_B else "discordant")
    m["consensus"] = cons
    ct = pd.crosstab(m["recognition_format_R"], m["consensus"])
    ct.to_csv(os.path.join(DATA, "coding_confusion_format.csv"))

    # --- calibration of the rule 'undetermined' group ---
    und = m[m.recognition_format_R == "undetermined"]
    cal = {}
    for coder, col in [("A", "recognition_format_A"), ("B", "recognition_format_B")]:
        vc = und[col].value_counts()
        cal[coder] = {str(k): int(v) for k, v in vc.items()}
    cal["n_rule_undetermined"] = int(len(und))
    cal["consensus"] = {str(k): int(v) for k, v in und["consensus"].value_counts().items()}

    # calibration factor: among rule-undetermined records, share that coders call label-free/labeled
    for coder, col in [("A", "recognition_format_A"), ("B", "recognition_format_B")]:
        cal[f"label_free_share_{coder}"] = round(
            (und[col] == "label-free").mean(), 3) if len(und) else None
        cal[f"labeled_share_{coder}"] = round(
            (und[col] == "labeled").mean(), 3) if len(und) else None

    # --- intent confusion ---
    ict = pd.crosstab(m["intent_R"], m["intent_A"])
    ict.to_csv(os.path.join(DATA, "coding_confusion_intent.csv"))

    summary = {"n_records": n_analysed, "n_sampled": 120, "labels": out.to_dict(orient="records"),
               "calibration_undetermined": cal,
               "element_subsets": {"rule_applicable": int(len(app)),
                                   "union_rule_or_coder": int(len(union))}}
    json.dump(summary, open(os.path.join(DATA, "coding_agreement.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print(out.to_string(index=False))
    print("\nFormat confusion (rule rows x consensus cols):\n", ct.to_string())
    print("\nCalibration of rule-undetermined (n=%d): %s" % (len(und), json.dumps(cal, ensure_ascii=False)))


if __name__ == "__main__":
    main()
