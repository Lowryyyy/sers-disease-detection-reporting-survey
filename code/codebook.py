# -*- coding: utf-8 -*-
"""
codebook.py
Transparent rule-based coding dictionary for the SERS disease-detection corpus.

All rules are deterministic regular expressions applied to the title and abstract
retrieved from Europe PMC. The codebook is intentionally explicit so that every
reported number can be recomputed from the deposited data and code.
"""

import re

# ---------------------------------------------------------------------------
# Disease systems (priority order when several systems are mentioned)
# ---------------------------------------------------------------------------
DISEASE_SYSTEMS = [
    ("Oncology", [
        r"\bcancers?\b", r"\btumou?rs?\b", r"\bcarcinomas?\b", r"\bsarcomas?\b",
        r"\bleu[ka]emias?\b", r"\blymphomas?\b", r"\bmelanomas?\b", r"\bglioblastomas?\b",
        r"\bgliomas?\b", r"\bmyelomas?\b", r"\badenocarcinomas?\b", r"\bneoplas(?:m|ms|tic|ia)\b",
        r"\bmalignan(?:t|cy|cies)\b", r"\bmetasta(?:s[ie]s|tic|size|sis)\b", r"\boncolog(?:y|ic|ical)\b",
        r"\bhepatocellular\b", r"\besophageal\b", r"\boesophageal\b", r"\bcolorectal\b",
        r"\bprostate\b", r"\bbreast (?:cancer|carcinoma|tumou?r|lesion|disease|cell|tissue|biopsy)\b",
        r"\blung (?:cancer|carcinoma|tumou?r|lesion|disease|tissue|cell|nodule|biopsy)\b",
        r"\bgastric (?:cancer|carcinoma|tumou?r|lesion|disease|mucosa)\b",
        r"\bcervical (?:cancer|carcinoma|tumou?r|lesion|dysplasia|screening|neoplasia)\b",
        r"\bovarian (?:cancer|carcinoma|tumou?r|lesion|disease|cell)\b",
        r"\bpancreatic (?:cancer|carcinoma|tumou?r|lesion|disease|ductal)\b",
        r"\bthyroid (?:cancer|carcinoma|tumou?r|nodule|disease)\b",
        r"\bnasopharyngeal\b", r"\boral (?:cancer|carcinoma|squamous)\b", r"\bleukoplakia\b",
        r"\bMCF-?7\b", r"\bHeLa\b", r"\bmiRNA-?21\b", r"\bmiR-?21\b", r"\bmicroRNA-?21\b",
        r"\b5-fluorouracil\b", r"\b5-FU\b", r"\bchemotherap(?:y|eutic|eutics)\b", r"\b\w*sarcomas?\b", r"\bneuroblastoma\b",
        r"\banticancer\b", r"\banti-cancer\b",
    ]),
    ("Infectious", [
        r"\binfect(?:ion|ions|ious|ed|ivity)?\b", r"\binfectious diseases?\b",
        r"\b(?:bacterial|viral|fungal|microbial|pathogenic) (?:infection|infections|pathogen|pathogens|contamination|disease|meningitis|pneumonia|sepsis|bacteremia|biofilm)\b",
        r"\bpathogen(?:ic|s|icity)?\b", r"\bantibiotic[- ]resistan\w*\b", r"\bantimicrobial resistance\b",
        r"\bantimicrobial\b", r"\bantibacterial\b", r"\bantifungal\b", r"\bantiviral\b",
        r"\bsepsis\b", r"\bseptic\b", r"\bmeningitis\b", r"\bhepatitis [BC]\b", r"\bHIV\b",
        r"\bHelicobacter\b", r"\bCandida\b", r"\bEscherichia\b", r"\bE\.\s?coli\b",
        r"\bStaphylococcus\b", r"\bSalmonella\b", r"\bListeria\b", r"\bPseudomonas\b",
        r"\bKlebsiella\b", r"\bStreptococcus\b", r"\bEnterococcus\b", r"\bAcinetobacter\b",
        r"\bVibrio\b", r"\bMycobacterium\b", r"\bSARS-CoV-2\b", r"\bCOVID\b", r"\binfluenza\b",
        r"\btubercul\w*\b", r"\bdengue\b", r"\bmalaria\b", r"\bparasit\w*\b", r"\bvancomycin\b",
        r"\bESKAPE\b", r"\bMDR\b", r"\bbiofilm\b", r"\bvirus(?:es)?\b", r"\bviral\b", r"\bmonkeypox\b", r"\bmpox\b", r"\bH5N1\b", r"\bH7N9\b", r"\bavian influenza\b", r"\brespiratory (?:virus|viruses|infection|pathogen)\b", r"\bmeropenem\b", r"\bcarbapenem\b", r"\bRSV\b", r"\bHPV\b", r"\bHBV\b", r"\bHCV\b", r"\bZika\b", r"\bEbola\b", r"\bnorovirus\b", r"\brotavirus\b", r"\benterovirus\b", r"\bherpes\b", r"\bpoxvirus\b",
    ]),
    ("Metabolic/endocrine", [
        r"\bdiabet(?:es|ic|ology)\b", r"\binsulin\b", r"\bmetabolic syndrome\b", r"\bthyroid\b",
        r"\bobesity\b", r"\buric acid\b", r"\bgout\b", r"\bcholesterol\b", r"\bdyslipid\w*\b",
        r"\blipid profile\b", r"\badrenal\b", r"\bpituitary\b", r"\bosteoporosis\b",
        r"\bvitamin D\b", r"\bhomocysteine\b", r"\buremi[ac]\b", r"\bazoospermia\b",
        r"\bmale infertility\b", r"\bPCOS\b", r"\bpolycystic ovary\b", r"\bglucose (?:monitoring|sensor|sensing|detection|biosensor|level|levels|concentration|metabolism|tolerance|oxidase)\b", r"\bhypoglyc\w*\b", r"\bhyperglyc\w*\b",
    ]),
    ("Neuro/psychiatric", [
        r"\bAlzheimer'?s?\b", r"\bParkinson'?s?\b", r"\bneurodegener\w*\b", r"\bdementia\b",
        r"\bepilep\w*\b", r"\bdepress(?:ion|ive|ed)\b", r"\bschizophren\w*\b", r"\bautism\b",
        r"\bbipolar\b", r"\bmultiple sclerosis\b", r"\bneuropath\w*\b", r"\bmigraine\b",
        r"\btraumatic brain\b", r"\bcerebral\b",
        r"\bbrain (?:injury|disorder|disease|cancer|tumou?r|metastasis|tissue|slice|organoid)\b",
        r"\bopioid use disorder\b", r"\bsubstance use disorder\b", r"\baddiction\b", r"\bcarbamazepine\b", r"\bclozapine\b", r"\bantiepileptic\b", r"\bantipsychotic\b", r"\bfluphenazine\b",
    ]),
    ("Cardiovascular", [
        r"\bcardiovascular\b", r"\bcardiac\b",
        r"\bheart (?:disease|failure|attack|tissue|muscle|valve|transplant|patient|myocyte|rate|function)\b",
        r"\bmyocard\w*\b", r"\batheroscler\w*\b", r"\bcoronary\b", r"\bthrombo\w*\b",
        r"\bhypertens\w*\b", r"\baortic\b", r"\bstroke\b", r"\bischaemi\w*\b", r"\bischemi\w*\b",
        r"\bmyocardial infarction\b", r"\barrhythm\w*\b",
    ]),
    ("Inflammatory/autoimmune", [
        r"\binflammat\w*\b", r"\bautoimmun\w*\b", r"\barthrit\w*\b", r"\blupus\b",
        r"\bpsoriasis\b", r"\ballerg\w*\b", r"\basthma\b", r"\bCrohn\b", r"\bcolitis\b",
        r"\brheumatoid\b", r"\bmultiple sclerosis\b", r"\bsepsis\b",
    ]),
    ("Hepatic/renal", [
        r"\bhepatic\b", r"\bhepatitis\b", r"\bhepatoma\b", r"\bliver\b", r"\bcirrhos\w*\b",
        r"\bkidney\b", r"\brenal\b", r"\bnephro\w*\b", r"\bdialysis\b", r"\burinary tract\b",
        r"\bbladder\b", r"\buremi[ac]\b",
    ]),
    ("Oral/dermal/wound", [
        r"\boral (?:mucosa|lesion|cavity|disease|cancer|carcinoma|squamous)\b", r"\bdental\b",
        r"\bperiodont\w*\b", r"\bgingiv\w*\b",
        r"\bskin (?:cancer|lesion|disease|wound|tissue|infection|barrier|patch|biopsy|melanoma|carcinoma)\b",
        r"\bdermal\b", r"\bwound\b", r"\bburn(?:s|ed)?\b", r"\bacne\b", r"\batopic dermatitis\b",
        r"\bbasal cell\b", r"\bsquamous cell\b", r"\bcutaneous\b", r"\bwound healing\b",
        r"\bdiabetic (?:foot|ulcer|wound)\b", r"\bport-wine stain\b",
    ]),
    ("Ophthalmic", [
        r"\bophthalm\w*\b", r"\bocular\b", r"\beye\b", r"\bretina\w*\b", r"\bcornea\w*\b",
        r"\bglaucoma\b", r"\bcataract\w*\b", r"\btear (?:fluid|film|sample|biomarker|meniscus)\b",
        r"\baqueous humor\b", r"\bvitreous\b", r"\bconjunctiv\w*\b",
    ]),
]

