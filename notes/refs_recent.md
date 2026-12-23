# Recent SERS biosensor references for the revised review (2024-2026)

**Prepared:** 2026-12-20  
**Scope:** 24 references: 11 primary studies using human clinical specimens (a), 5 quantification/internal-standard/reproducibility/substrate papers (b), 4 assay-format/machine-learning papers (c), and 4 reviews/position papers (d).  
**Reviewer-suggested papers:** all 5 are included (see mapping below).  
**Output file:** `D:\harness\sers_review_v2\notes\refs_recent.md`

## Verification and selection method

- All 24 DOIs were resolved against Crossref on 2026-12-20 via `api.crossref.org/works?filter=doi:...`; author lists, titles, journals, years, volumes, issues and pages/article numbers were taken from the Crossref records.
- Records were cross-checked against PubMed/Europe PMC where indexed (21/24); the three not indexed there (`Lin2026`, `Meng2025`, `Wang2026`) were checked against Crossref plus publisher/OpenAlex pages.
- Descriptions are based on the published abstracts; for `Zhou2024` and `Zhao2024`, the PMC full text was also checked for specimen/cohort details. Claims are limited to what those sources state.
- Open-access status was checked with Unpaywall, Crossref licences, and PubMed/Europe PMC/PMC on 2026-12-20. Where sources disagreed, the conflict is noted in the JSON and in the OA summary below.
- Candidate discovery used the project's Europe PMC SERS corpus (3,998 records) plus targeted Crossref/PubMed/Europe PMC/OpenAlex searches; selection prioritized 2024-2026 papers in the journals named in the brief.

## Counts and category map

| Cat | Focus | n | Keys |
|---|---|---:|---|
| a | Primary clinical human-specimen studies | 11 | Zhao2024, Chen2025a, Linh2024, Zhou2024, Feng2025, Wang2025a, Lee2024a, Cao2026, Choi2026, Gu2024, Cheng2026 |
| b | Quantification / internal standards / reproducibility / substrate advances (including 3 reviewer-suggested papers) | 5 | Meng2024, Wang2025b, Wang2026, Zhang2026, Wan2026 |
| c | Assay formats and machine/deep-learning analysis | 4 | Liu2024, Low2025, Lee2024b, Chen2025b |
| d | Reviews and position papers (including 2 reviewer-suggested papers) | 4 | Lin2026, Meng2025, CiallaMay2024, Culha2026 |
| **Total** | | **24** | |

### Reviewer-suggested DOI mapping

| Suggested DOI | Key | Cat | Note |
|---|---|---|---|
| `10.26599/NR.2026.94908347` | Lin2026 | d | 2026 Nano Research perspective on semiconductor SERS; standardization gaps. |
| `10.1007/s12598-025-03558-7` | Meng2025 | d | 2025 Rare Metals review on noble metal-semiconductor SERS nanohybrids. |
| `10.1002/anie.202407597` | Meng2024 | b | 2024 Angew primary substrate/quantification study; aromatic amines, not clinical. |
| `10.34133/research.0841` | Wang2025b | b | 2025 Research primary substrate study; simulated breath, not clinical. |
| `10.1016/j.matt.2026.102752` | Wang2026 | b | 2026 Matter materials review (MAX phases/MXenes); not a SERS clinical study. |

## Reference table

