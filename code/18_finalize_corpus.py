# -*- coding: utf-8 -*-
"""
18_finalize_corpus.py
Combine the rule-based candidate corpus (1,973 records) with two LLM screening stages:
  * eligibility adjudication of all candidate records (batches in data/llm_screen/batch_*_output.json)
  * recall adjudication of cue-positive rule-excluded records (data/llm_screen/recall_*_output.json)
Writes: data/corpus.csv, data/flow.json, data/excluded.csv, data/llm_screening_manifest.json,
        data/llm_screened_verdicts.csv, data/recall_verdicts.csv
"""
import glob
import hashlib
import json
import os
import re
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")
sys.path.insert(0, HERE)
import codebook as CB  # noqa: E402

SERS_PAT = re.compile(r"\bSERS\b|surface[- ]enhanced Raman", re.I)


def clean_text(t):
    t = re.sub(r"<[^>]+>", " ", str(t or ""))
    return re.sub(r"\s+", " ", t).strip()


def pubtypes(r):
    pt = r.get("pubTypeList") or []
    out = []
    if isinstance(pt, dict):
        pt = pt.get("pubType", [])
    if isinstance(pt, str):
        pt = [pt]
    for x in pt:
        if isinstance(x, dict):
            out.append(str(x.get("value") or x.get("#text") or ""))
        else:
            out.append(str(x))
    return [x for x in out if x]


