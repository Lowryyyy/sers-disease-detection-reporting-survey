# -*- coding: utf-8 -*-
"""
05_double_coding_prep.py
Prepare the independent double-coding sample for validation of the rule-based
coding. Exports a random sample of SERS studies (title + abstract only) and the
coding instructions given to two independent LLM-based coders.

Usage: python 05_double_coding_prep.py --n 120
Outputs: data/double_coding_sample.json, data/double_coding_sample_B.json, data/double_coding_instructions.md
"""
import argparse
import json
import os
import random

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")

INSTRUCTIONS = r"""# Double-coding instructions (abstract-level coding)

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
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=120)
    ap.add_argument("--seed", type=int, default=20261221)
    ap.add_argument("--regenerate", action="store_true",
                    help="draw a new sample (default: use frozen double_coding_sample.json if present)")
    args = ap.parse_args()
    import hashlib
    df = pd.read_csv(os.path.join(DATA, "corpus.csv"))
    sample_fp = os.path.join(DATA, "double_coding_sample.json")
    frozen_used = False
    if os.path.exists(sample_fp) and not args.regenerate:
        frozen = json.load(open(sample_fp, encoding="utf-8"))
        ids = [str(x["id"]) for x in frozen]
        idx = {str(x): i for i, x in enumerate(df["id"].astype(str))}
        missing = [x for x in ids if x not in idx]
        if missing:
            print(f"note: {len(missing)} frozen sample ids were removed by re-screening: {missing}")
        samp = df.iloc[[idx[x] for x in ids if x in idx]].reset_index(drop=True)
        frozen_used = True
        print(f"using frozen double-coding sample ({len(samp)} of {len(ids)} ids in cleaned corpus) from {os.path.basename(sample_fp)}")
    else:
        samp = df.sample(n=args.n, random_state=args.seed).reset_index(drop=True)
        recs = [{"id": str(r["id"]), "title": r["title"], "abstract": r["abstract"],
                 "doi": r["doi"]} for _, r in samp.iterrows()]
        with open(sample_fp, "w", encoding="utf-8") as f:
            json.dump(recs, f, ensure_ascii=False, indent=1)
        # shuffled copy for coder B (same records, different order)
        rng = random.Random(args.seed + 1)
        shuf = recs.copy()
        rng.shuffle(shuf)
        with open(os.path.join(DATA, "double_coding_sample_B.json"), "w", encoding="utf-8") as f:
            json.dump(shuf, f, ensure_ascii=False, indent=1)
        with open(os.path.join(DATA, "double_coding_instructions.md"), "w", encoding="utf-8") as f:
            f.write(INSTRUCTIONS)
        print(f"sample={len(recs)} -> double_coding_sample.json / _B.json; instructions written")
    # sample manifest: pins the frozen draw to the corpus file actually used
    ch = hashlib.sha256(open(os.path.join(DATA, "corpus.csv"), "rb").read()).hexdigest()
    ids_now = [str(x) for x in samp["id"]]
    sh = hashlib.sha256("\n".join(ids_now).encode("utf-8")).hexdigest()
    manifest = {"corpus_sha256": ch, "corpus_rows": int(len(df)), "n_sample": len(ids_now),
                "sample_ids_sha256": sh, "seed": args.seed, "frozen": bool(frozen_used)}
    json.dump(manifest, open(os.path.join(DATA, "double_coding_sample_manifest.json"), "w", encoding="utf-8"),
              indent=2)
    # save rule labels for the same sample for comparison
    lab = samp[["id", "recognition_format", "recognition_element", "intent",
                "validation_any", "lod_reported"]].copy()
    lab["id"] = lab["id"].astype(str)
    lab.to_csv(os.path.join(DATA, "double_coding_rule_labels.csv"), index=False)
    print(f"manifest: corpus_sha256={ch[:16]}... sample_sha256={sh[:16]}...")


if __name__ == "__main__":
    main()
