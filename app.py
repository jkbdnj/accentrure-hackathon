"""Helix Charging Planner - Demo.  Start:  streamlit run app.py"""
import json
import time

import folium
import pandas as pd
import requests
import streamlit as st
from streamlit_folium import st_folium

import sys
sys.path.insert(0, "src")
import model  # noqa: E402

st.set_page_config(page_title="Helix Charging Planner", layout="wide")


@st.cache_data
def base_data():
    polys, d = model.districts()
    return model.partner_sites(polys), d


@st.cache_data(ttl=900)
def live_prices():
    """Day-Ahead-Preise AT fuer heute und morgen (aWATTar API, EPEX Spot)."""
    now = int(time.time() // 86400 * 86400 * 1000)
    r = requests.get("https://api.awattar.at/v1/marketdata", params={"start": now - 3600_000, "end": now + 2 * 86400_000},
                     headers={"User-Agent": "TU-Wien-Hackathon-Ladeplanung/1.0"}, timeout=15)
    r.raise_for_status()
    p = pd.DataFrame(r.json()["data"])
    p["Zeit"] = pd.to_datetime(p.start_timestamp, unit="ms", utc=True).dt.tz_convert("Europe/Vienna")
    p["EUR/kWh"] = p.marketprice / 1000
    return p[["Zeit", "EUR/kWh"]]


sites_raw, districts = base_data()
A = model.load_assumptions()
W = model.load_weights()

# ---------- Seitenleiste: Stellschrauben ----------
st.sidebar.header("Gewichte der Kriterien")
labels = {"density": "Laternenparker (Einwohnerdichte)", "ev_potential": "E-Auto-Potenzial (Pkw/km²)",
          "gap": "Versorgungslücke (500 m)", "grid": "Netzkapazität", "distance_helix": "Abstand zum Helix-Bestand"}
w = pd.Series({k: st.sidebar.slider(labels[k], 0.0, 1.0, float(W[k]), 0.05) for k in W.index})
w = w / w.sum() if w.sum() > 0 else W

st.sidebar.header("Stage-Gates Welle 1")
st.sidebar.caption("Eine Welle startet nur, wenn ihre Gates erfüllt sind. Gate 0 Brandschutz (Sprinkler/BMA für DC in Garagen, MA 37) ist Voraussetzung.")
a = dict(A)
for g, (label, _) in model.GATES.items():
    a[g] = float(st.sidebar.toggle(label, value=bool(A[g]), key=g))

st.sidebar.header("Business Case (Annahmen)")
if not a["gate_anchor"]:
    a["dc_kwh_per_point_day"] = st.sidebar.slider("kWh je DC-Punkt und Tag (ohne Anker)", 80, 250, int(A["dc_kwh_per_point_day"]), 10)
    a["hub_peak_kw"] = st.sidebar.slider("Abgerechnete Spitze je Hub kW", 150, 600, int(A["hub_peak_kw"]), 50)
a["ac_kwh_per_point_day"] = st.sidebar.slider("kWh je AC-Punkt und Tag", 5, 30, int(A["ac_kwh_per_point_day"]), 1)
a["loc_effect"] = st.sidebar.slider("Lage wirkt auf Auslastung (± je nach Score)", 0.0, 0.5, float(A.get("loc_effect", 0)), 0.05,
                                    help="Bester Standort +x, schwächster −x, Mittel aller Punkte gleich. [Annahme], der Backtest bestätigt das nicht; der Pilot misst es.")
a["dc_dynamic"] = float(st.sidebar.toggle("DC-Preis dynamisch (Börse + Aufschlag)", value=bool(A["dc_dynamic"])))
if a["dc_dynamic"]:
    a["dc_markup"] = st.sidebar.slider("Ad-hoc-DC-Aufschlag netto €/kWh", 0.20, 0.50, float(A["dc_markup"]), 0.01)
else:
    a["price_dc_net"] = st.sidebar.slider("DC-Festpreis netto €/kWh", 0.30, 0.60, float(A["price_dc_net"]), 0.01)
a["spot_markup"] = st.sidebar.slider("Strompreis-Szenario (× letzte 12 Monate)", 0.5, 2.0, 1.0, 0.1)
a["grid_levies"] = st.sidebar.slider("Netzentgelt + Abgaben €/kWh", 0.0, 0.15, float(A["grid_levies"]), 0.01)
a["power_price_kw_year"] = st.sidebar.slider("Leistungspreis €/kW/Jahr", 0, 150, int(A["power_price_kw_year"]), 5)
a["anchor_share"] = st.sidebar.slider("Anteil Ankerkunden an DC-kWh", 0.0, 1.0, float(A["anchor_share"]), 0.1)
if not a["gate_kvo"]:
    a["thg_credit_eur_kwh"] = st.sidebar.slider("KVO-Erlös €/kWh (ohne Vertrag)", 0.0, 0.10, 0.0, 0.01)
FOE = {"Keine (Basis, eRide-Topf ausgeschöpft)": {}, "Alte Pauschale: 13.000 € DC, 900 € AC": dict(subsidy_dc_point_eur=13000, subsidy_ac_point_eur=900),
       "eCharge 30 % auf DC": dict(subsidy_dc_share=0.3), "eCharge 60 % auf DC (Bestfall)": dict(subsidy_dc_share=0.6)}
a |= FOE[st.sidebar.selectbox("Förderung (nur Upside)", list(FOE))]
a["smart_charging"] = float(st.sidebar.toggle("AC Smart Charging (billigste Nachtstunden)", value=True))

sites = model.score_sites(sites_raw, districts, w)
plan = model.plan(sites)
bc = model.business_case(plan, a)

# ---------- Kopf ----------
st.title("Helix Charging – die ersten 500 Ladepunkte in Wien")
st.caption("Helix lädt dort, wo Wien parkt: nachts in Wohnhaus- und öffentlichen Garagen, tagsüber an DC-Hubs mit Flotten-Ankerkunden. "
           "Handelsketten sind in Wien schon an andere Betreiber gebunden und deshalb ausgeschlossen [Kooperationen angenommen].")
k = st.columns(6)
k[0].metric("Ladepunkte", f"{int(plan.dc_points.sum() + plan.ac_points.sum() + 60)}", "inkl. 60 Bestand")
_pts = plan.dc_points + plan.ac_points
k[5].metric("AFIR-öffentlich", f"{int(_pts[plan.afir_status == 'sicher'].sum() + 60)} sicher",
            f"{int(_pts[plan.afir_status != 'sicher'].sum())} bedingt (Garage öffnen)", delta_color="off")
k[1].metric("Standorte neu", len(plan))
k[2].metric("Capex Welle 1", f"{bc['capex']/1e6:.2f} Mio €", f"−{bc['subsidy']/1e3:.0f} T€ Förderung" if bc["subsidy"] else None)
k[3].metric("Payback Welle 1", f"{bc['payback_years']:.1f} J." if bc["payback_years"] else "> 15 J.",
            ("unter 8 J." if bc["payback_years"] <= 7.95 else "an der Grenze 8 J." if bc["payback_years"] < 8.05 else "über 8 J.")
            if bc["payback_years"] else "über 8 J.", delta_color="normal" if bc["payback_years"] and bc["payback_years"] < 8.05 else "inverse")
k[4].metric("Marge DC / AC", f"{bc['margin_dc']:.2f} / {bc['margin_ac']:.2f} €/kWh")

tab_map, tab_bc, tab_power, tab_method = st.tabs(["Karte und Wellen", "Business Case", "Strompreis live", "Methode und Quellen"])

with tab_map:
    WAVE_COL = {2027: "#d7301f", 2028: "#fc8d59", 2029: "#4575b4", 2030: "#91bfdb"}
    GRID_COL = {"constrained": "#f4cccc", "medium": "#fff2cc", "high": "#d9ead3"}
    m = folium.Map(location=[48.208, 16.37], zoom_start=12, tiles="cartodbpositron")
    gj = json.loads((model.RAW / "bezirksgrenzen_wien.geojson").read_text(encoding="utf-8"))
    gcap = districts.set_index("district_no")["grid_capacity"].to_dict()
    folium.GeoJson(gj, style_function=lambda f: dict(fillColor=GRID_COL[gcap[int(f["properties"]["BEZNR"])]],
                                                       color="#888", weight=1, fillOpacity=0.35),
                   tooltip=folium.GeoJsonTooltip(["NAMEK_NUM"], aliases=["Bezirk"])).add_to(m)
    hx = pd.read_csv("helix_stations.csv")
    for _, r in hx.iterrows():
        folium.CircleMarker([r.latitude, r.longitude], radius=3, color="#555", fill=True,
                            tooltip=f"Bestand {r.station_id}, {r.avg_time_in_use_pct} % Auslastung").add_to(m)
    for _, r in plan.iterrows():
        size = 9 if r.site_type == "DC-Hub" else 7 if r.site_type == "Batterie-DC" else 4 + r.ac_points * 0.5
        folium.CircleMarker([r.lat, r.lon], radius=size, color=WAVE_COL[r.wave], fill=True, fill_opacity=0.85,
                            weight=3 if r.site_type != "AC" else 1,
                            tooltip=(f"{r.wave} · {r.site_type} · {r['name']} ({r.partner})<br>"
                                     f"{int(r.dc_points)} DC / {int(r.ac_points)} AC · Score {r.score:.0f} · "
                                     f"{int(r.public_points_500m)} Ladepunkte im Umkreis 500 m<br>AFIR: {r.afir_status} · {r.brandschutz}")).add_to(m)
    c1, c2 = st.columns([3, 1])
    with c1:
        st_folium(m, height=620, use_container_width=True, returned_objects=[])
    with c2:
        st.markdown("**Wellen:** 🔴 2027 · 🟠 2028 · 🔵 2029 · 🩵 2030  \n**Groß, dicker Rand:** DC-Hub / Batterie-DC  \n"
                    "**Grau:** Helix-Bestand  \n**Flächen:** Netz 🟥 44 kW · 🟨 150 kW · 🟩 600 kW")
        st.dataframe(plan.groupby("wave")[["dc_points", "ac_points"]].sum().rename(columns={"dc_points": "DC", "ac_points": "AC"}))
        st.dataframe(plan.groupby("partner")[["dc_points", "ac_points"]].sum().sort_values("ac_points", ascending=False)
                     .rename(columns={"dc_points": "DC", "ac_points": "AC"}))
    st.dataframe(plan[["wave", "site_type", "partner", "name", "district_name", "dc_points", "ac_points", "afir_status",
                       "brandschutz", "score", "public_points_500m"]].round(1), use_container_width=True, hide_index=True)

with tab_bc:
    c1, c2 = st.columns(2)
    c1.markdown(f"""**Welle 1 (2027):** {bc['hubs']} DC-Hubs mit {bc['dc_points']} DC-Punkten, {bc['ac_points']} AC-Punkte, 60 Bestandspunkte aufgewertet.

| | €/kWh |
|---|---|
| Strom Spot DC (8–20 Uhr) | {bc['spot_dc']:.3f} |
| Strom Spot AC (Nacht{', smart' if a['smart_charging'] else ''}) | {bc['spot_ac']:.3f} |
| + Netzentgelt/Abgaben | {a['grid_levies']:.3f} |
| + Leistungspreis je DC-kWh (Hub) | {bc['power_charge']:.3f} |
| DC-Kundenpreis im Schnitt netto (Anker + ad hoc) | {bc['dc_price_avg']:.3f} |
| Marge DC nach Partner und Leistungspreis | **{bc['margin_dc']:.3f}** |
| DC-Stunden mit Verlust (12 Monate) | {bc['dc_loss_hours_share']:.1%} |
| Marge AC nach Partner | **{bc['margin_ac']:.3f}** |

Ertrag im vollen Jahr nach Opex: **{bc['annual_full']/1e3:.0f} T€**. Payback: **{bc['payback_years']:.1f} Jahre** (Grenze 8).""" if bc["payback_years"] else "Kein Payback in 15 Jahren.")
    off = {k: 0.0 for k in model.GATES}
    rows, on = [("Keine Gate erfüllt", model.business_case(plan, a | off)["payback_years"])], {}
    for g, (label, _) in model.GATES.items():
        on[g] = 1.0
        rows.append(("+ " + label, model.business_case(plan, a | off | on)["payback_years"]))
    st.markdown("**Stage-Gates (kumuliert):** Mit realistischen Wiener Netzkosten rechnet sich öffentliches Laden nicht von selbst. "
                "Jede Bedingung senkt den Payback; erst alle zusammen erreichen die 8 Jahre. DC wird nur nach unterschriebenem Ankervertrag gebaut.")
    fb = model.business_case(plan, a | dict(gate_flex=0.0))["payback_years"]
    st.caption(f"Fallback ohne flexiblen Netzzugang (Gate 2): {fb:.1f} J. → Welle wird nicht freigegeben. "
               "Förderung nicht eingerechnet (nur Upside)." if fb else "Fallback ohne Gate 2: > 15 J.")
    st.dataframe(pd.DataFrame([(l, f"{p:.1f} J." if p else "> 15 J.") for l, p in rows], columns=["Gate", "Payback Welle 1"]),
                 hide_index=True, use_container_width=True)
    c2.line_chart(bc["cash"].set_index("year")["cumulative"], y_label="kumuliert € nach Capex", x_label="Jahr")
    st.caption("Alle Annahmen in config/assumptions.csv, markiert mit [Annahme]. Förderungen nicht eingerechnet.")
    st.dataframe(pd.read_csv("config/assumptions.csv"), hide_index=True, use_container_width=True)

with tab_power:
    try:
        lp = live_prices()
        now = pd.Timestamp.now(tz="Europe/Vienna")
        cur = lp[lp.Zeit <= now].iloc[-1]["EUR/kWh"]
        c = st.columns(3)
        c[0].metric("Day-Ahead AT jetzt", f"{cur:.3f} €/kWh")
        p_now = float(model.dc_price(pd.Series([cur]), a).iloc[0])
        ag = model.apply_gates(a)
        c[1].metric("DC ad hoc jetzt / Marge", f"{p_now:.2f} / {p_now - cur - a['grid_levies'] - model.power_charge(ag) - a['partner_share_dc'] + ag.get('thg_credit_eur_kwh', 0):.3f} €/kWh",
                    "dynamisch" if a["dc_dynamic"] else "Festpreis")
        night = lp[(lp.Zeit > now) & ((lp.Zeit.dt.hour >= 18) | (lp.Zeit.dt.hour <= 6))].head(13)
        best = night.nsmallest(6, "EUR/kWh").sort_values("Zeit")
        hrs = ", ".join(best.Zeit.dt.strftime("%H").tolist())
        c[2].metric("Billigste 6 Nachtstunden (Smart Charging)", f"{hrs} Uhr" if len(best) else "–")
        if lp.Zeit.max() < now + pd.Timedelta(hours=12):
            st.caption("Die Preise für morgen veröffentlicht die Börse gegen 13 Uhr. Bis dahin reicht die Nacht nur bis Mitternacht.")
        st.line_chart(lp.set_index("Zeit")["EUR/kWh"])
        st.caption("Quelle: aWATTar API (EPEX Spot Day-Ahead Österreich), live abgerufen, alle 15 Minuten neu.")
    except requests.RequestException as e:
        st.warning(f"Live-Preise nicht erreichbar ({type(e).__name__}). Es gilt das 12-Monats-Profil.")
    prof = model.price_profile()
    st.markdown("**Mittlerer Preis je Stunde, letzte 12 Monate:** Mittags am billigsten (Solar), abends am teuersten.")
    st.bar_chart(prof.rename_axis("Stunde"))

with tab_method:
    st.markdown("""
**Ablauf:** Garagen aus OpenStreetMap → **Ausschluss gebundener Partner** (Spar, Billa, Penny, Hofer, Lidl, IKEA, XXXLutz-Gruppe, OBI,
Hornbach, Bauhaus, Best in Parking, WIPARK, PAYUCA, Sozialbau; research/P3) → öffentliche Garagen und Wohnhausgaragen (Bauträger) →
Score 0–100 je Standort → DC-Hubs nur bei 600 kW und nach Nachfrage (ohne Lücken-Malus, Ankerkunde je Hub), Batterie-DC in 44-kW-Bezirken,
AC nach Score mit Mindestabdeckung je Bezirk und 400 m Abstand → Wellen nach Rang → **Stage-Gates** im Business Case.

**Prüfung:** Der Score erklärt die fiktive Helix-Auslastung nicht (Spearman −0,04, p = 0,83, n = 30; kein anderes Merkmal signifikant, nachweisbar erst ab |rho| ≥ 0,36). Wir kalibrieren nicht auf Rauschen, sondern messen in Welle 1. Robust: Bei Gewichten ±20 % bleiben 96 der Top 100 Garagen gleich. **AFIR:** Wohnhausgaragen zählen nur als öffentlich, wenn die Zufahrt für alle offen ist. **Brandschutz:** DC in Garagen nur mit Sprinkler/BMA (MA 37).

**Jährliche Pflege durch die Netzplanung:** `config/weights.csv` und `config/assumptions.csv` ändern, `python src/fetch_data.py`, dann `python src/model.py`.
Für Graz/Linz: Bezirksgrenzen, Netztabelle und Bevölkerungsdaten tauschen, Code bleibt gleich.

**Quellen:** Stadt Wien Open Data (Bevölkerung, Pkw-Bestand, Bezirksgrenzen, CC BY 4.0) · OpenStreetMap-Mitwirkende (Partnerstandorte, Ladestationen, ODbL) ·
aWATTar API / EPEX Spot (Day-Ahead AT) · Helix Energie AG (fiktiv: Bestand, Netzkapazität) · Recherche in research/.
""")
    st.dataframe(pd.DataFrame({"Kriterium": [labels[k] for k in w.index], "Gewicht": w.round(2).values}), hide_index=True)
