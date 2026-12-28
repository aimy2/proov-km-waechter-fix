# analyze.py
# SUMMARY: Breakdown risk is driven by km since the last service (strongest), then daily distance and
# load (they move together, r=0.88, so they are largely one signal: hard, busy use).
# Total mileage and age do NOT matter: both groups average the same (53.3k km, 5.9 years). The
# score is built only from columns that separate the groups, so it ignores mileage and age.
#
# fleet_history.csv has one row per car (120 of them) and a "broke_down" column (1 = it later
# broke down). Run:  python analyze.py

from pathlib import Path

import pandas as pd

CANDIDATES = ["odometer_km", "km_since_service", "avg_daily_km", "load_factor", "age_years"]
MIN_GAP = 0.3   # a column counts only if the two group averages differ by 0.3+ standard deviations


def group_gaps(df: pd.DataFrame) -> pd.DataFrame:
    """Compare cars that broke down with those that did not, column by column."""
    means = df.groupby("broke_down")[CANDIDATES].mean().T
    means.columns = ["ok_avg", "broke_avg"]
    means["gap_in_std"] = (means["broke_avg"] - means["ok_avg"]) / df[CANDIDATES].std()
    return means


def risk_scores(df: pd.DataFrame, gaps: pd.DataFrame) -> pd.Series:
    """Score each car 0-100 from the columns that separate the groups, weighted by how well."""
    useful = gaps[gaps["gap_in_std"].abs() >= MIN_GAP]["gap_in_std"]
    z = (df[useful.index] - df[useful.index].mean()) / df[useful.index].std()
    raw = (z * useful).sum(axis=1)
    return (100 * (raw - raw.min()) / (raw.max() - raw.min())).round(1)


def main() -> None:
    df = pd.read_csv(Path(__file__).with_name("fleet_history.csv"))

    gaps = group_gaps(df)
    print("Do the groups differ? (gap in standard deviations; 0 = no difference)")
    print(gaps.round(2).to_string())
    used = gaps[gaps["gap_in_std"].abs() >= MIN_GAP].index.tolist()
    ignored = [c for c in CANDIDATES if c not in used]
    print(f"\nScore uses: {', '.join(used)}")
    print(f"Ignored (no real difference): {', '.join(ignored)}")

    df["risk"] = risk_scores(df, gaps)
    ranked = df.sort_values("risk", ascending=False)

    broke = int(df["broke_down"].sum())
    caught = int(ranked.head(30)["broke_down"].sum())
    print(f"\nSanity check: {caught} of the {broke} cars that broke down are in the top 30 by risk "
          f"(random would be about {broke * 30 / len(df):.0f}).")

    print("\nCars ranked by breakdown risk (0-100), highest first:")
    print(ranked[["car_id", "risk", "km_since_service", "avg_daily_km", "load_factor", "broke_down"]]
          .to_string(index=False))


if __name__ == "__main__":
    main()