DISEASE_COMPILED = [(name, [re.compile(p, re.I) for p in pats]) for name, pats in DISEASE_SYSTEMS]

# ---------------------------------------------------------------------------
# Specimen categories (multi-label; priority order for a single primary class)
# ---------------------------------------------------------------------------
SPECIMEN_ORDER = [
    ("tissue", [r"tissue", r"biops", r"histolog", r"FFPE", r"paraffin", r"formalin",
                r"surgical (?:section|specimen|margin)", r"tumou?r section", r"margin",
                r"ex vivo", r"resected"]),
    ("blood", [r"\bserum\b", r"\bplasma\b", r"whole blood", r"blood sample", r"blood plasma",
               r"peripheral blood", r"\bblood\b"]),
    ("exosome/EV", [r"exosom", r"extracellular vesicle", r"extracellular vesicle", r"\bEVs?\b"]),
    ("saliva", [r"saliva", r"oral fluid", r"spit"]),
    ("urine", [r"\burine\b", r"urinary"]),
    ("other biofluid", [r"\btear", r"sweat", r"sputum", r"cerebrospinal", r"\bCSF\b",
                        r"bile", r"semen", r"seminal", r"cervical (?:mucus|swab|secretion)",
                        r"vaginal", r"breast milk", r"synovial", r"pus", r"exudate",
                        r"nasal", r"pharyngeal", r"sinus", r"interstitial fluid"]),
    ("cells", [r"cell line", r"cultured cells?", r"\bA549\b", r"\bHeLa\b", r"\bMCF-?7\b",
               r"\bHepG2\b", r"\bPC-?3\b", r"\bSH-SY5Y\b", r"living cells?", r"single cell"]),
    ("microbial culture", [r"bacterial culture", r"cultured (?:bacteria|bacterial|microorganism)",
                            r"\bcolonies\b", r"single colony", r"broth culture", r"LB medium"]),
    ("food/water/environment", [r"\bfood\b", r"\bmilk\b", r"\bjuice\b", r"\bfruit", r"\bvegetable", r"\bmeat\b",
                                 r"\bpoultry\b", r"\begg\b", r"\bseafood\b", r"\bfish\b", r"\bwater sample",
                                 r"drinking water", r"\briver\b", r"environmental", r"\bsoil\b",
                                 r"pesticide", r"residue", r"wastewater", r"air sample", r"\bhoney\b",
                                 r"\btea\b", r"\bshrimp\b", r"aquaculture", r"\bsoybean\b",
                                 r"\bherb\w*\b", r"traditional chinese medicine",
                                 r"\bduck\b", r"\bpork\b", r"\bbeef\b",
                                 r"\bshellfish\b", r"\boyster\b", r"\bmussel\b", r"\bcrop\b"]),
]

