# Double-coding instructions (abstract-level coding)

You will code studies using ONLY the title and abstract provided in the JSON file.
Do not use outside knowledge about the papers. Apply exactly the following rules.

For each record (fields: id, title, abstract), assign:

1. `recognition_format` — one of: labeled, label-free, mixed, undetermined
   - labeled: the assay uses a reporter/tag/probe (SERS tag, SERS nanotag, Raman reporter,
     labelled/labeled probe, labelled antibody/aptamer, sandwich immunoassay with reporter,
     signal amplification probe, molecular beacon).
   - label-free: the spectrum of the specimen or analyte itself is measured, with no
     reporter/tag/probe (e.g., "label-free SERS of serum", "direct detection", "intrinsic
     fingerprint", "unlabeled").
   - mixed: both label-free and labelled assays are used in the study.
   - undetermined: the abstract does not make clear which format is used.
   Rule: title wording takes precedence when the title explicitly says label-free (and does
   not mention label terms).

2. `recognition_element` — one of: antibody, aptamer, peptide, DNA probe, MIP, enzyme, none, n/a
   - Code the main recognition/biorecognition molecule stated in the abstract for labelled or
     integrated assays (LFA/microfluidic with a recognition step).
   - If the study states both aptamer and antibody, choose the one that is the primary
     capture/recognition element in the described assay; if truly both, write "antibody" only
     if antibodies are the capture element, else choose the one mentioned as the assay's
     recognition element.
   - `none`: a labelled/integrated assay is described but no recognition element is stated.
   - `n/a`: the study is label-free without a stated recognition element, or format is
     undetermined, or the abstract does not describe an assay.

3. `intent` — one of: review, diagnostic, other
   - review: the paper is explicitly a review, overview, or perspective (title or abstract
     says review/overview/perspective; reviews of methods are reviews).
   - diagnostic: a primary study that detects, quantifies, screens, diagnoses, classifies or
     monitors a disease-related analyte or clinical specimen (including pathogen detection).
   - other: a primary study that is not a disease detection/diagnosis study (e.g., drug
     delivery, therapy, substrate synthesis without disease detection, fundamental SERS).

4. `validation_any` — one of: yes, no
   - yes: the abstract explicitly describes a validation procedure for the diagnostic model or
     assay: cross-validation, training/validation/test split, independent test set, external
     validation, validation cohort, hold-out set, blinded validation, multicentre or
     prospective validation.
   - no: none of these is described in the abstract. Do not count generic claims such as
     "the method was validated" without a described procedure.

5. `lod_reported` — one of: yes, no
   - yes: the abstract reports a limit of detection (LOD) value or explicitly states that a
     limit of detection was determined (e.g., "LOD of 10 fg/mL", "detection limit of 0.1 nM").
   - no: no LOD or detection limit is reported in the abstract.

Return a JSON array with one object per record:
[{"id": "...", "recognition_format": "...", "recognition_element": "...", "intent": "...",
  "validation_any": "yes|no", "lod_reported": "yes|no"}, ...]
All records must be present, ids unchanged. Do not add commentary inside the JSON.
