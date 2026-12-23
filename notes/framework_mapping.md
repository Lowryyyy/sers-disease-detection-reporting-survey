# Item-level mapping of the 12-item SERS reporting framework to existing guidance

**Date:** 2026-12-22  
**Framework:** Table 6 of the manuscript — analytical validation A1–A6 and clinical validation C1–C6.  
**Companion structured data:** [framework_mapping.json](framework_mapping.json)

> **Scope and rule of evidence.** Each of the 12 items is mapped to the specific, verified item/domain/section of the guidance documents listed in Section 2. Mappings are asserted only where the source text was retrieved and read. Where a source has no item numbers (GAP, QUADAS-2), or only domains/signaling questions (QUADAS-2, PROBAST), the mapping is labelled **section/parameter-level** or **domain-level** and the section/domain is cited; no item number is invented. STARD-AI (2025) is reported separately in Section 6 because it is not one of the guidance families in the brief, but it is relevant and recommended.

## At a glance

- **Coverage:** all **12/12** items have at least one verified item, section or domain mapping. **10/12** have a direct item-level mapping (C1–C6 plus A3–A6); **A1** (substrate identity/batch/EF) is section/parameter-level only, and **A2** (acquisition/spectral calibration) is direct for calibration (QAC §11/§22/§23, Annex B) but parameter-level for acquisition, with generic analogues in STARD 10a and CLAIM 13. A5's numbered anchor is Eurachem MV §5.2.3 (internal-standard calibration); GAP is its SERS-specific primary.
- **Clinical reporting checklists alone:** only the **6/12** clinical items (C1–C6) map cleanly to numbered items in STARD 2015, TRIPOD+AI or CLAIM 2024. No clinical checklist item directly covers substrate batch/EF (A1) or SERS acquisition/spectral calibration (A2); A3–A6 map to numbered sections of ICH Q2(R2)/Eurachem MV, not to clinical checklist items.
- **Weakest fit:** **C4 (independent or external validation)**. STARD 2015 has no external-validation item; QUADAS-2 has no external-validation domain; PROBAST addresses validation type at Step 2/Domain 4 but has no numbered external-validation signaling question. Lead with TRIPOD+AI 5a/12a/16/23a, CLAIM 33 and STARD-AI 15b/29, and treat STARD 2015/QUADAS-2 for C4 as contextual only.
- **GAP caveat:** Bell et al. 2020 is a recommendations/perspective article with **no item numbers**; all GAP mappings are section/parameter-level (§2–§4, Figure 1). The label “GAP” is the manuscript's shorthand.
- **Appraisal tools:** QUADAS-2 (4 domains, 11 signaling questions) and PROBAST (4 domains, 20 signaling questions, 1.1–4.9) are **appraisal tools, not reporting checklists**; their mappings are domain/signaling-question-level.
- **STARD-AI:** a published reporting guideline (Sounderajah et al., *Nat Med* 2025;31(10):3283–3289; doi:10.1038/s41591-025-03953-8). It has 40 items, including data partitioning (15b), test-set characteristics (25), external evaluation (29), accuracy with precision (31), data/code availability (40a) and auditability (40b). **It should be mentioned** alongside STARD 2015 for AI/ML-based SERS classifiers, and it is **already cited in the current §5.2/§5.3 draft** (key sounderajahv2025; refs_pool.json entry verified). The remaining suggestion is to add it to Table 6 / Supplementary Table S6 for C3–C6. The 2026 Author Correction only adds a missing consortium member and does not change the checklist.
- **Recent reviews for §5.3:** **Park et al., *Biosensors* 2026;16(6):346** (doi:10.3390/bios16060346) and **Lu et al., *Molecules* 2026;31(1):191** (doi:10.3390/molecules31010191) are verified recent reviews; Park et al. explicitly cites STARD-AI and calls for multi-level reproducibility and reporting of dataset/preprocessing/test-set practices. Both are real, retrievable and **already cited in the current §5.3 draft** (keys parkjg2026 and luz2026; refs_pool.json entries verified).
- **Verification:** official PDFs/checklists were downloaded and parsed (ICH Q2(R2); Eurachem MV 2025; Eurachem/CITAC QAC 2026; TRIPOD+AI expanded checklist; QUADAS-2; PROBAST; STARD-AI Supplementary Table 2). STARD 2015 was extracted from the EQUATOR checklist and cross-checked against PMC4623764; CLAIM 2024 from PMC11304031; Bell et al. 2020 from PMC7154527. Crossref API returned HTTP 429 from this environment, so metadata was cross-checked via Europe PMC, OpenAlex and DOI resolution.

## 1. How to read the mapping

- **Primary mapping** = the most specific and authoritative source(s) for the item's core construct. **Secondary mapping** = additional, partial, generic or analogical anchors. A single item may have more than one primary source when it bundles two components (for example, A2 bundles acquisition and calibration).
- **Mapping levels used in this note:**
  - **Numbered checklist item** — an exact item number in STARD 2015, TRIPOD+AI, CLAIM 2024 or STARD-AI 2025.
  - **Numbered section** — an exact numbered section in ICH Q2(R2), Eurachem MV 2025 or Eurachem/CITAC QAC 2026.
  - **Domain/signaling-question level** — a named domain or numbered signaling question in QUADAS-2 or PROBAST (appraisal tools).
  - **Section/parameter-level** — a section or named parameter list in a source without item numbers (GAP; QUADAS-2 domains).
- **Caveats are part of the mapping.** A mapping that is analogical, generic or imaging-specific is flagged in the item's caveat. In particular, QUADAS-2/PROBAST are appraisal tools; CLAIM 2024 is imaging-specific; STARD 2015 has no external-validation, patient-level partitioning or data/code-availability item; GAP has no item numbers.
- **Counts:** “direct item-level” means a verified numbered checklist item or numbered validation-guideline section that names the item's core construct. “Section/domain-level” includes GAP sections, analysis-guideline sections used by analogy, and appraisal domains.

## 2. Verified sources

| ID | Source | Identifier | Numbering in the source | Verified against | Role in this mapping |
|---|---|---|---|---|---|
| **GAP** | GAP (Bell et al. 2020) | doi:10.1002/anie.201908154; PMID 31588641; PMC7154527 | No item numbers. Numbered sections 1-4 and Figure 1; recommendations are parameter/section-level. 'GAP' is the manuscript shorthand; the article itself does not define a checklist named GAP. | Full text read from PMC7154527 (open access); citation metadata from Europe PMC. | SERS-specific analytical-practice recommendations; primary for A1, A2, A4, A5 and A6, secondary for A3. |
| **ICH_Q2R2** | ICH Q2(R2) (2023) | No DOI; official PDF/URL | Numbered sections: 2.3 Reportable Range; 2.5 Multivariate Analytical Procedures; 3.1 Specificity/Selectivity; 3.2 Range; 3.3 Accuracy and Precision; 3.4 Robustness; 4 Glossary; Annexes 1-2; Table 1. | Official ICH PDF (35 pp; document history shows adoption 1 Nov 2023 and corrections 30 Nov 2023 and 4 Apr 2025) downloaded and parsed. | Analytical validation characteristics; primary for A3, A4 (precision) and A6; secondary for A2 and for C3/C4 (multivariate calibration and sample-level validation splits). Not written for clinical or SERS methods (scope 1.2). |
| **EURACHEM_MV** | Eurachem MV 2025 | No DOI; official PDF/URL | Numbered sections 4.3, 4.7, 5.1-5.9 (with Quick References). Caution: the recovery section is listed as 5.6.2.2 in the TOC but numbered 5.6.2.3 in the body; cite the section title as well as the number. | Official Eurachem PDF (86 pp; 3rd ed. 2025) downloaded and parsed. | Generic analytical method validation; primary for A3, A4, A6; secondary for A1, A2, A5, C1 and C6. Not clinical or SERS-specific. |
| **EURACHEM_QAC** | Eurachem/CITAC QAC 2026 | No DOI; official PDF/URL | Numbered sections 1-32 and Annexes A-B. Relevant: 11 Equipment (11.1 qualification; 11.4 measuring instruments; 11.5 physical measurement standards); 12 Reagents and consumables; 13 Measurement standards and reference materials; 18 Sampling; 19 Sample handling and storage; 22 Metrological traceability; 23 Calibration; 25 Reporting results; 31 Data handling and control; Annex B. | Official Eurachem/CITAC PDF (79 pp; 4th ed. 2026; first published 6 Feb 2026) downloaded and parsed. | ISO/IEC 17025-oriented quality/accreditation guide; secondary for A1 (batch identity/verification), A2 (equipment qualification and calibration), C1 (sampling and specimen handling/storage) and C6 (reporting, data handling and records). Not a clinical reporting checklist. |
| **STARD2015** | STARD 2015 | doi:10.1136/bmj.h5527; PMID 26511519; PMC4623764 | 30 items (1-30, with 10a/b, 12a/b, 13a/b, 21a/b); section/topic labels. | Checklist list extracted from the EQUATOR Network STARD 2015 checklist and cross-checked against PMC4623764 full text; citation metadata from Europe PMC. | Diagnostic accuracy reporting; primary for C1, C2, C5 and C6; secondary for C4 (indirect only). No external-validation, data-partitioning or data/code-availability item. |
| **TRIPODAI2024** | TRIPOD+AI 2024 | doi:10.1136/bmj-2023-078378; PMID 38626948; PMC11019967 | Items 1-27 with subitems (3a-c, 5a-b, 6a-c, 8a-c, 9a-c, 12a-g, 18a-f, 20a-c, 23a-b, 27a-b). | Official TRIPOD+AI Expanded Checklist (version 7-February-2024) from tripod-statement.org downloaded and parsed; citation metadata from Europe PMC. | Prediction-model reporting; primary for C3, C4 and C5; secondary for C1, C2 and C6. |
| **QUADAS2_2011** | QUADAS-2 (2011) | doi:10.7326/0003-4819-155-8-201110180-00009; PMID 22007046 | 4 domains: Patient selection; Index test(s); Reference standard; Flow and timing. 11 signaling questions (unnumbered in the tool); applicability concerns for domains 1-3. No item numbers. | Official University of Bristol QUADAS-2 tool PDF (3 pp) downloaded and parsed; citation metadata from Europe PMC. | Risk-of-bias/applicability appraisal tool, not a reporting checklist; secondary/appraisal mapping for C1, C2 and C5 (threshold), with flow/timing links to C4. No external-validation domain. |
| **PROBAST2019** | PROBAST (2019) | doi:10.7326/M18-1376; PMID 30596875 | 4 domains and 20 signaling questions: Participants 1.1-1.2; Predictors 2.1-2.3; Outcome 3.1-3.6; Analysis 4.1-4.9. Step 2 classifies the evaluation as development only, development and validation, or validation only. | Official PROBAST tool PDF (version 15/05/2019) from probast.org downloaded and parsed; citation metadata from Europe PMC. | Risk-of-bias/applicability appraisal tool, not a reporting checklist; secondary/appraisal mapping for C1, C2, C3, C4 and C5 (and partly C6). No numbered external-validation signaling question. |
| **CLAIM2024** | CLAIM 2024 | doi:10.1148/ryai.240300; PMID 38809149; PMC11304031 | 44 items (1-44); imaging-specific; adopts 'reference standard' and 'internal testing'/'external testing' rather than 'validation'. | PMC11304031 full text downloaded and parsed; item numbers enumerated in the article text. | AI medical-imaging reporting; secondary across C1-C6, strongest for C3, C4 and C6. Imaging-specific, so mappings to SERS spectra are analogical. |
| **STARD_AI2025** | STARD-AI 2025 (additional) | doi:10.1038/s41591-025-03953-8; PMID 40954311 | 40 items (including subitems; 1-40, with 15a-d, 16a-c, 17a-b, 26a-b and 40a-b); 4 items modified and 14 new relative to STARD 2015. | Nature Medicine article and Supplementary Table 2 checklist (MOESM3 PDF); citation metadata from Europe PMC; 2026 Author Correction verified. | Additional AI-specific guideline (not one of the eight guidance families in the brief); secondary for C1-C6; see Section 6 and the STARD-AI crosswalk. It has no A1-A6 analytical items. |

