"""Helix Charging Planner - Demo.  Start:  streamlit run app.py"""
import time

import pandas as pd
import requests
import streamlit as st
from streamlit_folium import st_folium

import sys
sys.path.insert(0, "src")
import mapviz  # noqa: E402
import model  # noqa: E402

st.set_page_config(page_title="Helix Charging Planner", layout="wide")


@st.cache_data
def base_data():
    polys, d = model.districts()
    return model.partner_sites(polys), d


@st.cache_data
def heat_geojson():
    return mapviz.load_heat()


@st.cache_data
def pois_df():
    return mapviz.load_pois()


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


# Strategien: je Strategie werden nur relevante Plan-Standorte, POI-Layer und Kandidaten gezeigt
STRATEGIES = {
    "Gesamtplan (500 Punkte)": dict(poi=set(mapviz.POI_STYLE), plan=lambda p: p, cand=lambda s: None),
    "Garagen & Wohnbau (AC nachts)": dict(poi={"garage"}, plan=lambda p: p[p.site_type == "AC"],
                                           cand=lambda s: s[s.kind.isin(["garage", "wohnbau"])]),
    "DC-Hubs & Flotten (P+R/Bahn)": dict(poi={"pr", "train", "subway"}, plan=lambda p: p[p.site_type.isin(["DC-Hub", "Batterie-DC"])],
                                         cand=lambda s: s[s.large & (s.max_new_capacity_kw_per_site >= 600)]),
    "Supermarkt & Retail": dict(poi={"supermarket"}, plan=lambda p: p[p.kind == "retail_large"],
                                cand=lambda s: s[s.kind == "retail_large"]),
}


def wave_summary(plan: pd.DataFrame, a: dict) -> pd.DataFrame:
    """Kompakte Uebersicht je Welle: Standorte, Punkte, Capex."""
    ag = model.apply_gates(a)
    cols = ["Welle", "Standorte", "AC", "DC", "Hubs", "Boxen", "Capex_Mio"]
    rows = []
    for wave, g in plan.groupby("wave"):
        hubs = int((g.site_type == "DC-Hub").sum())
        boxes = int((g.site_type == "Batterie-DC").sum())
        ac, dc = int(g.ac_points.sum()), int(g.dc_points.sum())
        capex = (ac * ag["capex_ac_point"] + dc * ag["capex_dc_point"] + hubs * ag["capex_grid_hub"]
                 + boxes * ag["capex_battery_box"] + (ag["capex_wave1_other"] if wave == min(plan.wave) else 0))
        rows.append(dict(Welle=str(int(wave)), Standorte=len(g), AC=ac, DC=dc, Hubs=hubs, Boxen=boxes,
                         Capex_Mio=round(capex / 1e6, 2)))
    df = pd.DataFrame(rows, columns=cols)
    if not len(df):
        return pd.DataFrame([dict(Welle="–", Standorte=0, AC=0, DC=0, Hubs=0, Boxen=0, Capex_Mio=0.0)])
    total = dict(Welle="Gesamt", Standorte=int(df.Standorte.sum()), AC=int(df.AC.sum()), DC=int(df.DC.sum()),
                 Hubs=int(df.Hubs.sum()), Boxen=int(df.Boxen.sum()), Capex_Mio=round(df.Capex_Mio.sum(), 2))
    return pd.concat([df, pd.DataFrame([total])], ignore_index=True)


sites_raw, districts = base_data()
A = model.load_assumptions()
W = model.load_weights()

# ---------- Seitenleiste: kompakt in Expander ----------
with st.sidebar.expander("Kartenlayer", expanded=True):
    show_heat = st.checkbox("Heatmap 250 m (Score je Zelle)", value=True)
    poi_labels = {cat: f"{lbl} ({(pois_df().category == cat).sum()})" for cat, (_, lbl, _) in mapviz.POI_STYLE.items()}
    poi_sel = st.multiselect("POI-Layer (Strategie-Standorte)", options=list(poi_labels),
                             format_func=lambda c: poi_labels[c], default=list(poi_labels))
    show_comp = st.checkbox("Wettbewerber-Ladepunkte (OSM)", value=False)