def main():
    cand = pd.read_csv(os.path.join(DATA, "corpus_candidate_1973.csv"), keep_default_na=False, dtype={"id": str})
    flow_c = json.load(open(os.path.join(DATA, "flow_candidate.json"), encoding="utf-8"))
    # ---- LLM eligibility verdicts (candidate) ----
    v_all = []
    for f in sorted(glob.glob(os.path.join(DATA, "llm_screen", "batch_*_output.json"))):
        d = json.load(open(f, encoding="utf-8"))
        df = pd.DataFrame(d)
        df["batch"] = os.path.basename(f).split("_")[1]
        v_all.append(df)
    v = pd.concat(v_all, ignore_index=True)
    v["id"] = v["id"].astype(str)
    v = v.drop_duplicates("id")
    v.to_csv(os.path.join(DATA, "llm_screened_verdicts.csv"), index=False)
    missing = set(cand.id.astype(str)) - set(v.id)
    if missing:
        raise SystemExit(f"{len(missing)} candidate records have no LLM verdict: {sorted(missing)[:10]}")
    for c in ("eligible", "category", "reason"):
        cand = cand.drop(columns=[c], errors="ignore")
    cand = cand.merge(v[["id", "eligible", "category", "reason"]], on="id", how="left")
    keep = cand[cand.eligible.astype(str).str.lower().isin(["true", "1"])].copy()
    drop = cand[~cand.eligible.astype(str).str.lower().isin(["true", "1"])].copy()
    llm_counts = drop.category.value_counts().to_dict()
    n_llm_excl = len(drop)

    # ---- Recall verdicts (cue-positive rule-excluded) ----
    rec_rows = []
    rec_files = sorted(glob.glob(os.path.join(DATA, "llm_screen", "recall_*_output.json")))
    rv = []
    for f in rec_files:
        d = json.load(open(f, encoding="utf-8"))
        df = pd.DataFrame(d)
        df["batch"] = os.path.basename(f).split("_")[1]
        rv.append(df)
    n_recall_screened = 0
    if rv:
        rvdf = pd.concat(rv, ignore_index=True)
        rvdf["key"] = rvdf["key"].astype(str)
        rvdf = rvdf.drop_duplicates("key")
        rvdf.to_csv(os.path.join(DATA, "recall_verdicts.csv"), index=False)
        n_recall_screened = len(rvdf)
        elig_keys = set(rvdf[rvdf.eligible.astype(str).str.lower().isin(["true", "1"])]["key"])
        inp_files = sorted(glob.glob(os.path.join(DATA, "llm_screen", "recall_*_input.json")))
        inp = {}
        for f in inp_files:
            for r in json.load(open(f, encoding="utf-8")):
                inp[str(r["key"])] = r
        # raw records for coding
        raw = {}
        with open(os.path.join(DATA, "raw_epmc_records.jsonl"), encoding="utf-8") as fh:
            for line in fh:
                if not line.strip():
                    continue
                r = json.loads(line)
                for k in ["id", "pmid", "doi"]:
                    if r.get(k):
                        raw.setdefault(str(r[k]).lower(), r)
        llm_meta = rvdf.set_index("key").to_dict(orient="index")
        for k in sorted(elig_keys):
            rr = raw.get(k.lower())
            if rr is None:
                ii = inp.get(k, {})
                rr = {"id": ii.get("id"), "title": ii.get("title"), "abstractText": ii.get("abstract"),
                      "doi": k if k.startswith("10.") else None}
            title = clean_text(rr.get("title"))
            abstract = clean_text(rr.get("abstractText"))
            pt = pubtypes(rr)
            labels = CB.code_record(title, abstract, pt)
            meta = llm_meta.get(k, {})
            ds = meta.get("disease_system", "none")
            if ds in ("none", "", None):
                ds = labels.get("disease_system")
            if ds == "Other":
                ds = "Other clinical"
            it = meta.get("intent", "none")
            if labels.get("intent") == "review" or it == "review":
                it = "review"
            elif it not in ("diagnostic", "other"):
                it = labels.get("intent")
            labels["disease_system"] = ds
            labels["intent"] = it
            rec = {
                "id": rr.get("id"), "pmid": rr.get("pmid"), "pmcid": rr.get("pmcid"),
                "doi": (rr.get("doi") or (k if k.startswith("10.") else "")).strip().lower(),
                "title": title, "abstract": abstract,
                "authors": rr.get("authorString"), "journal": rr.get("journalTitle"),
                "year": rr.get("pubYear"), "first_publication_date": rr.get("firstPublicationDate"),
                "is_open_access": rr.get("isOpenAccess"), "in_epmc": rr.get("inEPMC"),
                "pub_types": ";".join(pt),
            }
            rec.update(labels)
            rec["screening_source"] = "recall"
            rec_rows.append(rec)
        rec = pd.DataFrame(rec_rows)
    else:
        rec = pd.DataFrame()

    keep["screening_source"] = "candidate"
    df = pd.concat([keep, rec], ignore_index=True, sort=False)
    if "journal" in df.columns:
        df["journal_raw"] = df["journal"]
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
        if "journal_raw" in df.columns:
            df["journal"] = df["journal"].fillna(df["journal_raw"])
            df = df.drop(columns=["journal_raw"])
    # drop mixed helper columns
    for c in list(df.columns):
        if c.endswith("_llm") or c in ("eligible", "category", "reason"):
            df = df.drop(columns=[c], errors="ignore")
    df = df.sort_values(["first_pub_year", "doi", "title"]).reset_index(drop=True)
    df.to_csv(os.path.join(DATA, "corpus.csv"), index=False, encoding="utf-8")

    # excluded log: candidate exclusions + LLM exclusions
    ex0 = pd.read_csv(os.path.join(DATA, "excluded_candidate.csv"), keep_default_na=False)
    ex_llm = drop[["id", "title", "category", "reason"]].copy()
    ex_llm.columns = ["key", "title", "reason_llm", "detail"]
    ex_llm["reason"] = "LLM eligibility screen: " + ex_llm["reason_llm"].astype(str)
    ex_llm = ex_llm[["key", "title", "reason"]]
    ex_all = pd.concat([ex0[["key", "title", "reason"]], ex_llm], ignore_index=True)
    ex_all.to_csv(os.path.join(DATA, "excluded.csv"), index=False, encoding="utf-8")

    n_rule_excl = sum(flow_c[k] for k in flow_c if k.startswith("excluded_"))
    final_n = len(df)
    flow = {
        "records_retrieved": flow_c["records_retrieved"],
        "duplicates_removed": flow_c["duplicates_removed"],
        "unique_records": flow_c["unique_records"],
        "rule_excluded_no_abstract": flow_c["excluded_no_abstract"],
        "rule_excluded_no_sers_term": flow_c["excluded_no_sers_term"],
        "rule_excluded_no_disease_system": flow_c["excluded_no_disease_system"],
        "rule_excluded_food_water_environment": flow_c["excluded_food_water_environment"],
        "rule_excluded_preprint": flow_c["excluded_preprint"],
        "rule_excluded_nonresearch": flow_c["excluded_nonresearch"],
        "rule_excluded_non_sers": flow_c["excluded_non_sers"],
        "rule_excluded_nonhuman_application": flow_c["excluded_nonhuman_application"],
        "rule_excluded_protocol": flow_c["excluded_protocol"],
        "rule_excluded_total": int(n_rule_excl),
        "rule_included_candidate": int(flow_c["included"]),
        "llm_excluded_total": int(n_llm_excl),
        "llm_excluded_by_category": {str(k): int(v) for k, v in llm_counts.items()},
        "recall_screened": int(n_recall_screened),
        "recall_recovered": int(len(rec_rows)),
        "included": int(final_n),
        "check_sum": int(final_n + n_rule_excl - len(rec_rows) + n_llm_excl),
    }
    if flow["check_sum"] != flow["unique_records"]:
        raise SystemExit(f"flow does not reconcile: {flow['check_sum']} != {flow['unique_records']}")
    json.dump(flow, open(os.path.join(DATA, "flow.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)

    manifest = {
        "corpus_csv_sha256": hashlib.sha256(open(os.path.join(DATA, "corpus.csv"), "rb").read()).hexdigest(),
        "n_records": int(final_n),
        "flow": flow,
        "llm_screen_files": [os.path.basename(f) for f in sorted(glob.glob(os.path.join(DATA, "llm_screen", "*_output.json")))],
        "note": "Two-stage screening: deterministic rules -> LLM eligibility adjudication of candidate records -> LLM recall adjudication of cue-positive rule-excluded records.",
    }
    json.dump(manifest, open(os.path.join(DATA, "llm_screening_manifest.json"), "w", encoding="utf-8"),
              indent=2, ensure_ascii=False)
    print(json.dumps(flow, indent=2, ensure_ascii=False))
    print("intent:", df.intent.value_counts().to_dict())
    print("disease:", df.disease_system.value_counts().to_dict())
    print("format:", df.recognition_format.value_counts().to_dict())
    print("screening_source:", df.screening_source.value_counts().to_dict())


if __name__ == "__main__":
    main()