Full citations are in Section 10. The source PDFs/checklists were downloaded to a temporary directory outside the workspace; only the two requested notes files were written in the workspace.

## 3. Coverage summary

| Question | Answer | Items / note |
|---|---|---|
| Items with at least one verified item, section or domain mapping | **12/12** | All |
| Items with a direct item-level mapping (numbered checklist item or numbered validation-guideline section naming the construct) | **10/12** | C1–C6, A3, A4, A5, A6 |
| Items not fully direct item-level (section/parameter-level overall) | **2/12** | A1, A2 (A2 is direct for calibration via QAC numbered sections, but its acquisition half is parameter-level, with generic STARD 10a and CLAIM 13 analogues) |
| Items with a clean numbered item in STARD 2015 / TRIPOD+AI / CLAIM 2024 | **6/12** | C1–C6 only |
| Analytical items with a numbered section in ICH Q2(R2) / Eurachem MV that names the construct | **4/6** | A3, A4, A6 primary; A5 via Eurachem MV §5.2.3 (secondary/generic; GAP is the SERS-specific primary) |
| Items with GAP section/parameter-level coverage | **6/6 analytical** | A1–A6 |
| Items with QUADAS-2/PROBAST appraisal-domain coverage | **C1–C5** (C6 partly) | Appraisal only, not reporting |
| Items without a direct item-level mapping for the item as a whole | **2/12** | A1 (section/parameter-level only), A2 (partial: calibration direct, acquisition parameter-level) |
| Items with no clinical reporting-checklist item | **6/12** (all A1–A6; A2 has a generic STARD 10a analogue only) | A1–A6 |

**Interpretation.** The framework has a solid item-level anchor for the six clinical items (STARD 2015/TRIPOD+AI/CLAIM 2024) and for four analytical items (A3–A6 via ICH Q2(R2)/Eurachem MV, with GAP for SERS-specific practice). The two genuinely SERS-specific items — A1 (substrate identity/batch/EF) and A2 (acquisition and spectral calibration) — are not covered by any numbered item in the clinical reporting checklists; they rely on Bell et al.'s GAP parameter list and, for calibration/quality, on Eurachem/CITAC QAC sections. That is the strongest justification for the framework's analytical domain, and it should be stated explicitly rather than over-claiming item-level coverage for A1/A2.

## 4. Compact item mapping table

| Code | Item | Primary mapping (verified) | Secondary mapping | Direct item-level? |
|---|---|---|---|---|
| **A1** | Substrate identity and batch | GAP §2 (EF/key parameters), §3 (substrate types and characterization), §4 (batch variation) | Eurachem/CITAC QAC §12–§13 (batch identity/check); ICH Q2(R2) §2.2, §3.4; Eurachem MV §5.9 | No — section/parameter-level only |
| **A2** | Acquisition and calibration | GAP §2, §4 (acquisition/instrument factors); Eurachem/CITAC QAC §11, §22, §23, Annex B (equipment/calibration/traceability) | STARD 10a (generic); CLAIM 13 (imaging); Eurachem MV §5.9; ICH Q2(R2) §3.4 | Partial — calibration numbered; acquisition parameter-level |
| **A3** | Limit of detection and linear range | ICH Q2(R2) §2.3, §3.2 (3.2.2–3.2.3), §2.5; Eurachem MV §5.3, §5.4, §5.2.4 | GAP §4; Eurachem MV §5.2.3; ICH Q2(R2) §3.3.1 | Yes — numbered sections |
| **A4** | Repeatability and reproducibility | GAP §4; ICH Q2(R2) §3.3.2; Eurachem MV §5.7 | GAP §3; ICH Q2(R2) §3.4; Eurachem MV §5.9 | Yes — numbered sections + GAP |
| **A5** | Internal standard or referencing | GAP §4, §2; Eurachem MV §5.2.2–§5.2.3 | ICH Q2(R2) §2.5 (indirect) | Yes — numbered section (GAP section/parameter-level) |
| **A6** | Selectivity, matrix effects and recovery | GAP §4; ICH Q2(R2) §3.1, §3.3.1.2; Eurachem MV §5.1, §5.2.3, §5.6.2 | Eurachem MV §5.4.2, §5.2.4; ICH Q2(R2) §3.3.1.1, §3.3.1.3 | Yes — numbered sections |
| **C1** | Cohort and specimen description | STARD 5–9, 19, 20, 21a–b, 3; QUADAS-2 D1, D4; PROBAST 1.1–1.2 | TRIPOD+AI 3b, 5a, 5b, 6a, 6b, 14, 20b, 21; CLAIM 7, 8, 35, 36; QAC §18–§19; MV §4.7 | Yes — numbered items + appraisal domains |
| **C2** | Reference standard and blinding | STARD 10b, 11, 12b, 13a–13b, 22; QUADAS-2 D2 (blinding), D3–D4; PROBAST 2.2, 3.1–3.6 | TRIPOD+AI 8a–8c, 9b–9c; CLAIM 14–18 | Yes — numbered items + appraisal domains |
| **C3** | Patient-level data partitioning | TRIPOD+AI 7, 10, 11, 12a, 12c, 13, 16; CLAIM 19–21, 9, 12, 32–33; PROBAST 4.2–4.5, 4.8–4.9 | ICH Q2(R2) §2.5; STARD-AI 15b, 25, 29; STARD 14, 17 (indirect) | Yes — numbered items |
| **C4** | Independent or external validation | TRIPOD+AI 5a, 12a, 12g, 16, 20c, 23a; CLAIM 32–33, 19–20, 7, 5, 21; PROBAST Step 2 + D4 | STARD-AI 15b, 25, 28, 29; STARD 5, 19, 22 (indirect); QUADAS-2 applicability (indirect); ICH Q2(R2) §2.5; GAP §4; TRIPOD+AI 6a, 12d, 21 | Yes — TRIPOD+AI/CLAIM items; STARD/QUADAS-2 only indirect |
| **C5** | Performance metrics with uncertainty | STARD 12a, 14, 17, 18, 23, 24; TRIPOD+AI 12e, 15, 21, 23a; CLAIM 28–29, 37–38, 21; PROBAST 4.1, 4.7–4.8; QUADAS-2 D2 (threshold) | STARD 15–16; TRIPOD+AI 10, 12d, 14; CLAIM 36, 39; ICH Q2(R2) §3.3.1.4, §3.3.2.4; MV §5.8; STARD-AI 15c, 22, 23, 30, 31 | Yes — numbered items |
| **C6** | Transparency and reproducibility | STARD 19, 26, 28–30; TRIPOD+AI 17, 18a–18f, 20a, 22, 26; CLAIM 34–35, 42–44 | STARD-AI 6, 24, 36–39, 40a–40b; QAC §25, §31; MV §4.3; PROBAST 4.3–4.4; QUADAS-2 D4 | Yes — numbered items |

## 5. Item-by-item mapping and rationale

### A1 — Substrate identity and batch

**Definition:** Substrate material, geometry/fabrication and batch/lot; if an enhancement factor (EF) is claimed, its definition and measurement conditions.

**Primary**
- **GAP (Bell et al. 2020)** — §2 (Key Parameters in SERS and the SERS Enhancement Factor). *Level: section/parameter-level (no item numbers).* Rationale: Defines the four determinants of the SERS signal and the substrate EF equation, and calls for the EF definition, probe molecule and measurement conditions to be stated if an EF is claimed.
- **GAP (Bell et al. 2020)** — §3 (Types of SERS Substrates and Their Characterization). *Level: section/parameter-level (no item numbers).* Rationale: Classifies substrates (top-down lithographic, bottom-up assembled/immobilised, colloidal), calls for detailed preparation protocols for home-made substrates, correlative characterization and comparison with commercial/standard substrates.
- **GAP (Bell et al. 2020)** — §4 (Good Analytical Practice). *Level: section/parameter-level (no item numbers).* Rationale: Recommends reporting variation within and between production batches and warns that substrate uniformity is not the same as batch-to-batch reproducibility.

**Secondary**
- **Eurachem/CITAC QAC 2026** — §13 Measurement standards and reference materials (especially §13.4); §12 Reagents and consumables. *Level: numbered sections (analogy).* Rationale: General analytical-laboratory requirement that materials have documented identity and that a new batch is checked against the previous batch; supports batch/lot traceability by analogy.
- **ICH Q2(R2) (2023)** — §2.2 (validation during the lifecycle); §3.4 (robustness). *Level: numbered sections (analogy).* Rationale: Supports treating a substrate batch or fabrication change as a change requiring justification and possibly partial/full revalidation or robustness testing.
- **Eurachem MV 2025** — §5.9 (Ruggedness). *Level: numbered section (analogy).* Rationale: Batch/lot can be treated as a deliberate variation in a ruggedness test, although this is a validation experiment rather than a reporting requirement.