| Key | Cat | Type | Full citation | What the paper actually did (from abstract/full text) | OA |
|---|---|---|---|---|---|
| Zhao2024 | a | Primary | Zhao X, Liu X, Chen D, et al. Plasmonic trimers designed as SERS-active chemical traps for subtyping of lung tumors. Nature Communications. 2024;15(1):5855. DOI: 10.1038/s41467-024-50321-0. | Designed Au@Al2O3-Au-Au@Al2O3 plasmonic trimers in which a central trap particle concentrates probe molecules in the hotspot; achieved 10^-14 M detection of thiol reporters and single-molecule sensitivity by a bi-analyte method. Applied the trimer arrays to fresh human lung tumor tissues, where the signal was sensitive to adenocarcinoma but not to squamous carcinoma or benign cases, supporting SERS-based subtype discrimination. | Gold (CC BY 4.0); PMC11245553 |
| Chen2025a | a | Primary | Chen X, Tang J, Zhao Y, et al. Sensitive phenotyping of serum extracellular vesicles on a SERS-microfluidic platform for early-stage clinical diagnosis of ovarian carcinoma. Biosensors and Bioelectronics. 2025;267:116724. DOI: 10.1016/j.bios.2024.116724. | Developed a multichannel SERS microchip (S-MMEV) with antibody-conjugated SERS probes against CD9, CD81, EpCAM, CD24, CA125 and EGFR to phenotype serum small extracellular vesicles. In clinical serum, the assay differentiated ovarian carcinoma patients from healthy controls, including early-stage (I–II) disease, with AUC 0.9467 and higher sensitivity than conventional methods. | Green (SSRN preprint only) |
| Linh2024 | a | Primary | Linh VTN, Kim H, Lee MY, et al. 3D plasmonic hexaplex paper sensor for label-free human saliva sensing and machine learning-assisted early-stage lung cancer screening. Biosensors and Bioelectronics. 2024;244:115779. DOI: 10.1016/j.bios.2023.115779. | Fabricated a 3D plasmonic hexaplex nanostructure on paper (3D-PHP) integrated with a commercial saliva collection tube for label-free SERS of human saliva. In patient salivary samples, a logistic-regression model classified benign versus malignant lung disease, and spectral features were examined by lung-cancer stage. | Hybrid (CC BY 4.0) |
| Zhou2024 | a | Primary | Zhou Q, Niu X, Zhang Z, et al. Glycan Profiling in Small Extracellular Vesicles with a SERS Microfluidic Biosensor Identifies Early Malignant Development in Lung Cancer. Advanced Science. 2024;11(33):e2401818. DOI: 10.1002/advs.202401818. | Developed a microfluidic SERS assay (EV-GLYPH) that captures plasma small extracellular vesicles with anti-MUC1 and profiles glycans using lectin/antibody SERS nanotags. In a 40-patient cohort (20 benign lung disease, 20 early-stage NSCLC), the assay differentiated early malignant from benign lung nodules; additional healthy and late-stage NSCLC cohorts were also profiled. | Gold (CC BY 4.0); PMC11434045 |
| Feng2025 | a | Primary | Feng X, Zhang W, Chang-Hao Tsao S, et al. Integrated Chemical Array and SERS Profiling of Plasma Small Extracellular Vesicles for Breast Cancer Diagnosis. Nano Letters. 2025;25(42):15331-15339. DOI: 10.1021/acs.nanolett.5c04034. | Combined amphiphile-dendrimer supramolecular probe capture of plasma small extracellular vesicles with antibody-conjugated gold SERS nanotags for multiplexed detection of CD9, EpCAM and HER2. Plasma sEV protein profiles from breast cancer patients at different clinical stages distinguished healthy donors, ductal carcinoma in situ, early-stage (I–II) and metastatic (stage IV) disease. | Closed |
| Wang2025a | a | Primary | Wang F, Wan H, Chen L, et al. Gemini SERS for Cross-Category Biomarker Detection and Early Warning of Sudden Cardiac Death in Acute Coronary Syndrome. ACS Nano. 2025;19(43):37802-37814. DOI: 10.1021/acsnano.5c10740. | Built a dual-signal 'Gemini' SERS platform for cross-category quantification of pyruvate (a metabolite) and LDHB (a protein) in plasma-derived exosomes, using antibody-functionalized gold nanoparticles and a boronate SERS nanotag responsive to pyruvate oxidase-generated H2O2. With an SVM classifier, it distinguished ACS-SCD patients from healthy controls at 85% accuracy (90% sensitivity, 80% specificity; AUC 0.82 vs 0.79 for conventional methods). | Closed |
| Lee2024a | a | Primary | Lee S, Kim JM, Lee K, et al. Diagnosis and classification of kidney transplant rejection using machine learning-assisted surface-enhanced Raman spectroscopy using a single drop of serum. Biosensors and Bioelectronics. 2024;261:116523. DOI: 10.1016/j.bios.2024.116523. | Used a Au-ZnO nanorod SERS chip and 5 µL of serum to diagnose kidney transplant rejection, with tissue biopsy/Banff scoring as reference. PCA-LDA and PCA-PLS-DA classified no-major-abnormality, ABMR and TCMR with 93.53% and 98.82% accuracy, respectively. | Hybrid (CC BY-NC-ND 4.0) |
| Cao2026 | a | Primary | Cao S, Yang Z, Yuan J, et al. Dual-Modal Serum and Urine SERS Metabolic Fingerprint for the Diagnosis and Activity Assessment of Childhood Lupus Nephritis. Analytical Chemistry. 2026;98(19):14204-14216. DOI: 10.1021/acs.analchem.6c00198. | Established a high-throughput SERS microspot array plate for dual-modal serum and urine metabolic fingerprinting in childhood lupus nephritis. In 140 participants (40 healthy controls, 40 SLE, 60 LN), a dual-modal fusion model outperformed single-modal models for LN diagnosis and disease-activity assessment. | Closed |
| Choi2026 | a | Primary | Choi C, Kim H, Moon S, et al. Digital SERS Nanoprobe Immunoassay With Single-Particle Sensing Resolution for Detection of Pancreatic Cancer Biomarkers From Clinical Blood Samples. Small Methods. 2026;10(9):e00005. DOI: 10.1002/smtd.202600005. | Prepared Ag nanogap-shell SERS nanoprobes with single-particle resolution and used a digital (on/off) magnetic immunoassay to quantify CA19-9 and APOA1 in clinical serum. Across 150 pancreatic cancer serum samples, the digital SERS readout plus logistic-regression/bootstrap analysis diagnosed early-stage pancreatic cancer with AUC 0.988. | Closed |
| Gu2024 | a | Primary | Gu Y, Wang J, Luo Z, et al. Multiwavelength Surface-Enhanced Raman Scattering Fingerprints of Human Urine for Cancer Diagnosis. ACS Sensors. 2024;9(11):5999-6010. DOI: 10.1021/acssensors.4c01873. | Acquired label-free SERS fingerprints of human urine under multiple excitation wavelengths and combined them with machine-learning classification. The multiwavelength approach improved discrimination of bladder cancer and staging of invasion with increasing numbers of excitation wavelengths in clinical urine specimens. | Closed |
| Cheng2026 | a | Primary | Cheng Y, Bi X, Liu B, et al. Molecule-Level Interpretable SERS Diagnosis of Prostate Cancer via Prostatic Fluid Metabolites and Extracellular Vesicles. ACS Sensors. 2026;11(2):1214-1227. DOI: 10.1021/acssensors.5c03331. | Profiled metabolites and small extracellular vesicles in prostatic fluid using molecule-resolvable SERS (MORE SERSome), identifying ergothioneine and deoxyguanosine as differential metabolites between prostate cancer and benign prostatic hyperplasia. A fusion model combining metabolites, sEVs, age and plasma PSA reached AUC 0.93 for prostate cancer diagnosis. | Closed |
| Meng2024 | b | Primary | Meng X, Yu J, Shi W, et al. SERS Detection of Trace Carcinogenic Aromatic Amines Based on Amorphous MoO3 Monolayers. Angewandte Chemie International Edition. 2024;63(33):e202407597. DOI: 10.1002/anie.202407597. | Designed amorphous MoO3 monolayers with visible LSPR and showed that plasmon-induced hot-electron transfer (PIHET) complements electromagnetic enhancement, proposing an EM-PIHET mechanism. The substrate detected o-aminoazotoluene at 10^-9 M with good uniformity, acid resistance and thermal stability; this is a substrate/quantification advance, not a clinical specimen study. | Closed |
| Wang2025b | b | Primary | Wang Y, Meng X, Shi W, et al. Single-Atom Cu Anchored on a UiO-66 Surface-Enhanced Raman Scattering Sensor for Trace and Rapid Detection of Volatile Organic Compounds. Research. 2025;8:0841. DOI: 10.34133/research.0841. | Anchored single-atom Cu on UiO-66 to create a semiconductor SERS substrate for trace VOC gases, reporting a 10 ppb detection limit and 2-min response. The paper used simulated breath tests mimicking lung-cancer exhalations rather than human clinical specimens. | Gold; PMC12368966 |
| Wang2026 | b | Review | Wang S, Fan Q, Jiang L, et al. Noble metal-containing MAX phase and its derivatives. Matter. 2026;9(6):102752. DOI: 10.1016/j.matt.2026.102752. | Reviews topotactic strategies for incorporating noble metals into MAX phases and their MXene derivatives, including Lewis-acid 'chemical scissor' etching, thermally induced film-diffusion exchange, and powder-metallurgical insertion of low-melting noble-metal alloys. It highlights applications in electrocatalysis, gas/biosensing and biomedicine; it is a materials/substrate review, not a SERS biosensor or clinical study. | Closed |
| Zhang2026 | b | Primary | Zhang Y, Farokhinejad F, Crouse JJ, et al. An Internal-Standard-Integrated Digital SERS Immunoassay for Accurate and Precise Trace-Level Cytokine Quantification in Plasma. Analytical Chemistry. 2026;98(42):29736-29749. DOI: 10.1021/acs.analchem.6c03298. | Integrated an orthogonal recombinant-protein internal standard into a digital SERS immunoassay for multiplex quantification of IL-1β, IL-6, IL-12 and TNF-α in human plasma. The internal standard reduced inter-replicate CV from ~40–60% to 2–3% and improved accuracy to ~95–105%, with a proof-of-concept application to plasma from individuals with major depressive disorder. | Green (ChemRxiv preprint only) |
| Wan2026 | b | Primary | Wan L, Zhang Q, Zhu X, et al. Robust Cross-Batch SERS Quantification of Nitric Oxide Enabled by Au@Ag@Au Nanocubes and TabPFN Full-Spectrum Learning. Small. 2026;22(65):e75674. DOI: 10.1002/smll.75674. | Combined Au@Ag@Au nanocubes with a TabPFN full-spectrum in-context-learning model for cross-batch SERS quantification of nitric oxide. In artificial CSF and inflammatory cell models, the model reduced RMSE by 66.69% on unseen matrix batches compared with single-batch calibration. | Closed |
| Liu2024 | c | Primary | Liu X, Su X, Chen M, et al. Self-calibrating surface-enhanced Raman scattering-lateral flow immunoassay for determination of amyloid-β biomarker of Alzheimer's disease. Biosensors and Bioelectronics. 2024;245:115840. DOI: 10.1016/j.bios.2023.115840. | Developed a self-calibrating SERS lateral-flow immunoassay in which internal-standard SERS nanoparticles are embedded in the test line to correct signal fluctuations. The strip enabled ratiometric quantification of amyloid-β1-42 in complex biofluids; the abstract does not specify a patient cohort. | Closed |
| Low2025 | c | Primary | Low JSY, Teh HF, Thevarajah TM, et al. An AI-assisted microfluidic paper-based multiplexed surface-enhanced raman scattering (SERS) biosensor with electrophoretic removal and electrical modulation for accurate acute myocardial infarction (AMI) diagnosis and prognosis. Biosensors and Bioelectronics. 2025;270:116949. DOI: 10.1016/j.bios.2024.116949. | Integrated an electrophoretic/electrically modulated paper microfluidic device with multiplexed SERS detection of cTnI, HDL and LDL in human serum, using an AI pipeline for feature selection and classification. The assay achieved RSD ~10% and AUROC values of 0.950 ± 0.111 (early AMI) and 0.884 ± 0.139 (recurrent AMI), with a negative predictive value ≥99%. | Closed |
| Lee2024b | c | Primary | Lee H, Kim W, Song MY, et al. One-Stop Plasmonic Nanocube-Excited SERS Immunoassay Platform of Multiple Cardiac Biomarkers for Rapid Screening and Progressive Tracing of Acute Myocardial Infarction. Small. 2024;20(8):e2304999. DOI: 10.1002/smll.202304999. | Built a one-stop SERS immunoassay on anisotropic gold nanocubes for simultaneous detection of CK-MB and cTnI in human serum, using two narrow-band Raman reporters and SERS mapping. The platform estimated AMI onset/progression and was demonstrated with a portable Raman spectrometer. | Closed |
| Chen2025b | c | Primary | Chen H, Liu H, Xing L, et al. Deep Learning-driven Microfluidic-SERS to Characterize the Heterogeneity in Exosomes for Classifying Non-Small Cell Lung Cancer Subtypes. ACS Sensors. 2025;10(4):2872-2882. DOI: 10.1021/acssensors.4c03621. | Combined a microfluidic exosome-capture chip (polystyrene microspheres/gold nanocubes/anti-CD9) with deep-learning analysis of SERS spectra. It distinguished three NSCLC cell-line-derived exosome subtypes from normal cell-derived exosomes with 97.88% accuracy; patient specimens were not used. | Hybrid (CC BY-NC-ND 4.0); PMC12038847 |
| Lin2026 | d | Perspective | Lin J, Meng X, Xie Y, et al. Selectivity and stability reshaping high-sensitivity detection boundaries: A technical leap and paradigm shift in semiconductor surface-enhanced Raman scattering. Nano Research. 2026;19(3):94908347. DOI: 10.26599/NR.2026.94908347. | Perspective marking 50 years of SERS that argues for rationally designed semiconductor substrates and reviews band-structure/charge-transfer modulation strategies (energy-level customization, amorphization, quasi-metallization, morphology control). It highlights bio-sensing and cancer-diagnosis prospects while flagging standardization gaps in substrate reproducibility and data comparability. | Gold (SciOpen PDF) |
| Meng2025 | d | Review | Meng XY, Xie YJ, Sun L, et al. Electromagnetic field-charge transfer synergy boosted SERS in noble metal–semiconductor nanohybrids for environmental and bio-detection. Rare Metals. 2025;44(12):9702-9725. DOI: 10.1007/s12598-025-03558-7. | Reviews noble metal–semiconductor nanohybrid SERS substrates, covering the roles of metal oxides (oxygen vacancies), metal sulfides (narrow band gaps) and MOFs (high surface area), and photo-induced charge transfer. It discusses environmental and bio-detection applications, selectivity/long-term stability challenges, and integration with imaging and machine learning. | Closed |
| CiallaMay2024 | d | Review | Cialla-May D, Bonifacio A, Bocklitz T, et al. Biomedical SERS – the current state and future trends. Chemical Society Reviews. 2024;53(18):8957-8979. DOI: 10.1039/d4cs00090k. | Broad review of biomedical SERS covering sample collection and pretreatment, direct/indirect and targeted/non-targeted detection schemes, and SERS-active sensing surfaces. It surveys applications in infectious diseases, cancer diagnostics and therapeutic drug monitoring, and discusses portable Raman systems for point-of-care testing. | Hybrid (CC BY 3.0) |
| Culha2026 | d | Perspective/review | Culha M, Nguyen T, Johnson A, et al. Label-Free Surface-Enhanced Raman Scattering in Liquid Biopsy for Cancer Detection: Promise, Pitfalls, and the Need for Biological Grounding. Analytical Chemistry. 2026;98(46):33519-33532. DOI: 10.1021/acs.analchem.6c05680. | Critical perspective on label-free, colloidal-NP SERS liquid biopsy for cancer detection. It argues that measured spectra reflect a selected interfacial molecular ensemble rather than bulk composition, and identifies small/narrow cohorts, heterogeneous protocols, limited independent validation, and weak molecular attribution as barriers to reproducibility and clinical translation. | Closed |

