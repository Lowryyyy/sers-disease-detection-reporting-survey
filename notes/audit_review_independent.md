# Independent pre-submission review — Reviewer 2 perspective

**Manuscript:** *Surface-enhanced Raman scattering biosensors for disease detection: assay formats, validation gaps and a minimum reporting framework*

**Target journal / article type:** *Analytical Methods* (Royal Society of Chemistry), Critical Review

**Reviewer role:** Independent peer reviewer (read-only). I read the full manuscript (Markdown and DOCX), figure legends, all six tables, the Supplementary Material, the cover letter, the response to previous reviews, the delivery README, and the public-facing data/code package. I inspected the corpus, excluded-record log, coding files, full-text substudy data, codebook, analysis/table/figure scripts and the seven figures. I recomputed the key counts and cross-checks described below. I did not re-run the entire pipeline, did not verify the content of every cited paper, and could not reach GitHub from the review environment.

**Date of review:** 22 December 2026

**Recommendation:** **Reject in current form.** This is not a scope desk-reject: the project addresses a genuine gap, the overall design is strong, and a salvaged version could be competitive. But the version supplied is not submittable. The two headline claims that distinguish it from the previous JRS submission — a *SERS-only* corpus and a *human clinical* evidence cascade — are not true of the supplied data, and the central full-text table is empty in the submitted DOCX. If the editor were generous, this would be a major revision with re-analysis; as Reviewer 2, I would not recommend sending it to production in its current state.

**Confidence:** 4/5 (high on the data, statistics and manuscript-consistency findings; moderate on field-specific SERS conventions and on the completeness of the literature search).

---

## 0. Bottom line

**What is genuinely good.** This is an ambitious and unusually transparent piece of work. The authors have built a 2,381-record codebook-coded corpus, released the code and data, added independent double coding, and added a paired abstract-versus-full-text substudy. The flow arithmetic reconciles (6,590 = 2,381 + 69 + 5 + 3,675 + 460), the cascade is arithmetically nested (2,018 → 1,159 → 417 → 106 → 17), the 94 references are numbered in first-appearance order and all are cited, the figures are professional, and the twelve-item framework is practical and honestly described as an assembly of existing guidance rather than a de novo standard. The response-to-previous-reviews document shows that the authors took the earlier JRS criticisms seriously and rebuilt the study. The qualitative direction of the main finding — validation reporting is sparse, and labelled versus label-free studies report complementary performance items — is likely to survive correction.

**What blocks submission.** There are three levels of problem, in descending order of seriousness.

1. **The corpus is not what the paper says it is.** A verified lower bound of 37 records in the 2,381-record corpus are not SERS at all; they are clinical, behavioural or health-services studies in which “SERS” is an acronym for something else (self-esteem rating scale, side-effect rating scale, soft exoskeleton robots, sacral evoked responses, spherical equivalent refraction, sensitiser enhancement ratios, sleep endoscopy rating scale, simplified EEG risk score, super-enhancer-related score, etc.). This is not a few edge cases: 14 are coded as diagnostic primary studies, 6 as reviews, 16 carry the “human clinical specimen” flag, 2 of the 33 primary “external validation” studies are in this set, 6 of the 140 full-text sample are in this set (3 with full-text validation, 5 with full-text metrics), and 4 of the 120 double-coded records are in this set. The corpus also contains clear food/environment-only SERS records that the stated exclusion rule should have removed (wine sulfites, landfill leachate, PFOA, plant-origin authentication, coffee-ring TLC, solar-to-steam substrates), 72 preprints, and at least seven likely preprint–published duplicate pairs. The “SERS-only” claim in §3.1 and Figure 1 cannot stand.

2. **The central evidence table is broken and the reliability evidence is selectively placed.** Table 5 is corrupted in the Markdown (`<bound method IndexOpsMixin.item of item ...>`) and is *header-only* in the submitted DOCX. The cause is a one-token pandas bug in `code/08_make_tables.py` line 125 (`r.item` instead of `r["item"]`). Separately, the abstract, cover letter and Figure 1 report only the high *inter-coder* κ (0.89–1.00), while the rule-based labels that generate every result have only low-to-moderate agreement with the coders: format κ = 0.41–0.45, intent κ = 0.57–0.60, recognition element κ = 0.21–0.26 on the applicable subset (n = 52). Those numbers appear only in the Limitations and Supplementary Table S3, and the manuscript misdirects readers to “Section 4.6; Table 5” and promises a “coder-calibrated sensitivity estimate” that is not in the paper. The double coding also covers only five fields (two of the twelve reporting items); specimen, clinical-specimen status, disease system, integration and ten reporting items were never validated, and four of the 120 double-coded records are non-SERS.

3. **The headline interpretation outruns the data.** The survey measures what titles/abstracts *report* (and, for 139 open-access papers, what full texts *contain*). It does not measure analytical sensitivity, clinical adoption or the reasons for translation failure. Yet the abstract concludes “Verifiability, not sensitivity, is the rate-limiting step for translation”, §5.1 claims “The answer from the present corpus is not that the physics fails”, and the cover letter says the field’s “bottleneck is verifiability rather than sensitivity”. No data in the paper test those causal claims. The “17 studies” cascade is also not robust: it includes an ApoE-knockout mouse study and a prospective study protocol with no results, and one of the remaining studies is a treatment-response prediction study coded “other”.

**The bottom line:** the underlying project is worth saving, but it needs a re-screened corpus, a rebuilt Table 5, an honest reliability section, manual verification of the clinical/cascade claims, and a substantial rewrite of the abstract, discussion, conclusions and cover letter. My detailed, actionable list is in §9.

---

## 1. Journal fit and article type

### 1.1 Does it meet the *Analytical Methods* Critical Review brief?

RSC’s guidance for *Analytical Methods* says that critical reviews “are definitive, comprehensive reviews but must also provide a critical evaluation of the chosen topic area”, should be selective, cover the important work, and indicate future developments; the journal also says the articles should be “highly critical and selective in referencing published work”. *Analytical Methods* welcomes unsolicited critical reviews; there is no fixed word limit.

On the positive side, the manuscript is clearly within the journal’s subject scope: SERS biosensing, analytical validation, measurement standardisation and clinical analysis are all core *Analytical Methods* territory. The ~2,600-word SERS chain in §2 is a genuine analytical-chemistry section, and the A1–A6 domain is specifically about measurement. The review is selective in its citations (94 references for a 2,381-study corpus) and it does provide critical evaluation of reporting practice.

The fit is nevertheless **not self-evident**, and there is a real desk-reject risk of the “this is meta-research/bibliometrics, not analytical chemistry” kind. The paper’s centre of gravity is a survey of reporting behaviour plus a checklist; the clinical-validation content dominates the abstract, results and discussion; and “evidence synthesis” is listed as a keyword. *Analytical Methods*’ **scope statement** stresses “new analytical methods and technology demonstrating potential for societal impact” and methods that are “innovative, robust, accurate, and compared to other available methods”. A critical review does not have to report a new method, but the editor must be persuaded that the article is a critical review *of an analytical field*, not a bibliometric audit with a clinical checklist attached. The cover letter’s first substantive paragraph — “very few assays have reached clinical practice, and the reasons are usually discussed qualitatively” — pitches the paper towards clinical translation and meta-research, which is exactly the framing most likely to trigger a scope query at *Analytical Methods*.

**Recommendations to reduce desk-reject risk:**

- Reframe the cover letter and abstract around **analytical validation and measurement reporting** for SERS biosensors, with clinical translation as the motivation rather than the main claim. Lead with the A1–A6 findings (internal standard 4.4% overall / 8.4% labelled; full-text RSD 66.2%; full-text linear range 42.4%; wavelength/substrate 74.8%) and with the format-specific analytical/diagnostic reporting split. The A/C framework is the bridge to clinical readers; the analytical half should come first.
- In the manuscript, add one short, explicit paragraph in §1 or §5.3 explaining why this is a *critical review for analytical chemists*: it tells analytical authors and reviewers what a defensible SERS measurement must report, and it maps those requirements to GAP/ICH Q2(R2) as well as to clinical standards.
- Avoid “systematic review” language. The paper says “systematically surveyed” in the abstract and “systematic, reproducible account” in §1, while explicitly saying the substudy does not make it a “full-text systematic review” (§3.3). It has no protocol, no dual screening, no risk-of-bias assessment and no PRISMA checklist. Either (a) present it as a **structured scoping survey** and drop “systematic”, or (b) add the missing PRISMA-style elements. The middle position invites reviewers to judge it against a systematic-review standard it does not meet.
- Consider adding “critical review” or “critical survey” to the title (e.g., “*…: a critical review of assay formats, validation gaps and a minimum reporting framework*”) to signal article type and to pre-empt the “this is not a review” objection. The current title is descriptive and accurate on its own terms but does not signal the critical-review genre.

### 1.2 Balance of analytical versus clinical content

The balance is defensible but should be shifted slightly towards analytical chemistry:

- **Analytical:** §2 is strong (enhancement-factor approximations, substrate families, internal standards, batch RSD, preprocessing leakage). The A1–A6 items are concrete and SERS-specific. The full-text “additional items” (wavelength, substrate, power, integration time, linear range, data availability, ethics) are currently buried at the end of §4.5, yet they are among the most useful findings for *Analytical Methods* readers. Table 6 and Figure 7 are valuable.
- **Clinical:** C1–C6 are largely standard diagnostic-accuracy/prediction-model reporting items mapped onto STARD/TRIPOD+AI/QUADAS-2/PROBAST/CLAIM. This is sensible, but the paper offers little new clinical insight beyond the mapping. The clinical content should be framed as the *clinical-evidence layer that analytical chemists are currently not reporting*, not as a clinical guideline.
- **Verdict:** acceptable balance if the analytical findings and A1–A6 are foregrounded. As written, the abstract and cover letter make the paper look more clinical/meta-research than it is. A rebalanced abstract (see §9) would substantially improve fit.

### 1.3 Length, figures and tables

There is no hard word limit, and ~8,350 words is within the range of a substantial critical review. However, **7 figures and 6 tables is heavy**, and Figures 4–7 are largely graphical duplicates of Tables 3–6:

- Figure 4 = Table 3 (heatmap/table).
- Figure 5 = Table 4 (cascade; the figure is mostly whitespace for the 17-study bar).
- Figure 6 = Table 5 (dumbbell; useful visual, but duplicates the table).
- Figure 7 = Table 6 (framework; useful as a graphical abstract/TOC entry, but duplicates the table).

A reviewer is likely to ask for a leaner main text: keep Figure 1 (flow), Figure 2 (corpus profile), Figure 3 (formats/elements), Figure 6 (abstract vs full text), Figure 7 (framework) and either Figure 4 or Figure 5, and move Table 1/Table 2 or Table 4/Table 5 to Supplementary Information. RSC requires a table-of-contents entry/graphical abstract at revision (max ~8 × 4 cm); Figure 7 could be adapted for that purpose, which would give it a clear role beyond duplicating Table 6. The paper currently has no graphical abstract, which is fine at initial submission (RSC asks for it at revision) but should be planned.

**Verdict on fit:** **Acceptably within scope, but not a slam dunk.** The topic is right; the framing and the figure/table load are the risks. A rebalanced abstract/cover letter and a leaner display set would make the fit much stronger.

---

## 2. Novelty and contribution

### 2.1 What is genuinely new

I found the following to be real contributions:

1. **A SERS-only, 2023–2026, format-stratified reporting survey at this scale** (2,381 records; 2,018 primary), with a deterministic codebook and released data/code. I am not aware of a prior survey of this size and specificity that reports abstract-level validation, internal-standard, RSD and format data in this way. The corpus itself, once cleaned, will be a useful community resource.
2. **A paired abstract-versus-full-text substudy** (140 sampled, 139 retrieved) with exact McNemar tests. The substantive result — abstracts omit much, but even full texts under-report validation and analytical parameters — is important and worth publishing. The finding that only 28.8% of full texts describe any validation design and 7.9% an internal standard is a stronger and more novel message than the abstract currently conveys.
3. **A SERS-specific, format-aware twelve-item checklist** that separates analytical from clinical validation and maps to GAP/ICH Q2(R2)/Eurachem/STARD 2015/TRIPOD+AI/QUADAS-2/PROBAST/CLAIM. The assembly is useful, and the manuscript correctly says it is not a de novo invention.
4. **The internal-standard/order-sensitivity analysis** (aptamer-first vs antibody-first) is a nice piece of methodological hygiene; the 11-study shift is small but the demonstration of keyword-rule order dependence is a real caution.
5. **The repository and double-coding files** are unusually complete for a review; with a clean corpus and a human-verified coding subset, this could be a model for critical reviews in the field.

### 2.2 What is not new, and where the novelty claim is too strong or too narrow

- **The framework is a synthesis, not a new standard.** A1–A5 overlap substantially with GAP (Bell et al., 2020), and C1–C6 overlap with STARD 2015/TRIPOD+AI/QUADAS-2/PROBAST. The authors honestly say this, but the title and abstract call it a “minimum reporting framework”, which implies a consensus-derived, validated minimum. No Delphi, no consensus panel, no pilot application, no item-level mapping to specific STARD/TRIPOD item numbers, and no demonstration that the 12 items are sufficient or minimal are provided. The response-to-previous-reviews says the framework was “derived from the survey gaps”, but the manuscript does not show that derivation. This is a major gap in the contribution claim: a reader cannot see why these 12 items, why not 10 or 14, and what the framework adds beyond listing GAP + STARD/TRIPOD.
- **Recent 2026 reviews already frame validation/reporting as the next frontier.** For example, Park et al., *Biosensors* 2026, 16, 346 (doi:10.3390/bios16060346) review AI/ML-assisted SERS biosensing from an integrated-system perspective, discuss reproducibility at spot/substrate/batch/instrument levels, and point to STARD-AI and reporting/validation-ready workflows. A 2026 *Chemical Reviews* review of SERS for viral diagnostics also calls for standardised reporting and validation frameworks. These are not identical to the present survey, but they show that “validation-ready reporting” is a crowded space. The manuscript should cite and differentiate the closest recent reviews, and should consider **STARD-AI** alongside STARD 2015/TRIPOD+AI/CLAIM.
- **The novelty claim is narrow and needs a documented search.** §5.3 says: “We do not claim that no prior review has discussed reporting quality; we claim that no prior analysis in this area has combined a transparent, re-runnable coding scheme with independent double coding and a full-text verification sample.” That is a defensible *methodological* claim, but it is narrow; it also relies on “independent” double coding by two instances of the same LLM family, which is not independence in the usual sense. Add “to our knowledge”, describe the search performed for prior reporting/standardisation reviews, and avoid making the combination of methods the main novelty: the empirical findings and the framework should carry the contribution.
- **The framework needs empirical derivation and item-level mapping.** Suggested fix: add a short subsection or table that (i) lists each of the 12 items, (ii) shows the observed reporting rate/gap it addresses (e.g., internal standard 4.4%; CI 0.8%; blinding 1.3%; full-text validation 28.8%; full-text linear range 42.4%), (iii) maps each item to specific GAP/STARD/TRIPOD+AI/CLAIM item numbers, and (iv) states what is new in this framework relative to those documents. Then explicitly state that the framework is a **proposed** checklist, not a consensus minimum, and that a Delphi/consensus and pilot-testing process is future work. That would turn an apparent repackaging into a transparent, testable contribution.