**Caveat:** No numbered item in STARD 2015, TRIPOD+AI, CLAIM 2024, QUADAS-2 or PROBAST mentions substrate material, geometry/fabrication, batch/lot or EF. GAP has no item numbers, so this is a section/parameter-level mapping only. Batch/lot traceability is an operational extension of GAP §4's batch-to-batch reproducibility recommendation and of QAC §12-§13 by analogy; it is not a named checklist item. Only GAP §2 defines and discusses EF (absolute and relative), and it recommends 4-MBA (deprotonated at pH 10) and adenine as standard Raman reporters; no other mapped source defines EF.

**STARD-AI 2025 crosswalk (additional):** none

### A2 — Acquisition and calibration

**Definition:** Excitation wavelength, laser power (and, where relevant, power density) at the sample, integration/accumulation time, spectrometer and detector, wavenumber calibration and intensity-response correction.

**Primary**
- **GAP (Bell et al. 2020)** — §2 (Key Parameters in SERS and the SERS Enhancement Factor). *Level: section/parameter-level (no item numbers).* Rationale: Names the instrumental variables that determine the SERS signal (excitation wavelength and intensity, focusing, integration time, spectral resolution, detector CCD/CMOS) and requires the same conditions when comparing signals; warns that EM-CCD gain can affect quantification at low signal levels.
- **GAP (Bell et al. 2020)** — §4 (Good Analytical Practice). *Level: section/parameter-level (no item numbers).* Rationale: Calls for experimental conditions and instrument performance to be reported (for example, the normal Raman spectrum of a standard solvent) because the LOD depends on collection, grating and detector efficiency.
- **Eurachem/CITAC QAC 2026** — §11 Equipment (11.1 qualification; 11.4 measuring instruments; 11.5 physical measurement standards); §22 Metrological traceability; §23 Calibration; Annex B. *Level: numbered sections.* Rationale: General requirements for equipment qualification, calibration, performance checks and traceability; applies by analogy to the spectrometer/detector and to spectral calibration.

**Secondary**
- **STARD 2015** — Item 10a (Index test, in sufficient detail to allow replication). *Level: numbered checklist item (generic).* Rationale: Generic umbrella for describing the index test in enough detail to replicate it; it does not name any SERS acquisition parameter.
- **CLAIM 2024** — Item 13 (Image acquisition protocol). *Level: numbered checklist item (imaging-specific analogue).* Rationale: Asks for acquisition parameters such as manufacturer, sequence/frequency/energy, slice thickness and scan range; structurally analogous to A2 but written for medical imaging.
- **Eurachem MV 2025** — §5.9 (Ruggedness). *Level: numbered section (analogy).* Rationale: Deliberate variation of method parameters (including acquisition settings) to test reliability; a validation experiment, not a reporting list.
- **ICH Q2(R2) (2023)** — §3.4 (Robustness). *Level: numbered section (analogy).* Rationale: Reliability of the procedure under deliberate variations in procedure parameters; not a reporting list for acquisition settings.

**Caveat:** No mapped clinical checklist names excitation wavelength, laser power/density, integration time, spectrometer/detector, wavenumber calibration (for example Si 520.7 cm⁻¹) or intensity-response correction. STARD 10a is generic and CLAIM 13 is imaging-specific. GAP names the instrumental variables but does not prescribe wavenumber or intensity calibration standards or a reporting template; the closest general requirements are QAC §11/§22/§23 and Annex B (equipment, calibration, traceability) and ICH Q2(R2) §3.4 / Eurachem MV §5.9 (robustness). The wavenumber/intensity-calibration components are SERS/photonics-specific additions rather than direct translations of existing guidance.

**STARD-AI 2025 crosswalk (additional):** 13-14 (generic analogues only: devices/software and data-acquisition protocols; no SERS spectral calibration)

### A3 — Limit of detection and linear range

**Definition:** LOD definition, matrix and n; linear range, calibration model and R² (or a stronger goodness-of-fit assessment).

**Primary**
- **ICH Q2(R2) (2023)** — §2.3 (Reportable Range); §3.2 Range (3.2.2 Response: 3.2.2.1 linear, 3.2.2.2 non-linear, 3.2.2.3 multivariate calibration; 3.2.3 Validation of Lower Range Limits: 3.2.3.1 visual, 3.2.3.2 signal-to-noise, 3.2.3.3 standard deviation and slope, 3.2.3.4 accuracy/precision, 3.2.3.5 recommended data). *Level: numbered sections.* Rationale: Defines the range, expects evaluation of the response relationship by regression (with correlation/coefficient of determination, intercept/slope and residual analysis; minimum five concentrations) and lists accepted approaches for DL/QL, including S/N 3:1 and DL = 3.3σ/S.
- **ICH Q2(R2) (2023)** — §2.5 (Considerations for Multivariate Analytical Procedures); §3.2.2.3 (Multivariate Calibration); §3.3.1.4 (RMSEP for multivariate accuracy). *Level: numbered sections.* Rationale: Directly addresses multivariate calibration models using spectra, including calibration, internal testing and an independent validation set; directly relevant to SERS PLS/ML calibration although not to clinical patient-level validation.
- **Eurachem MV 2025** — §5.3 (Limit of detection and limit of quantification: 5.3.2-5.3.6); §5.4 (Working range: 5.4.1-5.4.3); §5.2.4 (Assessment of calibration function). *Level: numbered sections.* Rationale: Provides LOD/LOQ definitions and multiple estimation approaches, defines the working range (bounded below by LOQ and assessed per matrix), and assesses the calibration function by regression and residual plots rather than R² alone.

**Secondary**
- **GAP (Bell et al. 2020)** — §4 (Good Analytical Practice). *Level: section/parameter-level (no item numbers).* Rationale: Explains that LOD depends on substrate and instrument performance, that LOD comparisons should be limited to side-by-side substrates, and that recovery, RMSEP and an independent validation set are important; it gives no LOD definition or linear-range requirement.
- **Eurachem MV 2025** — §5.2.3 (Matrix effects); §5.4.2 (matrix-specific working range). *Level: numbered sections.* Rationale: Requires matrix effects to be considered and the working range to be established per matrix; supports reporting LOD/range in the intended clinical matrix rather than only in buffer.
- **ICH Q2(R2) (2023)** — §3.3.1 (Accuracy in the presence of sample matrix). *Level: numbered section.* Rationale: Requires accuracy to be demonstrated under regular test conditions in the presence of sample matrix; supports matrix-specific validation of LOD and range.

**Caveat:** LOD is not uniquely defined: ICH Q2(R2) §3.2.3 lists visual, S/N, standard-deviation/slope and accuracy/precision approaches, and Eurachem MV §5.3 similarly offers multiple approaches. The framework should therefore require the definition/method, matrix and n, rather than privileging the illustrative '3σ of blank'. R² alone is not sufficient: ICH Q2(R2) §3.2.2.1 asks for regression, correlation/coefficient of determination, intercept/slope and residual analysis, and Eurachem MV §5.2.4 explicitly says R² should not be used alone. ICH Q2(R2) is a pharmaceutical release/stability guideline (scope §1.2) and Eurachem MV is generic analytical guidance; applying them to clinical SERS is by analogy, not a regulatory requirement. GAP gives LOD caveats but no LOD definition or linear-range item.

**STARD-AI 2025 crosswalk (additional):** none

### A4 — Repeatability and reproducibility

**Definition:** Spot-to-spot, inter-assay and batch-to-batch RSD, with the number of spots, substrates, batches and spectra.

**Primary**
- **GAP (Bell et al. 2020)** — §4 (Good Analytical Practice). *Level: section/parameter-level (no item numbers).* Rationale: Distinguishes within-batch uniformity from batch-to-batch reproducibility and gives SERS-specific replication counts: for colloids, three batches with at least 10 measurements per batch (long integration) or more than 100 measurements (short integration); for solid substrates, tens of points, or 3-5 samples with a few hundred measurements per sample.
- **ICH Q2(R2) (2023)** — §3.3.2 Precision (3.3.2.1 repeatability; 3.3.2.2 intermediate precision; 3.3.2.3 reproducibility; 3.3.2.4 recommended data). *Level: numbered sections.* Rationale: Defines the three precision levels and minimum replication (for example nine determinations across the range or six at 100%), and expects SD, RSD and confidence intervals to be reported.
- **Eurachem MV 2025** — §5.7 (Precision: 5.7.1 replication; 5.7.2 precision conditions; 5.7.3 estimates; 5.7.4 simultaneous determination). *Level: numbered sections.* Rationale: Defines repeatability, intermediate precision and reproducibility, gives typical replication (6-15 per material), addresses concentration dependence, and places between-run, between-batch and inter-assay variation under intermediate precision.

**Secondary**
- **GAP (Bell et al. 2020)** — §3 (Types of SERS Substrates and Their Characterization). *Level: section/parameter-level (no item numbers).* Rationale: Recommends comparing the spectral reproducibility and sensitivity of a new substrate with commercial or standard substrates.
- **ICH Q2(R2) (2023)** — §3.4 (Robustness). *Level: numbered section (complementary).* Rationale: Deliberate variation of procedure parameters complements precision by identifying which factors drive variability.
- **Eurachem MV 2025** — §5.9 (Ruggedness). *Level: numbered section (complementary).* Rationale: Ruggedness testing of deliberate variations (for example acquisition or batch factors) complements precision studies.

**Caveat:** Terminology mismatch: in ICH Q2(R2) §3.3.2.3 and Eurachem MV §5.7.2, 'reproducibility' formally means inter-laboratory variation; 'batch-to-batch' and 'inter-assay' variation within one laboratory are intermediate precision (Eurachem MV §5.7.2 footnote explicitly lists 'between batches variation' and 'inter-assay variation'; ICH Q2(R2) §3.3.2.2 covers different days, analysts and equipment). The framework should define 'reproducibility' operationally, for example as inter-assay/batch-to-batch RSD, to avoid implying an inter-laboratory study. Spot-to-spot uniformity is not batch-to-batch reproducibility (GAP §4 warns about this conflation). Only GAP gives SERS-specific numbers of substrates/batches; ICH/Eurachem give general replicate minima, not numbers of substrates or batches.

**STARD-AI 2025 crosswalk (additional):** none

### A5 — Internal standard or referencing

**Definition:** Internal standard or reference peak, the peak/area ratio used, and the RSD of that ratio, or an explicit statement that intensities are not quantitative.

**Primary**
- **GAP (Bell et al. 2020)** — §4 (Good Analytical Practice). *Level: section/parameter-level (no item numbers).* Rationale: Recommends internal standards (isotopologues of the target, chemically similar compounds, standard addition, or SERS nanotags with an embedded standard), normalising the target signal to the internal-standard signal, and notes that an internal standard can reduce the need for highly reproducible substrates.
- **GAP (Bell et al. 2020)** — §2 (Key Parameters in SERS and the SERS Enhancement Factor). *Level: section/parameter-level (no item numbers).* Rationale: Describes relative EF measurement against a reproducible reference sample (for example Si, polystyrene or a solvent) or an internal standard, including isotopically labelled probes, and requires the reference and assumptions to be reported.

