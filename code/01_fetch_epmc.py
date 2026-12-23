# -*- coding: utf-8 -*-
"""
01_fetch_epmc.py
Fetch all Europe PMC records with SERS-related title/abstract terms,
published 2023-01-01 to 2026-11-30. Resumable: existing DOIs/IDs in the
output JSONL are skipped. Saves raw records to JSONL.

Usage: python 01_fetch_epmc.py [--out DIR]
"""
import argparse
import json
import os
import sys
import time
import urllib.parse
import urllib.request

BASE = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
QUERY = (
    '(TITLE_ABS:"SERS" OR TITLE_ABS:"surface-enhanced Raman" OR '
    'TITLE_ABS:"surface enhanced Raman" OR TITLE_ABS:"surface-enhanced Raman scattering") '
    'AND (FIRST_PDATE:[2023-01-01 TO 2026-11-30])'
)
FIELDS = [
    "id", "source", "pmid", "pmcid", "doi", "title", "authorString",
    "journalTitle", "journalIssn", "pubYear", "firstPublicationDate",
    "abstractText", "pubTypeList", "isOpenAccess", "inEPMC", "hasPDF",
    "citedByCount", "keywordList",
]


def fetch_page(query, cursor, page_size=500):
    params = {
        "query": query,
        "format": "json",
        "pageSize": str(page_size),
        "cursorMark": cursor,
        "resultType": "core",
    }
    url = BASE + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "sers-review-rebuild/1.0"})
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:  # noqa
            print(f"  retry {attempt+1}: {e}", flush=True)
            time.sleep(6 * (attempt + 1))
    raise RuntimeError("Europe PMC request failed after retries")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "data"))
    ap.add_argument("--query", default=QUERY)
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)

    raw_path = os.path.join(args.out, "raw_epmc_records.jsonl")
    seen = set()
    n_existing = 0
    if os.path.exists(raw_path):
        with open(raw_path, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    r = json.loads(line)
                    key = r.get("doi") or r.get("pmid") or r.get("id")
                    seen.add(key)
                    n_existing += 1
                except Exception:
                    pass
    print(f"existing records: {n_existing}", flush=True)

    cursor = "*"
    total = None
    n_new = 0
    with open(raw_path, "a", encoding="utf-8") as f:
        while True:
            data = fetch_page(args.query, cursor)
            hit = int(data.get("hitCount", 0))
            if total is None:
                total = hit
                print(f"hitCount = {total}", flush=True)
            res = data.get("resultList", {}).get("result", [])
            for r in res:
                key = r.get("doi") or r.get("pmid") or r.get("id")
                if key in seen:
                    continue
                seen.add(key)
                rec = {k: r.get(k) for k in FIELDS}
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                n_new += 1
            f.flush()
            next_cursor = data.get("nextCursorMark")
            print(f"  page done; new={n_new} total_seen={len(seen)}/{total}", flush=True)
            if not next_cursor or next_cursor == cursor or len(seen) >= total:
                break
            cursor = next_cursor
            time.sleep(1.0)
    print(f"done: new={n_new}, total={len(seen)} -> {raw_path}", flush=True)


if __name__ == "__main__":
    main()
