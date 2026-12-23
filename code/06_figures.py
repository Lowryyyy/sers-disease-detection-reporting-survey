# -*- coding: utf-8 -*-
"""
06_figures.py  (v2, Nature-style)
Publication-grade figures for the SERS reporting survey.
Backend: Python (matplotlib). Arial; 183 mm double-column width; 5 pt glyph floor;
editable SVG/PDF text; SVG + PDF + PNG/TIFF at 600 dpi; multi-panel alignment
gate via audit_panel_alignment.require_matplotlib_panel_alignment.

Usage: python 06_figures.py
Outputs: figures/figN_*.{svg,pdf,png,tiff} and figures/qa/*.alignment.json
"""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib as mpl
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import (FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Wedge,
                                Polygon, Arc, Ellipse, PathPatch)
from matplotlib.path import Path
from matplotlib.transforms import ScaledTranslation
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")
FIG = os.path.join(ROOT, "figures")
QA = os.path.join(FIG, "qa")
os.makedirs(FIG, exist_ok=True)
os.makedirs(QA, exist_ok=True)
sys.path.insert(0, HERE)
from audit_panel_alignment import require_matplotlib_panel_alignment  # noqa: E402

MM = 1 / 25.4
# Final figure width for all double-column figures (Nature double-column width, mm)
width_mm = 183

# ---------------------------------------------------------------- style
mpl.rcParams.update({
    "font.family": "Arial",
    "font.sans-serif": ["Arial", "DejaVu Sans", "Liberation Sans"],
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "font.size": 7.0,
    "axes.titlesize": 7.6,
    "axes.labelsize": 7.4,
    "xtick.labelsize": 6.8,
    "ytick.labelsize": 6.8,
    "legend.fontsize": 6.8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.linewidth": 0.6,
    "axes.edgecolor": "#3A3A3A",
    "xtick.color": "#3A3A3A",
    "ytick.color": "#3A3A3A",
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.4,
    "ytick.major.size": 2.4,
    "legend.frameon": False,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
})

# ---------------------------------------------------------------- palette
INK = "#1A1A1A"
MUTED = "#6B7280"
GRID = "#E6E9ED"
NAVY = "#123B63"
NAVY_D = "#0A2743"
BLUE = "#2E6DA4"
BLUE_L = "#9DB8D2"
PALE = "#DCE4EC"
TEAL = "#1F8A84"
TEAL_L = "#8FC9C4"
AMBER = "#D98C2B"
AMBER_L = "#F2D7AE"
RED = "#B23A48"
GREEN = "#4F7D3A"
PURPLE = "#6E5AA8"
GRAY = "#A7ADB5"
GRAY_L = "#D4D8DE"

FMT_COL = {"labeled": NAVY, "label-free": TEAL, "mixed": PURPLE, "undetermined": "#C3C8CF"}
FMT_LAB = {"labeled": "Labelled", "label-free": "Label-free", "mixed": "Both", "undetermined": "Not stated"}

CMAP_SEQ = LinearSegmentedColormap.from_list(
    "seq_navy", ["#FBF8F1", "#EADFCB", "#C9A97A", "#7C8E9E", "#2C5A82", NAVY_D])
CMAP_BLUE = LinearSegmentedColormap.from_list(
    "seq_blue", ["#F8FAFC", "#E6EEF5", "#CCDCEA", "#A7C1D8", "#7A9DBE", "#4878A5",
                 "#23507F", "#0B2A4A"])

DISEASE_SHORT = {
    "Oncology": "Oncology", "Infectious": "Infectious",
    "Metabolic/endocrine": "Metabolic/endocrine", "Neuro/psychiatric": "Neuro/psychiatric",
    "Cardiovascular": "Cardiovascular", "Inflammatory/autoimmune": "Inflammatory/autoimmune",
    "Hepatic/renal": "Hepatic/renal", "Oral/dermal/wound": "Oral/dermal/wound",
    "Ophthalmic": "Ophthalmic", "Other clinical": "Other clinical",
}


def panel_label(ax, letter, x=-0.015, y=1.015, color=INK):
    off = ScaledTranslation(-9 / 72, 3.5 / 72, ax.figure.dpi_scale_trans)
    ax.text(x, y, letter, transform=ax.transAxes + off, fontsize=8.6,
            fontweight="bold", color=color, ha="left", va="bottom", zorder=20)


def clean(ax, grid_axis="y", left=False, bottom=True):
    if grid_axis:
        ax.grid(axis=grid_axis, color=GRID, linewidth=0.55, zorder=0)
        ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    if not left:
        ax.spines["left"].set_visible(False)
    if not bottom:
        ax.spines["bottom"].set_visible(False)
    ax.tick_params(length=2.2, width=0.5, pad=2)