with st.sidebar.expander("Gewichte der Kriterien"):
    labels = {"density": "Laternenparker (Einwohnerdichte)", "ev_potential": "E-Auto-Potenzial (Pkw/km²)",
              "gap": "Versorgungslücke (500 m)", "grid": "Netzkapazität", "distance_helix": "Abstand zum Helix-Bestand"}
    w = pd.Series({k: st.slider(labels[k], 0.0, 1.0, float(W[k]), 0.05) for k in W.index})
    w = w / w.sum() if w.sum() > 0 else W

with st.sidebar.expander("Stage-Gates Welle 1"):
    st.caption("Eine Welle startet nur, wenn ihre Gates erfüllt sind. Gate 0 Brandschutz (Sprinkler/BMA für DC in Garagen, MA 37) ist Voraussetzung.")
    a = dict(A)
    for g, (label, _) in model.GATES.items():
        a[g] = float(st.toggle(label, value=bool(A[g]), key=g))

with st.sidebar.expander("Business Case (Annahmen)"):
    if not a["gate_anchor"]:
        a["dc_kwh_per_point_day"] = st.slider("kWh je DC-Punkt und Tag (ohne Anker)", 80, 250, int(A["dc_kwh_per_point_day"]), 10)
        a["hub_peak_kw"] = st.slider("Abgerechnete Spitze je Hub kW", 150, 600, int(A["hub_peak_kw"]), 50)
    a["ac_kwh_per_point_day"] = st.slider("kWh je AC-Punkt und Tag", 5, 30, int(A["ac_kwh_per_point_day"]), 1)
    a["loc_effect"] = st.slider("Lage wirkt auf Auslastung (± je nach Score)", 0.0, 0.5, float(A.get("loc_effect", 0)), 0.05,
                                help="Bester Standort +x, schwächster −x, Mittel aller Punkte gleich. [Annahme], der Backtest bestätigt das nicht; der Pilot misst es.")
    a["dc_dynamic"] = float(st.toggle("DC-Preis dynamisch (Börse + Aufschlag)", value=bool(A["dc_dynamic"])))
    if a["dc_dynamic"]:
        a["dc_markup"] = st.slider("Ad-hoc-DC-Aufschlag netto €/kWh", 0.20, 0.50, float(A["dc_markup"]), 0.01)
    else:
        a["price_dc_net"] = st.slider("DC-Festpreis netto €/kWh", 0.30, 0.60, float(A["price_dc_net"]), 0.01)
    a["spot_markup"] = st.slider("Strompreis-Szenario (× letzte 12 Monate)", 0.5, 2.0, 1.0, 0.1)
    a["grid_levies"] = st.slider("Netzentgelt + Abgaben €/kWh", 0.0, 0.15, float(A["grid_levies"]), 0.01)
    a["power_price_kw_year"] = st.slider("Leistungspreis €/kW/Jahr", 0, 150, int(A["power_price_kw_year"]), 5)
    a["anchor_share"] = st.slider("Anteil Ankerkunden an DC-kWh", 0.0, 1.0, float(A["anchor_share"]), 0.1)
    if not a["gate_kvo"]:
        a["thg_credit_eur_kwh"] = st.slider("KVO-Erlös €/kWh (ohne Vertrag)", 0.0, 0.10, 0.0, 0.01)
    FOE = {"Keine (Basis, eRide-Topf ausgeschöpft)": {}, "Alte Pauschale: 13.000 € DC, 900 € AC": dict(subsidy_dc_point_eur=13000, subsidy_ac_point_eur=900),
           "eCharge 30 % auf DC": dict(subsidy_dc_share=0.3), "eCharge 60 % auf DC (Bestfall)": dict(subsidy_dc_share=0.6)}
    a |= FOE[st.selectbox("Förderung (nur Upside)", list(FOE))]
    a["smart_charging"] = float(st.toggle("AC Smart Charging (billigste Nachtstunden)", value=True))

sites = model.score_sites(sites_raw, districts, w)
plan = model.plan(sites)
bc = model.business_case(plan, a)