### 2.3 Contribution statement and overclaiming

The contribution is stated with mixed precision:

- **Too strong:** “Verifiability, not sensitivity, is the rate-limiting step for translation” (abstract); “The analysis yields three findings … the field’s bottleneck is verifiability rather than sensitivity” (cover letter); “The survey provides a quantitative answer to a question … why … do so few SERS biosensors become clinical assays?” and “The answer from the present corpus is not that the physics fails” (§5.1); “That shift … is the condition for clinical translation” (§6); “very few assays have entered clinical practice” (abstract, unmeasured). These are causal/translation claims about which the survey provides no evidence. It measures reporting, not analytical performance, clinical adoption, cost, regulation or reimbursement.
- **Too narrow / underspecified:** “We report a literature survey” and “every record was coded” without saying that the method validates only five fields, that 37+ records are not SERS, and that the 120 double-coded sample includes reviews and non-SERS records. The abstract’s “Coding was checked by independent double coding … (inter-coder κ = 0.89–1.00)” is technically true of the inter-coder comparison but implies the rule-based coding was validated; it was not for the fields that carry the main results.
- **Precise version I would support:** “We provide a reproducible, format-stratified audit of what 2023–2026 SERS disease-detection records report, and we propose a twelve-item, SERS-specific, format-aware reporting checklist assembled from GAP/ICH Q2(R2)/Eurachem and STARD 2015/TRIPOD+AI/QUADAS-2/PROBAST/CLAIM. The checklist is a proposal, not a consensus standard, and requires consensus and pilot validation. The survey cannot adjudicate whether analytical, economic or reporting barriers are rate-limiting; it shows that the published record is insufficiently verifiable to judge readiness.”

### 2.4 Are the limitations of the method fully and honestly handled?

**Handled well:** §5.5 is unusually candid about abstract-level coding, the lower-bound nature of the estimates, the LLM coders, the open-access full-text subset, the single database, the 2023–2026 SERS-only window, the absence of risk-of-bias/meta-analysis and the lack of publication-bias analysis. The manuscript also says the coders were not human and do not substitute for human double coding. This honesty is a credit to the authors.

**Not handled, or handled in the wrong place:**

- **Corpus contamination:** no mention of non-SERS acronym collisions, food/environment leakage, preprints or preprint–published duplicates; the §5.5 “single database, English-language records, SERS” limitation is not enough when the corpus is not actually SERS-only.
- **Screening validation:** no mention that screening was rule-based with no manual verification; no estimate of false-positive/false-negative rates; no dual screening; no protocol. The flow arithmetic is used as evidence of rigour, but arithmetic consistency does not establish eligibility accuracy.
- **Only part of the codebook was validated:** 5 fields, 2 of 12 reporting items; specimen, clinical-specimen flag, disease system, integration and the remaining 10 reporting items were not double-coded. The limitations do not say this.
- **“Human clinical specimen” is not validated and not human-specific:** the code sets the flag from specimen-class keywords (tissue, blood, exosome/EV, saliva, urine, other biofluid); 110/1,159 flagged primary studies mention animal terms, and one of the 17 cascade studies is a mouse model. This is not in the limitations.
- **The 17-study cascade is not manually verified:** a protocol paper and a mouse study are included; one study is coded “other” (treatment-response prediction). Not mentioned.
- **The framework’s provenance and lack of validation** are not in §5.5, despite the response letter saying they would be.
- **Full-text detectors are keyword-based and unvalidated**; the limitations say “keyword-based” but not that this could produce false positives/negatives or that 6 of 140 full-text papers are non-SERS.
- **Coder-calibrated estimate is promised but absent**; §5.5 says “we report a coder-calibrated sensitivity estimate alongside the rule-based figures”, but I could not find it in the manuscript or SI (see §3.2).
- **Venue classification** is a keyword heuristic; this is not described as a limitation and is not mentioned in §4.6.
- **Review identification** (κ = 0.57–0.60) is used to split primary studies from reviews, so misclassifying 5/120 in the sample (including 5 reviews missed by rules) can affect the 2,018/363 denominators; not discussed.
- **Temporal trends** are based on first-publication year over a partial 2026 (1 Jan–30 Nov) and may be affected by indexing lag and by non-SERS/preprint/review misclassification; the paper mentions “partial year” but not indexing lag or misclassification. The 690 annualised figure is a rough extrapolation; label it as such.
- **Publication bias** is acknowledged; good.
- **No human adjudication of the LLM-coded sample**; acknowledged as a limitation, but the abstract and cover letter still use the high κ without qualification.

---

## 3. Methods rigour

### 3.1 Search, eligibility and corpus construction

**What is sound:** Europe PMC is a reasonable single source for a biomedical/analytical SERS survey; it includes PubMed/PMC and preprints. The query window (1 Jan 2023–30 Nov 2026, searched 20 Dec 2026) and the flow logic are clearly stated. The flow reconciles arithmetically, and the de-duplication order (DOI → PMID → normalised title) is sensible. The 515/2,018 OA-PMC count and 140/139 full-text sample are correct.

**Problems that would not survive review:**

#### (a) Non-SERS records are in the corpus — verified lower bound of 37

The code uses `SERS_PAT = re.compile(r"\bSERS\b|surface[ -]enhanced Raman|surface enhanced Raman", re.I)` (`code/02_screen_annotate.py` line 27) and the Europe PMC query is `TITLE_ABS:"SERS"` (plus the long forms). Europe PMC and the regex are case-insensitive, so “SERs” (soft exoskeleton robots, sacral evoked responses, spherical equivalent refraction) and “SERS” as a non-Raman acronym pass. The “no SERS term” exclusion (n = 5) cannot catch them because “SERS” is literally present.

I identified **37 records** in `data/corpus.csv` whose title/abstract contain no “Raman” or “surface-enhanced/surface enhanced” and where “SERS/SERs” is explicitly defined as a non-Raman term. Examples, with exact phrases:

- **42878999** — “the self-esteem rating scale (SERS)” (ophthalmic; other).
- **42048524** — “soft exoskeleton robots (SERs)” (neuro/psychiatric; other).
- **36821100** — “Sleep Endoscopy Rating Scale (SERS)” (oncology; other).
- **42712379** — “Simplified EEG Risk Score” (SERS) (cardiovascular; diagnostic).
- **38669110**, **41659176**, **42465656**, **42392966** — “Udvalg for Kliniske Undersøgelser Side Effect Rating Scale [UKU-SERS]”.
- **36633233**, **38770535**, **38984332**, **40260315**, **41069952**, **41356690**, **41641205**, **43129397** — side-effect/rating-scale uses of SERS.
- **41033107**, **38745939**, **41458112** — acupuncture/depression reviews using “SERS” for a side-effect rating scale; **38623635** — “school-entry requirements (SERs)” (HPV vaccination review).
- **37589643**, **42788388** — “sacral evoked responses (SERs)”.
- **37227584**, **37081974**, **37753877**, **41402395** — “sensitizer/sensitization enhancement ratios (SERs)”.
- **37759773**, **41439094**, **42274193** — “spherical equivalent refractive errors/refractions (SERs)”.
- **37091789**, **41360825** — “super-enhancer-related score (SERS)”.
- **37844491** — “subsurface exothermic reactions (SERs)” (landfill).
- **36922022** — “slow early responders (SERs)” (Hodgkin lymphoma).
- **PPR885813** — “IoT based smart emergency response system (SERS)”.
- **40716782** — “Simulation Escape Rooms (SERs)”.
- **40968816** — “symbol error rates (SERs)” (6G health monitoring).
- **41018078** — “serrated polyps (SERs)”.

Impact of the 37:

| Category | Count / share | Consequence |
|---|---:|---|
| Corpus | 37 / 2,381 (1.6%) | “SERS-only” claim is false |
| Primary / diagnostic primary | 14 / 1,589 diagnostic (0.9%) | Inflates diagnostic counts; 18/144 (12.5%) of neuro/psychiatric, 3/28 (10.7%) of ophthalmic, 2/78 cardiovascular |
| Reviews | 6 / 363 (1.7%) | Inflates review count/trend (mostly 2025–2026) |
| “Human clinical specimen” | 16 / 1,159 (1.4%) | Inflates the cascade gate |
| Any validation design | 5 (4 primary + 1 review) | Inflates validation rate |
| Primary external validation | 2 / 33 (6.1%) | “1.6% external validation” is contaminated |
| Full-text sample | 6 / 140 (4.3%) | 5 have `ft_metric=True`; 3 have `ft_validation_any=True`; Table 5/Figure 6 contaminated |
| Double-coding sample | 4 / 120 (3.3%) | κ values include non-SERS records |

At least one likely duplicate pair is also in the corpus: **PPR1017348** (2025 preprint, doi:10.1101/2025.05.08.652998) and **41652320** (*BMC Microbiology* 2026, doi:10.1186/s12866-026-04769-3) are the same study, with identical normalised titles; both are coded diagnostic primary. I also found **seven** fuzzy preprint–published pairs (similarity ≥ 0.88), e.g. PPR749244/38963977, PPR625600/37298658, PPR658265/38236334, PPR1117819/42743453, PPR1002811/41201459, PPR1286259/42766169. The unit of analysis is a record, not a study, so these inflate the corpus.

**How to fix:** add a SERS-context requirement to screening (require “Raman” or a Raman-context term for any record that only says “SERS”); exclude known non-Raman acronyms; manually review all **241** records that contain “SERS” but no “Raman”/“surface-enhanced”; report the manual review process and false-positive rate. Add a false-positive audit for the 460 food/water/environment exclusions and for the retained records with no clinical specimen and food/environment terms (see (b)). Link preprint and published versions (or exclude preprints and report that decision). Recompute every count, table, figure and κ.

#### (b) Food/water/environment studies leak through the exclusion rule

§3.1 says records were excluded if “the study concerned only food, water or environmental matrices and no clinical specimen (n = 460)”. The rule in `codebook.py` only matches a limited list (`food`, `milk`, `juice`, `fruit`, `vegetable`, `meat`, `poultry`, `egg`, `seafood`, `fish`, `water sample`, `drinking water`, `river`, `environmental`, `soil`, `pesticide`, `residue`, `wastewater`, `air sample`). It misses wine, leachate, beverage, PFOA, plant authentication, coffee/tea, etc. Examples in the corpus: **37988876** (sulfites in wine; coded “Infectious”), **37084515** (PFOA), **37844491** (landfill leachate; also non-SERS), **36803175** (*Morus alba* geographic origin), **37513365** (coffee-ring TLC), **36985897** (solar-to-steam + SERS). An 81-record check found primary studies with no clinical-specimen flag and food/water/environment terms; not all are ineligible, but several clearly are. This contradicts the stated human-disease scope and the “SERS-only, human disease detection” framing.

**How to fix:** broaden the exclusion lexicon (wine, leachate, beverage, PFOA/PFAS, plant/agriculture, etc.), audit the 81 retained records, and add a manual screen for any record with no clinical specimen and no human disease context. Report the retained food/environment count or exclude them.

#### (c) Preprints and duplicate versions

The corpus contains **72 preprint records** (`PPR...`; 70 primary, 2 reviews), including 2 of the 33 primary external-validation records and 18 records reporting a metric (16 primary, 2 reviews). The paper says “published between …” and “published metadata and abstracts” (§3.4); preprints are not peer-reviewed publications, and their inclusion is not disclosed. At least seven likely preprint–published duplicate pairs remain. This is a unit-of-analysis problem and a reporting-quality problem (preprints may differ from published versions).

**How to fix:** state a preprint policy; either exclude preprints (and re-run), or report them separately and link versions. At minimum, de-duplicate by DOI/title/author and report the number of unique studies vs records. The current claim “2,381 studies” should be “2,381 records” unless duplicates are resolved.

#### (d) Screening was not validated and was not dual

Screening is a single automated pass. The flow is arithmetically consistent, but there is no estimate of screening sensitivity/specificity for the 3,675 “no disease system” exclusions, the 460 food/water/environment exclusions or the 2,381 inclusions. The non-SERS/food examples above show that the false-positive rate is non-trivial. A structured survey can use rule-based screening, but it should (i) validate the rules on a random sample of included and excluded records, (ii) report agreement/recall, and (iii) say that screening was single automated, not dual. The previous review response promised transparency if screening was not dual; the current manuscript does not state this.

**How to fix:** draw a random sample of excluded records (e.g., 100–200) and included records; manually adjudicate; report the false-negative/false-positive rates; add a second screener for a 20% sample; state the protocol. If the authors cannot do human screening, state the limitation prominently and design the corpus rules to be conservative.

#### (e) Date/year handling

The query uses `firstPublicationDate` (2023-01-01 to 2026-11-30), which is appropriate; the corpus contains 52 records with issue year 2027 and 4 with issue year 2022 but first publication in the window. The main text uses “first-publication date” in places and “published” in others; clarify that the unit is **first publication date**, not issue year. The 2026 partial year (633 studies to 30 Nov) and the annualised 690 are rough; indexing lag is not discussed. The “2023–2026” window is short for a “definitive, comprehensive” review; state clearly that this is a survey of the recent window, not a comprehensive review since 1997.

### 3.2 Coding and reliability

#### (a) What was validated, and what was not

The rule codebook covers six dimensions and twelve reporting items. The double coding covers only **five fields**: `recognition_format`, `recognition_element`, `intent`, `validation_any`, `lod_reported`. That means:

- **Validated:** format, element (partly), intent, any validation, LOD.
- **Not validated:** specimen class, the “human clinical specimen” flag, disease system, integration format, internal validation, reference standard, discrimination metric, internal standard, RSD, blinding, CI, preprocessing, sample size.
- **Items not validated:** 10 of the 12 reporting items, plus the clinical-specimen gate of the cascade, which is the single most consequential variable after format.

The abstract says “Coding was checked by independent double coding of 120 studies … (inter-coder κ = 0.89–1.00)” without saying that only five fields were covered. The Methods should state the scope explicitly; the limitations should say that the remaining dimensions are rule-assigned and unvalidated. Better still, have the authors (or a human coder) validate a random subset of specimen, clinical flag, disease system and the main reporting items.

#### (b) The double-coding sample is not what the abstract implies

The 120-record sample includes **19 reviews** (rule), 24 reviews (coders), and **4 non-SERS records** (36633233, 37759773, 38770535, 41439094); only 101 records are primary. It is drawn from all 2,381 records, not from the 2,018 primary studies. The paper says “120 studies” without stating this. If the validation is meant to support the primary-study reporting analysis, draw from primary studies (or report stratified results); if it is meant to validate the whole codebook, say so. The sample also includes the 4 non-SERS records, which should be removed or recoded before computing κ.

#### (c) Rule–coder agreement is low for the fields that carry the main results

From `data/coding_agreement.json` (and SI Table S3):

| Field | n | inter-coder κ (A vs B) | rule–coder κ (A / B) | agreement rule–A / B |
|---|---:|---:|---:|---:|
| Recognition format | 120 | 0.886 | 0.452 / 0.410 | 60.8% / 58.3% |
| Recognition element | 120 | 0.898 | 0.468 / 0.449 | 69.2% / 67.5% |
| Intent | 120 | 0.944 | 0.597 / 0.573 | 77.5% / 75.8% |
| Any validation design | 120 | 0.919 | 0.787 / 0.697 | 97.5% / 96.7% |
| LOD reported | 120 | 1.000 | 0.945 / 0.945 | 97.5% / 97.5% |
| Recognition element (applicable subset) | 52 | 0.858 | 0.255 / 0.207 | 40.4% / 38.5% |