**Secondary**
- **Eurachem MV 2025** — §5.2.2 (Calibration procedures); §5.2.3 (Matrix effects). *Level: numbered sections.* Rationale: Recognises internal standard (ISTD), matrix-matched external standard and standard addition calibrations as ways to compensate for matrix effects; it treats ISTD as a calibration strategy rather than a reporting item.
- **ICH Q2(R2) (2023)** — §2.5 (Multivariate Analytical Procedures: pre-treatment/normalisation). *Level: numbered section (indirect).* Rationale: Recognises that multivariate spectral data are commonly pre-treated through derivatives or normalisation, but does not prescribe internal standards as a validation test.

**Caveat:** No reporting checklist item anywhere requires an internal standard or the RSD of the peak ratio; this is a SERS/quantitative-spectroscopy addition. The RSD of the ratio is an application of precision (ICH Q2(R2) §3.3.2; Eurachem MV §5.7), not a separately specified characteristic. Eurachem MV §5.2.3 recognises ISTD as a calibration strategy for matrix effects, not as a reporting requirement. ICH Q2(R2) mentions internal standards only in worked examples (quantitative 1H-NMR internal-standard method; ratio of peak responses), not as a required validation test. GAP is the only SERS-specific source and has no item numbers. An explicit 'not applicable with reason' option should be retained for qualitative label-free discovery studies.

**STARD-AI 2025 crosswalk (additional):** none

### A6 — Selectivity, matrix effects and recovery

**Definition:** Interferents tested, matrix dilution, spike-recovery range and cross-reactivity with structural analogues.

**Primary**
- **GAP (Bell et al. 2020)** — §4 (Good Analytical Practice). *Level: section/parameter-level (no item numbers).* Rationale: Describes real-world matrix interference (surface blocking, changed plasmonic properties, competing SERS signals), sample pretreatment/surface modification to improve selectivity, recovery rate, and standard addition.
- **ICH Q2(R2) (2023)** — §3.1 Specificity/Selectivity (3.1.1.1 absence of interference; 3.1.1.2 orthogonal procedure; 3.1.2 recommended data); §3.1.2.1 (structurally similar/closely related materials); §3.3.1.2 (Spiking Study); §3.3.1.4 (mean percent recovery with CI). *Level: numbered sections.* Rationale: Defines specificity/selectivity through absence of interference or orthogonal comparison, expects testing of structurally similar/related materials, and defines accuracy/recovery through spiking studies reported as mean percent recovery with a confidence interval.
- **Eurachem MV 2025** — §5.1 (Selectivity: 5.1.2 interferences; 5.1.3 assessment); §5.2.3 (Matrix effects); §5.6.2 (Recovery experiments using spiked samples; TOC 5.6.2.2, body 5.6.2.3); §5.6.3 (Interpreting bias). *Level: numbered sections.* Rationale: Assesses selectivity by deliberately introducing likely interferences, addresses matrix effects, and evaluates trueness/bias through recovery experiments on spiked samples.

**Secondary**
- **Eurachem MV 2025** — §5.4.2 (working range per matrix; dilution/concentration); §5.2.4 (matrix-matched calibration). *Level: numbered sections.* Rationale: Requires the working range to be established per matrix and allows matrix-matched calibration to address matrix effects, including dilution/concentration steps.
- **ICH Q2(R2) (2023)** — §3.3.1.1 (reference-material comparison); §3.3.1.3 (orthogonal procedure comparison). *Level: numbered sections.* Rationale: Alternative accuracy approaches when a spiking study is not feasible; complements specificity/selectivity testing.

**Caveat:** 'Cross-reactivity with structural analogues' is not an explicit term in ICH/Eurachem; it maps to specificity/selectivity testing, especially ICH Q2(R2) §3.1.2.1 (structurally similar or closely related materials) and §3.1.1.1 (other substances). Spike recovery is explicit in ICH Q2(R2) §3.3.1.2 and Eurachem MV §5.6.2, but Eurachem MV's internal numbering of the recovery section is inconsistent (TOC 5.6.2.2; body 5.6.2.3), so cite the section title as well as the number. 'Matrix dilution' is not a standalone requirement; Eurachem MV §5.4.2 and §5.2.3 cover dilution and matrix-matched calibration, and ICH Q2(R2) §3.3.1 requires accuracy in the presence of matrix. All three sources are pharmaceutical/generic analytical, not clinical or SERS-specific; GAP has no item numbers.

**STARD-AI 2025 crosswalk (additional):** none

### C1 — Cohort and specimen description

**Definition:** n, recruitment setting, inclusion/exclusion criteria, disease stage/severity, prevalence, specimen type and storage, and study period.

**Primary**
- **STARD 2015** — Items 5 (prospective/retrospective), 6 (eligibility criteria), 7 (basis of identification), 8 (setting, location and dates), 9 (consecutive/random/convenience series), 19 (flow diagram), 20 (baseline demographic and clinical characteristics), 21a (severity distribution), 21b (alternative diagnoses). *Level: numbered checklist items.* Rationale: Directly specifies how the cohort was recruited, where and when, who was eligible, participant flow, and baseline/severity characteristics.
- **STARD 2015** — Item 3 (scientific and clinical background, including intended use and clinical role). *Level: numbered checklist item.* Rationale: Frames the target population and clinical context that the cohort should represent.
- **QUADAS-2 (2011)** — Domain 1 Patient selection (three signaling questions: consecutive/random sample; case-control design avoided; inappropriate exclusions avoided; plus applicability concern); Domain 4 Flow and timing (all patients included in the analysis). *Level: domain-level (appraisal tool).* Rationale: Appraises whether selection and flow could have introduced bias and whether included patients match the review question; these are bias/applicability judgments, not reporting items.
- **PROBAST (2019)** — Domain 1 Participants: 1.1 (appropriate data sources), 1.2 (appropriate inclusions and exclusions), plus applicability. *Level: numbered signaling questions (appraisal tool).* Rationale: Appraises participant selection and applicability in prediction-model studies; an appraisal tool rather than a reporting checklist.

**Secondary**
- **TRIPOD+AI 2024** — Items 3b (target population and intended purpose), 5a (data sources for development and evaluation; representativeness), 5b (dates), 6a (setting and number/location of centres), 6b (eligibility criteria), 14 (fairness/sociodemographic groups), 20b (characteristics overall and by data source/setting), 21 (participants and outcomes per analysis). *Level: numbered checklist items.* Rationale: Parallel requirements for cohort setting, dates, eligibility, representativeness and baseline characteristics in prediction-model studies.
- **CLAIM 2024** — Items 7 (data sources), 8 (inclusion/exclusion criteria; consecutive, random or convenience series; setting and dates), 35 (numbers of patients/examinations included and excluded, with flowchart), 36 (demographic and clinical characteristics of cases in each partition and dataset). *Level: numbered checklist items (imaging-specific).* Rationale: Parallel cohort and flow reporting for AI medical-imaging studies; analogous for SERS spectra.
- **Eurachem/CITAC QAC 2026** — §18 Sampling; §19 Sample handling and storage (identity, integrity, transport/storage conditions, labels). *Level: numbered sections.* Rationale: Covers specimen identity, integrity and storage/transport conditions at the analytical-laboratory level; not a clinical cohort-reporting checklist.
- **Eurachem MV 2025** — §4.7 Sampling and sample handling in relation to method validation (including §4.7.5 sample receipt and handling). *Level: numbered section.* Rationale: Addresses sampling, storage, homogenisation and subsampling as part of validation; supports the specimen-handling component of C1.

**Caveat:** STARD 2015 covers recruitment, eligibility, setting/dates, flow and severity, but does not explicitly require specimen type, storage/handling or prevalence. Specimen type/storage is covered only by Eurachem QAC §19 and Eurachem MV §4.7 at the analytical-laboratory level; TRIPOD+AI item 7 covers data pre-processing, not specimen storage. Prevalence is not a standalone STARD item; it is derivable from STARD items 19-21 and 23, so reporting it directly is an addition. QUADAS-2 and PROBAST are appraisal tools, not reporting checklists, and their participant domains concern bias/applicability. If the study is a prediction-model study, TRIPOD+AI 5a/5b/6a/6b/20b should be added; if AI-based, CLAIM 7/8/35/36 and STARD-AI 7, 8, 9, 10, 11, 24, 25, 26a, 26b, 28 are relevant.

**STARD-AI 2025 crosswalk (additional):** 7; 8; 9; 10; 11; 24; 25; 26a; 26b; 28

### C2 — Reference standard and blinding

**Definition:** The truth standard against which the SERS result was compared, its certainty, and whether readers/analysts and reference-standard assessors were blinded.

**Primary**
- **STARD 2015** — Items 10b (reference standard in sufficient detail to allow replication), 11 (rationale for choosing the reference standard), 12b (reference-standard cut-offs, pre-specified vs exploratory), 13a (whether clinical information and reference-standard results were available to index-test readers), 13b (whether clinical information and index-test results were available to reference-standard assessors), 22 (interval and interventions between index test and reference standard). *Level: numbered checklist items.* Rationale: Directly specifies the reference standard, its rationale and cut-offs, the availability of information that operationalises blinding, and the timing between index test and reference standard.
- **QUADAS-2 (2011)** — Domain 2 Index test(s) (index-test results interpreted without knowledge of the reference standard); Domain 3 Reference standard (likely to correctly classify the target condition; interpreted without knowledge of the index test); Domain 4 (appropriate interval; same reference standard). *Level: domain-level (appraisal tool).* Rationale: Appraises reference-standard accuracy/certainty, blinding and timing; these are quality judgments rather than reporting items. The Domain 2 threshold question is mapped under C5.
- **PROBAST (2019)** — Domain 2 Predictors: 2.2 (predictor assessment without knowledge of outcome data); Domain 3 Outcome: 3.1 (appropriate determination), 3.2 (pre-specified or standard definition), 3.3 (predictors excluded from outcome definition), 3.4 (similar determination for all), 3.5 (outcome determined without knowledge of predictor information), 3.6 (appropriate time interval). *Level: numbered signaling questions (appraisal tool).* Rationale: Appraises outcome/reference-standard definition, certainty, blinding and timing in prediction-model studies.

