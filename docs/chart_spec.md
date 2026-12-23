# Chart Specification — Swiggy Restaurant Catalog Decision

No image files are submitted. Below are the specifications and exact data tables for three decision charts, followed by the dashboard layout specification.

---

## Chart 1 — Total Orders vs. Mean Orders per Restaurant by Cuisine

- **Question answered:** Which cuisines drive total volume simply because they have many restaurants, versus which cuisines earn the highest orders per listing?
- **Chart type & justifying rule:** Horizontal paired/ordered bar chart (`comparison` — comparing magnitude across 12 discrete cuisine categories, with two panels side by side sharing the same cuisine order sorted by `mean_orders` descending so the gap between volume and velocity jumps out immediately).
- **Axes & units:**
  - **Y-axis:** Cuisine category (12 cuisines, sorted by `mean_orders` descending).
  - **X-axis (Left panel):** Total monthly orders (count of orders).
  - **X-axis (Right panel):** Mean monthly orders per restaurant (orders per listing).
- **Baseline & lie factor:** Both X-axes **must start at `0`**. Bar length encodes magnitude, so truncating either axis above zero would produce a lie factor greater than `1` and exaggerate differences between cuisines (for example, making `Biryani` look many times larger than `North Indian`).
- **Colour encoding:** Colour-blind-friendly Okabe–Ito palette — single muted blue (`#0072B2`) for Total Orders and distinct orange (`#E69F00`) for Mean Orders, highlighting **`Biryani`** at full opacity and keeping other bars slightly muted. No rainbow palette.

### Table of Values (`outputs/part_b_cuisine_table.csv`, sorted by `mean_orders` desc)

| Cuisine | Restaurants | Total Orders | Mean Orders | Mean Rating |
|---|---:|---:|---:|---:|
| Biryani | 116 | 68481.0000 | 590.3534 | 4.1004 |
| North Indian | 192 | 97609.0000 | 508.3802 | 4.0635 |
| Fast Food | 155 | 72194.0000 | 465.7677 | 3.8124 |
| South Indian | 122 | 53990.0000 | 442.5410 | 4.1838 |
| Chinese | 141 | 53622.0000 | 380.2979 | 3.8902 |
| Mughlai | 75 | 24917.0000 | 332.2267 | 4.2032 |
| Pizza | 97 | 32215.0000 | 332.1134 | 4.0125 |
| Street Food | 72 | 20337.0000 | 282.4583 | 3.9636 |
| Bakery | 70 | 16951.0000 | 242.1571 | 4.3551 |
| Desserts | 96 | 21060.0000 | 219.3750 | 4.5202 |
| Continental | 65 | 10464.0000 | 160.9846 | 4.0751 |
| Healthy Bowls | 56 | 8415.0000 | 150.2679 | 4.2581 |

---

## Chart 2 — Mean Monthly Orders by Price Tier

- **Question answered:** Which price tier drives the highest average order velocity per restaurant across Tier-1 cities?
- **Chart type & justifying rule:** Vertical bar chart (`comparison` — comparing average order volume across 4 ordered price tiers: `Budget`, `Mid`, `Premium`, `Luxe`, with a subtle annotation noting Test 1 comparing `Premium` vs `Mid`, `p_one_tail = 0.0000`).
- **Axes & units:**
  - **X-axis:** Price tier (`Budget` `< INR 300`, `Mid` `INR 300–599`, `Premium` `INR 600–999`, `Luxe` `>= INR 1000`).
  - **Y-axis:** Mean monthly orders per restaurant (orders per listing).
- **Baseline & lie factor:** Y-axis **must start at `0`**. Starting at `150` would make `Mid` (`433.1409`) look roughly twelve times taller than `Luxe` (`172.4222`) instead of about `2.51` times (`433.1409 / 172.4222 = 2.5121`), inflating the lie factor well above `1`.
- **Colour encoding:** Single-hue sequential blue ramp (light to dark saturation encoding ordered magnitude of `mean_orders`, or distinct muted blue-grey with `#0072B2` accent on `Mid` so readers immediately identify the winning tier). Colour-blind safe, no rainbow.

### Table of Values (`outputs/part_b_tier_table.csv`)