The abstract, cover letter and Figure 1 report only the high inter-coder values and the range 0.89–1.00. The rule-based labels — which generate every number in Tables 1–5 and the text — agree with the coders only moderately for format and intent, and poorly for element. This is the central reliability problem. It is not enough to put these numbers in Limitations and Supplementary Table S3; they need to be in the Results and the abstract, and the affected results need sensitivity analyses or explicit downgrading.

**Where the low reliability bites:**

- **Format:** the rule labels 52.6% of primary studies as “not stated”; the coders assign only 22–23% to “undetermined” and 42–44% to label-free. The rule-based label-free group (15.9%) is therefore a selected subset of explicitly label-free studies; the true label-free share is much larger. The main text says “for more than half of primary SERS studies, a reader of the abstract cannot tell whether the assay is label-free or reporter-based” (§4.2). The authors’ own coders could infer format for ~78% of abstracts, so the claim is overstated. The 52.6% is a finding about **explicit wording**, not about readers’ ability to tell.
- **Format-specific reporting:** the contrast (labelled LOD 54.8% vs metric 21.4%; label-free metric 43.6% vs LOD 18.4%) is based on the rule labels. In the 120-record sample, using the coders’ format labels preserves the direction (coder A: label-free metric 41.5% vs labelled 26.3%; labelled LOD 60.5% vs label-free 24.5%; coder B: 42.0% vs 26.8% and 61.0% vs 28.0%). That is reassuring and should be reported, but the absolute rates and the “not stated” group change. A coder-calibrated sensitivity analysis is needed.
- **Element:** the rule counts 469/718 (65.3%) “none stated” and ranks antibody > aptamer > peptide > DNA > MIP. On the 52-record applicable subset, rule labels give “none/n/a” for 38/52 (73%) versus 23/52 (44%) for each coder; coder A found 11 antibodies, 8 DNA probes and 6 aptamers, versus rule 5, 0 and 6. The rule-based element counts are not just lower bounds; the “none stated” proportion is likely a substantial overestimate, and the ranking is not robust. The manuscript says coders “found elements that the keyword codebook had missed—mainly DNA probes and antibodies—so the element counts in Table 2 should be read as lower bounds.” That is directionally right but understates the discrepancy; report the coder-coded element distribution for the 52-record subset and avoid presenting the rule-only ranking as a substantive finding.
- **Intent:** rule–coder κ = 0.57–0.60; 14/74 rule-diagnostic records were coded “other” by coder A, and 8/24 rule-other were coded “diagnostic”. The 17-study cascade includes one study coded “other” by the rule (42702469, a breast-cancer treatment-response prediction study). The “diagnostic intent” distinction is used for the corpus composition and Figure 2a but not for the main denominators; see §3.4.
- **“Any validation design” is a broad composite:** `VALID_ANY_PAT` counts any occurrence of “blinded”, “blinding”, “multicentre”, “independent sample/group/hospital” or “prospective study” as a validation design, without requiring an explicit validation procedure. Of the 96 primary records coded `validation_any`, 8 have neither internal nor external validation (including the two non-SERS records 42878999, the ocular-prosthesis “Prospective Study”, and 42048524, the exoskeleton RCT); the protocol 41918185 counts as external. Report the components separately (internal split, external/independent, prospective/multicentre, blinding only) and consider a stricter “explicit validation design” rate; otherwise 4.8% is a loose upper bound and the term “validation design” overstates what was measured.

#### (d) The coder-calibrated sensitivity estimate is missing, and cross-references are wrong

- §5.5: “The direction of the format disagreement is interpretable—keyword rules under-detect label-free assays, because label-free design is often implicit—and **we report a coder-calibrated sensitivity estimate alongside the rule-based figures**.” I could not find any such estimate in the manuscript, tables, figures or SI. The SI says (line 11): “This calibration is used for the coder-calibrated sensitivity estimate in Section 4.2.” §4.2 contains only the coder distribution and the “about half” sentence; there is no calibrated estimate of reporting rates.
- §4.2 cites “(Section 4.6; Table 5)” for the double-coding analysis. §4.6 is “Venue patterns and temporal trends”; Table 5 is the full-text comparison. The double-coding data are in Supplementary Tables S3–S4 and should be cited there, with key numbers in §4.2.
- Figure 1 legend says “coding robustness was examined through element-precedence order and rule–coder agreement (Section 4.6)” — wrong section, and the figure’s “rule–coder agreement reported / calibrated and audited” is not true of the main text.
- §5.5 says “intent was the field on which rule-based and coder labels differed most after format.” On the applicable subset, element is lower (0.21–0.26) than intent (0.57–0.60); on the full 120, element is 0.45–0.47 versus intent 0.57–0.60. The statement is inaccurate as written. Say “among the fields assessed on all 120 records, intent had the lowest agreement after format” or simply list the κ values.

**How to fix:**

1. Put the rule–coder κ table in the Results (and a condensed version in the abstract), clearly labelled as rule–coder, not inter-coder.
2. Add the coder-calibrated sensitivity analysis: recode the rule-undetermined format group using coder consensus (or model-based bounds), recompute the format distribution and format-specific reporting on the 120-record sample; report both the rule-based and coder-calibrated results. My sample check suggests the direction is robust; say so, and give the numbers.
3. Report the coder-coded element distribution on the 52-record subset; label rule-only element counts as exploratory; avoid the “nearly two-thirds” claim or state it as a rule-based upper bound on absence.
4. Correct all cross-references; mention that the coders were LLM agents in the abstract; state that only five fields / two of twelve reporting items were double-coded; state that specimen, clinical flag, disease and integration were not validated.
5. Consider a human-coded subgroup (e.g., 30–50 records coded by both authors or a colleague) and report human–LLM agreement. This would address the circularity of using the same LLM family both to help build the codebook and as the “independent” coders. If a human subgroup is impossible, state plainly that the LLM validation is exploratory and not a substitute for human double coding (the paper says this in §5.5; it should also be in the abstract).

#### (e) Model/prompt reproducibility

“DeepSeek” is not a model version. For reproducibility, specify the exact model/version, date(s), temperature/decoding settings, system/user prompts, whether the coders received the full codebook or the five-field instruction sheet, how blinding was implemented (separate sessions? shuffled order; the files show coder B’s records are in a different order), and where the raw outputs/logs are deposited. The coder instruction file (`data/double_coding_instructions.md`) is a five-field simplified codebook, not the full six-dimension codebook; the Methods should say so. The AI-use statement’s “to execute the rule-based coding and analysis scripts” is also vague — an LLM does not execute scripts; clarify whether it wrote, ran or assisted with the code, and what the authors verified.

### 3.3 Full-text substudy

**What is sound:** 515/2,018 primary studies had an OA full text in PMC; 140 were sampled with a documented seed; 139 were retrieved (99.3%); the same 11 reporting-item detectors were applied to abstract and full text; exact McNemar tests were used. The direction of the result — every item more common in full text, and full texts still under-report validation/internal standard/CI/blinding — is credible and important. The additional full-text items (wavelength, substrate, power, integration time, linear range, data availability, ethics) are useful.

**Problems:**

- **Six of the 140 sampled full-text papers are non-SERS** (41360825, 42465656, 42274193, 40968816, 42048524, 40260315). Five have `ft_metric=True` and three have `ft_validation_any=True`; they therefore inflate the full-text rates in Table 5/Figure 6. Removing them alone would move “any validation design” from 28.8% to ~27.8% and “discrimination metric” from 64.7% to ~63.9% (before correcting the abstract-level counts); the exact recomputation must be done after re-screening.
- **The detectors are not validated.** The abstract-level keyword detectors under-detect label-free format; the full-text detectors are also keyword-based. No manual validation of them is reported. The claim “Only 24.5% contained an ethics-approval statement” (§4.5) is a keyword-detection result, not a manual audit; phrase as “a detectable ethics statement was found in 24.5%” and validate on a sample.
- **Abstract-only discordances.** Because the full text contains the abstract, any item detected in the abstract should also be detectable in the full text. Table 5 nevertheless reports abstract-only counts of 4 (metric), 1 (LOD) and 1 (preprocessing). This indicates detector noise or text-extraction differences. Explain this and report it as measurement error; it is relevant to interpreting the McNemar tests.
- **McNemar tests are over-emphasised.** Full text is a superset of the abstract; “full text mentions more” is close to tautological, and the very small p-values are not the main result. Report paired differences with 95% CIs; de-emphasise “all exact McNemar p ≤ 0.002”; explain that the tests compare paired proportions and do not estimate the true prevalence of the item in the study. There are 11 tests; with Bonferroni (0.05/11 ≈ 0.0045), the reported p ≤ 0.002 still pass, so multiple-comparison correction is not a problem, but the framing is.
- **Open-access bias** is acknowledged, but the OA subset may be concentrated in journals with different reporting conventions (e.g., MDPI/Frontiers/ACS AuthorChoice). Report the venue/format distribution of the 139 and compare with the full primary corpus; if possible, weight or at least discuss.
- **“The same eleven reporting-item detectors”** vs 12 items in Table 3: internal validation is not in the full-text comparison. State which 11 items were compared and why internal validation was omitted.
- **Table 5 is broken** (see §3.4/§7); this is a production-level failure, not just a methods issue.

### 3.4 Denominators, definitions and analysis populations

This is one of the most important methodological issues after corpus contamination. The paper uses multiple analysis populations without a single “analysis populations” table:

1. **All records:** 2,381 (Table 1; Figure 2b/c; review share; disease distribution).
2. **Primary studies:** 2,018 (Table 2; Table 3; cascade; full-text sample frame).
3. **Diagnostic-intent primary:** 1,589 (Figure 2a; mentioned in §1/§3.1/§4.1; not used for the main reporting rates).
4. **Labelled / label-free / mixed / not stated:** 593 / 321 / 43 / 1,061 (Table 3; format-specific comparisons).
5. **Labelled/mixed/integrated:** 718 (Table 2 elements).
6. **OA primary:** 515 (full-text sample frame).
7. **Full-text retrieved:** 139 (Table 5; Figure 6).
8. **Double-coded:** 120 (κ; includes 19 reviews and 4 non-SERS records).
9. **Cascade:** 2,018 → 1,159 → 417 → 106 → 17; external 33 separately.

The abstract says “among 2,018 primary studies, 27.9% … 4.8% … 1.6% … only 17 studies (0.8%)”. But §2.4 says “We therefore distinguish diagnostic-intent primary studies from other primary studies and from reviews **throughout**”. That is not what the main analyses do: the 429 “other” primary studies (therapy, drug delivery, substrate development, etc.) are included in every denominator. On the 1,589 diagnostic-intent primary studies, the rates are higher: metric 31.7%, LOD 38.1%, any validation 5.6%, external 1.9%, and the cascade ends at 16 studies (1.0%). A reader who wants the diagnostic-reporting rate is given the all-primary rate. This is a **denominator choice that must be justified or (better) both reported**. It is not necessarily wrong to use all primary studies — the survey is about the whole SERS disease-related literature — but the paper cannot claim to “distinguish diagnostic-intent throughout” while using all primary studies for every headline rate. Add a table of analysis populations and a diagnostic-only sensitivity column to Table 3/Table 4/Figure 4/Figure 5, or use diagnostic-intent as the primary denominator and all-primary as sensitivity. At present, “17 (0.8%)” uses all primary; on diagnostic-intent it is 16 (1.0%), and after curation it may be 14–15. That is a material difference.

**The 17-study cascade is not robust.** I inspected all 17 records in the cascade:

- **37476064** — “Label-free atherosclerosis diagnosis through a blood drop of apolipoprotein E knockout **mouse model** …”. This is an animal study, not a human clinical specimen; it is in the cascade because “blood” triggers the clinical flag.
- **41918185** — “Artificial Intelligence-Based Exosome Analysis … **Protocol** of a Prospective, Multicenter Cohort Study.” The abstract says enrollment is ongoing and results are expected in 2026; it reports planned outcome measures, not results. It is in the cascade because the rule matches “sensitivity, specificity …” in the planned outcome list.
- **42702469** — “Multimodal serum vibrational spectroscopy … prediction of pathological complete response in breast cancer.” Intention is coded “other” (treatment-response prediction), not diagnostic/detection; it is in the cascade because the cascade uses all primary studies.
- The remaining 14 are completed human clinical studies. Thus **at most 15 of the 17 are completed human studies**, and **at most 14 are completed human diagnostic studies**. The abstract’s “only 17 studies (0.8%) combined a clinical specimen…” and §4.4’s “17 studies … clinical specimen … the corpus contains well-designed studies that could serve as models” are not accurate as written. The protocol and the mouse study cannot serve as models of completed human clinical validation; the “well-designed” claim is not based on any quality assessment.

**External validation (33; 1.6%)** also includes at least 2 non-SERS records (36821100, 42788388), the protocol (41918185), the mouse study (37476064) and 2 preprints (PPR1088130, PPR1081820). It is not a clean count of externally validated human diagnostic studies.

**The “human clinical specimen” flag is not human-specific.** §3.2 says it was set “when any human-derived material was described”; the code sets it from specimen-class keywords (`CLINICAL_CLASSES = {tissue, blood, exosome/EV, saliva, urine, other biofluid}`) with no human-context requirement. Of the 1,159 flagged primary studies, **110** mention an animal term (mouse, mice, rat, rabbit, pig, xenograft, zebrafish, etc.) in the title/abstract; some are human+animal, some are animal-only. One of the 17 cascade studies is an ApoE mouse model. This both overstates the “human clinical” denominator and undermines the cascade. Fix: add a human-context requirement, manually audit animal-term records, exclude animal-only studies, and recompute; or rename the variable “clinical-type specimen” and report the animal share. If you keep “human clinical”, state the validation (manual/LLM) and κ.

**Specimen counts in §4.1 do not reconcile.** The text says: “The most frequent coded specimen classes were ‘not stated’ (939; 46.5%), blood/serum/plasma (610; 30.2%), tissue (313; 15.5%), saliva (152; 7.5%) and exosomes/extracellular vesicles (82; 4.1%) (Figure 2c)”. Those counts are the **all-2,381** counts (Figure 2c and SI Table S2 are explicitly “all 2,381 included studies”); the percentages are divided by **2,018** (e.g., 939/2,018 = 46.5%; 610/2,018 = 30.2%). The correct all-corpus percentages are 39.4%, 25.6%, 13.1%, 6.4% and 3.4%; the correct primary-study counts/percentages are **774 (38.4%), 579 (28.7%), 232 (11.5%), 117 (5.8%) and 58 (2.9%)**. As written, the sentence neither describes all records nor primary studies. This is a concrete “numbers don’t reconcile” error that a reviewer will catch (the previous JRS review specifically criticised this class of error). Fix the sentence and re-check every count against its denominator.

### 3.5 Data, code, reproducibility, AI use

**Strengths:** The repository contains the corpus, excluded log, codebook summary, analysis scripts, double-coding files, full-text data, figures and generated tables. The flow reconciles. The code is readable and the figures/tables are script-generated. This is far above the norm for a review and is a strong point.

**Problems:**

