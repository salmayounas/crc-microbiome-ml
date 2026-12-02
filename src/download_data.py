"""Download the public CRC metagenomics data used in this project.

Source: Wirbel J. et al. (2019) "Meta-analysis of fecal metagenomes reveals
global microbial signatures that are specific for colorectal cancer."
Nature Medicine 25, 679-689. Data deposited on Zenodo by the authors.

Run from the project root:
    python src/download_data.py
"""
from pathlib import Path
from urllib.request import urlretrieve

BASE = "https://zenodo.org/api/files/fe65c9e1-6449-48a3-b001-6c394902a512/"
FILES = ["meta_all.tsv", "species_profiles_g2_l75_motus2.0.0.tsv"]

out = Path(__file__).resolve().parents[1] / "data"
out.mkdir(exist_ok=True)
for f in FILES:
    target = out / f
    if target.exists():
        print(f"already have {f}")
        continue
    print(f"downloading {f} (the species table is ~70 MB) ...")
    urlretrieve(BASE + f, target)
print("done ->", out)
