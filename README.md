# Gut microbiome signatures of colorectal cancer: do they generalise across countries?

A reproducible Python re-analysis of public shotgun metagenomes from **575 people (285 colorectal cancer, 290 controls) in five countries** (Austria, China, France, Germany, USA), testing whether a machine-learning classifier trained in some populations still detects CRC in a population it has never seen.

**Author:** Salma Younas, PharmD · MSc researcher, Faculty of Pharmacy, Universiti Malaya

![validation](figures/04_validation_comparison.png)

## Key results
| Question | Result |
|---|---|
| What explains more microbiome variation, study population or CRC? | Study population: PERMANOVA R² = 0.068 vs 0.010 for CRC status (~7× more) |
| How many species differ between CRC and controls? | 170 of 614 species at FDR q < 0.05 (87 enriched, 83 depleted in CRC) |
| How well does a model detect CRC (pooled 5-fold CV)? | AUROC 0.88 (LASSO, nested CV) · 0.87 (Random Forest) |
| Does it work in an unseen country (leave-one-study-out)? | AUROC 0.74–0.96 (LASSO); the US study is the consistent outlier |
| Which species drive the prediction? | 43 species selected in ≥70% of 100 subsampled LASSO fits, led by *Bacteroides fragilis*, *Fusobacterium nucleatum*, *Parvimonas micra*, *Gemella morbillorum* and *Peptostreptococcus stomatis* |

**Main points**
1. Study population changes the microbiome more than CRC does, so validating within one study gives an optimistic picture of performance.
2. Training on several populations makes the model more robust. For 4 of 5 studies, a model trained on the *other four* matched or beat a model trained within the study itself.
3. A leakage experiment showed that selecting features before cross-validation gives AUROC ≈ 0.68 on **randomly shuffled labels**. When selection is done correctly inside the cross-validation loop, the result is ≈ 0.49.

## Project structure
```
notebooks/
  01_data_and_diversity.ipynb          relative abundance, Shannon, Bray-Curtis PCoA, PERMANOVA
  02_differential_abundance.ipynb      Mann-Whitney + FDR, volcano plot, per-study consistency
  03_machine_learning_and_leakage.ipynb  LASSO / RF, nested CV, ROC, data-leakage demo
  04_cross_study_validation.ipynb      study-to-study transfer matrix, leave-one-study-out
  05_interpretation_and_writeup.ipynb  coefficients, selection stability, RF importance
src/crcml.py           shared helper functions (loading, filtering, diversity, PCoA, models)
src/download_data.py   downloads the public data from Zenodo
figures/  results/     generated outputs
```

## How to reproduce
```bash
pip install -r requirements.txt
python src/download_data.py        # ~70 MB
jupyter lab                         # run notebooks 01 -> 05 in order
```
Runtime: a few minutes in total on a laptop.

## Data and credit
All data are from **Wirbel J, Pyl PT, Kartal E, et al. "Meta-analysis of fecal metagenomes reveals global microbial signatures that are specific for colorectal cancer." *Nature Medicine* 25, 679–689 (2019)**. Species profiles (mOTUs v2) and metadata were obtained from the authors' Zenodo deposit. This project is an independent re-analysis for learning purposes. The original studies and their participants deserve full credit.

## Limitations
This is a re-analysis of existing case–control data, with no new samples and no prospective validation. Associations are not causal. Possible confounders (age, BMI, diet, medications such as antibiotics or PPIs) were not adjusted for. The analysis uses taxonomic profiles only, with no functional data.

## Note on tools
Code was developed with the help of an AI assistant (Claude). I ran every analysis, checked the outputs, and wrote the interpretation myself.
