import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt
from part_a import clean_data
from part_b import build_cuisine_table


def compute_scores(cuisine_table, w_orders=0.50, w_rating=0.30, w_restaurants=-0.20):
    """Compute z-scores across cuisines (full precision, pandas default std) and weighted score."""
    z_orders = (cuisine_table["mean_orders"] - cuisine_table["mean_orders"].mean()) / cuisine_table["mean_orders"].std()
    z_rating = (cuisine_table["mean_rating"] - cuisine_table["mean_rating"].mean()) / cuisine_table["mean_rating"].std()
    z_restaurants = (cuisine_table["restaurants"] - cuisine_table["restaurants"].mean()) / cuisine_table["restaurants"].std()

    score = w_orders * z_orders + w_rating * z_rating + w_restaurants * z_restaurants

    out = pd.DataFrame({
        "z_mean_orders": z_orders,
        "z_mean_rating": z_rating,
        "z_restaurants": z_restaurants,
        "score": score,
    })
    return out.sort_values(by="score", ascending=False)


def run_part_c():
    os.makedirs("outputs", exist_ok=True)
    df, _, _ = clean_data()
    cuisine_table = build_cuisine_table(df)

    base = compute_scores(cuisine_table, 0.50, 0.30, -0.20)
    base.to_csv("outputs/part_c_scores.csv", index_label="cuisine", float_format="%.4f")

    base_top3 = [str(x) for x in base.index[:3]]

    alt_sets = {
        "demand": (0.70, 0.20, -0.10),
        "quality": (0.30, 0.50, -0.20),
        "headroom": (0.40, 0.20, -0.40),
    }

    alt_top3 = {}
    for name, (wo, wr, wc) in alt_sets.items():
        alt_scores = compute_scores(cuisine_table, wo, wr, wc)
        alt_top3[name] = [str(x) for x in alt_scores.index[:3]]

    stable = [
        c for c in base_top3
        if c in alt_top3["demand"] and c in alt_top3["quality"] and c in alt_top3["headroom"]
    ]
    stable_str = "; ".join(stable) if stable else "none"

    results = {
        "pick_1": base_top3[0],
        "pick_2": base_top3[1],
        "pick_3": base_top3[2],
        "pick_1_score": float(base.loc[base_top3[0], "score"]),
        "pick_2_score": float(base.loc[base_top3[1], "score"]),
        "pick_3_score": float(base.loc[base_top3[2], "score"]),
        "top3_demand": "; ".join(alt_top3["demand"]),
        "top3_quality": "; ".join(alt_top3["quality"]),
        "top3_headroom": "; ".join(alt_top3["headroom"]),
        "stable_in_all_four": stable_str,
        "count_stable_in_all_four": int(len(stable)),
    }

    with open("outputs/part_c_results.txt", "w", encoding="utf-8") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    print("--- Part C results ---")
    for key, value in results.items():
        print(f"{key} = {fmt(value)}")
    print("\n--- Rank 3 vs Rank 4 ---")
    c4 = str(base.index[3])
    print(f"pick_3 ({base_top3[2]}) = {base.loc[base_top3[2], 'score']:.4f}")
    print(f"rank_4 ({c4}) = {base.loc[c4, 'score']:.4f}")
    print(f"gap = {base.loc[base_top3[2], 'score'] - base.loc[c4, 'score']:.4f}")


if __name__ == "__main__":
    run_part_c()
