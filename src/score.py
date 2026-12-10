"""Backtest und Robustheit des Standort-Scores (research/K_korrelation.md).

1. Bewertet die 30 Helix-Bestandsstandorte mit demselben Score wie die Kandidaten (src/model.py)
   und vergleicht ihn mit der gemessenen Auslastung (Spearman).
2. Prueft, wie stabil die Top 100 Garagen bei Gewichten +-20 % bleiben.
Aufruf:  python src/score.py
"""
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

sys.path.insert(0, str(Path(__file__).resolve().parent))
import model as m  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def backtest():
    polys, d = m.districts()
    hx = pd.read_csv(ROOT / "helix_stations.csv")
    s = hx.rename(columns={"latitude": "lat", "longitude": "lon"})[
        ["station_id", "lat", "lon", "district_no", "avg_time_in_use_pct"]].assign(kind="bestand")
    sc = m.score_sites(s, d, m.load_weights())
    r, p = spearmanr(sc.score, sc.avg_time_in_use_pct)
    print(f"Score vs. Helix-Auslastung: Spearman {r:+.2f}, p = {p:.2f}, n = {len(sc)}")
    for k in m.load_weights().index:
        col = sc[f"f_{k}"]
        if col.nunique() > 1:
            rk, pk = spearmanr(col, sc.avg_time_in_use_pct)
            print(f"  {k:15s} {rk:+.2f} (p = {pk:.2f})")
    print("  Nachweisbar erst ab |rho| >= 0,36 (n = 30, 5 %); die Daten belegen oder widerlegen den Score nicht.")


def robustness(runs: int = 200, top: int = 100):
    polys, d = m.districts()
    w, sites = m.load_weights(), m.partner_sites(polys)
    base = set(m.score_sites(sites, d, w).osm_id[:top])
    rng = np.random.default_rng(1)
    ov = []
    for _ in range(runs):
        w2 = w * rng.uniform(0.8, 1.2, len(w))
        ov.append(len(base & set(m.score_sites(sites, d, w2 / w2.sum()).osm_id[:top])))
    print(f"Gewichte +-20 % ({runs} Laeufe): Top {top} bleiben im Median {np.median(ov):.0f}, "
          f"im 5-%-Fall {np.percentile(ov, 5):.0f} gleich")


if __name__ == "__main__":
    backtest()
    robustness()
