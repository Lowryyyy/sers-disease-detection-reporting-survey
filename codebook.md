# Codebook for the SERS disease-detection reporting survey

This document is a human-readable summary of the rule-based codebook implemented in
`code/codebook.py`. The Python module is the authoritative source: every regular
expression and decision rule is written there, and the deposited code reproduces all
numbers in the manuscript from `data/corpus.csv`.

All coding was performed on the **title and abstract** returned by Europe PMC. Coding is
deterministic: the same input produces the same output. A random sample of 120 records
was independently double-coded by two blinded LLM-based coders to validate the codebook
(see `data/coding_agreement.csv`).

## Screening rules

1. Record must have an abstract (>= 80 characters).
2. Title or abstract must contain a SERS term (`SERS`, `surface-enhanced Raman`,
   `surface enhanced Raman`, `surface-enhanced Raman scattering`).
3. A disease system must be assignable (see dimension 1). The disease lexicon uses
   word-boundary expressions and context-sensitive patterns (for example, `\bliver\b`,
   `\bCandida\b`, `\bheart (disease|failure|...)\b`) to avoid keyword leakage such as
   "candidate", "deliver" or "bacterial cellulose".
4. Records concerning only food, water or environmental matrices, with no clinical
   specimen, are excluded.
5. Preprints, non-research items (comments, corrections, letters, errata, retractions),
   non-Raman acronym collisions, non-human applications and protocols without results are
   excluded.
6. **Two-stage eligibility adjudication.** All rule-included candidates are reviewed from
   title and abstract by a large language model applying the eligibility rules (genuine
   SERS + explicit human-disease or clinical-condition purpose; animal and cell-line models
   of human disease and clinical TDM count; reviews count only when substantially about
   SERS and human disease; SERS-incidental, model-analyte, wellness-only, food/water/
   environment/plant/aquaculture/veterinary/industrial and non-research records excluded).
   Rule-excluded records containing a clinical or biomedical cue are reviewed in a recall
   step with the same rules. Screening verdicts, inputs and outputs are deposited in
   `data/llm_screen/`; independent audits of random samples are in `notes/`.
7. Reviews are identified from publication type or title (review, overview, perspective,
   state-of-the-art, recent progress/advances/developments) and coded as `review`;
   they are excluded from primary-study denominators where stated.

## Dimension 1 — Disease system

Ten classes, assigned by lexicon in the following priority order (first match wins);
`Other clinical` is assigned only during recall adjudication for recovered records whose
clinical focus (TDM, toxicology, reproductive/obstetric diagnostics, other) does not fit
one of the nine organ/disease systems:

1. Oncology — cancer, tumour, carcinoma, leukaemia, lymphoma, melanoma, glioma, etc.
2. Infectious — infection, virus/viral, pathogen, specific pathogens, sepsis, etc.
3. Neuro/psychiatric — Alzheimer, Parkinson, dementia, epilepsy, depression, etc.
4. Metabolic/endocrine — diabetes, hyperglycaemia, insulin, thyroid, uric acid, etc.
5. Other clinical — recovered TDM, toxicology and reproductive/obstetric applications.
6. Cardiovascular — cardiovascular, cardiac, heart disease/failure, myocardial, stroke, etc.
7. Hepatic/renal — hepatic, liver, kidney, renal, cirrhosis, etc.
8. Inflammatory/autoimmune — inflammation, autoimmune, arthritis, lupus, etc.
9. Oral/dermal/wound — oral mucosa/lesion, dental, skin lesion/cancer, wound, burn, etc.
10. Ophthalmic — ophthalm*, ocular, eye, retina, cornea, glaucoma, etc.

## Dimension 2 — Study intent

- `review`: publication type review, or title indicates review/overview/perspective.
- `diagnostic`: primary study with detection/diagnosis/screening/classification/monitoring
  language and a disease context.
- `other`: remaining primary studies (e.g., therapy, drug delivery, substrate development
  without disease detection).

## Dimension 3 — Specimen

