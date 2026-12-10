"""Bezirks-Score fuer neue Helix-Ladepunkte.

Eingaben: config/weights.csv, data/public/*.csv, grid_capacity.csv, helix_stations.csv
Ausgabe:  output/district_ranking.csv
Jeder Schritt ist eine einfache Tabellenrechnung, damit das Netzplanungsteam sie jaehrlich nachrechnen kann.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def minmax(s: pd.Series) -> pd.Series:
    return (s - s.min()) / (s.max() - s.min())


def build() -> pd.DataFrame:
    pop = pd.read_csv(ROOT / "data/public/population_density_2025.csv")
    cars = pd.read_csv(ROOT / "data/public/car_stock_2025.csv")
    osm = pd.read_csv(ROOT / "data/public/charging_stations_osm_by_district_2026.csv")
    grid = pd.read_csv(ROOT / "grid_capacity.csv")
    helix = pd.read_csv(ROOT / "helix_stations.csv")

    hx = helix.groupby("district_no").agg(helix_points=("charging_points", "sum"),
                                          helix_util_pct=("avg_time_in_use_pct", "mean"))
    df = (grid[["district_no", "district_name", "grid_capacity", "max_new_capacity_kw_per_site"]]
          .merge(pop[["district_no", "population", "pop_density_per_km2"]], on="district_no")
          .merge(cars[["district_no", "pkw_total", "pkw_owner_female", "pkw_owner_male"]], on="district_no")
          .merge(osm[["district_no", "osm_points_est_assumption"]], on="district_no")
          .merge(hx, on="district_no", how="left"))
    df["helix_points"] = df["helix_points"].fillna(0).astype(int)

    # Private Pkw = Halter Frau + Mann; Kategorie 3 (vermutlich Firmen) bleibt draussen [Annahme]
    df["private_pkw"] = df["pkw_owner_female"] + df["pkw_owner_male"]
    df["public_points"] = df["osm_points_est_assumption"] + df["helix_points"]
    df["pkw_per_public_point"] = df["private_pkw"] / df["public_points"].clip(lower=1)

    w = pd.read_csv(ROOT / "config/weights.csv").set_index("criterion")["weight"]
    df["s_demand"] = minmax(df["private_pkw"])
    df["s_gap"] = minmax(df["pkw_per_public_point"])
    df["s_no_parking"] = minmax(df["pop_density_per_km2"])
    df["s_grid"] = minmax(df["max_new_capacity_kw_per_site"])
    df["score"] = sum(w[k] * df[f"s_{k}"] for k in w.index) * 100
    df = df.sort_values("score", ascending=False).reset_index(drop=True)
    df.insert(0, "rank", df.index + 1)
    return df


if __name__ == "__main__":
    out = build()
    (ROOT / "output").mkdir(exist_ok=True)
    out.to_csv(ROOT / "output/district_ranking.csv", index=False)
    cols = ["rank", "district_no", "district_name", "score", "private_pkw", "public_points",
            "pkw_per_public_point", "pop_density_per_km2", "grid_capacity", "helix_util_pct"]
    print(out[cols].round(1).to_string(index=False))
    v = out.dropna(subset=["helix_util_pct"])
    print(f"\nSpearman Score vs. Helix-Auslastung (n={len(v)}): "
          f"{v['score'].corr(v['helix_util_pct'], method='spearman'):.2f}")
    for k in ["s_demand", "s_gap", "s_no_parking", "s_grid"]:
        print(f"  {k}: {v[k].corr(v['helix_util_pct'], method='spearman'):.2f}")
