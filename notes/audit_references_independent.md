# Independent reference-integrity audit

**Manuscript:** *Surface-enhanced Raman scattering biosensors for disease detection: assay formats, validation gaps and a minimum reporting framework* (target: *Analytical Methods*, RSC Critical Review)

**Files audited:** `manuscript/manuscript_final.md` and `manuscript/Manuscript_SERS_reporting_survey.docx`
**Audit date:** 22 December 2026
**Auditor:** `ref-auditor` (independent, read-only audit; no manuscript, data, figure or code file was modified. This report is the only workspace file written by the auditor.)
**Current snapshot:** MD `manuscript_final.md` mtime 2026-12-22 12:28:30, SHA-256 `8ccb06885dc318c0acb4d493bed9547dbf418d8993e71fc75642f8f2bedfb81c`; DOCX mtime 2026-12-22 12:28:32, SHA-256 `c63074f1120a0cc5853cc3f14b52a09482ed4d87c626ba2485ce1be9c59b61d6`.

> **Important snapshot note (concurrent update).** When this audit began, the reference list had an entry-specific link for only 34 of 94 entries (33 DOIs + the ICH URL for [92]); [93]/[94] contained only the generic domain `www.eurachem.org`, and six entries had incomplete bibliographic fields. At **12:28:30 MD / 12:28:32 DOCX**, while the audit was running, another process updated both files: all 91 DOI-bearing entries now have a `https://doi.org/...` link, all three standards have an entry-specific official URL, and the six metadata defects listed below were corrected. The DOCX reference list is now character-for-character identical to the MD reference list. The timing of this update is not attributable to this auditor. Table verdicts below record the **as-found baseline**; the final column records the exact correction and its current status. The current snapshot is separately assessed in §3.5.

---

## 1. Bottom line

**Overall verdict: the reference list is genuine, current and sound.** Every one of the 94 references exists, the 91 DOI-bearing records resolve and match the manuscript's title, first author, author order/count, journal and issue-level metadata, and the three standards/reports are real official documents with the stated editions/editors and, where stated, ISBN. There are **no ghost or fabricated references (0/94)**, **no duplicate papers or DOIs (0)**, **no retracted papers (0)**, **no preprint-only records (0)** and **no uncited references (0)**.

The audit is nevertheless not a rubber stamp. It found:

- **60 baseline link gaps**: 58 DOI-bearing entries lacked a DOI, and the two Eurachem entries lacked an entry-specific URL. In the baseline, only 34/94 entries had an entry-specific direct link (33 DOI + the ICH page); [93]/[94] had only `www.eurachem.org`. (If generic domain text is counted, 36 entries contained some URL text, but only 34 were entry-specific. This reconciles the "34 of 94" figure in the brief.)
- **6 baseline bibliographic metadata defects** — [19], [42], [53], [58], [73], [74] — all missing or incomplete article numbers/page ranges/volume. All six are now corrected in the current snapshot.
- **1 current completeness regression**: the 12:28 update removed the two official ICH Q2(R2) correction dates from [92]; the official ICH PDF confirms corrections dated 30 November 2023 and 4 April 2025. Restoring that parenthetical is recommended. This is a completeness issue, not a false citation.
- **2 post-publication notices (not retractions)**: [14] has a published Comment (13 December 2026) and an authors' Response (19 December 2026) challenging the band assignments; [48] has an 18 April 2024 correction for authors' affiliations. Neither is a retraction or expression of concern, and neither changes the citation metadata; see §3.6.
- **12 citation clusters with a citation-support finding**: 5 confirmed mismatches/overclaims, 1 probable numeric misstatement, and 6 minor overbreadth/wording issues. No citation number points to an unrelated paper; the defects are overbroad claims, non-SERS sources used in SERS-specific claims, and one source used for a claim it did not test. Four further caveats (two cluster-level, two reference/sentence-level) are recorded in §5.4.
- **Citation numbering is clean**: 94/94 references are cited; first appearances are exactly 1, 2, …, 94; there are no out-of-range citations, no citations after the reference list, and no citations in the figure legends. The DOCX has the same 94 citation clusters and the same first-appearance order.

### Counts at a glance

| Check | Baseline as-found | Current snapshot |
|---|---:|---:|
| References listed | 94 | 94 |
| DOI-bearing references | 91 | 91 |
| Standards/reports with entry-specific official URL | 1/3 | 3/3 |
| Entries with entry-specific direct link | 34/94 | 94/94 |
| DOI links present among 91 DOI entries | 33/91 | 91/91 |
| Bibliographic metadata defects | **6** | **0** (plus [92] completeness note) |
| Baseline table verdicts | **34 VERIFIED / 60 CORRECTED / 0 PROBLEM** | 94/94 records and links verified |
| Ghost / fabricated | **0** | **0** |
| Duplicate DOI or same paper twice | **0** | **0** |
| Retracted / expression of concern | **0** | **0** |
| Post-publication notices (comments/corrections, not retractions) | 2 | same |
| Preprint-only records | **0** | **0** |
| Uncited references | **0** | **0** |
| In-text citation clusters | 94 | 94 (DOCX identical) |
| Clusters flagged | 12 (5 confirmed, 1 probable, 6 minor) | same |
| Additional caveats (not counted) | 4 | same |

**Exact baseline list of entries needing correction (60).** Link gaps: `[1-5, 8-10, 19-31, 33-35, 40-46, 53-54, 56-59, 65-66, 68-75, 81-91, 93-94]`. Of these, **6 also needed metadata corrections** — **[19], [42], [53], [58], [73], [74]** — and [93]/[94] needed an entry-specific Eurachem URL. The remaining 52 were DOI-only gaps. Every one of these 60 gaps is already closed in the current snapshot; the exact corrected link or metadata is in the entry table (§4) and the six cases are detailed in §3.3.

**Current outstanding reference-level action:** restore the ICH correction dates in **[92]** (see §3.4 and §6). No other link or bibliographic-field change is needed.

---

## 2. Scope and method

### 2.1 What was audited

- **References:** all 94 entries under `## References` in `manuscript_final.md`, plus the same 94 entries in the DOCX. The source pool `notes/refs_pool.json` was used only to propose candidate DOIs; every candidate DOI was independently re-verified.
- **Body citations:** everything before `## References`, including table placeholders; numeric ranges were expanded; citations in the DOCX body **and tables** were also parsed.
- **Claims:** for every citation cluster, the cited titles were compared with the sentence/paragraph claim; for more than 25 claim-specific or numerical statements, abstracts were read and, for [39], [87], [92], [93], [94] and the publisher page for [42], full text/PDF was inspected. [62]'s ACS full text and [61]'s abstract could not be opened (HTTP 403); those limitations are recorded in §7.

### 2.2 Sources and codes used in the table

| Code | Source | What it verifies |
|---|---|---|
| **CR** | Crossref REST API, `api.crossref.org/works/{doi}` (or batched `filter=doi:...`) | Canonical title, author list/order, journal, volume, issue, page/article number, publication dates, type, retraction/update relations |
| **OA** | OpenAlex, `api.openalex.org/works/https://doi.org/{doi}` | Independent title, authors, year, biblio, venue, type, `is_retracted`, preprint relations |
| **EPMC** | Europe PMC REST search, `query=DOI:"{doi}"`, `resultType=core` | PubMed/PMC record: title, author string, journal, year, volume/issue/pages, publication types, PMID |
| **H** | DOI handle API, `doi.org/api/handles/{doi}` | Registration and resolution of the DOI (`responseCode=1`) and the target publisher URL |
| **Publisher page / PDF** | Official journal/standards pages and PDFs | Page ranges where Crossref/OpenAlex store only the start page; exact standard editions/ISBN/correction history |

All 91 DOI handles returned `responseCode=1`; all resolved to publisher domains (ACS, Elsevier, Wiley, RSC, Nature, Science, Thieme/other society sites, etc.). Crossref and OpenAlex are not fully independent of each other (OpenAlex ingests Crossref metadata), so the audit did not treat them as the only two sources: Europe PMC was used for 85/91 records, publisher pages for [42] and [74], and the three standards were checked against their official page **and** PDF.

### 2.3 Acceptance rules

- **Title:** normalized (case/punctuation/diacritics/hyphens) Crossref title must be contained in the manuscript entry; CR/OA/EPMC titles must agree after normalization.
- **Authors:** first author surname and the full sequence/count of listed authors must match Crossref; `et al.` is acceptable only when the canonical author count exceeds the number listed; author count/order was checked for all 91 articles.
- **Venue/year:** journal name matches; year is the issue year (Crossref `published-print`/`published-issue`, falling back to `issued`). Online-first years are recorded in §3.1 and are not treated as errors where the issue year matches the publisher citation.
- **Volume/issue/pages:** must match the canonical record; where Crossref stores only a start page or omits volume, EPMC/OpenAlex/publisher PDF was used to complete the range.
- **Link:** for DOI-bearing entries, the DOI must resolve and its metadata must point to the manuscript work; for standards, the link must be an official page/PDF for the stated edition.
- **Verdict:** `VERIFIED` = baseline had an entry-specific link and all fields correct; `CORRECTED` = baseline lacked a direct link and/or had incomplete metadata, exact correction supplied, and the current snapshot applies it; `PROBLEM` = unresolved mismatch, ghost, duplicate or unsupported record. For the current snapshot, all 94 records/links are verified; [92] carries a completeness note.

---

## 3. Bibliographic verification results

### 3.1 Multi-source agreement, resolution and integrity checks

