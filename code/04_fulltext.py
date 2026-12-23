# -*- coding: utf-8 -*-
"""
04_fulltext.py
Full-text validation substudy (fast, incremental).
Random sample of primary SERS studies with open-access full text in PubMed
Central. Retrieves the PMC full text (NCBI efetch; Europe PMC fallback),
detects the same reporting items coded from abstracts, plus additional
analytical/clinical items, at full-text level.

Usage: python 04_fulltext.py --n 150
Outputs: data/fulltext_substudy.csv, data/fulltext_summary.json, data/fulltext_comparison.csv
"""
import argparse
import json
import os
import random
import re
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")
sys.path.insert(0, HERE)
import codebook as CB  # noqa: E402

FT_PATS = {
    "ft_laser_wavelength": re.compile(r"\b(?:532|633|638|785|830|1064|405|488|514|561)\s*nm\b", re.I),
    "ft_power": re.compile(r"\b(?:mW|μW|uW|microwatt|milliwatt)\b", re.I),
    "ft_integration_time": re.compile(r"\b(?:integration time|acquisition time|accumulation time|exposure time)\b", re.I),
    "ft_linear_range": re.compile(r"\b(linear (?:range|dynamic range|relationship)|dynamic range|calibration curve|R2|R²)\b", re.I),
    "ft_substrate": re.compile(r"\b(gold nanoparticles?|silver nanoparticles?|AuNPs?|AgNPs?|nanostructure|nanorod|nanosphere|nanopillar|nanocube|SERS substrate)\b", re.I),
    "ft_data_availability": re.compile(r"\b(data availability|data are available|available (?:on|from) request|supporting information|github|zenodo|figshare)\b", re.I),
    "ft_ethics_approval": re.compile(r"\b(ethic|IRB|institutional review board|informed consent|Helsinki)\b", re.I),
    "ft_sample_size": CB.SAMPLE_SIZE_PAT,
    "ft_metric": CB.METRIC_PAT,
    "ft_lod": CB.LOD_PAT,
    "ft_validation_any": CB.VALID_ANY_PAT,
    "ft_validation_external": CB.VALID_EXTERNAL_PAT,
    "ft_validation_internal": CB.VALID_INTERNAL_PAT,
    "ft_reference_standard": CB.REFSTD_PAT,
    "ft_internal_standard": CB.INTERNAL_STD_PAT,
    "ft_rsd": CB.RSD_PAT,
    "ft_ci": CB.CI_PAT,
    "ft_blinded": CB.BLIND_PAT,
    "ft_preprocessing": CB.PREPROC_PAT,
}


def get(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "sers-review-rebuild/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", errors="ignore")


def fetch_pmc(pmcid):
    pmcid = str(pmcid).strip()
    if not re.fullmatch(r"PMC\d+", pmcid):
        return None
    urls = [
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=" + pmcid + "&retmode=xml",
        "https://www.ebi.ac.uk/europepmc/webservices/rest/" + pmcid + "/fullTextXML",
    ]
    for u in urls:
        try:
            return get(u, timeout=20)
        except Exception:
            time.sleep(1.5)
    return None


def xml_to_text(xml_str):
    try:
        root = ET.fromstring(xml_str)
    except Exception:
        return "", False
    body = root.find(".//body")
    if body is None:
        return "", False
    texts = []
    for elem in body.iter():
        if elem.text:
            texts.append(elem.text)
        if elem.tail:
            texts.append(elem.tail)
    txt = re.sub(r"\s+", " ", " ".join(texts))
    return txt, True