## Open-access summary

- **Publisher OA (gold/hybrid), 8:** `Zhao2024` (gold), `Linh2024` (hybrid), `Zhou2024` (gold), `Lee2024a` (hybrid), `Wang2025b` (gold), `Chen2025b` (hybrid), `Lin2026` (gold), `CiallaMay2024` (hybrid).
- **Green OA via preprint only, 2:** `Chen2025a` (SSRN preprint), `Zhang2026` (ChemRxiv preprint).
- **Closed, 14:** `Feng2025`, `Wang2025a`, `Cao2026`, `Choi2026`, `Gu2024`, `Cheng2026`, `Meng2024`, `Wang2026`, `Wan2026`, `Liu2024`, `Low2025`, `Lee2024b`, `Meng2025`, `Culha2026`.

## Caveats and things not fully verifiable

1. **Reviewer-suggested classification.** All five suggested papers are included. `Lin2026` and `Meng2025` are SERS reviews/perspectives and are in d. `Meng2024`, `Wang2025b` and `Wang2026` are non-clinical substrate/quantification/materials papers and are in b, per the brief's allowance to classify them as substrate/quantification advances. In particular, `Wang2026` is a MAX-phase/MXene materials review, not a SERS biosensor study, and `Wang2025b` used simulated breath rather than patient samples.
2. **Clinical vs. non-clinical.** All 11 category-a papers use human clinical specimens (specimen/cohort details in the JSON). `Chen2025b` (c) uses NSCLC cell-line-derived exosomes only. `Liu2024`, `Low2025` and `Lee2024b` (c) use biofluids/human serum, but their abstracts do not state patient cohort sizes; the descriptions avoid cohort-size claims.
3. **Quantification/reproducibility coverage.** `Zhang2026` reports an internal standard reducing inter-replicate CV from ~40-60% to 2-3%; `Wan2026` explicitly tests cross-batch quantification. `Meng2024` and `Wang2025b` contribute LOD/uniformity and substrate-performance data; `Wang2026` is a materials review. The classic Angew 2020 reliability/quantification paper (`10.1002/anie.201908154`) and the Chem Soc Rev 2025 practical quantitative SERS review (`10.1039/d4cs00861h`) are already in the shared `notes/refs_raw` and were left out of this recent 24-reference set to avoid duplication.
4. **Year of `Lin2026`.** Crossref records the issue as 2026;19(3):94908347 (March 2026). OpenAlex and the publisher's press release date the online publication to 14 December 2025. The citation uses the Crossref issue year 2026.
5. **Open-access conflicts.** For `Linh2024`, `Lee2024a` and `CiallaMay2024`, Unpaywall/Crossref indicate hybrid OA but Europe PMC did not mark the article OA at check time; verify the publisher page before relying on the OA status. For `Chen2025a` and `Zhang2026`, the green OA route is a preprint, not the final publisher version. `Lin2026` is gold OA with a SciOpen PDF; Crossref has no licence field, so the CC BY designation comes from OpenAlex/Semantic Scholar.
6. **Not in PubMed/Europe PMC at check time.** `Lin2026`, `Meng2025` and `Wang2026` were verified via Crossref plus publisher/OpenAlex. Crossref has no abstract for `Wang2026`; its description comes from the publisher/ScienceDirect summary. `Lin2026` has no Crossref abstract; its description comes from the OpenAlex/publisher abstract.
7. **Metadata normalization.** HTML tags were stripped from titles (e.g., MoO3), typographic hyphens/dashes were normalized to standard hyphens/en dashes, and line breaks were collapsed. Titles otherwise follow Crossref. The published title of `Low2025` uses lowercase 'raman', as recorded by Crossref/PubMed.

## JSON

