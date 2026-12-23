import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt, welch_test
from part_a import clean_data


def build_cuisine_table(df):
    """Aggregate Tier-1 listings by cuisine, sorted by total_orders descending."""
    cuisine_table = pd.DataFrame({
        "restaurants": df.groupby("cuisine")["restaurant_id"].count(),
        "total_orders": df.groupby("cuisine")["monthly_orders"].sum(),
        "mean_orders": df.groupby("cuisine")["monthly_orders"].mean(),
        "mean_rating": df.groupby("cuisine")["rating"].mean(),
    })
    return cuisine_table.sort_values(by="total_orders", ascending=False)


def build_tier_table(df):
    """Aggregate Tier-1 listings by price_tier, sorted by mean_orders descending."""
    tier_table = pd.DataFrame({
        "restaurants": df.groupby("price_tier")["restaurant_id"].count(),
        "total_orders": df.groupby("price_tier")["monthly_orders"].sum(),
        "mean_orders": df.groupby("price_tier")["monthly_orders"].mean(),
    })
    return tier_table.sort_values(by="mean_orders", ascending=False)


def build_cell_table(df):
    """Aggregate Tier-1 listings by cuisine | price_tier (>=10 restaurants), sorted by mean_orders descending."""
    temp = df.copy()
    temp["cell"] = temp["cuisine"] + " | " + temp["price_tier"]
    cell_table = pd.DataFrame({
        "restaurants": temp.groupby("cell")["restaurant_id"].count(),
        "mean_orders": temp.groupby("cell")["monthly_orders"].mean(),
    })
    cell_table = cell_table[cell_table["restaurants"] >= 10]
    return cell_table.sort_values(by="mean_orders", ascending=False)


def run_part_b():
    os.makedirs("outputs", exist_ok=True)
    df, _, _ = clean_data()

    cuisine_table = build_cuisine_table(df)
    tier_table = build_tier_table(df)
    cell_table = build_cell_table(df)

    cuisine_table.to_csv("outputs/part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f")
    tier_table.to_csv("outputs/part_b_tier_table.csv", index_label="price_tier", float_format="%.4f")
    cell_table.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")

    cuisine_by_mean = cuisine_table.sort_values(by="mean_orders", ascending=False)

    top_total_cuisine = str(cuisine_table.index[0])
    top_total_val = float(cuisine_table.loc[top_total_cuisine, "total_orders"])
    top_cuisine_total_orders = int(top_total_val) if top_total_val.is_integer() else top_total_val

    top_mean_cuisine = str(cuisine_by_mean.index[0])
    top_mean_val = float(cuisine_by_mean.loc[top_mean_cuisine, "mean_orders"])

    top_tier = str(tier_table.index[0])
    best_cell = str(cell_table.index[0])
    best_cell_mean = float(cell_table.loc[best_cell, "mean_orders"])

    # B.2 Hypothesis tests (one-tailed Welch's t-test, H1: mean(a) < mean(b), alpha = 0.05)
    premium_orders = df.loc[df["price_tier"] == "Premium", "monthly_orders"]
    mid_orders = df.loc[df["price_tier"] == "Mid", "monthly_orders"]
    t1_mean_a, t1_mean_b, t1_t, t1_df, t1_p = welch_test(premium_orders, mid_orders)

    pizza_orders = df.loc[df["cuisine"] == "Pizza", "monthly_orders"]
    mughlai_orders = df.loc[df["cuisine"] == "Mughlai", "monthly_orders"]
    t2_mean_a, t2_mean_b, t2_t, t2_df, t2_p = welch_test(pizza_orders, mughlai_orders)

    results = {
        "top_cuisine_by_total_orders": top_total_cuisine,
        "top_cuisine_total_orders": top_cuisine_total_orders,
        "top_cuisine_by_mean_orders": top_mean_cuisine,
        "top_cuisine_mean_orders": top_mean_val,
        "top_price_tier_by_mean_orders": top_tier,
        "mean_orders_Budget": float(tier_table.loc["Budget", "mean_orders"]),
        "mean_orders_Mid": float(tier_table.loc["Mid", "mean_orders"]),
        "mean_orders_Premium": float(tier_table.loc["Premium", "mean_orders"]),
        "mean_orders_Luxe": float(tier_table.loc["Luxe", "mean_orders"]),
        "cells_with_10_or_more": int(len(cell_table)),
        "best_cell": best_cell,
        "best_cell_mean_orders": best_cell_mean,
        "test1_mean_a": float(t1_mean_a),
        "test1_mean_b": float(t1_mean_b),
        "test1_t": float(t1_t),
        "test1_df": float(t1_df),
        "test1_p_one_tail": float(t1_p),
        "test1_reject_h0": bool(t1_p < 0.05),
        "test2_mean_a": float(t2_mean_a),
        "test2_mean_b": float(t2_mean_b),
        "test2_t": float(t2_t),
        "test2_df": float(t2_df),
        "test2_p_one_tail": float(t2_p),
        "test2_reject_h0": bool(t2_p < 0.05),
    }

    with open("outputs/part_b_results.txt", "w", encoding="utf-8") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    print("--- Part B results ---")
    for key, value in results.items():
        print(f"{key} = {fmt(value)}")
    print("\n--- Extra stats ---")
    print("Budget n =", int(tier_table.loc["Budget", "restaurants"]),
          "Mid n =", int(tier_table.loc["Mid", "restaurants"]),
          "Premium n =", int(tier_table.loc["Premium", "restaurants"]),
          "Luxe n =", int(tier_table.loc["Luxe", "restaurants"]))
    print("Pizza n =", int(len(pizza_orders)), "Mughlai n =", int(len(mughlai_orders)))


if __name__ == "__main__":
    run_part_b()