# ---------- Kopf: kompakt ----------
st.title("Helix Charging – die ersten 500 Ladepunkte in Wien")
st.caption("Helix lädt dort, wo Wien parkt: nachts AC in Garagen/Wohnanlagen, tagsüber DC-Hubs mit Flotten-Ankern. "
           "Gebundene Handelsketten sind ausgeschlossen (research/P3).")
k = st.columns(5)
k[0].metric("Ladepunkte gesamt", f"{int(plan.dc_points.sum() + plan.ac_points.sum() + 60)}",
            f"60 Bestand + {int(plan.ac_points.sum())} AC + {int(plan.dc_points.sum())} DC")
k[1].metric("Standorte neu", len(plan), f"{int((plan.site_type == 'DC-Hub').sum())} DC-Hubs · {int((plan.site_type == 'Batterie-DC').sum())} Batterie-Boxen")
_pts = plan.dc_points + plan.ac_points
k[4].metric("AFIR-öffentlich", f"{int(_pts[plan.afir_status == 'sicher'].sum() + 60)} sicher",
            f"{int(_pts[plan.afir_status != 'sicher'].sum())} bedingt (Garage öffnen)", delta_color="off")
k[2].metric("Capex Welle 1", f"{bc['capex']/1e6:.2f} Mio €", f"−{bc['subsidy']/1e3:.0f} T€ Förderung" if bc["subsidy"] else None)
k[3].metric("Payback Welle 1", f"{bc['payback_years']:.1f} J." if bc["payback_years"] else "> 15 J.",
            ("unter 8 J." if bc["payback_years"] <= 7.95 else "an der Grenze 8 J." if bc["payback_years"] < 8.05 else "über 8 J.")
            if bc["payback_years"] else "über 8 J.", delta_color="normal" if bc["payback_years"] and bc["payback_years"] < 8.05 else "inverse")

tab_over, tab_map, tab_bc, tab_power, tab_method = st.tabs(
    ["Übersicht Wien", "Karte & Plan", "Business Case", "Strompreis live", "Methode"])

# ---------- Uebersicht: alle POI-Kategorien auf einen Blick ----------
with tab_over:
    pois = pois_df()
    c = st.columns(5)
    for i, (cat, (_, label, _)) in enumerate(mapviz.POI_STYLE.items()):
        c[i].metric(label, f"{int((pois.category == cat).sum()):,}".replace(",", "."))
    m = mapviz.build_map(plan.head(0), districts, heat=heat_geojson(), pois=pois,
                         show_heat=show_heat, show_poi=set(mapviz.POI_STYLE), show_comp=show_comp, show_plan=False)
    st_folium(m, height=640, use_container_width=True, returned_objects=[])
    st.caption("Alle POI-Layer + Wettbewerber-Ladepunkte + Heatmap 250 m an · Layer oben rechts schaltbar · "
               "schwarz = Helix-Bestand · Bezirksfläche = Netzkapazität")
    with st.expander("POI-Liste (alle Kategorien)"):
        st.dataframe(pois[["category", "name", "brand", "operator", "district_no", "lat", "lon"]]
                     .rename(columns={"category": "Kategorie", "district_no": "Bezirk"}).sort_values(["Kategorie", "Bezirk"]),
                     hide_index=True, use_container_width=True)

