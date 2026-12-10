"""Kartenaufbau fuer die Demo (app.py) und den Pitch-Export.

Layer: Bezirksflaechen nach Netzkapazitaet, Heatmap 250x250 m (output/heatmap_250m.geojson),
POI-Kategorien (Supermaerkte, Garagen, P+R, Bahnhoefe, U-Bahn), Wettbewerber-Ladepunkte (OSM),
Helix-Bestand und die geplanten Standorte nach Welle.

Export fuer den Pitch (ohne Streamlit):  python src/mapviz.py
  -> output/strategy_map.html (interaktiv, alle Layer per LayerControl schaltbar)
  -> output/strategy_map.png  (statisch, fuer Folien)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import folium
import numpy as np
import pandas as pd
from folium.plugins import MarkerCluster

sys.path.insert(0, str(Path(__file__).resolve().parent))
import model  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/public/raw"
OUT = ROOT / "output"

WAVE_COL = {2027: "#d7301f", 2028: "#fc8d59", 2029: "#4575b4", 2030: "#91bfdb"}
GRID_COL = {"constrained": "#f4cccc", "medium": "#fff2cc", "high": "#d9ead3"}
HEAT_COL = {1: "#ffffcc", 2: "#ffeda0", 3: "#fed976", 4: "#feb24c", 5: "#fd8d3c", 6: "#fc4e2a", 7: "#bd0026"}  # YlOrRd
POI_STYLE = {  # category -> (Farbe, Label, Radius)
    "supermarket": ("#238b45", "Supermärkte", 3.5),
    "garage": ("#2171b5", "Garagen", 3.5),
    "pr": ("#e6550d", "P+R", 5),
    "train": ("#cb181d", "Bahnhöfe (Bahn)", 5),
    "subway": ("#6a51a3", "U-Bahn", 3),
}


def load_heat() -> dict | None:
    p = OUT / "heatmap_250m.geojson"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def load_pois() -> pd.DataFrame:
    from heatmap import load_pois as _lp
    return _lp()


def load_competitors() -> pd.DataFrame:
    ch = pd.read_csv(ROOT / "data/public/osm_charging_stations_vienna_2026-12-10.csv")
    return ch[ch["is_public"] == True]  # noqa: E712


def build_map(plan: pd.DataFrame, districts: pd.DataFrame, heat: dict | None = None, pois: pd.DataFrame | None = None,
              show_heat: bool = True, show_poi: set | None = None, show_comp: bool = True,
              visible_waves: set | None = None, show_plan: bool = True,
              candidates: pd.DataFrame | None = None) -> folium.Map:
    show_poi = show_poi if show_poi is not None else set(POI_STYLE)
    m = folium.Map(location=[48.208, 16.37], zoom_start=12, tiles="OpenStreetMap")

    # 1) Bezirksflaechen nach Netzkapazitaet
    gj = json.loads((RAW / "bezirksgrenzen_wien.geojson").read_text(encoding="utf-8"))
    gcap = districts.set_index("district_no")["grid_capacity"].to_dict()
    folium.GeoJson(gj, name="Netzkapazität je Bezirk",
                   style_function=lambda f: dict(fillColor=GRID_COL[gcap[int(f["properties"]["BEZNR"])]],
                                                 color="#888", weight=1, fillOpacity=0.35),
                   tooltip=folium.GeoJsonTooltip(["NAMEK_NUM"], aliases=["Bezirk"])).add_to(m)

    # 2) Heatmap 250x250 m: Nachfrage (Dichte, Pkw/km2) + Weissflaeche (Wettbewerb 500 m) + Netz
    if show_heat and heat:
        folium.GeoJson(heat, name="Heatmap 250 m (Score 0-100)",
                       style_function=lambda f: dict(fillColor=HEAT_COL[int(f["properties"]["score_class"])],
                                                      color="", weight=0, fillOpacity=0.55),
                       tooltip=folium.GeoJsonTooltip(
                           fields=["district_name", "score", "comp_points_500m", "n_supermarket_250m",
                                   "n_garage_250m", "n_pr_250m", "n_train_250m", "grid_capacity"],
                           aliases=["Bezirk", "Score", "Wettbewerber-Punkte 500 m", "Supermärkte 250 m",
                                    "Garagen 250 m", "P+R 250 m", "Bahnhöfe 250 m", "Netz"],
                           localize=True)).add_to(m)

    # 3) POI-Kategorien
    if pois is not None:
        for cat, (color, label, radius) in POI_STYLE.items():
            if cat not in show_poi:
                continue
            sub = pois[pois.category == cat]
            if not len(sub):
                continue
            fg = folium.FeatureGroup(name=f"{label} ({len(sub)})", show=True)
            cl = MarkerCluster().add_to(fg)
            for _, r in sub.iterrows():
                nm = r["name"] or r["brand"] or r["osm_id"]
                extra = f' · {r["brand"]}' if r["brand"] and r["brand"] != r["name"] else ""
                extra += f' · {r["operator"]}' if r["operator"] else ""
                folium.CircleMarker([r.lat, r.lon], radius=radius, color=color, fill=True, fill_opacity=0.8,
                                    tooltip=f"{label[:-1] if label.endswith('e') else label}: {nm}{extra}").add_to(cl)
            fg.add_to(m)

    # 4) Wettbewerber-Ladepunkte (OSM, oeffentlich)
    if show_comp:
        ch = load_competitors()
        fg = folium.FeatureGroup(name=f"Wettbewerber-Ladepunkte ({len(ch)})", show=False)
        cl = MarkerCluster().add_to(fg)
        for _, r in ch.iterrows():
            folium.CircleMarker([r.lat, r.lon], radius=2.5, color="#777", fill=True, fill_opacity=0.6,
                                tooltip=f'{r.get("operator") or r.get("network") or "unbekannt"} · '
                                        f'{r.get("name") or r.osm_id} · {r.get("capacity", "")} Punkte').add_to(cl)
        fg.add_to(m)

    # 5) Helix-Bestand
    hx = pd.read_csv(ROOT / "helix_stations.csv")
    fg = folium.FeatureGroup(name="Helix-Bestand (60 Punkte)", show=True)
    for _, r in hx.iterrows():
        folium.CircleMarker([r.latitude, r.longitude], radius=3.5, color="#222", fill=True,
                            tooltip=f"Bestand {r.station_id} ({r.location_type}), {r.avg_time_in_use_pct} % Auslastung").add_to(fg)
    fg.add_to(m)

    # 6) Geplante Standorte nach Welle
    if show_plan:
        for wave, col in WAVE_COL.items():
            sub = plan[plan.wave == wave]
            fg = folium.FeatureGroup(name=f"Welle {wave} ({len(sub)} Standorte)",
                                     show=True if visible_waves is None else wave in visible_waves)
            for _, r in sub.iterrows():
                size = 9 if r.site_type == "DC-Hub" else 7 if r.site_type == "Batterie-DC" else 4 + r.ac_points * 0.5
                folium.CircleMarker([r.lat, r.lon], radius=size, color=col, fill=True, fill_opacity=0.85,
                                    weight=3 if r.site_type != "AC" else 1,
                                    tooltip=(f"{r.wave} · {r.site_type} · {r['name']} ({r.partner})<br>"
                                             f"{int(r.dc_points)} DC / {int(r.ac_points)} AC · Score {r.score:.0f} · "
                                             f"{int(r.public_points_500m)} Wettbewerber-Punkte im Umkreis 500 m")).add_to(fg)
            fg.add_to(m)

    # 7) Alle Kandidaten der gewaehlten Strategie (Potenzial, nicht gewaehlt)
    if candidates is not None and len(candidates):
        kind_col = {"wohnbau": "#74c476", "garage": "#9ecae1", "retail_large": "#fdae6b"}
        fg = folium.FeatureGroup(name=f"Kandidaten ({len(candidates)})", show=True)
        for _, r in candidates.iterrows():
            folium.CircleMarker([r.lat, r.lon], radius=3, color=kind_col.get(r.get("kind", ""), "#999"),
                                fill=True, fill_opacity=0.45,
                                tooltip=f"Kandidat {r.get('kind', '')} · {r.get('name', '')} · Score {r.get('score', 0):.0f}").add_to(fg)
        fg.add_to(m)

    folium.LayerControl(collapsed=False).add_to(m)
    return m


def export_html():
    polys, d = model.districts()
    plan = pd.read_csv(OUT / "plan_500.csv")
    m = build_map(plan, d, heat=load_heat(), pois=load_pois(), show_heat=True,
                  show_poi=set(POI_STYLE), show_comp=True)
    m.save(str(OUT / "strategy_map.html"))
    print("gespeichert: output/strategy_map.html")


def export_png():
    """Statische Uebersicht fuer Folien: Heatmap-Zellen, Bezirke, POI, Plan."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import PatchCollection
    from matplotlib.patches import Polygon as MplPolygon, Patch
    from pyproj import Transformer
    from shapely.geometry import shape

    to_utm = Transformer.from_crs("EPSG:4326", "EPSG:32633", always_xy=True)
    heat = json.loads((OUT / "heatmap_250m.geojson").read_text(encoding="utf-8"))
    fig, ax = plt.subplots(figsize=(13, 11))
    patches, colors = [], []
    for f in heat["features"]:
        ring = np.array(f["geometry"]["coordinates"][0])
        x, y = to_utm.transform(ring[:, 0], ring[:, 1])
        patches.append(MplPolygon(np.column_stack([x, y]), closed=True))
        colors.append(HEAT_COL[int(f["properties"]["score_class"])])
    ax.add_collection(PatchCollection(patches, facecolor=colors, edgecolor="none", alpha=0.75))

    gj = json.loads((RAW / "bezirksgrenzen_wien.geojson").read_text(encoding="utf-8"))
    for f in gj["features"]:
        ring = np.array(shape(f["geometry"]).exterior.coords)
        x, y = to_utm.transform(ring[:, 0], ring[:, 1])
        ax.plot(x, y, color="#555", lw=0.8)

    pois = load_pois()
    for cat, (color, label, _) in POI_STYLE.items():
        p = pois[pois.category == cat]
        if len(p):
            x, y = to_utm.transform(p.lon.to_numpy(), p.lat.to_numpy())
            ax.scatter(x, y, s=14 if cat in ("pr", "train") else 8, c=color, label=f"{label} ({len(p)})",
                       edgecolor="white", linewidth=0.3, zorder=5)
    hx = pd.read_csv(ROOT / "helix_stations.csv")
    x, y = to_utm.transform(hx.longitude.to_numpy(), hx.latitude.to_numpy())
    ax.scatter(x, y, s=18, c="#222", marker="s", label=f"Helix-Bestand ({len(hx)} Stationen)", zorder=6)
    plan = pd.read_csv(OUT / "plan_500.csv")
    for wave, col in WAVE_COL.items():
        p = plan[plan.wave == wave]
        x, y = to_utm.transform(p.lon.to_numpy(), p.lat.to_numpy())
        ax.scatter(x, y, s=28 + 6 * (p.dc_points + p.ac_points), facecolor=col, edgecolor="black",
                   linewidth=0.6, label=f"Welle {wave} ({len(p)} Standorte)", zorder=7)

    handles = [Patch(facecolor=HEAT_COL[i], label=f"Score-Klasse {i}") for i in range(1, 8)]
    handles += ax.get_legend_handles_labels()[0]
    ax.legend(handles=handles, loc="lower left", fontsize=8, ncol=2, framealpha=0.9)
    ax.set_title("Helix Charging Wien: Heatmap 250 m (Nachfrage + Wettbewerbs-Weissflaeche + Netz) "
                 "mit Strategie-Standorten", fontsize=12)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(OUT / "strategy_map.png", dpi=200, bbox_inches="tight")
    print("gespeichert: output/strategy_map.png")


if __name__ == "__main__":
    export_html()
    export_png()