- **DOI resolution:** **91/91** DOI handles returned `responseCode=1`; no DOI was unregistered or redirected to a different work. Current `https://doi.org/...` links match the pool/canonical DOI for all 91 (0 mismatches).
- **Crossref:** **91/91** records returned; title, first author, listed author sequence/count, journal and issue-level year matched the manuscript. Crossref title was contained in the manuscript entry in all 91 cases.
- **OpenAlex:** **91/91** records returned; title and author-count agreement in all 91; first-author names agree modulo hyphenation/Chinese transliteration ([9], [37], [64]); apart from those display-name forms and online-first years, the only difference from Crossref was punctuation in one journal name.
- **Europe PMC:** **85/91** DOI queries returned a record; titles/years matched. The six not indexed are **[1], [6], [7], [42], [54], [61]**; these were verified by Crossref + OpenAlex + DOI handle, and [42] additionally at the Optica publisher page.
- **Authors:** 91/91 article entries matched Crossref on first author, author count and order. `et al.` was used only where the canonical author count was greater than the number listed (e.g. [40] 9 authors, [48] 34 authors, [52] 80 authors). One cosmetic abbreviation: [83] uses PubMed-style `Turner RF` where Crossref expands `Robin F.B.`; no correction needed.
- **Journals:** 91/91 matched. Only OpenAlex's omission of a colon in [44]'s journal name differed; not an error. Current journal names are consistent full names.
- **Years:** 91/91 issue years match Crossref print/issue dates. Eleven entries have an earlier online-first year — **[3] 2019→2020, [6] 2025→2026, [10] 2018→2019, [11] 2024→2025, [13] 2023→2024, [23] 2005→2006, [36] 2021→2022, [50] 2018→2019, [63] 2023→2024, [67] 2023→2024, [79] 2024→2025** — and the manuscript consistently cites the issue year, which is correct for the publisher's volume/issue citation. No year error found.
- **Retractions / expressions of concern:** OpenAlex `is_retracted=false` for all 91; no Crossref `update-to`/retraction relation; no EPMC "Retracted Publication" type. **0** retractions/expressions of concern. Two post-publication notices were found — a Comment/Response on [14] and a minor affiliation correction for [48]; neither is a retraction (see §3.6).
- **Preprints:** five published articles have Crossref `has-preprint` relations — **[20], [24], [25], [39], [70]** — and [62] has a ChemRxiv preprint (found via Unpaywall). Every citation is to the published journal version, not to a preprint. **0 preprint-only records.**
- **Type:** 68 OpenAlex articles, 22 reviews, and 1 editorial ([51], the CLAIM guideline, published as an editorial/guide in *Radiology: Artificial Intelligence*). The editorial type is appropriate for [51] and is not a defect.
- **Duplicates:** no repeated DOI and no repeated normalized title across the 94 entries. [51]/[52] are the 2020 CLAIM checklist and its 2024 update; [47]/[48] are STARD 2015 and TRIPOD+AI; [49]/[50] are QUADAS-2 and PROBAST; these are distinct documents, not duplicates. **0 duplicates.**
- **2026-dated items:** all 2026-dated DOIs ([6], [14], [15], [17], [32], [61], [62], [64], [94]) return matching publisher records dated on or before 22 December 2026; [6] is a March 2026 issue (online 18 December 2025), and the manuscript's 2026 year is the issue year. No future-dated or fictional record was found.

### 3.2 What "verified" means for the 91 articles

For each DOI, the audit checked that the DOI resolved to the same work (handle), that Crossref and OpenAlex gave the same title and author count, that Europe PMC (where indexed) gave a compatible record, and that journal/year/volume/issue/pages matched the manuscript. The entry table records the sources used. The evidence appendix records DOI, Crossref/OpenAlex short title and year, Europe PMC PMID/year and the handle target for every one of the 91 articles.

### 3.3 Baseline metadata defects (6), exact corrections and evidence

These six were the only bibliographic-field defects found in the baseline. All six were in the baseline missing-link group; all six are **already corrected** in the current snapshot.

| Ref | Baseline defect | Exact correction now in current snapshot | Independent evidence |
|---:|---|---|---|
| **19** | Missing article number: `2015;7(274).` | `2015;7(274):274ra19.` | OpenAlex `biblio` first/last page `274ra19`; EPMC `pageInfo` 274ra19; DOI `10.1126/scitranslmed.aaa2384` resolves to Science Translational Medicine |
| **42** | Incomplete page range: `2017;9(2):315.` (Crossref/OpenAlex store start page only; baseline journal abbreviated) | `2017;9(2):315-428.`; journal now full `Advances in Optics and Photonics` | Optica publisher page: Vol. 9, Issue 2, **pp. 315-428**; DOI `10.1364/AOP.9.000315`; Crossref page field only `315`, OpenAlex only `315` — publisher page was decisive |
| **53** | Incomplete page range: `2008;37(5):912.` | `2008;37(5):912-920.` | EPMC `pageInfo` 912-920; OpenAlex `last_page` 920; RSC handle URL includes `37/5/912-920`; Crossref only start page 912 |
| **58** | Incomplete page range: `2012;41(21):7085.` | `2012;41(21):7085-7107.` | EPMC `pageInfo` 7085-7107; OpenAlex `last_page` 7107; RSC handle URL includes `41/21/7085-7107`; Crossref only start page 7085 |
| **73** | Missing volume and end page: `2015:537.` | `2015;10:537-547.` | EPMC volume 10, `pageInfo` 537-547; OpenAlex `volume` 10, `last_page` 547; Crossref omits volume and end page |
| **74** | Article-number/issue-pagination presentation: `2012;17(03):1-6.` | `2012;17(3):037003.` | EPMC `pageInfo` 037003; SPIE handle URL .../volume-17/issue-03/037003/...; Crossref `page` `1-6` is PDF internal pagination, not the article number; issue is 3 (EPMC) / 03 (Crossref) |

Minor style normalisations that are **not** counted as metadata errors: [34] baseline `Biosensors (Basel)` → current `Biosensors` (MDPI journal; both acceptable); [42] baseline `Adv. Opt. Photon.` → current full name; [6]/[11]/etc. issue-year vs online-first year (see §3.1). No other author, title, journal, year, volume, issue or page mismatch was found.

**Link gaps.** Baseline entry-specific links were present for 33 DOI entries plus [92]; 58 DOI entries lacked a DOI, and [93]/[94] had only the generic domain. The exact 60-entry list is in §1; the current snapshot adds a verified link to every entry. No DOI link is wrong; all 91 current links match the canonical DOI. The 52 link-only baseline entries were otherwise bibliographically correct.

### 3.4 The three standards/reports (non-DOI)

All three are real, and the editions/editors/ISBN currently stated are accurate. The current URLs are official landing pages; direct PDFs are given below as optional more precise links.

| Ref | Official landing page (HTTP 200) | Direct official PDF | Edition/year/ISBN checks | Verdict |
|---:|---|---|---|---|
| **92** ICH Q2(R2) | `https://ich.org/guidelines/q2/` | `https://ich.org/wp-content/uploads/2026/10/ICH_Q2R2_Guideline_2023_1130_ErrorCorrection_2025.pdf` (35 pp.) | Page: Q2(R2), status Implementation (Step 5), adopted (Step 4) **1 November 2023**. PDF p. 2 document history: **error correction 30 November 2023** (Table 5 and Tables 6–11) and **formatting/reference correction 4 April 2025** (Tables 2–3 etc.). No ISBN (guideline). | **VERIFIED** (baseline); current omitted the correction dates — restore |
| **93** Eurachem/CITAC QA guide | `https://www.eurachem.org/index.php/publications/guides/qa` | `https://www.eurachem.org/images/stories/Guides/pdf/Eurachem_CITAC_QAC_2026_EN.pdf` (79 pp.) | Title: *Guide to Quality in Analytical Chemistry: An Aid to Accreditation*, **4th ed. 2026**; first published on the site **6 February 2026**; editors **V. Barwick and K. C. Tsimillis**; **ISBN 978-0-948926-40-2** (PDF p. 3 and citation p. 2). The landing page's publication-date sentence contains a typo ("This third edition") but the title, citation and PDF cover all say fourth edition 2026. | **CORRECTED** (link specific); current link/metadata correct |
| **94** Eurachem MV guide | `https://www.eurachem.org/index.php/publications/guides/mv` | `https://www.eurachem.org/images/stories/Guides/pdf/MV_guide_3rd_ed_V1_EN.pdf` (86 pp.) | Title: *The Fitness for Purpose of Analytical Methods: A Laboratory Guide to Method Validation and Related Topics*, **3rd ed. 2025**; recommended citation **H. Cantwell (ed.)**; official citation does not list an ISBN (none stated; not an error). | **CORRECTED** (link specific); current link/metadata correct |

**Recommended exact [92] text (restore correction dates):**

> [92] International Council for Harmonisation (ICH). ICH Harmonised Guideline: Validation of Analytical Procedures Q2(R2). Final version, adopted 1 November 2023 (error corrections 30 November 2023 and 4 April 2025). Geneva: ICH; 2023. https://ich.org/guidelines/q2/ (PDF: https://ich.org/wp-content/uploads/2026/10/ICH_Q2R2_Guideline_2023_1130_ErrorCorrection_2025.pdf)

**Current [93]/[94] entries are acceptable as they stand.** If a direct PDF is wanted, append the PDF URLs above to the existing landing-page URLs.

### 3.5 Current snapshot status

- MD and DOCX now contain **94/94 entry-specific links** (91 DOI links + 3 official standard URLs).
- All **six** metadata corrections in §3.3 are present in both MD and DOCX; the DOCX reference paragraphs are identical to the MD paragraphs.
- The only reference-level edit still recommended is restoring the two ICH correction dates in **[92]** (the current text is true but less complete than the official version history).
- No link or bibliographic-field defect remains. The current 94 entries are therefore **94/94 bibliographically verified**; the baseline table's 60 `CORRECTED` rows reflect defects that have been repaired.

### 3.6 Post-publication notices (not retractions)

