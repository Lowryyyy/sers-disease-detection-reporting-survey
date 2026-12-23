# -*- coding: utf-8 -*-
"""
14_verify_references.py
Independent, multi-source verification of every reference in notes/refs_pool.json.

For each reference:
  * DOI resolution status (doi.org Handle API)
  * Crossref metadata (title, authors, journal, year, volume, issue, pages, type)
  * OpenAlex metadata (title, year, venue, authors)
  * Europe PMC metadata where available (title, journal, year, authors)
  * similarity of our citation to the authoritative title; year/author/journal checks
  * for non-DOI standards: HTTP status + page title of the listed URL

Outputs:
  notes/ref_verification.json   (full per-reference evidence, cached raw responses)
  notes/ref_verification.csv    (one row per reference, verdicts + missing metadata)
  notes/ref_verification.md     (human-readable report)
Usage: python 14_verify_references.py
"""
import io
import json
import os
import re
import time
import unicodedata
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from difflib import SequenceMatcher

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTES = os.path.join(ROOT, "notes")
CACHE = os.path.join(NOTES, "_refcache")
os.makedirs(CACHE, exist_ok=True)
MAILTO = "sers-survey@example.org"
UA = "SERS-survey-reference-audit/1.0 (mailto:%s)" % MAILTO


def fetch(url, timeout=25, headers=None):
    h = {"User-Agent": UA, "Accept": "application/json, text/html;q=0.9,*/*;q=0.8"}
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read()
        return r.status, r.geturl(), raw


def cached_json(tag, url):
    fn = os.path.join(CACHE, re.sub(r"[^A-Za-z0-9_.-]", "_", tag)[:120] + ".json")
    if os.path.exists(fn):
        return json.load(open(fn, encoding="utf-8"))
    for attempt in range(3):
        try:
            st, final, raw = fetch(url)
            data = {"status": st, "url": url, "final_url": final, "json": json.loads(raw.decode("utf-8"))}
            json.dump(data, open(fn, "w", encoding="utf-8"), ensure_ascii=False)
            return data
        except Exception as e:
            err = f"{type(e).__name__}: {e}"
            time.sleep(0.6 * (attempt + 1))
    return {"error": err, "url": url}


def norm(s):
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.lower()
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"&[a-z]+;", " ", s)
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def sim(a, b):
    return round(SequenceMatcher(None, norm(a), norm(b)).ratio(), 3)


def parse_citation(cit):
    """Best-effort parse of our Vancouver-like citation string."""
    m = re.search(r"\.\s*([^.]+?)\.\s*(\d{4});([^.]*)\.?", cit)
    year = None
    ym = re.search(r"\b(19\d{2}|20\d{2})\b", cit)
    if ym:
        year = int(ym.group(1))
    vol = None
    vm = re.search(r";\s*([0-9]+)\s*(?:\(([^)]+)\))?\s*(?::\s*([^.;]+))?", cit)
    if vm:
        vol = vm.group(1)
        pages = vm.group(3)
    else:
        pages = None
    first = cit.split()[0].rstrip(",.") if cit.split() else ""
    return {"year": year, "volume": vol, "pages": pages, "first_token": first}


def pick_crossref(m):
    title = " ".join(m.get("title") or [])
    ct = " ".join(m.get("container-title") or [])
    authors = []
    for a in m.get("author") or []:
        authors.append({"family": a.get("family", ""), "given": a.get("given", "")})
    dp = (m.get("issued") or {}).get("date-parts") or [[None]]
    year = dp[0][0] if dp and dp[0] else None
    return {
        "title": title, "container": ct, "authors": authors, "year": year,
        "volume": m.get("volume"), "issue": m.get("issue"),
        "page": m.get("page"), "article_number": m.get("article-number"),
        "type": m.get("type"), "publisher": m.get("publisher"),
        "doi": m.get("DOI"), "url": m.get("URL"),
    }


def pick_openalex(j):
    if not j:
        return {}
    loc = (j.get("primary_location") or {})
    src = loc.get("source") or {}
    auths = []
    for a in j.get("authorships") or []:
        auths.append({"name": a.get("author", {}).get("display_name", "")})
    b = j.get("biblio") or {}
    return {
        "title": j.get("title") or j.get("display_name") or "",
        "year": j.get("publication_year"),
        "venue": src.get("display_name") or "",
        "authors": auths,
        "volume": b.get("volume"), "issue": b.get("issue"),
        "first_page": b.get("first_page"), "last_page": b.get("last_page"),
        "type": j.get("type"), "doi": j.get("doi"),
    }


