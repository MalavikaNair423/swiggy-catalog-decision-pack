# Part B Findings — Order Diagnosis & Hypothesis Tests

All figures below come from `outputs/part_b_results.txt`, `outputs/part_b_cuisine_table.csv`, `outputs/part_b_tier_table.csv`, and `outputs/part_b_cell_table.csv` (cleaned Tier-1 catalog, `1257` listings).

## (a) Total Orders vs. Mean Orders per Restaurant

- **First by total orders:** **North Indian** leads with `97609` monthly orders (`top_cuisine_by_total_orders = North Indian`, `top_cuisine_total_orders = 97609`) across `192` restaurants.
- **First by mean orders per restaurant:** **Biryani** leads with `590.3534` monthly orders per restaurant (`top_cuisine_by_mean_orders = Biryani`, `top_cuisine_mean_orders = 590.3534`) across `116` restaurants (`68481` total orders).
- **Why the two differ:** North Indian wins total volume only because it has `76` more listings (`192 - 116 = 76`), whereas each Biryani restaurant generates `81.9732` more orders per month on average (`590.3534 - 508.3802 = 81.9732`).

## (b) Leading Price Tier and Best Cuisine-and-Price Cell

- **Leading price tier:** **Mid** (`INR 300` to `INR 599`) leads by mean orders per restaurant at `433.1409` orders (`582` listings, `252088` total orders), ahead of **Budget** (`361.4941`, `427` listings), **Premium** (`325.3695`, `203` listings), and **Luxe** (`172.4222`, `45` listings).
- **Best cuisine-and-price cell:** Across the `26` cells with at least `10` restaurants (`cells_with_10_or_more = 26`), **`Biryani | Mid`** ranks first with `627.2469` mean monthly orders (`81` restaurants).

## (c) Test 1 — "Premium restaurants are where the volume is"

- **Groups:** `a` = `Premium` tier (`203` listings, `mean = 325.3695`), `b` = `Mid` tier (`582` listings, `mean = 433.1409`), a difference of `-107.7714` orders (`325.3695 - 433.1409 = -107.7714`).
- **Hypotheses (one-tailed Welch's t-test, `alpha = 0.05`):**
  - `H0`: mean monthly orders of `Premium` >= mean monthly orders of `Mid`
  - `H1`: mean monthly orders of `Premium` < mean monthly orders of `Mid`
- **Test output:** `t = -6.6342`, `df = 414.6393`, `p_one_tail = 0.0000` (rounded to 4 decimals; `< 0.05`).
- **Decision:** **Reject `H0`** (`test1_reject_h0 = yes`). The data provides strong evidence that Premium restaurants receive fewer monthly orders on average than Mid-tier restaurants, contradicting the claim that Premium is where the volume is.
- **Business meaning of a Type I error:** A Type I error would mean concluding that Premium restaurants generate fewer orders per listing than Mid-tier restaurants when, in reality, Premium performs at least as well as Mid — causing the category team to under-invest in or deprioritise Premium listings unnecessarily.

## (d) Test 2 — "Pizza and Mughlai are equally popular"

- **Groups:** `a` = `Pizza` (`97` listings, `mean = 332.1134`), `b` = `Mughlai` (`75` listings, `mean = 332.2267`), a difference of `-0.1133` orders (`332.1134 - 332.2267 = -0.1133`).
- **Hypotheses (one-tailed Welch's t-test, `alpha = 0.05`):**
  - `H0`: mean monthly orders of `Pizza` >= mean monthly orders of `Mughlai`
  - `H1`: mean monthly orders of `Pizza` < mean monthly orders of `Mughlai`
- **Test output:** `t = -0.0053`, `df = 159.8311`, `p_one_tail = 0.4979` (`>= 0.05`).
- **Decision:** **Fail to reject `H0`** (`test2_reject_h0 = no`).
- **Why this is NOT proof of equality:** Failing to reject `H0` only means this sample lacks sufficient evidence to conclude Pizza gets fewer orders than Mughlai; it does **not** prove Pizza performs at least as well as Mughlai, nor does a one-tailed test prove the two cuisines are equal.
- **Business meaning of a Type II error:** A Type II error would occur if Pizza genuinely receives fewer orders per listing than Mughlai in the broader market, yet this test missed that gap because the sample difference was small relative to variance — potentially leading the team to allocate equal catalog investment to Pizza when Mughlai actually outperforms it.

## (e) Lurking Variable & Correlation vs. Causation

A lurking variable such as **cuisine mix** (for example, `Biryani` and `North Indian` cluster heavily in the `Mid` tier while `Continental` dominates `Luxe` and `Healthy Bowls` skews `Premium`) or **city distribution** could explain the higher order volume in the `Mid` tier without price itself causing those orders — the data shows correlation, not causation.
