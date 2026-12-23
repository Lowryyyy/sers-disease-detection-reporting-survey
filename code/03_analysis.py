# -*- coding: utf-8 -*-
"""
03_analysis.py
Descriptive analyses of the SERS disease-detection corpus (2023-2026).
Writes analysis tables (CSV) and a summary JSON used by the manuscript and figures.

Usage: python 03_analysis.py
"""
import json
import os
import re

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")

DIS_ORDER = ["Oncology", "Infectious", "Neuro/psychiatric", "Metabolic/endocrine",
             "Other clinical", "Cardiovascular", "Hepatic/renal",
             "Inflammatory/autoimmune", "Oral/dermal/wound", "Ophthalmic"]
SPEC_ORDER = ["tissue", "blood", "exosome/EV", "saliva", "urine", "other biofluid",
              "cells", "microbial culture", "food/water/environment", "not stated"]

FORMAT_ORDER = ["labeled", "label-free", "mixed", "undetermined"]
INTEG_ORDER = ["none", "lfa", "microfluidic"]

REPORT_COLS = ["metric_reported", "lod_reported", "validation_any", "validation_external",
               "validation_internal", "reference_standard", "internal_standard",
               "rsd_reported", "blinded", "ci_reported", "preprocessing_reported",
               "sample_size_mentioned"]


def pct(a, b):
    return round(100.0 * a / b, 1) if b else np.nan


def venue_group(j):
    """Four broad venue categories: three journal groups plus 'No journal metadata'
    (preprints and records without journal indexing), which are never silently
    folded into the materials group."""
    j = str(j or "").strip().lower()
    if j in ("", "nan", "none"):
        return "No journal metadata"
    if any(k in j for k in ["clinical", "medicine", "medical", "oncol", "cancer", "diagnos",
                            "theranostics", "biomed", "health", "infect", "immunol", "disease",
                            "transplant", "cell rep med", "front med", "transl med", "lancet"]):
        return "Clinical/medical"
    if any(k in j for k in ["spectrosc", "raman", "photon", "optic", "laser", "biophoton",
                            "anal", "talanta", "microchim", "mikrochim", "biosens", "acs sens",
                            "sensor", "actuator", "lab chip", "chromatog", "electrophoresis",
                            "bioanal", "electroanal", "microchem", "chemistry letters", "chem lett"]):
        return "Analytical/spectroscopy"
    return "Materials/nano/multidisciplinary"


