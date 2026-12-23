# KPI Tree — Swiggy Tier-1 Restaurant Catalog

## Decision Question & Tree Structure

- **North Star Metric:** Monthly orders across Tier-1 listings (`total_monthly_orders`)
  - **Value:** `480255` orders (`outputs/part_a_results.txt`)
  - **Owner:** VP of Category & Marketplace Growth
  - **Decomposition Identity:**
    `total_monthly_orders = tier1_rows × mean_monthly_orders`
    Using printed values from `outputs/part_a_results.txt`:
    `1257 × 382.0644 = 480254.9508`
    The difference of `0.0492` orders (`480255 - 480254.9508`) is purely from rounding `mean_monthly_orders` to 4 decimal places.

  - **Influencing Metrics (Drivers)**
    1. **Active Tier-1 Listings (`tier1_rows`)**
       - **Formula / Column:** Count of cleaned, de-duplicated rows where `city` is in the 8 Tier-1 cities.
       - **Value:** `1257` restaurants (`outputs/part_a_results.txt`)
       - **Owner:** Restaurant Onboarding & Supply Team
       - **How it moves the North Star:** Holding average orders per restaurant constant, onboarding more active Tier-1 listings directly multiplies total monthly order volume.
    2. **Average Monthly Orders per Listing (`mean_monthly_orders`)**
       - **Formula / Column:** `total_monthly_orders / tier1_rows` (`480255 / 1257 = 382.0644`), from cleaned `monthly_orders`.
       - **Value:** `382.0644` orders per restaurant (`outputs/part_a_results.txt`)
       - **Owner:** Category Merchandising & Consumer Demand Team
       - **How it moves the North Star:** Holding listing count constant, lifting average order velocity per outlet directly increases total monthly orders without expanding supply.
    3. **Mid-Tier Price Mix (`tier_Mid` / `tier1_rows`)**
       - **Formula / Column:** Count and share of Tier-1 listings with cleaned `price_for_two` from `INR 300` to `INR 599` (`tier_Mid / tier1_rows = 582 / 1257 = 0.4630`, or 46.30%).
       - **Value:** `582` listings; `0.4630` share (`outputs/part_a_results.txt`); Mid-tier averages `433.1409` monthly orders (`outputs/part_b_results.txt`), compared with `361.4941` for Budget, `325.3695` for Premium, and `172.4222` for Luxe.
       - **Owner:** Pricing & Catalog Assortment Lead
       - **How it moves the North Star:** Shifting catalog mix toward the Mid price tier raises blended `mean_monthly_orders`, because Mid-tier outlets generate more orders per listing on average than Budget, Premium, or Luxe tiers.
    4. **High-Velocity Cuisine Share (`Biryani` listings share)**
       - **Formula / Column:** `restaurants(Biryani) / tier1_rows` (`116 / 1257 = 0.0923`, or 9.23%).
       - **Value:** `116` restaurants averaging `590.3534` orders (`outputs/part_b_cuisine_table.csv` and `outputs/part_b_results.txt`).
       - **Owner:** Cuisine Category Managers
       - **How it moves the North Star:** Adding listings in cuisines with above-average demand per restaurant lifts `mean_monthly_orders` faster than adding listings in saturated or low-velocity cuisines.

  - **Guardrail Metrics (Must Not Be Harmed)**
    1. **Clean Average Customer Rating (`mean_rating_clean`)**
       - **Formula / Column:** Mean of cleaned `rating` across all Tier-1 listings (after replacing `rating > 5` with median valid rating and filling blanks with `mean_rating_observed`).
       - **Value:** `4.0872` out of `5.0` (`outputs/part_a_results.txt`)
       - **Owner:** Restaurant Quality & Partner Operations Team
       - **Risk if North Star is pushed blindly:** Onboarding low-quality restaurants quickly to inflate `tier1_rows` or chasing volume-heavy cuisines without quality gates could drag down customer ratings and erode repeat orders.
    2. **Chain Restaurant Share (`chain_restaurants / tier1_rows`)**
       - **Formula / Column:** Share of Tier-1 listings where standardised `is_chain` equals `1`.
       - **Value:** `245 / 1257 = 0.1949` (19.49%; both integers from `outputs/part_a_results.txt`).
       - **Owner:** Independent Partner Growth & Key Accounts Lead
       - **Risk if North Star is pushed blindly:** Relying heavily on large chain rollouts to grow `tier1_rows` and fast orders could crowd out independent local restaurants, reducing cuisine uniqueness and giving chains excessive bargaining power.
    3. **Blank-Rating Share (`blank_rating / rows_after_dedupe`)**
       - **Formula / Column:** Share of all de-duplicated rows (all 12 cities, before Tier-1 filtering) whose raw `rating` cell is blank.
       - **Value:** `109 / 1620 = 0.0673` (6.73%; both integers from `outputs/part_a_results.txt`).
       - **Owner:** Data Engineering & Catalog Integrity Team
       - **Risk if North Star is pushed blindly:** Rushing new listings onto the platform without complete metadata or post-order rating collection drives up missing ratings, degrading ranking reliability and hiding poor-performing outlets.

## Summary Table

| Level | Metric | Key / Formula | Current Value | Owning Team (Role) |
|---|---|---|---:|---|
| North Star | Monthly orders across Tier-1 listings | `total_monthly_orders` | `480255` | VP of Category & Marketplace Growth |
| Driver | Active Tier-1 listings | `tier1_rows` | `1257` | Restaurant Onboarding & Supply Team |
| Driver | Mean monthly orders per listing | `mean_monthly_orders` | `382.0644` | Category Merchandising & Consumer Demand Team |
| Driver | Mid-tier price mix | `tier_Mid / tier1_rows` (`582 / 1257`) | `0.4630` | Pricing & Catalog Assortment Lead |
| Driver | High-velocity cuisine share (`Biryani`) | `116 / 1257` | `0.0923` | Cuisine Category Managers |
| Guardrail | Clean average customer rating | `mean_rating_clean` | `4.0872` | Restaurant Quality & Partner Operations Team |
| Guardrail | Chain restaurant share | `chain_restaurants / tier1_rows` (`245 / 1257`) | `0.1949` | Independent Partner Growth & Key Accounts Lead |
| Guardrail | Blank-rating share (all de-duped cities) | `blank_rating / rows_after_dedupe` (`109 / 1620`) | `0.0673` | Data Engineering & Catalog Integrity Team |

## Analytics Classification

This KPI tree is **descriptive** because it summarises what the cleaned Tier-1 catalog currently looks like rather than forecasting future orders; Part C adds a **prescriptive** scoring and sensitivity layer that translates these metrics into a ranked recommendation of which three cuisines should receive more catalog investment.
