"""250x250-m-Raster (Heatmap) ueber Wien aus Nachfrage- und Wettbewerbs-Signalen.

Zellen liegen in EPSG:32633 (UTM 33N, Meter), damit 250 m wirklich 250 m sind.
Signale je Zelle:
- Bezirkswerte: Bevoelkerungsdichte, private Pkw/km2, Netzkapazitaet (grid_capacity.csv)
- Wettbewerb: oeffentliche Ladepunkte (OSM 2026) im Umkreis 500 m, naechster Helix-Bestand
- POI im Umkreis 250 m: Supermaerkte, Garagen, P+R, Bahnhoefe (osm_pois_vienna.json)
Score je Zelle = gleiches Gewichtungs-Framework wie die Standortbewertung (config/weights.csv).

Ausgabe: output/heatmap_250m.csv (Zellzentren + Signale), output/heatmap_250m.geojson (Zellpolygone)
Aufruf: python src/heatmap.py [cell_m]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from pyproj import Transformer
from shapely.geometry import box

sys.path.insert(0, str(Path(__file__).resolve().parent))
import model  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/public/raw"
OUT = ROOT / "output"
CELL_M = 250
TO_UTM = Transformer.from_crs("EPSG:4326", "EPSG:32633", always_xy=True)
TO_WGS = Transformer.from_crs("EPSG:32633", "EPSG:4326", always_xy=True)


def load_pois() -> pd.DataFrame:
    """POI-Layer aus osm_pois_vienna.json: category in supermarket/garage/pr/train/subway."""
    els = json.loads((RAW / "osm_pois_vienna.json").read_text(encoding="utf-8"))["elements"]
    rows = []
    for e in els:
        t = e.get("tags", {})
        lat = e.get("lat", e.get("center", {}).get("lat"))
        lon = e.get("lon", e.get("center", {}).get("lon"))
        if lat is None:
            continue
        name = t.get("name", "")
        if t.get("shop") in ("supermarket", "convenience"):
            cat = "supermarket"
        elif t.get("public_transport") == "park_ride" or (t.get("amenity") == "parking" and (
                t.get("park_ride", "").lower() in ("yes", "true", "1")
                or any(k in name.lower() for k in ("p+r", "park & ride", "parken und reisen", "park+ride")))):
            cat = "pr"
        elif t.get("railway") == "station" and t.get("station") == "subway" and t.get("train") != "yes":
            cat = "subway"
        elif t.get("railway") == "station":
            cat = "train"  # train=yes oder reiner Bahnhof (S-Bahn etc.)
        elif t.get("amenity") == "parking" and t.get("parking") in ("multi-storey", "underground"):
            cat = "garage"
        else:
            continue
        rows.append(dict(osm_id=f'{e["type"]}/{e["id"]}', category=cat, name=t.get("name", ""),
                         brand=t.get("brand", ""), operator=t.get("operator", ""), ref=t.get("ref", ""),
                         lat=lat, lon=lon))
    df = pd.DataFrame(rows).drop_duplicates("osm_id")
    polys, _ = model.districts()
    df["district_no"] = [model.district_of(a, b, polys) for a, b in zip(df.lat, df.lon)]
    return df.dropna(subset=["district_no"]).astype({"district_no": int}).reset_index(drop=True)


def dist_matrix(a_lat, a_lon, b_lat, b_lon):
    """Euklidische Distanz in Metern (UTM 33N) zwischen allen Paaren."""
    ax, ay = TO_UTM.transform(a_lon, a_lat)
    bx, by = TO_UTM.transform(b_lon, b_lat)
    ax = np.asarray(ax)[:, None]; ay = np.asarray(ay)[:, None]
    bx = np.asarray(bx)[None, :]; by = np.asarray(by)[None, :]
    return np.hypot(ax - bx, ay - by)


def minmax(s: pd.Series) -> pd.Series:
    return (s - s.min()) / (s.max() - s.min()) if s.max() > s.min() else s * 0


def build(cell_m: int = CELL_M) -> pd.DataFrame:
    from shapely import transform as shp_transform
    from shapely.ops import unary_union

    def _to_utm(geom):
        def f(coords):
            x, y = TO_UTM.transform(coords[:, 0], coords[:, 1])
            return np.column_stack([x, y])
        return shp_transform(geom, f)

    polys, d = model.districts()
    vienna = _to_utm(unary_union([p for _, p in polys]))
    minx, miny, maxx, maxy = vienna.bounds
    xs = np.arange(minx, maxx, cell_m)
    ys = np.arange(miny, maxy, cell_m)
    cells = []
    for x in xs:
        for y in ys:
            c = box(x, y, x + cell_m, y + cell_m)
            if vienna.contains(c.centroid):
                cells.append(c)
    g = pd.DataFrame({"geometry": cells})
    g["cell_id"] = np.arange(len(g))
    cx, cy = TO_WGS.transform(*[np.array(v) for v in zip(*[(c.centroid.x, c.centroid.y) for c in cells])])
    g["lat"], g["lon"] = cy, cx
    g["district_no"] = [model.district_of(a, b, polys) for a, b in zip(g.lat, g.lon)]
    g = g.dropna(subset=["district_no"]).astype({"district_no": int}).merge(d, on="district_no")

    # Wettbewerb: oeffentliche OSM-Ladepunkte im Umkreis 500 m (capacity als Punkte, fehlend = 2 [Annahme])
    ch = pd.read_csv(ROOT / "data/public/osm_charging_stations_vienna_2026-12-10.csv")
    ch = ch[ch["is_public"] == True]  # noqa: E712
    ch_pts = ch["capacity"].fillna(2).clip(upper=20).to_numpy()
    dm = dist_matrix(g.lat.to_numpy(), g.lon.to_numpy(), ch.lat.to_numpy(), ch.lon.to_numpy())
    g["comp_points_500m"] = (ch_pts[None, :] * (dm < 500)).sum(axis=1).round(1)
    hx = pd.read_csv(ROOT / "helix_stations.csv")
    dh = dist_matrix(g.lat.to_numpy(), g.lon.to_numpy(), hx.latitude.to_numpy(), hx.longitude.to_numpy())
    g["dist_helix_m"] = dh.min(axis=1).round(0)
    g["helix_points_500m"] = (hx.charging_points.to_numpy()[None, :] * (dh < 500)).sum(axis=1)

    # POI je Zelle (Umkreis 250 m um Zellzentrum)
    pois = load_pois()
    for cat in ["supermarket", "garage", "pr", "train", "subway"]:
        p = pois[pois.category == cat]
        if len(p):
            dp = dist_matrix(g.lat.to_numpy(), g.lon.to_numpy(), p.lat.to_numpy(), p.lon.to_numpy())
            g[f"n_{cat}_250m"] = (dp < 250).sum(axis=1)
        else:
            g[f"n_{cat}_250m"] = 0

    # Score je Zelle: gleiche Kriterien/Gewichte wie die Standortbewertung (config/weights.csv)
    w = model.load_weights()
    g["f_density"] = minmax(g["pop_density_per_km2"])
    g["f_ev_potential"] = minmax(g["private_pkw_per_km2"])
    g["f_gap"] = minmax(1 / (1 + g["comp_points_500m"]))
    g["f_grid"] = g["grid_capacity"].map({"constrained": 0.0, "medium": 0.5, "high": 1.0})
    g["f_distance_helix"] = (g["dist_helix_m"].clip(upper=1000) / 1000)
    g["score"] = (100 * sum(w[k] * g[f"f_{k}"] for k in w.index)).round(1)
    g["score_class"] = pd.qcut(g["score"], 7, labels=False, duplicates="drop") + 1  # 1..7
    return g.sort_values("score", ascending=False).reset_index(drop=True)


def export(g: pd.DataFrame, cell_m: int = CELL_M):
    OUT.mkdir(exist_ok=True)
    cols = ["cell_id", "lat", "lon", "district_no", "district_name", "grid_capacity", "max_new_capacity_kw_per_site",
            "pop_density_per_km2", "private_pkw_per_km2", "comp_points_500m", "helix_points_500m", "dist_helix_m",
            "n_supermarket_250m", "n_garage_250m", "n_pr_250m", "n_train_250m", "n_subway_250m",
            "f_density", "f_ev_potential", "f_gap", "f_grid", "f_distance_helix", "score", "score_class"]
    g[cols].round(4).to_csv(OUT / "heatmap_250m.csv", index=False)
    feats = []
    for _, r in g.iterrows():
        coords = np.array(r.geometry.exterior.coords)
        wx, wy = TO_WGS.transform(coords[:, 0], coords[:, 1])
        ring = [[round(x, 6), round(y, 6)] for x, y in zip(wx, wy)]
        feats.append({"type": "Feature",
                      "properties": {k: (r[k] if not isinstance(r[k], (np.floating, np.integer)) else r[k].item())
                                     for k in ["cell_id", "district_no", "district_name", "grid_capacity", "score",
                                               "score_class", "comp_points_500m", "helix_points_500m", "dist_helix_m",
                                               "n_supermarket_250m", "n_garage_250m", "n_pr_250m", "n_train_250m",
                                               "n_subway_250m", "pop_density_per_km2", "private_pkw_per_km2"]},
                      "geometry": {"type": "Polygon", "coordinates": [ring]}})
    gj = {"type": "FeatureCollection", "features": feats}
    (OUT / "heatmap_250m.geojson").write_text(json.dumps(gj), encoding="utf-8")
    print(f"Zellen: {len(g)} (250 m Raster ueber Wien), Dateien: output/heatmap_250m.csv/.geojson")
    print(g.groupby("score_class")["score"].agg(["count", "min", "max"]).round(1))
    print("\nTop-10 Zellen nach Score:")
    print(g.head(10)[["cell_id", "district_name", "score", "comp_points_500m", "n_supermarket_250m",
                      "n_garage_250m", "n_pr_250m", "n_train_250m", "grid_capacity", "lat", "lon"]].to_string(index=False))


if __name__ == "__main__":
    cell = int(sys.argv[1]) if len(sys.argv) > 1 else CELL_M
    export(build(cell), cell)
