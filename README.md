# SERS biosensors for disease detection: reporting survey — data and code

This repository accompanies the manuscript **"The verifiability gap in SERS biosensors for disease detection: an audited survey of 1,499 studies and a minimum reporting framework"** (Analytical Methods, Critical Review, submitted). It contains the corpus, screening verdicts, codebook, analysis pipeline, figures and audit reports needed to regenerate the results.

## What the study is

A survey of **1,499 SERS records** (1,354 primary studies and 145 reviews; 1,129 primary studies with a diagnostic intent) first published between 1 January 2023 and 30 November 2026, retrieved from Europe PMC (search executed 20 December 2026; 6,590 unique records). Screening was two-stage: deterministic rules (disease lexicon repaired for keyword leakage) followed by large language model eligibility adjudication of the 1,973 candidates and recall screening of 1,469 cue-positive exclusions (176 recovered). Three independent audits of random samples estimated 98.5% precision and near-complete sensitivity; unscreened exclusions contained no eligible records among 189 audited (0%, 95% CI 0–2.0%). Titles/abstracts were coded with a deterministic rule-based codebook. Reliability was assessed on a fresh random sample of 120 records double-coded by two blinded LLM-based coders across all 16 coded fields (inter-coder κ = 0.89–1.00; rule–coder κ = 0.09–1.00 by field), replicated on an earlier independent coding round (n = 62 retained records). All 333 open-access primary studies were retrieved for a paired abstract-versus-full-text census (332 processed).

## Repository layout

```
code/                          analysis pipeline (Python 3.12)
data/                          corpus (1,499 records), excluded log, flow, LLM screening verdicts,
                               reliability outputs, tables, full-text and audit data
figures/                       Figures 1–7 (SVG, PDF, 600 dpi PNG, LZW TIFF)
figures/qa/                    figure QA reports (collision, alignment, PDF glyph audit)
manuscript/                    submitted manuscript (DOCX, Markdown) and Supplementary Material (Tables S1–S9)
docs/                          cover letter, response to previous reviews, supplementary
notes/                         reference verification, framework mapping, audit reports
CITATION.cff                   machine-readable citation
requirements.txt               Python dependencies
```

## Reproducing the analysis

```bash
python code/01_fetch_epmc.py          # Europe PMC retrieval (network)
python code/02_screen_annotate.py     # rule-based candidate corpus (1,973), flow, excluded log
python code/02b_journal_meta.py       # journal metadata
python code/18_finalize_corpus.py     # LLM eligibility + recall verdicts -> final corpus (1,499), flow
python code/03_analysis.py            # tables, matrices, cascade, summary JSON
python code/19_final_reliability.py   # fresh double coding E/F (n=120, 16 fields), kappa, calibration
python code/17_extended_analyses.py   # Wilson CIs, reporting score, audits, C/D replication
python code/04_fulltext.py --n 500 --seed 20261220  # full-text retrieval for OA primary studies (network)
python code/20_fetch_extra_fulltext.py              # complete the OA census + paired comparison
python code/08_make_tables.py         # manuscript Tables 1–6
python code/06_figures.py             # Figures 1–7
python code/09_assemble_manuscript.py # citation numbering and manuscript assembly
python code/10_build_docx.py          # submission DOCX
python code/11_audit.py               # structural/numerical audit (expects ISSUES: none)
python code/13_make_docs.py           # cover letter, response, Supplementary Material
python code/14_verify_references.py   # multi-source reference verification
python code/15_fix_reference_links.py # normalise links and metadata in refs_pool.json
python code/16_reference_link_audit.py # final link/citation audit (97 refs; problems 0)
```

LLM screening verdicts are in `data/llm_screen/` (14 eligibility batches + 11 recall batches, inputs and outputs); the two-stage flow is in `data/flow.json` and `data/llm_screening_manifest.json`. Double-coding inputs/outputs are `data/reliability_fresh_input.json`, `data/coding_E_fresh.json`, `data/coding_F_fresh.json`; earlier round `data/coding_C_expanded.json`, `data/coding_D_expanded.json`.

## Data notes

- **Flow**: 6,753 hits → 6,752 retrieved → 162 duplicates → 6,590 unique → 4,617 rule-excluded (no disease system 4,102; food/water/environment 314; preprints 58; non-SERS acronym 40; non-human 17; non-research 10; no abstract 69; no SERS term 5; protocol 2) → 1,973 candidates → 650 LLM-excluded → 1,323 + 176 recovered = **1,499 included**. Net excluded 5,091; 6,590 = 1,499 + 5,091.
- **Cascade** (diagnostic-intent primary, n = 1,129): 787 (69.7%) human clinical specimen → 341 (30.2%) discrimination metric → 90 (8.0%) reference standard → 14 (1.2%) validation design. External validation: 22 (1.9%) after manual adjudication; animal-model studies named in the title and two protocols excluded. Manual inspection confirmed the 14 cascade records.
- **Screening audits**: `notes/audit_included_verdicts.json`, `notes/audit2_included_verdicts.json`, `notes/audit2_excluded_verdicts.json`; summary in `data/extended_analyses.json`.
- **Reliability**: `data/reliability_fresh.json`, `data/coding_agreement.csv`; the fresh sample is `data/reliability_fresh_input.json`. Rule–coder κ was high for LOD (0.88–0.90), internal standard (0.79), RSD (0.77), validation design (0.60–0.70), blinding/CI (1.00), moderate for intent and metric, and low for clinical specimen (0.46), format (0.40–0.44), reference standard (0.31–0.35), sample size (0.28), preprocessing (0.21) and element (0.09–0.10); rule-based rates for over-counted items are upper bounds.
- **Full text**: 333 open-access primary studies, 332 processed (99.7%); 12 paired items, all exact McNemar p < 0.001; additional items (wavelength 84.3%, power 78.0%, integration 67.2%, linear range 46.1%, substrate 86.1%, data availability 34.6%, ethics 32.8%).
- **Screening rule**: `data/screening_review.json` records the earlier manual curation (non-SERS acronyms, non-human applications, protocols, external-validation exclusions); `data/llm_screened_verdicts.csv` and `data/recall_verdicts.csv` record the two-stage LLM decisions.
- **Excluded analyses**: journal-category (venue) stratification was removed because no standard taxonomy exists and heuristic grouping misclassified journals; only descriptive venue counts are reported.
- **Framework mapping**: `notes/framework_mapping.json` / `.md`; Supplementary Table S5 in the manuscript; verified against GAP, ICH Q2(R2), Eurachem MV 2025/QAC 2026, STARD 2015, TRIPOD+AI, STARD-AI, QUADAS-2, PROBAST and CLAIM 2024.

## Figure QA

- source preflight (`validate_figure.py`): 21 pass, 0 warn, 0 fail;
- rendered collision audit (`audit_figure_collisions.py`): PASS for all seven figures (0 fail, 0 warn);
- rendered PDF glyph floor (`audit_pdf_text.py --min-pt 5`): PASS for all seven figures;
- reports in `figures/qa/`.

## References

All 97 references were verified against Crossref, OpenAlex, Europe PMC and DOI/URL resolution; each has a resolvable link in the reference list, and all 97 are cited in first-appearance order. Evidence: `notes/ref_verification.*`, `notes/reference_links.csv`, `notes/reference_link_audit.md`.

## Citation

If you use these data or code, please cite the manuscript. A machine-readable citation is provided in `CITATION.cff`.