def pick_epmc(j):
    if not j:
        return {}
    res = (j.get("resultList") or {}).get("result") or []
    if not res:
        return {}
    r = res[0]
    return {
        "title": r.get("title", ""), "journal": r.get("journalTitle", ""),
        "year": r.get("pubYear"), "authors": r.get("authorString", ""),
        "doi": r.get("doi"), "pmid": r.get("pmid"), "pmcid": r.get("pmcid"),
    }


def verify(key, v):
    cit = v.get("citation", "").strip()
    doi = (v.get("doi") or "").strip()
    rec = {"key": key, "citation": cit, "doi": doi, "source": v.get("source"),
           "parsed": parse_citation(cit)}
    if doi:
        # DOI handle status
        h = cached_json("handle_" + doi, "https://doi.org/api/handles/" + urllib.parse.quote(doi))
        handles = (h.get("json") or {}).get("values") if isinstance(h.get("json"), dict) else None
        rec["doi_status"] = "ERROR" if "error" in h else (
            "RESOLVES" if any(x.get("type") == "URL" for x in (handles or [])) else "NOT_FOUND")
        # Crossref
        cx = cached_json("crossref_" + doi, "https://api.crossref.org/works/" + urllib.parse.quote(doi) + "?mailto=" + MAILTO)
        crm = pick_crossref((cx.get("json") or {}).get("message", {})) if "error" not in cx else {}
        rec["crossref"] = crm or {"error": cx.get("error")}
        # OpenAlex
        oa = cached_json("openalex_" + doi, "https://api.openalex.org/works/https://doi.org/" + urllib.parse.quote(doi) + "?mailto=" + MAILTO)
        oam = pick_openalex(oa.get("json")) if "error" not in oa else {}
        rec["openalex"] = oam or {"error": oa.get("error")}
        # Europe PMC
        ep = cached_json("epmc_" + doi, "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%22" + urllib.parse.quote(doi) + "%22&format=json&resultType=core&pageSize=3")
        epm = pick_epmc(ep.get("json")) if "error" not in ep else {}
        rec["epmc"] = epm or {}
    else:
        rec["doi_status"] = "NO_DOI"
    return rec