SPECIMEN_COMPILED = [(name, [re.compile(p, re.I) for p in pats]) for name, pats in SPECIMEN_ORDER]
CLINICAL_CLASSES = {"tissue", "blood", "exosome/EV", "saliva", "urine", "other biofluid"}

# ---------------------------------------------------------------------------
# Study intent
# ---------------------------------------------------------------------------
REVIEW_TTN = re.compile(
    r"\b(review|overview|perspective|state[- ]of[- ]the[- ]art|advances? and (?:challenges|opportunities)|"
    r"recent (?:progress|advances|developments))\b", re.I)

# Diagnostic intent: detection / diagnosis / classification of disease-related targets
DIAG_PAT = re.compile(
    r"\b(detect(?:ion|ing|ed)?|diagnos(?:is|e|tic|tics)?|screen(?:ing)?|quantif(?:y|ication|ied)?|"
    r"determin(?:e|ation|ing)|monitor(?:ing)?|identif(?:y|ication|ied)|classif(?:y|ication|ied)|"
    r"biomarker|assay|sensor|sensing|profiling)\b", re.I)
NONDIAG_PAT = re.compile(
    r"\b(drug delivery|photothermal|photodynamic|therapy|therapeutic|treatment|drug release|"
    r"catalytic|photocatalytic|degradation|electrocatalytic|battery|supercapacitor|solar cell|"
    r"food safety|food inspection|environmental monitoring|pesticide residue|adulteration)\b", re.I)

