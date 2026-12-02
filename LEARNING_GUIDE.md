# Learning guide: how to work through this project

The aim is that by the deadline (22 Jan 2027) you can **explain every line of this project without notes**. MBZUAI holds a technical interview and an entrance exam, and Dr Khan will ask about this work. A project you can't explain hurts your application more than having no project at all.

---

## 0. Setup (Day 1, about 1 hour)
1. Install **Miniconda** (or Anaconda) for your operating system.
2. Open a terminal (Anaconda Prompt on Windows) and run:
   ```bash
   conda create -n crc python=3.11 -y
   conda activate crc
   cd path/to/crc-microbiome-ml
   pip install -r requirements.txt
   python src/download_data.py
   jupyter lab
   ```
3. Open `notebooks/01_data_and_diversity.ipynb`. Click **Kernel → Restart & Run All**. If it finishes without errors, your setup works.
4. Create a free **GitHub** account. You'll publish the project in Week 6.

## How to study each lesson (this is what actually makes you learn)
1. **Clear all outputs first** (Edit → Clear All Outputs). The notebooks come pre-run so you can see the expected results, but you'll learn much more by running them yourself.
2. Run **one cell at a time**. Before each run, **say out loud what you expect to happen**. Then check.
3. Whenever you see a new function (`groupby`, `crosstab`, `cross_val_score`, ...), type `help(function)` or search the documentation, and play with it in a new cell.
4. **Retype the key code yourself** instead of copy-pasting: the PERMANOVA function, the leakage demo, the LOSO loop. Typing builds memory.
5. Answer every **"Check your understanding"** question in writing, in a new markdown cell.
6. Do at least two of the **"Try it yourself"** exercises per lesson. These are where real understanding comes from.
7. Bring anything you can't solve back to me (Claude) and I'll explain it. Paste the code, the error, and what you expected.

## Week-by-week plan
| Week | Dates | Lesson | Also do |
|---|---|---|---|
| 1 | Dec 2–8 | Setup + **Lesson 1** | Email Dr Khan; email admissions about PharmD eligibility; ask your UM supervisor for an expected-graduation letter |
| 2 | Dec 9–15 | **Lesson 2** | Read Wirbel 2019 (Nature Medicine), at least the abstract, Fig. 1–4 and the discussion |
| 3 | Dec 16–22 | **Lesson 3** | Watch StatQuest videos: logistic regression, regularisation (LASSO), ROC/AUC, cross-validation, random forests |
| 4 | Dec 23–29 | **Lesson 4** | Holiday buffer. Do the per-study standardisation exercise |
| 5 | Dec 30–Jan 5 | **Lesson 5** | Read one review on *F. nucleatum* and CRC. Ask referees for letters **now** |
| 6 | Jan 6–12 | Polish | Rewrite the README in your own words; push to GitHub; practise the interview questions below |
| 7 | Jan 13–22 | Apply | Research statement (cite this project); submit by **18–19 Jan** |

**Entrance exam prep, alongside the lessons (30 minutes a day):** Python basics (lists, loops, functions, pandas), probability (Bayes' rule, distributions), linear algebra (vectors, matrices, eigenvalues: PCoA uses them!), and basic ML concepts.

---

## Interview practice: answer these aloud in under 2 minutes each
1. **"Tell me about this project."** (Question → data → method → main finding → limitation. Practise until it's smooth.)
2. Why did you choose LASSO? What does the L1 penalty do?
3. What is AUROC? Why not accuracy?
4. What is data leakage? Give the example from your project.
5. Why did performance drop for the US study? How would you investigate?
6. Why is leave-one-study-out better than ordinary cross-validation here?
7. What is PERMANOVA and what did it show?
8. Does your result show that *Fusobacterium* causes cancer?
9. If you had 6 more months, what would you add? (Multi-omics, functional profiles, host genomics/epigenomics. Link this to Dr Khan's research!)
10. How does this connect to your MSc (hypertension microbiome) and your pharmacy background?

### Answer hints (try first, then check)
- **LASSO:** adds λ·Σ|β| to the loss → many coefficients become exactly 0 → automatic feature selection; useful when features (614) ≈ samples (575).
- **AUROC:** probability that a random case scores higher than a random control; threshold-independent; 0.5 = chance.
- **Leakage:** feature selection on all samples before CV → AUROC 0.68 on random labels; inside the pipeline → 0.49.
- **US drop:** candidates are a batch effect (older collection, long storage, different processing), population/diet differences, and smaller n. Investigate with PCoA of US vs others, per-study standardisation, and checking whether the top markers are detected in US samples.
- **Causation:** no. A case–control design shows association, and the tumour itself may change the microbiome. Correct wording: "*F. nucleatum* is consistently enriched in CRC patients across five populations."

## Being honest about how this was built
The README says the code was developed with an AI assistant and that you ran, checked and interpreted everything. **Make that statement true** by working through every lesson. Admissions committees and supervisors generally accept AI-assisted coding. What matters to them is that you understand the work, and they will test that in the interview.
