"""Helper functions shared by the notebooks.

Each function is small on purpose: read them! Every step here is explained
in the lesson notebook where it is first used.
"""
from pathlib import Path

import numpy as np
import pandas as pd
import sklearn
from scipy.spatial.distance import pdist, squareform
from sklearn.linear_model import LogisticRegression

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FIGS = ROOT / "figures"
RESULTS = ROOT / "results"

STUDIES = ["AT-CRC", "CN-CRC", "DE-CRC", "FR-CRC", "US-CRC"]
SEED = 42


# --------------------------------------------------------------------------
# 1. Loading
# --------------------------------------------------------------------------
def load_data():
    """Return (counts, meta).

    counts : DataFrame, samples x species, raw read counts (mOTUs v2)
    meta   : DataFrame indexed by sample ID, only CRC cases and controls
             from the five study populations (cohorts) used by Wirbel et al.
    """
    meta = pd.read_csv(DATA / "meta_all.tsv", sep="\t")
    meta = meta[meta["Study"].isin(STUDIES) & meta["Group"].isin(["CTR", "CRC"])]
    meta = meta.set_index("Sample_ID")

    counts = pd.read_csv(DATA / "species_profiles_g2_l75_motus2.0.0.tsv",
                         sep="\t", index_col=0)
    counts = counts[meta.index].T          # rows = samples, columns = species
    return counts, meta


# --------------------------------------------------------------------------
# 2. Pre-processing
# --------------------------------------------------------------------------
def relative_abundance(counts):
    """Divide each sample by its total reads so every row sums to 1."""
    return counts.div(counts.sum(axis=1), axis=0)


def filter_species(rel, min_prevalence=0.10, min_max_abundance=1e-3):
    """Keep species present in >=10% of samples AND reaching >=0.1% somewhere.

    This filter never looks at the labels (CRC/CTR), so it cannot leak label
    information into the model. It only removes rare noise.
    """
    prevalence = (rel > 0).mean()
    keep = (prevalence >= min_prevalence) & (rel.max() >= min_max_abundance)
    return rel.loc[:, keep]


def log_transform(rel, pseudocount=1e-6):
    """log10(x + pseudocount): squashes the huge dynamic range of abundances."""
    return np.log10(rel + pseudocount)


def short_name(species_label):
    """'Fusobacterium nucleatum [ref_mOTU_v2_0776]' -> 'Fusobacterium nucleatum'."""
    return species_label.split(" [")[0]


# --------------------------------------------------------------------------
# 3. Diversity
# --------------------------------------------------------------------------
def shannon(rel):
    """Shannon diversity H = -sum(p * ln p) for every sample (row)."""
    p = rel.values
    with np.errstate(divide="ignore", invalid="ignore"):
        h = -np.nansum(np.where(p > 0, p * np.log(p), 0.0), axis=1)
    return pd.Series(h, index=rel.index, name="shannon")


def pcoa(rel, metric="braycurtis", n_components=2):
    """Principal Coordinates Analysis (classical MDS) written out by hand.

    1. distance matrix D between all pairs of samples
    2. double-centre  B = -1/2 * J D^2 J
    3. eigen-decompose B; coordinates = eigenvectors * sqrt(eigenvalues)
    """
    D = squareform(pdist(rel.values, metric=metric))
    n = D.shape[0]
    J = np.eye(n) - np.ones((n, n)) / n
    B = -0.5 * J @ (D ** 2) @ J
    vals, vecs = np.linalg.eigh(B)
    order = np.argsort(vals)[::-1]
    vals, vecs = vals[order], vecs[:, order]
    coords = vecs[:, :n_components] * np.sqrt(np.clip(vals[:n_components], 0, None))
    explained = vals[:n_components] / vals[vals > 0].sum()
    cols = [f"PCo{i+1}" for i in range(n_components)]
    return pd.DataFrame(coords, index=rel.index, columns=cols), explained, D


# --------------------------------------------------------------------------
# 4. Models
# --------------------------------------------------------------------------
def lasso_logistic(C=0.1):
    """L1-penalised ("LASSO") logistic regression.

    scikit-learn changed how L1 is requested in version 1.8, so we pick the
    right syntax for whatever version you have installed.
    """
    major, minor = (int(x) for x in sklearn.__version__.split(".")[:2])
    common = dict(C=C, solver="liblinear", class_weight="balanced",
                  max_iter=5000, random_state=SEED)
    if (major, minor) >= (1, 8):
        return LogisticRegression(l1_ratio=1.0, **common)
    return LogisticRegression(penalty="l1", **common)
