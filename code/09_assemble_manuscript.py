# -*- coding: utf-8 -*-
"""
09_assemble_manuscript.py
Assemble the manuscript parts, convert {citation-key} placeholders to numbered
citations in order of first appearance, build the reference list from
notes/refs_pool.json, and write manuscript/manuscript_final.md.

Usage: python 09_assemble_manuscript.py
"""
import io
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MS = os.path.join(ROOT, "manuscript")
NOTES = os.path.join(ROOT, "notes")

PARTS_DIR = os.path.join(MS, "parts")
PARTS = ["01_front_intro.md", "02_chain.md", "03_methods.md", "04_results_a.md",
         "04_results_b.md", "05_discussion.md", "06_back_matter.md"]

CIT = re.compile(r"\{([a-z0-9_]+(?:,[a-z0-9_]+)*)\}")


def expand(tok):
    return [t.strip() for t in tok.split(",") if t.strip()]


def main():
    pool = json.load(open(os.path.join(NOTES, "refs_pool.json"), encoding="utf-8"))
    body = "\n\n".join(io.open(os.path.join(PARTS_DIR, p), encoding="utf-8").read().strip()
                       for p in PARTS if os.path.exists(os.path.join(PARTS_DIR, p)))
    legends = io.open(os.path.join(PARTS_DIR, "07_figure_legends.md"), encoding="utf-8").read().strip()
    tables = io.open(os.path.join(PARTS_DIR, "08_tables.md"), encoding="utf-8").read().strip()

    order = []
    missing = set()

    def repl(m):
        keys = expand(m.group(1))
        nums = []
        for k in keys:
            if k not in pool:
                missing.add(k)
                continue
            if k not in order:
                order.append(k)
            nums.append(order.index(k) + 1)
        nums = sorted(set(nums))
        if not nums:
            return "[?]"
        parts, i = [], 0
        while i < len(nums):
            j = i
            while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
                j += 1
            parts.append(str(nums[i]) if j == i else f"{nums[i]}-{nums[j]}")
            i = j + 1
        return "[" + ",".join(parts) + "]"

    body2 = CIT.sub(repl, body)
    if missing:
        print("!! MISSING KEYS:", sorted(missing))
    # reference list
    refs = []
    for n, k in enumerate(order, 1):
        cit = pool[k]["citation"].strip()
        refs.append(f"[{n}] {cit}")
    ref_block = "## References\n\n" + "\n".join(refs) + "\n"
    unused = sorted(set(pool) - set(order))
    print(f"cited refs: {len(order)} / pool {len(pool)}; unused: {len(unused)}")
    print("unused sample:", unused[:20])

    out = body2.rstrip() + "\n\n" + ref_block + "\n" + legends + "\n\n" + tables + "\n"
    out_path = os.path.join(MS, "manuscript_final.md")
    io.open(out_path, "w", encoding="utf-8").write(out)
    words = len(re.sub(r"\[\[(FIG|TBL):\d+\]\]", "", body2).split())
    print(f"assembled: {out_path} | body words ≈ {words}")


if __name__ == "__main__":
    main()