**Secondary**
- **TRIPOD+AI 2024** — Items 8a (outcome definition, including reference standard/ground truth), 8b (outcome-assessor qualifications and training), 8c (blinding of outcome assessment), 9b (blinding of predictor assessment to outcome), 9c (predictor-assessor qualifications). *Level: numbered checklist items.* Rationale: Parallel outcome/reference-standard, assessor-qualification and blinding reporting for prediction-model studies.
- **CLAIM 2024** — Items 14 (definition of the method used to obtain the reference standard), 15 (rationale for choosing the reference standard, including errors/biases/limitations), 16 (source of reference-standard annotations; number and qualifications of annotators; training), 17 (annotation of the test set), 18 (inter- and intrarater variability). *Level: numbered checklist items (imaging-specific).* Rationale: Detailed reference-standard and annotator reporting for AI medical imaging; analogous for SERS reference standards and spectral readers.

**Caveat:** STARD 2015 captures blinding as 'whether clinical information and reference-standard results were available' (items 13a/13b) rather than as a named 'blinding' item. Reference-standard 'certainty' maps to QUADAS-2 Domain 3 ('likely to correctly classify'), STARD 11 (rationale) and CLAIM 15 (errors, biases and limitations); TRIPOD+AI 8b/8c/9b and CLAIM 16 address assessor qualifications and independence. STARD 12b covers reference-standard cut-offs; index-test cut-offs and threshold pre-specification (STARD 12a; QUADAS-2 Domain 2) are mapped under C5. QUADAS-2 and PROBAST are appraisal tools, not reporting checklists. No SERS-specific guidance addresses reference standards or blinding; the SERS-specific issue is that the reference standard may be histopathology, PCR or clinical criteria and the spectral reader may be an analyst or an algorithm, so 'blinding' must be specified for both.

**STARD-AI 2025 crosswalk (additional):** 15c; 16a; 16b; 16c; 17a; 17b; 27

### C3 — Patient-level data partitioning

**Definition:** Unit of splitting (patient, specimen, spectrum), split proportions, and a statement that preprocessing and feature selection were fitted on training data only.

**Primary**
- **TRIPOD+AI 2024** — Items 7 (data pre-processing, feature engineering/reduction), 10 (sample size separately for development and evaluation), 11 (missing data; imputation separately for training and test data), 12a (whether and how data were partitioned; no data leakage; multiple records/samples from the same individual must not leak across partitions), 12c (model type, all model-building steps, hyperparameter tuning and internal validation; same fold for multiple records of an individual), 13 (class imbalance), 16 (differences between development and evaluation data). *Level: numbered checklist items.* Rationale: The strongest direct reporting items for patient-level partitioning, leakage, preprocessing/feature selection and sample size in model development and evaluation.
- **CLAIM 2024** — Items 19 (how data were assigned to partitions, proportions and justification, systematic differences, class imbalance, established splits), 20 (level at which partitions are disjoint; patient-level or higher recommended), 21 (intended size of the testing set), 9 (data preprocessing), 12 (missing data), 32 (evaluation on internal data), 33 (testing on external data). *Level: numbered checklist items (imaging-specific).* Rationale: The most explicit guidance that partitions should be disjoint at the patient level or higher and that split proportions should be reported; written for imaging but directly applicable to patient-level SERS splits.
- **PROBAST (2019)** — Domain 4 Analysis: 4.2 (continuous/categorical predictors handled appropriately), 4.3 (all enrolled participants included), 4.4 (missing data handled appropriately), 4.5 (avoid predictor selection based on univariable analysis), 4.8 (overfitting and optimism accounted for), 4.9 (predictors and weights correspond to multivariable analysis). *Level: numbered signaling questions (appraisal tool).* Rationale: Appraises analysis, overfitting and missing-data handling; these are bias judgments rather than reporting requirements.

**Secondary**
- **ICH Q2(R2) (2023)** — §2.5 (Considerations for Multivariate Analytical Procedures); §3.2.2.3 (Multivariate Calibration). *Level: numbered sections.* Rationale: Describes calibration data, internal testing/optimisation and a validation set with independent samples for multivariate spectral models; sample-level rather than patient-level, but directly relevant to SERS chemometrics.
- **STARD-AI 2025** — Items 15b (training, validation, testing and external evaluation, with sample sizes), 25 (baseline characteristics of training, validation and test sets), 29 (differences of external evaluation from training/validation/test sets). *Level: numbered checklist items (AI-specific; see STARD-AI crosswalk).* Rationale: Adds explicit AI-specific partitioning and dataset-characteristic reporting.
- **STARD 2015** — Item 14 (methods for estimating or comparing measures of accuracy) and item 17 (analyses of variability, pre-specified vs exploratory) are the only indirect anchors. *Level: indirect only.* Rationale: STARD 2015 has no patient-level partitioning, training/test leakage or preprocessing-leakage item.

**Caveat:** STARD 2015 has no item for patient-level data partitioning or training/test leakage; C3 is essentially an AI/ML extension. TRIPOD+AI 12a/12c are the strongest direct items; CLAIM 19/20 are the most explicit that partitions should be disjoint at the patient level or higher; PROBAST 4.8 and 4.3-4.5 are appraisal questions, not reporting requirements. 'Preprocessing/feature selection fitted on training data only' maps to TRIPOD+AI 7 + 12a + 12c ('no data leakage'; replay all model-building steps during internal validation) and CLAIM 9 + 19; neither uses the exact 'fitted on training only' wording. ICH Q2(R2) §2.5 addresses sample-level calibration/internal-test/validation splits, not patient-level splitting. For SERS spectra, the unit of splitting (patient, specimen, spot or spectrum) and the risk of same-patient spectra leaking across sets should be stated explicitly.

**STARD-AI 2025 crosswalk (additional):** 14; 15b; 25; 29

### C4 — Independent or external validation

**Definition:** Type of validation (held-out, independent cohort, external cohort, prospective, multicentre), site and period, and n.

**Primary**
- **TRIPOD+AI 2024** — Items 5a (data sources separately for development and evaluation; representativeness), 12a (data partitioning and internal-external cross-validation), 12g (for external validation, how model predictions were calculated), 16 (differences between development and evaluation data in setting, eligibility, outcome and predictors), 20c (comparison with development data), 23a (performance estimates for all evaluations, clearly indicating which data were used). *Level: numbered checklist items.* Rationale: Most directly requires separate descriptions of development and evaluation data, their differences, and which data underpin each performance estimate; 12g explicitly addresses external-validation studies.
- **CLAIM 2024** — Items 32 (evaluation on internal data, including differences from the training set), 33 (testing on external data; if none, note and justify this limitation; differences from the training set), 19-20 (partitions and disjointness), 7 (data sources), 5 (prospective or retrospective), 21 (intended size of the testing set). *Level: numbered checklist items (imaging-specific).* Rationale: Explicitly separates internal and external testing, asks authors to justify the absence of external testing, and requires the testing-set size; directly transferable to SERS classifiers.
- **PROBAST (2019)** — Step 2 (classify the evaluation as development only, development and validation, or validation only; validation is external validation in other participants); Domain 4 narrative (describe whether and how the model was validated internally or externally) and 4.8 (overfitting/optimism). *Level: step/domain-level (appraisal tool).* Rationale: Provides an appraisal classification of validation type and overfitting, but has no numbered external-validation signaling question.

**Secondary**
- **STARD-AI 2025** — Items 15b (training, validation, testing and external evaluation, with sample sizes), 25 (test-set characteristics), 28 (whether datasets represent the intended-use population), 29 (assessment of how an external evaluation dataset differs from training/validation/test sets). *Level: numbered checklist items (AI-specific).* Rationale: The most specific recent external-evaluation items for AI diagnostic accuracy studies.
- **STARD 2015** — Items 5 (prospective vs retrospective), 19 (flow diagram), 22 (interval between index test and reference standard) are only indirect/contextual. *Level: numbered checklist items (indirect only).* Rationale: STARD 2015 has no external-validation item; it reports a single diagnostic accuracy study.
- **QUADAS-2 (2011)** — Applicability concerns in Domains 1-3 (participants, index test, reference standard match the review question). *Level: domain-level (appraisal tool; indirect).* Rationale: Addresses generalisability to the review question, not whether an external validation cohort was used; there is no external-validation domain.
- **TRIPOD+AI 2024** — Items 6a (number/location of centres), 12d (clustering/heterogeneity), 21 (participants and events per analysis), 5b (dates). *Level: numbered checklist items.* Rationale: Supports reporting of site, period, multicentre design and sample size for the validation/evaluation set.
- **ICH Q2(R2) (2023)** — §2.5 (independent validation set for multivariate calibration). *Level: numbered section.* Rationale: Sample-level independent validation for SERS chemometrics, not clinical external validation of a diagnostic classifier.
- **GAP (Bell et al. 2020)** — §4 (validation step; RMSEP on a validation data set). *Level: section/parameter-level.* Rationale: Recommends validating a SERS calibration on samples unknown to the calibration; not patient-level external validation.

**Caveat:** This is the weakest fit to the current Table 6 footnote. STARD 2015 has no external-validation item; QUADAS-2 has no external-validation domain and its applicability domains concern match to the review question, not whether an external cohort was used; PROBAST classifies validation type at Step 2 and discusses it in Domain 4 but has no numbered external-validation signaling question. The strongest item-level mappings are TRIPOD+AI 5a/12a/16/23a, CLAIM 33 and STARD-AI 15b/29. Recommendation: revise Table 6 C4 to lead with TRIPOD+AI 2024 and CLAIM 2024 (plus STARD-AI 2025), treating STARD 2015 and QUADAS-2 as contextual/indirect only. Also define whether 'independent validation' means a held-out test set (internal) or an external cohort: TRIPOD+AI uses 'evaluation data' and distinguishes development from evaluation; CLAIM 32/33 explicitly separates internal from external testing; report site, period and n via TRIPOD+AI 5a/5b/6a/21 and STARD 8/19-20.

**STARD-AI 2025 crosswalk (additional):** 15b; 25; 28; 29

### C5 — Performance metrics with uncertainty

**Definition:** Sensitivity, specificity, AUC or accuracy with 95% confidence intervals; sample size; prespecified threshold; calibration for prediction models.