def main():
    df = pd.read_csv(os.path.join(DATA, "corpus.csv"))
    flow = json.load(open(os.path.join(DATA, "flow.json"), encoding="utf-8"))
    if "first_pub_year" not in df.columns:
        df["first_pub_year"] = df["year"]
    df["first_pub_year"] = pd.to_numeric(df["first_pub_year"], errors="coerce")
    n = len(df)
    out = {"n": int(n), "flow": flow}

    primary = df[df.intent != "review"].copy()
    reviews = df[df.intent == "review"]
    diag = primary[primary.intent == "diagnostic"]
    out["counts"] = {
        "total": int(n), "primary": int(len(primary)),
        "diagnostic_primary": int(len(diag)), "other_primary": int((primary.intent == "other").sum()),
        "reviews": int(len(reviews)),
        "clinical_specimen_primary": int(primary.clinical_specimen.sum()),
        "clinical_specimen_all": int(df.clinical_specimen.sum()),
        "uses_AI_primary": int(primary.uses_AI.sum()),
    }

    # ---------- Table 1: disease systems ----------
    rows = []
    for d in DIS_ORDER:
        sub = df[df.disease_system == d]
        if len(sub) == 0:
            continue
        rows.append({
            "disease_system": d, "n": len(sub), "share_%": pct(len(sub), n),
            "clinical_specimen_%": pct(sub.clinical_specimen.sum(), len(sub)),
            "ML_%": pct(sub.uses_AI.sum(), len(sub)),
            "median_year": float(sub.first_pub_year.median()),
            "reviews_%": pct((sub.intent == "review").sum(), len(sub)),
        })
    t_disease = pd.DataFrame(rows)
    t_disease.to_csv(os.path.join(DATA, "table1_disease.csv"), index=False)

    # ---------- Table 2: assay formats and elements (primary SERS studies) ----------
    rows = []
    for f in FORMAT_ORDER:
        sub = primary[primary.recognition_format == f]
        rows.append({"recognition_format": f, "n": len(sub), "share_%": pct(len(sub), len(primary)),
                     "clinical_specimen_%": pct(sub.clinical_specimen.sum(), len(sub)),
                     "ML_%": pct(sub.uses_AI.sum(), len(sub)),
                     "disease_top": sub.disease_system.value_counts().idxmax() if len(sub) else ""})
    t_format = pd.DataFrame(rows)
    t_format.to_csv(os.path.join(DATA, "table2_format.csv"), index=False)

    integ_rows = []
    for g in INTEG_ORDER:
        sub = primary[primary.integration_format == g]
        integ_rows.append({"integration_format": g, "n": len(sub), "share_%": pct(len(sub), len(primary))})
    t_integ = pd.DataFrame(integ_rows)
    t_integ.to_csv(os.path.join(DATA, "table2b_integration.csv"), index=False)

    labelled_or_integrated = primary[(primary.recognition_format.isin(["labeled", "mixed"])) |
                                     (primary.integration_format != "none")]
    elements = ["element_aptamer", "element_antibody", "element_peptide", "element_dna",
                "element_mip"]
    elem_rows = []
    for e in elements:
        c = int(labelled_or_integrated[e].sum())
        elem_rows.append({"element": e.replace("element_", ""), "n": c,
                          "share_%": pct(c, len(labelled_or_integrated))})
    t_elem = pd.DataFrame(elem_rows)
    t_elem.to_csv(os.path.join(DATA, "table2c_elements.csv"), index=False)

    # primary element (order-dependent) vs reversed precedence; co-mentions
    co = labelled_or_integrated
    out["elements"] = {
        "labelled_or_integrated_n": int(len(co)),
        "any_stated": int(co.element_any.sum()),
        "none_stated": int((~co.element_any).sum()),
        "aptamer_only": int((co.element_aptamer & ~co.element_antibody).sum()),
        "antibody_only": int((co.element_antibody & ~co.element_aptamer).sum()),
        "both_aptamer_antibody": int((co.element_aptamer & co.element_antibody).sum()),
        "enzyme_signal_amplification": int(co.signal_amplification_enzyme.sum()),
    }
    # primary-element coding under two precedence orders
    for order_name, col in [("aptamer_first", "recognition_element"),
                            ("antibody_first", "recognition_element_reversed")]:
        vc = co[col].value_counts().to_dict()
        out["elements"][order_name] = {str(k): int(v) for k, v in vc.items()}

    # ---------- Table 3: abstract-level reporting (primary studies) ----------
    diagnostic = primary[primary.intent == "diagnostic"].copy()
    rep_rows = []
    for f in FORMAT_ORDER:
        sub = primary[primary.recognition_format == f]
        r = {"recognition_format": f, "n": len(sub)}
        for c in REPORT_COLS:
            r[c + "_%"] = pct(sub[c].sum(), len(sub))
        rep_rows.append(r)
    t_rep_format = pd.DataFrame(rep_rows)
    t_rep_format.to_csv(os.path.join(DATA, "table3_reporting_by_format.csv"), index=False)

    overall = {"n": len(primary)}
    for c in REPORT_COLS:
        overall[c] = int(primary[c].sum())
        overall[c + "_%"] = pct(primary[c].sum(), len(primary))
    out["reporting_primary"] = overall
    diag_overall = {"n": len(diagnostic)}
    for c in REPORT_COLS:
        diag_overall[c] = int(diagnostic[c].sum())
        diag_overall[c + "_%"] = pct(diagnostic[c].sum(), len(diagnostic))
    out["reporting_diagnostic"] = diag_overall
    drep_rows = []
    for f in FORMAT_ORDER:
        sub = diagnostic[diagnostic.recognition_format == f]
        r = {"recognition_format": f, "n": len(sub)}
        for c in REPORT_COLS:
            r[c + "_%"] = pct(sub[c].sum(), len(sub))
        drep_rows.append(r)
    pd.DataFrame(drep_rows).to_csv(os.path.join(DATA, "table3d_reporting_by_format_diagnostic.csv"), index=False)

    # integration groups reporting
    int_rep = []
    for g in INTEG_ORDER:
        sub = primary[primary.integration_format == g]
        r = {"integration_format": g, "n": len(sub)}
        for c in REPORT_COLS:
            r[c + "_%"] = pct(sub[c].sum(), len(sub))
        int_rep.append(r)
    pd.DataFrame(int_rep).to_csv(os.path.join(DATA, "table3b_reporting_by_integration.csv"), index=False)

    # ---------- Table 4: reporting cascade (strict subsets, diagnostic-intent primary studies) ----------
    sr = json.load(open(os.path.join(DATA, "screening_review.json"), encoding="utf-8"))
    casc_excl = set(sr.get("cascade_manual_exclude", []))
    base = diagnostic[~diagnostic.id.astype(str).isin(casc_excl)].copy()
    s1 = base
    s2 = s1[s1.clinical_specimen == True]  # noqa: E712
    s3 = s2[s2.metric_reported == True]  # noqa: E712
    s4 = s3[s3.reference_standard == True]  # noqa: E712
    s5 = s4[s4.validation_any == True]  # noqa: E712
    cascade = [
        ("Diagnostic-intent primary studies", len(s1)),
        ("+ human clinical specimen", len(s2)),
        ("+ discrimination metric reported", len(s3)),
        ("+ reference standard described", len(s4)),
        ("+ validation design described", len(s5)),
    ]
    casc = pd.DataFrame(cascade, columns=["stage", "n"])
    casc["%_of_primary"] = (casc.n / len(s1) * 100).round(1)
    casc["%_of_previous"] = (casc.n / casc.n.shift(1) * 100).round(1)
    casc["%_of_all_primary"] = (casc.n / len(primary) * 100).round(1)
    casc.to_csv(os.path.join(DATA, "table4_cascade.csv"), index=False)
    out["cascade"] = cascade
    out["cascade_definition"] = {"population": "diagnostic-intent primary studies", "base_n": int(len(s1)),
                                 "manual_excluded": sorted(casc_excl)}

    # external validation among diagnostic-intent primary studies (manual adjudication)
    ext_excl = set(sr.get("external_validation_manual_exclude", []))
    ext_pool = diagnostic[~diagnostic.id.astype(str).isin(casc_excl | ext_excl)]
    out["external_validation"] = {
        "population": "diagnostic-intent primary studies",
        "population_n": int(len(diagnostic)),
        "n": int(ext_pool.validation_external.sum()),
        "pct": pct(ext_pool.validation_external.sum(), len(diagnostic)),
        "primary_n": int(primary.validation_external.sum()),
        "primary_pct": pct(primary.validation_external.sum(), len(primary)),
        "raw_diagnostic_n": int(diagnostic.validation_external.sum()),
        "manual_excluded": sorted(ext_excl),
    }
    out["clinical_flag"] = {
        "primary_n": int(primary.clinical_specimen.sum()),
        "primary_pct": pct(primary.clinical_specimen.sum(), len(primary)),
        "diagnostic_n": int(diagnostic.clinical_specimen.sum()),
        "diagnostic_pct": pct(diagnostic.clinical_specimen.sum(), len(diagnostic)),
        "animal_terms_among_flagged": int((primary.animal_model & primary.clinical_specimen).sum()),
    }
    out["venues"] = {
        "top_primary": {str(k): int(v) for k, v in primary.journal.value_counts().head(6).items()},
        "top_all": {str(k): int(v) for k, v in df.journal.value_counts().head(6).items()},
        "no_journal_primary": int(primary.journal.astype(str).str.strip().isin(["", "nan", "None"]).sum()),
        "no_journal_all": int(df.journal.astype(str).str.strip().isin(["", "nan", "None"]).sum()),
    }

    # ---------- disease x format matrix (primary studies only, n = 2,018) ----------
    mat = pd.crosstab(primary.disease_system, primary.recognition_format)
    mat = mat.reindex(index=[d for d in DIS_ORDER if d in mat.index],
                      columns=[f for f in FORMAT_ORDER if f in mat.columns]).fillna(0).astype(int)
    mat.to_csv(os.path.join(DATA, "matrix_disease_format.csv"))

    # disease x specimen
    spec_rows = []
    for d in DIS_ORDER:
        sub = df[df.disease_system == d]
        if not len(sub):
            continue
        row = {"disease_system": d, "n": len(sub)}
        for s in SPEC_ORDER:
            row[s] = int((sub.specimen_primary == s).sum())
        spec_rows.append(row)
    pd.DataFrame(spec_rows).to_csv(os.path.join(DATA, "matrix_disease_specimen.csv"), index=False)

    # ---------- yearly ----------
    yearly = df.groupby(["first_pub_year", "intent"]).size().unstack(fill_value=0)
    yearly["total"] = yearly.sum(axis=1)
    yearly.to_csv(os.path.join(DATA, "yearly_counts.csv"))
    out["yearly"] = {str(int(k)): int(v) for k, v in yearly["total"].items()}

    # ---------- format by year ----------
    fmt_year = pd.crosstab(primary.first_pub_year, primary.recognition_format, normalize="index") * 100
    fmt_year.round(1).to_csv(os.path.join(DATA, "format_by_year.csv"))

    # ---------- ML and clinical specimen by year ----------
    uptake = primary.groupby("first_pub_year").agg(n=("id", "size"), clinical=("clinical_specimen", "sum"),
                                                    ml=("uses_AI", "sum"))
    uptake["clinical_%"] = (uptake.clinical / uptake.n * 100).round(1)
    uptake["ml_%"] = (uptake.ml / uptake.n * 100).round(1)
    uptake.to_csv(os.path.join(DATA, "uptake_by_year.csv"))

    with open(os.path.join(DATA, "analysis_summary.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False, default=str)
    print(json.dumps({k: out[k] for k in ["n", "counts", "external_validation"]}, indent=2, ensure_ascii=False))
    print("\nCascade:\n", casc.to_string(index=False))
    print("\nReporting (primary):\n", {k: v for k, v in overall.items() if k.endswith('_%')})
    print("\nElements:", json.dumps(out["elements"], ensure_ascii=False))


if __name__ == "__main__":
    main()