- **Table 5 is generated by a buggy line** (`r.item` in `code/08_make_tables.py` line 125). The repository is therefore not currently reproducing a valid manuscript. The “audit passed” in `rebuild_summary.md` is a structural audit; it does not check table cell contents. Add a content check (expected row counts, no empty cells, recompute displayed percentages from source) and re-run.
- **“Every number, table and figure”** is not currently regenerated correctly: Table 5 is broken, the specimen counts in §4.1 are wrong, and the non-SERS/food/preprint/dedup issues mean the corpus itself is not valid. Make this claim only after the rebuild and add a regression test for the key numbers.
- **“The full codebook is reproduced in the Supplementary Material”** (§3.2) is not accurate: the SI is explicitly a “human-readable summary”; `code/codebook.py` is authoritative. Say “summarised in the Supplementary Material; the full codebook is in the repository”, or include the full codebook in SI.
- **GitHub availability:** The Data Availability Statement names `https://github.com/Lowryyyy/sers-disease-detection-reporting-survey`. The delivery README still lists “upload `04_GitHub_Repository` to GitHub” as Step 1, and I could not reach GitHub from this environment (connection timeout). Confirm the repository is live and public before submission; if not, the statement is false. Because the team has decided against Zenodo, at least create a tagged release/commit and record it; a DOI/archived snapshot is strongly preferred for a reproducibility claim.
- **Raw search snapshot:** `data/raw_epmc_records.jsonl` (14.5 MB) is in the working data folder but not in the GitHub repository; `excluded.csv` is included. Downstream numbers can be reproduced from `corpus.csv`, but the full screening from 6,752 records cannot. Either deposit the raw snapshot or state exactly what is and is not reproducible. The search query should be in the SI/main text, not only in the repository.
- **AI-use disclosure:** Present and commendably specific about LLM coders; this is better than many submissions. But “DeepSeek” is not a version, the model/prompt/temperature/runs are not specified, and the same model family is used both to help build/execute the codebook and as the two “independent” coders. Specify model/version/date, prompts, decoding settings, blinding implementation and where logs are deposited; have the authors independently adjudicate a human-coded subset; state in the abstract that the coders were LLM agents. The phrase “to execute the rule-based coding and analysis scripts” is odd — clarify whether the LLM wrote, ran or assisted with the code. RSC requires disclosure and prohibits AI authorship; the current statement satisfies the letter of the policy but not the reproducibility expectations for a validation study.

---

## 4. Results and interpretation

### 4.1 What checks out

I recomputed the following from `data/corpus.csv`, `data/analysis_summary.json`, `data/coding_agreement.json`, `data/fulltext_comparison.csv` and `data/fulltext_summary.json`:

- 2,381 included; 2,018 primary; 1,589 diagnostic; 429 other; 363 reviews. Flow 6,590 = 2,381 + 69 + 5 + 3,675 + 460. Correct.
- Clinical specimen 1,159 (57.4%); metric 563 (27.9%); LOD 696 (34.5%); any validation 96 (4.8%); external 33 (1.6%); cascade 1,159 → 417 → 106 → 17 (0.8% of primary; 0.7% of corpus). Correct as rule-coded.
- Table 2: labelled 593 (29.4%), label-free 321 (15.9%), mixed 43 (2.1%), not stated 1,061 (52.6%); integrated 88 LFA (4.4%), 119 microfluidic (5.9%); element counts 132/97/33/14/11; none 469 (65.3%); enzyme 81 (11.3%). Correct.
- Table 3: 54.8% labelled LOD vs 21.4% metric; 43.6% label-free metric vs 18.4% LOD; etc. Correct.
- Full-text: 24.5→64.7 metric; 21.6→49.6 LOD; 5.8→28.8 any validation; 1.4→12.9 external; 22.3→77.7 reference standard; 0.7→7.9 internal standard; 13.7→66.2 RSD; 2.2→11.5 CI; 0.7→7.9 blinding; 6.5→64.7 preprocessing; 9.4→59.7 sample size; additional items 74.8/74.8/68.3/54.7/42.4/35.3/24.5. Correct.
- Inter-coder κ: 0.886 format, 0.898 element, 0.944 intent, 0.919 validation, 1.000 LOD. Correct when aligned by ID (the raw coder files are in different orders).
- Abstract 236 words, one paragraph, no citations; 94 references, all cited, sequential first appearance. Correct.
- 8.5% (8/94) of references are 2026 and 33/94 (35%) are 2023–2026; the recent literature is represented.

So the arithmetic and reporting of the survey are **mostly internally consistent**, and the previous JRS criticism that “the numbers do not agree with each other” has largely been addressed for the rates that I checked. The remaining number problems are the specimen sentence, the cascade/corpus contamination and the venue/denominator/definitional issues — not arithmetic errors in the main tables.

### 4.2 The corpus contamination changes the result, not just the footnotes

Because the 37 non-SERS records are distributed across disease systems and flags, they distort several substantive claims:

- **Disease distribution:** 18/144 (12.5%) of neuro/psychiatric, 9/1,004 (0.9%) of oncology, 3/28 (10.7%) of ophthalmic, 2/78 (2.6%) of cardiovascular, 2/139 (1.4%) of hepatic/renal, 1/199 metabolic, 2/685 infectious. Removing them would change “neuro/psychiatric 144 (6.0%)” to roughly 126 (5.4%) and ophthalmic from 28 (1.2%) to roughly 25; the ranking remains, but the claim “the corpus is SERS-only” and the exact percentages do not.
- **Review trend:** 6 of the 363 reviews are non-SERS (mostly 2025–2026); “reviews grew faster than primary research” (11.7%→22.6%) may be partly inflated. Recompute.
- **Machine-learning trend:** non-SERS records include ML/risk-score/chatbot/6G studies; the reported ML rise (13.9%→26.3%) may be affected. Recompute.
- **Clinical-specimen trend:** 16 non-SERS records carry the clinical flag; the rise 50.2%→62.0% may shift slightly. Recompute.
- **External validation:** 2 of 33 primary external-validation records are non-SERS; “1.6%” is inflated. Recompute.
- **Full-text comparison:** 6/140 non-SERS with 5 full-text metrics and 3 full-text validations; both abstract and full-text rates are contaminated. Recompute.
- **κ:** 4/120 non-SERS; remove/recoding may change the format/intent/element κ, especially if coders classified them differently.

The direction of most findings will likely survive, but the manuscript must say so only after a clean re-analysis. It cannot continue to describe the corpus as “SERS-only” and “human disease detection” while these records are in it.

### 4.3 Format, “not stated”, and the coder calibration

The headline format finding — labelled assays report LOD, label-free assays report discrimination metrics — is interesting and, in the 120-record sample, directionally robust to using the coders’ format labels. I computed the following from `coding_A.json`/`coding_B.json` merged with the corpus:

| Coder format | n (A/B) | Metric (A/B) | LOD (A/B) | Any validation (A/B) |
|---|---:|---:|---:|---:|
| Label-free | 53 / 50 | 41.5% / 42.0% | 24.5% / 28.0% | 11.3% / 12.0% |
| Labelled | 38 / 41 | 26.3% / 26.8% | 60.5% / 61.0% | 2.6% / 2.4% |
| Undetermined | 27 / 28 | 22.2% / 21.4% | 14.8% / 7.1% | 3.7% / 3.6% |

The direction is the same as the rule-based Table 3, which is reassuring. But the **distribution** of format is very different: rule-based 52.6% undetermined vs coder 22–23%; rule-based 15.9% label-free vs coder 42–44%. The statement “for more than half of primary SERS studies, a reader of the abstract cannot tell whether the assay is label-free or reporter-based” is not supported by the authors’ own coders: the format is often implicit in the abstract, not absent. The more accurate finding is: “In 52.6% of primary records, the title/abstract did not explicitly state the format; independent coders could infer a format in most cases, assigning 42–44% to label-free and 22–23% to undetermined. The rule-based ‘not stated’ group therefore merges implicit label-free studies with genuinely unspecified ones.” That is a more nuanced and more useful finding. The paper should report it, likely in a supplementary table and a revised §4.2, and should add the coder-calibrated sensitivity analysis to Table 3/Figure 4 or SI.

Similarly, the element analysis: coder counts on the 52-record applicable subset show 11 antibodies, 8–9 DNA probes, 6 aptamers, 12–15 none and 8–11 n/a; the rule shows 5 antibodies, 0 DNA probes, 6 aptamers, 30 none and 8 n/a. The “nearly two-thirds do not name their recognition element” statement is a rule-based figure that is likely too high; the coder-based none/n/a share is ~44%. Report both, and avoid ranking elements from the rule-only counts.

### 4.4 Venue classification is not credible as implemented

§4.6 reports a striking gradient: clinical/medical journals (93; 4.6%) have the highest metric (46.2%), validation (11.8%) and external validation (7.5%) rates; analytical/spectroscopy (1,038; 51.4%) lead LOD (42.4%); materials/nano (887; 44.0%) are lowest. The journal categories are assigned by a keyword heuristic in `code/03_analysis.py` (`venue_group`). It is not a standard taxonomy, and it visibly misclassifies journals:

- The “Clinical/medical” group of 93 includes **Int J Nanomedicine (19)**, **Biomed Opt Express (14)**, **Adv Healthc Mater (10)**, **Photodiagnosis Photodyn Ther (9)**, **Biomedicines (4)**, **Nanomedicine (3)**, **Chem Biomed Imaging (2)**, **Environ Health (2)**, **Biomed Mater (1)**, etc. These are not clinical/medical journals in the usual sense.
- Clinical/medical journals placed in “Materials/nano/multidisciplinary” include **JAMA Otolaryngol Head Neck Surg**, **Pediatrics**, **Br J Haematol**, **Gastroenterology**, **Clin Chim Acta**, **Front Neurol**, **Front Psychiatry**, **Neuropsychiatr Dis Treat**, **World J Psychiatry**, **Transl Vis Sci Technol**, **Neurourol Urodyn**, **J Med Internet Res**, and many others (a broad scan found 43 studies in 34 journals with clinical/medical names in this group).

This could easily produce the observed gradient: the “clinical/medical” group is a mix of nanomedicine/optics journals with high validation, while true clinical journals are scattered among materials/nano. The claim “clinical journals have higher validation rates” is therefore not established. The paper itself says the clinical/medical group is small and the comparisons are “descriptive rather than inferential, but the direction is unambiguous”; with n = 93 and this misclassification, “unambiguous” is not defensible. Fix by using a standard classification (Web of Science categories, Scopus ASJC, PubMed journal types, or a manually verified journal list with the full mapping in SI), or drop the venue gradient and the associated discussion claims. If retained, report 95% CIs and avoid causal language (“Venue shapes what is reported” → “Reporting differs by venue category”).

### 4.5 Causal and translation claims are not supported by the data

The paper’s inference chain is:

> reporting is sparse → the field’s problem is verifiability → verifiability is the rate-limiting step for translation → clinical translation is slow because of reporting.

The first step is supported; the middle and last steps are not tested. The survey has no measure of analytical performance (sensitivity in the sense of true positive rate, reproducibility in practice, LOD accuracy), no measure of clinical adoption/regulatory approval/reimbursement, no author interviews or trial data, and no longitudinal linkage between reporting quality and translation. The full-text comparison shows that abstracts hide information; it does not show that the missing information is the binding constraint on translation. The paper even notes that analytical-chemistry/materials journals reward novelty, that clinical validation is expensive and slow, and that cohort access/funding shape the disease distribution — all plausible alternative explanations that are not tested.

**Specific overclaims to remove or reframe:**

- Abstract: “Verifiability, not sensitivity, is the rate-limiting step for translation.”
- Abstract: “very few assays have entered clinical practice” (no citation/data; can be softened or supported by a review/regulatory analysis).
- §1: “distinguishing them requires evidence about the literature as a whole” — the survey can characterise the literature, but cannot distinguish analytical from translational causes.
- §5.1: “The survey provides a quantitative answer to a question … why … do so few SERS biosensors become clinical assays?” and “The answer from the present corpus is not that the physics fails.”
- §5.1 heading: “The reporting gap is a validation gap” — a plausible interpretation, not a demonstrated equivalence.
- §5.4: “Three practices would move the field disproportionately” — normative, not tested; okay as a recommendation if labelled as such.
- §6: “That shift … is the condition for clinical translation.”
- Cover letter: “the field’s bottleneck is verifiability rather than sensitivity”; “The analysis yields three findings …”; “Our review addresses the question quantitatively.”
- §4.4: “well-designed studies that could serve as models” — no quality assessment, and the set includes a protocol and a mouse study.

**A defensible framing:**

> “The survey cannot adjudicate whether analytical performance, clinical validation, cost or reporting is the binding constraint on translation. It shows that the published record is insufficiently verifiable for a reader to judge readiness: only X% of primary abstracts report a validation design, and even in open-access full texts only 28.8% describe any validation design and 12.9% an external validation. Improving reporting is therefore a necessary condition for appraisal; whether it is also sufficient, or rate-limiting, is a question for prospective adoption/regulatory studies.”

This is both more honest and more interesting. It also aligns the title (“validation gaps”) with the measurement (reporting gaps). If the authors want to argue “reporting gap is a validation gap”, they should say “the reporting gap is consistent with, and prevents appraisal of, a validation gap” and cite the full-text result.

### 4.6 What the abstract, results, discussion and conclusions say differently

This is a list of specific inconsistencies a reviewer can quote:

1. **Full-text under-reporting is in §4.5 and the cover letter but not the abstract.** The abstract says “Full-text retrieval showed that abstracts conceal a substantial part of the available information” — which could be read as “the problem is abstracts” — but the more consequential finding is that **even full texts under-report validation**: 28.8% any validation, 12.9% external validation, 7.9% internal standard, 11.5% CI, 7.9% blinding. Add this to the abstract; it is the strongest part of the paper and currently missing from the headline.
2. **The abstract reports only inter-coder κ (0.89–1.00); the limitations report rule–coder κ down to 0.21.** The reader is told the coding was checked by double coding; the actual rule-based coding that produced the results has low agreement for format and element. Put the rule–coder numbers in Results and abstract, or say “inter-coder agreement was high, but rule–coder agreement was low-to-moderate for format and element; format/element results are exploratory”.
3. **“52.6% not stated” vs coders’ 22–23% undetermined.** §4.2 calls the 52.6% “a finding in its own right” and says “a reader of the abstract cannot tell”; the same paragraph reports coders assigning only 22–23% to undetermined. Reconcile and reframe.
4. **“17 studies (0.8%)” vs mouse/protocol/prediction.** The abstract, §4.4, Table 4, Figure 5 and conclusion all present 17 as completed human clinical studies; 2 are not (mouse, protocol), and 1 is coded “other” (prediction). At most 15 are completed human studies; at most 14 are completed human diagnostic studies. Say “17 records identified by the rules, of which at most 15 are completed human studies” or, better, manually curate and report the corrected number.
5. **“1.6% external validation” vs 2 non-SERS + protocol + mouse + preprints.** The 33 is not a clean count; qualify or correct.
6. **“Only 24.5% contained an ethics-approval statement” vs keyword detector.** §4.5 is careful to say “additional item detectors” in §3.3, but the Results sentence says “contained”. Use “a detectable ethics statement was found in 24.5%”.
7. **“Metric for labelled assays” vs “an immunoassay that does not classify patients should not be required to report an AUC”.** §5.1 explicitly says the division of labour is partly appropriate; §5.4 then tells authors to report the missing metric for labelled assays unconditionally. Make it conditional: “if the study makes a diagnostic claim …; if it is an assay-development study, state the claim boundary and mark C5 not applicable.”
8. **“Predominantly analytical” vs 51.4% analytical, 44.0% materials.** §6 says “large, growing and predominantly analytical”; the venue data are split. Say “published mainly in analytical/spectroscopy (51.4%) and materials/nano (44.0%) journals”.
9. **“We report a coder-calibrated sensitivity estimate”** vs absent; **“Section 4.6; Table 5”** vs actual content; **“intent … differed most after format”** vs element lower. Correct.
10. **Response-to-previous-reviews claims vs current manuscript:**
    - “removed” the equal-contribution note → the DOCX title page still says “These authors contributed equally: Yazhou Du, Feng Luan.” and the Author Contributions says “contributed equally”. The README simultaneously says it was deleted (line 16) and that it is present (line 77). Reconcile.
    - “we report a coder-calibrated format sensitivity estimate (Section 4.2, Section 5.5)” → absent.
    - “all numbers, tables and figures are regenerated by deposited code” → Table 5 is broken; specimen numbers are wrong.
    - “94 references, each verified” → the current manuscript still has incomplete entries ([19], [42], [53], [73], [74]); a concurrent reference audit is in progress (see §5.9).
    - “SERS-only corpus” → 37 non-SERS records.
    - “coders … fields: recognition_format, recognition_element, intent, validation_any, lod_reported” matches; good.
    - “we state that [LLM coders are not a substitute]” — yes, §5.5; good.
    If this response is included in the submission package or shown to an editor, these discrepancies will be noticed. Reconcile them before submission; do not submit the JRS response to *Analytical Methods* unless adapted.

