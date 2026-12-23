# -*- coding: utf-8 -*-
"""
02_screen_annotate.py
Read the raw Europe PMC JSONL, deduplicate, screen for disease relevance,
and apply the documented codebook (codebook.py). Writes:
  data/corpus.csv            annotated corpus (one row per included record)
  data/flow.json             PRISMA-style flow counts (all numbers reconcile)
  data/excluded.csv          excluded records with reasons (for audit)

Usage: python 02_screen_annotate.py
"""
import json
import os
import re
import sys
import hashlib

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import codebook as CB  # noqa: E402

ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")
RAW = os.path.join(DATA, "raw_epmc_records.jsonl")

SERS_PAT = re.compile(r"\bSERS\b|surface[ -]enhanced Raman|surface enhanced Raman", re.I)


def clean_text(t):
    if not t:
        return ""
    t = str(t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = t.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&").replace("&quot;", '"')
    t = re.sub(r"\s+", " ", t).strip()
    return t


def norm_title(t):
    return re.sub(r"[^a-z0-9]+", "", (t or "").lower())


def pubtypes(rec):
    pt = rec.get("pubTypeList")
    out = []
    if isinstance(pt, dict):
        for v in pt.values():
            if isinstance(v, list):
                out += [str(x) for x in v]
            elif v:
                out.append(str(v))
    elif isinstance(pt, list):
        out = [str(x) for x in pt]
    return out


def main():
    rows = []
    with open(RAW, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except Exception:
                pass
    n_raw = len(rows)

    # ---- deduplication: DOI (lower) -> PMID -> normalised title ----
    seen = set()
    unique = []
    n_dup = 0
    for r in rows:
        doi = (r.get("doi") or "").strip().lower()
        pmid = str(r.get("pmid") or "").strip()
        t = norm_title(r.get("title"))
        key = ("doi", doi) if doi else ("pmid", pmid) if pmid else ("title", t)
        tkey = ("title", t)
        if key in seen or (t and tkey in seen):
            n_dup += 1
            continue
        seen.add(key)
        if t:
            seen.add(tkey)
        unique.append(r)

    excluded = []
    included = []
    n_no_abs = n_not_sers = n_not_disease = n_food = 0
    n_preprint = n_nonresearch = n_nonsers = n_nonhuman = n_protocol = 0
    sr = json.load(open(os.path.join(DATA, "screening_review.json"), encoding="utf-8"))
    NON_SERS = set(sr["non_sers_ids"])
    NONHUMAN = set(sr["nonhuman_application_ids"])
    PROTOCOLS = set(sr["protocol_ids"])
    NONRESEARCH_PAT = re.compile(r"comment|correction|erratum|letter|retract", re.I)

    for r in unique:
        title = clean_text(r.get("title"))
        abstract = clean_text(r.get("abstractText"))
        pt = pubtypes(r)
        if not abstract or len(abstract) < 80:
            n_no_abs += 1
            excluded.append({"key": r.get("doi") or r.get("pmid") or r.get("id"),
                             "title": title, "reason": "no abstract"})
            continue
        text = title + " " + abstract
        if not SERS_PAT.search(text):
            n_not_sers += 1
            excluded.append({"key": r.get("doi") or r.get("pmid") or r.get("id"),
                             "title": title, "reason": "no SERS term"})
            continue
        labels = CB.code_record(title, abstract, pt)
        if labels["disease_system"] is None:
            n_not_disease += 1
            excluded.append({"key": r.get("doi") or r.get("pmid") or r.get("id"),
                             "title": title, "reason": "no disease system"})
            continue
        spec_hits = labels["specimen_hits"].split(";") if labels["specimen_hits"] else []
        if ("food/water/environment" in spec_hits) and (not labels["clinical_specimen"]):
            n_food += 1
            excluded.append({"key": r.get("doi") or r.get("pmid") or r.get("id"),
                             "title": title, "reason": "food/water/environment only"})
            continue
        rid = str(r.get("id"))
        pt_join = ";".join(pt)
        if rid.startswith("PPR") or "preprint" in pt_join.lower():
            n_preprint += 1
            excluded.append({"key": rid, "title": title, "reason": "preprint"})
            continue
        if NONRESEARCH_PAT.search(pt_join):
            n_nonresearch += 1
            excluded.append({"key": rid, "title": title, "reason": "comment/correction/letter/retracted"})
            continue
        if rid in NON_SERS:
            n_nonsers += 1
            excluded.append({"key": rid, "title": title, "reason": "non-SERS acronym/term or SERS only in passing"})
            continue
        if rid in NONHUMAN:
            n_nonhuman += 1
            excluded.append({"key": rid, "title": title, "reason": "non-human-disease application (food/water/plant/environment/industrial)"})
            continue
        if rid in PROTOCOLS:
            n_protocol += 1
            excluded.append({"key": rid, "title": title, "reason": "study protocol without results"})
            continue
        rec = {
            "id": r.get("id"), "pmid": r.get("pmid"), "pmcid": r.get("pmcid"),
            "doi": (r.get("doi") or "").strip().lower(),
            "title": title, "abstract": abstract,
            "authors": r.get("authorString"), "journal": r.get("journalTitle"),
            "year": r.get("pubYear"),
            "first_publication_date": r.get("firstPublicationDate"),
            "is_open_access": r.get("isOpenAccess"),
            "in_epmc": r.get("inEPMC"),
            "pub_types": ";".join(pt),
        }
        rec.update(labels)
        included.append(rec)

    df = pd.DataFrame(included)
    df["year"] = pd.to_numeric(df["year"], errors="coerce").astype("Int64")
    df["first_pub_year"] = df["first_publication_date"].astype(str).str[:4]
    df["first_pub_year"] = pd.to_numeric(df["first_pub_year"], errors="coerce").astype("Int64")
    df["first_pub_year"] = df["first_pub_year"].fillna(df["year"]).astype("Int64")
    jm_path = os.path.join(DATA, "journal_meta.csv")
    if os.path.exists(jm_path):
        jm = pd.read_csv(jm_path, dtype={"id": str})
        df["id"] = df["id"].astype(str)
        df = df.drop(columns=["journal"], errors="ignore")
        df = df.merge(jm, on="id", how="left")
        print(f"merged journal_meta.csv ({len(jm)} rows)")
    df = df.sort_values(["first_pub_year", "doi", "title"]).reset_index(drop=True)
    df.to_csv(os.path.join(DATA, "corpus.csv"), index=False, encoding="utf-8")
    pd.DataFrame(excluded).to_csv(os.path.join(DATA, "excluded.csv"), index=False, encoding="utf-8")

    flow = {
        "records_retrieved": n_raw,
        "duplicates_removed": n_dup,
        "unique_records": len(unique),
        "excluded_no_abstract": n_no_abs,
        "excluded_no_sers_term": n_not_sers,
        "excluded_no_disease_system": n_not_disease,
        "excluded_food_water_environment": n_food,
        "excluded_preprint": n_preprint,
        "excluded_nonresearch": n_nonresearch,
        "excluded_non_sers": n_nonsers,
        "excluded_nonhuman_application": n_nonhuman,
        "excluded_protocol": n_protocol,
        "included": len(df),
        "check_sum": len(df) + n_no_abs + n_not_sers + n_not_disease + n_food + n_preprint
                     + n_nonresearch + n_nonsers + n_nonhuman + n_protocol,
    }
    with open(os.path.join(DATA, "flow.json"), "w", encoding="utf-8") as f:
        json.dump(flow, f, indent=2, ensure_ascii=False)
    print(json.dumps(flow, indent=2, ensure_ascii=False))
    manifest = {
        "corpus_csv_sha256": hashlib.sha256(open(os.path.join(DATA, "corpus.csv"), "rb").read()).hexdigest(),
        "n_records": int(len(df)), "flow": flow,
        "screening_review_sha256": hashlib.sha256(open(os.path.join(DATA, "screening_review.json"), "rb").read()).hexdigest(),
    }
    json.dump(manifest, open(os.path.join(DATA, "corpus_clean_manifest.json"), "w", encoding="utf-8"),
              indent=2, ensure_ascii=False)
    print("\nintent:", df.intent.value_counts().to_dict())
    print("disease:", df.disease_system.value_counts().to_dict())
    print("format:", df.recognition_format.value_counts().to_dict())


if __name__ == "__main__":
    main()
