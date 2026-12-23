# -*- coding: utf-8 -*-
"""
02b_journal_meta.py  (fast: Europe PMC resultType=lite)
Retrieve journal abbreviation and first publication date for included records
using Europe PMC EXT_ID batches (lite result type, fast) and DOI fallback.
Adds columns: journal, journal_abbrev, journal_issn, first_pub_year and saves
data/journal_meta.csv (id-keyed) so that the merge can be reproduced without
re-querying.

Usage: python 02b_journal_meta.py
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")
CORPUS = os.path.join(DATA, "corpus.csv")
OUT = os.path.join(DATA, "journal_meta.csv")


def epmc_query(query, retries=4):
    u = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode(
        {"query": query, "format": "json", "pageSize": "1000", "resultType": "lite"})
    for attempt in range(retries):
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "sers-review-rebuild/1.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:  # noqa
            print("  retry:", e, flush=True)
            time.sleep(3 * (attempt + 1))
    return {"resultList": {"result": []}}


def main():
    df = pd.read_csv(CORPUS, dtype={"id": str, "pmid": str})
    df["pmid_s"] = df["pmid"].fillna("").astype(str).str.replace(r"\.0$", "", regex=True)
    pmids = [p for p in df["pmid_s"].unique() if p and p != "nan"]
    print(f"records={len(df)}, unique PMIDs={len(pmids)}", flush=True)

    meta = {}
    B = 50
    t0 = time.time()
    for i in range(0, len(pmids), B):
        batch = pmids[i:i + B]
        q = " OR ".join(f"EXT_ID:{p}" for p in batch)
        res = epmc_query(q)
        for x in res.get("resultList", {}).get("result", []):
            ji = x.get("journalInfo") or {}
            j = ji.get("journal") or {}
            meta[str(x.get("pmid"))] = {
                "journal": j.get("title") or x.get("journalTitle") or "",
                "journal_abbrev": j.get("medlineAbbreviation") or x.get("journalTitle") or "",
                "journal_issn": j.get("issn") or "",
                "epmc_first_date": x.get("firstPublicationDate"),
            }
        if (i // B) % 10 == 0:
            print(f"  {i+len(batch)}/{len(pmids)} elapsed={int(time.time()-t0)}s", flush=True)
        time.sleep(0.2)

    # fallback for records without PMID: DOI query (lite)
    no_pmid = df[df["pmid_s"] == ""]
    dois = [str(d) for d in no_pmid["doi"].dropna().unique() if str(d).strip()]
    print(f"no-PMID records={len(no_pmid)}, DOIs={len(dois)}", flush=True)
    meta_doi = {}
    for i in range(0, len(dois), 20):
        batch = dois[i:i + 20]
        q = " OR ".join('DOI:"%s"' % d for d in batch)
        res = epmc_query(q)
        for x in res.get("resultList", {}).get("result", []):
            ji = x.get("journalInfo") or {}
            j = ji.get("journal") or {}
            meta_doi[str(x.get("doi") or "").lower()] = {
                "journal": j.get("title") or x.get("journalTitle") or "",
                "journal_abbrev": j.get("medlineAbbreviation") or x.get("journalTitle") or "",
                "journal_issn": j.get("issn") or "",
                "epmc_first_date": x.get("firstPublicationDate"),
            }
        time.sleep(0.2)

    rows = []
    for _, r in df.iterrows():
        m = meta.get(str(r["pmid_s"])) or meta_doi.get(str(r["doi"]).lower()) or {}
        fd = r.get("first_publication_date") or m.get("epmc_first_date")
        fpy = None
        if isinstance(fd, str) and re.match(r"\d{4}", fd):
            fpy = int(fd[:4])
        rows.append({
            "id": str(r["id"]),
            "journal": m.get("journal") or r.get("journal") or "",
            "journal_abbrev": m.get("journal_abbrev") or "",
            "journal_issn": m.get("journal_issn") or "",
            "epmc_first_date": fd,
            "first_pub_year_meta": fpy,
        })
    md = pd.DataFrame(rows).drop_duplicates(subset=["id"])
    md.to_csv(OUT, index=False, encoding="utf-8")
    print("journal_meta saved:", OUT, "| coverage:", int((md.journal != "").sum()), "/", len(md))
    print(md.journal_abbrev.value_counts().head(15).to_string())


if __name__ == "__main__":
    main()