```json
{
  "prepared": "2026-12-20",
  "scope": "Recent SERS biosensor references for the revised review (2024-2026)",
  "counts": {
    "a": 11,
    "b": 5,
    "c": 4,
    "d": 4,
    "total": 24
  },
  "reviewer_suggested_included": 5,
  "open_access_summary": {
    "publisher_oa": 8,
    "green_preprint_only": 2,
    "closed": 14
  },
  "verification_summary": {
    "method": "All 24 DOIs resolved via Crossref works API on 2026-12-20; metadata cross-checked against PubMed/Europe PMC where indexed; OA checked with Unpaywall/Crossref/PMC; descriptions based on abstracts (plus PMC full text for Zhou2024 and Zhao2024).",
    "crossref_verified": 24,
    "pubmed_or_epmc_indexed": 21,
    "not_indexed_in_pubmed_or_epmc": [
      "10.26599/NR.2026.94908347",
      "10.1007/s12598-025-03558-7",
      "10.1016/j.matt.2026.102752"
    ]
  },
  "category_definitions": {
    "a": "Primary study using human clinical specimens (serum, plasma, saliva, urine, tissue, exosomes or other clinical biofluid) for disease detection/diagnosis.",
    "b": "Quantitative SERS / internal standards / reproducibility / batch-to-batch variation; includes reviewer-suggested substrate/quantification advances (some non-clinical).",
    "c": "SERS assay formats (lateral-flow strips, microfluidic chips, portable Raman readers, multiplexed SERS tags) or machine/deep-learning analysis of SERS spectra.",
    "d": "Authoritative reviews or position papers (2020-2026) on SERS biosensors, quantification/standardization or clinical translation."
  },
  "references": [
    {
      "key": "Zhao2024",
      "category": "a",
      "category_label": "Primary clinical human-specimen study",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": false,
      "authors_short": "Zhao X, Liu X, Chen D, et al.",
      "author_count": 16,
      "title": "Plasmonic trimers designed as SERS-active chemical traps for subtyping of lung tumors",
      "journal": "Nature Communications",
      "journal_abbrev": "Nat Commun",
      "year": 2024,
      "volume": "15",
      "issue": "1",
      "pages_or_article": "5855",
      "doi": "10.1038/s41467-024-50321-0",
      "open_access": {
        "status": "gold",
        "short": "Gold (CC BY 4.0); PMC11245553",
        "detail": "Gold OA, CC BY 4.0; PMC11245553; publisher PDF at nature.com.",
        "url": "https://www.nature.com/articles/s41467-024-50321-0.pdf"
      },
      "specimen_or_cohort": "Fresh human lung tumor tissues (adenocarcinoma, squamous carcinoma and benign cases).",
      "description": "Designed Au@Al2O3-Au-Au@Al2O3 plasmonic trimers in which a central trap particle concentrates probe molecules in the hotspot; achieved 10^-14 M detection of thiol reporters and single-molecule sensitivity by a bi-analyte method. Applied the trimer arrays to fresh human lung tumor tissues, where the signal was sensitive to adenocarcinoma but not to squamous carcinoma or benign cases, supporting SERS-based subtype discrimination.",
      "category_rationale": "Primary study using fresh human lung tumor tissue for tumor subtyping.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "38997298",
        "pmcid": "PMC11245553",
        "notes": "Crossref metadata and PubMed/Europe PMC record agree."
      },
      "citation": "Zhao X, Liu X, Chen D, et al. Plasmonic trimers designed as SERS-active chemical traps for subtyping of lung tumors. Nature Communications. 2024;15(1):5855. DOI: 10.1038/s41467-024-50321-0.",
      "url": "https://doi.org/10.1038/s41467-024-50321-0"
    },
    {
      "key": "Chen2025a",
      "category": "a",
      "category_label": "Primary clinical human-specimen study",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": false,
      "authors_short": "Chen X, Tang J, Zhao Y, et al.",
      "author_count": 7,
      "title": "Sensitive phenotyping of serum extracellular vesicles on a SERS-microfluidic platform for early-stage clinical diagnosis of ovarian carcinoma",
      "journal": "Biosensors and Bioelectronics",
      "journal_abbrev": "Biosens Bioelectron",
      "year": 2025,
      "volume": "267",
      "issue": "",
      "pages_or_article": "116724",
      "doi": "10.1016/j.bios.2024.116724",
      "open_access": {
        "status": "green",
        "short": "Green (SSRN preprint only)",
        "detail": "Unpaywall reports green OA via SSRN preprint (10.2139/ssrn.4882397); the publisher version is subscription. Europe PMC marks the article OA=N.",
        "url": "http://dx.doi.org/10.2139/ssrn.4882397"
      },
      "specimen_or_cohort": "Serum small extracellular vesicles from ovarian carcinoma patients and healthy controls, including early-stage (I–II) patients.",
      "description": "Developed a multichannel SERS microchip (S-MMEV) with antibody-conjugated SERS probes against CD9, CD81, EpCAM, CD24, CA125 and EGFR to phenotype serum small extracellular vesicles. In clinical serum, the assay differentiated ovarian carcinoma patients from healthy controls, including early-stage (I–II) disease, with AUC 0.9467 and higher sensitivity than conventional methods.",
      "category_rationale": "Primary clinical study using patient serum extracellular vesicles.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "39260102",
        "pmcid": null,
        "notes": "Crossref metadata and PubMed/Europe PMC record agree. Green OA is a preprint, not the publisher version."
      },
      "citation": "Chen X, Tang J, Zhao Y, et al. Sensitive phenotyping of serum extracellular vesicles on a SERS-microfluidic platform for early-stage clinical diagnosis of ovarian carcinoma. Biosensors and Bioelectronics. 2025;267:116724. DOI: 10.1016/j.bios.2024.116724.",
      "url": "https://doi.org/10.1016/j.bios.2024.116724"
    },
    {
      "key": "Linh2024",
      "category": "a",
      "category_label": "Primary clinical human-specimen study",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": false,
      "authors_short": "Linh VTN, Kim H, Lee MY, et al.",
      "author_count": 10,
      "title": "3D plasmonic hexaplex paper sensor for label-free human saliva sensing and machine learning-assisted early-stage lung cancer screening",
      "journal": "Biosensors and Bioelectronics",
      "journal_abbrev": "Biosens Bioelectron",
      "year": 2024,
      "volume": "244",
      "issue": "",
      "pages_or_article": "115779",
      "doi": "10.1016/j.bios.2023.115779",
      "open_access": {
        "status": "hybrid",
        "short": "Hybrid (CC BY 4.0)",
        "detail": "Unpaywall reports hybrid OA; Crossref lists CC BY 4.0. Europe PMC marks the article OA=N at check time; verify publisher page.",
        "url": "https://doi.org/10.1016/j.bios.2023.115779"
      },
      "specimen_or_cohort": "Human saliva from patients with benign or malignant lung disease.",
      "description": "Fabricated a 3D plasmonic hexaplex nanostructure on paper (3D-PHP) integrated with a commercial saliva collection tube for label-free SERS of human saliva. In patient salivary samples, a logistic-regression model classified benign versus malignant lung disease, and spectral features were examined by lung-cancer stage.",
      "category_rationale": "Primary clinical study using patient saliva and machine-learning classification.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "37922808",
        "pmcid": null,
        "notes": "Crossref and PubMed/Europe PMC agree. OA status conflict: Unpaywall hybrid + Crossref CC BY 4.0, but Europe PMC OA=N."
      },
      "citation": "Linh VTN, Kim H, Lee MY, et al. 3D plasmonic hexaplex paper sensor for label-free human saliva sensing and machine learning-assisted early-stage lung cancer screening. Biosensors and Bioelectronics. 2024;244:115779. DOI: 10.1016/j.bios.2023.115779.",
      "url": "https://doi.org/10.1016/j.bios.2023.115779"
    },
    {
      "key": "Zhou2024",
      "category": "a",
      "category_label": "Primary clinical human-specimen study",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": false,
      "authors_short": "Zhou Q, Niu X, Zhang Z, et al.",
      "author_count": 10,
      "title": "Glycan Profiling in Small Extracellular Vesicles with a SERS Microfluidic Biosensor Identifies Early Malignant Development in Lung Cancer",
      "journal": "Advanced Science",
      "journal_abbrev": "Adv Sci",
      "year": 2024,
      "volume": "11",
      "issue": "33",
      "pages_or_article": "e2401818",
      "doi": "10.1002/advs.202401818",
      "open_access": {
        "status": "gold",
        "short": "Gold (CC BY 4.0); PMC11434045",
        "detail": "Gold OA, CC BY 4.0; PMC11434045.",
        "url": "https://doi.org/10.1002/advs.202401818"
      },
      "specimen_or_cohort": "Plasma small extracellular vesicles; clinical cohort of 40 patients (20 benign lung disease, 20 early-stage NSCLC), plus healthy and late-stage NSCLC samples in the full study.",
      "description": "Developed a microfluidic SERS assay (EV-GLYPH) that captures plasma small extracellular vesicles with anti-MUC1 and profiles glycans using lectin/antibody SERS nanotags. In a 40-patient cohort (20 benign lung disease, 20 early-stage NSCLC), the assay differentiated early malignant from benign lung nodules; additional healthy and late-stage NSCLC cohorts were also profiled.",
      "category_rationale": "Primary clinical study using plasma sEVs from a 40-patient cohort.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "38885350",
        "pmcid": "PMC11434045",
        "notes": "Crossref and PubMed/Europe PMC agree; full text checked for plasma and cohort details (20 benign + 20 early-stage NSCLC)."
      },
      "citation": "Zhou Q, Niu X, Zhang Z, et al. Glycan Profiling in Small Extracellular Vesicles with a SERS Microfluidic Biosensor Identifies Early Malignant Development in Lung Cancer. Advanced Science. 2024;11(33):e2401818. DOI: 10.1002/advs.202401818.",
      "url": "https://doi.org/10.1002/advs.202401818"
    },
    {
      "key": "Feng2025",
      "category": "a",
      "category_label": "Primary clinical human-specimen study",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": false,
      "authors_short": "Feng X, Zhang W, Chang-Hao Tsao S, et al.",
      "author_count": 6,
      "title": "Integrated Chemical Array and SERS Profiling of Plasma Small Extracellular Vesicles for Breast Cancer Diagnosis",
      "journal": "Nano Letters",
      "journal_abbrev": "Nano Lett",
      "year": 2025,
      "volume": "25",
      "issue": "42",
      "pages_or_article": "15331-15339",
      "doi": "10.1021/acs.nanolett.5c04034",
      "open_access": {
        "status": "closed",
        "short": "Closed",
        "detail": "Unpaywall reports closed; no OA full text found.",
        "url": null
      },
      "specimen_or_cohort": "Plasma small extracellular vesicles from breast cancer patients at different clinical stages and healthy donors.",
      "description": "Combined amphiphile-dendrimer supramolecular probe capture of plasma small extracellular vesicles with antibody-conjugated gold SERS nanotags for multiplexed detection of CD9, EpCAM and HER2. Plasma sEV protein profiles from breast cancer patients at different clinical stages distinguished healthy donors, ductal carcinoma in situ, early-stage (I–II) and metastatic (stage IV) disease.",
      "category_rationale": "Primary clinical study using patient plasma sEVs across breast-cancer stages.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "41084822",
        "pmcid": null,
        "notes": "Crossref and PubMed/Europe PMC agree."
      },
      "citation": "Feng X, Zhang W, Chang-Hao Tsao S, et al. Integrated Chemical Array and SERS Profiling of Plasma Small Extracellular Vesicles for Breast Cancer Diagnosis. Nano Letters. 2025;25(42):15331-15339. DOI: 10.1021/acs.nanolett.5c04034.",
      "url": "https://doi.org/10.1021/acs.nanolett.5c04034"
    },
    {
      "key": "Wang2025a",
      "category": "a",
      "category_label": "Primary clinical human-specimen study",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": false,
      "authors_short": "Wang F, Wan H, Chen L, et al.",
      "author_count": 8,
      "title": "Gemini SERS for Cross-Category Biomarker Detection and Early Warning of Sudden Cardiac Death in Acute Coronary Syndrome",
      "journal": "ACS Nano",
      "journal_abbrev": "ACS Nano",
      "year": 2025,
      "volume": "19",
      "issue": "43",
      "pages_or_article": "37802-37814",
      "doi": "10.1021/acsnano.5c10740",
      "open_access": {
        "status": "closed",
        "short": "Closed",
        "detail": "Unpaywall reports closed; no OA full text found.",
        "url": null
      },
      "specimen_or_cohort": "Plasma-derived exosomes from patients with acute coronary syndrome-related sudden cardiac death (ACS-SCD) and healthy controls.",
      "description": "Built a dual-signal 'Gemini' SERS platform for cross-category quantification of pyruvate (a metabolite) and LDHB (a protein) in plasma-derived exosomes, using antibody-functionalized gold nanoparticles and a boronate SERS nanotag responsive to pyruvate oxidase-generated H2O2. With an SVM classifier, it distinguished ACS-SCD patients from healthy controls at 85% accuracy (90% sensitivity, 80% specificity; AUC 0.82 vs 0.79 for conventional methods).",
      "category_rationale": "Primary clinical study using patient plasma exosomes and a ratiometric SERS readout.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "41131881",
        "pmcid": null,
        "notes": "Crossref and PubMed/Europe PMC agree."
      },
      "citation": "Wang F, Wan H, Chen L, et al. Gemini SERS for Cross-Category Biomarker Detection and Early Warning of Sudden Cardiac Death in Acute Coronary Syndrome. ACS Nano. 2025;19(43):37802-37814. DOI: 10.1021/acsnano.5c10740.",
      "url": "https://doi.org/10.1021/acsnano.5c10740"
    },
    {
      "key": "Lee2024a",
      "category": "a",
      "category_label": "Primary clinical human-specimen study",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": false,
      "authors_short": "Lee S, Kim JM, Lee K, et al.",
      "author_count": 6,
      "title": "Diagnosis and classification of kidney transplant rejection using machine learning-assisted surface-enhanced Raman spectroscopy using a single drop of serum",
      "journal": "Biosensors and Bioelectronics",
      "journal_abbrev": "Biosens Bioelectron",
      "year": 2024,
      "volume": "261",
      "issue": "",
      "pages_or_article": "116523",
      "doi": "10.1016/j.bios.2024.116523",
      "open_access": {
        "status": "hybrid",
        "short": "Hybrid (CC BY-NC-ND 4.0)",
        "detail": "Unpaywall reports hybrid OA; Crossref lists CC BY-NC-ND 4.0. Europe PMC marks the article OA=N at check time; verify publisher page.",
        "url": "https://www.sciencedirect.com/science/article/pii/S0956566324005281/pdf"
      },
      "specimen_or_cohort": "Serum from kidney transplant recipients with no major abnormality, antibody-mediated rejection (ABMR) or T-cell-mediated rejection (TCMR), with biopsy/Banff scoring as reference.",
      "description": "Used a Au-ZnO nanorod SERS chip and 5 µL of serum to diagnose kidney transplant rejection, with tissue biopsy/Banff scoring as reference. PCA-LDA and PCA-PLS-DA classified no-major-abnormality, ABMR and TCMR with 93.53% and 98.82% accuracy, respectively.",
      "category_rationale": "Primary clinical study using patient serum and biopsy-confirmed rejection classes.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "38924813",
        "pmcid": null,
        "notes": "Crossref and PubMed/Europe PMC agree. OA status conflict: Unpaywall hybrid + Crossref CC BY-NC-ND 4.0, but Europe PMC OA=N."
      },
      "citation": "Lee S, Kim JM, Lee K, et al. Diagnosis and classification of kidney transplant rejection using machine learning-assisted surface-enhanced Raman spectroscopy using a single drop of serum. Biosensors and Bioelectronics. 2024;261:116523. DOI: 10.1016/j.bios.2024.116523.",
      "url": "https://doi.org/10.1016/j.bios.2024.116523"
    },
    {
      "key": "Cao2026",
      "category": "a",
      "category_label": "Primary clinical human-specimen study",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": false,
      "authors_short": "Cao S, Yang Z, Yuan J, et al.",
      "author_count": 13,
      "title": "Dual-Modal Serum and Urine SERS Metabolic Fingerprint for the Diagnosis and Activity Assessment of Childhood Lupus Nephritis",
      "journal": "Analytical Chemistry",
      "journal_abbrev": "Anal Chem",
      "year": 2026,
      "volume": "98",
      "issue": "19",
      "pages_or_article": "14204-14216",
      "doi": "10.1021/acs.analchem.6c00198",
      "open_access": {
        "status": "closed",
        "short": "Closed",
        "detail": "Unpaywall reports closed; no OA full text found.",
        "url": null
      },
      "specimen_or_cohort": "Human serum and urine from healthy controls (n=40), systemic lupus erythematosus (n=40) and lupus nephritis (n=60) patients.",
      "description": "Established a high-throughput SERS microspot array plate for dual-modal serum and urine metabolic fingerprinting in childhood lupus nephritis. In 140 participants (40 healthy controls, 40 SLE, 60 LN), a dual-modal fusion model outperformed single-modal models for LN diagnosis and disease-activity assessment.",
      "category_rationale": "Primary clinical study using paired serum and urine from a 140-participant cohort.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "42101362",
        "pmcid": null,
        "notes": "Crossref and PubMed/Europe PMC agree."
      },
      "citation": "Cao S, Yang Z, Yuan J, et al. Dual-Modal Serum and Urine SERS Metabolic Fingerprint for the Diagnosis and Activity Assessment of Childhood Lupus Nephritis. Analytical Chemistry. 2026;98(19):14204-14216. DOI: 10.1021/acs.analchem.6c00198.",
      "url": "https://doi.org/10.1021/acs.analchem.6c00198"
    },
    {
      "key": "Choi2026",
      "category": "a",
      "category_label": "Primary clinical human-specimen study",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": false,
      "authors_short": "Choi C, Kim H, Moon S, et al.",
      "author_count": 10,
      "title": "Digital SERS Nanoprobe Immunoassay With Single-Particle Sensing Resolution for Detection of Pancreatic Cancer Biomarkers From Clinical Blood Samples",
      "journal": "Small Methods",
      "journal_abbrev": "Small Methods",
      "year": 2026,
      "volume": "10",
      "issue": "9",
      "pages_or_article": "e00005",
      "doi": "10.1002/smtd.202600005",
      "open_access": {
        "status": "closed",
        "short": "Closed",
        "detail": "Unpaywall reports closed; no OA full text found.",
        "url": null
      },
      "specimen_or_cohort": "Clinical serum samples from 150 pancreatic cancer patients.",
      "description": "Prepared Ag nanogap-shell SERS nanoprobes with single-particle resolution and used a digital (on/off) magnetic immunoassay to quantify CA19-9 and APOA1 in clinical serum. Across 150 pancreatic cancer serum samples, the digital SERS readout plus logistic-regression/bootstrap analysis diagnosed early-stage pancreatic cancer with AUC 0.988.",
      "category_rationale": "Primary clinical study using 150 patient serum samples.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "41947704",
        "pmcid": null,
        "notes": "Crossref and PubMed/Europe PMC agree; article number e00005 confirmed by both."
      },
      "citation": "Choi C, Kim H, Moon S, et al. Digital SERS Nanoprobe Immunoassay With Single-Particle Sensing Resolution for Detection of Pancreatic Cancer Biomarkers From Clinical Blood Samples. Small Methods. 2026;10(9):e00005. DOI: 10.1002/smtd.202600005.",
      "url": "https://doi.org/10.1002/smtd.202600005"
    },
    {
      "key": "Gu2024",
      "category": "a",
      "category_label": "Primary clinical human-specimen study",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": false,
      "authors_short": "Gu Y, Wang J, Luo Z, et al.",
      "author_count": 13,
      "title": "Multiwavelength Surface-Enhanced Raman Scattering Fingerprints of Human Urine for Cancer Diagnosis",
      "journal": "ACS Sensors",
      "journal_abbrev": "ACS Sens",
      "year": 2024,
      "volume": "9",
      "issue": "11",
      "pages_or_article": "5999-6010",
      "doi": "10.1021/acssensors.4c01873",
      "open_access": {
        "status": "closed",
        "short": "Closed",
        "detail": "Unpaywall reports closed; no OA full text found.",
        "url": null
      },
      "specimen_or_cohort": "Clinical human urine specimens from bladder cancer patients.",
      "description": "Acquired label-free SERS fingerprints of human urine under multiple excitation wavelengths and combined them with machine-learning classification. The multiwavelength approach improved discrimination of bladder cancer and staging of invasion with increasing numbers of excitation wavelengths in clinical urine specimens.",
      "category_rationale": "Primary clinical study using human urine for bladder-cancer diagnosis and staging.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "39420643",
        "pmcid": null,
        "notes": "Crossref and PubMed/Europe PMC agree."
      },
      "citation": "Gu Y, Wang J, Luo Z, et al. Multiwavelength Surface-Enhanced Raman Scattering Fingerprints of Human Urine for Cancer Diagnosis. ACS Sensors. 2024;9(11):5999-6010. DOI: 10.1021/acssensors.4c01873.",
      "url": "https://doi.org/10.1021/acssensors.4c01873"
    },
    {
      "key": "Cheng2026",
      "category": "a",
      "category_label": "Primary clinical human-specimen study",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": false,
      "authors_short": "Cheng Y, Bi X, Liu B, et al.",
      "author_count": 8,
      "title": "Molecule-Level Interpretable SERS Diagnosis of Prostate Cancer via Prostatic Fluid Metabolites and Extracellular Vesicles",
      "journal": "ACS Sensors",
      "journal_abbrev": "ACS Sens",
      "year": 2026,
      "volume": "11",
      "issue": "2",
      "pages_or_article": "1214-1227",
      "doi": "10.1021/acssensors.5c03331",
      "open_access": {
        "status": "closed",
        "short": "Closed",
        "detail": "Unpaywall reports closed; no OA full text found.",
        "url": null
      },
      "specimen_or_cohort": "Prostatic fluid from prostate cancer and benign prostatic hyperplasia patients.",
      "description": "Profiled metabolites and small extracellular vesicles in prostatic fluid using molecule-resolvable SERS (MORE SERSome), identifying ergothioneine and deoxyguanosine as differential metabolites between prostate cancer and benign prostatic hyperplasia. A fusion model combining metabolites, sEVs, age and plasma PSA reached AUC 0.93 for prostate cancer diagnosis.",
      "category_rationale": "Primary clinical study using patient prostatic fluid and a fusion diagnostic model.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "41604191",
        "pmcid": null,
        "notes": "Crossref and PubMed/Europe PMC agree."
      },
      "citation": "Cheng Y, Bi X, Liu B, et al. Molecule-Level Interpretable SERS Diagnosis of Prostate Cancer via Prostatic Fluid Metabolites and Extracellular Vesicles. ACS Sensors. 2026;11(2):1214-1227. DOI: 10.1021/acssensors.5c03331.",
      "url": "https://doi.org/10.1021/acssensors.5c03331"
    },
    {
      "key": "Meng2024",
      "category": "b",
      "category_label": "Quantification / internal standard / reproducibility / substrate advance",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": true,
      "authors_short": "Meng X, Yu J, Shi W, et al.",
      "author_count": 12,
      "title": "SERS Detection of Trace Carcinogenic Aromatic Amines Based on Amorphous MoO3 Monolayers",
      "journal": "Angewandte Chemie International Edition",
      "journal_abbrev": "Angew Chem Int Ed",
      "year": 2024,
      "volume": "63",
      "issue": "33",
      "pages_or_article": "e202407597",
      "doi": "10.1002/anie.202407597",
      "open_access": {
        "status": "closed",
        "short": "Closed",
        "detail": "Unpaywall reports closed; no OA full text found.",
        "url": null
      },
      "specimen_or_cohort": "Aromatic amine standards; no human clinical specimens.",
      "description": "Designed amorphous MoO3 monolayers with visible LSPR and showed that plasmon-induced hot-electron transfer (PIHET) complements electromagnetic enhancement, proposing an EM-PIHET mechanism. The substrate detected o-aminoazotoluene at 10^-9 M with good uniformity, acid resistance and thermal stability; this is a substrate/quantification advance, not a clinical specimen study.",
      "category_rationale": "Reviewer-suggested; substrate/quantification advance (LOD, uniformity, stability), not clinical.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "38818663",
        "pmcid": null,
        "notes": "Crossref and PubMed/Europe PMC agree. Reviewer-suggested paper; not a human-specimen study."
      },
      "citation": "Meng X, Yu J, Shi W, et al. SERS Detection of Trace Carcinogenic Aromatic Amines Based on Amorphous MoO3 Monolayers. Angewandte Chemie International Edition. 2024;63(33):e202407597. DOI: 10.1002/anie.202407597.",
      "url": "https://doi.org/10.1002/anie.202407597"
    },
    {
      "key": "Wang2025b",
      "category": "b",
      "category_label": "Quantification / internal standard / reproducibility / substrate advance",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": true,
      "authors_short": "Wang Y, Meng X, Shi W, et al.",
      "author_count": 14,
      "title": "Single-Atom Cu Anchored on a UiO-66 Surface-Enhanced Raman Scattering Sensor for Trace and Rapid Detection of Volatile Organic Compounds",
      "journal": "Research",
      "journal_abbrev": "Research",
      "year": 2025,
      "volume": "8",
      "issue": "",
      "pages_or_article": "0841",
      "doi": "10.34133/research.0841",
      "open_access": {
        "status": "gold",
        "short": "Gold; PMC12368966",
        "detail": "Gold OA; PMC12368966; publisher/PMC full text available.",
        "url": "https://doi.org/10.34133/research.0841"
      },
      "specimen_or_cohort": "VOC gases and simulated lung-cancer breath; no human clinical specimens.",
      "description": "Anchored single-atom Cu on UiO-66 to create a semiconductor SERS substrate for trace VOC gases, reporting a 10 ppb detection limit and 2-min response. The paper used simulated breath tests mimicking lung-cancer exhalations rather than human clinical specimens.",
      "category_rationale": "Reviewer-suggested; substrate advance with simulated breath only (not clinical).",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "40851893",
        "pmcid": "PMC12368966",
        "notes": "Crossref and PubMed/Europe PMC agree. Reviewer-suggested paper; simulated breath, not patient samples."
      },
      "citation": "Wang Y, Meng X, Shi W, et al. Single-Atom Cu Anchored on a UiO-66 Surface-Enhanced Raman Scattering Sensor for Trace and Rapid Detection of Volatile Organic Compounds. Research. 2025;8:0841. DOI: 10.34133/research.0841.",
      "url": "https://doi.org/10.34133/research.0841"
    },
    {
      "key": "Wang2026",
      "category": "b",
      "category_label": "Quantification / internal standard / reproducibility / substrate advance",
      "study_type": "review",
      "study_type_detail": "Materials review",
      "reviewer_suggested": true,
      "authors_short": "Wang S, Fan Q, Jiang L, et al.",
      "author_count": 15,
      "title": "Noble metal-containing MAX phase and its derivatives",
      "journal": "Matter",
      "journal_abbrev": "Matter",
      "year": 2026,
      "volume": "9",
      "issue": "6",
      "pages_or_article": "102752",
      "doi": "10.1016/j.matt.2026.102752",
      "open_access": {
        "status": "closed",
        "short": "Closed",
        "detail": "Unpaywall reports closed; no OA full text found.",
        "url": null
      },
      "specimen_or_cohort": "Materials review; no specimens.",
      "description": "Reviews topotactic strategies for incorporating noble metals into MAX phases and their MXene derivatives, including Lewis-acid 'chemical scissor' etching, thermally induced film-diffusion exchange, and powder-metallurgical insertion of low-melting noble-metal alloys. It highlights applications in electrocatalysis, gas/biosensing and biomedicine; it is a materials/substrate review, not a SERS biosensor or clinical study.",
      "category_rationale": "Reviewer-suggested; substrate/materials review (MAX phases/MXenes), not SERS clinical.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": null,
        "pmcid": null,
        "notes": "Not indexed in PubMed/Europe PMC at check time. Crossref has no abstract; description is based on the publisher/ScienceDirect summary. Review confirmed by Cell Press page."
      },
      "citation": "Wang S, Fan Q, Jiang L, et al. Noble metal-containing MAX phase and its derivatives. Matter. 2026;9(6):102752. DOI: 10.1016/j.matt.2026.102752.",
      "url": "https://doi.org/10.1016/j.matt.2026.102752"
    },
    {
      "key": "Zhang2026",
      "category": "b",
      "category_label": "Quantification / internal standard / reproducibility / substrate advance",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": false,
      "authors_short": "Zhang Y, Farokhinejad F, Crouse JJ, et al.",
      "author_count": 12,
      "title": "An Internal-Standard-Integrated Digital SERS Immunoassay for Accurate and Precise Trace-Level Cytokine Quantification in Plasma",
      "journal": "Analytical Chemistry",
      "journal_abbrev": "Anal Chem",
      "year": 2026,
      "volume": "98",
      "issue": "42",
      "pages_or_article": "29736-29749",
      "doi": "10.1021/acs.analchem.6c03298",
      "open_access": {
        "status": "green",
        "short": "Green (ChemRxiv preprint only)",
        "detail": "Unpaywall reports green OA via ChemRxiv (10.26434/chemrxiv.15003983/v1); publisher version is subscription. Europe PMC marks the article OA=N.",
        "url": "https://doi.org/10.26434/chemrxiv.15003983/v1"
      },
      "specimen_or_cohort": "Human plasma (including a major depressive disorder proof-of-concept cohort); recombinant cytokine standards.",
      "description": "Integrated an orthogonal recombinant-protein internal standard into a digital SERS immunoassay for multiplex quantification of IL-1β, IL-6, IL-12 and TNF-α in human plasma. The internal standard reduced inter-replicate CV from ~40–60% to 2–3% and improved accuracy to ~95–105%, with a proof-of-concept application to plasma from individuals with major depressive disorder.",
      "category_rationale": "Internal-standard/reproducibility study; directly addresses quantification precision in human plasma.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "42937349",
        "pmcid": null,
        "notes": "Crossref and PubMed/Europe PMC agree. Green OA is a preprint, not the publisher version."
      },
      "citation": "Zhang Y, Farokhinejad F, Crouse JJ, et al. An Internal-Standard-Integrated Digital SERS Immunoassay for Accurate and Precise Trace-Level Cytokine Quantification in Plasma. Analytical Chemistry. 2026;98(42):29736-29749. DOI: 10.1021/acs.analchem.6c03298.",
      "url": "https://doi.org/10.1021/acs.analchem.6c03298"
    },
    {
      "key": "Wan2026",
      "category": "b",
      "category_label": "Quantification / internal standard / reproducibility / substrate advance",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": false,
      "authors_short": "Wan L, Zhang Q, Zhu X, et al.",
      "author_count": 5,
      "title": "Robust Cross-Batch SERS Quantification of Nitric Oxide Enabled by Au@Ag@Au Nanocubes and TabPFN Full-Spectrum Learning",
      "journal": "Small",
      "journal_abbrev": "Small",
      "year": 2026,
      "volume": "22",
      "issue": "65",
      "pages_or_article": "e75674",
      "doi": "10.1002/smll.75674",
      "open_access": {
        "status": "closed",
        "short": "Closed",
        "detail": "Unpaywall reports closed; no OA full text found.",
        "url": null
      },
      "specimen_or_cohort": "Artificial cerebrospinal fluid and H2O2-induced inflammatory cell models; no human clinical specimens.",
      "description": "Combined Au@Ag@Au nanocubes with a TabPFN full-spectrum in-context-learning model for cross-batch SERS quantification of nitric oxide. In artificial CSF and inflammatory cell models, the model reduced RMSE by 66.69% on unseen matrix batches compared with single-batch calibration.",
      "category_rationale": "Batch-to-batch reproducibility/quantification study; explicitly addresses cross-batch generalization.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "42708234",
        "pmcid": null,
        "notes": "Crossref and PubMed/Europe PMC agree."
      },
      "citation": "Wan L, Zhang Q, Zhu X, et al. Robust Cross-Batch SERS Quantification of Nitric Oxide Enabled by Au@Ag@Au Nanocubes and TabPFN Full-Spectrum Learning. Small. 2026;22(65):e75674. DOI: 10.1002/smll.75674.",
      "url": "https://doi.org/10.1002/smll.75674"
    },
    {
      "key": "Liu2024",
      "category": "c",
      "category_label": "Assay format / machine-learning",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": false,
      "authors_short": "Liu X, Su X, Chen M, et al.",
      "author_count": 5,
      "title": "Self-calibrating surface-enhanced Raman scattering-lateral flow immunoassay for determination of amyloid-β biomarker of Alzheimer's disease",
      "journal": "Biosensors and Bioelectronics",
      "journal_abbrev": "Biosens Bioelectron",
      "year": 2024,
      "volume": "245",
      "issue": "",
      "pages_or_article": "115840",
      "doi": "10.1016/j.bios.2023.115840",
      "open_access": {
        "status": "closed",
        "short": "Closed",
        "detail": "Unpaywall reports closed; no OA full text found.",
        "url": null
      },
      "specimen_or_cohort": "Complex biofluids; the abstract does not specify a patient cohort.",
      "description": "Developed a self-calibrating SERS lateral-flow immunoassay in which internal-standard SERS nanoparticles are embedded in the test line to correct signal fluctuations. The strip enabled ratiometric quantification of amyloid-β1-42 in complex biofluids; the abstract does not specify a patient cohort.",
      "category_rationale": "Lateral-flow assay format with built-in internal calibration.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "37988777",
        "pmcid": null,
        "notes": "Crossref and PubMed/Europe PMC agree. Abstract does not give clinical cohort size; description avoids a cohort claim."
      },
      "citation": "Liu X, Su X, Chen M, et al. Self-calibrating surface-enhanced Raman scattering-lateral flow immunoassay for determination of amyloid-β biomarker of Alzheimer's disease. Biosensors and Bioelectronics. 2024;245:115840. DOI: 10.1016/j.bios.2023.115840.",
      "url": "https://doi.org/10.1016/j.bios.2023.115840"
    },
    {
      "key": "Low2025",
      "category": "c",
      "category_label": "Assay format / machine-learning",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": false,
      "authors_short": "Low JSY, Teh HF, Thevarajah TM, et al.",
      "author_count": 5,
      "title": "An AI-assisted microfluidic paper-based multiplexed surface-enhanced raman scattering (SERS) biosensor with electrophoretic removal and electrical modulation for accurate acute myocardial infarction (AMI) diagnosis and prognosis",
      "journal": "Biosensors and Bioelectronics",
      "journal_abbrev": "Biosens Bioelectron",
      "year": 2025,
      "volume": "270",
      "issue": "",
      "pages_or_article": "116949",
      "doi": "10.1016/j.bios.2024.116949",
      "open_access": {
        "status": "closed",
        "short": "Closed",
        "detail": "Unpaywall reports closed; no OA full text found.",
        "url": null
      },
      "specimen_or_cohort": "Human serum; the abstract does not state the patient cohort size.",
      "description": "Integrated an electrophoretic/electrically modulated paper microfluidic device with multiplexed SERS detection of cTnI, HDL and LDL in human serum, using an AI pipeline for feature selection and classification. The assay achieved RSD ~10% and AUROC values of 0.950 ± 0.111 (early AMI) and 0.884 ± 0.139 (recurrent AMI), with a negative predictive value ≥99%.",
      "category_rationale": "Microfluidic paper-based multiplexed SERS format plus machine-learning analysis.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "39591924",
        "pmcid": null,
        "notes": "Crossref and PubMed/Europe PMC agree. Abstract gives human serum but no cohort size; description avoids a cohort claim."
      },
      "citation": "Low JSY, Teh HF, Thevarajah TM, et al. An AI-assisted microfluidic paper-based multiplexed surface-enhanced raman scattering (SERS) biosensor with electrophoretic removal and electrical modulation for accurate acute myocardial infarction (AMI) diagnosis and prognosis. Biosensors and Bioelectronics. 2025;270:116949. DOI: 10.1016/j.bios.2024.116949.",
      "url": "https://doi.org/10.1016/j.bios.2024.116949"
    },
    {
      "key": "Lee2024b",
      "category": "c",
      "category_label": "Assay format / machine-learning",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": false,
      "authors_short": "Lee H, Kim W, Song MY, et al.",
      "author_count": 7,
      "title": "One-Stop Plasmonic Nanocube-Excited SERS Immunoassay Platform of Multiple Cardiac Biomarkers for Rapid Screening and Progressive Tracing of Acute Myocardial Infarction",
      "journal": "Small",
      "journal_abbrev": "Small",
      "year": 2024,
      "volume": "20",
      "issue": "8",
      "pages_or_article": "e2304999",
      "doi": "10.1002/smll.202304999",
      "open_access": {
        "status": "closed",
        "short": "Closed",
        "detail": "Unpaywall reports closed; no OA full text found.",
        "url": null
      },
      "specimen_or_cohort": "Human serum; the abstract does not state the patient cohort size.",
      "description": "Built a one-stop SERS immunoassay on anisotropic gold nanocubes for simultaneous detection of CK-MB and cTnI in human serum, using two narrow-band Raman reporters and SERS mapping. The platform estimated AMI onset/progression and was demonstrated with a portable Raman spectrometer.",
      "category_rationale": "Multiplexed SERS tags and portable Raman-reader format.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "37821412",
        "pmcid": null,
        "notes": "Crossref and PubMed/Europe PMC agree. Published online 2023-10-11; issue 2024; citation uses issue year 2024. Abstract gives human serum but no cohort size; description avoids a cohort claim."
      },
      "citation": "Lee H, Kim W, Song MY, et al. One-Stop Plasmonic Nanocube-Excited SERS Immunoassay Platform of Multiple Cardiac Biomarkers for Rapid Screening and Progressive Tracing of Acute Myocardial Infarction. Small. 2024;20(8):e2304999. DOI: 10.1002/smll.202304999.",
      "url": "https://doi.org/10.1002/smll.202304999"
    },
    {
      "key": "Chen2025b",
      "category": "c",
      "category_label": "Assay format / machine-learning",
      "study_type": "primary",
      "study_type_detail": "Primary study",
      "reviewer_suggested": false,
      "authors_short": "Chen H, Liu H, Xing L, et al.",
      "author_count": 7,
      "title": "Deep Learning-driven Microfluidic-SERS to Characterize the Heterogeneity in Exosomes for Classifying Non-Small Cell Lung Cancer Subtypes",
      "journal": "ACS Sensors",
      "journal_abbrev": "ACS Sens",
      "year": 2025,
      "volume": "10",
      "issue": "4",
      "pages_or_article": "2872-2882",
      "doi": "10.1021/acssensors.4c03621",
      "open_access": {
        "status": "hybrid",
        "short": "Hybrid (CC BY-NC-ND 4.0); PMC12038847",
        "detail": "Hybrid OA, CC BY-NC-ND 4.0; PMC12038847.",
        "url": "https://pubs.acs.org/doi/pdf/10.1021/acssensors.4c03621?ref=article_openPDF"
      },
      "specimen_or_cohort": "NSCLC cell-line-derived exosomes; no patient specimens.",
      "description": "Combined a microfluidic exosome-capture chip (polystyrene microspheres/gold nanocubes/anti-CD9) with deep-learning analysis of SERS spectra. It distinguished three NSCLC cell-line-derived exosome subtypes from normal cell-derived exosomes with 97.88% accuracy; patient specimens were not used.",
      "category_rationale": "Deep-learning + microfluidic SERS method; cell-line proof of concept, not clinical.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "40167999",
        "pmcid": "PMC12038847",
        "notes": "Crossref and PubMed/Europe PMC agree. Abstract uses cell lines only; not a patient-specimen study."
      },
      "citation": "Chen H, Liu H, Xing L, et al. Deep Learning-driven Microfluidic-SERS to Characterize the Heterogeneity in Exosomes for Classifying Non-Small Cell Lung Cancer Subtypes. ACS Sensors. 2025;10(4):2872-2882. DOI: 10.1021/acssensors.4c03621.",
      "url": "https://doi.org/10.1021/acssensors.4c03621"
    },
    {
      "key": "Lin2026",
      "category": "d",
      "category_label": "Review or position paper",
      "study_type": "review",
      "study_type_detail": "Perspective/review",
      "reviewer_suggested": true,
      "authors_short": "Lin J, Meng X, Xie Y, et al.",
      "author_count": 20,
      "title": "Selectivity and stability reshaping high-sensitivity detection boundaries: A technical leap and paradigm shift in semiconductor surface-enhanced Raman scattering",
      "journal": "Nano Research",
      "journal_abbrev": "Nano Res",
      "year": 2026,
      "volume": "19",
      "issue": "3",
      "pages_or_article": "94908347",
      "doi": "10.26599/NR.2026.94908347",
      "open_access": {
        "status": "gold",
        "short": "Gold (SciOpen PDF)",
        "detail": "Gold OA; publisher PDF at SciOpen. OpenAlex/Semantic Scholar report CC BY. Crossref has no license field.",
        "url": "https://www.sciopen.com/local/article_pdf/10.26599/NR.2026.94908347.pdf"
      },
      "specimen_or_cohort": "N/A (perspective).",
      "description": "Perspective marking 50 years of SERS that argues for rationally designed semiconductor substrates and reviews band-structure/charge-transfer modulation strategies (energy-level customization, amorphization, quasi-metallization, morphology control). It highlights bio-sensing and cancer-diagnosis prospects while flagging standardization gaps in substrate reproducibility and data comparability.",
      "category_rationale": "Reviewer-suggested; 2026 perspective on semiconductor SERS, selectivity/stability and standardization.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": null,
        "pmcid": null,
        "notes": "Not indexed in PubMed/Europe PMC at check time. Crossref issue date 2026-03; OpenAlex and EurekAlert list online 2025-12-14. Cite 2026;19(3):94908347. Abstract from OpenAlex/publisher."
      },
      "citation": "Lin J, Meng X, Xie Y, et al. Selectivity and stability reshaping high-sensitivity detection boundaries: A technical leap and paradigm shift in semiconductor surface-enhanced Raman scattering. Nano Research. 2026;19(3):94908347. DOI: 10.26599/NR.2026.94908347.",
      "url": "https://doi.org/10.26599/NR.2026.94908347"
    },
    {
      "key": "Meng2025",
      "category": "d",
      "category_label": "Review or position paper",
      "study_type": "review",
      "study_type_detail": "Review",
      "reviewer_suggested": true,
      "authors_short": "Meng XY, Xie YJ, Sun L, et al.",
      "author_count": 6,
      "title": "Electromagnetic field-charge transfer synergy boosted SERS in noble metal–semiconductor nanohybrids for environmental and bio-detection",
      "journal": "Rare Metals",
      "journal_abbrev": "Rare Metals",
      "year": 2025,
      "volume": "44",
      "issue": "12",
      "pages_or_article": "9702-9725",
      "doi": "10.1007/s12598-025-03558-7",
      "open_access": {
        "status": "closed",
        "short": "Closed",
        "detail": "Unpaywall reports closed; no OA full text found.",
        "url": null
      },
      "specimen_or_cohort": "N/A (review).",
      "description": "Reviews noble metal–semiconductor nanohybrid SERS substrates, covering the roles of metal oxides (oxygen vacancies), metal sulfides (narrow band gaps) and MOFs (high surface area), and photo-induced charge transfer. It discusses environmental and bio-detection applications, selectivity/long-term stability challenges, and integration with imaging and machine learning.",
      "category_rationale": "Reviewer-suggested; 2025 review of noble metal-semiconductor SERS nanohybrids for environmental and bio-detection.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": null,
        "pmcid": null,
        "notes": "Not indexed in PubMed/Europe PMC at check time. Crossref metadata and abstract; review type confirmed by OpenAlex/Semantic Scholar."
      },
      "citation": "Meng XY, Xie YJ, Sun L, et al. Electromagnetic field-charge transfer synergy boosted SERS in noble metal–semiconductor nanohybrids for environmental and bio-detection. Rare Metals. 2025;44(12):9702-9725. DOI: 10.1007/s12598-025-03558-7.",
      "url": "https://doi.org/10.1007/s12598-025-03558-7"
    },
    {
      "key": "CiallaMay2024",
      "category": "d",
      "category_label": "Review or position paper",
      "study_type": "review",
      "study_type_detail": "Review",
      "reviewer_suggested": false,
      "authors_short": "Cialla-May D, Bonifacio A, Bocklitz T, et al.",
      "author_count": 12,
      "title": "Biomedical SERS – the current state and future trends",
      "journal": "Chemical Society Reviews",
      "journal_abbrev": "Chem Soc Rev",
      "year": 2024,
      "volume": "53",
      "issue": "18",
      "pages_or_article": "8957-8979",
      "doi": "10.1039/d4cs00090k",
      "open_access": {
        "status": "hybrid",
        "short": "Hybrid (CC BY 3.0)",
        "detail": "Unpaywall reports hybrid OA; Crossref lists CC BY 3.0. Europe PMC marks the article OA=N at check time; verify publisher page.",
        "url": "https://pubs.rsc.org/en/content/articlepdf/2024/cs/d4cs00090k"
      },
      "specimen_or_cohort": "N/A (review).",
      "description": "Broad review of biomedical SERS covering sample collection and pretreatment, direct/indirect and targeted/non-targeted detection schemes, and SERS-active sensing surfaces. It surveys applications in infectious diseases, cancer diagnostics and therapeutic drug monitoring, and discusses portable Raman systems for point-of-care testing.",
      "category_rationale": "Authoritative 2024 review of biomedical SERS and clinical/point-of-care translation.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "39109571",
        "pmcid": null,
        "notes": "Crossref and PubMed/Europe PMC agree; PubMed lists Review. OA status conflict: Unpaywall hybrid + Crossref CC BY 3.0, but Europe PMC OA=N."
      },
      "citation": "Cialla-May D, Bonifacio A, Bocklitz T, et al. Biomedical SERS – the current state and future trends. Chemical Society Reviews. 2024;53(18):8957-8979. DOI: 10.1039/d4cs00090k.",
      "url": "https://doi.org/10.1039/d4cs00090k"
    },
    {
      "key": "Culha2026",
      "category": "d",
      "category_label": "Review or position paper",
      "study_type": "review",
      "study_type_detail": "Review (perspective)",
      "reviewer_suggested": false,
      "authors_short": "Culha M, Nguyen T, Johnson A, et al.",
      "author_count": 4,
      "title": "Label-Free Surface-Enhanced Raman Scattering in Liquid Biopsy for Cancer Detection: Promise, Pitfalls, and the Need for Biological Grounding",
      "journal": "Analytical Chemistry",
      "journal_abbrev": "Anal Chem",
      "year": 2026,
      "volume": "98",
      "issue": "46",
      "pages_or_article": "33519-33532",
      "doi": "10.1021/acs.analchem.6c05680",
      "open_access": {
        "status": "closed",
        "short": "Closed",
        "detail": "Unpaywall reports closed; no OA full text found.",
        "url": null
      },
      "specimen_or_cohort": "N/A (perspective/review).",
      "description": "Critical perspective on label-free, colloidal-NP SERS liquid biopsy for cancer detection. It argues that measured spectra reflect a selected interfacial molecular ensemble rather than bulk composition, and identifies small/narrow cohorts, heterogeneous protocols, limited independent validation, and weak molecular attribution as barriers to reproducibility and clinical translation.",
      "category_rationale": "Recent critical perspective on clinical translation, reproducibility and biological grounding of SERS liquid biopsy.",
      "verification": {
        "crossref": "verified 2026-12-20",
        "pmid": "43074629",
        "pmcid": null,
        "notes": "Crossref and PubMed/Europe PMC agree; PubMed lists Review. Abstract explicitly calls it a perspective."
      },
      "citation": "Culha M, Nguyen T, Johnson A, et al. Label-Free Surface-Enhanced Raman Scattering in Liquid Biopsy for Cancer Detection: Promise, Pitfalls, and the Need for Biological Grounding. Analytical Chemistry. 2026;98(46):33519-33532. DOI: 10.1021/acs.analchem.6c05680.",
      "url": "https://doi.org/10.1021/acs.analchem.6c05680"
    }
  ]
}
```