# ---------------------------------------------------------------------------
# Machine learning / chemometrics
# ---------------------------------------------------------------------------
ML_PAT = re.compile(
    r"\b(machine learning|deep learning|neural network|convolutional|deep neural|"
    r"\bCNN\b|\bLSTM\b|\bRNN\b|transformer|random forest|support vector|\bSVM\b|"
    r"XGBoost|gradient boosting|decision tree|k-nearest|kNN|artificial intelligence|\bAI\b|"
    r"self-supervised|contrastive learning|autoencoder|attention mechanism|"
    r"transfer learning|ensemble learning|classifier)\b", re.I)
CHEMO_PAT = re.compile(
    r"\b(PCA|principal component|PLS|partial least squares|LDA|linear discriminant|"
    r"hierarchical cluster|chemometric|multivariate analys)\b", re.I)

# ---------------------------------------------------------------------------
# Assay format (sixth dimension)
# ---------------------------------------------------------------------------
LABELED_PATS = [re.compile(p, re.I) for p in [
    r"\bsers tags?\b", r"\bnanotags?\b", r"\braman tags?\b", r"\bsers nanotags?\b",
    r"\breporter (?:molecules?|labelled|labeled|dyes?|molecules)\b", r"\braman reporters?\b",
    r"\bimmunoassay\w*\b", r"\bimmuno[ -]?sers\b", r"\bsandwich (?:assay|immunoassay|structure|format)\b",
    r"\bantibod(?:y|ies)[ -]?(?:conjugated|labelled|labeled|modified|functionaliz\w+|coated)\b",
    r"\blabel(?:l)?ed\b", r"\blabelling\b", r"\baptamer[ -]?(?:conjugated|labeled|labelled|based|modified|probe)\b",
    r"\bnanoprobes?\b", r"\bsignal (?:probe|amplification|tag)\b", r"\bmolecular beacon\b",
    r"\b(?:hybridization|hairpin|nucleic[ -]acid|dna|signal)[ -]?(?:probes?|strategy|amplification)\b",
    r"\bnanozymes?\b", r"\benzyme probes?\b", r"\b(?:bio|optical|raman|sers)[ -]?probes?\b",
    r"\bprobe[ -]based\b", r"\bdual[ -]modal (?:probes?|imaging)\b", r"\b(?:reaction|click|turn[ -]on|off[ -]on)[ -]?(?:based )?probes?\b",
    r"\btag(?:ged|ging)?\b", r"\bsandwich\b",
]]
LABELFREE_PATS = [re.compile(p, re.I) for p in [
    r"\blabel[ -]free\b", r"\blabelfree\b", r"\bunlabel(?:l)?ed\b",
    r"\bdirect(?:ly)? (?:detect|detection|measur|identif)\w*\b", r"\bintrinsic (?:fingerprint|spectr)",
    r"\bwithout (?:labels|labelling|labeling|tags|any label)", r"\bnon-?labelled\b",
    r"\bnon-?labeled\b",
]]
LFA_PAT = re.compile(
    r"\blateral[ -]flow\b|\bLFIA\b|\bLFA\b|\bimmunochromatograph\w*|\btest (?:strip|strips|line)\b|"
    r"\bdipstick\b|\bstrip (?:sensor|assay|reader)\b", re.I)