**Primary**
- **STARD 2015** — Items 12a (definition and rationale for index-test cut-offs, distinguishing pre-specified from exploratory), 14 (methods for estimating or comparing measures of diagnostic accuracy), 17 (analyses of variability, pre-specified vs exploratory), 18 (intended sample size and how it was determined), 23 (cross-tabulation of index-test results by reference-standard results), 24 (estimates of diagnostic accuracy and their precision, such as 95% confidence intervals). *Level: numbered checklist items.* Rationale: Directly requires accuracy estimates with precision, the methods used, the cut-off definition and the intended sample size.
- **TRIPOD+AI 2024** — Items 12e (all measures and plots used to evaluate model performance, including discrimination, calibration and clinical utility, and comparison of models), 15 (model output and thresholds, with rationale and identification), 21 (participants and outcomes in each analysis), 23a (performance estimates with confidence intervals, including key subgroups and which data were used). *Level: numbered checklist items.* Rationale: Directly requires performance measures with confidence intervals, calibration and a justified threshold, and distinguishes development from evaluation performance.
- **CLAIM 2024** — Items 28 (metrics of model performance and clinical relevance), 29 (statistical measures of significance and uncertainty; software), 37 (performance metrics and uncertainty against the reference standard across partitions and subgroups), 38 (diagnostic accuracy and precision, 95% confidence intervals, ROC/calibration, class imbalance), 21 (intended size of the testing set). *Level: numbered checklist items (imaging-specific).* Rationale: Parallel AI-imaging performance, uncertainty, calibration and testing-set sample-size items.
- **PROBAST (2019)** — Domain 4 Analysis: 4.1 (reasonable number of participants with the outcome), 4.7 (relevant performance measures evaluated appropriately), 4.8 (overfitting and optimism accounted for). *Level: numbered signaling questions (appraisal tool).* Rationale: Appraises whether performance measures and sample size are adequate and whether optimism was addressed; not a reporting checklist.
- **QUADAS-2 (2011)** — Domain 2 Index test(s): 'If a threshold was used, was it pre-specified?'. *Level: domain-level (appraisal tool).* Rationale: Appraises pre-specification of the classification threshold; directly relevant to the framework's 'prespecified threshold' component.

**Secondary**
- **STARD 2015** — Items 15 (indeterminate results) and 16 (missing data). *Level: numbered checklist items.* Rationale: These determine the denominators and can bias accuracy estimates if not reported.
- **TRIPOD+AI 2024** — Items 10 (sample size), 12d (heterogeneity/clusters), 14 (fairness/subgroups). *Level: numbered checklist items.* Rationale: Sample-size justification, subgroup/fairness performance and heterogeneity across sites.
- **CLAIM 2024** — Items 36 (characteristics per partition/dataset) and 39 (failure analysis and confusion matrix). *Level: numbered checklist items (imaging-specific).* Rationale: Subgroup description and error analysis supplement aggregate performance metrics.
- **ICH Q2(R2) (2023)** — §3.3.1.4 (accuracy as mean percent recovery with confidence interval; RMSEP for multivariate procedures); §3.3.2.4 (SD, RSD and confidence interval). *Level: numbered sections.* Rationale: Analytical performance with uncertainty for quantitative SERS (recovery, RMSEP, precision) rather than clinical sensitivity/specificity.
- **Eurachem MV 2025** — §5.8 Measurement uncertainty. *Level: numbered section.* Rationale: Measurement uncertainty for analytical results; complements clinical performance uncertainty.
- **STARD-AI 2025** — Items 22 (sample size), 31 (estimates of diagnostic accuracy and their precision), 15c (cut-offs pre-specified vs exploratory), 23 (error analysis and bias/fairness), 30 (cross-tabulation). *Level: numbered checklist items (AI-specific).* Rationale: AI-specific performance/precision and fairness items.

**Caveat:** AUC with 95% CI and a pre-specified threshold are explicit in STARD 24 and 12a (and QUADAS-2 Domain 2 for threshold). Calibration is explicit in TRIPOD+AI 12e/23a and CLAIM 38, and appears in PROBAST Domain 4's performance-measures prompt (not a numbered signaling question), but not in STARD 2015, which focuses on accuracy estimates. Sample size is STARD 18, TRIPOD+AI 10/21 and CLAIM 21; 'test-set sample size' specifically is CLAIM 21/TRIPOD+AI 10. No guidance prescribes one metric set for SERS: TRIPOD+AI 12e expects discrimination and calibration for prediction models, while STARD 24 expects accuracy and precision. For SERS classifiers, report both analytical (LOD/RSD) and clinical (sensitivity/specificity/AUC with CIs) metrics where applicable. QUADAS-2 and PROBAST are appraisal tools, not reporting checklists.

**STARD-AI 2025 crosswalk (additional):** 15c; 22; 23; 30; 31

### C6 — Transparency and reproducibility

**Definition:** Participant flow and exclusions, protocol/pre-registration (or a statement that none exists), and data/code availability (or the access route and restrictions).

**Primary**
- **STARD 2015** — Items 19 (flow of participants, using a diagram), 26 (study limitations), 28 (registration number and name of registry), 29 (where the full study protocol can be accessed), 30 (sources of funding and other support; role of funders); items 15-16 (indeterminate and missing data). *Level: numbered checklist items.* Rationale: Directly covers participant flow, registration, protocol access and funding; STARD 2015 has no data- or code-availability item.
- **TRIPOD+AI 2024** — Items 17 (ethics), 18a (funding), 18b (conflicts of interest), 18c (protocol), 18d (registration), 18e (data sharing, including conditions/restrictions), 18f (code sharing, including data-cleaning, feature-engineering, model-building and evaluation code), 20a (participant flow), 22 (full model details, formula/code/API), 26 (limitations). *Level: numbered checklist items.* Rationale: The most complete transparency/reproducibility set, including protocol, registration, data sharing, code sharing and model specification.
- **CLAIM 2024** — Items 34 (clinical trial registration), 35 (numbers of patients/examinations included and excluded, with flowchart), 42 (reference to the full study protocol or technical details), 43 (availability of software, trained model and/or data; code deposited in a public repository), 44 (funding and role of funders). *Level: numbered checklist items (imaging-specific).* Rationale: Parallel transparency items for AI medical-imaging studies; item 43 explicitly covers code and data availability.

**Secondary**
- **STARD-AI 2025** — Items 6 (ethics approval), 24 (flow), 36 (registration), 37 (protocol), 38 (funding), 39 (commercial interests), 40a (availability of datasets and code, including restrictions on reuse), 40b (whether outputs are stored, auditable and available for evaluation). *Level: numbered checklist items (AI-specific).* Rationale: Adds AI-specific transparency items, including restrictions on data/code reuse and external auditability.
- **Eurachem/CITAC QAC 2026** — §25 Reporting results (accuracy, clarity, information needed for interpretation; sampling information; decision rule); §31 Data handling and control (capture, storage, retrieval, processing of data; audit trails). *Level: numbered sections.* Rationale: Analytical-laboratory reporting and data-integrity requirements; not clinical study reporting.
- **Eurachem MV 2025** — §4.3 Validation plan and report. *Level: numbered section.* Rationale: Documented validation plan and report; analytical rather than clinical reporting.
- **PROBAST (2019)** — Domain 4 Analysis: 4.3 (all enrolled participants included) and 4.4 (missing data handled appropriately); QUADAS-2 Domain 4 (flow and timing). *Level: appraisal tool.* Rationale: Appraises attrition/missing data and flow; not a reporting item.

**Caveat:** 'Data and code availability' is absent from STARD 2015 (items 28-30 cover registration, protocol and funding only); it is explicit in TRIPOD+AI 18e/18f, CLAIM 43 and STARD-AI 40a/40b. Participant flow is STARD 19, TRIPOD+AI 20a and CLAIM 35. Protocol/pre-registration is STARD 28/29, TRIPOD+AI 18c/18d, CLAIM 34/42 and STARD-AI 36/37. For clinical data, data sharing may be restricted or available only on request; TRIPOD+AI 18e and CLAIM 43 allow conditions/restrictions, and STARD-AI 40a explicitly asks about restrictions. Eurachem QAC/MV reporting requirements are analytical-laboratory reporting, not clinical study reporting. STARD 2015 also lacks an ethics item, while TRIPOD+AI 17 and STARD-AI 6 include one. The framework should state which C6 components are mandatory and which are conditional.

**STARD-AI 2025 crosswalk (additional):** 6; 24; 36; 37; 38; 39; 40a; 40b

## 6. STARD-AI (2025) — does it exist, and should it be mentioned?

**Yes.** STARD-AI is a published reporting guideline:

- **Citation:** Sounderajah V, Guni A, Liu X, Collins GS, Karthikesalingam A, Markar SR, Golub RM, Denniston AK, Shetty S, Moher D, Bossuyt PM, Darzi A, Ashrafian H; STARD-AI Steering Committee. The STARD-AI reporting guideline for diagnostic accuracy studies using artificial intelligence. Nat Med. 2025;31(10):3283-3289.
- **DOI:** 10.1038/s41591-025-03953-8; **PMID:** 40954311. Published online 15 September 2025; Nature Medicine 2025;31(10):3283-3289.
- **Checklist:** 40 items (including subitems); 4 items modified from STARD 2015 (items 1, 3, 7 and 25) and 14 new items (6, 11, 12, 13, 14, 15b, 15d, 23, 28, 29, 35, 39, 40a and 40b).
- **Verification:** Verified from the Nature Medicine article (HTML) and Supplementary Table 2 (downloadable STARD-AI checklist, MOESM3 PDF); citation metadata from Europe PMC; correction details from the Nature Medicine correction record and the UMC Utrecht research portal.
- **Correction:** An Author Correction was published in 2026 (Nat Med. 2026;32(9):3493; doi:10.1038/s41591-026-04570-9; PMID 42443516). The correction adds Melissa McCradden to the STARD-AI Steering Committee consortium list; it does not change the checklist.
- **Current manuscript status:** Already cited in the current §5.3 draft (ref key sounderajahv2025; refs_pool.json entry verified) and used to lead C4 alongside TRIPOD+AI and CLAIM. Table 6 and Supplementary Table S6 still need to reflect it.

**Should it be mentioned?** **Yes.** Keep STARD-AI alongside STARD 2015 in §5.3 and add its items to Table 6 / Supplementary Table S6 for C3, C4, C5 and C6. It is directly relevant to AI/ML-based SERS classifiers because it adds dataset-level eligibility, data source/annotation, acquisition/preprocessing, training/validation/testing/external-evaluation sample sizes, test-set characteristics, representativeness and data/code availability. It should not replace STARD 2015 for non-AI diagnostic accuracy studies, nor replace TRIPOD+AI when the primary aim is development/evaluation of a multivariable prediction model. If the framework wants to stay within eight guidance families, cite STARD-AI in the text as a complementary AI-specific extension rather than adding it to every table row.

**STARD-AI crosswalk (additional; not part of the eight-guidance brief):**