def draw_icon(ax, kind, cx, cy, s, color, lw=1.0):
    """Minimal line icons drawn with patches (s = half-size in axes units)."""
    if kind == "database":
        ax.add_patch(Ellipse((cx, cy + s * 0.55), s * 1.7, s * 0.62, fill=False, ec=color, lw=lw, zorder=6))
        ax.plot([cx - s * 0.85, cx - s * 0.85], [cy + s * 0.55, cy - s * 0.35], color=color, lw=lw, zorder=6, solid_capstyle="round")
        ax.plot([cx + s * 0.85, cx + s * 0.85], [cy + s * 0.55, cy - s * 0.35], color=color, lw=lw, zorder=6, solid_capstyle="round")
        ax.add_patch(Arc((cx, cy - s * 0.35), s * 1.7, s * 0.62, theta1=180, theta2=360, ec=color, lw=lw, zorder=6))
        ax.add_patch(Arc((cx, cy + 0.06), s * 1.7, s * 0.62, theta1=180, theta2=360, ec=color, lw=lw * 0.8, zorder=6))
    elif kind == "funnel":
        pts = [(cx - s * 0.9, cy + s * 0.65), (cx + s * 0.9, cy + s * 0.65), (cx + s * 0.28, cy - s * 0.1),
               (cx + s * 0.28, cy - s * 0.8), (cx - s * 0.28, cy - s * 0.8), (cx - s * 0.28, cy - s * 0.1)]
        ax.add_patch(Polygon(pts, closed=True, fill=False, ec=color, lw=lw, zorder=6, joinstyle="round"))
    elif kind == "stack":
        for k in range(3):
            ax.add_patch(FancyBboxPatch((cx - s * 0.9 + 0.1 * k, cy - s * 0.75 + 0.34 * k), s * 1.5, s * 0.5,
                                        boxstyle="round,pad=0,rounding_size=0.10", fill=False, ec=color, lw=lw, zorder=6))
    elif kind == "code":
        ax.plot([cx - s * 0.45, cx - s * 0.9, cx - s * 0.45], [cy + s * 0.5, cy, cy - s * 0.5], color=color, lw=lw, zorder=6, solid_capstyle="round")
        ax.plot([cx + s * 0.45, cx + s * 0.9, cx + s * 0.45], [cy + s * 0.5, cy, cy - s * 0.5], color=color, lw=lw, zorder=6, solid_capstyle="round")
        ax.plot([cx + s * 0.15, cx - s * 0.15], [cy + s * 0.55, cy - s * 0.55], color=color, lw=lw, zorder=6, solid_capstyle="round")
    elif kind == "users":
        ax.add_patch(Circle((cx - s * 0.35, cy + s * 0.28), s * 0.32, fill=False, ec=color, lw=lw, zorder=6))
        ax.add_patch(Circle((cx + s * 0.42, cy + s * 0.28), s * 0.32, fill=False, ec=color, lw=lw, zorder=6))
        ax.add_patch(Arc((cx - s * 0.35, cy - s * 0.42), s * 0.95, s * 0.95, theta1=20, theta2=160, ec=color, lw=lw, zorder=6))
        ax.add_patch(Arc((cx + s * 0.42, cy - s * 0.42), s * 0.95, s * 0.95, theta1=20, theta2=160, ec=color, lw=lw, zorder=6))
    elif kind == "pages":
        ax.add_patch(FancyBboxPatch((cx - s * 0.6, cy - s * 0.8), s * 1.2, s * 1.55, boxstyle="round,pad=0,rounding_size=0.10", fill=False, ec=color, lw=lw, zorder=6))
        for k in range(3):
            ax.plot([cx - s * 0.35, cx + s * 0.35], [cy + s * 0.4 - 0.35 * k] * 2, color=color, lw=lw * 0.75, zorder=6, solid_capstyle="round")
    elif kind == "sliders":
        for k, off in enumerate([0.45, 0.0, -0.45]):
            ax.plot([cx - s * 0.85, cx + s * 0.85], [cy + off * s] * 2, color=color, lw=lw, zorder=6, solid_capstyle="round")
            ax.add_patch(Circle((cx + [-0.35, 0.35, -0.1][k] * s, cy + off * s), s * 0.18, facecolor="white", edgecolor=color, lw=lw, zorder=7))
    elif kind == "shield":
        pts = [(cx, cy + s * 0.85), (cx + s * 0.72, cy + s * 0.5), (cx + s * 0.62, cy - s * 0.2), (cx, cy - s * 0.85),
               (cx - s * 0.62, cy - s * 0.2), (cx - s * 0.72, cy + s * 0.5)]
        ax.add_patch(Polygon(pts, closed=True, fill=False, ec=color, lw=lw, zorder=6, joinstyle="round"))
        ax.plot([cx - s * 0.3, cx - s * 0.05, cx + s * 0.38], [cy - 0.05 * s, cy - s * 0.32, cy + s * 0.35], color=color, lw=lw * 1.2, zorder=7, solid_capstyle="round", solid_joinstyle="round")
    elif kind == "spectrum":
        xs = np.linspace(-0.9, 0.9, 50)
        ys = 0.15 * np.sin(8 * xs) + 0.42 * np.exp(-((xs + 0.25) / 0.16) ** 2) + 0.68 * np.exp(-((xs - 0.32) / 0.15) ** 2) - 0.38
        ax.plot(cx + xs * s, cy + ys * s, color=color, lw=lw, zorder=6, solid_capstyle="round")
    elif kind == "antibody":
        ax.plot([cx, cx], [cy - s * 0.8, cy + s * 0.05], color=color, lw=lw, zorder=6, solid_capstyle="round")
        ax.plot([cx, cx - s * 0.7], [cy + s * 0.05, cy + s * 0.68], color=color, lw=lw, zorder=6, solid_capstyle="round")
        ax.plot([cx, cx + s * 0.7], [cy + s * 0.05, cy + s * 0.68], color=color, lw=lw, zorder=6, solid_capstyle="round")
    elif kind == "particles":
        for dx, dy, rr in [(-0.45, 0.35, 0.27), (0.35, 0.45, 0.21), (0.1, -0.25, 0.29), (-0.5, -0.45, 0.19), (0.55, -0.3, 0.17)]:
            ax.add_patch(Circle((cx + dx * s, cy + dy * s), rr * s, fill=False, ec=color, lw=lw, zorder=6))
    elif kind == "droplet":
        verts = [(cx, cy + s * 0.95),
                 (cx + s * 0.28, cy + s * 0.32), (cx + s * 0.62, cy - s * 0.05), (cx + s * 0.62, cy - s * 0.38),
                 (cx + s * 0.62, cy - s * 0.82), (cx + s * 0.34, cy - s * 0.95), (cx, cy - s * 0.95),
                 (cx - s * 0.34, cy - s * 0.95), (cx - s * 0.62, cy - s * 0.82), (cx - s * 0.62, cy - s * 0.38),
                 (cx - s * 0.62, cy - s * 0.05), (cx - s * 0.28, cy + s * 0.32), (cx, cy + s * 0.95)]
        codes = [Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4,
                 Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4]
        ax.add_patch(PathPatch(Path(verts, codes), fill=False, ec=color, lw=lw, zorder=6, joinstyle="round", capstyle="round"))
        ax.add_patch(Arc((cx - s * 0.12, cy - s * 0.42), s * 0.5, s * 0.5, theta1=200, theta2=320, ec=color, lw=lw * 0.75, zorder=6))
    elif kind == "network":
        pts = [(-0.65, 0.5), (0.55, 0.6), (-0.5, -0.55), (0.6, -0.45), (0, 0)]
        for a, b in [(0, 4), (1, 4), (2, 4), (3, 4), (0, 2), (1, 3), (0, 1)]:
            ax.plot([cx + pts[a][0] * s, cx + pts[b][0] * s], [cy + pts[a][1] * s, cy + pts[b][1] * s], color=color, lw=lw * 0.7, zorder=6)
        for dx, dy in pts:
            ax.add_patch(Circle((cx + dx * s, cy + dy * s), s * 0.19, facecolor="white", edgecolor=color, lw=lw, zorder=7))


def shadow_card(ax, x, y, w, h, fc="white", ec="#DCE3EA", lw=0.8, r=1.3, zorder=2, shadow=True):
    if shadow:
        ax.add_patch(FancyBboxPatch((x + 0.35, y - 0.42), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                    linewidth=0, facecolor="#0B1B2B", alpha=0.06, zorder=zorder - 1))
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                linewidth=lw, edgecolor=ec, facecolor=fc, zorder=zorder))


def save_fig(fig, name, multi=False, panel_labels=None, qa_opts=None):
    """Save SVG/PDF/PNG/TIFF at exact physical size; run alignment gate for multi-panel."""
    if multi:
        opts = dict(json_out=os.path.join(QA, f"{name}.alignment.json"),
                    overlay_svg=os.path.join(QA, f"{name}.alignment.svg"),
                    tolerance_pt=1.5, gutter_tolerance_pt=1.5,
                    require_panel_labels=bool(panel_labels), strict=True)
        if qa_opts:
            opts.update(qa_opts)
        require_matplotlib_panel_alignment(fig, **opts)
    fig.savefig(os.path.join(FIG, name + ".svg"), dpi=600)
    fig.savefig(os.path.join(FIG, name + ".pdf"), dpi=600)
    fig.savefig(os.path.join(FIG, name + ".png"), dpi=600)
    fig.savefig(os.path.join(FIG, name + ".tiff"), dpi=600, pil_kwargs={"compression": "tiff_lzw"})
    plt.close(fig)
    print("saved", name)


