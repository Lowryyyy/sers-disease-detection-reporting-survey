# -*- coding: utf-8 -*-
"""
17_extended_analyses.py (final corpus)
Extended analyses for the final corpus:
  * Wilson 95% CIs for key proportions (format, reporting items, cascade, external, full text)
  * reporting completeness score (0-12) from abstract and full text, by format/intent
  * coder-based format sensitivity (fresh double-coding sample, coders E/F)
  * earlier independent coding round (coders C/D on 108 candidate records) restricted to final corpus
  * screening validation: pre-adjudication audit vs LLM screening, final corpus audit, exclusion audit
Outputs: data/extended_analyses.json, notes/extended_analyses.md
"""
import io
import json
import math
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")
NOTES = os.path.join(ROOT, "notes")

REPORT_COLS = ["metric_reported", "lod_reported", "validation_any", "validation_external",
               "validation_internal", "reference_standard", "internal_standard",
               "rsd_reported", "blinded", "ci_reported", "preprocessing_reported",
               "sample_size_mentioned"]
FORMATS = ["labeled", "label-free", "mixed", "undetermined"]


def wilson(k, n, z=1.959963984540054):
    if n == 0:
        return [None, None]
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return [round(max(0.0, centre - half) * 100, 1), round(min(1.0, centre + half) * 100, 1)]


