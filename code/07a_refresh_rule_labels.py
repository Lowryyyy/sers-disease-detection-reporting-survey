# -*- coding: utf-8 -*-
"""Refresh rule labels for the double-coded sample from the current corpus,
harmonise value domains with the coder output."""
import json
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")

sample = json.load(open(os.path.join(DATA, "double_coding_sample.json"), encoding="utf-8"))
ids = [str(r["id"]) for r in sample]
corpus = pd.read_csv(os.path.join(DATA, "corpus.csv"), dtype={"id": str}, keep_default_na=False)
sub = corpus[corpus["id"].isin(ids)].copy()
print("matched sample ids in corpus:", len(sub), "/", len(ids))

out = pd.DataFrame({"id": sub["id"].astype(str)})
out["recognition_format"] = sub["recognition_format"].astype(str)
elem = sub["recognition_element"].astype(str).replace({"not specified": "none", "": "n/a", "nan": "n/a"})
out["recognition_element"] = elem
out["intent"] = sub["intent"].astype(str)
out["validation_any"] = sub["validation_any"].map(lambda x: "yes" if str(x).lower() in ("true", "yes") else "no")
out["lod_reported"] = sub["lod_reported"].map(lambda x: "yes" if str(x).lower() in ("true", "yes") else "no")
out.to_csv(os.path.join(DATA, "double_coding_rule_labels.csv"), index=False, encoding="utf-8")
print(out["recognition_format"].value_counts().to_dict())
print(out["recognition_element"].value_counts().to_dict())
print(out["intent"].value_counts().to_dict())
print("validation:", out["validation_any"].value_counts().to_dict(), "| lod:", out["lod_reported"].value_counts().to_dict())