### 4.7 Alternative explanations the paper should acknowledge

The paper gives some (division of labour, venue incentives, funding/cohort access). It should also consider:

- **Abstract word limits:** many journals cap abstracts at 200–250 words; a validation design or internal standard may be omitted because of space. The survey cannot distinguish “not reported because not done” from “not reported because no room”. Full-text data partly address this; the abstract finding should be framed accordingly.
- **Study type:** assay-development studies are not expected to report diagnostic metrics; the paper’s format-specific pattern partly reflects this. The diagnostic-only sensitivity analysis would help.
- **Publication/property type:** preprints and non-peer-reviewed records; reviews; conference abstracts; the paper includes these without distinguishing.
- **Open-access bias:** the full-text sample is 515/2,018; OA journals may have different reporting conventions.
- **Coding/screening error:** the non-SERS/food/animal examples show that rule-based coding can produce false positives; this is an alternative explanation for some of the “not stated” and “low reporting” patterns.
- **Venue classification error:** see §4.4.
- **Indexing lag/partial year:** 2026 is truncated; 2027 issue-year records are in the corpus; the “review growth” and “clinical-specimen growth” trends may be affected.
- **Publication bias:** acknowledged; good.
- **Causality:** the survey cannot show that reporting causes slow translation; reverse causality (translation is slow for scientific/economic reasons, so validation is not attempted) is equally plausible.

---

## 5. Structure, writing, figures, tables and references

### 5.1 Abstract

**Compliance:** 236 words, one paragraph, no citations. RSC’s *Analytical Methods* guidance is a single paragraph “around 50 to 250 words”; RSC’s review template says the abstract should not include reference citations. **So 236 words and no citations are compliant.** The issue is content, not length. It is near the upper limit; trimming to ~220–230 words would improve readability.

**Content problems:**

- It reports only the high inter-coder κ and omits the low rule–coder agreement; it calls the coders “two blinded coders” without saying they were LLM agents.
- It omits the key full-text finding (even full texts under-report validation).
- It reports “17 studies (0.8%)” without the mouse/protocol/prediction caveat.
- It makes the unsupported “rate-limiting” claim.
- “2% mixed” should be “1–2%” (coder A 1.7%, B 0.8%).
- “very few assays have entered clinical practice” is uncited; “very few” is not measured by the survey.
- It says “among 2,018 primary studies” for all rates; no diagnostic-only sensitivity and no mention that 52.6% of records were format-undetermined.
- It does not mention the framework is a proposal, not a consensus standard.

**Suggested abstract changes (content, not wording):**

1. Replace “two blinded coders” with “two blinded LLM-based coders”; report both inter-coder and rule–coder agreement (or at least the range and the fields with low agreement).
2. Add: “In the 139 open-access full texts, any validation design was described in 28.8%, external validation in 12.9%, an internal standard in 7.9% and a confidence interval in 11.5%.”
3. Change the final sentence to something like: “The published record is not yet verifiable enough to judge clinical readiness; whether reporting is the rate-limiting step, rather than analytical performance or cost, cannot be determined from this survey.”
4. Replace “17 studies (0.8%)” with “17 records identified by the rules (0.8% of primary studies), of which at most 15 are completed human studies, combined …” — after manual curation, use the corrected number.
5. Add “proposed” before “minimum reporting framework” or say “we propose, as a basis for consensus, a twelve-item …”.
6. State that the framework is assembled from existing guidance and has not been validated by a consensus process.

### 5.2 Introduction and section logic

- §1 is well written and sets up the two explanations well. The sentence “distinguishing them requires evidence about the literature as a whole” overpromises what the survey can do; replace with “characterising the literature is a necessary first step” and acknowledge that the survey cannot test the analytical hypothesis.
- The “what has been missing” paragraph is good, but the prior-review list is broad; the novelty claim would be stronger with a short, explicit comparison to the closest recent reviews (Culha 2026; Blake 2022; Park 2026; viral-diagnostics 2026).
- The roadmap paragraph (“The review is organised as follows…”) is fine but could be shortened; RSC readers do not need a full roadmap.
- §2 is long (~2,600 words) and partly textbook; for *Analytical Methods* it is appropriate, but it could be tightened: the fourth-power/EM detail in §2.1 is useful for the EF argument, but the substrate catalogue in §2.2/§2.3 could be shortened. The long list of clinical demonstrations in §2.3 (approximately 20 studies in one paragraph) reads like a catalogue, which conflicts with RSC’s “highly critical and selective” guidance. Group the examples by theme (e.g., antibody tags, label-free biofluids, integrated devices) and cut some; ensure every item has a citation (the phrase “aptamer- and antibody-based microfluidic assays” currently has none).
- §2.3’s “labelled internal-standard tag within an otherwise label-free assay, we code the study as mixed” is conceptually confusing. A label-free assay with an internal-standard tag is not necessarily a “mixed” assay; define “mixed” as both labelled and label-free **detection modes**, and distinguish an internal standard from a recognition label. This also affects the 43 mixed studies and the format-specific analysis.
- §2.4 says “We therefore distinguish diagnostic-intent primary studies from other primary studies and from reviews **throughout**” — not true of the main denominators; fix or implement.
- §2.4 says “Reporting standards for prediction models, including TRIPOD+AI and PROBAST” — PROBAST is a risk-of-bias/appraisal tool, not a reporting standard; say “Reporting standards and appraisal tools (TRIPOD+AI; PROBAST)”. Add STARD-AI where AI-based SERS is discussed.
- §3 is too compressed for the amount of methodological work; the exact search string, screening rules, LLM details, validation scope and full-text detector validation need more space (or SI). The Methods currently take ~1,300 words; the results take much more. A reviewer will want the methods expanded and the results trimmed.
- §4 is data-rich but repetitive; Figures 4–7 repeat Tables 3–6. The “evidence cascade” label overstates what is measured; “reporting cascade” would be more accurate.
- §5 is the strongest section; the framework discussion is good. The “correcting an earlier impression” phrase in §4.6/§5.1 is a revision artifact; remove it (the reader does not know the earlier impression).
- §6 is concise and clear; it inherits the overclaims (“predominantly analytical”, “the condition”, “17”).

### 5.3 Title and keywords

- **Title:** “Surface-enhanced Raman scattering biosensors for disease detection: assay formats, validation gaps and a minimum reporting framework”. It is descriptive and accurate on the whole. Considerations: (i) the corpus includes label-free assays and non-biosensor SERS studies; “biosensors” may be too narrow; “SERS assays” or “SERS biosensing studies” could be more accurate. (ii) “minimum reporting framework” implies consensus/validation; “a proposed minimum reporting framework” or “towards a minimum reporting framework” would be more honest. (iii) Adding “a critical review of 2023–2026” would signal the article type and window. Suggested: “Surface-enhanced Raman scattering biosensors for disease detection: a critical review of assay formats, validation gaps and a minimum reporting framework” (or “SERS assays for disease detection: …”). The current title is acceptable; not a must-fix.
- **Keywords:** seven keywords, all relevant. “Evidence synthesis” is not quite accurate (no meta-analysis); “reporting standards” is good. “SERS biosensor” vs “SERS-based biosensor”; fine. RSC does not impose a strict number; seven is acceptable. Consider “SERS” and “clinical translation” as searchable terms.

### 5.4 Figures and tables: design and necessity

The figures are visually excellent: consistent palette, direct labels, readable fonts, no clutter. The tables are well structured. My concerns are necessity, duplication and a few content issues.

**General:** 7 figures + 6 tables is too many for an 8,350-word review, and Figures 4–7 duplicate Tables 3–6. I recommend 5 figures + 4 tables in the main text, with the rest in SI. For example: keep Figures 1, 2, 3, 6, 7; keep Tables 1, 3, 4, 5, 6? That is still 5 tables; move Table 2 (or Table 1) to SI. Or move Figures 4 and 5 to SI and keep all tables. The framework figure is valuable as a TOC/graphical abstract; the flow figure is useful for a review. A reviewer may not demand a specific set, but will note the redundancy.

**Specific:**

- **Figure 1:** Beautiful, but the "Double coding" card says "120 studies · two blinded coders ... five fields, shuffled order · κ = 0.89–1.00" — no LLM, no rule–coder, no five-field caveat; the "Coding robustness" card says "rule–coder agreement reported / calibrated and audited" — not true in the current main text. The legend says "Section 4.6" for coding robustness — wrong. Update the figure to report inter-coder and rule–coder κ, "LLM-based coders", and the correct cross-reference.
- **Figure 2c:** Shows all 2,381 records (counts 939/610/313/152/82). The text gives those counts with primary-denominator percentages; fix the text (see §3.4). Also the caption says "Primary specimen class for all 2,381 included studies"; the text sentence should say "across all 2,381 records" or use the primary counts.
- **Figure 2d:** The "Human clinical specimen" trend is affected by the animal/non-SERS contamination; after cleaning, recompute. The 2026 point is partial-year; the figure marks *; fine.
- **Figure 3a:** Good. "Not stated" vs text "undetermined"; standardise. **Figure 3b:** "None stated: 469 (65%)" vs 65.3%; okay; the coder undercount caveat should be in the caption. **Figure 3c:** Good; the 11-study shift is clear. **Figure 3d:** The heatmap is row-normalised; the text says "label-free studies are relatively more frequent in hepatic/renal and infectious disease" — in infectious, labelled 26% > label-free 17%; say "relatively enriched" or restrict to hepatic/renal.
- **Figure 4:** Heatmap duplicates Table 3; it omits the 43 "both" studies and the "internal validation" row. Fine, but the caption says "Rows are grouped as performance items ... validation items (any validation design, external validation, reference standard) and other reporting items..." — internal validation is omitted from the figure and never discussed in the text. Consider adding it or removing it from Table 3 to avoid an unexplained row. The "census/no error bars" caption is fine, but for the format/venue comparisons CIs would be more informative than none; see below.
- **Figure 5:** Clear, but "Primary SERS studies" and "Human clinical specimen" are the labels; after cleaning, the 17 will change. The 17 bar is invisible (0.8%); the highlight is needed. The "external validation 33" is not a strict subset; the caption says so; good. "Each stage is a strict subset" is true by construction, but the order is a chosen reporting cascade, not an "evidence" hierarchy; rename.
- **Figure 6:** Duplicates Table 5; as a visual summary it is effective. It omits CIs; for paired differences, a 95% CI or a note on precision would help. The legend "Abstract/Full text" is clear. It should state that the sample is open-access and that 6 of 140 are non-SERS (after re-screening). The p-values are in the table, not the figure; fine.
- **Figure 7:** Good concept, but (i) it duplicates Table 6; (ii) the central "five stages" order is **Target & specimen → Recognition element → Plasmonic substrate → Signal & analysis → Diagnostic model**, which is not the physical/measurement order (substrate should precede recognition; target & specimen is not a stage; "diagnostic model" is not present in all SERS assays). For a framework meant to apply to both analytical assays and label-free classifiers, the chain should be format-neutral, e.g., "Sample/specimen → Substrate/hotspot → Recognition (if any) → Acquisition → Analysis/decision (model optional)". (iii) The "C6 … CLAIM 2024" mapping applies mainly to AI/imaging studies; the figure maps all C items to CLAIM collectively, which overstates. (iv) "five stages from specimen to decision" is not defined in the text. Consider revising the central column or making it a horizontal chain with an optional model.
- **Table 1:** Good. "Human clinical specimen (%)" all-studies 56.9% vs primary 57.4% in text; clarify denominators. The "Median year" column is not discussed; fine. The note should say "human clinical specimen" includes animal tissue/blood in the current rule, or fix the flag.
- **Table 2:** Good. The "Base" column is helpful. The note mentions "Section 3.3" for element lower bounds; §3.3 does not report the coder element counts; cite SI Table S3/S4. "None stated" 469 (65.3%) vs Figure 3b 65%; fine. "Aptamer 97 / antibody 121" under aptamer-first is a single-element assignment; the table note explains; good.
- **Table 3:** Good. "Internal validation described" (3.7%) is not discussed in the text or Figure 4; either discuss or drop. "Not stated" vs "undetermined"; standardise. The note says absence does not imply absence from full paper; good.
- **Table 4:** Good; "evidence cascade" label; "fully appraisable" overclaim; "0.7% of entire corpus" okay. The final row external validation is not part of the strict cascade; good. After cleaning, the 17 will change.
- **Table 5:** **Broken** in both Markdown and DOCX. Root cause and fix in §3.5/§9. The table's p-values display "0" for very small p; use "<0.001" (or exact scientific notation). The "discordant pairs (abstract only / full text only)" is informative; explain the abstract-only discordances. The note should state that 6 of the 140 are non-SERS and will be removed (after re-screening).
- **Table 6:** Good. Issues: (i) A2's "minimum acceptable information" says "power density at the sample" but the example says "5 mW" (power, not density) — add area or say "power at the sample"; (ii) A6 "All assays (essential for labelled/LFA)" — for qualitative label-free discovery, matrix/recovery may be N/A; align with the framework's "N/A with reason" rule; (iii) C6 "data and code availability" should allow "available on request/with restrictions" for clinical data; (iv) "LFA" is not defined in Table 6 or the text (LFA = lateral-flow assay; define); (v) the "minimum" in the title is a proposal, not consensus; (vi) the example sentences are illustrative templates — label them as illustrative.

### 5.5 References and literature engagement

**Strengths:** 94 references, all cited, sequential first appearance, no duplicates, no obvious citation padding. 33/94 (35%) are 2023–2026, including 2024–2026 primary studies in §2.3; this is good for a 2026 review. The reference list is selective, consistent with RSC’s “selective” guidance.

**Issues:**