# ================================================================ data
def load():
    d = {}
    d["corpus"] = pd.read_csv(os.path.join(DATA, "corpus.csv"), dtype={"id": str})
    d["flow"] = json.load(open(os.path.join(DATA, "flow.json"), encoding="utf-8"))
    d["summary"] = json.load(open(os.path.join(DATA, "analysis_summary.json"), encoding="utf-8"))
    for k, f in [("disease", "table1_disease.csv"), ("format", "table2_format.csv"),
                 ("integ", "table2b_integration.csv"), ("elements", "table2c_elements.csv"),
                 ("rep", "table3_reporting_by_format.csv"), ("cascade", "table4_cascade.csv"),
                 ("matrix_df", "matrix_disease_format.csv")]:
        p = os.path.join(DATA, f)
        d[k] = pd.read_csv(p, index_col=0) if k == "matrix_df" else pd.read_csv(p)
    d["ft"] = pd.read_csv(os.path.join(DATA, "fulltext_comparison.csv"))
    d["ftsum"] = json.load(open(os.path.join(DATA, "fulltext_summary.json"), encoding="utf-8"))
    d["agreement"] = json.load(open(os.path.join(DATA, "coding_agreement.json"), encoding="utf-8"))
    return d


# ================================================================ Figure 1
def fig1(d):
    f, corp = d["flow"], d["corpus"]
    prim = corp[corp.intent != "review"]
    n_diag = int((prim.intent == "diagnostic").sum())
    n_other = int((prim.intent == "other").sum())
    n_rev = int((corp.intent == "review").sum())
    n_excl = f["unique_records"] - f["included"]

    fig = plt.figure(figsize=(width_mm * MM, 158 * MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

    def stage(x, num, title, color, y=96.2, x_end=29.6):
        ax.text(x, y, num, fontsize=9.4, fontweight="bold", color=color, va="center")
        ax.text(x + 3.3, y, title, fontsize=7.2, fontweight="bold", color=INK, va="center")
        ax.plot([x, x + x_end], [y - 1.8, y - 1.8], color=color, lw=1.0, solid_capstyle="butt")

    stage(2.0, "01", "RETRIEVAL", NAVY)
    stage(34.2, "02", "SCREENING", AMBER)
    stage(66.4, "03", "INCLUDED CORPUS", TEAL)

    # ---------------- column 1: retrieval ----------------
    shadow_card(ax, 2.0, 35.0, 29.6, 58.0, fc="#F7F9FC")
    ax.text(4.0, 90.2, "Europe PMC", fontsize=8.8, fontweight="bold", va="center")
    draw_icon(ax, "database", 28.4, 89.2, 2.4, NAVY, lw=0.9)
    ax.text(4.0, 87.6, "title/abstract \u00b7 1 Jan 2023 \u2013 30 Nov 2026", fontsize=6.3, color=MUTED, va="center")
    for cx0, cw, txt in [(4.0, 8.4, "\u201cSERS\u201d"), (13.2, 16.2, "\u201csurface-enhanced Raman\u201d")]:
        ax.add_patch(FancyBboxPatch((cx0, 82.7), cw, 2.9, boxstyle="round,pad=0,rounding_size=1.2",
                                    facecolor="#E8EFF6", edgecolor="none", zorder=4))
        ax.text(cx0 + cw / 2, 84.15, txt, fontsize=6.1, color="#2A4A6B", ha="center", va="center", zorder=5)

    rail_x = 6.4
    ax.plot([rail_x, rail_x], [80.6, 42.2], color="#C9D4E0", lw=1.0, zorder=2)
    steps = [
        (79.2, "Records identified", "6,753", "retrieved: 6,752 \u00b7 1 not retrievable", NAVY),
        (63.0, "Duplicates removed", "162", "DOI \u2192 PMID \u2192 normalised title", AMBER),
        (46.8, "Unique records", "6,590", "screened against eligibility rules", NAVY),
    ]
    for y, lab, num, sub, col in steps:
        ax.add_patch(Circle((rail_x, y), 1.25, facecolor="white", edgecolor=col, lw=1.3, zorder=5))
        ax.add_patch(Circle((rail_x, y), 0.42, facecolor=col, edgecolor="none", zorder=6))
        ax.text(8.9, y + 2.0, lab, fontsize=7.2, color=MUTED, va="center")
        fs = 14.5 if len(num) == 5 else 12.5
        ax.text(8.9, y - 1.9, num, fontsize=fs, fontweight="bold", color=col, va="center")
        ax.text(8.9, y - 5.1, sub, fontsize=6.2, color="#555B63", va="center")
    ax.text(4.0, 38.8, "search executed 20 December 2026", fontsize=6.0, color=MUTED, va="center")

    # ---------------- column 2: screening ----------------
    shadow_card(ax, 34.2, 35.0, 29.6, 58.0, fc="white")
    ax.text(36.2, 90.2, "Screening", fontsize=8.8, fontweight="bold", va="center")
    draw_icon(ax, "funnel", 60.6, 89.4, 2.2, AMBER, lw=0.9)
    ax.text(36.2, 87.6, "rules + LLM eligibility adjudication", fontsize=6.3, color=MUTED, va="center")
    ax.text(36.2, 81.4, f"{n_excl:,}", fontsize=20.0, fontweight="bold", color=AMBER, va="center")
    ax.text(50.6, 81.4, "excluded", fontsize=8.0, color="#7A5A22", va="center")
    lc = f.get("llm_excluded_by_category", {})
    rule_net = f["rule_excluded_total"] - f["recall_recovered"]
    reasons = [("Rule-based (net)", rule_net),
               ("No human disease*", lc.get("sers_no_human_disease", 0)),
               ("Non-SERS/incidental*", lc.get("non_sers", 0)),
               ("Non-human only*", lc.get("nonhuman_only", 0)),
               ("Other*", lc.get("nonresearch", 0))]
    bar_x0, bar_max = 51.0, 5.4
    yy = 72.8
    for lab, val in reasons:
        ax.text(36.2, yy, lab, fontsize=6.9, color=INK, va="center")
        w = max(0.26, bar_max * val / 4454)
        ax.add_patch(FancyBboxPatch((bar_x0, yy - 0.8), w, 1.6, boxstyle="round,pad=0,rounding_size=0.5",
                                    facecolor="#E8B36F", edgecolor="none", zorder=4))
        ax.text(62.6, yy, f"{val:,}", fontsize=7.0, fontweight="bold", color="#5A4218", ha="right", va="center")
        yy -= 4.15
    ax.text(36.2, 49.7, "*LLM adjudication of 1,973 candidates: 650 excluded.", fontsize=5.7, color="#6B6F75", va="center")
    ax.text(36.2, 47.4, "Rules excluded 4,617 (no disease 4,102; food/env 314;", fontsize=5.7, color="#6B6F75", va="center")
    ax.text(36.2, 45.1, "preprints 58; non-SERS 40; non-human 17; other 86);", fontsize=5.7, color="#6B6F75", va="center")
    ax.text(36.2, 42.8, "176 were recovered by recall screening of exclusions.", fontsize=5.7, color="#6B6F75", va="center")
    ax.plot([36.2, 61.8], [40.3, 40.3], color="#E4E8ED", lw=0.7)
    ax.text(36.2, 37.9, f"{f['included']:,}", fontsize=13.0, fontweight="bold", color=TEAL, va="center")
    ax.text(46.4, 37.9, "retained", fontsize=7.6, color="#1E5B57", va="center")

    # ---------------- column 3: included corpus ----------------
    shadow_card(ax, 66.4, 35.0, 31.6, 58.0, fc="#F7FBFA")
    ax.text(68.4, 90.2, "Included corpus", fontsize=8.8, fontweight="bold", va="center")
    draw_icon(ax, "stack", 94.6, 89.4, 2.2, TEAL, lw=0.9)
    ax.text(68.4, 87.6, "SERS records \u00b7 2023\u20132026", fontsize=6.3, color=MUTED, va="center")
    ax.text(68.4, 80.8, f"{len(corp):,}", fontsize=22.0, fontweight="bold", color=INK, va="center")
    ax.text(81.6, 80.8, "included records", fontsize=8.0, color="#3A3F45", va="center")
    # stacked bar: primary / reviews
    x0, x1, by, bh = 68.4, 96.2, 72.2, 3.0
    span = x1 - x0
    w_prim = span * len(prim) / len(corp)
    ax.add_patch(FancyBboxPatch((x0, by), w_prim, bh, boxstyle="round,pad=0,rounding_size=0.6",
                                facecolor=NAVY, edgecolor="white", lw=0.8, zorder=4))
    ax.add_patch(FancyBboxPatch((x0 + w_prim, by), span - w_prim, bh, boxstyle="round,pad=0,rounding_size=0.6",
                                facecolor=AMBER, edgecolor="white", lw=0.8, zorder=4))
    ax.text(x0, by - 2.5, f"Primary research  {len(prim):,}", fontsize=7.0, fontweight="bold", color=NAVY, va="center")
    ax.text(x1, by - 2.5, f"Reviews {n_rev:,}", fontsize=7.0, fontweight="bold", color="#9A6A1E", ha="right", va="center")
    ax.plot([x0, x1], [66.0, 66.0], color="#E1E8E6", lw=0.7)
    ax.text(x0, 63.2, "Primary studies by intent", fontsize=6.8, color=MUTED, va="center")
    dy, dh = 58.6, 2.6
    w_d = span * n_diag / len(prim)
    ax.add_patch(FancyBboxPatch((x0, dy), w_d, dh, boxstyle="round,pad=0,rounding_size=0.6",
                                facecolor="#2E6DA4", edgecolor="white", lw=0.8, zorder=4))
    ax.add_patch(FancyBboxPatch((x0 + w_d, dy), span - w_d, dh, boxstyle="round,pad=0,rounding_size=0.6",
                                facecolor="#B9C4D0", edgecolor="white", lw=0.8, zorder=4))
    ax.text(x0, dy - 2.4, f"Diagnostic  {n_diag:,}", fontsize=6.9, fontweight="bold", color="#215580", va="center")
    ax.text(x1, dy - 2.4, f"Other {n_other:,}", fontsize=6.9, fontweight="bold", color="#5A6470", ha="right", va="center")
    ax.plot([x0, x1], [52.2, 52.2], color="#E1E8E6", lw=0.7)
    ax.text(x0, 49.4, "Coded across six dimensions", fontsize=7.6, fontweight="bold", color=INK, va="center")
    ax.text(x0, 46.4, "disease \u00b7 intent \u00b7 specimen \u00b7 format", fontsize=6.2, color="#4A5058", va="center")
    ax.text(x0, 43.8, "recognition element \u00b7 reporting items", fontsize=6.2, color="#4A5058", va="center")
    ax.text(x0, 41.2, "reviews excluded from primary-study denominators", fontsize=6.2, color=MUTED, va="center")

    # flow arrows between columns
    for xa, xb in [(32.2, 33.8), (64.0, 66.0)]:
        ax.add_patch(FancyArrowPatch((xa, 62.0), (xb, 62.0), arrowstyle="-|>", mutation_scale=10,
                                     lw=1.1, color="#8A929C", zorder=8))

    # ---------------- bottom band: coding and validation ----------------
    stage(2.0, "04", "CODING & VALIDATION", TEAL, y=28.4, x_end=96.0)
    cards = [
        ("code", "Rule-based codebook", ["6 dimensions + 12 reporting items", "deterministic and re-runnable"], "all rules released"),
        ("users", "Double coding", ["120 records \u00b7 two LLM coders", "blinded; all fields, shuffled"], "inter-coder \u03ba = 0.89\u20131.00"),
        ("pages", "Full-text verification", ["333 open-access full texts", "abstract vs full text, paired"], "332 retrieved (99.7%)"),
        ("sliders", "Coding robustness", ["rule\u2013coder agreement quantified", "element precedence order tested"], "\u03ba = 0.09\u20131.00 by field"),
    ]
    for i, (icon, title, body, chip) in enumerate(cards):
        x = 2.0 + i * 24.6
        shadow_card(ax, x, 6.6, 22.4, 18.6, fc="white", r=1.2)
        ax.add_patch(Circle((x + 3.7, 20.6), 2.1, facecolor="#E9F1F6", edgecolor="none", zorder=4))
        draw_icon(ax, icon, x + 3.7, 20.6, 1.35, NAVY, lw=0.85)
        ax.text(x + 6.9, 20.9, title, fontsize=7.6, fontweight="bold", color=INK, va="center")
        ax.text(x + 2.2, 15.2, body[0], fontsize=6.4, color="#4A5058", va="center")
        ax.text(x + 2.2, 12.8, body[1], fontsize=6.4, color="#4A5058", va="center")
        ax.text(x + 2.2, 9.2, chip, fontsize=7.0, fontweight="bold", color=TEAL, va="center")

    ax.text(50.0, 2.8, f"Flow: 6,590 = {f['included']:,} included + {rule_net:,} net rule-excluded + {f.get('llm_excluded_total',0):,} LLM-excluded ({f['recall_recovered']} of {f['rule_excluded_total']:,} rule-excluded recovered)  \u00b7  one corpus file",
            fontsize=6.2, color=MUTED, ha="center", va="center")
    save_fig(fig, "fig1_flow")


def fig2(d):
    corp = d["corpus"]
    prim = corp[corp.intent != "review"].copy()
    dis = d["disease"].sort_values("n", ascending=True)
    yearly = corp.groupby(["first_pub_year", "intent"]).size().unstack(fill_value=0)
    uptake = prim.groupby("first_pub_year").agg(n=("id", "size"), clinical=("clinical_specimen", "sum"),
                                                 ml=("uses_AI", "sum"))
    uptake["clinical_%"] = uptake.clinical / uptake.n * 100
    uptake["ml_%"] = uptake.ml / uptake.n * 100

    fig = plt.figure(figsize=(183 * MM, 152 * MM))
    gs = fig.add_gridspec(2, 2, left=0.150, right=0.985, top=0.955, bottom=0.095,
                          wspace=0.62, hspace=0.60)
    ax_a = fig.add_subplot(gs[0, 0])
    ax_b = fig.add_subplot(gs[0, 1])
    ax_c = fig.add_subplot(gs[1, 0])
    ax_d = fig.add_subplot(gs[1, 1])

    # ---- (a) annual output by intent
    years = [int(y) for y in yearly.index]
    xs = np.arange(len(years))
    cols = {"diagnostic": NAVY, "other": "#B9C4D0", "review": AMBER}
    labs = {"diagnostic": "Diagnostic", "other": "Other primary", "review": "Review"}
    bottom = np.zeros(len(years))
    for k in ["diagnostic", "other", "review"]:
        v = yearly[k].values if k in yearly.columns else np.zeros(len(years))
        ax_a.bar(xs, v, bottom=bottom, width=0.64, color=cols[k], label=labs[k],
                 edgecolor="white", linewidth=0.5, zorder=3)
        bottom += v
    for i, tot in enumerate(bottom):
        ax_a.text(i, tot + 26, f"{int(tot):,}", ha="center", va="bottom", fontsize=7.0,
                  fontweight="bold", color=INK)
    ax_a.set_xticks(xs)
    ax_a.set_xticklabels([str(y) + ("*" if y == 2026 else "") for y in years])
    ax_a.set_ylabel("Studies")
    ax_a.set_ylim(0, 520)
    ax_a.set_yticks([0, 200, 400])
    ax_a.legend(loc="upper left", bbox_to_anchor=(0.0, 1.0), handlelength=1.1,
                handletextpad=0.5, borderaxespad=0.2, labelspacing=0.35)
    clean(ax_a, grid_axis="y")
    ax_a.text(0.985, 0.965, "*partial year (to 30 Nov)", transform=ax_a.transAxes,
              ha="right", va="top", fontsize=6.0, color=MUTED)
    panel_label(ax_a, "a")

    # ---- (b) disease systems
    ypos = np.arange(len(dis))
    colors = []
    for x in dis.disease_system:
        if x == "Oncology":
            colors.append(NAVY)
        elif x == "Infectious":
            colors.append(TEAL)
        elif x == "Cardiovascular":
            colors.append(AMBER)
        else:
            colors.append("#B9C4D0")
    ax_b.barh(ypos, dis.n, height=0.66, color=colors, zorder=3)
    for i, (n, s) in enumerate(zip(dis.n, dis["share_%"])):
        ax_b.text(n + 18, i, f"{int(n):,} ({s:.1f}%)", va="center", fontsize=6.7, color=INK)
    ax_b.set_yticks(ypos)
    ax_b.set_yticklabels([DISEASE_SHORT[x] for x in dis.disease_system])
    ax_b.set_xlim(0, 1040)
    ax_b.set_xticks([0, 200, 400, 600, 800])
    ax_b.set_xlabel("Studies")
    clean(ax_b, grid_axis=None)

    panel_label(ax_b, "b")

    # ---- (c) specimen classes (all included studies)
    spec_order = ["blood", "not stated", "tissue", "saliva", "other biofluid", "cells", "urine", "exosome/EV",
                  "food/water/environment", "microbial culture"]
    spec_lab = {"not stated": "Not stated", "blood": "Blood / serum / plasma", "tissue": "Tissue",
                "saliva": "Saliva", "other biofluid": "Other biofluid", "exosome/EV": "Exosomes / EVs",
                "cells": "Cells (cell lines)", "urine": "Urine", "microbial culture": "Microbial culture",
                "food/water/environment": "Food/water/env."}
    counts = corp.specimen_primary.value_counts().to_dict()
    vals = [int(counts.get(k, 0)) for k in spec_order]
    ypos = np.arange(len(spec_order))
    cols = []
    for k in spec_order:
        if k in ("cells", "microbial culture", "food/water/environment"):
            cols.append(AMBER)
        elif k == "not stated":
            cols.append("#C3C8CF")
        else:
            cols.append(TEAL)
    ax_c.barh(ypos, vals, height=0.66, color=cols, zorder=3)
    for i, v in enumerate(vals):
        ax_c.text(v + 16, i, f"{v:,}", va="center", fontsize=6.7, color=INK)
    ax_c.set_yticks(ypos)
    ax_c.set_yticklabels([spec_lab[k] for k in spec_order])
    ax_c.set_xlim(0, 720)
    ax_c.set_xticks([0, 200, 400, 600])
    ax_c.set_xlabel("Included studies")
    clean(ax_c, grid_axis=None)
    panel_label(ax_c, "c")

    # ---- (d) uptake over time
    uy = [int(y) for y in uptake.index]
    ux = np.arange(len(uy))
    ax_d.plot(ux, uptake["clinical_%"].values, color=TEAL, lw=1.6, marker="o", ms=3.6,
              mfc="white", mew=1.2, zorder=4, label="Human clinical specimen")
    ax_d.plot(ux, uptake["ml_%"].values, color=PURPLE, lw=1.6, marker="s", ms=3.4,
              mfc="white", mew=1.2, zorder=4, label="Machine learning")
    for i in ux:
        ax_d.text(i, uptake["clinical_%"].values[i] + 3.2, f"{uptake['clinical_%'].values[i]:.0f}",
                  ha="center", fontsize=6.2, color=TEAL)
        ax_d.text(i, uptake["ml_%"].values[i] - 5.4, f"{uptake['ml_%'].values[i]:.0f}",
                  ha="center", fontsize=6.2, color=PURPLE)
    ax_d.set_xticks(ux)
    ax_d.set_xticklabels([str(y) + ("*" if y == 2026 else "") for y in uy])
    ax_d.set_ylim(0, 82)
    ax_d.set_yticks([0, 20, 40, 60, 80])
    ax_d.set_ylabel("% of primary studies")
    ax_d.legend(loc="lower left", bbox_to_anchor=(0.0, 1.01), ncol=2, handlelength=1.6,
                handletextpad=0.5, borderaxespad=0.0, columnspacing=1.2)
    clean(ax_d, grid_axis=None)
    panel_label(ax_d, "d")

    save_fig(fig, "fig2_profile", multi=True, panel_labels=["a", "b", "c", "d"])


# ================================================================ Figure 3
def fig3(d):
    fmt = d["format"].set_index("recognition_format")
    el = d["elements"].set_index("element")
    fs = d["summary"]["elements"]
    mat = d["matrix_df"].copy()

    fig = plt.figure(figsize=(width_mm * MM, 166 * MM))
    gs = fig.add_gridspec(2, 2, left=0.135, right=0.985, top=0.955, bottom=0.085,
                          wspace=0.56, hspace=0.62)
    ax_a = fig.add_subplot(gs[0, 0])
    ax_b = fig.add_subplot(gs[0, 1])
    ax_c = fig.add_subplot(gs[1, 0])
    ax_d = fig.add_subplot(gs[1, 1])

    # ---- (a) recognition format composition (primary studies)
    order = ["labeled", "label-free", "mixed", "undetermined"]
    vals = [int(fmt.loc[k, "n"]) for k in order]
    xs = np.arange(len(order))
    ax_a.bar(xs, vals, width=0.64, color=[FMT_COL[k] for k in order], zorder=3)
    for x, v, k in zip(xs, vals, order):
        ax_a.text(x, v + 28, f"{v:,} ({fmt.loc[k, 'share_%']:.1f}%)", ha="center", va="bottom",
                  fontsize=6.9, fontweight="bold", color=INK)
    ax_a.set_xticks(xs)
    ax_a.set_xticklabels(["Labelled", "Label-free", "Mixed", "Not stated"])
    ax_a.set_ylim(0, 760)
    ax_a.set_yticks([0, 200, 400, 600])
    ax_a.set_ylabel("Primary studies")
    clean(ax_a, grid_axis="y")
    panel_label(ax_a, "a")

    # ---- (b) recognition elements (multi-label)
    order_e = ["antibody", "aptamer", "peptide", "dna", "mip"]
    lab_e = {"antibody": "Antibody", "aptamer": "Aptamer", "peptide": "Peptide", "dna": "DNA probe", "mip": "MIP"}
    ev = el.reindex(order_e)
    ypos = np.arange(len(order_e))[::-1]
    ax_b.barh(ypos, ev.n.values, height=0.60, color=[NAVY, TEAL, BLUE_L, BLUE_L, BLUE_L], zorder=3)
    for i, (n, s) in enumerate(zip(ev.n.values, ev["share_%"].values)):
        ax_b.text(n + 3.4, ypos[i], f"{int(n)} ({s:.1f}%)", va="center", fontsize=6.7, color=INK)
    ax_b.set_yticks(ypos)
    ax_b.set_yticklabels([lab_e[k] for k in order_e])
    ax_b.set_xlim(0, 215)
    ax_b.set_xticks([0, 50, 100, 150, 200])
    ax_b.set_xlabel("Primary studies (multi-label)")
    clean(ax_b, grid_axis=None)
    ax_b.text(0.985, 0.06,
              f"None stated: {fs['none_stated']} ({fs['none_stated']/fs['labelled_or_integrated_n']*100:.1f}%)\n"
              f"Both aptamer and antibody: {fs['both_aptamer_antibody']}",
              transform=ax_b.transAxes, ha="right", va="bottom", fontsize=6.2, color="#444444", linespacing=1.35)
    panel_label(ax_b, "b")

    # ---- (c) order sensitivity of single-element coding
    af = fs["aptamer_first"]; ab = fs["antibody_first"]
    a0, a1 = af.get("aptamer", 0), ab.get("aptamer", 0)
    b0, b1 = af.get("antibody", 0), ab.get("antibody", 0)
    ax_c.plot([0, 1], [a0, a1], color=TEAL, lw=1.5, marker="o", ms=4.4, mfc="white", mew=1.3, zorder=4, clip_on=False)
    ax_c.plot([0, 1], [b0, b1], color=NAVY, lw=1.5, marker="o", ms=4.4, mfc="white", mew=1.3, zorder=4, clip_on=False)
    ax_c.text(-0.06, b0, f"Antibody  {b0}", ha="right", va="center", fontsize=6.7, color=NAVY, fontweight="bold")
    ax_c.text(-0.06, a0, f"Aptamer  {a0}", ha="right", va="center", fontsize=6.7, color=TEAL, fontweight="bold")
    ax_c.text(1.06, b1, f"Antibody  {b1}", ha="left", va="center", fontsize=6.7, color=NAVY, fontweight="bold")
    ax_c.text(1.06, a1, f"Aptamer  {a1}", ha="left", va="center", fontsize=6.7, color=TEAL, fontweight="bold")
    ax_c.text(0.5, 100.5, f"{fs['both_aptamer_antibody']} studies mention both elements", ha="center", va="center", fontsize=6.2, color=MUTED)
    ax_c.set_xticks([0, 1])
    ax_c.set_xticklabels(["Aptamer first", "Antibody first"], fontsize=6.9)
    ax_c.set_xlim(-0.78, 1.85)
    ax_c.set_ylim(66, 134)
    ax_c.set_yticks([70, 90, 110, 130])
    ax_c.set_ylabel("Studies assigned to the element")
    ax_c.set_xlabel("Single-element precedence rule")
    clean(ax_c, grid_axis=None)
    ax_c.tick_params(axis="x", length=0)
    panel_label(ax_c, "c")

    # ---- (d) format share by disease system
    rows = ["Oncology", "Infectious", "Neuro/psychiatric", "Metabolic/endocrine", "Other clinical",
            "Cardiovascular", "Hepatic/renal", "Inflammatory/autoimmune", "Oral/dermal/wound", "Ophthalmic"]
    mm = mat.reindex(rows)
    data = mm[["labeled", "label-free", "mixed", "undetermined"]].values.astype(float)
    share = data / data.sum(axis=1, keepdims=True) * 100
    im = ax_d.imshow(share, cmap=CMAP_BLUE, aspect="auto", vmin=0, vmax=85)
    ax_d.set_xticks(range(4))
    ax_d.set_xticklabels(["Labelled", "Label-free", "Mixed", "Not stated"], fontsize=6.8)
    ax_d.set_yticks(range(len(rows)))
    ax_d.set_yticklabels([DISEASE_SHORT[r].replace("/autoimmune", "").replace("/endocrine", "") for r in rows], fontsize=6.8)
    for i in range(share.shape[0]):
        for j in range(share.shape[1]):
            ax_d.text(j, i, f"{share[i, j]:.0f}", ha="center", va="center", fontsize=6.5,
                      color="white" if share[i, j] > 52 else "#1A1A1A")
    ax_d.set_xlim(-0.5, 3.5)
    ax_d.tick_params(length=0)
    for sp in ax_d.spines.values():
        sp.set_visible(False)
    ax_d.set_xlabel("Share of format within disease system (%)")
    ax_d.xaxis.set_label_coords(0.5, -0.135)
    for xg in np.arange(-0.5, 4, 1):
        ax_d.axvline(xg, color="white", lw=0.9)
    for yg in np.arange(-0.5, len(rows), 1):
        ax_d.axhline(yg, color="white", lw=0.9)
    panel_label(ax_d, "d")

    save_fig(fig, "fig3_formats", multi=True, panel_labels=["a", "b", "c", "d"])


# ================================================================ Figure 4
def fig4(d):
    rep = d["rep"].set_index("recognition_format")
    summ = d["summary"]["reporting_primary"]
    diag = d["summary"]["reporting_diagnostic"]
    cols = [("labeled", "Labelled"), ("label-free", "Label-free"), ("mixed", "Mixed"), ("undetermined", "Not stated")]
    rows = [
        ("metric_reported", "Discrimination metric"),
        ("lod_reported", "Limit of detection"),
        ("validation_any", "Any validation design"),
        ("validation_external", "External validation"),
        ("validation_internal", "Internal validation"),
        ("reference_standard", "Reference standard"),
        ("internal_standard", "Internal standard"),
        ("rsd_reported", "RSD / reproducibility"),
        ("ci_reported", "Confidence interval"),
        ("blinded", "Blinding"),
        ("preprocessing_reported", "Preprocessing reported"),
        ("sample_size_mentioned", "Sample size reported"),
    ]
    data = np.array([[rep.loc[c, k + "_%"] for c, _ in cols] + [summ[k + "_%"], diag[k + "_%"]]
                     for k, _ in rows], dtype=float)

    fig = plt.figure(figsize=(183 * MM, 132 * MM))
    ax = fig.add_axes([0.185, 0.135, 0.69, 0.80])
    im = ax.imshow(data, cmap=CMAP_BLUE, aspect="auto", vmin=0, vmax=60)
    ax.set_xticks(range(6))
    ax.set_xticklabels([f"{lab}\n(n = {int(rep.loc[c, 'n']):,})" for c, lab in cols]
                       + [f"All primary\n(n = {summ['n']:,})", f"Diagnostic-intent\n(n = {diag['n']:,})"], fontsize=6.4)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([lab for _, lab in rows], fontsize=6.9)
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            v = data[i, j]
            ax.text(j, i, f"{v:.1f}", ha="center", va="center", fontsize=6.4,
                    color="white" if v > 40 else "#1A1A1A")
    ax.tick_params(length=0)
    for sp in ax.spines.values():
        sp.set_visible(False)
    for xg in np.arange(-0.5, 6, 1):
        ax.axvline(xg, color="white", lw=0.9)
    for yg in np.arange(-0.5, len(rows), 1):
        ax.axhline(yg, color="white", lw=0.9)
    ax.axhline(1.5, color="#FFFFFF", lw=1.6)
    ax.axhline(5.5, color="#FFFFFF", lw=1.6)
    ax.axvline(3.5, color="#7A828C", lw=1.3)
    cax = fig.add_axes([0.892, 0.135, 0.016, 0.80])
    cb = fig.colorbar(im, cax=cax)
    cb.set_label("% of studies (abstract level)", fontsize=6.7)
    cb.ax.tick_params(labelsize=6.1, length=2, width=0.5)
    cb.outline.set_visible(False)
    ax.set_xlabel("Recognition format (primary studies) and analysis population", fontsize=7.0)
    ax.xaxis.set_label_coords(0.5, -0.12)
    save_fig(fig, "fig4_reporting")


# ================================================================ Figure 5
def fig5(d):
    casc = d["cascade"].copy()
    prim = int(casc.n.iloc[0])
    labels = ["Diagnostic-intent primary studies", "Human clinical specimen", "Discrimination metric reported",
              "Reference standard described", "Validation design described"]
    vals = casc.n.astype(int).values
    pct_prim = casc["%_of_primary"].values
    pct_prev = casc["%_of_previous"].values
    ext = d["summary"]["external_validation"]

    fig = plt.figure(figsize=(width_mm * MM, 104 * MM))
    ax = fig.add_axes([0.285, 0.205, 0.695, 0.72])
    y = np.arange(len(labels))[::-1]
    cols = [NAVY_D, NAVY, "#2E5F8C", "#4C7FA8", RED]
    ax.axhspan(-0.50, 0.50, color="#FBF1F2", zorder=0)
    ax.barh(y, vals, height=0.62, color=cols, zorder=3)
    n_final = int(vals[-1])
    p_final = float(pct_prim[-1])
    n_all_primary = int(d["summary"]["reporting_primary"]["n"])
    p_all = n_final / n_all_primary * 100
    for yi, v, p1, p0 in zip(y, vals, pct_prim, pct_prev):
        if yi == 0:
            ax.text(38, yi, f"{n_final}", va="center", ha="left", fontsize=12.0, fontweight="bold", color=RED)
            ax.text(140, yi + 0.02, f"studies ({p_final:.1f}% of diagnostic-intent primary; {p_all:.1f}% of all primary)",
                    va="center", ha="left", fontsize=7.4, fontweight="bold", color=RED)
            ax.text(38, yi - 0.34, "human clinical specimen + metric + reference standard + validation design",
                    va="center", ha="left", fontsize=6.0, color="#6B4A50")
        else:
            extra = "" if np.isnan(p0) else f"  \u00b7  {p0:.1f}% of prior"
            ax.text(v + 26, yi, f"{v:,} ({p1:.1f}% of diagnostic-intent primary{extra})", va="center", fontsize=6.8, color=INK)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=7.0)
    ax.set_xlim(0, prim * 1.66)
    ax.set_xticks([0, 500, 1000, 1500])
    ax.set_xlabel("Diagnostic-intent primary studies")
    clean(ax, grid_axis=None)
    ax.tick_params(axis="y", length=0)
    ax.text(0.0, -0.78, "Each stage is a strict subset of the stage above.",
            transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=6.0, color=MUTED)
    ax.text(1.0, -0.78, f"External validation: {ext['n']} studies ({ext['pct']:.1f}%)",
            transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=6.0, color=MUTED)
    ax.set_ylim(-1.05, len(labels) - 0.38)
    save_fig(fig, "fig5_cascade")


# ================================================================ Figure 6
def fig6(d):
    ft = d["ft"].copy()
    names = {"metric_reported": "Discrimination metric", "lod_reported": "Limit of detection",
             "validation_any": "Any validation design", "validation_external": "External validation",
             "validation_internal": "Internal validation",
             "reference_standard": "Reference standard", "internal_standard": "Internal standard",
             "rsd_reported": "RSD / reproducibility", "ci_reported": "Confidence interval",
             "blinded": "Blinding", "preprocessing_reported": "Preprocessing reported",
             "sample_size_mentioned": "Sample size reported"}
    ft["label"] = ft.item.map(names)
    ft = ft.sort_values("fulltext_%", ascending=True).reset_index(drop=True)
    y = np.arange(len(ft))
    n_ret = int(d["ftsum"]["retrieved"])

    fig = plt.figure(figsize=(width_mm * MM, 140 * MM))
    ax = fig.add_axes([0.215, 0.19, 0.70, 0.76])
    for yi, row in ft.iterrows():
        ax.plot([row["abstract_%"], row["fulltext_%"]], [yi, yi], color="#C9CFD6", lw=1.4, zorder=1)
    ax.scatter(ft["abstract_%"], y, s=30, facecolor="white", edgecolor="#8B929B", linewidth=0.9,
               zorder=3, label="Abstract")
    ax.scatter(ft["fulltext_%"], y, s=34, color=NAVY, edgecolor="white", linewidth=0.6,
               zorder=4, label="Full text")
    for yi, row in ft.iterrows():
        a, f = row["abstract_%"], row["fulltext_%"]
        if f >= 80:
            ax.text(f - 2.2, yi + 0.22, f"{f:.1f}", va="bottom", ha="right", fontsize=6.7, color=NAVY, fontweight="bold")
        else:
            ax.text(f + 2.2, yi, f"{f:.1f}", va="center", ha="left", fontsize=6.7, color=NAVY, fontweight="bold")
        if a >= 9:
            ax.text(a - 2.2, yi, f"{a:.1f}", va="center", ha="right", fontsize=6.5, color="#6B7280")
        else:
            ax.text(a, yi + 0.30, f"{a:.1f}", va="bottom", ha="center", fontsize=6.3, color="#6B7280")
        ax.text(97.0, yi, f"+{f - a:.1f}", va="center", ha="right", fontsize=6.7, color="#333333")
    ax.set_yticks(y)
    ax.set_yticklabels(ft["label"], fontsize=7.0)
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.7, len(ft) - 0.3)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.set_xlabel(f"% of studies (n = {n_ret} of {d['ftsum']['sampled']} open-access papers)")
    clean(ax, grid_axis=None)
    ax.tick_params(axis="y", length=0)
    ax.text(97.0, len(ft) - 0.42, "\u0394 (pp)", ha="right", va="bottom", fontsize=6.6, color=MUTED)
    handles = [plt.Line2D([], [], marker="o", ls="none", ms=4.2, mfc="white", mec="#8B929B", mew=0.9, label="Abstract"),
               plt.Line2D([], [], marker="o", ls="none", ms=4.2, color=NAVY, label="Full text")]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.56, 0.012), ncol=2,
               handletextpad=0.35, columnspacing=1.4, borderaxespad=0.0, frameon=False)
    save_fig(fig, "fig6_fulltext")