MF_PAT = re.compile(
    r"\bmicrofluid\w*\b|\blab[ -]on[ -]a[ -]chip\b|\bmicrochannel\b|\bmicrochip\b|"
    r"\bmicrodroplet\b|\bpaper[ -]based (?:microfluidic|device|chip)\b|\bcentrifugal (?:chip|disk)\b", re.I)

# Recognition elements: multi-label flags (fixes order-dependent single-label coding).
# Canonical biorecognition elements only; enzymatic/nanozyme signal amplification is
# coded separately (ENZYME_PAT) and is not treated as a recognition element.
ELEMENT_PATS = [
    ("aptamer", r"\baptamers?\b"),
    ("antibody", r"\bantibod(?:y|ies)\b|\bmonoclonal\b|\bimmunoglobulin\b|\bIgG\b"),
    ("peptide", r"\bpeptides?\b|\blectins?\b|\bantimicrobial peptide\b"),
    ("DNA probe", r"\bdna (?:probes?|nanoprobes?|aptamers?)\b|\boligonucleotide\b|\bdnazyme\b|\bmolecular beacon\b"),
    ("MIP", r"\bmolecularly imprinted\b|\bMIPs?\b|\bmolecular imprinting\b"),
]
ELEMENT_COMPILED = [(name, re.compile(p, re.I)) for name, p in ELEMENT_PATS]
ENZYME_PAT = re.compile(r"\bnanozymes?\b|\bperoxidase-like\b|\boxidase-like\b|\benzyme[ -](?:catalyzed|catalysed|linked|based|mediated|amplif\w*)|\bglucose oxidase\b|\burease\b|\balkaline phosphatase\b|\bHRP\b|\bALP\b", re.I)
# Precedence used for the single "primary element" field (documented; order sensitivity reported)
ELEMENT_ORDER = ["aptamer", "antibody", "peptide", "DNA probe", "MIP"]

# ---------------------------------------------------------------------------
# Abstract-level reporting flags
# ---------------------------------------------------------------------------
METRIC_PAT = re.compile(
    r"\b(sensitivit|specificit|accuracy|\bAUC\b|area under (?:the )?(?:curve|ROC)|"
    r"\bROC\b|diagnostic (?:performance|accuracy|efficacy)|\bPPV\b|\bNPV\b|"
    r"true positive|false positive|confusion matrix|classification (?:accuracy|performance))\b", re.I)
LOD_PAT = re.compile(
    r"\b(limit of detection|limits of detection|detection limit|detection limits|\bLODs?\b|"
    r"\bLOQ\b|limit of quantif)", re.I)
REFSTD_PAT = re.compile(
    r"\b(gold standard|reference standard|histopatholog|patholog(?:y|ical)|"
    r"RT-?PCR|\bPCR\b|ELISA|bacterial culture|microbiological culture|culture confirmation|"
    r"clinical (?:diagnosis|diagnostic criteria)|confirmed by|biopsy|immunohistochem|"
    r"imaging (?:findings|confirmation)|computed tomography|\bCT\b|MRI)\b", re.I)
VALID_ANY_PAT = re.compile(
    r"\b(cross[ -]validat\w*|validation (?:set|cohort|study|dataset|data set|group)|"
    r"independent (?:validation|cohort|test|dataset)s?|external (?:validation|cohort|test)s?|"
    r"test(?:ing)? (?:set|cohort|dataset|data set)|held[ -]out|hold[ -]out|leave[ -]one[ -]out|"
    r"training (?:and|/|-) ?(?:validation|test)|validation (?:and|/|-) ?test|"
    r"blinded|blinding|multi[ -]?cent(?:er|re)|independent (?:sample|group|hospital)|"
    r"prospectiv\w* (?:validation|cohort|study))\b", re.I)
