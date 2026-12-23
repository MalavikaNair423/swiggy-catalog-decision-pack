# Part C Findings — Cuisine Investment Score & Recommendation

All values below are sourced from `outputs/part_c_results.txt`, `outputs/part_c_scores.csv`, and `outputs/part_b_cuisine_table.csv`.

## (a) Top Three Recommended Cuisines

Using the pinned base formula `score = 0.50 × z_mean_orders + 0.30 × z_mean_rating − 0.20 × z_restaurants` (z-scores computed across the 12 cuisines at full precision using sample standard deviation), the three cuisines recommended for catalog investment are:

| Base Rank | Cuisine | `mean_orders` | `mean_rating` | `restaurants` | Base `score` |
|---:|---|---:|---:|---:|---:|
| 1 | **Biryani** | `590.3534` | `4.1004` | `116` | `0.8050` |
| 2 | **South Indian** | `442.5410` | `4.1838` | `122` | `0.3730` |
| 3 | **Mughlai** | `332.2267` | `4.2032` | `75` | `0.2326` |

- **Biryani** ranks first by a wide margin (`0.8050`, ahead of rank 2 by `0.8050 - 0.3730 = 0.4320`), driven by the highest order velocity (`z_mean_orders = 1.7766`) and only moderate supply (`z_restaurants = 0.2697`).
- **South Indian** ranks second (`0.3730`), combining solid demand (`z_mean_orders = 0.7182`) with above-average rating (`z_mean_rating = 0.3220`) despite moderately high listing count (`z_restaurants = 0.4136`).
- **Mughlai** ranks third (`0.2326`), supported by strong customer rating (`z_mean_rating = 0.4192`) and low saturation (`z_restaurants = -0.7133`), even though order velocity is slightly below the 12-cuisine mean (`z_mean_orders = -0.0717`).

## (b) Stability Under Alternative Weight Sets

| Weight Set | Weights (`orders`, `rating`, `restaurants`) | Top 3 Ranked Cuisines |
|---|---|---|
| Base | `(0.50, 0.30, -0.20)` | `Biryani; South Indian; Mughlai` |
| `demand` | `(0.70, 0.20, -0.10)` | `Biryani; North Indian; South Indian` |
| `quality` | `(0.30, 0.50, -0.20)` | `Desserts; Bakery; Biryani` |
| `headroom` | `(0.40, 0.20, -0.40)` | `Biryani; Mughlai; Bakery` |

- **Stable pick (`stable_in_all_four = Biryani`, `count_stable_in_all_four = 1`):** Only **Biryani** stays in the top three under all four weight sets, making it the highest-conviction investment choice.
- **Unstable picks:** **South Indian** drops out under both `quality` and `headroom`, and **Mughlai** drops out under `demand` and `quality` (replaced by `North Indian`, `Desserts`, or `Bakery` depending on strategic emphasis).
- **How to handle unstable picks:** Treat **South Indian** and **Mughlai** as **conditional** investments rather than blanket rollouts — commit full onboarding resources to **Biryani** first, align with leadership on whether the quarter prioritises demand (`North Indian`/`South Indian`), quality (`Desserts`/`Bakery`), or headroom (`Mughlai`/`Bakery`), and run small, time-boxed onboarding pilots before scaling either conditional pick.

## (c) Gap Between Rank 3 and Rank 4

In the base ranking, third-place **Mughlai** scores `0.2326` and fourth-place **Desserts** scores `0.2063` — a margin of just `0.0263` (`0.2326 - 0.2063 = 0.0263`, printed unrounded difference `0.0262`) — which means the third investment slot is practically a tie and highly sensitive to small weight or rating changes.

## (d) Caveat and Data Limitation

- **Correlation, not causation:** High existing `mean_orders` or `mean_rating` for Biryani, South Indian, or Mughlai does not guarantee that newly onboarded restaurants in those cuisines will achieve the same performance; existing demand could reflect incumbent brand strength, city mix, or pricing fit rather than cuisine alone (cause unknown).
- **Single monthly snapshot:** The dataset covers one month of synthetic listings without seasonality, repeat-order retention, delivery time, commission/margin economics, or profitability, so a cuisine with high monthly orders in this snapshot may not sustain demand across festivals/seasons or yield the highest net margin.