| Framework item | STARD-AI 2025 items |
|---|---|
| C1 | 7 (eligibility at participant and data level); 8 (basis of identification); 9 (setting, location, dates); 10 (consecutive/random/convenience series); 11 (data source); 24 (flow diagram); 25 (baseline demographic, clinical and technical characteristics of training/validation/test sets); 26a (severity distribution); 26b (alternative diagnoses); 28 (datasets represent intended-use population) |
| C2 | 15c (index-test cut-offs, pre-specified vs exploratory); 16a-16c (reference standard detail, rationale, cut-offs); 17a-17b (information available to index-test readers and reference-standard assessors; blinding); 27 (interval between index test and reference standard) |
| C3 | 14 (data acquisition protocols and pre-processing); 15b (training, validation, testing and external evaluation, with sample sizes); 25 (characteristics of training/validation/test sets); 29 (differences of external evaluation dataset) |
| C4 | 15b (training/validation/testing/external evaluation, with sample sizes); 25 (test-set characteristics); 28 (representativeness of datasets); 29 (differences of external evaluation dataset) |
| C5 | 15c (cut-offs); 22 (intended sample size); 23 (performance error analysis and bias/fairness assessments); 30 (cross-tabulation); 31 (estimates of diagnostic accuracy and precision, e.g. 95% CI) |
| C6 | 6 (ethics approval); 24 (flow diagram); 36 (registration); 37 (protocol); 38 (funding); 39 (commercial interests); 40a (availability of datasets and code, including restrictions); 40b (outputs stored, auditable and available for evaluation) |
| A1-A6 | No direct analytical items (no substrate, EF, acquisition/calibration, LOD, precision, internal-standard or selectivity/recovery items). A2 has only generic analogues in items 13-14 (devices/software; data-acquisition protocols and preprocessing). |

**Caveats specific to STARD-AI:** (i) it is AI-centred diagnostic accuracy guidance, not an analytical-validation guideline; (ii) the STARD-AI paper itself says that if the primary aim is development/evaluation of a multivariable prediction model, TRIPOD+AI (or TRIPOD-LLM) is more appropriate, and CLAIM may be considered for medical-imaging AI; (iii) it adds no substrate, EF, acquisition/calibration, LOD, precision, internal-standard or selectivity/recovery items, so it does not fill A1–A6; (iv) the 2026 Author Correction is a consortium-list correction only. It is best cited as a complementary AI-specific extension alongside STARD 2015, not as a replacement for it or for TRIPOD+AI.

## 7. Recent (2025–2026) SERS reviews suitable for §5.3

All entries below were verified through Europe PMC (title, authors, journal, volume/issue/pages, publication type = Review) and OpenAlex; DOIs were resolved where the publisher allowed automated access. The two recommended reviews are **already cited in the current §5.3 draft** (keys parkjg2026 and luz2026; refs_pool.json entries verified); the two alternates are not currently cited.

### Recommended

**1. Park JG, Park W, Choi S, Lee S, Kim M. AI/ML-Assisted SERS Biosensing for Biomolecular Detection: From Direct Spectral Response to Integrated Diagnostic Systems. Biosensors (Basel). 2026;16(6):346.**

- **DOI:** 10.3390/bios16060346; **PMID:** 42345902; **PMCID:** PMC13296749
- **Verified via:** Europe PMC record; OpenAlex; DOI resolves to MDPI (HTTP 200); full text read from PMC13296749.
- **Why it fits §5.3:** Review of AI/ML-assisted SERS biosensing from an integrated-system perspective. It explicitly cites STARD-AI, states that dataset definition, preprocessing, test-set composition, model evaluation, bias and generalisability should be reported, and calls for reproducibility to be evaluated at spot-to-spot, substrate-to-substrate, batch-to-batch and instrument-to-instrument levels. It is the closest recent review to the manuscript's reporting/validation argument but is a systems review, not a corpus audit or item-level framework.
- **Current manuscript status:** not cited. Already incorporated in the current §5.3 draft (ref key parkjg2026; refs_pool.json entry verified). No further action needed; the text already positions it among prior reviews and differentiates the present survey's corpus audit and 12-item framework.

**2. Lu Z, Wang J, Yan S. Quantitative Surface-Enhanced Raman Spectroscopy: Challenges, Strategies, and Prospects. Molecules. 2026;31(1):191.**

- **DOI:** 10.3390/molecules31010191; **PMID:** 41515486; **PMCID:** PMC12787794
- **Verified via:** Europe PMC record; OpenAlex; DOI resolves to MDPI (HTTP 200).
- **Why it fits §5.3:** Review focused on quantitative SERS challenges (robust, reliable and quantitative measurement in real-world applications, including calibration and reproducibility); supports the analytical A1-A6 rationale and the claim that quantification/reproducibility is a central barrier.
- **Current manuscript status:** not cited. Already incorporated in the current §5.3 draft (ref key luz2026; refs_pool.json entry verified) in the quantitative-SERS/internal-standard sentence. No further action needed.

### Verified alternates

**A1. Luo R, Jiao S, Nair JB, Ghosh A, Kamiak K, Popp J, Cialla-May D, Bocklitz T. Current trends in machine learning for surface-enhanced Raman spectroscopy. Analyst. 2026;151(12):3357-3367.**

- **DOI:** 10.1039/d5an01346a; **PMID:** 42207133
- **Verified via:** Europe PMC record; OpenAlex; the RSC DOI returned HTTP 403 to an automated HEAD request from this environment (bot protection), but the record is indexed in Europe PMC.
- **Why it may be useful:** Recent review of ML for SERS (baselines, deep learning, generative models, LLMs); useful if a 2025-2026 ML-SERS citation is wanted for C3-C5 context.

**A2. Yang Y, Zhao Y. Surface-Enhanced Raman Spectroscopy for Viral Diagnostics: Principles, Strategies, Clinical Challenges, and Future Directions. Chem Rev. 2026;126(15):8694-8742.**

- **DOI:** 10.1021/acs.chemrev.6c00201; **PMID:** 42584103; **PMCID:** PMC13474570
- **Verified via:** Europe PMC record; OpenAlex; PMC13474570 full text available.
- **Why it may be useful:** Recent Chemical Reviews review of SERS for viral diagnostics; discusses reproducibility, biological complexity and standardised clinical translation. Disease-specific but useful as a recent clinical-translation citation.

**Verification note:** All four reviews are indexed in Europe PMC with the stated titles, journals, volumes, pages and publication years, and are marked as Review in the Europe PMC publication-type list; metadata was cross-checked in OpenAlex. Crossref API returned HTTP 429 (rate limit) from this environment, so verification used Europe PMC/OpenAlex and DOI resolution instead. The two recommended reviews have already been added to the current §5.3 draft (ref keys parkjg2026 and luz2026; verified in refs_pool.json), together with STARD-AI (sounderajahv2025); the two alternates are not currently cited.

## 8. Recommended revisions to Table 6 and §5.3

These are suggestions for the lead; no manuscript file was edited. The current Table 6 and §5.2/§5.3 text (as revised during this task at 15:19) were checked against the verified mapping. The revised §5.2/§5.3 text already implements the main corrections listed below; the remaining gaps are Table 6 and Supplementary Table S6.

1. Status note: the manuscript parts were revised concurrently during this task (§5.2/§5.3 in 05_discussion.md at 15:19; refs_pool.json at 15:19). The current §5.2/§5.3 text already implements the main mapping corrections: A4 anchored in ICH Q2(R2) precision and Eurachem MV §5.7; A5 in Eurachem MV §5.2.3; A2 draws on Eurachem/CITAC QAC equipment/calibration sections; C4 led by TRIPOD+AI, CLAIM 2024 and STARD-AI; GAP described as unnumbered; QUADAS-2/PROBAST described as appraisal tools mapping to C1-C5, not C4. No further §5.2/§5.3 text change is required for these points; this note confirms the mapping.
2. Table 6 still uses the older shorthand mapping (for example C4: STARD 2015, TRIPOD+AI, QUADAS-2; C1/C2: STARD 2015, QUADAS-2; C3: TRIPOD+AI, PROBAST; C6: STARD 2015, TRIPOD+AI, CLAIM 2024). Align Table 6 with the revised §5.2 text and/or populate Supplementary Table S6 (item-level provenance) from the per-item mapping in this note.
3. Table 6, C4: change the mapping to lead with TRIPOD+AI (5a, 12a, 12g, 16, 23a), CLAIM 2024 (32-33) and STARD-AI (15b, 29), and treat STARD 2015/QUADAS-2 as contextual/indirect only. The §5.2 text already does this; Table 6 has not yet been updated.
4. Table 6, C1-C6: expand CLAIM 2024 beyond C6 where an AI/ML classifier is used (C1: 7, 8, 35, 36; C2: 14-18; C3: 19-21; C4: 32-33; C5: 28, 29, 37, 38) and PROBAST 2019 beyond C3/C5 (C1: 1.1-1.2; C2: 2.2, 3.1-3.6; C3: 4.2-4.5, 4.8, 4.9; C4: Step 2/Domain 4). Label CLAIM as imaging-specific and PROBAST as an appraisal tool. Consider adding STARD-AI to C3-C6.
5. Table 6, analytical/quality mappings: add Eurachem/CITAC QAC 2026 §11/§22/§23/Annex B to A2; QAC §18/§19 and Eurachem MV §4.7 to C1; and QAC §25/§31 and Eurachem MV §4.3 to C6. A4 is already anchored in ICH Q2(R2)/Eurachem MV in §5.2, and A5 in Eurachem MV §5.2.3.
6. Supplementary Table S6 (item-level provenance): use the primary/secondary/caveat mapping in this note as the source; keep GAP entries labelled section/parameter-level and QUADAS-2/PROBAST entries labelled domain/signaling-question-level. Do not assign item numbers to GAP or QUADAS-2.
7. STARD-AI: already cited in §5.3 (key sounderajahv2025) and used to lead C4; consider adding its items to Supplementary Table S6 for C3-C6. The 2026 Author Correction (Nat Med 2026;32(9):3493) only adds a consortium member and does not change the checklist.
8. Recent reviews: Park et al. (Biosensors 2026;16(6):346; key parkjg2026) and Lu et al. (Molecules 2026;31(1):191; key luz2026) are already cited in §5.3 and present in refs_pool.json; no further action is needed except confirming the rebuilt reference list. The alternates (Luo et al. 2026; Yang & Zhao 2026) remain optional.
9. If the manuscript uses PROBAST for AI-based prediction models, consider adding a note that PROBAST+AI (Moons et al., BMJ 2025;388:e082505; doi:10.1136/bmj-2024-082505) is now available as an updated version; the mapping here follows the brief's PROBAST 2019.
10. Keep the 'proposed'/'basis for consensus' language for the framework (the current §5.2/§5.3 text already does); the mapping shows it is an assembly of existing guidance rather than a consensus standard.

