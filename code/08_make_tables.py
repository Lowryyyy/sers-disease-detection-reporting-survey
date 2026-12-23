# -*- coding: utf-8 -*-
"""
08_make_tables.py
Generate the manuscript tables (Table 1-6) from the analysis outputs.
Writes manuscript/08_tables.md, which is appended (after references) for the
DOCX builder to extract.

Usage: python 08_make_tables.py
"""
import json
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "manuscript", "parts", "08_tables.md")


def pct(v, d):
    return f"{v / d * 100:.1f}" if d else "—"


def main():
    d = {}
    for k, f in [("dis", "table1_disease.csv"), ("fmt", "table2_format.csv"),
                 ("integ", "table2b_integration.csv"), ("elem", "table2c_elements.csv"),
                 ("rep", "table3_reporting_by_format.csv"), ("casc", "table4_cascade.csv")]:
        d[k] = pd.read_csv(os.path.join(DATA, f))
    summ = json.load(open(os.path.join(DATA, "analysis_summary.json"), encoding="utf-8"))
    corpus = pd.read_csv(os.path.join(DATA, "corpus.csv"), dtype={"id": str})
    primary = corpus[corpus.intent != "review"]
    n_primary = len(primary)
    n_all = len(corpus)
    el = summ["elements"]

    blocks = []

    # ---------------- Table 1 ----------------
    t = [f"**Table 1.** Composition of the corpus by disease system (all {n_all:,} records).\n",
         "| Disease system | Studies (n) | Share of corpus (%) | Human clinical specimen (%) | Machine learning (%) | Reviews (%) | Median year |",
         "|---|---|---|---|---|---|---|"]
    for _, r in d["dis"].iterrows():
        t.append(f"| {r.disease_system} | {int(r.n):,} | {r['share_%']:.1f} | {r['clinical_specimen_%']:.1f} | "
                 f"{r['ML_%']:.1f} | {r['reviews_%']:.1f} | {int(r.median_year)} |")
    t.append(f"| **All studies** | **{n_all:,}** | **100.0** | **{corpus.clinical_specimen.mean()*100:.1f}** | "
             f"**{corpus.uses_AI.mean()*100:.1f}** | **{(corpus.intent=='review').mean()*100:.1f}** | **{int(corpus.first_pub_year.median())}** |")
    n_recovered = int((corpus.screening_source == "recall").sum()) if "screening_source" in corpus.columns else 0
    t.append(f"\n| Note: percentages of human clinical specimen and machine learning are within-row shares computed on all records (reviews included); the primary-only uptake trends in Figure 2d use primary studies as the denominator. Human clinical specimen includes tissue, blood/serum/plasma, exosomes, saliva, urine and other biofluids, and requires human context (animal-model studies named as such in the title are excluded; Section 3.2). 'Other clinical' comprises recovered clinical applications without one of the nine organ/disease systems (mainly therapeutic drug monitoring, toxicology and reproductive/obstetric diagnostics). Shares may not sum to 100.0 because of rounding. The corpus was obtained by rule-based screening followed by LLM eligibility adjudication and recall screening (Section 3.1); {n_recovered} records were recovered from rule-based exclusions. | | | | | | |")
    blocks.append("\n".join(t))

    # ---------------- Table 2 ----------------
    t = [f"**Table 2.** Assay formats, integration and recognition elements among primary SERS studies (n = {n_primary:,}).\n",
         "| Category | Group | Studies (n) | Share (%) | Base |",
         "|---|---|---|---|---|"]
    for _, r in d["fmt"].iterrows():
        lab = {"labeled": "Labelled", "label-free": "Label-free", "mixed": "Mixed (both)", "undetermined": "Not stated"}[r.recognition_format]
        t.append(f"| Recognition format | {lab} | {int(r.n):,} | {r['share_%']:.1f} | {n_primary:,} primary studies |")
    for _, r in d["integ"].iterrows():
        lab = {"none": "Neither", "lfa": "Lateral-flow strip", "microfluidic": "Microfluidic"}[r.integration_format]
        t.append(f"| Integration | {lab} | {int(r.n):,} | {r['share_%']:.1f} | {n_primary:,} primary studies |")
    lab_e = {"antibody": "Antibody", "aptamer": "Aptamer", "peptide": "Peptide", "dna": "DNA probe", "mip": "MIP"}
    for _, r in d["elem"].iterrows():
        t.append(f"| Recognition element | {lab_e[r.element]} | {int(r.n):,} | {r['share_%']:.1f} | {el['labelled_or_integrated_n']} labelled/integrated |")
    t.append(f"| Recognition element | None stated | {el['none_stated']:,} | {el['none_stated']/el['labelled_or_integrated_n']*100:.1f} | {el['labelled_or_integrated_n']} labelled/integrated |")
    t.append(f"| Recognition element | Enzyme/nanozyme signal amplification | {el['enzyme_signal_amplification']:,} | {el['enzyme_signal_amplification']/el['labelled_or_integrated_n']*100:.1f} | {el['labelled_or_integrated_n']} labelled/integrated |")
    apt1 = el["aptamer_first"]; ab1 = el["antibody_first"]
    t.append(f"\n| Note: recognition elements are multi-label counts of stated elements (a study may mention more than one; {el['both_aptamer_antibody']} studies mention both aptamer and antibody). Under a single-element rule with aptamer checked first, {apt1.get('aptamer',0)} studies were assigned to aptamer and {apt1.get('antibody',0)} to antibody; with antibody checked first, {ab1.get('aptamer',0)} to aptamer and {ab1.get('antibody',0)} to antibody. Element counts are lower bounds because keyword coding misses implicit statements; coders identified additional DNA probes and antibodies (Section 3.3; Supplementary Table S2). | | | | |")
    blocks.append("\n".join(t))

    # ---------------- Table 3 ----------------
    rep = d["rep"].set_index("recognition_format")
    items = [("metric_reported", "Discrimination metric reported"),
             ("lod_reported", "Limit of detection reported"),
             ("validation_any", "Any validation design described"),
             ("validation_external", "External validation described"),
             ("validation_internal", "Internal validation described"),
             ("reference_standard", "Reference standard described"),
             ("internal_standard", "Internal standard used"),
             ("rsd_reported", "RSD / reproducibility reported"),
             ("ci_reported", "Confidence interval reported"),
             ("blinded", "Blinding described"),
             ("preprocessing_reported", "Preprocessing pipeline described"),
             ("sample_size_mentioned", "Sample size mentioned")]
    diag_summ = summ["reporting_diagnostic"]
    t = [f"**Table 3.** Abstract-level reporting items among primary SERS studies, overall (all primary and diagnostic-intent) and by recognition format (%).\n",
         f"| Reporting item | All primary (n = {n_primary:,}) | Diagnostic-intent (n = {diag_summ['n']:,}) | Labelled (n = {int(rep.loc['labeled','n']):,}) | Label-free (n = {int(rep.loc['label-free','n']):,}) | Mixed (n = {int(rep.loc['mixed','n']):,}) | Not stated (n = {int(rep.loc['undetermined','n']):,}) |",
         "|---|---|---|---|---|---|---|"]
    for key, lab in items:
        ov = summ["reporting_primary"][key + "_%"]
        cnt = summ["reporting_primary"][key]
        row = [f"{lab}", f"{ov:.1f} ({cnt})", f"{diag_summ[key+'_%']:.1f}", f"{rep.loc['labeled', key+'_%']:.1f}",
               f"{rep.loc['label-free', key+'_%']:.1f}", f"{rep.loc['mixed', key+'_%']:.1f}",
               f"{rep.loc['undetermined', key+'_%']:.1f}"]
        t.append("| " + " | ".join(row) + " |")
    t.append("\n| Note: values are percentages of studies in each column (counts in parentheses for the all-primary column), based on rule-based coding from titles and abstracts; absence of an item does not imply that it is absent from the full paper (see Table 5). Rule–coder agreement was high for limit of detection (κ 0.88–0.90), validation design (0.60–0.70), internal standard (0.79), RSD (0.77), blinding and confidence interval (1.00), but low-to-moderate for discrimination metric (0.58–0.61), reference standard (0.31–0.35), preprocessing (0.21), sample size (0.28) and clinical specimen (0.46); where coders disagreed with rules, coder-based rates were generally lower (Section 4.2; Supplementary Table S2). The full-text comparison covers all 12 items. | | | | | | |")
    blocks.append("\n".join(t))

    # ---------------- Table 4 ----------------
    t = ["**Table 4.** The reporting cascade for diagnostic-intent primary SERS studies: each stage is a strict subset of the stage above.\n",
         "| Stage | Studies (n) | Share of diagnostic-intent primary studies (%) | Share of previous stage (%) | Share of all primary studies (%) |",
         "|---|---|---|---|---|"]
    for _, r in d["casc"].iterrows():
        prev = "—" if pd.isna(r["%_of_previous"]) else f"{r['%_of_previous']:.1f}"
        t.append(f"| {r.stage.replace('+ ', '')} | {int(r.n):,} | {r['%_of_primary']:.1f} | {prev} | {r['%_of_all_primary']:.1f} |")
    ext = summ["external_validation"]
    t.append(f"| External validation (reported separately) | {ext['n']} | {ext['pct']:.1f} | — | {ext['n']/n_primary*100:.1f} |")
    n_final = int(d["casc"].n.iloc[-1])
    t.append(f"\n| Note: every stage adds one requirement to the preceding stage, so the counts are necessarily non-increasing. The final row is not part of the strict cascade. The cascade population is the {int(d['casc'].n.iloc[0]):,} diagnostic-intent primary studies; animal-model studies named in the title and two study protocols were excluded (Section 3.3). The {n_final} studies meeting all four criteria represent {d['casc']['%_of_primary'].iloc[-1]:.1f}% of diagnostic-intent primary studies, {d['casc']['%_of_all_primary'].iloc[-1]:.1f}% of all primary studies and {n_final/n_all*100:.1f}% of the {n_all:,} corpus records. External validation was manually adjudicated: of {ext['raw_diagnostic_n']} diagnostic-intent records flagged by the rule, {ext['n']} remained after excluding one animal-model study, one in-vitro species study and one record stating that external validation is still required; {ext['primary_n']} of all primary studies were rule-flagged ({ext['primary_pct']:.1f}%). | | | | |")
    blocks.append("\n".join(t))

    # ---------------- Table 5 ----------------
    fp = os.path.join(DATA, "fulltext_comparison.csv")
    if os.path.exists(fp):
        ft = pd.read_csv(fp)
        fts = json.load(open(os.path.join(DATA, "fulltext_summary.json"), encoding="utf-8"))
        names = {"metric_reported": "Discrimination metric", "lod_reported": "Limit of detection",
                 "validation_any": "Any validation design", "validation_external": "External validation",
                 "validation_internal": "Internal validation",
                 "reference_standard": "Reference standard", "internal_standard": "Internal standard",
                 "rsd_reported": "RSD / reproducibility", "ci_reported": "Confidence interval",
                 "blinded": "Blinding", "preprocessing_reported": "Preprocessing pipeline",
                 "sample_size_mentioned": "Sample size"}
        samp_note = (f"census of all {fts['retrieved']} open-access primary studies"
                     if fts["sampled"] == fts["retrieved"] else
                     f"n = {fts['retrieved']} retrieved of {fts['sampled']} sampled")
        t = [f"**Table 5.** Abstract versus full-text reporting in the same open-access primary studies ({samp_note}).\n",
             "| Reporting item | Abstract (%) | Full text (%) | Difference (percentage points) | Discordant pairs (abstract only / full text only) | McNemar p |",
             "|---|---|---|---|---|---|"]
        for _, r in ft.iterrows():
            diff = r["fulltext_%"] - r["abstract_%"]
            pdisp = "<0.001" if r["mcnemar_p"] < 0.001 else f"{r['mcnemar_p']:.3f}"
            t.append(f"| {names.get(r['item'], r['item'])} | {r['abstract_%']:.1f} | {r['fulltext_%']:.1f} | "
                     f"{diff:+.1f} | {int(r['abstract_only'])} / {int(r['fulltext_only'])} | {pdisp} |")
        t.append("\n| Note: the same 12 reporting-item detectors were applied to each paper's abstract and full text. Exact two-sided McNemar tests compare paired proportions; p < 0.001 is shown as <0.001. n = "
                 f"{fts['retrieved']} papers with retrieved full text. | | | | | |")
        blocks.append("\n".join(t))

    # ---------------- Table 6 (authored framework) ----------------
    rows = [
        ("A1", "Substrate identity and batch",
         "Plasmonic material, nanostructure and fabrication route; batch/lot traceability.",
         "Material and geometry (or synthesis protocol); batch/lot; if an enhancement factor is claimed, its definition and measurement conditions.",
         "SERS substrates were Au nanorod arrays (batch 2026-03); enhancement factor, defined as …, was measured at 785 nm under … conditions.",
         "All SERS; GAP (section/parameter-level; no item numbers)"),
        ("A2", "Acquisition and calibration",
         "Excitation and collection parameters; wavenumber and intensity calibration.",
         "Excitation wavelength; laser power (and, where relevant, power density) at the sample; integration/accumulation time; spectrometer and detector; wavenumber calibration (e.g., Si 520.7 cm⁻¹); intensity-response correction.",
         "Spectra were acquired at 785 nm, 5 mW, 3 × 10 s; wavenumbers were calibrated with Si and intensities corrected against a standard lamp.",
         "All SERS; GAP §2/§4; Eurachem QAC 2026 §11/§22/§23; STARD 10a (context)"),
        ("A3", "Limit of detection and linear range",
         "Concentration at which the analyte can be reliably detected, and the interval of quantitative response.",
         "LOD definition (e.g., 3σ of blank), matrix (buffer vs clinical matrix), n; linear range, calibration model and R².",
         "In serum, the LOD was 0.1 ng/mL (3σ, n = 10) and the linear range was 0.5–100 ng/mL (R² = 0.99).",
         "Labelled and quantitative label-free; ICH Q2(R2) §2.3/§3.2; Eurachem MV §5.3–5.4"),
        ("A4", "Repeatability and reproducibility",
         "Within-run and between-run variation of the SERS signal or result.",
         "Intra-assay (spot-to-spot), inter-assay and batch-to-batch RSD; number of spots, substrates, batches and spectra.",
         "Spot-to-spot RSD was 6.8% (n = 20) and batch-to-batch RSD 11.2% (3 batches).",
         "All quantitative SERS; GAP §4; ICH Q2(R2) §3.3.2; Eurachem MV §5.7"),
        ("A5", "Internal standard or referencing",
         "Method used to correct intensity variation and make quantification comparable.",
         "Identity of the internal standard or reference peak (or a statement that intensities are not quantitative); peak/area ratio used; RSD of the ratio.",
         "Peak intensities were normalised to the 1330 cm⁻¹ internal-standard band; the ratio RSD was 7.5%.",
         "Labelled and quantitative label-free; GAP §4; Eurachem MV §5.2.3 (secondary)"),
        ("A6", "Selectivity, matrix effects and recovery",
         "Ability to distinguish the target from interferents and recover it from the intended matrix.",
         "Interferents tested; matrix dilution; spike-recovery range; cross-reactivity with structural analogues.",
         "Cross-reactivity was tested against five analogues; spike recovery in 5-fold diluted serum was 92–108%.",
         "All assays (essential for labelled and lateral-flow assays; qualitative discovery studies should state not applicable); GAP §4; ICH Q2(R2) §3.1; Eurachem MV §5.1/§5.2.3/§5.6"),
        ("C1", "Cohort and specimen description",
         "Who was studied and how specimens were obtained, stored and handled.",
         "n, recruitment setting, inclusion/exclusion criteria, disease stage/severity, prevalence, specimen type and storage, study period.",
         "We enrolled 120 participants (40 early-stage cancer, 40 benign, 40 healthy); serum was stored at −80 °C for ≤6 months.",
         "All clinical studies; STARD 2015 (3, 5–9); Eurachem QAC 2026 §18–19; QUADAS-2 domain 1; PROBAST 1.1–1.2; CLAIM 7, 8, 35, 36"),
        ("C2", "Reference standard and blinding",
         "The truth standard against which the SERS result was compared, and whether assessment was blinded.",
         "Reference standard (e.g., histopathology, PCR, clinical criteria), its certainty, and blinding of readers/analysts.",
         "Histopathological diagnosis by two pathologists was the reference standard; spectral analysis was blinded to diagnosis.",
         "Diagnostic accuracy studies; STARD 2015 (10b, 11, 12a, 13a/13b); TRIPOD+AI 8a/8b; QUADAS-2 domains 2–3; PROBAST 2.2, 3.1–3.6; CLAIM 14–18"),
        ("C3", "Patient-level data partitioning",
         "How data were split for model development and evaluation, ensuring independence between sets.",
         "Unit of splitting (patient, specimen, spectrum); split proportions; statement that preprocessing and feature selection were fitted on training data only.",
         "Data were split by patient (70:15:15); normalisation and feature selection used the training set only.",
         "Studies fitting a classifier; TRIPOD+AI 7, 10, 11, 12a, 12c; CLAIM 19–21; PROBAST 4.2–4.5; STARD-AI 15b, 25, 29"),
        ("C4", "Independent or external validation",
         "Evaluation of the model or assay in data not used for development.",
         "Type of validation (held-out, independent cohort, external cohort, prospective, multicentre); site and period; n.",
         "The model was externally validated in an independent cohort from a second hospital (n = 200).",
         "All clinical diagnostic studies; TRIPOD+AI 5a, 12a, 12g, 16, 23a; CLAIM 32–33; STARD-AI 15b, 29; PROBAST step 2/domain 4 (appraisal)"),
        ("C5", "Performance metrics with uncertainty",
         "Diagnostic or predictive performance, expressed with uncertainty at a prespecified threshold.",
         "Sensitivity, specificity, AUC (or accuracy) with 95% CI; sample size; threshold and whether prespecified; calibration for prediction models.",
         "At the prespecified threshold, sensitivity was 91.2% (95% CI 84.5–95.6) and specificity 92.0% (85.8–96.0); AUC 0.95 (0.92–0.98).",
         "Diagnostic/prediction studies; STARD 2015 (12a, 14, 17); TRIPOD+AI 12e, 15; CLAIM 28, 29, 37, 38; STARD-AI; PROBAST 4 (appraisal)"),
        ("C6", "Transparency and reproducibility",
         "Sufficient reporting of flow, exclusions, protocol and materials to reproduce the study.",
         "Participant flow and exclusions; protocol/pre-registration (or statement none); data and code availability, or the access route and restrictions.",
         "Participant flow is shown in Figure S1; de-identified data and analysis code are available at https://github.com/… .",
         "All studies; STARD 2015 (19, 26, 28–30); TRIPOD+AI 17, 18a–f; CLAIM 34–35, 42–43; STARD-AI 6, 24, 36–40; Eurachem QAC 2026 §25/§31"),
    ]
    t = ["**Table 6.** A proposed minimum reporting framework for SERS biosensor studies: analytical validation (A1–A6) and clinical validation (C1–C6). Example sentences are illustrative templates; LFA = lateral-flow assay; items that do not apply should be marked not applicable with a reason.\n",
         "| Code | Item | Definition | Minimum acceptable information | Example sentence | Applies to; maps to |",
         "|---|---|---|---|---|---|"]
    for r in rows:
        t.append("| " + " | ".join(r) + " |")
    t.append("\n| Note: A = analytical validation; C = clinical validation. Items that do not apply should be marked \"not applicable\" with a reason rather than omitted. Mapping indicates the principal existing guidance: GAP (Bell et al., 2020; section/parameter-level, no item numbers); ICH Q2(R2) (2023); Eurachem guides (QAC 2026; MV 2025); STARD 2015; TRIPOD+AI (2024); STARD-AI (2025); QUADAS-2 (2011) and PROBAST (2019) are appraisal tools, not reporting checklists, and map to the constructs in C1–C5; CLAIM (2020, 2024) is imaging-specific and applied analogically to SERS spectra. | | | | | |")
    blocks.append("\n".join(t))

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n\n".join(blocks) + "\n")
    print("tables written:", OUT)


if __name__ == "__main__":
    main()