VALID_EXTERNAL_PAT = re.compile(
    r"\b(external (?:validation|cohort|test|dataset|data set)s?|independent (?:validation|cohort|test|dataset)s?|"
    r"multi[ -]?cent(?:er|re)|another hospital|independent (?:hospital|center|centre)|"
    r"prospective (?:validation|cohort|multicent))", re.I)
VALID_INTERNAL_PAT = re.compile(
    r"\b(cross[ -]validat\w*|validation (?:set|cohort|dataset|data set)|held[ -]out|hold[ -]out|"
    r"leave[ -]one[ -]out|training (?:and|/|-) ?(?:validation|test)|test(?:ing)? (?:set|dataset|data set))\b", re.I)
INTERNAL_STD_PAT = re.compile(
    r"\b(internal standard|internal reference|peak[ -]area ratio|peak area ratio|"
    r"standard addition|ration?metric|reference peak|internal standard method)\b", re.I)
RSD_PAT = re.compile(
    r"\b(RSD|relative standard deviation|reproducib\w*|repeatab\w*|batch[ -]to[ -]batch|"
    r"spot[ -]to[ -]spot|inter[ -]?(?:assay|batch)|intra[ -]?(?:assay|batch))\b", re.I)
BLIND_PAT = re.compile(r"\bblind(?:ed|ing)?\b", re.I)
CI_PAT = re.compile(r"\b(95% ?CI|confidence interval|credible interval)\b", re.I)
PREPROC_PAT = re.compile(
    r"\b(baseline (?:correction|subtraction|removal)|smoothing|normaliz\w*|normalis\w*|"
    r"cosmic[ -]ray|pre[ -]?process\w*|pre[ -]?treat\w*)\b", re.I)
SUBSAMPLE_PAT = re.compile(r"\b(spectra|spectrum|spectral)\b", re.I)
SAMPLE_SIZE_PAT = re.compile(
    r"(\d{1,5})\s*(?:patients|participants|subjects|individuals|cases|clinical samples?|"
    r"clinical specimens?|serum samples?|plasma samples?|urine samples?|saliva samples?|"
    r"samples|specimens|sera|biopsies|tissues?|exosomes?|cells)", re.I)
HUMAN_PAT = re.compile(r"\b(patient|clinical|human|volunteer|healthy (?:control|donor|subject)|donor)\b", re.I)
HUMAN_CTX_PAT = re.compile(
    r"\b(patient|patients|human|humans|clinical|clinically|volunteer|volunteers|donor|donors|"
    r"participant|participants|subject|subjects|cohort|cohorts|"
    r"healthy (?:control|donor|volunteer|subject)s?|in vivo human)\b", re.I)
ANIMAL_PAT = re.compile(
    r"\b(mouse|mice|murine|rat|rats|rabbit|rabbits|guinea pig|guinea pigs|pig|pigs|porcine|"
    r"dog|dogs|canine|zebrafish|chicken|chicks|quail|bovine|cow|cattle|sheep|goat|monkey|"
    r"macaque|frog|xenopus|nude mice|balb/c|sd rats?)\b", re.I)
EXTERNAL_PAT = re.compile(r"\b(external|independent|multicenter|multi-center|another hospital|prospective)\b", re.I)


def has(patterns, text):
    return any(p.search(text) for p in patterns)


def match_disease(text):
    for name, pats in DISEASE_COMPILED:
        if any(p.search(text) for p in pats):
            return name
    return None


def match_specimen(text):
    hits = []
    for name, pats in SPECIMEN_COMPILED:
        if any(p.search(text) for p in pats):
            hits.append(name)
    return hits


def primary_specimen(hits):
    for name, _ in SPECIMEN_ORDER:
        if name in hits:
            return name
    return "not stated"


