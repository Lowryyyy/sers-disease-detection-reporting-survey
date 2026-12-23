# Expanded double-coding instructions (coders C and D)

The 108 records retained in the re-screened corpus from the original 120-record double-coding sample were independently coded by two additional blinded large language model coders (C and D; separate runs, DeepSeek-based agents). Coders received `data/expanded_coding_input.json` (id, title, abstract) and the following definitions, and were blinded to the rule-based labels, to each other, and to coders A and B.

## Reporting-item flags (12; true/false, explicit in title/abstract only)

1. `metric_reported` — discrimination/classification performance metric (sensitivity, specificity, accuracy, AUC/ROC, PPV/NPV or equivalent numeric performance).
2. `lod_reported` — limit of detection (LOD/LOQ value) reported or explicitly stated as determined.
3. `validation_any` — explicit validation design/procedure: cross-validation, training/test split, independent test set, external/independent validation cohort, validation cohort, hold-out set, blinded validation, multicentre or prospective validation.
4. `validation_external` — validation explicitly in data independent of development: external validation, independent/external cohort, multicentre, another hospital, prospective validation cohort.
5. `validation_internal` — internal validation only: cross-validation, training/validation/test split, hold-out set, internal test set (also true if both internal and external validation are described).
6. `reference_standard` — named reference/truth standard (histopathology, biopsy, PCR, bacterial culture, clinical diagnostic criteria, imaging confirmation, etc.).
7. `internal_standard` — internal standard, internal reference, reference peak, peak-area ratio, ratiometric correction or standard addition.
8. `rsd_reported` — RSD/relative standard deviation, reproducibility/repeatability, batch-to-batch or spot-to-spot variation, inter-/intra-assay variation.
9. `blinded` — blinding/blinded assessment.
10. `ci_reported` — 95% confidence/credible interval.
11. `preprocessing_reported` — spectral preprocessing (baseline correction/subtraction, smoothing, normalisation, cosmic-ray removal, preprocessing).
12. `sample_size_mentioned` — sample size mentioned (patients, participants, samples, specimens, spectra, exosomes, etc.).

## Additional fields

- `clinical_specimen` — true if a human clinical specimen (tissue, blood/serum/plasma, exosomes/EVs, saliva, urine or another human biofluid obtained in a human/clinical context) is used; false for cell lines, animal-only samples, spiked buffer, food/water/environment.
- `specimen_primary` — single class by priority: `tissue` > `blood` > `exosome/EV` > `saliva` > `urine` > `other biofluid` > `cells` > `microbial culture` > `food/water/environment` > `not stated`.

Rules: judge only what is explicit in the title/abstract; be consistent and conservative; every record once with its exact id; output valid JSON. Outputs: `data/coding_C_expanded.json` and `data/coding_D_expanded.json`.
