# -*- coding: utf-8 -*-
"""
15_fix_reference_links.py
Normalise every reference in notes/refs_pool.json:
  * correct metadata errors found during multi-source verification
    (missing volume/pages, article numbers, abbreviated journal names,
    unverified ICH correction dates, Eurachem URLs)
  * append a real, resolvable link to every reference:
        https://doi.org/<DOI>            for the 91 DOI-bearing references
        official <https://...> URL       for the 3 standards/reports
Usage: python 15_fix_reference_links.py
Backup: notes/refs_pool_before_linkfix.json
"""
import io
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTES = os.path.join(ROOT, "notes")
POOL = os.path.join(NOTES, "refs_pool.json")
BAK = os.path.join(NOTES, "refs_pool_before_linkfix.json")

FIX = {
    # --- metadata corrections from Crossref / OpenAlex / Europe PMC / publisher checks ---
    "shippdw2017": "Shipp DW, Sinjab F, Notingher I. Raman spectroscopy: techniques and applications in the life sciences. Advances in Optics and Photonics. 2017;9(2):315-428.",
    "qianxm2008": "Qian XM, Nie SM. Single-molecule and single-nanoparticle SERS: from fundamental mechanisms to biomedical applications. Chemical Society Reviews. 2008;37(5):912-920.",
    "guerrinil2012": "Guerrini L, Graham D. Molecularly-mediated assemblies of plasmonic nanoparticles for Surface-Enhanced Raman Spectroscopy applications. Chemical Society Reviews. 2012;41(21):7085-7107.",
    "lix2012": "Li X, Yang T, Lin J. Spectral analysis of human saliva for detection of lung cancer using surface-enhanced Raman spectroscopy. Journal of Biomedical Optics. 2012;17(3):037003.",
    "fengs2015": "Feng S, Huang S, Lin D, et al. Surface-enhanced Raman spectroscopy of saliva proteins for the noninvasive differentiation of benign and malignant breast tumors. International Journal of Nanomedicine. 2015;10:537-547.",
    "jermynm2015": "Jermyn M, Mok K, Mercier J, et al. Intraoperative brain cancer detection with Raman spectroscopy in humans. Science Translational Medicine. 2015;7(274):274ra19.",
    "beeramr2023": "Beeram R, Vepa KR, Soma VR. Recent Trends in SERS-Based Plasmonic Sensors for Disease Diagnostics, Biomolecules Detection, and Machine Learning Techniques. Biosensors. 2023;13(3):328.",
    "aoj2023": "Ao J, Shao X, Liu Z, et al. Stimulated Raman Scattering Microscopy Enables Gleason Scoring of Prostate Core Needle Biopsy by a Convolutional Neural Network. Cancer Research. 2023;83(4):641-651.",
    "hollont2023": "Hollon T, Jiang C, Chowdury A, et al. Artificial-intelligence-based molecular classification of diffuse gliomas using rapid, label-free optical imaging. Nature Medicine. 2023;29(4):828-832.",
    # --- standards / reports: official URLs verified live (HTTP 200) on 2026-12-22 ---
    "internationalcouncilforharmonisationich2023": "International Council for Harmonisation (ICH). ICH Harmonised Guideline: Validation of Analytical Procedures Q2(R2). Final version, adopted 1 November 2023 (error corrections 30 November 2023 and 4 April 2025). Geneva: ICH; 2023. https://ich.org/guidelines/q2/",
    "barwickv2026": "V. Barwick and K. C. Tsimillis (Eds), Eurachem/CITAC: Guide to Quality in Analytical Chemistry: An Aid to Accreditation (4th ed. 2026). ISBN 978-0-948926-40-2. Available from https://www.eurachem.org/index.php/publications/guides/qa",
    "cantwellhed2025": "H. Cantwell (ed.) Eurachem Guide: The Fitness for Purpose of Analytical Methods – A Laboratory Guide to Method Validation and Related Topics (3rd ed. 2025). Available from https://www.eurachem.org/index.php/publications/guides/mv",
}
STANDARDS = set(FIX) - {"shippdw2017", "qianxm2008", "guerrinil2012", "lix2012", "fengs2015",
                         "jermynm2015", "beeramr2023", "aoj2023", "hollont2023"}


def main():
    if not os.path.exists(BAK):
        shutil.copy(POOL, BAK)
    pool = json.load(open(POOL, encoding="utf-8"))
    ver = {}
    vp = os.path.join(NOTES, "ref_verification.json")
    if os.path.exists(vp):
        ver = json.load(open(vp, encoding="utf-8"))
    changed = []
    for k, v in pool.items():
        old = v["citation"].strip()
        cit = FIX.get(k, old)
        if k in STANDARDS:
            # URL already appended in FIX; record explicit url field
            m = re.search(r"(https?://\S+)$", cit)
            if m:
                v["url"] = m.group(1)
            v["citation"] = cit
        else:
            doi = (ver.get(k, {}).get("doi") or v.get("doi") or "").strip()
            cr_doi = ((ver.get(k, {}).get("crossref") or {}).get("doi") or "").strip()
            doi = cr_doi or doi
            # strip any existing link / doi token at the end
            cit = re.sub(r"\s*(doi:\s*10\.\S+|https?://\S+)\s*\.?\s*$", "", cit).rstrip(". ")
            if not cit.endswith("."):
                cit += "."
            link = "https://doi.org/" + doi
            v["citation"] = cit + " " + link
            v["doi"] = doi
            v["url"] = link
        if v["citation"] != old:
            changed.append(k)
    json.dump(pool, open(POOL, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("updated citations:", len(changed))
    # sanity: every citation ends with a URL
    bad = [k for k, v in pool.items() if not re.search(r"https?://\S+$", v["citation"].strip())]
    print("without trailing URL:", bad)
    print("with doi:", sum(1 for v in pool.values() if v.get("doi")), "| with url:", sum(1 for v in pool.values() if v.get("url")))


if __name__ == "__main__":
    main()