- **RSC style:** The list is Vancouver-style (surname initials, full journal names, “et al.”), not RSC style (initials before surname, abbreviated journal, year, volume, page). RSC is format-flexible at initial submission, but the final version should be converted; at minimum be consistent. The standards/books [92]–[94] are in a different style from the journal articles. Use RSC’s numbered/superscript style for the text and RSC reference format for the list.
- **Incomplete entries in the supplied manuscript:** [19] Jermyn 2015 has no article number/pages (`2015;7(274).`); [42] Shipp 2017 has only `9(2):315` (missing end page); [53] Qian 2008 has only `37(5):912` (missing end page); [73] Feng 2015 has `2015:537` (missing volume and end page); [74] Li 2012 has `17(03):1-6` (should be `17(3):037003`); [34] uses “Biosensors (Basel)” while [33] uses “Biosensors”. A concurrent reference audit (`notes/reference_link_audit.md`) reports 94/94 cited, 91/91 DOI links resolving and 3/3 official URLs, with 5 title-match flags; incorporate that audit and complete the metadata. The response-to-previous-reviews claim “94 references, each verified” is not yet reflected in the supplied manuscript; fix before submission.
- **Reference [6] description:** §2.2 calls it “A 2026 perspective”; verify that it is a perspective/review, and that the specific claim that it “flags substrate reproducibility and data comparability as unresolved standardisation problems” is actually in that paper. If not, soften.
- **Missing recent reviews:** Engage Park et al. 2026 (*Biosensors*, doi:10.3390/bios16060346) on AI/ML-assisted SERS validation/reporting, the 2026 *Chem. Rev.* SERS-for-viral-diagnostics review calling for standardised reporting, and STARD-AI (for AI-based SERS). These are not strictly required, but they are the closest recent work on the paper’s central claim; citing and differentiating them strengthens novelty.
- **“To our knowledge”:** Add it to the novelty claim in §5.3, and describe the search for prior reporting/standardisation reviews.
- **Citation support:** I did not re-verify every citation, but the following deserve a check: §2.2 “[6] flags substrate reproducibility and data comparability”; §2.3 “recent clinical demonstrations” list (especially the uncited “aptamer- and antibody-based microfluidic assays”); §2.4 “PROBAST” as a reporting standard; §5.1 “Cardiovascular disease is the leading cause of death globally” (no citation; add WHO/GDB); “SERS biosensors remain, with few exceptions, at the proof-of-concept stage [9,32-34]” (the “few exceptions” are not named; okay if supported); “The examples that have reached intraoperative or bedside use” (some cited studies are ex vivo/bench, e.g., [21]–[23]; consider “clinical demonstrations or intraoperative use”).
- **Reference age:** 33/94 recent is good, but a 2026 Critical Review might engage more of the 2023–2026 review literature; 94 references for 2,381 studies is selective; that is acceptable under RSC’s “selective” guidance, but the authors should make the selectivity explicit.

### 5.6 Abbreviations and terminology

- **“abstract-level” vs “title/abstract-level”:** The coding used title and abstract (title wording was given precedence for format), but the paper repeatedly calls it “abstract-level”. Define once: “title/abstract-level (hereafter ‘abstract-level’)” or use “title/abstract-level” consistently. This matters for the “reader of the abstract cannot tell” claim.
- **“undetermined” vs “not stated”:** The code/rule uses “undetermined”; Table 2/3 and the text use “not stated”; Section 4.2 uses both. Standardise (e.g., “not stated/undetermined (NS)”).
- **“clinical specimen” vs “human clinical specimen” vs “clinical-type specimen”:** Standardise after fixing the flag.
- **“used” vs “reported”:** Abstract-level data cannot show use; the text slips between “reported” and “used”. Replace “1,159 used a human clinical specimen” with “1,159 reported a human clinical specimen”; “Internal-standard use was more common” → “Internal-standard reporting was more common”; “only 17 studies combined” → “only 17 abstract records reported all four”.
- **“evidence cascade” vs “reporting cascade”:** Use “reporting cascade” (the stages are reporting criteria, not evidence quality).
- **“appraisable” / “fully appraisable”:** Define or replace with “abstract-reporting complete for the four criteria”.
- **Abbreviations to define:** EF (enhancement factor); GAP (Good Analytical Practice); LFA (lateral-flow assay); EV (extracellular vesicle); MIP (molecularly imprinted polymer) — defined; RSD — defined; AUC — defined?; CI — defined; SERS — defined; STARD/TRIPOD/QUADAS/PROBAST/CLAIM — expand at first use; “TRIPOD+AI” is a name; okay.
- **UK/US spelling:** “labelled” (UK) vs “labeled” in code/figures; “characterisation” vs “characterization”; “multicentre” vs “multicenter”; choose UK (RSC) and apply. “head-line” should be “headline”. “optimised” vs “optimized”; choose one.
- **“SERS” expansion:** “surface-enhanced Raman scattering” vs “surface-enhanced Raman spectroscopy”; the title uses scattering; define “SERS (surface-enhanced Raman scattering)” at first use; using “spectroscopy” for the technique is common but be consistent.
- **“2% mixed”:** coder A 1.7%, B 0.8%; write “1–2%”.
- **“18.4% vs 43.6%”:** The order is ambiguous (LOD vs metric); write “label-free studies reported a discrimination metric more often than an LOD (43.6% vs 18.4%)”.
- **“common evidence scale”:** Undefined rhetorical phrase; replace with “a common interpretable basis” or delete.
- **“correcting an earlier impression”:** Revision artifact; remove.
- **“predominantly analytical”:** See §4.6; 51.4% vs 44.0%.
- **“head-line”** is a typo; “headline”.

---

## 6. Compliance and ethics

### 6.1 RSC/editorial compliance

- **Article type:** *Analytical Methods* Critical Review; the journal accepts unsolicited critical reviews; no hard word limit. The cover letter should state “Critical Review” and make the critical-review case. **Fit is acceptable; desk-reject risk is moderate** (see §1).
- **Abstract:** 236 words, single paragraph, no citations. RSC guidance: ~50–250 words, single paragraph; RSC’s review template says no citations. **Compliant.** The issue is content (see §5.1).
- **References:** RSC numbered style; format-flexible at initial submission, but convert to RSC style; complete the incomplete entries; include DOIs where available. The concurrent audit should be incorporated.
- **Data availability:** RSC requires a data availability statement under the heading “Data availability”, after “Conflicts of interest” and before “Acknowledgements”. The manuscript currently orders: Author Contributions → Funding → Data Availability Statement → Ethics Statement → Use of AI Tools → Conflict of Interest. **Reorder** to: Author Contributions → Conflicts of interest → Data availability → Acknowledgements (funding) → (Use of AI tools / Ethics as appropriate). Rename headings: “Data availability”, “Conflicts of interest”; use RSC wording “There are no conflicts to declare.” The current DAS is a GitHub URL; RSC examples prefer a DOI/repository; a GitHub URL is acceptable, but confirm it is live/public and consider an archived release. The DAS says the repository contains the search query, screening/coding scripts and data; it does not include the raw 6,752-record snapshot, and the “every number” claim is not currently true (Table 5/specimen). Fix or qualify.
- **AI use:** RSC requires disclosure; AI tools cannot be authors. The manuscript has a “Use of AI Tools” section and discloses LLM use for editing, code/analysis and as the two coders. Good. But specify model/version/date, prompts/temperature/runs, and human verification; clarify “execute the rule-based coding and analysis scripts”; state that the authors take responsibility (present). RSC may query the use of an LLM as a validation coder; have a human-coded subset and logs ready.
- **Ethics:** A literature-based study does not require ethics approval. The statement “No ethical statement is required for this study” reads as a refusal; change to “**Not applicable.** This study used only published literature, metadata and open-access full texts; no human participants, human samples or animals were involved.” Put it under “Ethics” or “Ethical approval”.
- **Funding:** “This research received no external funding.” Good.
- **Conflict of interest:** “The authors declare no conflict of interest.” RSC wording: “There are no conflicts to declare.” Good otherwise.
- **Author contributions:** Present, but (i) the equal-contribution note conflicts with the asymmetric contribution description; (ii) the response says the note was removed; the DOCX still has it; (iii) RSC may not require CRediT, but if using “conceptualisation, methodology, software…” as in the response, use CRediT consistently. The current prose is acceptable if the equal-contribution claim is removed or justified. “Both authors verified the data” is a strong statement given the data errors; ensure it is true.
- **Title page:** The DOCX includes authors, affiliation, correspondence, ORCIDs, equal-contribution note; good. The Markdown source lacks authors/affiliations; ensure the submitted file is the DOCX (it is).
- **Cover letter:** Good structure and length. Problems: overclaims (“validated the coding”, “bottleneck is verifiability”, “quantitative answer”); selective κ; does not mention LLM coders in the validation sentence (it does later in the AI paragraph; still); no mention of the full-text under-reporting in the “three findings” paragraph (it actually does mention full texts under-report in finding 3; good); claims “7 figures and 6 tables” while Table 5 is empty; “94 references” while some are incomplete. Revise after the data fixes. Do not mention the JRS rejection unless asked; do not submit the JRS response as a response to RSC.
- **Previous reviews:** The response-to-previous-reviews is for JRS-26-00299; it is not an RSC response. Keep it internal or adapt it only if the editor asks for prior review history. The response contains claims not true of the current manuscript (see §4.6); do not send it as is.
- **Graphical abstract/TOC:** RSC requires a TOC entry at revision (max ~8 × 4 cm, 1–2 sentences); not required at initial submission. Figure 7 could be adapted. No graphical abstract in the package; fine for now, but plan.
- **Supporting Information:** The SI has Tables S1–S5 and a codebook summary; good. The main text does not cite any SI table (except “Supplementary Material” for the codebook); cite S3/S4 for reliability, S1 for venue, S2 for specimen, S5 for full-text extras. The SI says the calibration is used in Section 4.2; not true; fix. The SI’s “full codebook” is a summary; clarify.
- **Line numbers/pages:** The DOCX has line numbers, page numbers, header “Manuscript submitted for peer review”; good.
- **Permissions/third-party material:** Figures appear original; no third-party images; fine.
- **Suggested/opposed reviewers:** Not in the package; RSC may ask in the submission system; optional.

### 6.2 Ethics/integrity issues specific to this study

- **Non-SERS/corpus:** Not an ethics issue, but an integrity issue: the manuscript states “SERS-only” and “human clinical” when the data do not support it. Correct promptly.
- **LLM coders:** The authors are transparent in §5.5; retain logs, model version and prompts; have a human verify; do not present inter-coder κ as validation of the full codebook.
- **Equal contribution:** If both authors truly contributed equally, the contribution statement should reflect that; if not, remove “contributed equally”. The current statement (Y.D. did the corpus, coding, analysis, full-text substudy and draft; F.L. supervised and revised) does not obviously support equal contribution. The response says the note was removed; it is still present. Reconcile.
- **“Both authors verified the data”:** With 37 non-SERS records, a mouse study and a protocol in the 17, the verification claim is hard to accept as stated; qualify (“Both authors checked the analysis and approved the final manuscript”).
- **AI-generated content:** The AI-use statement covers editing, code and coding; ensure it also covers any AI-generated text in the manuscript (if DeepSeek was used for language editing, that is disclosed). RSC does not require a separate “no AI” statement; good.
- **Data availability:** Confirm the repository is public; the README still says to upload it. If the repository is not public on submission, the statement is false. If the authors are not ready to release, use “data available on reasonable request” (but that weakens reproducibility); do not claim public availability before it is public.

---

## 7. Line-by-line minor issues

The table below is not exhaustive; it covers the issues a reviewer is most likely to quote in a report. “Line” references are to `manuscript/manuscript_final.md`; some are repeated in the DOCX. Section/table/figure references are authoritative.

