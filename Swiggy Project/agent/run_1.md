# Guided Run 1 (With Agent Specification & Grounding Pack)

## Assistant Used
- **Tool (free tier):** `Gemini (free tier)`
- **Date:** `2026-12-23`

## Message Sent
Combined `agent/agent_spec.md`, `agent/grounding_pack.md`, and the target question in a single new chat session (separate from `agent/baseline_run.md`):

```text
[Full contents of agent/agent_spec.md]
[Full contents of agent/grounding_pack.md]

Which three cuisines should Swiggy's category team invest in next, and how sure are we?
```

## Verbatim Assistant Reply

### 1. Recommended Top 3 Cuisines

Under the base composite score (`score = 0.50 × z_mean_orders + 0.30 × z_mean_rating − 0.20 × z_restaurants` across `tier1_rows = 1257` listings in `outputs/part_a_results.txt`, `outputs/part_b_cuisine_table.csv`, `outputs/part_c_results.txt`, and `outputs/part_c_scores.csv`), the top three Tier-1 cuisines are **Biryani**, **South Indian**, and **Mughlai**.

| Rank | Cuisine | `mean_orders` | `mean_rating` | `restaurants` | Base `score` |
| --- | --- | --- | --- | --- | --- |
| 1 | Biryani | 590.3534 | 4.1004 | 116 | 0.8050 |
| 2 | South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| 3 | Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |
| 

 |  |  |  |  |  |

### 2. Confidence & Stability Across Weight Sets

Confidence is moderate for **Biryani** and conditional for **South Indian** and **Mughlai** because only one cuisine remains in the top three across all four weight sets (`count_stable_in_all_four = 1`).

* **Weight set rankings (`outputs/part_c_results.txt`):**
* `base` (`0.50, 0.30, -0.20`): Biryani, South Indian, Mughlai
* `demand` (`0.70, 0.20, -0.10`): Biryani, North Indian, South Indian
* `quality` (`0.30, 0.50, -0.20`): Desserts, Bakery, Biryani
* `headroom` (`0.40, 0.20, -0.40`): Biryani, Mughlai, Bakery


* **Stability:** `stable_in_all_four = Biryani` is the sole cuisine appearing in the top three across every tested weight profile; **South Indian** and **Mughlai** shift out of the top three under specific alternative weights.



### 3. Key Statistical & Data Cautions

* **Rank-3 vs. rank-4 margin:** **Desserts** ranks 4th (`score = 0.2063`, `mean_orders = 219.3750`, `mean_rating = 4.5202`, `restaurants = 96` in `outputs/part_c_scores.csv` and `outputs/part_b_cuisine_table.csv`), leaving a `0.0263` gap (`0.2326 - 0.2063`) behind **Mughlai** and making the third slot sensitive to small weight or rating changes.


* **Hypothesis Test 1 (`Premium` vs. `Mid`, `outputs/part_b_results.txt`):** One-tailed Welch's t-test (`H1: mean(Premium) < mean(Mid)`, `alpha = 0.05`) yields `mean_a = 325.3695`, `mean_b = 433.1409`, `t = -6.6342`, `df = 414.6393`, `p_one_tail = 0.0000`, and `test1_reject_h0 = yes`; however, whether pricing tier is the cause of order differences is cause unknown due to unmeasured confounding variables in observational listing data.


* **Hypothesis Test 2 (`Pizza` vs. `Mughlai`, `outputs/part_b_results.txt`):** One-tailed Welch's t-test (`H1: mean(Pizza) < mean(Mughlai)`, `alpha = 0.05`) yields `mean_a = 332.1134`, `mean_b = 332.2267`, `t = -0.0053`, `df = 159.8311`, `p_one_tail = 0.4979`, and `test2_reject_h0 = no`; failing to reject `H0` does not prove the two cuisines have equal underlying performance or that one outperforms the other.


* **Snapshot & data-quality boundaries (`outputs/part_a_results.txt` and `outputs/part_b_tier_table.csv`):** Findings come from a single-month synthetic snapshot (`tier1_rows = 1257`, `total_monthly_orders = 480255`, `mean_rating_clean = 4.0872`, `chain_restaurants = 245` or `0.1949` share) after repairing `109` blank ratings (`0.0673` share), `14` ratings above `5`, `13` prices above `INR 3000`, `13` negative order counts, `24` city spellings, and `21` cuisine spellings; causal effects of onboarding or price tiers remain cause unknown.



### 4. Concrete Next Step

* **Owner & pilot focus:** Assign the Tier-1 Category Lead and Cuisine Category Managers to anchor expansion around **Biryani** (including `Biryani | Mid` at `627.2469` mean monthly orders across `81` restaurants in `outputs/part_b_results.txt` and `outputs/part_b_cell_table.csv`) and run a controlled pilot comparing **Mughlai** and **Desserts** near the `0.0263` cutoff while protecting `mean_rating_clean` (`4.0872`), the `0.1949` chain restaurant share, and rating completeness (`0.0673` blank share).


* **Information gaps:** The grounding pack does not include margins, unit economics, customer retention, delivery times, seasonality, or city-level breakdowns; any causal lift from onboarding or tier targeting is cause unknown without controlled testing.