| Price Tier | Restaurants | Total Orders | Mean Orders |
|---|---:|---:|---:|
| Mid | 582 | 252088.0000 | 433.1409 |
| Budget | 427 | 154358.0000 | 361.4941 |
| Premium | 203 | 66050.0000 | 325.3695 |
| Luxe | 45 | 7759.0000 | 172.4222 |

---

## Chart 3 — Demand vs. Rating Bubble Plot (Sized by Restaurant Count)

- **Question answered:** How do the 12 cuisines trade off demand per restaurant, customer rating, and existing supply crowding — and why do `Biryani`, `South Indian`, and `Mughlai` top the investment score?
- **Chart type & justifying rule:** Bubble scatter plot (`relationship` — displays the joint relationship among two continuous variables plus a third size encoding across 12 cuisines, overlaid with dashed mean reference lines).
- **Axes & units:**
  - **X-axis:** Mean monthly orders per restaurant (orders per listing).
  - **Y-axis:** Mean customer rating (rating points on the `0–5` scale).
  - **Bubble area (not diameter):** Existing Tier-1 restaurant count (`restaurants`, proportional to area so perceived size matches count without distorting the lie factor).
- **Baseline & lie factor:** Because a scatter plot encodes position rather than bar length, the Y-axis should cover the relevant observed band (`3.7` to `4.6`) with a **clearly marked axis break/range label** so rating differences (`3.8124` to `4.5202`) remain legible; bubble **area** must be strictly proportional to `restaurants` (scaling radius instead of area squares the visual difference and creates a lie factor above `1`). X-axis may start at `0` (or `100` with explicit axis label) — starting at `0` is preferred for strict zero-baseline comparisons.
- **Colour encoding:** Colour encodes stability/recommendation status using a colour-blind-friendly categorical palette: `#009E73` (teal-green) for **Stable Top Pick** (`Biryani`), `#E69F00` (amber-orange) for **Conditional Base Top-3** (`South Indian`, `Mughlai`), and `#999999` (neutral grey) for the remaining 9 cuisines, with direct text labels and base `score` shown in tooltips. No rainbow palette.

### Table of Values (`outputs/part_b_cuisine_table.csv` joined with `outputs/part_c_scores.csv`)

| Cuisine | Mean Orders (`X`) | Mean Rating (`Y`) | Restaurants (Area) | Base Score | Category |
|---|---:|---:|---:|---:|---|
| Biryani | 590.3534 | 4.1004 | 116 | 0.8050 | Stable Top Pick |
| South Indian | 442.5410 | 4.1838 | 122 | 0.3730 | Conditional Top-3 |
| Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 | Conditional Top-3 |
| Desserts | 219.3750 | 4.5202 | 96 | 0.2063 | Other |
| Bakery | 242.1571 | 4.3551 | 70 | 0.1634 | Other |
| North Indian | 508.3802 | 4.0635 | 192 | 0.0914 | Other |
| Pizza | 332.1134 | 4.0125 | 97 | -0.1612 | Other |
| Healthy Bowls | 150.2679 | 4.2581 | 56 | -0.2448 | Other |
| Fast Food | 465.7677 | 3.8124 | 155 | -0.2628 | Other |
| Street Food | 282.4583 | 3.9636 | 72 | -0.2928 | Other |
| Chinese | 380.2979 | 3.8902 | 141 | -0.3842 | Other |
| Continental | 160.9846 | 4.0751 | 65 | -0.5259 | Other |

---

## Dashboard Layout & Interaction

Use a **tiled** three-panel dashboard (avoiding floating boxes so alignment stays crisp across screen widths): place **Chart 3 (Demand vs. Rating Bubble Plot)** across the full top row as the executive decision view, and place **Chart 1 (Total vs. Mean Orders by Cuisine)** and **Chart 2 (Mean Orders by Price Tier)** side by side along the bottom row. Configure **Chart 2 (Price Tier)** to act as the cross-filter for the other two charts so clicking `Mid` isolates cuisines and demand-vs-rating positions within the `INR 300–599` tier. Provide the reader with one clean **Weight Scenario** dropdown filter (`Base`, `Demand`, `Quality`, `Headroom`) that recolours the Top-3 highlights in Chart 3 and lets the category lead stress-test the recommendation live.
