import sys
sys.path.insert(0, ".")

import os
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

TIER1_CITIES = [
    "Mumbai", "Delhi", "Bengaluru", "Hyderabad",
    "Chennai", "Kolkata", "Pune", "Ahmedabad",
]


def standardise_city(value):
    s = str(value).strip().lower()
    synonyms = {
        "bangalore": "Bengaluru",
        "new delhi": "Delhi",
        "bombay": "Mumbai",
        "calcutta": "Kolkata",
        "madras": "Chennai",
    }
    if s in synonyms:
        return synonyms[s]
    return s.title()


def standardise_cuisine(value):
    s = str(value).strip().lower()
    s = s.replace("-", " ")
    s = s.replace("fastfood", "fast food")
    return s.title()


def standardise_chain(value):
    s = str(value).strip().lower()
    return 1 if s in ("yes", "y") else 0


def assign_price_tier(price):
    if price < 300:
        return "Budget"
    if price < 600:
        return "Mid"
    if price < 1000:
        return "Premium"
    return "Luxe"


def clean_data(raw_path="data/restaurants_raw.csv"):
    """Load and clean the raw Swiggy extract using the pinned Part A rules.
    Returns (df_tier1, results_dict, diagnostics_dict)."""
    raw_df = load_csv(raw_path)

    fingerprint = {
        "rows": int(len(raw_df)),
        "sum_monthly_orders": int(raw_df["monthly_orders"].sum()),
        "sum_price_for_two": int(raw_df["price_for_two"].sum()),
    }

    # 1. Drop exact duplicate rows (keep first occurrence, preserve order)
    raw_rows = int(len(raw_df))
    df = drop_exact_duplicates(raw_df).copy()
    rows_after_dedupe = int(len(df))
    duplicate_rows = raw_rows - rows_after_dedupe

    # 2. Count defects after deduplication and before any replacement
    blank_rating = int(df["rating"].isna().sum())
    impossible_rating = int((df["rating"] > 5).sum())
    impossible_price = int((df["price_for_two"] > 3000).sum())
    negative_orders = int((df["monthly_orders"] < 0).sum())
    distinct_city_spellings_before = count_distinct(df["city"])
    distinct_cuisine_spellings_before = count_distinct(df["cuisine"])

    # Extra audit counts for the data dictionary (not in part_a_results.txt)
    non_canonical_chain = int((~df["is_chain"].isin(["Yes", "No"])).sum())
    non_canonical_chain_values = sorted(
        df.loc[~df["is_chain"].isin(["Yes", "No"]), "is_chain"].dropna().unique().tolist()
    )
    blank_chain = int(df["is_chain"].isna().sum())

    # 3. Standardise text columns
    df["city"] = df["city"].map(standardise_city)
    df["cuisine"] = df["cuisine"].map(standardise_cuisine)
    df["is_chain"] = df["is_chain"].map(standardise_chain)

    distinct_city_after = count_distinct(df["city"])
    distinct_cuisine_after = count_distinct(df["cuisine"])

    # 4. Replace impossible values with medians of valid values (computed before replacement)
    median_valid_rating = float(df.loc[df["rating"] <= 5, "rating"].median())
    median_valid_price = float(df.loc[df["price_for_two"] <= 3000, "price_for_two"].median())
    median_valid_orders = float(df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median())

    df["rating"] = df["rating"].astype(float)
    df["price_for_two"] = df["price_for_two"].astype(float)
    df["monthly_orders"] = df["monthly_orders"].astype(float)

    df.loc[df["rating"] > 5, "rating"] = median_valid_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = median_valid_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = median_valid_orders

    # 5. Fill blank ratings with mean of non-blank ratings (after step 4, before filling)
    mean_rating_observed = float(df["rating"].mean())
    df["rating"] = df["rating"].fillna(mean_rating_observed)

    # 6. Keep only Tier-1 cities
    df_tier1 = df[df["city"].isin(TIER1_CITIES)].copy()
    tier1_rows = int(len(df_tier1))
    tier2_rows_excluded = rows_after_dedupe - tier1_rows

    # 7. Assign price_tier from cleaned price_for_two
    df_tier1["price_tier"] = df_tier1["price_for_two"].map(assign_price_tier)

    chain_restaurants = int((df_tier1["is_chain"] == 1).sum())
    tier_budget = int((df_tier1["price_tier"] == "Budget").sum())
    tier_mid = int((df_tier1["price_tier"] == "Mid").sum())
    tier_premium = int((df_tier1["price_tier"] == "Premium").sum())
    tier_luxe = int((df_tier1["price_tier"] == "Luxe").sum())

    total_orders_raw = float(df_tier1["monthly_orders"].sum())
    total_monthly_orders = int(total_orders_raw) if total_orders_raw.is_integer() else total_orders_raw
    mean_monthly_orders = float(df_tier1["monthly_orders"].mean())
    mean_rating_clean = float(df_tier1["rating"].mean())

    results = {
        "raw_rows": raw_rows,
        "duplicate_rows": duplicate_rows,
        "rows_after_dedupe": rows_after_dedupe,
        "blank_rating": blank_rating,
        "impossible_rating": impossible_rating,
        "impossible_price": impossible_price,
        "negative_orders": negative_orders,
        "distinct_city_spellings_before": distinct_city_spellings_before,
        "distinct_cuisine_spellings_before": distinct_cuisine_spellings_before,
        "distinct_city_after": distinct_city_after,
        "distinct_cuisine_after": distinct_cuisine_after,
        "median_valid_rating": median_valid_rating,
        "median_valid_price": median_valid_price,
        "median_valid_orders": median_valid_orders,
        "mean_rating_observed": mean_rating_observed,
        "tier1_rows": tier1_rows,
        "tier2_rows_excluded": tier2_rows_excluded,
        "chain_restaurants": chain_restaurants,
        "tier_Budget": tier_budget,
        "tier_Mid": tier_mid,
        "tier_Premium": tier_premium,
        "tier_Luxe": tier_luxe,
        "total_monthly_orders": total_monthly_orders,
        "mean_monthly_orders": mean_monthly_orders,
        "mean_rating_clean": mean_rating_clean,
    }

    diagnostics = {
        "fingerprint": fingerprint,
        "non_canonical_chain": non_canonical_chain,
        "non_canonical_chain_values": non_canonical_chain_values,
        "blank_chain": blank_chain,
        "dup_restaurant_ids": int(raw_df["restaurant_id"].duplicated().sum()),
        "price_min_clean": float(df_tier1["price_for_two"].min()),
        "price_max_clean": float(df_tier1["price_for_two"].max()),
        "rating_count_min": int(df_tier1["rating_count"].min()),
        "rating_count_max": int(df_tier1["rating_count"].max()),
        "rating_count_median": float(df_tier1["rating_count"].median()),
        "rating_min_clean": float(df_tier1["rating"].min()),
        "rating_max_clean": float(df_tier1["rating"].max()),
        "orders_min_clean": float(df_tier1["monthly_orders"].min()),
        "orders_max_clean": float(df_tier1["monthly_orders"].max()),
        "city_counts_tier1": df_tier1["city"].value_counts().to_dict(),
    }

    return df_tier1, results, diagnostics