- **[14] (Cao et al., *Anal. Chem.* 2026;98(19):14204–14216) has a published Comment and Response.** On 13 December 2026 (Crossref; the ACS page lists 14 December), *Analytical Chemistry* published “Comment on ‘Dual-Modal Serum and Urine SERS Metabolic Fingerprint for the Diagnosis and Activity Assessment of Childhood Lupus Nephritis’” by Alois Bonifacio (DOI `10.1021/acs.analchem.6c03228`). The Comment argues that serum SERS bands assigned by Cao et al. to aromatic amino acids, lactate, pyruvate, fatty acids and nucleosides are dominated by the purine metabolites uric acid and hypoxanthine, and that the biochemical narrative is therefore likely inaccurate. The authors' Response was published on 19 December 2026 (DOI `10.1021/acs.analchem.6c04833`). EPMC indexes the Comment as “Erratum in”, but Crossref's title is “Comment on…” — it is a scientific critique, **not** a retraction or expression of concern. [14]'s metadata and DOI are correct, and the manuscript cites it only for the demonstration of dual-modal serum/urine fingerprints, not for the band assignments. No citation change is required; consider acknowledging the debate or avoiding reliance on the band-level interpretation.
- **[48] (TRIPOD+AI) has a minor correction.** BMJ published correction `10.1136/bmj.q902` on 18 April 2024 (“minor changes have been made to correct the authors' affiliations; the article and PDF have been updated”). A separate commentary (`10.1136/bmj.q824`) is an editorial, not a correction. The main citation metadata are unchanged; no action is required.
- The other EPMC comment/preprint links found in this set are editorial commentary or preprint links ([4], [24], [49]; preprints for [20], [24], [25], [39], [70]), not corrections or retractions.

---

## 4. Entry-by-entry audit table

**How to read the table.** The `Correct DOI / URL` column is the exact link that should be used (and is present in the current snapshot). `Sources` uses the codes defined in §2.2. `Baseline verdict` is the verdict on the record as found at the start of the audit: `VERIFIED` = link present and fields correct; `CORRECTED` = link missing and/or metadata incomplete, with the exact correction supplied; `PROBLEM` = unresolved (none). The final column records the baseline defect and the exact correction/current status. Every row's current link was checked to resolve to the work identified in the row.

| # | First author | Short title | Correct DOI / URL | Sources | Baseline verdict | Baseline defect → exact correction / current status |
|---|---|---|---|---|---|---|
| 1 | Kneipp | Single Molecule Detection Using Surface-Enhanced Raman… | https://doi.org/10.1103/physrevlett.78.1667 | CR, OA, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 2 | Nie | Probing Single Molecules and Single Nanoparticles by… | https://doi.org/10.1126/science.275.5303.1102 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 3 | Langer | Present and Future of Surface-Enhanced Raman Scattering | https://doi.org/10.1021/acsnano.9b04224 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 4 | Li | Shell-isolated nanoparticle-enhanced Raman spectroscopy | https://doi.org/10.1038/nature08907 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 5 | Zhang | Ultrastable Substrates for Surface-Enhanced Raman… | https://doi.org/10.1021/ja0638760 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 6 | Lin | Selectivity and stability reshaping high-sensitivity… | https://doi.org/10.26599/nr.2026.94908347 | CR, OA, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 7 | Meng | Electromagnetic field-charge transfer synergy boosted SERS in… | https://doi.org/10.1007/s12598-025-03558-7 | CR, OA, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 8 | Liu | SERS Tags for Biomedical Detection and Bioimaging | https://doi.org/10.7150/thno.66859 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 9 | Cialla-May | Biomedical SERS - the current state and future trends | https://doi.org/10.1039/d4cs00090k | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 10 | Tran | Rapid, Quantitative, and Ultrasensitive Point-of-Care… | https://doi.org/10.1002/anie.201810917 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 11 | Chen | Sensitive phenotyping of serum extracellular vesicles on a… | https://doi.org/10.1016/j.bios.2024.116724 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 12 | Zhou | Glycan Profiling in Small Extracellular Vesicles with a SERS… | https://doi.org/10.1002/advs.202401818 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 13 | Linh | 3D plasmonic hexaplex paper sensor for label-free human… | https://doi.org/10.1016/j.bios.2023.115779 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 14 | Cao | Dual-Modal Serum and Urine SERS Metabolic Fingerprint for the… | https://doi.org/10.1021/acs.analchem.6c00198 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. Post-publication Comment/Response noted (§3.6). |
| 15 | Choi | Digital SERS Nanoprobe Immunoassay With Single-Particle… | https://doi.org/10.1002/smtd.202600005 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 16 | Gu | Multiwavelength Surface-Enhanced Raman Scattering… | https://doi.org/10.1021/acssensors.4c01873 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 17 | Cheng | Molecule-Level Interpretable SERS Diagnosis of Prostate… | https://doi.org/10.1021/acssensors.5c03331 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 18 | Zhao | Plasmonic trimers designed as SERS-active chemical traps for… | https://doi.org/10.1038/s41467-024-50321-0 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 19 | Jermyn | Intraoperative brain cancer detection with Raman spectroscopy… | https://doi.org/10.1126/scitranslmed.aaa2384 | CR, OA, EPMC, H | CORRECTED | Baseline `2015;7(274).` → `2015;7(274):274ra19.`; DOI added. Evidence: OpenAlex biblio + EPMC pageInfo 274ra19. Applied in current snapshot. |
| 20 | Lui | Real-time Raman Spectroscopy for In Vivo Skin Cancer Diagnosis | https://doi.org/10.1158/0008-5472.can-11-4061 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 21 | Bakker Schut | Discriminating Basal Cell Carcinoma from its Surrounding… | https://doi.org/10.1046/j.1523-1747.2002.01807.x | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 22 | Haka | Diagnosing breast cancer by using Raman spectroscopy | https://doi.org/10.1073/pnas.0501390102 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 23 | Malini | Discrimination of normal, inflammatory, premalignant, and… | https://doi.org/10.1002/bip.20398 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 24 | Hollon | Artificial-intelligence-based molecular classification of… | https://doi.org/10.1038/s41591-023-02252-4 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 25 | Ao | Stimulated Raman Scattering Microscopy Enables Gleason… | https://doi.org/10.1158/0008-5472.can-22-2146 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 26 | Evans | Coherent Anti-Stokes Raman Scattering Microscopy: Chemical… | https://doi.org/10.1146/annurev.anchem.1.031207.112754 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 27 | Evans | Chemical imaging of tissue in vivo with video-rate coherent… | https://doi.org/10.1073/pnas.0508282102 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 28 | Freudiger | Label-Free Biomedical Imaging with High Sensitivity by… | https://doi.org/10.1126/science.1165758 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 29 | Verma | Tip-Enhanced Raman Spectroscopy: Technique and Recent Advances | https://doi.org/10.1021/acs.chemrev.6b00821 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 30 | Kang | High Resolution Live Cell Raman Imaging Using Subcellular… | https://doi.org/10.1021/nl504444w | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 31 | Liu | Multiplexed Multicolor Raman Imaging of Live Cells with… | https://doi.org/10.1021/ja806242t | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 32 | Culha | Label-Free Surface-Enhanced Raman Scattering in Liquid Biopsy… | https://doi.org/10.1021/acs.analchem.6c05680 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 33 | Moore | In Vitro and In Vivo SERS Biosensing for Disease Diagnosis | https://doi.org/10.3390/bios8020046 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 34 | Beeram | Recent Trends in SERS-Based Plasmonic Sensors for Disease… | https://doi.org/10.3390/bios13030328 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 35 | Lin | Surface-enhanced Raman spectroscopy: substrate-related issues | https://doi.org/10.1007/s00216-009-2761-5 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 36 | Norton | Quantitative Surface-Enhanced Spectroscopy | https://doi.org/10.1146/annurev-physchem-082720-033751 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 37 | Sloan-Dennison | Advancing SERS as a quantitative technique: challenges… | https://doi.org/10.1186/s40580-024-00443-4 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 38 | Xu | A practical approach to quantitative analytical… | https://doi.org/10.1039/d4cs00861h | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 39 | Blake | Machine Learning of Raman Spectroscopy Data for Classifying… | https://doi.org/10.3390/diagnostics12061491 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 40 | Bell | Towards Reliable and Quantitative Surface-Enhanced Raman… | https://doi.org/10.1002/anie.201908154 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 41 | Kong | Raman spectroscopy for medical diagnostics - From in-vitro… | https://doi.org/10.1016/j.addr.2015.03.009 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 42 | Shipp | Raman spectroscopy: techniques and applications in the life… | https://doi.org/10.1364/aop.9.000315 | CR, OA, H, Optica page | CORRECTED | Baseline `2017;9(2):315.` → `2017;9(2):315-428.`; DOI added. Evidence: Optica publisher page (Vol. 9, Issue 2, pp. 315-428); Crossref/OpenAlex give only start page. Applied in current snapshot. |
| 43 | Perumal | Towards a point-of-care SERS sensor for biomedical and… | https://doi.org/10.1039/d0nr06832b | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 44 | Zheng | Label-free SERS in biological and biomedical applications… | https://doi.org/10.1016/j.saa.2018.01.063 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 45 | Bonifacio | Label-free surface-enhanced Raman spectroscopy of biofluids… | https://doi.org/10.1007/s00216-015-8697-z | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 46 | Ralbovsky | Towards development of a novel universal medical diagnostic… | https://doi.org/10.1039/d0cs01019g | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 47 | Bossuyt | STARD 2015: an updated list of essential items for reporting… | https://doi.org/10.1136/bmj.h5527 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 48 | Collins | TRIPOD+AI statement: updated guidance for reporting clinical… | https://doi.org/10.1136/bmj-2023-078378 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. Minor affiliation correction q902 noted (§3.6). |
| 49 | Whiting | QUADAS-2: A Revised Tool for the Quality Assessment of… | https://doi.org/10.7326/0003-4819-155-8-201110180-00009 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 50 | Wolff | PROBAST: A Tool to Assess the Risk of Bias and Applicability… | https://doi.org/10.7326/m18-1376 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 51 | Mongan | Checklist for Artificial Intelligence in Medical Imaging… | https://doi.org/10.1148/ryai.2020200029 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 52 | Tejani | Checklist for Artificial Intelligence in Medical Imaging… | https://doi.org/10.1148/ryai.240300 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 53 | Qian | Single-molecule and single-nanoparticle SERS: from… | https://doi.org/10.1039/b708839f | CR, OA, EPMC, H | CORRECTED | Baseline `2008;37(5):912.` → `2008;37(5):912-920.`; DOI added. Evidence: EPMC pageInfo 912-920; OpenAlex last_page 920; RSC handle URL. Applied in current snapshot. |
| 54 | Le Ru | Surface Enhanced Raman Scattering Enhancement Factors: A… | https://doi.org/10.1021/jp0687908 | CR, OA, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 55 | Meng | SERS Detection of Trace Carcinogenic Aromatic Amines Based on… | https://doi.org/10.1002/anie.202407597 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 56 | Fang | Measurement of the Distribution of Site Enhancements in… | https://doi.org/10.1126/science.1159499 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 57 | Le | Metallic Nanoparticle Arrays: A Common Substrate for Both… | https://doi.org/10.1021/nn800047e | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 58 | Guerrini | Molecularly-mediated assemblies of plasmonic nanoparticles… | https://doi.org/10.1039/c2cs35118h | CR, OA, EPMC, H | CORRECTED | Baseline `2012;41(21):7085.` → `2012;41(21):7085-7107.`; DOI added. Evidence: EPMC pageInfo 7085-7107; OpenAlex last_page 7107; RSC handle URL. Applied in current snapshot. |
| 59 | De Angelis | Breaking the diffusion limit with super-hydrophobic delivery… | https://doi.org/10.1038/nphoton.2011.222 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 60 | Wang | Single-Atom Cu Anchored on a UiO-66 Surface-Enhanced Raman… | https://doi.org/10.34133/research.0841 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 61 | Wang | Noble metal-containing MAX phase and its derivatives | https://doi.org/10.1016/j.matt.2026.102752 | CR, OA, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 62 | Zhang | An Internal-Standard-Integrated Digital SERS Immunoassay for… | https://doi.org/10.1021/acs.analchem.6c03298 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 63 | Liu | Self-calibrating surface-enhanced Raman scattering-lateral… | https://doi.org/10.1016/j.bios.2023.115840 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 64 | Wan | Robust Cross-Batch SERS Quantification of Nitric Oxide… | https://doi.org/10.1002/smll.75674 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 65 | Cheng | Simultaneous Detection of Dual Prostate Specific Antigens… | https://doi.org/10.1021/acsnano.7b01536 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 66 | Kao | Multiplex Surface-Enhanced Raman Scattering Identification… | https://doi.org/10.1021/acsnano.0c00515 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 67 | Lee | One-Stop Plasmonic Nanocube-Excited SERS Immunoassay Platform… | https://doi.org/10.1002/smll.202304999 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 68 | Wang | Screening and multiple detection of cancer exosomes using an… | https://doi.org/10.1039/c7nr09162a | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 69 | Shin | Single test-based diagnosis of multiple cancer types using… | https://doi.org/10.1038/s41467-023-37403-1 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 70 | Wang | Detection of Circulating Tumor Cells in Human Peripheral… | https://doi.org/10.1158/0008-5472.can-10-3069 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 71 | Liu | Cancer diagnosis using label-free SERS-based exosome analysis | https://doi.org/10.7150/thno.92621 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 72 | Stremersch | Identification of Individual Exosome-Like Vesicles by Surface… | https://doi.org/10.1002/smll.201600393 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 73 | Feng | Surface-enhanced Raman spectroscopy of saliva proteins for… | https://doi.org/10.2147/ijn.s71811 | CR, OA, EPMC, H | CORRECTED | Baseline `2015:537.` → `2015;10:537-547.`; DOI added. Evidence: EPMC volume 10, pageInfo 537-547; OpenAlex volume 10, last_page 547. Applied in current snapshot. |
| 74 | Li | Spectral analysis of human saliva for detection of lung… | https://doi.org/10.1117/1.jbo.17.3.037003 | CR, OA, EPMC, H | CORRECTED | Baseline `2012;17(03):1-6.` → `2012;17(3):037003.`; DOI added. Evidence: EPMC pageInfo 037003; SPIE handle URL; Crossref page 1-6 = PDF pagination. Applied in current snapshot. |
| 75 | Feng | Nasopharyngeal cancer detection based on blood plasma… | https://doi.org/10.1016/j.bios.2010.03.033 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 76 | Feng | Integrated Chemical Array and SERS Profiling of Plasma Small… | https://doi.org/10.1021/acs.nanolett.5c04034 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 77 | Lee | Diagnosis and classification of kidney transplant rejection… | https://doi.org/10.1016/j.bios.2024.116523 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 78 | Wang | Gemini SERS for Cross-Category Biomarker Detection and Early… | https://doi.org/10.1021/acsnano.5c10740 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 79 | Low | An AI-assisted microfluidic paper-based multiplexed… | https://doi.org/10.1016/j.bios.2024.116949 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 80 | Chen | Deep Learning-driven Microfluidic-SERS to Characterize the… | https://doi.org/10.1021/acssensors.4c03621 | CR, OA, EPMC, H | VERIFIED | None — baseline DOI and metadata correct; current link and record verified. |
| 81 | Guo | Optimization of Raman-spectrum baseline correction in… | https://doi.org/10.1039/c6an00041j | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 82 | Liu | Goldindec: A Novel Algorithm for Raman Spectrum Baseline… | https://doi.org/10.1366/14-07798 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 83 | Schulze | A Two-Dimensionally Coincident Second Difference Cosmic Ray… | https://doi.org/10.1366/13-07216 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 84 | Afseth | Raman Spectra of Biological Samples: A Study of Preprocessing… | https://doi.org/10.1366/000370206779321454 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 85 | Guo | Chemometric analysis in Raman spectroscopy from experimental… | https://doi.org/10.1038/s41596-021-00620-3 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 86 | Fan | Deep learning-based component identification for the Raman… | https://doi.org/10.1039/c8an02212g | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 87 | Ho | Rapid identification of pathogenic bacteria using Raman… | https://doi.org/10.1038/s41467-019-12898-9 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 88 | Zhang | Rapid histology of laryngeal squamous cell carcinoma with… | https://doi.org/10.7150/thno.32655 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 89 | Westley | Absolute Quantification of Uric Acid in Human Urine Using… | https://doi.org/10.1021/acs.analchem.6b04588 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 90 | Gu | Sensing Glucose in Urine and Serum and Hydrogen Peroxide in… | https://doi.org/10.1021/acs.analchem.6b01378 | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 91 | Premasiri | The biochemical origins of the surface-enhanced Raman spectra… | https://doi.org/10.1007/s00216-016-9540-x | CR, OA, EPMC, H | CORRECTED | Baseline DOI absent → DOI added; metadata verified. Applied in current snapshot. |
| 92 | ICH | Validation of Analytical Procedures Q2(R2) | https://ich.org/guidelines/q2/ | ICH page + PDF | VERIFIED | None in baseline. Current snapshot dropped correction dates; restore them (see §3.4). |
| 93 | Eurachem/CITAC | Guide to Quality in Analytical Chemistry (4th ed. 2026) | https://www.eurachem.org/index.php/publications/guides/qa | Eurachem page + PDF | CORRECTED | Baseline generic `www.eurachem.org` → entry-specific official Eurachem page URL; edition/ISBN/editor verified. Applied in current snapshot. |
| 94 | Eurachem | Fitness for Purpose of Analytical Methods (3rd ed. 2025) | https://www.eurachem.org/index.php/publications/guides/mv | Eurachem page + PDF | CORRECTED | Baseline generic `www.eurachem.org` → entry-specific official Eurachem page URL; edition/ISBN/editor verified. Applied in current snapshot. |

**Table notes.** (i) `CR, OA, EPMC, H` means Crossref, OpenAlex, Europe PMC and DOI handle; six entries are not indexed in Europe PMC (`[1], [6], [7], [42], [54], [61]`), and [42] was additionally checked at the Optica publisher page. (ii) [92] was already link- and metadata-correct in the baseline (including the correction dates); the current snapshot removed those dates, so its corrective action is a restoration, not a link/metadata defect. (iii) For `CORRECTED` rows, "Applied in current snapshot" was verified directly against the 12:28:30 MD and 12:28:32 DOCX snapshots. (iv) The 60 baseline `CORRECTED` rows are exactly the 60 entries listed in §1; the 34 `VERIFIED` rows are the 33 baseline DOI entries plus [92].

---

## 5. Citation integrity

### 5.1 Coverage, numbering and citation counts

- **94/94 references are cited**; **0 uncited**.
- **94 citation clusters** in the body before `## References`; expanding all ranges (`[1-2]`, `[3-7]`, `[9,32-34]`, `[47-52]`, etc.) gives every number 1–94. No citation number is out of range; no bracket cites a non-existent reference; no citations occur after `## References` or in the figure legends.
- **First-appearance order is exactly 1, 2, …, 94**: reference 1 first appears at line 9, reference 2 at line 9, … reference 91 at line 53, references 92–94 at line 184. There is no out-of-order first appearance.
- **DOCX check:** the DOCX body (including tables) has the same 94 clusters, the same expansion, 94/94 cited and the same first-appearance order; its reference list is identical to the MD.
- **Usage:** 45 references are cited once and 49 are cited more than once (distribution 1×:45, 2×:21, 3×:16, 4×:7, 5×:3, 6×:2). Single use was not treated as a defect; every single-use reference was checked in context. The single-use set is `[1, 2, 13, 18, 19, 20, 21, 22, 23, 26, 27, 28, 29, 30, 31, 33, 53, 56, 57, 58, 59, 60, 61, 65, 66, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 80, 81, 82, 83, 84, 88, 89, 90, 91]`.
- **No citation number points to an unrelated paper.** Every cluster was mapped to the cited titles. The problems below are overbreadth or specific-claim mismatch, not mismatched reference numbers.

### 5.2 Cluster-level findings (12 clusters flagged)

All 94 clusters were reviewed against the cited titles; the most claim-specific clusters (including every flagged cluster) were additionally checked against abstracts/full text. The remaining 80 clusters passed outright; two additional cluster-level caveats ([61] at L29 and the non-SERS ML examples at L51) and two non-cluster notes are recorded in §5.4. The 12 flagged clusters are listed below in line order. Severity: **High** = a reader would be misled about what the cited work shows; **Moderate** = claim overstates or misstates a detail; **Low** = wording/overbreadth worth tightening.

| ID | Line / citation | Claim in manuscript | Finding and evidence | Suggested fix | Severity |
|---|---|---|---|---|---:|
| **F1** | L9 `[11-18]` | Assays demonstrated for **cancer, infectious disease, metabolic disorders and neurological disease** using serum, plasma, saliva, urine, tissue and extracellular vesicles | Refs 11–18 are ovarian cancer (11), lung cancer (12), lung cancer (13), childhood lupus nephritis (14), pancreatic cancer (15), bladder cancer (16), prostate cancer (17) and lung-tumour subtypes (18). None is an infectious, metabolic or neurological disease study. The specimen list is largely supported (serum, plasma/sEVs, saliva, urine, tissue, EVs), but the disease-category list is not. | Narrow to cancer and lupus nephritis: “Assays built on this principle have now been demonstrated for cancer and lupus nephritis using serum/plasma, saliva, urine, tissue and extracellular vesicles [11-18].” If the broader claim is intended, add disease-appropriate citations (existing candidates include [63] for Alzheimer's disease, [89-90] for metabolic markers, [91] for bacterial SERS, though [91] is mechanistic rather than clinical). | High |
| **F2** | L11 `[24-28]` | Examples that have **reached intraoperative or bedside use** include “label-free histology [24-28]” | [24] DeepGlioma is a prospective clinical SRS study and [25] is ex vivo prostate-biopsy SRS; but [26] is a CARS review, [27] is in vivo mouse CARS, and [28] is an SRS technique paper. They are not examples of clinical adoption/bedside use. | Separate clinical examples from methods: cite [19-25] for clinical/translational examples, then say “coherent Raman imaging and stimulated Raman microscopy, the basis of label-free histology, are reviewed in [26-28].” Also consider “advanced furthest” rather than “reached intraoperative or bedside use” for the ex vivo tissue studies. | Moderate |
| **F3** | L11 `[30-31]` | “SERS live-cell imaging has been used mainly for cell biology [30-31]” | [30] is SERS live-cell imaging with gold nanoparticles. [31] (Liu et al., *JACS* 2008) is multiplexed Raman imaging with **isotopically modified single-walled carbon nanotubes**; the abstract describes SWNT Raman tags, not SERS or plasmonic enhancement. It does not support a SERS-specific claim. | “SERS live-cell imaging has been used mainly for cell biology [30]; other Raman-tag live-cell imaging, such as carbon-nanotube tags, has similar uses [31].” Alternatively remove [31] from this sentence. | High |
| **F4** | L13 `[3,6,40]` | “Previous reviews have surveyed SERS substrates and mechanisms [3,6,40]” | [3] and [6] are reviews/perspective on SERS substrates and mechanisms. [40] (Bell et al.) is a Good Analytical Practice/position review on substrate characterisation, enhancement-factor determination and measurement practice; it is not a general review of mechanisms. | “Previous reviews and guidance have surveyed SERS substrates, enhancement mechanisms and measurement practice [3,6,40].” | Low |
| **F5** | L13 `[9,41-42]` | “biomedical SERS applications [9,41-42]” | [9] is a biomedical SERS review. [41] and [42] are broad Raman spectroscopy reviews; they cover SERS as one variation, not SERS-specific biomedical applications. | “biomedical Raman/SERS applications [9,41-42]” or cite more SERS-specific reviews here. | Low |
| **F6** | L13 `[47-52]` | “reporting guidelines for diagnostic and prediction-model studies are well established [47-52]” | [47] STARD, [48] TRIPOD+AI, [51]/[52] CLAIM are reporting guidance; [49] QUADAS-2 and [50] PROBAST are **risk-of-bias/applicability tools**, not reporting guidelines. The manuscript correctly describes them as risk-of-bias tools later. | “reporting and risk-of-bias guidance for diagnostic and prediction-model studies is well established [47-52].” | Low |
| **F7** | L23 `[41-42]` | “biological detection at low concentration **generally relies on plasmonic amplification** [41-42]” | [41] mentions metallic nanoparticles as one strategy among non-linear optical effects and optimised probes; [42] reviews resonance, coherent and enhanced Raman. Neither establishes that low-concentration biological detection “generally relies” on plasmonic amplification; the word “generally” overstates. | “biological detection at low concentration can exploit plasmonic amplification [3,9,36,41-42]” or soften “generally relies” to “often uses.” | Low–Moderate |
| **F8** | L31 `[62]` | “reduced inter-replicate CV from roughly 40–60% to 2–3%, with **recovery of 95–105%** [62]” | The abstract, Semantic Scholar record and Oxford publication record all report “improved **accuracy** to ~95–105%”; none reports “recovery.” ACS full text/Supporting Information could not be opened (HTTP 403), so this is marked **probable, to verify**. If the full text reports spike recovery, cite it explicitly; otherwise “recovery” is a misstatement. | Change “with recovery of 95–105%” to “with accuracy of 95–105%” unless full-text recovery data are confirmed. | Moderate (probable) |
| **F9** | L39 `[10,65-67]` | “multiplexing is possible by using reporters with distinct frequencies, and the chemistry is compatible with **sandwich immunoassays and lateral-flow strips** [10,65-67]” | [10] is a portable SERS lateral-flow assay; [65] and [67] are sandwich immunoassays. [66] is a “confine-and-capture” superhydrophobic SERS platform for multiplex urine metabolites; it is neither a sandwich immunoassay nor a lateral-flow strip. | Cite [66] only for multiplexing: “multiplexing is possible by using reporters with distinct frequencies [66], and the chemistry is compatible with sandwich immunoassays and lateral-flow strips [10,65,67].” | Low |
| **F10** | L49 `[84]` | “normalisation against a stable band can change the apparent **direction of a group difference** when acquisition conditions differ **between cohorts** [84]” | [84] (Afseth et al., *Applied Spectroscopy* 2006) is a preprocessing study of salmon oils, juice, salmon meat, and fat/protein/water mixtures using PLSR. Its abstract reports that baseline correction should precede normalization and that SNV/MSC/EMSC did not handle baseline features; it does not study clinical cohorts or group-difference direction, and its normalization variants are total-intensity/SNV/MSC/EMSC rather than stable-band normalization. The specific claim is not supported by the cited paper. | Either replace [84] with a SERS-specific preprocessing/classification study that directly demonstrates this, or rewrite to what [84] supports: “baseline correction and normalization choices materially affect calibration models; baseline correction should precede normalization [84].” Do not retain the cohort/direction claim without a direct citation. | High |
| **F11** | L53 `[87,91]` | “detect a pathogen in a clinical specimen (for example **bacteria or viruses** [87,91])” | Neither citation supports a viral claim. [87] is **spontaneous Raman** (not SERS) identification of bacteria, validated on clinical isolates; [91] is a **SERS biochemical study of bacteria** (purine metabolites), not detection in a clinical specimen. [87] also does not support the paragraph’s “SERS diagnostics” framing; [91] does not support clinical specimen detection. | Remove “or viruses” or add a clinical viral SERS reference. If keeping bacteria: “detect a pathogen in a clinical specimen (for example bacteria; [87] is Raman identification on clinical isolates and [91] provides the SERS spectral basis).” Better still, add a SERS-specific clinical bacterial/viral detection study and keep [87] only as a Raman comparator. | High |
| **F12** | L192 `[3,8-9,34,41-43,46]` | “Prior reviews of **SERS** for disease detection have concentrated on substrates, mechanisms, applications or machine learning [3,8-9,34,41-43,46]” | [3], [8], [9], [34] and [43] are SERS reviews/guidance; [41]/[42] are broad Raman reviews and [46] is a broad Raman+ML review. The cluster is not solely “reviews of SERS.” | “Prior reviews of Raman and SERS for disease detection…” or remove [41]/[42] from the SERS-specific clause. | Low |

**Count:** 5 confirmed high/moderate mismatches or overclaims (F1, F2, F3, F10, F11), 1 probable numeric misstatement (F8), and 6 minor overbreadth/wording issues (F4–F7, F9, F12).

### 5.3 Claim-specific checks that passed

These checks are recorded because they were the most likely places for a plausible-looking but wrong citation or number. All passed unless noted.

| Ref | Claim or number in text | Evidence |
|---:|---|---|
| [11] | Antibody-functionalised SERS tags, multiplexed serum EV phenotyping, ovarian carcinoma | Abstract: seven-channel SERS microchip; SERS probes conjugated with antibodies against CD9/CD81/EpCAM/CD24/CA125/EGFR; early-stage ovarian carcinoma differentiation, AUC 0.9467 |
| [16] | Label-free urine fingerprints for **bladder cancer** | Abstract: multiwavelength label-free SERS + ML for bladder cancer diagnosis and invasion staging; confirms disease and label-free design |
| [32] | Small cohorts, heterogeneous protocols, limited independent validation | Abstract: “relatively small and clinically narrow cohorts, heterogeneous experimental protocols, and limited independent validation” |
| [39] | Small samples, unreported/suboptimal validation, weak patient-level separation | Abstract: small samples and sub-optimal sampling/validation; full text discusses subject/sample-level splits, paired sampling and generalisation to unseen patients |
| [62] | CV 40–60% → 2–3%; “recovery” 95–105% | Abstract confirms CV and “accuracy to ~95–105%”; **no “recovery” statement found** (see F8) |
| [63] | Internal-standard nanoparticles embedded in a self-calibrating lateral-flow strip for amyloid-β | Abstract: IS-SERS nanoparticles embedded in the test line as self-calibration unit; Aβ1-42 ratiometric quantification |
| [64] | 66.7% reduction in prediction error on unseen matrix batches | Abstract: RMSE reduction **66.69%** in unseen matrix batches; 66.7% is a valid rounding |
| [72] | Label-free exosome profiling | Abstract: gold shell deposited on vesicles; no Raman reporter; single-vesicle SERS with PLS-DA — label-free design |
| [78] | Dual-signal assay for early warning of sudden cardiac death | Abstract: “dual-signal SERS platform” (Gemini) for pyruvate and LDHB in plasma-derived exosomes; ACS-SCD classification |
| [87] | Deep-learning bacterial identification from single-cell spectra | Full text confirms individual bacterial cells and 10 cellular spectra per patient isolate; **but this is Raman, not SERS** (see F11) |

### 5.4 Additional caveats (not counted among the 12)

1. **[61] (L29, “MAX-phase-derived noble-metal materials”) is topically tangential.** It is a *Matter* review of noble-metal-containing MAX phases and MXene derivatives (materials synthesis, catalysis, electronic functionalities); its abstract is not available in Crossref/OpenAlex/Europe PMC and its Crossref reference list contains one explicit SERS item among 114. The title supports the materials claim, but not a SERS-performance claim. Keep only if the source's SERS/sensing section is explicit; otherwise add a SERS-specific MAX-phase paper.
2. **L51 frames non-SERS ML examples under “SERS diagnostics.”** [24], [25], [88] are SRS/SRH; [86] is Raman deep learning; [87] is Raman bacterial identification. The manuscript elsewhere (L63) says non-SERS Raman is included only as context/comparator, so this is a scope-wording issue rather than a reference error; consider “Raman/SERS” or explicit comparator wording in the paragraph.
3. **L41 has an uncited clause:** “aptamer- and antibody-based microfluidic assays;” — add a citation or remove the clause. This is a citation gap, not a mismatched citation.
4. **[93] is a quality/accreditation guide, not a validation-characteristics guide.** It does cover method validation and verification (Section 21) and is a legitimate quality-system reference; [92] and [94] are the direct sources for the A3/A6 validation characteristics. The current use is defensible; if the sentence is intended to say “define validation characteristics,” [92] and [94] carry that weight.

---

## 6. Exact actions

### 6.1 Bibliographic actions

1. **Restore the ICH correction dates in [92].** Use the exact text in §3.4. This is the only outstanding reference-level edit in the current snapshot.
2. **No other link or metadata edits are needed in the current MD/DOCX.** All 60 baseline link gaps and all six baseline metadata defects are already corrected; the DOCX matches the MD. If the pre-12:28 baseline is ever restored, apply the 60 links in §1 and the six metadata corrections in §3.3.
3. **Optional:** append the direct PDF URLs for [92], [93] and [94] after their official landing pages. The landing pages themselves are real and official and are acceptable as the primary link.
4. **No reference should be removed for authenticity reasons.** All 94 are real; all 94 are cited. The only reasons to change a reference are the citation-support fixes below.
5. **Post-publication context:** consider acknowledging the [14] Comment/Response in the text or a note; no citation change is required because the manuscript cites [14] for the dual-modal demonstration, not the band assignments. The [48] affiliation correction is minor and needs no action.

### 6.2 Citation-support actions

**Recommended exact edits for the five confirmed findings plus the probable one:**

- **F1 (L9):** Narrow the disease list to what [11-18] actually support, e.g. “Assays built on this principle have now been demonstrated for cancer and lupus nephritis using serum/plasma, saliva, urine, tissue and extracellular vesicles [11-18].” If the broader disease claim is important, add disease-appropriate references rather than stretching [11-18].
- **F2 (L11):** Split the clinical examples from the methods: “… brain-tumour detection [19], skin-lesion diagnosis [20-21], breast-lesion assessment [22], oral-tissue discrimination [23] and label-free histology [24-25]; coherent Raman imaging methods are reviewed in [26-28].” Consider “advanced furthest” rather than “reached intraoperative or bedside use” for the ex vivo tissue studies.
- **F3 (L11):** Separate [31] from SERS: “… SERS live-cell imaging has been used mainly for cell biology [30]; other Raman-tag live-cell imaging, such as carbon-nanotube tags, has similar uses [31].”
- **F10 (L49):** Remove the unsupported cohort/direction claim or re-cite it. A defensible rewrite: “baseline estimation has no universally correct solution [81-82], cosmic-ray spikes need dedicated filters [83], and baseline-correction/normalisation choices materially affect calibration models, so baseline correction should precede normalisation [84].” If the “group difference / cohort” claim is retained, add a SERS study that directly demonstrates it.
- **F11 (L53):** Remove “or viruses” and do not present [87] as SERS. Suggested: “detect a pathogen in a clinical specimen (for example bacteria; [87] is Raman identification on clinical isolates and [91] provides the SERS spectral basis).” If a viral claim is wanted, add a clinical viral SERS reference; if a SERS clinical bacterial claim is wanted, add a SERS-specific clinical study.
- **F8 (L31):** Unless ACS full text confirms spike recovery, change “with recovery of 95–105%” to “with accuracy of 95–105%.” The CV numbers are confirmed.

**Minor edits (F4–F7, F9, F12):**

- F4: “Previous reviews and guidance have surveyed SERS substrates, enhancement mechanisms and measurement practice [3,6,40].”
- F5: “biomedical Raman/SERS applications [9,41-42].”
- F6: “reporting and risk-of-bias guidance for diagnostic and prediction-model studies is well established [47-52].”
- F7: “biological detection at low concentration can exploit plasmonic amplification [3,9,36,41-42]” (or “often uses” rather than “generally relies on”).
- F9: move [66] to the multiplexing clause: “… multiplexing is possible by using reporters with distinct frequencies [66], and the chemistry is compatible with sandwich immunoassays and lateral-flow strips [10,65,67].”
- F12: “Prior reviews of Raman and SERS for disease detection…” or drop [41]/[42] from the SERS-specific clause.

### 6.3 Things that are specifically clean

- No ghost/fabricated reference, no wrong DOI, no retracted paper, no duplicate, no uncited reference, no reference numbering error.
- No author-order/count error; no journal, year, volume, issue or page error remains in the current snapshot.
- The three standards are genuine and accurately described; [93]'s ISBN and [94]'s editor/edition are correct.
- The 34 baseline entries with an entry-specific link were all bibliographically correct; all 60 baseline corrections have been applied and verified.

---

## 7. Limitations

- **Paywalled full text.** ACS full text/Supporting Information for [62] could not be opened (HTTP 403); the “recovery” finding (F8) is based on the abstract, Semantic Scholar and Oxford record, all of which say **accuracy**, not recovery. If the authors have full text, check the recovery section before changing the sentence. [61]'s abstract was unavailable; its SERS relevance was assessed from the title, journal/type and Crossref reference list. [84] was assessed from its abstract/design; the claim in F10 is not supported by that abstract.
- **Source independence.** Crossref and OpenAlex share metadata lineage; Europe PMC (85/91) and DOI-handle resolution were used as independent checks, but the six non-EPMC entries rely on Crossref + OpenAlex + handle (and the publisher page for [42]). No single source was trusted alone.
- **No human full-text review of all 91 articles.** Claim checks were targeted at the most claim-specific/numerical clusters and at every flagged cluster; other clusters were checked against titles and abstract metadata. This is a reference/citation-integrity audit, not a full systematic review of every claim in every cited paper.
- **Online-first versus issue year.** Eleven entries have an earlier online-first year; the manuscript uses the issue year, consistent with Crossref print/issue metadata and publisher citations. If the target journal requires online-first year, those eleven would change, but that is a style decision, not an integrity error.
- **Concurrent update.** The manuscript/DOCX changed during the audit (12:28:30/32). This report evaluates the named hashes in the header and records the baseline as observed at the start. If further edits occur, re-check the affected entries.
- **No external retraction database beyond OpenAlex/Crossref/EPMC.** These three show no retraction/expression-of-concern signal for any of the 91 DOIs; no separate Retraction Watch/PubMed manual query was run.
- **No companion JSON.** To respect the “only this report file” constraint, the raw evidence summary is embedded in Appendix A rather than written as a second workspace file.

---

## Appendix A. Evidence log for the 91 DOI-bearing references

Short titles are truncated for display; full titles are in the entry table and in the API records. `CR year` is the Crossref print/issue year; `OA year` is OpenAlex `publication_year`; `EPMC` gives PMID and publication year (or “not indexed”). Handle targets are the resolved publisher domains; all 91 handles returned `responseCode=1`. Crossref and OpenAlex titles agreed after normalization in every case, and the manuscript title contains the Crossref title in every case. EPMC titles/years also matched where a record exists.

| # | DOI | Crossref title (year) | OpenAlex title (year) | Europe PMC PMID (year) | DOI handle target |
|---|---|---|---|---|---|
| 1 | 10.1103/physrevlett.78.1667 | Single Molecule Detection Using Surface-Enhanced… (1997) | Single Molecule Detection Using Surface-Enhanced… (1997) | — (not indexed) | link.aps.org |
| 2 | 10.1126/science.275.5303.1102 | Probing Single Molecules and Single Nanoparticles… (1997) | Probing Single Molecules and Single Nanoparticles… (1997) | PMID 9027306 (1997) | www.science.org |
| 3 | 10.1021/acsnano.9b04224 | Present and Future of Surface-Enhanced Raman… (2020) | Present and Future of Surface-Enhanced Raman… (2019) | PMID 31478375 (2020) | pubs.acs.org |
| 4 | 10.1038/nature08907 | Shell-isolated nanoparticle-enhanced Raman… (2010) | Shell-isolated nanoparticle-enhanced Raman… (2010) | PMID 20237566 (2010) | www.nature.com |
| 5 | 10.1021/ja0638760 | Ultrastable Substrates for Surface-Enhanced Raman… (2006) | Ultrastable Substrates for Surface-Enhanced Raman… (2006) | PMID 16881662 (2006) | pubs.acs.org |
| 6 | 10.26599/nr.2026.94908347 | Selectivity and stability reshaping… (2026) | Selectivity and stability reshaping… (2025) | — (not indexed) | www.sciopen.com |
| 7 | 10.1007/s12598-025-03558-7 | Electromagnetic field-charge transfer synergy… (2025) | Electromagnetic field-charge transfer synergy… (2025) | — (not indexed) | onlinelibrary.wiley.com |
| 8 | 10.7150/thno.66859 | SERS Tags for Biomedical Detection and Bioimaging (2022) | SERS Tags for Biomedical Detection and Bioimaging (2022) | PMID 35198078 (2022) | www.thno.org |
| 9 | 10.1039/d4cs00090k | Biomedical SERS - the current state and future… (2024) | Biomedical SERS - the current state and future… (2024) | PMID 39109571 (2024) | pubs.rsc.org |
| 10 | 10.1002/anie.201810917 | Rapid, Quantitative, and Ultrasensitive… (2019) | Rapid, Quantitative, and Ultrasensitive… (2018) | PMID 30288886 (2019) | onlinelibrary.wiley.com |
| 11 | 10.1016/j.bios.2024.116724 | Sensitive phenotyping of serum extracellular… (2025) | Sensitive phenotyping of serum extracellular… (2024) | PMID 39260102 (2025) | linkinghub.elsevier.com |
| 12 | 10.1002/advs.202401818 | Glycan Profiling in Small Extracellular Vesicles… (2024) | Glycan Profiling in Small Extracellular Vesicles… (2024) | PMID 38885350 (2024) | advanced.onlinelibrary.wiley.com |
| 13 | 10.1016/j.bios.2023.115779 | 3D plasmonic hexaplex paper sensor for label-free… (2024) | 3D plasmonic hexaplex paper sensor for label-free… (2023) | PMID 37922808 (2024) | linkinghub.elsevier.com |
| 14 | 10.1021/acs.analchem.6c00198 | Dual-Modal Serum and Urine SERS Metabolic… (2026) | Dual-Modal Serum and Urine SERS Metabolic… (2026) | PMID 42101362 (2026) | pubs.acs.org |
| 15 | 10.1002/smtd.202600005 | Digital SERS Nanoprobe Immunoassay With… (2026) | Digital SERS Nanoprobe Immunoassay With… (2026) | PMID 41947704 (2026) | onlinelibrary.wiley.com |
| 16 | 10.1021/acssensors.4c01873 | Multiwavelength Surface-Enhanced Raman Scattering… (2024) | Multiwavelength Surface-Enhanced Raman Scattering… (2024) | PMID 39420643 (2024) | pubs.acs.org |
| 17 | 10.1021/acssensors.5c03331 | Molecule-Level Interpretable SERS Diagnosis of… (2026) | Molecule-Level Interpretable SERS Diagnosis of… (2026) | PMID 41604191 (2026) | pubs.acs.org |
| 18 | 10.1038/s41467-024-50321-0 | Plasmonic trimers designed as SERS-active… (2024) | Plasmonic trimers designed as SERS-active… (2024) | PMID 38997298 (2024) | www.nature.com |
| 19 | 10.1126/scitranslmed.aaa2384 | Intraoperative brain cancer detection with Raman… (2015) | Intraoperative brain cancer detection with Raman… (2015) | PMID 25673764 (2015) | www.science.org |
| 20 | 10.1158/0008-5472.can-11-4061 | Real-time Raman Spectroscopy for In Vivo Skin… (2012) | Real-time Raman Spectroscopy for In Vivo Skin… (2012) | PMID 22434431 (2012) | aacrjournals.org |
| 21 | 10.1046/j.1523-1747.2002.01807.x | Discriminating Basal Cell Carcinoma from its… (2002) | Discriminating Basal Cell Carcinoma from its… (2002) | PMID 12164926 (2002) | linkinghub.elsevier.com |
| 22 | 10.1073/pnas.0501390102 | Diagnosing breast cancer by using Raman… (2005) | Diagnosing breast cancer by using Raman… (2005) | PMID 16116095 (2005) | pnas.org |
| 23 | 10.1002/bip.20398 | Discrimination of normal, inflammatory… (2006) | Discrimination of normal, inflammatory… (2005) | PMID 16231284 (2006) | onlinelibrary.wiley.com |
| 24 | 10.1038/s41591-023-02252-4 | Artificial-intelligence-based molecular… (2023) | Artificial-intelligence-based molecular… (2023) | PMID 36959422 (2023) | www.nature.com |
| 25 | 10.1158/0008-5472.can-22-2146 | Stimulated Raman Scattering Microscopy Enables… (2023) | Stimulated Raman Scattering Microscopy Enables… (2023) | PMID 36594873 (2023) | aacrjournals.org |
| 26 | 10.1146/annurev.anchem.1.031207.112754 | Coherent Anti-Stokes Raman Scattering Microscopy… (2008) | Coherent Anti-Stokes Raman Scattering Microscopy… (2008) | PMID 20636101 (2008) | www.annualreviews.org |
| 27 | 10.1073/pnas.0508282102 | Chemical imaging of tissue in vivo with… (2005) | Chemical imaging of tissue in vivo with… (2005) | PMID 16263923 (2005) | pnas.org |
| 28 | 10.1126/science.1165758 | Label-Free Biomedical Imaging with High… (2008) | Label-Free Biomedical Imaging with High… (2008) | PMID 19095943 (2008) | www.science.org |
| 29 | 10.1021/acs.chemrev.6b00821 | Tip-Enhanced Raman Spectroscopy: Technique and… (2017) | Tip-Enhanced Raman Spectroscopy: Technique and… (2017) | PMID 28459149 (2017) | pubs.acs.org |
| 30 | 10.1021/nl504444w | High Resolution Live Cell Raman Imaging Using… (2015) | High Resolution Live Cell Raman Imaging Using… (2015) | PMID 25646716 (2015) | pubs.acs.org |
| 31 | 10.1021/ja806242t | Multiplexed Multicolor Raman Imaging of Live… (2008) | Multiplexed Multicolor Raman Imaging of Live… (2008) | PMID 18803379 (2008) | pubs.acs.org |
| 32 | 10.1021/acs.analchem.6c05680 | Label-Free Surface-Enhanced Raman Scattering in… (2026) | Label-Free Surface-Enhanced Raman Scattering in… (2026) | PMID 43074629 (2026) | pubs.acs.org |
| 33 | 10.3390/bios8020046 | In Vitro and In Vivo SERS Biosensing for Disease… (2018) | In Vitro and In Vivo SERS Biosensing for Disease… (2018) | PMID 29751641 (2018) | www.mdpi.com |
| 34 | 10.3390/bios13030328 | Recent Trends in SERS-Based Plasmonic Sensors for… (2023) | Recent Trends in SERS-Based Plasmonic Sensors for… (2023) | PMID 36979540 (2023) | www.mdpi.com |
| 35 | 10.1007/s00216-009-2761-5 | Surface-enhanced Raman spectroscopy… (2009) | Surface-enhanced Raman spectroscopy… (2009) | PMID 19381618 (2009) | link.springer.com |
| 36 | 10.1146/annurev-physchem-082720-033751 | Quantitative Surface-Enhanced Spectroscopy (2022) | Quantitative Surface-Enhanced Spectroscopy (2021) | PMID 34936809 (2022) | www.annualreviews.org |
| 37 | 10.1186/s40580-024-00443-4 | Advancing SERS as a quantitative technique… (2024) | Advancing SERS as a quantitative technique… (2024) | PMID 39154073 (2024) | nanoconvergencejournal.springeropen.com |
| 38 | 10.1039/d4cs00861h | A practical approach to quantitative analytical… (2025) | A practical approach to quantitative analytical… (2025) | PMID 39569575 (2025) | pubs.rsc.org |
| 39 | 10.3390/diagnostics12061491 | Machine Learning of Raman Spectroscopy Data for… (2022) | Machine Learning of Raman Spectroscopy Data for… (2022) | PMID 35741300 (2022) | www.mdpi.com |
| 40 | 10.1002/anie.201908154 | Towards Reliable and Quantitative… (2020) | Towards Reliable and Quantitative… (2020) | PMID 31588641 (2020) | onlinelibrary.wiley.com |
| 41 | 10.1016/j.addr.2015.03.009 | Raman spectroscopy for medical diagnostics - From… (2015) | Raman spectroscopy for medical diagnostics - From… (2015) | PMID 25809988 (2015) | linkinghub.elsevier.com |
| 42 | 10.1364/aop.9.000315 | Raman spectroscopy: techniques and applications… (2017) | Raman spectroscopy: techniques and applications… (2017) | — (not indexed) | opg.optica.org |
| 43 | 10.1039/d0nr06832b | Towards a point-of-care SERS sensor for… (2021) | Towards a point-of-care SERS sensor for… (2021) | PMID 33404579 (2021) | pubs.rsc.org |
| 44 | 10.1016/j.saa.2018.01.063 | Label-free SERS in biological and biomedical… (2018) | Label-free SERS in biological and biomedical… (2018) | PMID 29395932 (2018) | linkinghub.elsevier.com |
| 45 | 10.1007/s00216-015-8697-z | Label-free surface-enhanced Raman spectroscopy of… (2015) | Label-free surface-enhanced Raman spectroscopy of… (2015) | PMID 25935674 (2015) | link.springer.com |
| 46 | 10.1039/d0cs01019g | Towards development of a novel universal medical… (2020) | Towards development of a novel universal medical… (2020) | PMID 32996518 (2020) | pubs.rsc.org |
| 47 | 10.1136/bmj.h5527 | STARD 2015: an updated list of essential items… (2015) | STARD 2015: an updated list of essential items… (2015) | PMID 26511519 (2015) | www.bmj.com |
| 48 | 10.1136/bmj-2023-078378 | TRIPOD+AI statement: updated guidance for… (2024) | TRIPOD+AI statement: updated guidance for… (2024) | PMID 38626948 (2024) | www.bmj.com |
| 49 | 10.7326/0003-4819-155-8-201110180-00009 | QUADAS-2: A Revised Tool for the Quality… (2011) | QUADAS-2: A Revised Tool for the Quality… (2011) | PMID 22007046 (2011) | www.acpjournals.org |
| 50 | 10.7326/m18-1376 | PROBAST: A Tool to Assess the Risk of Bias and… (2019) | PROBAST: A Tool to Assess the Risk of Bias and… (2018) | PMID 30596875 (2019) | www.acpjournals.org |
| 51 | 10.1148/ryai.2020200029 | Checklist for Artificial Intelligence in Medical… (2020) | Checklist for Artificial Intelligence in Medical… (2020) | PMID 33937821 (2020) | pubs.rsna.org |
| 52 | 10.1148/ryai.240300 | Checklist for Artificial Intelligence in Medical… (2024) | Checklist for Artificial Intelligence in Medical… (2024) | PMID 38809149 (2024) | pubs.rsna.org |
| 53 | 10.1039/b708839f | Single-molecule and single-nanoparticle SERS… (2008) | Single-molecule and single-nanoparticle SERS… (2008) | PMID 18443676 (2008) | pubs.rsc.org |
| 54 | 10.1021/jp0687908 | Surface Enhanced Raman Scattering Enhancement… (2007) | Surface Enhanced Raman Scattering Enhancement… (2007) | — (not indexed) | pubs.acs.org |
| 55 | 10.1002/anie.202407597 | SERS Detection of Trace Carcinogenic Aromatic… (2024) | SERS Detection of Trace Carcinogenic Aromatic… (2024) | PMID 38818663 (2024) | onlinelibrary.wiley.com |
| 56 | 10.1126/science.1159499 | Measurement of the Distribution of Site… (2008) | Measurement of the Distribution of Site… (2008) | PMID 18583578 (2008) | www.science.org |
| 57 | 10.1021/nn800047e | Metallic Nanoparticle Arrays: A Common Substrate… (2008) | Metallic Nanoparticle Arrays: A Common Substrate… (2008) | PMID 19206602 (2008) | pubs.acs.org |
| 58 | 10.1039/c2cs35118h | Molecularly-mediated assemblies of plasmonic… (2012) | Molecularly-mediated assemblies of plasmonic… (2012) | PMID 22833008 (2012) | pubs.rsc.org |
| 59 | 10.1038/nphoton.2011.222 | Breaking the diffusion limit with… (2011) | Breaking the diffusion limit with… (2011) | PMID  (2011) | www.nature.com |
| 60 | 10.34133/research.0841 | Single-Atom Cu Anchored on a UiO-66… (2025) | Single-Atom Cu Anchored on a UiO-66… (2025) | PMID 40851893 (2025) | spj.science.org |
| 61 | 10.1016/j.matt.2026.102752 | Noble metal-containing MAX phase and its… (2026) | Noble metal-containing MAX phase and its… (2026) | — (not indexed) | linkinghub.elsevier.com |
| 62 | 10.1021/acs.analchem.6c03298 | An Internal-Standard-Integrated Digital SERS… (2026) | An Internal-Standard-Integrated Digital SERS… (2026) | PMID 42937349 (2026) | pubs.acs.org |
| 63 | 10.1016/j.bios.2023.115840 | Self-calibrating surface-enhanced Raman… (2024) | Self-calibrating surface-enhanced Raman… (2023) | PMID 37988777 (2024) | linkinghub.elsevier.com |
| 64 | 10.1002/smll.75674 | Robust Cross-Batch SERS Quantification of Nitric… (2026) | Robust Cross-Batch SERS Quantification of Nitric… (2026) | PMID 42708234 (2026) | onlinelibrary.wiley.com |
| 65 | 10.1021/acsnano.7b01536 | Simultaneous Detection of Dual Prostate Specific… (2017) | Simultaneous Detection of Dual Prostate Specific… (2017) | PMID 28441008 (2017) | pubs.acs.org |
| 66 | 10.1021/acsnano.0c00515 | Multiplex Surface-Enhanced Raman Scattering… (2020) | Multiplex Surface-Enhanced Raman Scattering… (2020) | PMID 32049493 (2020) | pubs.acs.org |
| 67 | 10.1002/smll.202304999 | One-Stop Plasmonic Nanocube-Excited SERS… (2024) | One-Stop Plasmonic Nanocube-Excited SERS… (2023) | PMID 37821412 (2024) | onlinelibrary.wiley.com |
| 68 | 10.1039/c7nr09162a | Screening and multiple detection of cancer… (2018) | Screening and multiple detection of cancer… (2018) | PMID 29718044 (2018) | pubs.rsc.org |
| 69 | 10.1038/s41467-023-37403-1 | Single test-based diagnosis of multiple cancer… (2023) | Single test-based diagnosis of multiple cancer… (2023) | PMID 36964142 (2023) | www.nature.com |
| 70 | 10.1158/0008-5472.can-10-3069 | Detection of Circulating Tumor Cells in Human… (2011) | Detection of Circulating Tumor Cells in Human… (2011) | PMID 21212408 (2011) | aacrjournals.org |
| 71 | 10.7150/thno.92621 | Cancer diagnosis using label-free SERS-based… (2024) | Cancer diagnosis using label-free SERS-based… (2024) | PMID 38505618 (2024) | www.thno.org |
| 72 | 10.1002/smll.201600393 | Identification of Individual Exosome-Like… (2016) | Identification of Individual Exosome-Like… (2016) | PMID 27171437 (2016) | onlinelibrary.wiley.com |
| 73 | 10.2147/ijn.s71811 | Surface-enhanced Raman spectroscopy of saliva… (2015) | Surface-enhanced Raman spectroscopy of saliva… (2015) | PMID 25609959 (2015) | www.dovepress.com |
| 74 | 10.1117/1.jbo.17.3.037003 | Spectral analysis of human saliva for detection… (2012) | Spectral analysis of human saliva for detection… (2012) | PMID 22502575 (2012) | www.spiedigitallibrary.org |
| 75 | 10.1016/j.bios.2010.03.033 | Nasopharyngeal cancer detection based on blood… (2010) | Nasopharyngeal cancer detection based on blood… (2010) | PMID 20427174 (2010) | linkinghub.elsevier.com |
| 76 | 10.1021/acs.nanolett.5c04034 | Integrated Chemical Array and SERS Profiling of… (2025) | Integrated Chemical Array and SERS Profiling of… (2025) | PMID 41084822 (2025) | pubs.acs.org |
| 77 | 10.1016/j.bios.2024.116523 | Diagnosis and classification of kidney transplant… (2024) | Diagnosis and classification of kidney transplant… (2024) | PMID 38924813 (2024) | linkinghub.elsevier.com |
| 78 | 10.1021/acsnano.5c10740 | Gemini SERS for Cross-Category Biomarker… (2025) | Gemini SERS for Cross-Category Biomarker… (2025) | PMID 41131881 (2025) | pubs.acs.org |
| 79 | 10.1016/j.bios.2024.116949 | An AI-assisted microfluidic paper-based… (2025) | An AI-assisted microfluidic paper-based… (2024) | PMID 39591924 (2025) | linkinghub.elsevier.com |
| 80 | 10.1021/acssensors.4c03621 | Deep Learning-driven Microfluidic-SERS to… (2025) | Deep Learning-driven Microfluidic-SERS to… (2025) | PMID 40167999 (2025) | pubs.acs.org |
| 81 | 10.1039/c6an00041j | Optimization of Raman-spectrum baseline… (2016) | Optimization of Raman-spectrum baseline… (2016) | PMID 26907832 (2016) | pubs.rsc.org |
| 82 | 10.1366/14-07798 | Goldindec: A Novel Algorithm for Raman Spectrum… (2015) | Goldindec: A Novel Algorithm for Raman Spectrum… (2015) | PMID 26037638 (2015) | journals.sagepub.com |
| 83 | 10.1366/13-07216 | A Two-Dimensionally Coincident Second Difference… (2014) | A Two-Dimensionally Coincident Second Difference… (2014) | PMID 24480274 (2014) | journals.sagepub.com |
| 84 | 10.1366/000370206779321454 | Raman Spectra of Biological Samples: A Study of… (2006) | Raman Spectra of Biological Samples: A Study of… (2006) | PMID 17217584 (2006) | journals.sagepub.com |
| 85 | 10.1038/s41596-021-00620-3 | Chemometric analysis in Raman spectroscopy from… (2021) | Chemometric analysis in Raman spectroscopy from… (2021) | PMID 34741152 (2021) | www.nature.com |
| 86 | 10.1039/c8an02212g | Deep learning-based component identification for… (2019) | Deep learning-based component identification for… (2019) | PMID 30672931 (2019) | pubs.rsc.org |
| 87 | 10.1038/s41467-019-12898-9 | Rapid identification of pathogenic bacteria using… (2019) | Rapid identification of pathogenic bacteria using… (2019) | PMID 31666527 (2019) | www.nature.com |
| 88 | 10.7150/thno.32655 | Rapid histology of laryngeal squamous cell… (2019) | Rapid histology of laryngeal squamous cell… (2019) | PMID 31131052 (2019) | www.thno.org |
| 89 | 10.1021/acs.analchem.6b04588 | Absolute Quantification of Uric Acid in Human… (2017) | Absolute Quantification of Uric Acid in Human… (2017) | PMID 28192933 (2017) | pubs.acs.org |
| 90 | 10.1021/acs.analchem.6b01378 | Sensing Glucose in Urine and Serum and Hydrogen… (2016) | Sensing Glucose in Urine and Serum and Hydrogen… (2016) | PMID 27356266 (2016) | pubs.acs.org |
| 91 | 10.1007/s00216-016-9540-x | The biochemical origins of the surface-enhanced… (2016) | The biochemical origins of the surface-enhanced… (2016) | PMID 27100230 (2016) | link.springer.com |

---

**Report path:** `D:\harness\sers_review_v2\notes\audit_references_independent.md`

**Reference snapshot audited:** MD SHA-256 `8ccb06885dc318c0acb4d493bed9547dbf418d8993e71fc75642f8f2bedfb81c`; DOCX SHA-256 `c63074f1120a0cc5853cc3f14b52a09482ed4d87c626ba2485ce1be9c59b61d6`.
