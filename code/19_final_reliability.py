# -*- coding: utf-8 -*-
"""
19_final_reliability.py
Fresh double-coding reliability on a random 120-record sample of the final corpus (coders E and F):
  * inter-coder and rule-coder Cohen's kappa for format, element, intent, 12 reporting items and clinical flag
  * bootstrap 95% CIs
  * format confusion matrix; calibration of rule-undetermined group
  * coder-based sensitivity analysis (rates by coder-assigned format)
Writes: data/reliability_fresh.json, data/coding_agreement.csv, data/coding_agreement.json,
        data/coding_confusion_format.csv, notes/reliability_fresh.md
"""
import io
import json
import os
import random

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")
NOTES = os.path.join(ROOT, "notes")

REPORT_COLS = ["metric_reported", "lod_reported", "validation_any", "validation_external",
               "validation_internal", "reference_standard", "internal_standard",
               "rsd_reported", "blinded", "ci_reported", "preprocessing_reported",
               "sample_size_mentioned"]
BIN_ITEMS = REPORT_COLS + ["clinical_specimen"]


def kappa(a, b):
    cats = sorted(set(a) | set(b))
    n = len(a)
    po = sum(1 for x, y in zip(a, b) if x == y) / n
    pe = sum((sum(1 for x in a if x == c) / n) * (sum(1 for y in b if y == c) / n) for c in cats)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def boot_ci(a, b, n_boot=2000, seed=20261230):
    rng = random.Random(seed)
    n = len(a)
    vals = []
    for _ in range(n_boot):
        idx = [rng.randrange(n) for _ in range(n)]
        vals.append(kappa([a[i] for i in idx], [b[i] for i in idx]))
    vals.sort()
    return [round(vals[int(0.025 * (len(vals) - 1))], 3), round(vals[int(0.975 * (len(vals) - 1))], 3)]


