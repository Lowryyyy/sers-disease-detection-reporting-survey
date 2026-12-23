# SERS disease-detection reporting survey — reproducibility package

> **Status: private during peer review.** This package contains the data, code and audit records underlying a manuscript that is under review. It is **not** for public release or redistribution until the manuscript is accepted. The manuscript itself, figures, cover letter and response to reviewers are **not** included here.

## Contents

```
code/                 Python pipeline (retrieval, screening, coding, reliability, full text, tables, figures)
data/                 corpus, screening verdicts, coding outputs, full-text data, derived tables, audit samples
codebook.md           rule-based codebook and coding definitions
CITATION.cff          citation metadata (replace with the published article upon acceptance)
requirements.txt      Python dependencies
LICENSE               MIT licence for code
```

## What the study is

A methodological survey of reporting in surface-enhanced Raman scattering (SERS) biosensors for disease detection, covering records first published 2023–2026 and retrieved from Europe PMC. The package contains the full pipeline used to screen records, code assay formats and reporting items, validate coding against independent blinded coders, audit the screening, and compare abstracts with full texts of open-access papers.

No manuscript text, figures, tables of results or conclusions are stored in this repository; those are submitted separately.

## Reproducing the analysis

```bash
python code/01_fetch_epmc.py          # Europe PMC retrieval (network access)
python code/02_screen_annotate.py     # rule-based candidate corpus
python code/02b_journal_meta.py       # journal metadata
python code/18_finalize_corpus.py     # apply LLM eligibility and recall verdicts; final corpus
python code/03_analysis.py            # analysis tables and summary JSON
python code/19_final_reliability.py   # double-coding agreement and calibration
python code/17_extended_analyses.py   # confidence intervals, reporting score, audit summaries
python code/04_fulltext.py --n 500 --seed 20261220   # full-text retrieval (network)
python code/20_fetch_extra_fulltext.py               # complete the open-access census
python code/08_make_tables.py         # tables
python code/06_figures.py             # figures
python code/11_audit.py               # structural and numerical audit
python code/14_verify_references.py   # reference verification
python code/15_fix_reference_links.py # link/metadata normalisation
python code/16_reference_link_audit.py # final link and citation audit
```

Scripts that assemble the manuscript (`09_assemble_manuscript.py`, `10_build_docx.py`, `13_make_docs.py`) are included for transparency but require the submission source files (manuscript parts, cover letter, response), which are not part of this package.

Screening inputs/outputs are in `data/llm_screen/` (eligibility batches and recall batches). The two-stage flow is recorded in `data/flow.json` and `data/llm_screening_manifest.json`. Double-coding inputs and outputs are `data/reliability_fresh_input.json`, `data/coding_E_fresh.json` and `data/coding_F_fresh.json`; the earlier independent round is `data/coding_C_expanded.json` and `data/coding_D_expanded.json`.

## Data notes

- The corpus consists of publicly available bibliographic records (Europe PMC: titles, abstracts, publication metadata, identifiers). No patient-level, confidential or peer-review data are included.
- Derived fields include study intent, disease system, specimen class, assay format, recognition element, integration format, twelve abstract-level reporting items, screening verdicts and audit labels.
- `data/previous_round/` retains intermediate files from an earlier pre-adjudication round for transparency.
- Bibliographic abstracts remain subject to the terms of the original sources (Europe PMC/publishers); code is released under the MIT licence.

## Access and citation

During peer review, access is restricted to the authors, the editor and reviewers. Upon acceptance, the repository will be made public and the citation updated to the published article. Please contact the corresponding author (Feng Luan, 18699001034@163.com) for access requests.

**Do not upload, post or share this package, or the manuscript files it accompanies, before acceptance.**