def kappa(a, b):
    cats = sorted(set(a) | set(b))
    n = len(a)
    po = sum(1 for x, y in zip(a, b) if x == y) / n
    pe = sum((sum(1 for x in a if x == c) / n) * (sum(1 for y in b if y == c) / n) for c in cats)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def main():
    C = pd.read_csv(os.path.join(DATA, "corpus.csv"), keep_default_na=False, dtype={"id": str})
    C["id"] = C["id"].astype(str)
    P = C[C.intent != "review"].copy()
    diag = P[P.intent == "diagnostic"].copy()
    summ = json.load(open(os.path.join(DATA, "analysis_summary.json"), encoding="utf-8"))
    flow = json.load(open(os.path.join(DATA, "flow.json"), encoding="utf-8"))
    out = {}

    def props(df, cols):
        r = {}
        for c in cols:
            k = int(df[c].astype(bool).sum())
            r[c] = {"k": k, "n": int(len(df)), "pct": round(k / len(df) * 100, 1), "ci95": wilson(k, len(df))}
        return r

    out["format_shares_primary"] = {}
    for f in FORMATS:
        k = int((P.recognition_format == f).sum())
        out["format_shares_primary"][f] = {"k": k, "n": int(len(P)), "pct": round(k / len(P) * 100, 1),
                                           "ci95": wilson(k, len(P))}
    out["reporting_primary"] = props(P, REPORT_COLS)
    out["reporting_diagnostic"] = props(diag, REPORT_COLS)
    ck = int(P.clinical_specimen.astype(bool).sum())
    out["clinical_specimen"] = {"k": ck, "n": len(P), "pct": round(ck / len(P) * 100, 1), "ci95": wilson(ck, len(P))}
    sr = json.load(open(os.path.join(DATA, "screening_review.json"), encoding="utf-8"))
    casc_excl = set(sr.get("cascade_manual_exclude", []))
    base = diag[~diag.id.isin(casc_excl)].copy()
    s1 = base; s2 = s1[s1.clinical_specimen.astype(bool)]; s3 = s2[s2.metric_reported.astype(bool)]
    s4 = s3[s3.reference_standard.astype(bool)]; s5 = s4[s4.validation_any.astype(bool)]
    cascade = []
    for nm, s in [("base", s1), ("clinical", s2), ("metric", s3), ("reference", s4), ("validation", s5)]:
        cascade.append({"stage": nm, "k": len(s), "n": len(s1), "pct_of_base": round(len(s) / len(s1) * 100, 1),
                        "ci95": wilson(len(s), len(s1))})
    out["cascade"] = cascade
    ext_excl = set(sr.get("external_validation_manual_exclude", []))
    ext = diag[diag.validation_external.astype(bool) & ~diag.id.isin(ext_excl)]
    out["external_validation"] = {"k": len(ext), "n": len(diag), "pct": round(len(ext) / len(diag) * 100, 1),
                                  "ci95": wilson(len(ext), len(diag))}

    # full text
    ft = pd.read_csv(os.path.join(DATA, "fulltext_comparison.csv"))
    fts = json.load(open(os.path.join(DATA, "fulltext_summary.json"), encoding="utf-8"))
    n = int(fts["retrieved"])
    rows_ft = []
    for _, r in ft.iterrows():
        a, f = int(r["abstract_n"]), int(r["fulltext_n"])
        rows_ft.append({"item": r["item"], "abstract": {"k": a, "pct": round(a / n * 100, 1), "ci95": wilson(a, n)},
                        "fulltext": {"k": f, "pct": round(f / n * 100, 1), "ci95": wilson(f, n)},
                        "diff_pp": round((f - a) / n * 100, 1), "mcnemar_p": float(r["mcnemar_p"])})
    out["fulltext"] = {"n_retrieved": n, "n_sampled": int(fts["sampled"]), "rows": rows_ft}

    # reporting completeness score
    P["score_abstract"] = P[REPORT_COLS].astype(bool).sum(axis=1)
    score = {"overall": {"n": int(len(P)), "mean": round(P.score_abstract.mean(), 2), "sd": round(P.score_abstract.std(), 2),
                         "median": float(P.score_abstract.median()),
                         "q1": float(P.score_abstract.quantile(0.25)), "q3": float(P.score_abstract.quantile(0.75)),
                         "dist": {str(k): int(v) for k, v in P.score_abstract.value_counts().sort_index().items()}},
             "by_format": {}, "by_intent": {}}
    for f in FORMATS:
        s = P[P.recognition_format == f]
        score["by_format"][f] = {"n": int(len(s)), "mean": round(s.score_abstract.mean(), 2),
                                 "median": float(s.score_abstract.median()),
                                 "q1": float(s.score_abstract.quantile(0.25)), "q3": float(s.score_abstract.quantile(0.75))}
    for it in ["diagnostic", "other"]:
        s = P[P.intent == it]
        score["by_intent"][it] = {"n": int(len(s)), "mean": round(s.score_abstract.mean(), 2),
                                  "median": float(s.score_abstract.median()),
                                  "q1": float(s.score_abstract.quantile(0.25)), "q3": float(s.score_abstract.quantile(0.75))}
    fs = pd.read_csv(os.path.join(DATA, "fulltext_substudy.csv"))
    fs["id"] = fs["id"].astype(str)
    ok = fs[fs.fulltext_retrieved == True].copy()  # noqa: E712
    ft_cols = ["ft_metric", "ft_lod", "ft_validation_any", "ft_validation_external", "ft_validation_internal",
               "ft_reference_standard", "ft_internal_standard", "ft_rsd", "ft_ci", "ft_blinded",
               "ft_preprocessing", "ft_sample_size"]
    ft_cols = [c for c in ft_cols if c in ok.columns]
    ok["score_ft"] = ok[ft_cols].astype(bool).sum(axis=1)
    score["fulltext"] = {"n": int(len(ok)), "n_items": len(ft_cols), "mean": round(ok.score_ft.mean(), 2),
                         "sd": round(ok.score_ft.std(), 2), "median": float(ok.score_ft.median()),
                         "q1": float(ok.score_ft.quantile(0.25)), "q3": float(ok.score_ft.quantile(0.75))}
    ab_map = {"ft_metric": "metric_reported", "ft_lod": "lod_reported", "ft_validation_any": "validation_any",
              "ft_validation_external": "validation_external", "ft_validation_internal": "validation_internal",
              "ft_reference_standard": "reference_standard", "ft_internal_standard": "internal_standard",
              "ft_rsd": "rsd_reported", "ft_ci": "ci_reported", "ft_blinded": "blinded",
              "ft_preprocessing": "preprocessing_reported", "ft_sample_size": "sample_size_mentioned"}
    common = [c for c in ft_cols if c in ab_map and ab_map[c] in ok.columns]
    ok = ok.merge(C[["id"] + [ab_map[c] for c in ft_cols if ab_map[c] in C.columns]], on="id", how="left")
    common = [c for c in ft_cols if c in ab_map and ab_map[c] in ok.columns]
    ok["score_abs"] = ok[[ab_map[c] for c in common]].astype(bool).sum(axis=1)
    score["fulltext"]["paired_abstract"] = {"n_items": len(common), "mean": round(ok.score_abs.mean(), 2),
                                            "median": float(ok.score_abs.median())}
    out["reporting_score"] = score

    # reliability fresh (E/F) summary
    rp = os.path.join(DATA, "reliability_fresh.json")
    if os.path.exists(rp):
        rel = json.load(open(rp, encoding="utf-8"))
        out["reliability_fresh"] = {"n": rel["n"], "agreement": rel["agreement"], "calibration": rel["calibration"],
                                    "coder_based_format": rel["coder_based_format"], "coder_rates": rel["coder_rates"]}

    # earlier independent coding round (C/D) restricted to final corpus
    cp, dp = os.path.join(DATA, "coding_C_expanded.json"), os.path.join(DATA, "coding_D_expanded.json")
    if os.path.exists(cp) and os.path.exists(dp):
        Cc = pd.DataFrame(json.load(open(cp, encoding="utf-8"))); Dd = pd.DataFrame(json.load(open(dp, encoding="utf-8")))
        Cc["id"] = Cc["id"].astype(str); Dd["id"] = Dd["id"].astype(str)
        sub = C.set_index("id")
        keep_ids = [i for i in Cc.id if i in sub.index]
        cc = Cc[Cc.id.isin(keep_ids)].set_index("id"); dd = Dd[Dd.id.isin(keep_ids)].set_index("id")
        cc = cc.loc[keep_ids]; dd = dd.loc[keep_ids]
        rr = sub.loc[keep_ids]
        er = []
        for it in REPORT_COLS + ["clinical_specimen"]:
            a = cc[it].astype(bool).astype(int).tolist(); b = dd[it].astype(bool).astype(int).tolist()
            r = rr[it].astype(bool).astype(int).tolist()
            er.append({"item": it, "n": len(keep_ids), "k_CD": round(kappa(a, b), 3),
                       "agree_CD_%": round(sum(x == y for x, y in zip(a, b)) / len(a) * 100, 1),
                       "k_rule_C": round(kappa(r, a), 3), "k_rule_D": round(kappa(r, b), 3),
                       "coderC_%": round(sum(a) / len(a) * 100, 1), "coderD_%": round(sum(b) / len(b) * 100, 1)})
        out["earlier_round_CD"] = {"n": len(keep_ids), "items": er}

    # screening validation
    def audit(fn):
        p = os.path.join(NOTES, fn)
        if not os.path.exists(p):
            return None
        d = json.load(open(p, encoding="utf-8"))
        return pd.DataFrame(d if isinstance(d, list) else d.get("results", []))

    aud = {}
    a1 = audit("audit_included_verdicts.json")
    ids_final = set(C.id.astype(str))
    if a1 is not None:
        a1["id"] = a1["id"].astype(str)
        n1 = len(a1); bad1 = int((~a1.eligible.astype(bool)).sum())
        in_final = a1.id.isin(ids_final)
        aud["pre_adjudication_included"] = {
            "n": n1, "ineligible": bad1, "ineligible_%": round(bad1 / n1 * 100, 1),
            "ineligible_retained_in_final": int((~a1.eligible.astype(bool) & in_final).sum()),
            "eligible_retained_in_final": int((a1.eligible.astype(bool) & in_final).sum()),
            "eligible_in_audit": int(a1.eligible.astype(bool).sum())}
    a2i = audit("audit2_included_verdicts.json")
    if a2i is not None:
        n2 = len(a2i); bad2 = int((~a2i.eligible.astype(bool)).sum())
        aud["final_included"] = {"n": n2, "ineligible": bad2, "ineligible_%": round(bad2 / n2 * 100, 1),
                                 "pct_eligible": round((n2 - bad2) / n2 * 100, 1),
                                 "ci95_ineligible": wilson(bad2, n2),
                                 "est_fp": round(flow["included"] * bad2 / n2, 0),
                                 "non_sers": int((~a2i.is_sers.astype(bool)).sum()),
                                 "nonhuman": int(a2i.nonhuman_application.astype(bool).sum())}
    a2e = audit("audit2_excluded_verdicts.json")
    if a2e is not None:
        pool3 = 3148  # excluded pool not yet recall-screened (4,617 rule-excluded - 1,469 recall-screened)
        overlap = 0
        try:
            rv = pd.read_csv(os.path.join(DATA, "recall_verdicts.csv"), keep_default_na=False)
            pool3 = int(flow["rule_excluded_total"] - flow["recall_screened"])
            rv_ids = set(rv.key.astype(str)) | set(rv.id.astype(str))
            a2e["id"] = a2e["id"].astype(str)
            ov = a2e[a2e.id.isin(rv_ids)]
            overlap = int(len(ov))
            a2e = a2e[~a2e.id.isin(rv_ids)].copy()
            aud["overlap_eligible"] = int(ov.eligible.astype(bool).sum())
        except Exception:
            pass
        n3 = len(a2e); e3 = int(a2e.eligible.astype(bool).sum())
        aud["unscreened_excluded"] = {"n": n3, "eligible": e3, "eligible_%": round(e3 / n3 * 100, 1),
                                      "ci95_eligible": wilson(e3, n3), "pool": pool3,
                                      "est_missed": round(pool3 * e3 / n3, 0),
                                      "overlap_already_recalled": overlap,
                                      "overlap_eligible": int(aud.get("overlap_eligible", 0))}
    if aud:
        # sensitivity estimate
        fp = aud.get("final_included", {}).get("est_fp", 0)
        missed = aud.get("unscreened_excluded", {}).get("est_missed", 0)
        tp = flow["included"] - fp
        aud["summary"] = {"estimated_true_positives": int(round(tp)), "estimated_false_positives": int(round(fp)),
                          "estimated_missed_eligible": int(round(missed)),
                          "estimated_sensitivity_%": round(tp / (tp + missed) * 100, 1) if (tp + missed) else None,
                          "estimated_ppv_%": round(tp / flow["included"] * 100, 1)}
        out["screening_validation"] = aud

    json.dump(out, open(os.path.join(DATA, "extended_analyses.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # markdown
    md = ["# Extended analyses (final corpus)", ""]
    md += ["## Format shares (primary studies, n = %d)" % len(P), "", "| Format | n | % | 95% CI |", "|---|---:|---:|---|"]
    for f, v in out["format_shares_primary"].items():
        md.append(f"| {f} | {v['k']} | {v['pct']} | {v['ci95'][0]}–{v['ci95'][1]} |")
    md += ["", "## Reporting items (all primary / diagnostic-intent)", "", "| Item | All primary % (95% CI) | Diagnostic-intent % (95% CI) |", "|---|---|---|"]
    for c in REPORT_COLS:
        a = out["reporting_primary"][c]; d = out["reporting_diagnostic"][c]
        md.append(f"| {c} | {a['pct']} ({a['ci95'][0]}–{a['ci95'][1]}) | {d['pct']} ({d['ci95'][0]}–{d['ci95'][1]}) |")
    md += ["", "## Cascade", "", "| Stage | n | % of base | 95% CI |", "|---|---:|---:|---|"]
    for r in cascade:
        md.append(f"| {r['stage']} | {r['k']} | {r['pct_of_base']} | {r['ci95'][0]}–{r['ci95'][1]} |")
    ext_v = out["external_validation"]
    md += ["", f"External: {ext_v['k']}/{ext_v['n']} ({ext_v['pct']}%, 95% CI {ext_v['ci95'][0]}–{ext_v['ci95'][1]})", ""]
    md += ["## Full text (n = %d)" % n, "", "| Item | Abstract % (95% CI) | Full text % (95% CI) | Δ pp | McNemar p |", "|---|---|---|---:|---:|"]
    for r in rows_ft:
        md.append(f"| {r['item']} | {r['abstract']['pct']} ({r['abstract']['ci95'][0]}–{r['abstract']['ci95'][1]}) | {r['fulltext']['pct']} ({r['fulltext']['ci95'][0]}–{r['fulltext']['ci95'][1]}) | {r['diff_pp']:+.1f} | {r['mcnemar_p']:.2g} |")
    o = score["overall"]
    md += ["", "## Reporting completeness score (0–12 abstract items)", "",
           f"- Overall: mean {o['mean']} (SD {o['sd']}), median {o['median']} (IQR {o['q1']}–{o['q3']}), n={o['n']}"]
    for f, v in score["by_format"].items():
        md.append(f"- {f}: mean {v['mean']}, median {v['median']} (IQR {v['q1']}–{v['q3']}), n={v['n']}")
    for it, v in score["by_intent"].items():
        md.append(f"- {it}: mean {v['mean']}, median {v['median']} (IQR {v['q1']}–{v['q3']}), n={v['n']}")
    ftv = score["fulltext"]
    md.append(f"- Full text (12 items): mean {ftv['mean']} (SD {ftv['sd']}), median {ftv['median']} (IQR {ftv['q1']}–{ftv['q3']}), n={ftv['n']}; paired abstract score on the same 12 items: mean {ftv['paired_abstract']['mean']}, median {ftv['paired_abstract']['median']}")
    if "reliability_fresh" in out:
        md += ["", "## Fresh reliability (E/F)", ""]
        for r in out["reliability_fresh"]["agreement"]:
            ci = out["reliability_fresh"].get("kappa_ci", {}).get(r["label"], ["", ""])
            md.append(f"- {r['label']}: kappa E-F {r['k_EF']} ({ci[0]}–{ci[1]}), rule-E {r['k_rule_E']}, rule-F {r['k_rule_F']}")
    if "earlier_round_CD" in out:
        md += ["", f"## Earlier independent round C/D restricted to final corpus (n = {out['earlier_round_CD']['n']})", ""]
        for r in out["earlier_round_CD"]["items"]:
            md.append(f"- {r['item']}: kappa C-D {r['k_CD']}, rule-C {r['k_rule_C']}, rule-D {r['k_rule_D']}")
    if "screening_validation" in out:
        md += ["", "## Screening validation", "", json.dumps(out["screening_validation"], ensure_ascii=False, indent=1)]
    io.open(os.path.join(NOTES, "extended_analyses.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print("extended analyses written:", list(out.keys()))
    if "screening_validation" in out:
        print("screening:", json.dumps(out["screening_validation"].get("summary"), ensure_ascii=False))


if __name__ == "__main__":
    main()