def write_results():
    os.makedirs("outputs", exist_ok=True)
    _, results, diagnostics = clean_data()

    fp = diagnostics["fingerprint"]
    fp_lines = [
        f"restaurants_raw.csv rows = {fp['rows']}",
        f"sum of monthly_orders = {fp['sum_monthly_orders']}",
        f"sum of price_for_two = {fp['sum_price_for_two']}",
    ]
    with open("outputs/fingerprint.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(fp_lines) + "\n")

    with open("outputs/part_a_results.txt", "w", encoding="utf-8") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    print("\n".join(fp_lines))
    print("--- Part A results ---")
    for key, value in results.items():
        print(f"{key} = {fmt(value)}")
    print("--- Extra diagnostics (for docs/data_dictionary.md) ---")
    print(f"non_canonical_chain (not exactly 'Yes' or 'No') = {diagnostics['non_canonical_chain']}")
    print(f"non_canonical_chain_values = {diagnostics['non_canonical_chain_values']}")
    print(f"blank_chain = {diagnostics['blank_chain']}")
    print(f"price_range_tier1 = {diagnostics['price_min_clean']} to {diagnostics['price_max_clean']}")
    print(f"rating_range_tier1 = {diagnostics['rating_min_clean']} to {diagnostics['rating_max_clean']}")
    print(f"rating_count_range_tier1 = {diagnostics['rating_count_min']} to {diagnostics['rating_count_max']} (median {diagnostics['rating_count_median']})")
    print(f"orders_range_tier1 = {diagnostics['orders_min_clean']} to {diagnostics['orders_max_clean']}")


if __name__ == "__main__":
    write_results()