def match_elements(text):
    hits = [name for name, p in ELEMENT_COMPILED if p.search(text)]
    return hits


def primary_element(hits, order=None):
    order = order or ELEMENT_ORDER
    for name in order:
        if name in hits:
            return name
    return "not specified"


def code_record(title, abstract, pub_types):
    """Return dict of labels for one record."""
    ti = str(title or "")
    ab = str(abstract or "")
    text = ti + " " + ab

    ti_lf = has(LABELFREE_PATS, ti)
    ti_lab = has(LABELED_PATS, ti)
    lab = has(LABELED_PATS, text)
    lf = has(LABELFREE_PATS, text)
    if ti_lf and not ti_lab:
        rf = "label-free"
    elif lab and lf:
        rf = "mixed"
    elif lab:
        rf = "labeled"
    elif lf:
        rf = "label-free"
    else:
        rf = "undetermined"

    integ = "none"
    if LFA_PAT.search(text):
        integ = "lfa"
    elif MF_PAT.search(text):
        integ = "microfluidic"

    elem_hits = match_elements(text)
    if rf in ("labeled", "mixed") or integ != "none":
        elem_primary = primary_element(elem_hits)
        elem_reversed = primary_element(elem_hits, order=["antibody", "aptamer"] + ELEMENT_ORDER[2:])
    else:
        elem_primary = "n/a"
        elem_reversed = "n/a"

    spec_hits = match_specimen(text)
    spec_primary = primary_specimen(spec_hits)
    clinical = any(s in CLINICAL_CLASSES for s in spec_hits)
    animal_model = bool(ANIMAL_PAT.search(text))
    human_context = bool(HUMAN_CTX_PAT.search(text))
    # A specimen keyword is not sufficient if the study is an animal-model study named as such
    # in the title and no human context is described anywhere in title/abstract.
    if clinical and bool(ANIMAL_PAT.search(ti)) and not human_context:
        clinical = False

    is_review = any(str(t).lower().strip() == "review" for t in pub_types) or bool(REVIEW_TTN.search(ti))
    if is_review:
        intent = "review"
    elif DIAG_PAT.search(text) and not (NONDIAG_PAT.search(text) and not HUMAN_PAT.search(text)):
        intent = "diagnostic"
    else:
        intent = "other"

    return {
        "recognition_format": rf,
        "integration_format": integ,
        "element_aptamer": "aptamer" in elem_hits,
        "element_antibody": "antibody" in elem_hits,
        "element_peptide": "peptide" in elem_hits,
        "element_dna": "DNA probe" in elem_hits,
        "element_mip": "MIP" in elem_hits,
        "signal_amplification_enzyme": bool(ENZYME_PAT.search(text)),
        "element_any": len(elem_hits) > 0,
        "recognition_element": elem_primary,
        "recognition_element_reversed": elem_reversed,
        "specimen_hits": ";".join(spec_hits),
        "specimen_primary": spec_primary,
        "clinical_specimen": clinical,
        "animal_model": animal_model,
        "human_context": human_context,
        "intent": intent,
        "disease_system": match_disease(text),
        "uses_AI": bool(ML_PAT.search(text)),
        "uses_chemometrics": bool(CHEMO_PAT.search(text)),
        "metric_reported": bool(METRIC_PAT.search(ab) or METRIC_PAT.search(ti)),
        "lod_reported": bool(LOD_PAT.search(text)),
        "reference_standard": bool(REFSTD_PAT.search(text)),
        "validation_any": bool(VALID_ANY_PAT.search(text)),
        "validation_external": bool(VALID_EXTERNAL_PAT.search(text)),
        "validation_internal": bool(VALID_INTERNAL_PAT.search(text)),
        "internal_standard": bool(INTERNAL_STD_PAT.search(text)),
        "rsd_reported": bool(RSD_PAT.search(text)),
        "blinded": bool(BLIND_PAT.search(text)),
        "ci_reported": bool(CI_PAT.search(text)),
        "preprocessing_reported": bool(PREPROC_PAT.search(text)),
        "sample_size_mentioned": bool(SAMPLE_SIZE_PAT.search(text)),
    }