def exact_mcnemar(b, c):
    import math
    n = b + c
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, k) for k in range(0, min(b, c) + 1)) / (2 ** n)
    return min(1.0, 2 * tail)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=150)
    ap.add_argument("--seed", type=int, default=20261220)
    args = ap.parse_args()

    df = pd.read_csv(os.path.join(DATA, "corpus.csv"), dtype={"id": str})
    primary = df[df.intent != "review"].copy()
    pool = primary[primary.pmcid.notna() & (primary.is_open_access.astype(str).str.upper() == "Y")].copy()
    pool = pool.drop_duplicates(subset=["pmcid"])
    print(f"primary={len(primary)}, with PMC OA full text={len(pool)}", flush=True)
    k = min(args.n, len(pool))
    sample = pool.sample(n=k, random_state=args.seed).reset_index(drop=True)
    sample.to_csv(os.path.join(DATA, "fulltext_sample.csv"), index=False)
    print(f"sampled {k} studies", flush=True)

    out_path = os.path.join(DATA, "fulltext_substudy.csv")
    rows = []
    n_ok = 0
    t0 = time.time()
    for i, r in sample.iterrows():
        pmc = str(r["pmcid"]).strip()
        xml = fetch_pmc(pmc)
        txt, ok = ("", False)
        if xml:
            txt, ok = xml_to_text(xml)
        row = {"id": r["id"], "pmcid": pmc, "doi": r["doi"], "year": r["first_pub_year"],
               "journal": r.get("journal_abbrev", ""), "format": r["recognition_format"],
               "fulltext_retrieved": bool(ok and len(txt) > 500), "fulltext_chars": len(txt)}
        if row["fulltext_retrieved"]:
            n_ok += 1
        for key, pat in FT_PATS.items():
            row[key] = bool(pat.search(txt)) if row["fulltext_retrieved"] else None
        rows.append(row)
        if (i + 1) % 10 == 0 or i == 0:
            print(f"  {i+1}/{k} retrieved={n_ok} elapsed={int(time.time()-t0)}s", flush=True)
            pd.DataFrame(rows).to_csv(out_path, index=False)
        time.sleep(0.35)

    ft = pd.DataFrame(rows)
    ft.to_csv(out_path, index=False)
    ok = ft[ft.fulltext_retrieved == True]  # noqa: E712
    summary = {"sampled": int(len(sample)), "retrieved": int(len(ok)),
               "not_retrieved": int(len(ft) - len(ok))}

    pairs = [("metric_reported", "ft_metric"), ("lod_reported", "ft_lod"),
             ("validation_any", "ft_validation_any"), ("validation_external", "ft_validation_external"),
             ("validation_internal", "ft_validation_internal"),
             ("reference_standard", "ft_reference_standard"), ("internal_standard", "ft_internal_standard"),
             ("rsd_reported", "ft_rsd"), ("ci_reported", "ft_ci"), ("blinded", "ft_blinded"),
             ("preprocessing_reported", "ft_preprocessing"), ("sample_size_mentioned", "ft_sample_size")]
    comp = []
    ok_idx = ok.index
    for a_col, f_col in pairs:
        a = sample.loc[ok_idx, a_col].astype(bool)
        f = ok[f_col].astype(bool)
        b = int((~a & f).sum()); c = int((a & ~f).sum())
        comp.append({"item": a_col,
                     "abstract_n": int(a.sum()), "abstract_%": round(a.mean() * 100, 1),
                     "fulltext_n": int(f.sum()), "fulltext_%": round(f.mean() * 100, 1),
                     "both": int((a & f).sum()), "abstract_only": c, "fulltext_only": b,
                     "mcnemar_p": exact_mcnemar(b, c)})
    comp = pd.DataFrame(comp)
    comp.to_csv(os.path.join(DATA, "fulltext_comparison.csv"), index=False)
    summary["comparison"] = comp.to_dict(orient="records")
    summary["ft_items"] = {k2: {"n": int(ok[k2].sum()), "%": round(ok[k2].mean() * 100, 1)}
                           for k2 in FT_PATS if k2 not in (
                               "ft_metric", "ft_lod", "ft_validation_any", "ft_validation_external",
                               "ft_validation_internal",
                               "ft_reference_standard", "ft_internal_standard", "ft_rsd", "ft_ci",
                               "ft_blinded", "ft_preprocessing", "ft_sample_size")}
    for k2 in ["ft_metric", "ft_lod", "ft_validation_any", "ft_validation_external", "ft_sample_size"]:
        summary[k2] = {"n": int(ok[k2].sum()), "%": round(ok[k2].mean() * 100, 1)}
    json.dump(summary, open(os.path.join(DATA, "fulltext_summary.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print(json.dumps({k2: summary[k2] for k2 in ["sampled", "retrieved", "not_retrieved"]}, indent=2), flush=True)
    print(comp.to_string(index=False), flush=True)


if __name__ == "__main__":
    main()