**Current §5.2/§5.3 mapping text (as of 2026-12-22 15:19; excerpt, citation keys removed):** “A1, A2, A4 and A5 extend the Good Analytical Practice parameter list for SERS, with A4 also anchored in ICH Q2(R2) precision and Eurachem MV §5.7 and A5 in Eurachem MV §5.2.3; A3 and A6 correspond to the validation characteristics of ICH Q2(R2) and the Eurachem guides, and A2 draws on Eurachem QAC equipment/calibration sections. C1, C2, C5 and C6 correspond to STARD 2015; C3–C5 incorporate TRIPOD+AI and CLAIM 2024; C4 is led by TRIPOD+AI (5a, 12a, 12g, 16, 23a), CLAIM 2024 (32–33) and STARD-AI (15b, 29), because STARD 2015 has no external-validation item. GAP has no numbered items, so A1, A2 and A5 are mapped at the section/parameter level; QUADAS-2 and PROBAST are appraisal tools rather than reporting checklists, and their domains map to the constructs in C1–C5 (notably C1, C2 and C5) rather than to C4.”

**Assessment:** This revised text is consistent with the verified mapping in this note: A1–A6 are section/parameter-level where GAP is the source; A4/A5/A6 are anchored in ICH/Eurachem; C1/C2/C5/C6 in STARD 2015; C3–C5 in TRIPOD+AI/CLAIM 2024; C4 is led by TRIPOD+AI/CLAIM/STARD-AI; and QUADAS-2/PROBAST are described as appraisal tools mapping to C1–C5, not C4. Remaining gaps: (i) Table 6 still uses the older shorthand mapping (C4: STARD 2015, TRIPOD+AI, QUADAS-2; CLAIM only under C6); (ii) Supplementary Table S6 (item-level provenance) should be populated/checked against Section 5 of this note; (iii) STARD-AI is cited in the text but not yet in Table 6; (iv) Table 6 still lists STARD 2015/QUADAS-2 for C4 while the revised text correctly says C4 is led by TRIPOD+AI/CLAIM/STARD-AI.

## 9. Verification log and limitations

- Downloaded and parsed official PDFs: ICH Q2(R2) (35 pp, adopted 1 Nov 2023, corrections 30 Nov 2023 and 4 Apr 2025); Eurachem MV 3rd ed. 2025 (86 pp); Eurachem/CITAC QAC 4th ed. 2026 (79 pp); TRIPOD+AI Expanded Checklist v7-Feb-2024 (30 pp); QUADAS-2 official tool (3 pp); PROBAST official tool v15/05/2019 (8 pp); STARD-AI Supplementary Table 2 (checklist PDF).
- STARD 2015 checklist extracted from the EQUATOR Network checklist page (30 items) and cross-checked against PMC4623764; Bell et al. 2020 full text read from PMC7154527; CLAIM 2024 full text read from PMC11304031; STARD-AI article and correction checked against Nature Medicine/Europe PMC and the UMC Utrecht research portal.
- Crossref API returned HTTP 429 (rate limit) from this environment. Metadata for the guideline papers and recent reviews was therefore verified via Europe PMC, OpenAlex and direct DOI resolution (where available). DOIs are given so the lead can re-check in Crossref.
- The BMJ full-text page for STARD 2015 returned HTTP 403 to automated access; the EQUATOR checklist and PMC full text were used instead. The RSC DOI for the Analyst review returned HTTP 403 to an automated HEAD request; Europe PMC/OpenAlex indexing was used for that record.
- Eurachem MV 2025 has an internal numbering inconsistency in the recovery section: the TOC lists 5.6.2.2, while the body numbers it 5.6.2.3. Locators in this note cite the section title as well as the number.
- GAP is the manuscript's shorthand; Bell et al. 2020 is a recommendations/perspective article, not a formal checklist, and has no item numbers. Its sections 2-4 and Figure 1 were used as the locator system.
- Manuscript parts were revised concurrently during this task (05_discussion.md and refs_pool.json at 15:19). The current §5.2/§5.3 text and Table 6 were re-read at the end; this note reflects the current draft. The current §5.3 draft already cites STARD-AI (sounderajahv2025) and the two recommended reviews (parkjg2026, luz2026); their refs_pool.json entries were verified. No manuscript files were modified by this task.

**Limitations of this mapping:** (i) the mapping is an expert reading of guidance documents, not a Delphi consensus; (ii) the clinical guidance documents were not written for SERS, and ICH/Eurachem were not written for clinical diagnostics, so some mappings are analogical; (iii) item numbers were verified against the specific versions listed in Section 2 — later corrections/versions should be re-checked; (iv) the recent-review search was a targeted verification exercise, not a systematic search; (v) the framework items were taken as given from the brief/Table 6 and were not re-worded here.

## 10. Full source citations

- **GAP (Bell et al. 2020)** — Bell SEJ, Charron G, Cortés E, Kneipp J, Lamy de la Chapelle M, Langer J, Procházka M, Tran V, Schlücker S. Towards Reliable and Quantitative Surface-Enhanced Raman Scattering (SERS): From Key Parameters to Good Analytical Practice. Angew Chem Int Ed Engl. 2020;59(14):5454-5462. https://doi.org/10.1002/anie.201908154
- **ICH Q2(R2) (2023)** — International Council for Harmonisation. ICH Harmonised Guideline: Validation of Analytical Procedures Q2(R2). Final version adopted 1 November 2023 (error corrections 30 November 2023 and 4 April 2025). Geneva: ICH; 2023. https://ich.org/guidelines/q2/ (PDF: https://ich.org/wp-content/uploads/2026/10/ICH_Q2R2_Guideline_2023_1130_ErrorCorrection_2025.pdf)
- **Eurachem MV 2025** — Cantwell H (ed.). Eurachem Guide: The Fitness for Purpose of Analytical Methods - A Laboratory Guide to Method Validation and Related Topics, 3rd ed. 2025. Available from www.eurachem.org. https://eurachem.org/images/stories/Guides/pdf/MV_guide_3rd_ed_V1_EN.pdf
- **Eurachem/CITAC QAC 2026** — Barwick V, Tsimillis KC (eds). Eurachem/CITAC Guide: Guide to Quality in Analytical Chemistry: An Aid to Accreditation, 4th ed. 2026. ISBN 978-0-948926-40-2. Available from www.eurachem.org. https://eurachem.org/images/stories/Guides/pdf/Eurachem_CITAC_QAC_2026_EN.pdf
- **STARD 2015** — Bossuyt PM, Reitsma JB, Bruns DE, Gatsonis CA, Glasziou PP, Irwig L, et al. STARD 2015: an updated list of essential items for reporting diagnostic accuracy studies. BMJ. 2015;351:h5527. https://doi.org/10.1136/bmj.h5527
- **TRIPOD+AI 2024** — Collins GS, Moons KGM, Dhiman P, Riley RD, Beam AL, Van Calster B, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. BMJ. 2024;385:e078378. https://doi.org/10.1136/bmj-2023-078378
- **QUADAS-2 (2011)** — Whiting PF, Rutjes AWS, Westwood ME, Mallett S, Deeks JJ, Reitsma JB, et al. QUADAS-2: a revised tool for the quality assessment of diagnostic accuracy studies. Ann Intern Med. 2011;155(8):529-536. https://doi.org/10.7326/0003-4819-155-8-201110180-00009
- **PROBAST (2019)** — Wolff RF, Moons KGM, Riley RD, Whiting PF, Westwood M, Collins GS, et al. PROBAST: a tool to assess the risk of bias and applicability of prediction model studies. Ann Intern Med. 2019;170(1):51-58. https://doi.org/10.7326/M18-1376
- **CLAIM 2024** — Tejani AS, Klontzas ME, Gatti AA, Mongan JT, Moy L, Park SH, Kahn CE Jr; CLAIM 2024 Update Panel. Checklist for Artificial Intelligence in Medical Imaging (CLAIM): 2024 Update. Radiol Artif Intell. 2024;6(4):e240300. https://doi.org/10.1148/ryai.240300
- **STARD-AI 2025 (additional)** — Sounderajah V, Guni A, Liu X, Collins GS, Karthikesalingam A, Markar SR, Golub RM, Denniston AK, Shetty S, Moher D, Bossuyt PM, Darzi A, Ashrafian H; STARD-AI Steering Committee. The STARD-AI reporting guideline for diagnostic accuracy studies using artificial intelligence. Nat Med. 2025;31(10):3283-3289. https://doi.org/10.1038/s41591-025-03953-8
- **STARD-AI Author Correction (2026)** — Sounderajah V, et al. Author Correction: The STARD-AI reporting guideline for diagnostic accuracy studies using artificial intelligence. Nat Med. 2026;32(9):3493. https://doi.org/10.1038/s41591-026-04570-9
- **PROBAST+AI (2025), noted but not mapped** — Moons KGM, Damen JAA, Kaul T, et al. PROBAST+AI: an updated quality, risk of bias, and applicability assessment tool for prediction models using regression or artificial intelligence methods. BMJ. 2025;388:e082505. https://doi.org/10.1136/bmj-2024-082505 (PMID 40127903).

**Recent reviews (full citations):**

- Park JG, Park W, Choi S, Lee S, Kim M. AI/ML-Assisted SERS Biosensing for Biomolecular Detection: From Direct Spectral Response to Integrated Diagnostic Systems. Biosensors (Basel). 2026;16(6):346. https://doi.org/10.3390/bios16060346
- Lu Z, Wang J, Yan S. Quantitative Surface-Enhanced Raman Spectroscopy: Challenges, Strategies, and Prospects. Molecules. 2026;31(1):191. https://doi.org/10.3390/molecules31010191
- Luo R, Jiao S, Nair JB, Ghosh A, Kamiak K, Popp J, Cialla-May D, Bocklitz T. Current trends in machine learning for surface-enhanced Raman spectroscopy. Analyst. 2026;151(12):3357-3367. https://doi.org/10.1039/d5an01346a
- Yang Y, Zhao Y. Surface-Enhanced Raman Spectroscopy for Viral Diagnostics: Principles, Strategies, Clinical Challenges, and Future Directions. Chem Rev. 2026;126(15):8694-8742. https://doi.org/10.1021/acs.chemrev.6c00201

---

*Prepared 2026-12-22. Workspace files written: `notes/framework_mapping.md` and `notes/framework_mapping.json` only.*