Multi-label detection of: tissue, blood (serum/plasma/whole blood), exosome/EV, saliva,
urine, other biofluid (tear, sweat, sputum, CSF, bile, etc.), cells (cell lines, cultured
cells), microbial culture, food/water/environment. A `clinical_specimen` flag is set when
any human-derived class (tissue, blood, exosome/EV, saliva, urine, other biofluid) is
present. `specimen_primary` is the first matching class in the order above.

## Dimension 4 — Recognition format

- `labeled`: reporter/tag/probe-based assay (SERS tag, nanotag, Raman reporter, labelled
  probe or recognition element, immunoassay/sandwich, signal-amplification probe,
  molecular beacon).
- `label-free`: specimen/analyte spectrum measured without a reporter (label-free,
  direct detection, intrinsic fingerprint, unlabelled).
- `mixed`: both formats are present.
- `undetermined`: neither is stated in the title/abstract.
- Title wording takes precedence: if the title explicitly says label-free and contains no
  label terms, the record is coded label-free.

## Dimension 5 — Integration and recognition element

- `integration_format`: `lfa` (lateral flow, LFIA, immunochromatographic, test strip,
  dipstick), `microfluidic` (microfluidic, lab-on-a-chip, microchannel, microdroplet),
  otherwise `none`.
- Recognition elements are coded as multi-label flags for **aptamer, antibody, peptide,
  DNA probe, MIP** among records with a labelled, mixed or integrated format. Enzymatic
  or nanozyme signal amplification is recorded separately (`signal_amplification_enzyme`)
  and is not treated as a recognition element.
- A single `recognition_element` field is assigned with the precedence order
  aptamer → antibody → peptide → DNA probe → MIP; a second field with reversed precedence
  (antibody before aptamer) is used only for the order-sensitivity analysis.

## Dimension 6 — Abstract-level reporting items

Binary flags detected with regular expressions on title + abstract:

| Field | Meaning |
|---|---|
| `metric_reported` | sensitivity, specificity, accuracy, AUC, ROC, PPV/NPV or equivalent |
| `lod_reported` | limit of detection, detection limit, LOD, LOQ |
| `reference_standard` | gold standard, histopathology, PCR, ELISA, culture, clinical diagnosis, etc. |
| `validation_any` | cross-validation, validation set/cohort, independent test, external validation, held-out, leave-one-out, training/test split, blinded, multicentre, prospective validation |
| `validation_external` | external validation/cohort, independent validation/cohort, multicentre, another hospital, prospective validation |
| `validation_internal` | cross-validation, validation set, hold-out, training/test split, leave-one-out |
| `internal_standard` | internal standard/reference, peak-area ratio, standard addition, ratiometric |
| `rsd_reported` | RSD, relative standard deviation, repeatability, reproducibility, batch-to-batch |
| `blinded` | blind/blinded/blinding |
| `ci_reported` | 95% CI, confidence interval |
| `preprocessing_reported` | baseline correction, smoothing, normalisation, cosmic-ray removal, pre-processing |
| `sample_size_mentioned` | a number followed by patients, samples, specimens, subjects, cases, etc. |

## Validation of the codebook

- **Double coding** (`data/coding_agreement.csv`): 120 random records; two independent
  LLM-based coders blinded to the rule labels and to each other; fields:
  recognition_format, recognition_element, intent, validation_any, lod_reported.
  Cohen's κ between coders: 0.89 (format), 0.90 (element), 0.94 (intent), 0.92
  (validation), 1.00 (LOD). Rule-vs-coder agreement is reported in the same file, and the
  rule "undetermined" format group is calibrated against coder assignments.
- **Order sensitivity** (`data/analysis_summary.json`, `elements`): single-element
  assignment under aptamer-first vs antibody-first precedence.
- **Full-text substudy** (`data/fulltext_comparison.csv`): 140 sampled open-access primary
  studies, 139 full texts retrieved; paired abstract vs full-text rates with exact
  McNemar tests.