with tab_map:
    s1, s2 = st.columns(2)
    with s1:
        strat = st.selectbox("Strategie", list(STRATEGIES), index=0,
                             help="Filtert Plan-Standorte, POI-Layer und Kandidaten auf die gewählte Strategie.")
    with s2:
        sel = st.segmented_control("Welle", options=["Alle", 2027, 2028, 2029, 2030], default="Alle")
    visible = set(model.WAVES) if sel == "Alle" else {int(sel)}
    plan_f = STRATEGIES[strat]["plan"](plan)
    if sel != "Alle":
        plan_f = plan_f[plan_f.wave == int(sel)]
    poi_active = STRATEGIES[strat]["poi"] if strat != "Gesamtplan (500 Punkte)" else set(poi_sel)
    cand_f = STRATEGIES[strat]["cand"](sites)
    m = mapviz.build_map(plan_f, districts, heat=heat_geojson(), pois=pois_df(),
                         show_heat=show_heat, show_poi=poi_active, show_comp=show_comp,
                         visible_waves=visible, candidates=cand_f)
    c1, c2 = st.columns([3, 1])
    with c1:
        st_folium(m, height=600, use_container_width=True, returned_objects=[])
        st.caption("Layer oben rechts schaltbar · Klick auf Heatmap-Zelle zeigt Score, Wettbewerb und POI im Umkreis · "
                   "Wellen: 🔴 2027 🟠 2028 🔵 2029 🩵 2030, groß = DC-Hub · schwarz = Helix-Bestand · hell = Kandidaten der Strategie · "
                   "Bezirksfläche = Netz (🟥 44 kW 🟨 150 kW 🟩 600 kW)")
    with c2:
        st.markdown(f"**{strat}**")
        st.dataframe(wave_summary(plan_f if sel == "Alle" else plan_f, a), hide_index=True, use_container_width=True)
        piv = (plan_f.assign(pts=plan_f.ac_points + plan_f.dc_points)
               .pivot_table(index="district_name", columns="wave", values="pts", aggfunc="sum", fill_value=0)
               .rename(columns={w_: str(w_) for w_ in model.WAVES}))
        if len(piv):
            st.markdown("**Punkte je Bezirk und Welle**")
            st.bar_chart(piv)
        with st.expander(f"Standortliste – {'alle Wellen' if sel == 'Alle' else f'Welle {sel}'} (Top 20 nach Score)"):
            st.dataframe(plan_f.sort_values("score", ascending=False).head(20)
                         [["wave", "site_type", "name", "partner", "district_name", "dc_points", "ac_points", "score", "public_points_500m"]]
                         .round(1).rename(columns={"dc_points": "DC", "ac_points": "AC", "public_points_500m": "Wettb. 500 m"}),
                         hide_index=True, use_container_width=True)
        with st.expander("Partner-Verteilung"):
            st.dataframe(plan_f.groupby("partner")[["dc_points", "ac_points"]].sum().sort_values("ac_points", ascending=False)
                         .rename(columns={"dc_points": "DC", "ac_points": "AC"}), hide_index=True, use_container_width=True)

