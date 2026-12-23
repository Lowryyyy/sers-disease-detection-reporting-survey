# -*- coding: utf-8 -*-
"""
build_refs_pool.py
Build a consolidated reference pool (key -> formatted citation + DOI) from:
  1) the 58 references of the previous manuscript draft (final_critical.md),
  2) notes/refs_core.json (19 verified standards/quantitative SERS refs),
  3) notes/refs_recent.md JSON block (24 verified recent SERS refs).
Outputs notes/refs_pool.json and prints duplicates/keys.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
NOTES = os.path.join(ROOT, "notes")
OLD = r"D:\harness\_review_work\final_critical.md"


def slug(authors, year):
    a = str(authors or "").split(",")[0].strip()
    a = re.sub(r"[^A-Za-z]", "", a).lower()
    y = re.search(r"(19|20)\d{2}", str(year or ""))
    return a + (y.group(0) if y else "")


def clean_doi(d):
    d = str(d or "").strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d


def norm(s):
    return re.sub(r"\s+", " ", str(s or "")).strip()


def main():
    pool = {}       # key -> dict
    doi2key = {}
    collisions = []

    # ---- 1) old refs ----
    s = open(OLD, encoding="utf-8").read()
    refs_part = s.split("## References")[1].split("## Figure legends")[0]
    for m in re.finditer(r"^\[(\d+)\]\s+(.*)$", refs_part, re.M):
        txt = norm(m.group(2))
        dm = re.search(r"doi:(.+?)\.?$", txt, re.I)
        doi = clean_doi(dm.group(1)) if dm else ""
        cit = re.sub(r"\s*doi:.*$", "", txt, flags=re.I).rstrip(".")
        if doi:
            cit = cit if cit.endswith(".") else cit + "."
        yr = re.search(r"(19|20)\d{2}", txt)
        key = slug(txt.split(".")[0], yr.group(0) if yr else "0000")
        base = key
        i = 2
        while key in pool:
            key = base + chr(96 + i); i += 1
            if i > 26:
                key = base + str(i); break
        pool[key] = {"key": key, "source": "old", "citation": cit, "doi": doi,
                     "old_num": int(m.group(1))}
        if doi:
            doi2key[doi] = key

    # ---- 2) core refs ----
    core = json.load(open(os.path.join(NOTES, "refs_core.json"), encoding="utf-8"))
    for x in core:
        doi = clean_doi(x.get("doi"))
        if doi and doi in doi2key:
            pool[doi2key[doi]].setdefault("groups", []).append("core:" + str(x.get("key")))
            continue
        authors = x.get("authors") or ""
        title = norm(x.get("title"))
        journal = norm(x.get("journal"))
        year = x.get("year")
        vol = str(x.get("volume") or "")
        iss = str(x.get("issue") or "")
        pages = str(x.get("pages") or x.get("article_number") or x.get("pages_or_article") or "")
        if x.get("official_citation"):
            cit = norm(x["official_citation"])
            if doi:
                cit = cit.rstrip(".") + ". doi:" + x["doi"]
        else:
            vi = vol + (("(" + iss + ")") if iss else "")
            cit = f"{authors} {title}. {journal}. {year}"
            if vi:
                cit += f";{vi}"
            if pages:
                cit += f":{pages}"
            cit += "."
            if doi:
                cit += " doi:" + x["doi"]
            elif x.get("url"):
                cit += " " + x["url"]
        key = slug(authors, year)
        if key in pool:
            key = key + "b"
        pool[key] = {"key": key, "source": "core", "citation": cit, "doi": doi,
                     "core_key": x.get("key"), "note": x.get("note")}
        if doi:
            doi2key[doi] = key

    # ---- 3) recent refs ----
    md = open(os.path.join(NOTES, "refs_recent.md"), encoding="utf-8").read()
    blocks = re.findall(r"```json\s*(\{.*?\})\s*```", md, re.S)
    recs = []
    if blocks:
        try:
            obj = json.loads(blocks[-1])
            recs = obj.get("references") or obj.get("records") or []
        except Exception as e:
            print("recent JSON parse failed:", e)
    print("recent records:", len(recs))
    for x in recs:
        doi = clean_doi(x.get("doi"))
        if doi and doi in doi2key:
            pool[doi2key[doi]].setdefault("groups", []).append("recent:" + str(x.get("key")))
            continue
        cit = norm(x.get("citation"))
        cit = re.sub(r"\s*DOI:\s*", " doi:", cit)
        cit = re.sub(r"doi:\s*", "doi:", cit)
        if cit and not cit.endswith("."):
            cit += "."
        key = slug(x.get("authors_short") or x.get("authors"), x.get("year"))
        if key in pool:
            key = key + "b"
        pool[key] = {"key": key, "source": "recent", "citation": cit, "doi": doi,
                     "rec_key": x.get("key"), "note": x.get("description")}
        if doi:
            doi2key[doi] = key

    json.dump(pool, open(os.path.join(NOTES, "refs_pool.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("pool size:", len(pool))
    print("keys:", ", ".join(sorted(pool)[:10]), "...")
    print("dup groups:")
    for k, v in pool.items():
        if v.get("groups"):
            print("  ", k, v.get("groups"))
    print("multi-key:", [c for c in collisions])


if __name__ == "__main__":
    main()
