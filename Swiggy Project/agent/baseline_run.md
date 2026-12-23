# Baseline Run (No Specification, No Grounding Pack)

## Assistant Used
- **Tool (free tier):** `Gemini (free tier)`
- **Date:** `2026-12-23`

## Exact Prompt Sent

```text
Which three cuisines should Swiggy's category team invest in next, and how sure are we?
```

## Verbatim Assistant Reply

If you are asking this based on your **Swiggy Restaurant Catalog Decision Pack** project, the exact three cuisines depend on your generated dataset and the crowding-adjusted scoring output from `code/part_c.py`. Without those committed output files (`outputs/` and `docs/`), I can’t pull the exact project-specific rankings or confidence intervals.

However, looking at Swiggy’s latest public platform reports (*How India Swiggy’d 2026* released Dec 21, 2026, and the *How India Eats* Kearney study), three distinct global/trend categories stand out for category-team investment right now:

### 1. Korean & Pan-Asian (plus Matcha/Boba Café Extensions)

* **Why invest:** Korean cuisine posted a **17× growth index** (with Vietnamese at 6×) in Swiggy’s multi-year benchmark, moving from niche metro orders to weeknight staples. In 2026, adjacent beverage/plant-based Asian formats accelerated sharply: **Strawberry Matcha rose 216% YoY**, **Mango Matcha rose 205% YoY**, **edamame/tempeh/tofu dishes grew ~90% YoY**, and boba tea expanded into Tier-2/3 cities (e.g., Thiruvalla up 135.4%).
* **How sure are we? (High confidence on demand; moderate on unit economics):** Order and search growth are multi-year and cross-city, not a single-month spike. The main uncertainty is **retention and repeat frequency** outside metro Gen Z clusters, since specialty ingredients (matcha, imported sauces) carry higher food costs and supply volatility.

### 2. Middle Eastern & Viral International Desserts

* **Why invest:** Swiggy’s Dec 2026 report shows massive acceleration in Middle Eastern and European dessert SKUs alongside café/sweet gifting: **Dubai chocolate jumped 366% YoY**, **Dubai-style chocolate kunafa rose 113% YoY**, **crème brûlée climbed ~148% YoY**, and **baklava entered the top 10 international sweets** in Bengaluru, Chennai, and Hyderabad. Tiramisu alone averaged 3 orders per minute nationwide.
* **How sure are we? (Moderate-to-high confidence as an add-on category; lower on standalone longevity):** Demand is clearly exploding, and desserts/beverages help lift Average Order Value (AOV) and late-night margins. However, **viral trend decay** is a real risk—investing in *flexible cloud-kitchen/café dessert catalogs* is safer than backing single-item hype brands.

### 3. Mexican (Fast-Casual & Customizable)

* **Why invest:** Mexican food recorded a **3.7× growth index** in Swiggy’s Kearney study and sits right alongside sushi and Korean BBQ as an urban weeknight staple. It also naturally bridges into Swiggy’s fastest-growing **health/high-protein** segment (better-for-you meals growing at **2.3×** overall orders) via customizable bowls, beans, grilled proteins, and portion control.
* **How sure are we? (Moderate confidence):** Growth is steadier than Korean/Matcha and less prone to viral fad cycles, making it a strong core-retention play. The main constraint is **supply-side crowding and price sensitivity**—in Bengaluru and other metros, existing QSR/bowl players already compete heavily at mid-tier price points, so new investment should target value-priced formats or underserved Tier-1/2 suburbs.

---

### How to Measure Confidence in Your Own Analysis

In your Decision Pack’s **crowding-adjusted cuisine scoring**, you can frame “how sure are we” around three checks before committing category spend:

* **Sample size & variance:** Do the top three cuisines hold their rank when you check confidence intervals or bootstrap across cities/clusters, or are they only winning on a handful of outlier restaurants?
* **Demand vs. supply gap:** High order volume alone often just reflects heavy competition; confidence is highest where **demand per listing** is high and **active outlet density** is still low.
* **Sensitivity to assumptions:** If changing the penalty weight on restaurant crowding flips #2 and #3, flag that recommendation as **directional (low-to-medium confidence)** rather than a firm bet.

If you want me to evaluate the exact three cuisines and confidence level from your **Swiggy Restaurant Catalog Decision Pack**, paste the summary table from your `outputs/` or `docs/` report and I’ll walk through the numbers with you.