with tab_bc:
    c1, c2 = st.columns(2)
    with c1:
        if bc["payback_years"]:
            st.markdown(f"""**Welle 1 (2027):** {bc['hubs']} DC-Hubs ({bc['dc_points']} DC), {bc['ac_points']} AC, 60 Bestandspunkte aufgewertet.

| | €/kWh |
|---|---|
| Strom Spot DC (8–20 Uhr) / AC (Nacht{', smart' if a['smart_charging'] else ''}) | {bc['spot_dc']:.3f} / {bc['spot_ac']:.3f} |
| + Netzentgelt/Abgaben | {a['grid_levies']:.3f} |
| + Leistungspreis je DC-kWh | {bc['power_charge']:.3f} |
| DC-Kundenpreis Ø netto (Anker + ad hoc) | {bc['dc_price_avg']:.3f} |
| **Marge DC** / **Marge AC** | **{bc['margin_dc']:.3f}** / **{bc['margin_ac']:.3f}** |
| DC-Stunden mit Verlust (12 Mon.) | {bc['dc_loss_hours_share']:.1%} |

Ertrag voll nach Opex: **{bc['annual_full']/1e3:.0f} T€/a** · Payback: **{bc['payback_years']:.1f} J.** (Grenze 8 J.)""")
        else:
            st.markdown("**Kein Payback in 15 Jahren** – Gates in der Seitenleiste aktivieren.")
        off = {k: 0.0 for k in model.GATES}
        rows, on = [("Keine Gate erfüllt", model.business_case(plan, a | off)["payback_years"])], {}
        for g, (label, _) in model.GATES.items():
            on[g] = 1.0
            rows.append(("+ " + label, model.business_case(plan, a | off | on)["payback_years"]))
        st.markdown("**Stage-Gates (kumuliert):** erst alle zusammen erreichen die 8 Jahre. DC wird nur nach unterschriebenem Ankervertrag gebaut.")
        fb = model.business_case(plan, a | dict(gate_flex=0.0))["payback_years"]
        st.caption(f"Fallback ohne flexiblen Netzzugang (Gate 2): {fb:.1f} J. → Welle wird nicht freigegeben. "
                   "Förderung nicht eingerechnet (nur Upside)." if fb else "Fallback ohne Gate 2: > 15 J.")
        st.dataframe(pd.DataFrame([(l, f"{p:.1f} J." if p else "> 15 J.") for l, p in rows], columns=["Gate", "Payback Welle 1"]),
                     hide_index=True, use_container_width=True)
    with c2:
        st.line_chart(bc["cash"].set_index("year")["cumulative"], y_label="kumuliert € nach Capex", x_label="Jahr")
        st.caption("Annahmen in config/assumptions.csv ([Annahme]).")
    with st.expander("Alle Annahmen (config/assumptions.csv)"):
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
        c[2].metric("Billigste 6 Nachtstunden", ", ".join(best.Zeit.dt.strftime("%H").tolist()) + " Uhr" if len(best) else "–")
        if lp.Zeit.max() < now + pd.Timedelta(hours=12):
            st.caption("Preise für morgen kommen gegen 13 Uhr (EPEX).")
        st.line_chart(lp.set_index("Zeit")["EUR/kWh"])
        st.caption("Quelle: aWATTar API (EPEX Spot Day-Ahead AT), live, refresh alle 15 Min.")
    except requests.RequestException as e:
        st.warning(f"Live-Preise nicht erreichbar ({type(e).__name__}). Es gilt das 12-Monats-Profil.")
    st.markdown("**Mittlerer Preis je Stunde, letzte 12 Monate** (Mittag Solar-billig, Abend teuer):")
    st.bar_chart(model.price_profile().rename_axis("Stunde"))

with tab_method:
    st.markdown("""
**Ablauf:** Garagen aus OSM → **Ausschluss gebundener Partner** (Spar, Billa, Penny, Hofer, Lidl, IKEA, XXXLutz, OBI, Hornbach, Bauhaus, Best in Parking, WIPARK, PAYUCA, Sozialbau; research/P3) →
öffentliche Garagen + Wohnhausgaragen → Score 0–100 je Standort → DC-Hubs nur bei 600 kW mit Ankerkunde, Batterie-DC in 44-kW-Bezirken,
AC nach Score, Mindestabdeckung je Bezirk, 400 m Abstand → Wellen nach Rang → **Stage-Gates** im Business Case.
**Karte:** Heatmap 250 m (gleiche Gewichte) + POI-Layer + Wettbewerber + Wellen; Export: `python src/mapviz.py`.

**Prüfung:** Der Score erklärt die fiktive Helix-Auslastung nicht (Spearman −0,04, p = 0,83, n = 30; kein anderes Merkmal signifikant, nachweisbar erst ab |rho| ≥ 0,36). Wir kalibrieren nicht auf Rauschen, sondern messen in Welle 1. Robust: Bei Gewichten ±20 % bleiben 96 der Top 100 Garagen gleich. **AFIR:** Wohnhausgaragen zählen nur als öffentlich, wenn die Zufahrt für alle offen ist. **Brandschutz:** DC in Garagen nur mit Sprinkler/BMA (MA 37).

**Pflege:** `config/weights.csv` / `config/assumptions.csv` ändern → `python src/fetch_data.py && python src/model.py && python src/heatmap.py`.
**Andere Städte:** `python ladeplan.py neu|holen|pruefen|rechnen <stadt>`, Anleitung in `staedte/README.md`.

**Quellen:** Stadt Wien OGD (CC BY 4.0) · OpenStreetMap (ODbL) · aWATTar/EPEX · Helix (fiktiv) · research/.
""")
    with st.expander("Aktuelle Gewichte"):
        st.dataframe(pd.DataFrame({"Kriterium": [labels[k] for k in w.index], "Gewicht": w.round(2).values}), hide_index=True)