| # | Location | Current text / issue | Suggested fix |
|---:|---|---|---|
| 1 | Abstract | “two blinded coders (inter-coder Cohen's κ = 0.89–1.00)” | Add “LLM-based” and report the rule–coder range; at minimum say “inter-coder κ = 0.89–1.00; rule–coder κ = 0.21–0.95 across five fields”. |
| 2 | Abstract | “only 17 studies (0.8%) combined a clinical specimen…” | Use “abstract records” and “human clinical specimen”; after curation, report the corrected number (≤15 completed human studies) and note the rule-identified 17. |
| 3 | Abstract | “Full-text retrieval showed that abstracts conceal a substantial part of the available information.” | “conceal” → “omit”; add “even in full texts, only 28.8% described any validation design and 12.9% external validation.” |
| 4 | Abstract | “Verifiability, not sensitivity, is the rate-limiting step for translation.” | Replace with a claim the data support: “The published record is not yet verifiable enough to judge clinical readiness; whether reporting is rate-limiting cannot be determined from this survey.” |
| 5 | Abstract | “very few assays have entered clinical practice” | Cite a review/regulatory analysis or hedge: “few SERS assays have progressed to clinical validation or routine use”. |
| 6 | Abstract | “2% mixed” | “1–2%” (coder A 1.7%, B 0.8%). |
| 7 | §1 | “distinguishing them requires evidence about the literature as a whole” | “characterising the literature is a necessary first step; the survey cannot adjudicate between analytical and translational explanations.” |
| 8 | §2.3 | “a labelled internal-standard tag within an otherwise label-free assay, we code the study as mixed” | Define “mixed” as both labelled and label-free detection modes; an internal standard in a label-free assay should not by itself make it mixed; reconcile codebook/coder instructions. |
| 9 | §2.3 | 20-study list in one paragraph; “aptamer- and antibody-based microfluidic assays” has no citation | Group by theme, cut, cite every item; RSC asks for selective/critical referencing. |
| 10 | §2.4 | “head-line accuracy” | “headline accuracy”. |
| 11 | §2.4 | “Reporting standards for prediction models, including TRIPOD+AI [48] and PROBAST [50]” | PROBAST is an appraisal/risk-of-bias tool; say “reporting standards and appraisal tools (TRIPOD+AI; PROBAST)”. |
| 12 | §2.4 | “We therefore distinguish diagnostic-intent primary studies … throughout” | Not true; either use diagnostic-only denominators in the main analyses or change “throughout” to “in describing the corpus”. |
| 13 | §3.1 | “The corpus is deliberately confined to SERS.” | False as supplied (37 non-SERS); fix the corpus and the sentence. |
| 14 | §3.1 | “the study concerned only food, water or environmental matrices and no clinical specimen (n = 460)” | Rule is porous (wine, leachate, PFOA, plant, coffee-ring); audit/expand; report examples. |
| 15 | §3.1 | “The flow is fully additive” | “The flow partitions exactly”; add a sentence that arithmetic consistency does not establish eligibility accuracy. |
| 16 | §3.1 | exact query only in repository; Figure 1 says “title/abstract query in Methods” | Put the exact query/date/database/field syntax in Methods or SI; the Methods currently list only terms. |
| 17 | §3.2 | “the full codebook is reproduced in the Supplementary Material” | It is a summary; say “summarised in SI; authoritative code in repository”. |
| 18 | §3.2 | “a binary flag for human clinical specimen was set when any human-derived material was described” | Code does not test human origin; add human-context requirement or rename; 110/1,159 animal-term records; mouse in 17. |
| 19 | §3.2 | “Coding is therefore reproducible: running the deposited code … regenerates every number, table and figure” | Not true while Table 5 is broken and specimen numbers are wrong; fix and qualify (“downstream analyses”). |
| 20 | §3.3 | “A random sample of 120 studies … five coded fields” | State 120 records (101 primary, 19 reviews; 4 non-SERS); five fields = 2 of 12 reporting items; specimen/clinical/disease/integration not validated. |
| 21 | §3.3 | “two independent coders … blinded to each other” | Specify LLM model/version, date, prompts, temperature, separate runs; same model family; no human adjudication. |
| 22 | §3.3 | “the rule-based ‘undetermined’ format group was calibrated” | Report the calibration and its use, or remove; add the coder-calibrated sensitivity analysis promised in §5.5/SI. |
| 23 | §3.3 | “The same eleven reporting-item detectors…” | Clarify 11 of 12 (internal validation omitted); validate detectors; explain abstract-only discordances. |
| 24 | §4.1 | “1,159 (57.4%) used a human clinical specimen” | “reported” not “used”; add animal/validation caveat. |
| 25 | §4.1 | “cells and cultured organisms account for a substantial fraction” | 155/2,381 cells (6.5%), 10 microbial; “a non-trivial minority (6.5% cells; 0.4% microbial culture)” or give counts. |
| 26 | §4.1 | “The most frequent coded specimen classes were ‘not stated’ (939; 46.5%)…” | Counts are all 2,381, percentages use 2,018. Use primary: 774 (38.4%), 579 (28.7%), 232 (11.5%), 117 (5.8%), 58 (2.9%); or all: 939 (39.4%), 610 (25.6%), 313 (13.1%), 152 (6.4%), 82 (3.4%). |
| 27 | §4.1 | “Cardiovascular disease therefore receives less than one-tenth … although it remains the leading cause of death worldwide.” | Add WHO/GDB citation; “less than one-tenth” is 3.3/42.2 ≈ 7.8%, okay. |
| 28 | §4.2 | “for more than half of primary SERS studies, a reader of the abstract cannot tell…” | Coder 22–23% undetermined; reframe as “title/abstract does not explicitly state”; report coder 42–44% label-free. |
| 29 | §4.2 | “(Section 4.6; Table 5)” for double coding | Should be Supplementary Tables S3–S4 / §3.3; Table 5 is full-text; Section 4.6 is venue. |
| 30 | §4.2 | “element counts in Table 2 should be read as lower bounds” | Also state “none stated” is likely an overestimate; report coder element counts on 52 subset; avoid ranking from rule-only. |
| 31 | §4.2 | “nearly two-thirds … do not name their recognition element” | 65.3% rule; coder none/n/a 44% on 52 subset; qualify. |
| 32 | §4.2 | “label-free studies are relatively more frequent in hepatic/renal and infectious disease” | In infectious, labelled 26% > label-free 17%; say “relatively enriched”/specify hepatic/renal. |
| 33 | §4.3 | “whereas label-free studies did the reverse (18.4% vs 43.6%)” | Order ambiguous; write “label-free studies reported a discrimination metric more often than an LOD (43.6% vs 18.4%)”. |
| 34 | §4.3 | “Internal-standard use was more common…” | “Internal-standard reporting was more common”; abstract-level. |
| 35 | §4.3 | “except in lateral-flow studies (21.6%)” | This figure is not in Table 3 or the SI; it exists in `data/table3b_reporting_by_integration.csv`. Add a supplementary integration-stratified table or a sentence in Methods, and define LFA. |
| 36 | §4.3 | “cannot be placed on a common evidence scale” | Undefined; replace with “a common interpretable basis” or delete. |
| 37 | §4.4 | “Each stage of appraisal…” / “evidence cascade” | “reporting cascade”; these are reporting criteria, not quality appraisal. |
| 38 | §4.4 | “The 17 studies … are the only ones …” / “well-designed studies that could serve as models” | At most 15 completed human studies; protocol + mouse; “well-designed” not assessed; rename/curate. |
| 39 | §4.5 | “Only 24.5% contained an ethics-approval statement” | “A detectable ethics-approval statement was found in 24.5%”; keyword-based, not manual. |
| 40 | §4.5 | “Full-text items not coded from abstracts were reported at…” | “Additional items detected in full texts were: …”; explain keyword detection. |
| 41 | §4.6 | “Venue shapes what is reported.” | Association not causation; “Reporting differs by venue category (descriptive).” Fix classifier first. |
| 42 | §4.6 | “the direction is unambiguous” | n=93 and misclassification; report CIs or “consistent but imprecise”. |
| 43 | §4.6/§5.1 | “Venue analysis reinforces the point while correcting an earlier impression.” | Revision artifact; remove. |
| 44 | §5.1 | “quantitative answer to … why …” / “The answer … is not that the physics fails.” | Survey cannot answer why or test physics; reframe as “cannot adjudicate; shows the record is not verifiable”. |
| 45 | §5.1 | “The reporting gap is a validation gap” | Interpretation, not demonstrated; “The reporting gap prevents appraisal of validation and is consistent with a validation gap”. |
| 46 | §5.1 | “Cardiovascular disease is the leading cause of death globally” | Add citation. |
| 47 | §5.1 | “None of them tells an author, in one place, which analytical and clinical items …” | GAP is SERS-specific and lists analytical parameters; rephrase: “None combines SERS-specific analytical items with clinical-validation items and format applicability.” |
| 48 | §5.2 | “every item is tied to a validation concept” | C6 is transparency/reproducibility, not a validation concept; “every item is tied to a validation or transparency requirement”. |
| 49 | §5.2 | “minimum reporting framework” | State it is a proposed checklist, not a consensus standard; add derivation/next steps (Delphi/pilot). |
| 50 | §5.2 | “A5 … 4.4% of primary studies overall and 8.4% of labelled studies” | “reported” not “used”; abstract-level. |
| 51 | §5.3 | “Two recent contributions…” (Blake 2022) | Blake 2022 is not recent in 2026; “influential” or “recent (2022)” is fine; add 2026 reviews/STARD-AI. |
| 52 | §5.3 | “no prior analysis … has combined…” | Add “to our knowledge”; describe search; avoid relying on method combination as the main novelty. |
| 53 | §5.4 | “report … the item that is currently missing (metric for labelled assays, LOD for label-free assays)” | Contradicts §5.1/C5 applicability; condition on a diagnostic claim; allow N/A with justification. |
| 54 | §5.5 | “agreement with independent coders was high…” | “rule–coder agreement was…” (not inter-coder); distinguish from abstract. |
| 55 | §5.5 | “we report a coder-calibrated sensitivity estimate…” | Not in paper; add or remove; SI says Section 4.2 but it is absent. |
| 56 | §5.5 | “intent was the field … differed most after format” | Inaccurate; element is lower; list κ values. |
| 57 | §5.5 | “corpus, codebook and code make every number checkable” | Table 5 and specimen numbers; after fixes, qualify (“downstream numbers”). |
| 58 | §6 | “large, growing and predominantly analytical” | 51.4% analytical/spectroscopy, 44.0% materials/nano; rephrase. |
| 59 | §6 | “That shift … is the condition for clinical translation.” | “a necessary condition”/“one precondition”; not the condition. |
| 60 | Figure 1 legend | “rule–coder agreement (Section 4.6)” | Should be §3.3/Supplementary Tables S3–S4; figure card should report rule–coder κ and LLM coders. |
| 61 | Figure 2c / §4.1 | all-corpus counts with primary percentages | Fix text; see #26. |
| 62 | Figure 3d / §4.2 | label-free “more frequent” in infectious | See #32. |
| 63 | Figure 7 | central chain order; “five stages”; CLAIM mapping | Substrate before recognition; target/specimen not a sensor stage; model optional; define stages; CLAIM applies mainly to AI/imaging; revise. |
| 64 | Table 2 note | “Section 3.3” for element lower bounds | Cite Supplementary Table S3/S4; state coder element counts. |
| 65 | Table 3 | “Internal validation described” not in Figure 4/text | Add a sentence or drop; standardise “not stated”. |
| 66 | Table 4 | “fully appraisable” | “abstract-reporting complete for the four criteria”; 17 caveat. |
| 67 | Table 5 | corrupted/empty | Fix `r.item` bug; rebuild; p “0” → “<0.001”; explain abstract-only discordances; note non-SERS. |
| 68 | Table 6 | A2 “5 mW” vs “power density”; LFA undefined; A6 “all assays”; C6 data/code availability | Add area or “power at sample”; define LFA; allow N/A; allow restricted data availability; label examples illustrative. |
| 69 | Back matter | order/headings: Author Contributions → Funding → Data Availability → Ethics → AI → COI | RSC order: Author contributions → Conflicts of interest → Data availability → Acknowledgements; headings “Data availability”, “Conflicts of interest”; Ethics “Not applicable”. |
| 70 | Back matter | equal contribution note vs Author Contributions | Remove or justify; response says removed; DOCX still has it. |
| 71 | Back matter | “No ethical statement is required for this study.” | “Not applicable. This study used only published literature and open-access full texts; no human participants, samples or animals were involved.” |
| 72 | Back matter | “DeepSeek … to execute the rule-based coding and analysis scripts” | Specify version/date/prompts; clarify “assist with coding/analysis”; human verification. |
| 73 | References | [19], [42], [53], [73], [74], [34] | Complete article numbers/pages/volume; consistent journal names; RSC style; incorporate concurrent audit. |
| 74 | Global | “abstract-level” vs title/abstract; “undetermined” vs “not stated”; “used” vs “reported”; “multicentre” vs “multicenter”; “labelled” vs “labeled” | Define and apply consistently; UK spelling for RSC. |
| 75 | Global | “SERS scattering” vs “SERS spectroscopy”; “EF”/“GAP”/“LFA”/“EV” undefined | Define at first use; use one expansion for SERS. |

---

## 8. Minor factual / citation checks (not exhaustive)

- **Cardiovascular leading cause of death:** no citation in §4.1 or §5.1; add WHO/GDB.
- **“A 2026 perspective” [6]:** verify publication type and the “standardisation problems” claim.
- **“Examples that have reached intraoperative or bedside use”** [19]–[23]: some are ex vivo/bench (e.g., [21] Bakker Schut 2002; [22] Haka 2005; [23] Malini 2006); say “clinical demonstrations or intraoperative use” rather than “bedside use” for all.
- **[19] Jermyn:** missing article number `274ra19`; **[42] Shipp:** missing end page; **[53] Qian:** missing end page; **[73] Feng:** missing volume/end page; **[74] Li:** `037003`; **[34]** “Biosensors (Basel)” vs “Biosensors”.
- **“Cardiovascular disease … less than one-tenth of the attention given to oncology”:** 3.3/42.2 = 7.8%; okay; after removing 2 non-SERS, 76/2,381 ≈ 3.2%; still less than one-tenth.
- **“Reviews grew faster than primary research … 11.7% to 22.6%”:** 62/530 and 143/633; correct; 6 non-SERS reviews may affect; 2026 partial year; indexing lag.
- **“Clinical specimen 57.4%” / Table 1 all 56.9%:** different denominators (primary vs all); clarify.
- **“35% recent references”** is my count (33/94), not the manuscript’s; do not cite as manuscript claim.
- **Table 1 “Median year”** not discussed; okay.
- **“SERS studies published between January 2023 and November 2026”:** corpus includes 2027 issue-year records (first publication 2026) and 2022 issue-year records (first publication 2023); clarify first-publication date.

---

## 9. Priority list

### A. Must-fix before submission (would cause rejection or major revision)

**A1. Rebuild and validate the corpus; stop claiming “SERS-only” until it is true.**
- Exclude the 37 verified non-SERS acronym records (list in Appendix A); audit all 241 records with “SERS” but no “Raman”/“surface-enhanced”; add a SERS-context rule to `SERS_PAT` (e.g., require Raman-context terms, or exclude known acronyms); manually review.
- Remove food/water/environment-only records (wine, leachate, PFOA, plant, coffee-ring, solar-to-steam, etc.); broaden the exclusion lexicon; audit the 81 retained no-clinical + food/env records.
- Decide on preprints: exclude them or report them separately; de-duplicate preprint–published versions (at least 7 likely pairs; PPR1017348/41652320 exact); define the unit as study, not record.
- Add screening validation: a manual audit of a random sample of included and excluded records; report false-positive/false-negative rates; state single vs dual screening.
- Re-run every count, table, figure, κ and the full-text substudy; report corrected flow and counts. Do not submit before this is done.

**A2. Fix Table 5 and add a content audit.**
- In `code/08_make_tables.py` line 125, change `names.get(r.item, r.item)` to `names.get(r["item"], r["item"])`; rebuild tables/manuscript/DOCX. The DOCX Table 5 is currently header-only; the Markdown contains pandas reprs.
- Add a regression check: every table has the expected number of rows and no empty cells; recompute displayed percentages from source; check Table 5 has 11 rows; render `p < 0.001` instead of `0`; verify the DOCX, not just the Markdown.
- Rebuild `交付包_2026-12-21` copies or delete them so the stale broken version is not submitted.

**A3. Report reliability honestly and add the missing sensitivity analyses.**
- Put the rule–coder κ table (format 0.41–0.45; intent 0.57–0.60; element 0.21–0.26 on n = 52; validation 0.70–0.79; LOD 0.95) in Results and at least a range in the abstract; distinguish it from inter-coder κ.
- State that the double coding covers 5 fields / 2 of 12 reporting items; specimen, clinical flag, disease, integration and 10 reporting items are unvalidated; 4/120 are non-SERS, 19 reviews.
- Add the coder-calibrated format sensitivity analysis (rule vs coder format; coder-based reporting rates); report the coder 42–44% label-free vs rule 15.9%; reframe the 52.6% “not stated” claim.
- Report coder element counts on the 52-record subset; stop presenting rule-only element rankings/“nearly two-thirds” as substantive.
- Correct cross-references (Section 4.6/Table 5 → SI Tables S3–S4; Figure 1 legend; SI “Section 4.2”); include “LLM-based coders” in the abstract and cover letter; specify model/version/prompts/temperature/runs; add a human-coded subgroup if possible.
- Add a diagnostic-only sensitivity analysis: metric 31.7%, LOD 38.1%, any validation 5.6%, external 1.9%, cascade 16 (1.0%); or justify all-primary in one sentence and stop claiming “distinguish throughout”.

**A4. Manually verify “human clinical specimen” and the 17-study cascade; correct the specimen counts.**
- Audit the 110 animal-term records; exclude animal-only; add a human-context requirement to the clinical flag; rename to “clinical-type specimen” if not human-specific; recompute Table 1, cascade and trends.
- Manually adjudicate the 17: remove/reclassify 37476064 (mouse ApoE), 41918185 (protocol; no results), and 42702469 (prediction/other); report the corrected count (≤15 completed human studies; ≤14 completed human diagnostic studies) and the corrected rate (≤14/1,589 ≈ 0.9% of diagnostic; 0.7% of primary; 0.6% of corpus). Check the 33 external-validation set similarly (2 non-SERS, protocol, mouse, 2 preprints).
- Correct §4.1 specimen counts/denominators: primary 774 (38.4%), 579 (28.7%), 232 (11.5%), 117 (5.8%), 58 (2.9%); or all-corpus 939 (39.4%), 610 (25.6%), 313 (13.1%), 152 (6.4%), 82 (3.4%). Do not mix all-corpus counts with primary percentages.
- Rename “evidence cascade” → “reporting cascade”; “fully appraisable” → “abstract-reporting complete for the four criteria”; remove “well-designed studies that could serve as models” unless quality-assessed.

**A5. Reframe the causal/translation claims and the framework’s status.**
- Remove “rate-limiting”, “bottleneck is verifiability”, “the answer is not that the physics fails”, “quantitative answer to why”, “the condition for clinical translation”; replace with “the published record is insufficiently verifiable to judge readiness” and “the survey cannot adjudicate analytical, economic or reporting causes”. Hedge “very few assays have entered clinical practice” with evidence.
- State that the twelve-item framework is a **proposed** checklist assembled from existing guidance, not a consensus/validated minimum; explain how the 12 items were derived; add item-level mapping to GAP/STARD/TRIPOD+AI/QUADAS-2/PROBAST/CLAIM; state that consensus/pilot validation is future work.
- Fix “metric for labelled assays” (condition on a diagnostic claim; allow N/A) and “every item is tied to a validation concept” (C6 is transparency).
- Correct “predominantly analytical” (51.4% analytical/spectroscopy vs 44.0% materials/nano); “17” caveats; “13.9–26.3% ML” and “50.2–62.0% clinical” after re-screening.

**A6. Fix the venue classification or drop the venue gradient.**
- Replace the journal-name keyword heuristic with a standard taxonomy or a manually verified mapping (full list in SI); re-run Table S1/Section 4.6; report CIs; remove “Venue shapes”, “direction is unambiguous”, and “correcting an earlier impression”. If a credible classification cannot be produced, remove the venue analysis and the associated claims from the abstract/discussion.

**A7. Make the abstract, conclusion, cover letter and response consistent and defensible.**
- Add full-text under-reporting (28.8%/12.9%/7.9%/11.5%) to the abstract; remove selective κ and LLM omissions; remove “rate-limiting”; correct “17”.
- Revise the cover letter: do not say “validated the coding” or “bottleneck”; report both κ; mention LLM; align numbers with the corrected manuscript; do not claim 7 tables while Table 5 is broken.
- Reconcile the response/README claims: equal contribution (still present), coder-calibrated sensitivity estimate (absent), all 94 references verified (incomplete entries), every number regenerated (Table 5/specimen), SERS-only (37 non-SERS). Do not submit the JRS response to RSC as is.
- Reorder back matter to RSC style; change “No ethical statement is required” to “Not applicable”; use “Data availability”/“Conflicts of interest”; fix equal-contribution/author contributions.

**A8. Verify the GitHub repository, raw data and “every number” claims.**
- Confirm the GitHub URL is public; if not, fix the DAS or upload; archive a tagged release/DOI if possible; include raw search snapshot or state what is reproducible; run the full pipeline from clean data and add content checks; update the “full codebook” wording; correct the “every number” claim.

### B. Should-fix (important for acceptance/credibility, but A-level above is blocking)

**B1. Add a proper methods/protocol/screening section.**
- Exact search query/date/field syntax in Methods or SI; state single automated screening, no dual screen, no protocol/registration; add a PRISMA-style flow/checklist or call it a structured scoping survey; add screening validation (random sample; false-positive/negative rates); report preprints; discuss indexing lag/partial-year annualisation; add an “analysis populations” table with denominators.

**B2. Validate full-text detectors and improve the paired analysis.**
- Manual spot-check (e.g., 30–50 papers) of the 11 full-text detectors; report agreement/false positives; explain abstract-only discordances; report paired differences with 95% CIs; de-emphasise McNemar p-values; report OA venue/format distribution; remove the 6 non-SERS; validate the ethics/data-availability detectors; state the 11 of 12 items.

**B3. Reduce figure/table redundancy.**
- Move 2–3 displays to SI; keep 5 figures/4 tables; make Figure 7 the TOC/graphical abstract; fix Figure 1 card/legend; fix Figure 2c with text; fix Figure 3d wording; add CIs to key comparisons; fix Table 6 example/applicability; p-values `<0.001`; explain Table 5 row labels; rename cascade.

**B4. Strengthen the literature/reference work.**
- Convert to RSC style; complete [19], [42], [53], [73], [74], [34]; incorporate concurrent reference audit; add STARD-AI and recent 2026 reviews (Park et al., *Biosensors* 2026; viral diagnostics review); add “to our knowledge”; engage the closest reviews more explicitly; check [6] and “bedside use” citations; add WHO/GDB citation for cardiovascular.

**B5. Improve the framework’s operational value.**
- Add empirical derivation/gap mapping; item-level mapping to standards; explicit N/A rules for A6/C5/C6; “proposed” in title/abstract; pilot/consensus plan; examine whether 12 items are sufficient/minimal; distinguish analytical validation, internal validation and clinical/external validation; allow restricted data availability; define LFA; fix A2 power density example.

**B6. Statistical/reporting improvements.**
- 95% CIs for κ and key proportions; multiple-comparison statement; avoid “census/no error bars” as a reason to omit CIs for subgroup comparisons; diagnostic-only sensitivity; coder-calibrated sensitivity; human subgroup; report effect sizes and uncertainty in Table 5; explain abstract-only discordances.

**B7. Data/code/AI transparency.**
- Model/version/date/prompt/temperature/runs; human adjudication; deposit raw logs; clarify “execute scripts”; full codebook/SI; raw snapshot; tagged release; DAS order; confirm GitHub; remove “every number” until true.

**B8. Title/keywords/cover letter/job fit.**
- Consider adding “critical review”/“2023–2026” to title; “biosensors” vs “assays”; keywords; rebalance cover letter to analytical validation; avoid “systematic review” language; do not submit the JRS response.

**B9. Figure 7/Table 6 conceptual issues.**
- Central chain order; optional model; CLAIM mapping; A6/C6 applicability; example sentences illustrative; power density; define LFA; “minimum” proposal.

### C. Optional polish

- Trim §2 (especially the substrate catalogue and the 20-study list); move details to SI.
- Shorten the abstract to ~220 words; remove “very few” or cite it.
- Reduce headings/roadmap; remove revision artifacts (“correcting an earlier impression”).
- Standardise UK/US spelling, abbreviations, “abstract-level” vs “title/abstract-level”, “undetermined” vs “not stated”, “used” vs “reported”.
- Add a “critical appraisal” voice to §2/§5: what is good/bad about specific assay designs, not just reporting rates.
- Add a short “what this review does not cover” paragraph (pre-2023, non-English, non-SERS modalities, conference abstracts, regulatory data).
- Consider a graphical abstract/TOC entry based on Figure 7.
- Check every “first”/“only”/“unprecedented” claim; add “to our knowledge”.
- Add a data/code license and version tag; cite the repository in the DAS with a DOI if possible.

---

## 10. Questions for the authors

1. How many of the 241 `SERS`-without-`Raman` records were manually reviewed? What is the estimated false-positive rate of the SERS screen? Can you provide a clean corpus with a documented, dual/validated screen?
2. How many preprints are in the corpus, and how were preprint–published duplicates handled? What is the unit of analysis: record or study?
3. What is the exact scope of the double coding (5 fields/2 of 12 reporting items)? Why were specimen, clinical flag, disease and integration not validated? Can you add a human-coded subgroup and report human–LLM agreement?
4. Where is the “coder-calibrated sensitivity estimate” promised in §5.5 and the SI? If it has not been computed, will you add it or remove the claim?
5. Which denominator do you consider primary for the diagnostic claims: 2,018 all primary or 1,589 diagnostic-intent? On the diagnostic denominator, the cascade ends at 16 (1.0%), not 17 (0.8%); please reconcile and justify.
6. How were the 17 cascade studies verified for “human clinical specimen” and “performance metric”? Will you remove the ApoE mouse study (37476064), the protocol (41918185) and the “other” prediction study (42702469) or reclassify them?
7. How were the 12 framework items derived? Was there any consensus/Delphi/pilot? What is the item-level mapping to GAP/STARD/TRIPOD+AI/QUADAS-2/PROBAST/CLAIM, and what is new relative to those documents?
8. How were journals classified into clinical/medical, analytical/spectroscopy and materials/nano? Will you replace the keyword heuristic with a standard taxonomy and report the mapping?
9. What exactly does “DeepSeek” refer to (model/version/date/prompts/temperature)? How were the two coders blinded, and were the outputs reviewed by a human? Where are the logs?
10. Is the GitHub repository public now? Does it contain a tagged release/raw snapshot? Will the DAS and README be updated before submission?
11. Why does the DOCX still contain the equal-contribution note that the response says was removed? Which author contributions are accurate?
12. Can you provide the corrected Table 5 and a full re-run after cleaning the corpus, with a table of analysis populations and 95% CIs for key estimates?

---

## 11. What would change my recommendation

I would be willing to review a revised version if the authors:

1. Provide a **clean, manually audited SERS corpus** (non-SERS, food/environment, preprints/duplicates and animal-only records removed or reclassified) with a documented screening validation, a corrected flow and all counts/tables/figures re-run.
2. Provide a **correct Table 5** and a content-audited DOCX (no empty tables; p-values formatted; abstract-only discordances explained; 6 non-SERS removed).
3. Put the **rule–coder κ and the coder-calibrated sensitivity analysis** in the Results/abstract, state the scope of the double coding, and add a human-coded subgroup or clearly frame the LLM validation as exploratory.
4. **Manually verify** the clinical flag and the 17-study cascade, correct the specimen counts, and report the diagnostic-only sensitivity.
5. **Reframe** the claims around what the data show: the published record is insufficiently verifiable; the survey cannot adjudicate analytical vs reporting vs economic causes; the framework is a proposed, format-aware checklist assembled from existing guidance, not a consensus minimum.
6. **Fix the venue analysis** (standard classification or drop), the **RSC compliance** (back matter order, reference style/completeness, equal contribution, ethics, data availability), and the **abstract/cover letter/response inconsistencies**.

If these are addressed, the core contribution — a reproducible, format-stratified audit of SERS disease-detection reporting plus a practical SERS-specific checklist — would be a useful *Analytical Methods* Critical Review. In its current state, it is not.

---

## Appendix A. Verified non-SERS records (lower bound n = 37)

All 37 have no occurrence of “Raman” or “surface-enhanced/surface enhanced” in title/abstract and explicitly define “SERS/SERs” as a non-Raman term. The list is a lower bound; the 241 `SERS`-without-`Raman` records require manual review. IDs are `corpus.csv` IDs.

| Non-Raman expansion | n | IDs |
|---|---:|---|
| Side-effect/rating scales (UKU-SERS, SERS, TESS) | 15 | 36633233, 38669110, 38745939, 38770535, 38984332, 40260315, 41033107, 41069952, 41356690, 41458112, 41641205, 41659176, 42392966, 42465656, 43129397 |
| Spherical equivalent refraction (SERs) | 3 | 37759773, 41439094, 42274193 |
| Sensitizer/sensitization enhancement ratios (SERs) | 4 | 37081974, 37227584, 37753877, 41402395 |
| Sacral evoked responses (SERs) | 2 | 37589643, 42788388 |
| Super-enhancer-related score (SERS) | 2 | 37091789, 41360825 |
| Sleep endoscopy rating scale (SERS) | 1 | 36821100 |
| Subsurface exothermic reactions (SERs) | 1 | 37844491 |
| Slow early responders (SERs) | 1 | 36922022 |
| School-entry requirements (SERs) | 1 | 38623635 |
| Smart emergency response system (SERS) | 1 | PPR885813 |
| Simulation escape rooms (SERs) | 1 | 40716782 |
| Symbol error rates (SERs) | 1 | 40968816 |
| Self-esteem rating scale (SERS) | 1 | 42878999 |
| Soft exoskeleton robots (SERs) | 1 | 42048524 |
| Simplified EEG risk score (SERS) | 1 | 42712379 |
| Serrated polyps (SERs) | 1 | 41018078 |
| **Total** | **37** | |

Intent composition: 14 diagnostic primary, 17 other primary, 6 reviews. Flags: 16 clinical specimen, 5 any validation (4 primary + 1 review), 2 primary external validation. In the full-text sample: 6 records (41360825, 42465656, 42274193, 40968816, 42048524, 40260315; 5 with `ft_metric`, 3 with `ft_validation_any`). In the double-coding sample: 4 records (36633233, 37759773, 38770535, 41439094).

## Appendix B. The 17-study cascade audit

| ID | Issue |
|---|---|
| 37476064 | ApoE-knockout **mouse** model; animal blood; not a human clinical specimen. |
| 41918185 | **Protocol** of a prospective multicentre cohort; enrollment ongoing, results pending; reports planned outcomes, not results. |
| 42702469 | Breast-cancer **treatment-response prediction**; coded `intent = other`, not diagnostic/detection. |
| 36787677, 38943854, 38422936, 38776910, 41360038, 39938329, 41280819, 40548612, 41518251, 41733640, 43019401, 43033410, 42845065, 42164487 | Completed human studies (14). |

At most 15 of the 17 are completed human studies; at most 14 are completed human diagnostic studies. The abstract’s “17 studies (0.8%)” and §4.4’s “well-designed studies that could serve as models” should be revised after manual adjudication. The 33 primary external-validation set includes 2 non-SERS records (36821100, 42788388), the protocol (41918185), the mouse study (37476064) and 2 preprints (PPR1088130, PPR1081820); it is not a clean count of externally validated human diagnostic studies.

## Appendix C. Reproduction and check log

**Read/inspected:** `manuscript/manuscript_final.md`; `manuscript/Manuscript_SERS_reporting_survey.docx`; `manuscript/Supplementary_Material.docx`; `manuscript/parts/*.md`; `response/cover_letter_analytical_methods.md`; `response/response_to_previous_reviews.md`; `README_交付说明.md`; `rebuild_summary.md`; `投稿建议_10本期刊推荐.md`; `notes/journals.md`; `notes/reference_link_audit.md`; figures 1–7; `data/corpus.csv`; `data/excluded.csv`; `data/flow.json`; `data/analysis_summary.json`; `data/coding_agreement.json`; `data/coding_agreement.csv`; `data/coding_A.json`; `data/coding_B.json`; `data/double_coding_instructions.md`; `data/fulltext_comparison.csv`; `data/fulltext_summary.json`; `data/fulltext_substudy.csv`; `data/table*.csv`; `code/codebook.py`; `code/02_screen_annotate.py`; `code/03_analysis.py`; `code/07_coding_agreement.py`; `code/08_make_tables.py`; `code/11_audit.py`; relevant lines of `code/10_build_docx.py`.

**Recomputed/verified:** flow 6,590 = 2,381 + 69 + 5 + 3,675 + 460; 2,018/363/1,589/429; clinical 1,159; cascade 1,159→417→106→17; external 33; Table 2/3/4 numbers; Table 5 values; inter-coder κ by ID alignment; coder format/element distributions; non-SERS set; food/environment examples; preprints/dedup; 17 cascade list; venue group examples; specimen counts (all vs primary); abstract 236 words; 94 refs sequential/cited; RSC guidelines via web; Table 5 DOCX row count (1 row).

**Not done:** full independent re-run of the pipeline; full manual re-screening of all 6,752 records; verification of every reference’s content; human recoding; access to GitHub (connection timeout); access to paywalled full texts. I did not audit the three earlier journal submissions beyond the supplied response.

**Caveats:** The reference audit is being updated concurrently (`notes/reference_link_audit.md` at 12:35); some reference details may change. The date/time of this review is 22 December 2026; files may have been edited during the review. My counts are based on the supplied files; if the authors have a newer corpus, re-check.

---

*End of report.*