def main():
    C = pd.read_csv(os.path.join(DATA, "corpus.csv"), keep_default_na=False, dtype={"id": str})
    C = C.set_index("id")
    E = pd.DataFrame(json.load(open(os.path.join(DATA, "coding_E_fresh.json"), encoding="utf-8")))
    F = pd.DataFrame(json.load(open(os.path.join(DATA, "coding_F_fresh.json"), encoding="utf-8")))
    E = E.rename(columns={"metric": "metric_reported", "lod": "lod_reported", "va": "validation_any",
                          "ve": "validation_external", "vi": "validation_internal",
                          "ref": "reference_standard", "istd": "internal_standard", "rsd": "rsd_reported",
                          "blind": "blinded", "ci": "ci_reported", "pre": "preprocessing_reported",
                          "n": "sample_size_mentioned"})
    for df in (E, F):
        df["id"] = df["id"].astype(str)
    m = E.merge(F, on="id", suffixes=("_E", "_F")).merge(C, left_on="id", right_index=True, how="left")
    n = len(m)
    rows = []
    field_map = [("recognition_format", "recognition_format", "recognition_format"),
                 ("recognition_element", "recognition_element", "recognition_element"),
                 ("intent", "intent", "intent")]
    for lab, ecol, fcol in field_map:
        e = m[ecol + "_E"].astype(str); f = m[fcol + "_F"].astype(str); r = m[ecol].astype(str)
        rows.append({"label": lab, "n": n,
                     "k_EF": round(kappa(e.tolist(), f.tolist()), 3),
                     "agree_EF_%": round((e == f).mean() * 100, 1),
                     "k_rule_E": round(kappa(r.tolist(), e.tolist()), 3),
                     "k_rule_F": round(kappa(r.tolist(), f.tolist()), 3),
                     "agree_rule_E_%": round((r == e).mean() * 100, 1),
                     "agree_rule_F_%": round((r == f).mean() * 100, 1)})
    for it in BIN_ITEMS:
        e = m[it + "_E"].astype(bool).astype(int); f = m[it + "_F"].astype(bool).astype(int)
        r = m[it].astype(bool).astype(int)
        rows.append({"label": it, "n": n,
                     "k_EF": round(kappa(e.tolist(), f.tolist()), 3),
                     "agree_EF_%": round((e == f).mean() * 100, 1),
                     "k_rule_E": round(kappa(r.tolist(), e.tolist()), 3),
                     "k_rule_F": round(kappa(r.tolist(), f.tolist()), 3),
                     "agree_rule_E_%": round((r == e).mean() * 100, 1),
                     "agree_rule_F_%": round((r == f).mean() * 100, 1),
                     "coder_E_%": round(e.mean() * 100, 1), "coder_F_%": round(f.mean() * 100, 1),
                     "rule_%": round(r.mean() * 100, 1),
                     "rule_k": round(kappa(r.tolist(), e.tolist()), 3)})
    # rule-coder combined kappa (mean of E and F) per binary item for compact summary
    for r in rows:
        if "k_rule_E" in r and "k_rule_F" in r and r["label"] in BIN_ITEMS:
            r["k_rule_mean"] = round((r["k_rule_E"] + r["k_rule_F"]) / 2, 3)
            r["k_rule_range"] = f"{min(r['k_rule_E'], r['k_rule_F']):.2f}–{max(r['k_rule_E'], r['k_rule_F']):.2f}"
    ag = pd.DataFrame(rows)
    # bootstrap CIs for inter-coder kappa
    ci = {}
    for r in rows:
        lab = r["label"]
        if lab == "recognition_format":
            e = m["recognition_format_E"].astype(str).tolist(); f = m["recognition_format_F"].astype(str).tolist()
        elif lab == "recognition_element":
            e = m["recognition_element_E"].astype(str).tolist(); f = m["recognition_element_F"].astype(str).tolist()
        elif lab == "intent":
            e = m["intent_E"].astype(str).tolist(); f = m["intent_F"].astype(str).tolist()
        else:
            e = m[lab + "_E"].astype(bool).astype(int).tolist(); f = m[lab + "_F"].astype(bool).astype(int).tolist()
        ci[lab] = boot_ci(e, f)
    ag["k_EF_ci95"] = [f"{ci[x][0]:.2f}–{ci[x][1]:.2f}" for x in ag["label"]]
    ag.to_csv(os.path.join(DATA, "coding_agreement.csv"), index=False)

    # format confusion: rule rows x coder consensus cols
    def consensus(a, b):
        return a if a == b else "discordant"
    cons = [consensus(a, b) for a, b in zip(m.recognition_format_E.astype(str), m.recognition_format_F.astype(str))]
    conf = pd.crosstab(pd.Series(m.recognition_format.astype(str), name="rule"), pd.Series(cons, name="consensus"))
    conf.to_csv(os.path.join(DATA, "coding_confusion_format.csv"))
    # intent confusion
    cons_i = [consensus(a, b) for a, b in zip(m.intent_E.astype(str), m.intent_F.astype(str))]
    pd.crosstab(pd.Series(m.intent.astype(str), name="rule"), pd.Series(cons_i, name="consensus")).to_csv(
        os.path.join(DATA, "coding_confusion_intent.csv"))

    # calibration of rule-undetermined format group
    und = m[m.recognition_format == "undetermined"]
    cal = {"n_rule_undetermined": int(len(und)),
           "E": {str(k): int(v) for k, v in und.recognition_format_E.astype(str).value_counts().items()},
           "F": {str(k): int(v) for k, v in und.recognition_format_F.astype(str).value_counts().items()}}
    both_lf = int(((und.recognition_format_E.astype(str) == "label-free") & (und.recognition_format_F.astype(str) == "label-free")).sum())
    cal["both_label_free"] = both_lf
    cal["label_free_share_E"] = round((und.recognition_format_E.astype(str) == "label-free").mean(), 3)
    cal["label_free_share_F"] = round((und.recognition_format_F.astype(str) == "label-free").mean(), 3)
    # coder-consensus format rates (only records where E and F agree)
    agree = m[m.recognition_format_E.astype(str) == m.recognition_format_F.astype(str)].copy()
    agree["fmt"] = agree.recognition_format_E.astype(str)
    cal["consensus_n"] = int(len(agree))
    cal["consensus_dist"] = {str(k): int(v) for k, v in agree["fmt"].value_counts().items()}
    # coder-based sensitivity: reporting rates by coder format (E labels; and F labels)
    sens = {}
    for coder in ("E", "F"):
        col = f"recognition_format_{coder}"
        sub = m[m[col].astype(str).isin(["labeled", "label-free"])].copy()
        r = {"n": int(len(sub))}
        for fmt in ("label-free", "labeled"):
            ss = sub[sub[col].astype(str) == fmt]
            r[fmt] = {"n": int(len(ss)),
                      "metric_%": round(ss.metric_reported.astype(bool).mean() * 100, 1) if len(ss) else None,
                      "lod_%": round(ss.lod_reported.astype(bool).mean() * 100, 1) if len(ss) else None,
                      "validation_any_%": round(ss.validation_any.astype(bool).mean() * 100, 1) if len(ss) else None}
        sens[coder] = r
    # coder-based overall rates (mean E/F) and consensus
    coder_rates = {}
    for it in REPORT_COLS:
        e = round(m[it + "_E"].astype(bool).mean() * 100, 1); f = round(m[it + "_F"].astype(bool).mean() * 100, 1)
        coder_rates[it] = {"E": e, "F": f, "mean": round((e + f) / 2, 1), "rule": round(m[it].astype(bool).mean() * 100, 1)}
    out = {"n": n, "agreement": rows, "kappa_ci": ci, "calibration": cal, "coder_based_format": sens,
           "coder_rates": coder_rates,
           "element_rule_applicable_n": int((m.recognition_format.isin(["labeled", "mixed"])).sum())}
    json.dump(out, open(os.path.join(DATA, "reliability_fresh.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump({"n": n, "calibration_undetermined": cal, "agreement": rows},
              open(os.path.join(DATA, "coding_agreement.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # markdown
    md = [f"# Fresh double-coding reliability (n = {n})", "",
          "| Field / item | κ E–F (95% CI) | agreement % | κ rule–E | κ rule–F | rule % | coder E % | coder F % |",
          "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for r in ag.to_dict(orient="records"):
        rp = "" if ("rule_%" not in r or pd.isna(r["rule_%"])) else f"{r['rule_%']}"
        ce = "" if ("coder_E_%" not in r or pd.isna(r["coder_E_%"])) else f"{r['coder_E_%']}"
        cf = "" if ("coder_F_%" not in r or pd.isna(r["coder_F_%"])) else f"{r['coder_F_%']}"
        md.append(f"| {r['label']} | {r['k_EF']} ({r['k_EF_ci95']}) | {r['agree_EF_%']} | {r['k_rule_E']} | {r['k_rule_F']} | {rp} | {ce} | {cf} |")
    md += ["", f"Calibration: {json.dumps(cal, ensure_ascii=False)}", "",
           "Coder-based format sensitivity (metric / LOD / any validation): " + json.dumps(sens, ensure_ascii=False)]
    io.open(os.path.join(NOTES, "reliability_fresh.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print("n =", n, "| fields:", len(rows), "| kappa range E-F:",
          round(min(r["k_EF"] for r in rows), 2), "-", round(max(r["k_EF"] for r in rows), 2))
    print("agreement table written")


if __name__ == "__main__":
    main()
