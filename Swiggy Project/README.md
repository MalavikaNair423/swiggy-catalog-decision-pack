# Swiggy Restaurant Catalog Decision Pack

Decision Pack answering which cuisines and price tiers drive monthly orders across Swiggy's Tier-1 restaurant listings (synthetic dataset), which three cuisines deserve more catalog investment, and how robust that recommendation is under alternative weighting priorities and AI-assisted communication.

**Deliverable format:** Text-only repository on branch `main`. All money is written in Indian Rupees (`INR`). No `data/` folder, images, PDFs, slides, videos, audio files, or external links are committed.

---

## Repository Structure

```text
.
├── README.md                    # Front door: run order, fingerprint, rule rationales, AI-help disclosure
├── requirements.txt             # Exact package versions used (pandas, numpy, scipy)
├── generate_data.py             # Provided synthetic data generator (committed verbatim)
├── helpers.py                   # Provided helper functions (committed verbatim)
├── code/
│   ├── part_a.py                # Part A: load, fingerprint, audit, clean, Tier-1 filter, price tiers
│   ├── part_b.py                # Part B: cuisine/tier/cell tables and two Welch t-tests
│   └── part_c.py                # Part C: z-score investment index and weight sensitivity check
├── outputs/
│   ├── fingerprint.txt
│   ├── part_a_results.txt
│   ├── part_b_results.txt
│   ├── part_c_results.txt
│   ├── part_b_cuisine_table.csv
│   ├── part_b_tier_table.csv
│   ├── part_b_cell_table.csv
│   └── part_c_scores.csv
├── docs/
│   ├── kpi_tree.md              # Part A.2
│   ├── data_dictionary.md       # Part A.3
│   ├── part_b_findings.md       # Part B.3
│   ├── part_c_findings.md       # Part C.3
│   ├── chart_spec.md            # Part D.3
│   └── executive_memo.md        # Part D.4 (max 300 words)
└── agent/
    ├── agent_spec.md            # Part D.1
    ├── grounding_pack.md        # Part D.1
    ├── baseline_run.md          # Part D.2 (paste verbatim ungrounded browser chat reply)
    ├── run_1.md                 # Part D.2 (paste verbatim grounded browser chat reply)
    └── verification_log.md      # Part D.2 (audit claims, defects, 3-sentence comparison)
```

---

## Execution Order (Run from Repository Root)

Tested with Python 3.13.3 (`pandas==2.3.3`, `numpy==2.3.4`, `scipy==1.16.3`). Every script inside `code/` inserts `.` onto `sys.path` so `helpers.py` and `data/` resolve from the repository root, and guards file writes under `if __name__ == "__main__":` so importing functions from earlier scripts does not overwrite outputs.

```text
python generate_data.py
python code/part_a.py
python code/part_b.py
python code/part_c.py
```

*(Use `python3` if that is your system command name.)*

---

## Raw Data Fingerprint (`outputs/fingerprint.txt`)

```text
restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700
```

---

## Part A Cleaning Rules — Rationale & Pre-Replacement Note

1. **Drop exact duplicates (keep first):** Exact duplicate rows are accidental re-extracts of the same listing and would double-count orders and restaurants if left in, so keeping only the first occurrence preserves original row order without inflating metrics.
2. **Count defects before replacement:** Measuring blanks, impossible values, and raw distinct spellings right after deduplication creates an honest audit trail of extract quality before any value is altered.
3. **Standardise text (`city`, `cuisine`, `is_chain`):** Normalising case, whitespace, hyphens, abbreviations, and city synonyms prevents the same real-world city, cuisine, or chain status from splitting across multiple labels during grouping.
4. **Replace impossible values with valid medians:** Ratings above `5`, prices above `INR 3000`, and negative orders are clear data-entry errors, and replacing them with the median of valid rows preserves sample size without letting extreme outliers distort the replacement value.
5. **Fill blank ratings with the observed mean:** Unlike duplicates, listings with missing ratings are still real restaurants with valid order counts, so filling blanks with the observed mean keeps those listings in the order analysis while leaving the average rating stable.
6. **Filter to Tier-1 cities:** Excluding the four out-of-scope Tier-2 cities ensures all KPIs, tests, and investment scores answer the Tier-1 decision question rather than blending smaller markets into the baseline.
7. **Assign `price_tier` buckets:** Grouping cleaned `price_for_two` into `Budget` (`< INR 300`), `Mid` (`INR 300–599`), `Premium` (`INR 600–999`), and `Luxe` (`>= INR 1000`) converts a continuous price into interpretable tiers needed for Part B diagnosis and hypothesis testing.

**Pre-replacement computation note:** All three imputation medians (`median_valid_rating = 4.1000`, `median_valid_price = 370.0000`, `median_valid_orders = 278.0000`) were computed on the de-duplicated all-cities table strictly **before** any impossible values were replaced, and `mean_rating_observed = 4.0911` was computed **after** step 4 fixed impossible ratings (`> 5`) and strictly **before** filling blank ratings in step 5.

---

## Key Result Highlights

- **Tier-1 cleaned catalog (`outputs/part_a_results.txt`):** `1257` listings, `480255` total monthly orders, `382.0644` mean monthly orders, `4.0872` mean rating.
- **Volume vs. velocity (`outputs/part_b_results.txt`):** `North Indian` leads total orders (`97609`); `Biryani` leads mean orders (`590.3534`); `Mid` leads price tiers (`433.1409`); `Biryani | Mid` is the best cell with `>= 10` restaurants (`627.2469`).
- **Hypothesis tests (`alpha = 0.05`):** Test 1 (`Premium < Mid`) rejects `H0` (`p_one_tail = 0.0000`, `yes`); Test 2 (`Pizza < Mughlai`) fails to reject `H0` (`p_one_tail = 0.4979`, `no`).
- **Investment picks (`outputs/part_c_results.txt`):** Base top 3 are `Biryani` (`0.8050`), `South Indian` (`0.3730`), and `Mughlai` (`0.2326`), with only `Biryani` stable across all four weight sets (`count_stable_in_all_four = 1`).

---

## AI Assistance Disclosure

An AI coding assistant (Antigravity) helped draft the repository scaffolding, Python implementation for `code/part_a.py`, `code/part_b.py`, and `code/part_c.py`, and initial drafts of the Markdown documentation (`docs/`, `agent/agent_spec.md`, `agent/grounding_pack.md`, and `README.md`). Every script was executed locally in Python to generate the committed `outputs/` files, and every number quoted in the Markdown files comes directly from those outputs. The Part D.2 browser chat runs (`agent/baseline_run.md`, `agent/run_1.md`) and final human verification (`agent/verification_log.md`) are completed directly in a free-tier browser chat assistant.