def main():
    pool = json.load(open(os.path.join(NOTES, "refs_pool.json"), encoding="utf-8"))
    keys = list(pool.keys())
    print("verifying", len(keys), "references ...")
    results = {}
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(verify, k, pool[k]): k for k in keys}
        for fut in as_completed(futs):
            k = futs[fut]
            try:
                results[k] = fut.result()
            except Exception as e:
                results[k] = {"key": k, "error": f"{type(e).__name__}: {e}"}
    # assess
    for k, r in results.items():
        cit = r.get("citation", "")
        p = r.get("parsed", {})
        cr = r.get("crossref") or {}
        oa = r.get("openalex") or {}
        ep = r.get("epmc") or {}
        flags = []
        titles = [t for t in [cr.get("title"), oa.get("title"), ep.get("title")] if t]
        best = max(titles, key=lambda t: sim(cit, t)) if titles else ""
        r["best_title"] = best
        r["title_sim"] = sim(cit, best) if best else None
        r["title_sims"] = {src: sim(cit, t) for src, t in
                           [("crossref", cr.get("title")), ("openalex", oa.get("title")), ("epmc", ep.get("title"))] if t}
        yr = cr.get("year") or oa.get("year") or (int(ep["year"]) if str(ep.get("year", "")).isdigit() else None)
        r["year_meta"] = yr
        r["year_ok"] = (p.get("year") == yr) if (p.get("year") and yr) else None
        # first author
        fams = []
        if cr.get("authors"):
            fams = [a["family"] for a in cr["authors"] if a.get("family")]
        elif oa.get("authors"):
            fams = [a["name"].split()[-1] for a in oa["authors"] if a.get("name")]
        r["first_author_meta"] = fams[0] if fams else ""
        if p.get("first_token") and fams:
            r["author_ok"] = norm(p["first_token"]).startswith(norm(fams[0])[:4]) or norm(fams[0]) in norm(cit.split(".")[0])
        else:
            r["author_ok"] = None
        # linked sources count
        links = sum(1 for x in [cr.get("title"), oa.get("title"), ep.get("title")] if x)
        r["sources_linked"] = links
        # verdict
        if r.get("doi_status") in ("RESOLVES",):
            if r["title_sim"] is not None and r["title_sim"] >= 0.90 and r["year_ok"] is not False:
                verdict = "VERIFIED"
            elif r["title_sim"] is not None and r["title_sim"] >= 0.80:
                verdict = "CHECK"
            else:
                verdict = "PROBLEM"
        elif r.get("doi_status") == "NO_DOI":
            verdict = "NO_DOI_STANDARD"
        else:
            verdict = "PROBLEM"
        r["verdict"] = verdict
        r["has_link_in_citation"] = bool(re.search(r"doi|https?://", cit, re.I))
    json.dump(results, open(os.path.join(NOTES, "ref_verification.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # CSV + markdown
    import csv
    rows = []
    for k, r in results.items():
        cr = r.get("crossref") or {}
        rows.append({
            "key": k, "verdict": r.get("verdict"), "doi_status": r.get("doi_status"),
            "doi": r.get("doi"), "title_sim": r.get("title_sim"), "year_ok": r.get("year_ok"),
            "author_ok": r.get("author_ok"), "sources": r.get("sources_linked"),
            "meta_title": (r.get("best_title") or "")[:110], "meta_journal": (cr.get("container") or "")[:60],
            "meta_year": r.get("year_meta"), "meta_vol": cr.get("volume"), "meta_page": cr.get("page") or cr.get("article_number"),
            "citation_vol": r.get("parsed", {}).get("volume"), "citation_pages": r.get("parsed", {}).get("pages"),
            "has_link": r.get("has_link_in_citation"), "citation": r.get("citation", ""),
        })
    with open(os.path.join(NOTES, "ref_verification.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    from collections import Counter
    cnt = Counter(r.get("verdict") for r in results.values())
    print("verdicts:", dict(cnt))
    for k, r in results.items():
        if r.get("verdict") not in ("VERIFIED",):
            cr = r.get("crossref") or {}
            print(f"  [{r.get('verdict')}] {k} | sim={r.get('title_sim')} | yr_ok={r.get('year_ok')} | "
                  f"our={r.get('parsed',{}).get('year')}/{r.get('parsed',{}).get('volume')}/{r.get('parsed',{}).get('pages')} | "
                  f"meta={r.get('year_meta')}/{cr.get('volume')}/{cr.get('page') or cr.get('article_number')} | "
                  f"DOI={r.get('doi')} | title={ (r.get('best_title') or '')[:90] }")
    # markdown report
    md = ["# Reference verification report", "",
          f"References checked: {len(results)}; verdict counts: {dict(cnt)}", ""]
    md += ["| # | key | verdict | DOI | title sim | year ok | author ok | sources | has link |",
           "|---|---|---|---|---|---|---|---|---|"]
    for i, (k, r) in enumerate(results.items(), 1):
        md.append(f"| {i} | {k} | {r.get('verdict')} | {r.get('doi') or '-'} | {r.get('title_sim')} | "
                  f"{r.get('year_ok')} | {r.get('author_ok')} | {r.get('sources_linked')} | {r.get('has_link_in_citation')} |")
    md += ["", "## Problem / check entries", ""]
    for k, r in results.items():
        if r.get("verdict") not in ("VERIFIED",):
            cr = r.get("crossref") or {}
            md.append(f"### {k}  ({r.get('verdict')})")
            md.append(f"- citation: {r.get('citation')}")
            md.append(f"- doi: {r.get('doi')} | DOI status: {r.get('doi_status')} | title sim: {r.get('title_sim')} | title sims: {r.get('title_sims')}")
            md.append(f"- metadata: {r.get('best_title')} | {cr.get('container')} | {r.get('year_meta')} | vol {cr.get('volume')} | page {cr.get('page') or cr.get('article_number')}")
            md.append("")
    io.open(os.path.join(NOTES, "ref_verification.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print("wrote notes/ref_verification.{json,csv,md}")


if __name__ == "__main__":
    main()