# ================================================================ Figure 7
def fig7():
    fig = plt.figure(figsize=(width_mm * MM, 134 * MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

    A = [("A1", "Substrate identity and batch", "material \u00b7 geometry \u00b7 batch/lot"),
         ("A2", "Acquisition and calibration", "\u03bbex \u00b7 power \u00b7 integration \u00b7 calibration"),
         ("A3", "Limit of detection and linear range", "definition \u00b7 matrix \u00b7 linearity"),
         ("A4", "Repeatability and reproducibility", "spot \u00b7 assay \u00b7 batch RSD"),
         ("A5", "Internal standard or referencing", "peak ratio \u00b7 ratiometric"),
         ("A6", "Selectivity, matrix effects and recovery", "interferents \u00b7 matrix \u00b7 spike recovery")]
    C = [("C1", "Cohort and specimen description", "n \u00b7 prevalence \u00b7 storage"),
         ("C2", "Reference standard and blinding", "truth standard \u00b7 blinded readers"),
         ("C3", "Patient-level data partitioning", "patient-level split \u00b7 no leakage"),
         ("C4", "Independent or external validation", "held-out \u00b7 external \u00b7 multicentre"),
         ("C5", "Performance metrics with uncertainty", "prespecified threshold \u00b7 95% CI"),
         ("C6", "Transparency and reproducibility", "flow \u00b7 protocol \u00b7 code/data")]

    Y0, Y1 = 12.5, 94.5
    L0, L1 = 1.5, 35.2
    CX0, CX1 = 37.8, 61.2
    CEN = (CX0 + CX1) / 2
    R0, R1 = 63.8, 97.5

    def domain_card(x0, x1, items, main, tint, border, title, subtitle, mapping):
        shadow_card(ax, x0, Y0, x1 - x0, Y1 - Y0, fc=tint, ec=border, lw=0.9, r=1.5)
        hh = 11.8
        ax.add_patch(FancyBboxPatch((x0, Y1 - hh), x1 - x0, hh, boxstyle="round,pad=0,rounding_size=1.5",
                                    facecolor=main, edgecolor="none", zorder=3))
        ax.add_patch(Rectangle((x0, Y1 - hh), x1 - x0, hh - 1.5, facecolor=main, edgecolor="none", zorder=3))
        ax.text(x0 + 2.8, Y1 - 4.4, title, fontsize=8.8, color="white", fontweight="bold", va="center", zorder=5)
        ax.text(x0 + 2.8, Y1 - 8.7, subtitle, fontsize=6.4, color="white", alpha=0.88, va="center", zorder=5)
        ys = [76.8 - i * 9.7 for i in range(6)]
        for i, ((code, name, desc), y) in enumerate(zip(items, ys)):
            ax.add_patch(Circle((x0 + 3.5, y), 1.85, facecolor=main, edgecolor="white", lw=0.9, zorder=5))
            ax.text(x0 + 3.5, y, code, fontsize=6.5, color="white", fontweight="bold", ha="center", va="center", zorder=6)
            ax.text(x0 + 6.5, y + 1.1, name, fontsize=7.4, fontweight="bold", color=INK, va="center", zorder=5)
            ax.text(x0 + 6.5, y - 1.65, desc, fontsize=6.3, color="#555B63", va="center", zorder=5)
            if i < 5:
                ax.plot([x0 + 2.2, x1 - 2.2], [y - 4.85, y - 4.85], color="#E4E8EC", lw=0.55, zorder=4)
        ax.plot([x0 + 2.2, x1 - 2.2], [24.0, 24.0], color="#DDE3EA", lw=0.7, zorder=4)
        ax.text(x0 + 2.8, 22.1, "MAPS TO", fontsize=6.0, fontweight="bold", color=MUTED, va="center", zorder=5)
        for k, line in enumerate(mapping):
            ax.text(x0 + 2.8, 19.8 - k * 2.55, line, fontsize=6.6, color="#3A3F45", va="center", zorder=5)

    domain_card(L0, L1, A, NAVY, "#F2F6FA", NAVY, "Analytical validation (A1\u2013A6)", "measurement and assay",
                ["GAP \u00b7 ICH Q2(R2)", "Eurachem guides"])
    domain_card(R0, R1, C, RED, "#FBF3F4", RED, "Clinical validation (C1\u2013C6)", "cohort and evidence",
                ["STARD 2015 \u00b7 TRIPOD+AI \u00b7 QUADAS-2", "PROBAST \u00b7 CLAIM 2024"])

    # central biosensor chain
    shadow_card(ax, CX0, Y0, CX1 - CX0, Y1 - Y0, fc="#FAFAF8", ec="#D9DFE6", lw=0.8, r=1.5)
    ax.text(CEN, 91.4, "SERS BIOSENSOR CHAIN", fontsize=8.2, fontweight="bold", ha="center", va="center", color=INK)
    ax.text(CEN, 88.6, "five stages from specimen to decision", fontsize=6.1, ha="center", va="center", color=MUTED)
    nodes = [("droplet", "Target & specimen", "analyte \u00b7 matrix"),
             ("antibody", "Recognition element", "antibody \u00b7 aptamer \u00b7 probe"),
             ("particles", "Plasmonic substrate", "nanostructure \u00b7 hot spots"),
             ("spectrum", "Signal & analysis", "spectrum \u00b7 preprocessing"),
             ("network", "Diagnostic model", "classifier \u00b7 decision rule")]
    cy = [79.0, 66.6, 54.2, 41.8, 29.4]
    for i, ((icon, name, desc), y) in enumerate(zip(nodes, cy)):
        ax.add_patch(FancyBboxPatch((39.0, y - 4.5), 21.0, 9.0, boxstyle="round,pad=0,rounding_size=1.1",
                                    facecolor="white", edgecolor="#D3DAE2", lw=0.8, zorder=4))
        ax.add_patch(Circle((41.9, y), 1.95, facecolor="#EAF2F6", edgecolor="none", zorder=5))
        draw_icon(ax, icon, 41.9, y, 1.3, NAVY, lw=0.85)
        ax.text(44.9, y + 1.1, name, fontsize=7.4, fontweight="bold", color=INK, va="center", zorder=5)
        ax.text(44.9, y - 1.65, desc, fontsize=6.1, color="#555B63", va="center", zorder=5)
        if i < 4:
            ax.add_patch(FancyArrowPatch((CEN, y - 4.8), (CEN, cy[i + 1] + 4.8), arrowstyle="-|>",
                                         mutation_scale=9, lw=1.1, color="#7A828C", zorder=3))
    ax.text(CEN, 19.6, "A-items: measurement and assay;", fontsize=6.3, color="#4A5058", ha="center", va="center")
    ax.text(CEN, 17.0, "C-items: clinical evidence.", fontsize=6.3, color="#4A5058", ha="center", va="center")

    ax.text(CEN, 5.8, "Definitions, minimum acceptable information, example sentences and applicable formats: Table 6  \u00b7  mapping shows the principal existing guidance",
            fontsize=6.7, color=MUTED, ha="center", va="center")
    save_fig(fig, "fig7_framework")


def main():
    d = load()
    fig1(d); fig2(d); fig3(d); fig4(d); fig5(d); fig6(d); fig7()
    print("all figures done")


if __name__ == "__main__":
    main()
