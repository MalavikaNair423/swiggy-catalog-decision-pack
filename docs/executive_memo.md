# Executive Memo — Tier-1 Cuisine Catalog Investment

**To:** Category Lead, Swiggy
**From:** Junior Analyst, Category Analytics
**Subject:** Which three cuisines deserve more Tier-1 catalog investment

## Problem
Our category team must decide where to focus new restaurant onboarding across Tier-1 cities (`1257` cleaned listings generating `480255` monthly orders). Picking cuisines by total orders favours crowded categories, while stakeholder claims about Premium (`INR 600–999`) volume and Pizza-vs-Mughlai parity remain untested.

## Challenge
Raw extracts cannot be trusted as delivered: deduplicating `1665` rows removed `45` exact copies, while spelling variants (`24` city spellings, `21` cuisine spellings), `109` blank ratings, `14` ratings above `5`, `13` prices above `INR 3000`, and `13` negative order rows required cleaning before excluding `363` Tier-2 listings. Statistically, two cautions constrain decisions: first, a one-tailed Welch test (`alpha = 0.05`) shows `Premium` averages fewer orders than `Mid` (`INR 300–599`) (`325.3695` vs. `433.1409`, `p = 0.0000`), whereas Pizza vs. Mughlai (`332.1134` vs. `332.2267`, `p = 0.4979`) does not prove equality; second, this single-month snapshot shows correlation only, so why orders differ is cause unknown.

## Resolution
Prioritise **Biryani** (`590.3534` mean orders, score `0.8050`), followed conditionally by **South Indian** (`442.5410`, score `0.3730`) and **Mughlai** (`332.2267`, score `0.2326`). Only **Biryani** stays in the top three under all four weight scenarios (`demand`, `quality`, `headroom`, `base`). **Caveat:** rank three (**Mughlai**) leads rank four (**Desserts**, `0.2063`) by just `0.0263`, so shifting weight toward customer rating replaces both conditional picks with Desserts and Bakery; treat future pilot outcomes as cause unknown until tested.

**Next step:** **Cuisine Category Managers** launch a 60-day onboarding pilot focused on **`Biryani | Mid`** (`627.2469` mean orders) and agree on the quarter's weight priority by **15 January 2027**.
