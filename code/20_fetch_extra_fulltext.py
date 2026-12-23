# -*- coding: utf-8 -*-
"""
20_fetch_extra_fulltext.py
Complete the open-access full-text census: retrieve the few OA primary studies not in the
initial 331-record fulltext run (i.e., added by final recall + one initial failure), append
to fulltext_substudy.csv, and recompute the paired abstract/full-text comparison and summary.
"""
import json
import os
import sys
import time

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import importlib.util
spec = importlib.util.spec_from_file_location("ft04", os.path.join(HERE, "04_fulltext.py"))
ft04 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ft04)

ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")


def main():
    df = pd.read_csv(os.path.join(DATA, "corpus.csv"), dtype={"id": str})
    primary = df[df.intent != "review"].copy()
    pool = primary[primary.pmcid.notna() & (primary.is_open_access.astype(str).str.upper() == "Y")].copy()
    pool = pool.drop_duplicates(subset=["pmcid"]).reset_index(drop=True)
    sub = pd.read_csv(os.path.join(DATA, "fulltext_substudy.csv"), dtype={"id": str})
    have_ok = set(sub[sub.fulltext_retrieved == True]["pmcid"].astype(str))  # noqa: E712
    todo = pool[~pool.pmcid.astype(str).isin(have_ok)]
    print("OA pool:", len(pool), "| retrieved so far:", len(have_ok), "| extra to fetch:", len(todo), flush=True)
    rows = []
    for _, r in todo.iterrows():
        pmc = str(r["pmcid"]).strip()
        xml = ft04.fetch_pmc(pmc)
        txt, ok = ("", False)
        if xml:
            txt, ok = ft04.xml_to_text(xml)
        row = {"id": r["id"], "pmcid": pmc, "doi": r["doi"], "year": r["first_pub_year"],
               "journal": r.get("journal_abbrev", ""), "format": r["recognition_format"],
               "fulltext_retrieved": bool(ok and len(txt) > 500), "fulltext_chars": len(txt)}
        for key, pat in ft04.FT_PATS.items():
            row[key] = bool(pat.search(txt)) if row["fulltext_retrieved"] else None
        rows.append(row)
        print("  ", pmc, "retrieved" if row["fulltext_retrieved"] else "FAILED", flush=True)
        time.sleep(0.4)
    if rows:
        sub = pd.concat([sub, pd.DataFrame(rows)], ignore_index=True)
    sub.to_csv(os.path.join(DATA, "fulltext_substudy.csv"), index=False)
    pool.to_csv(os.path.join(DATA, "fulltext_sample.csv"), index=False)
    ok = sub[sub.fulltext_retrieved == True]  # noqa: E712
    sample = pool.set_index("id")
    ok = ok[ok.id.isin(sample.index)]
    pairs = [("metric_reported", "ft_metric"), ("lod_reported", "ft_lod"),
             ("validation_any", "ft_validation_any"), ("validation_external", "ft_validation_external"),
             ("validation_internal", "ft_validation_internal"),
             ("reference_standard", "ft_reference_standard"), ("internal_standard", "ft_internal_standard"),
             ("rsd_reported", "ft_rsd"), ("ci_reported", "ft_ci"), ("blinded", "ft_blinded"),
             ("preprocessing_reported", "ft_preprocessing"), ("sample_size_mentioned", "ft_sample_size")]
    comp = []
    for a_col, f_col in pairs:
        a = sample.loc[ok["id"].tolist(), a_col].astype(bool).reset_index(drop=True)
        f = ok[f_col].astype(bool).reset_index(drop=True)
        b = int((~a & f).sum()); c = int((a & ~f).sum())
        comp.append({"item": a_col, "abstract_n": int(a.sum()), "abstract_%": round(a.mean() * 100, 1),
                     "fulltext_n": int(f.sum()), "fulltext_%": round(f.mean() * 100, 1),
                     "both": int((a & f).sum()), "abstract_only": c, "fulltext_only": b,
                     "mcnemar_p": ft04.exact_mcnemar(b, c)})
    comp = pd.DataFrame(comp)
    comp.to_csv(os.path.join(DATA, "fulltext_comparison.csv"), index=False)
    summary = {"sampled": int(len(pool)), "retrieved": int(len(ok)),
               "not_retrieved": int(len(pool) - len(ok))}
    summary["comparison"] = comp.to_dict(orient="records")
    summary["ft_items"] = {k2: {"n": int(ok[k2].sum()), "%": round(ok[k2].mean() * 100, 1)}
                           for k2 in ft04.FT_PATS if k2 not in (
                               "ft_metric", "ft_lod", "ft_validation_any", "ft_validation_external",
                               "ft_validation_internal",
                               "ft_reference_standard", "ft_internal_standard", "ft_rsd", "ft_ci",
                               "ft_blinded", "ft_preprocessing", "ft_sample_size")}
    for k2 in ["ft_metric", "ft_lod", "ft_validation_any", "ft_validation_external", "ft_sample_size"]:
        summary[k2] = {"n": int(ok[k2].sum()), "%": round(ok[k2].mean() * 100, 1)}
    json.dump(summary, open(os.path.join(DATA, "fulltext_summary.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print(json.dumps({k2: summary[k2] for k2 in ["sampled", "retrieved", "not_retrieved"]}, indent=2))
    print(comp.to_string(index=False))


if __name__ == "__main__":
    main()
