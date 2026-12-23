# -*- coding: utf-8 -*-
"""Print every sentence containing citations with the cited reference titles (manual audit helper)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
md = open(os.path.join(ROOT, "manuscript", "manuscript_final.md"), encoding="utf-8").read()
body = md.split("## References")[0]
refs_part = md.split("## References")[1].split("## Figure legends")[0]
refs = dict((int(m.group(1)), m.group(2)) for m in re.finditer(r"^\[(\d+)\]\s+(.*)$", refs_part, re.M))

# split into sentences while keeping citations
chunks = re.split(r"(?<=[.!?])\s+(?=[A-Z(])", body.replace("\n", " "))
n = 0
for ch in chunks:
    nums = []
    for m in re.finditer(r"\[(\d+(?:[,-]\d+)*)\]", ch):
        for part in m.group(1).split(","):
            if "-" in part:
                a, b = part.split("-"); nums.extend(range(int(a), int(b) + 1))
            else:
                nums.append(int(part))
    if not nums:
        continue
    n += 1
    print(f"--- {n} [{[int(x) for x in nums]}]")
    print("  TXT:", ch.strip()[:230])
    for x in nums:
        t = refs.get(x, "")
        # first author + title fragment
        print(f"  [{x}] {t[:120]}")
print("\nsentences with citations:", n)
