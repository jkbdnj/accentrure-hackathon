"""Helix Charging: Standortbewertung, Verteilung der 500 Punkte und Business Case Welle 1.

Alle Stellschrauben liegen in config/weights.csv und config/assumptions.csv.
Das Netzplanungsteam aendert nur diese Tabellen und fuehrt aus:  python src/model.py
Ergebnis: output/sites_ranked.csv, output/plan_500.csv, Konsolenzusammenfassung.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from shapely.geometry import Point, shape

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/public/raw"

# Ausbauplan je Welle (Scope "Garage + Flotten-Hubs", research/P1-P4)
# DC nur mit Ankerkunde (Taxifunk/Bolt/Carsharing): wenige Hubs, dafuer planbare Auslastung
WAVES = {2027: dict(ac=40, hubs=6, boxes=0), 2028: dict(ac=110, hubs=2, boxes=0),
         2029: dict(ac=120, hubs=1, boxes=2), 2030: dict(ac=122, hubs=1, boxes=2)}

# Stage-Gates: eine Welle startet nur, wenn ihre Bedingungen erfuellt sind. Jedes Gate aendert Annahmen.
GATES = {
    "gate_anchor": ("Ankervertrag Take-or-Pay mit Flottenbetreibern (Taxi-/Mietwagenunternehmen, Carsharing)",
                    dict(dc_kwh_per_point_day=200, hub_peak_kw=200)),
    "gate_flex": ("Flexibler Netzzugang (E-Control-Entwurf 2027 § 10: -75 % Leistungspreis in der flexiblen Zone)",
                  dict(flex_grid_discount=0.75)),
    "gate_partner_capex": ("Betreibermodell: Bauträger/Garage zahlt die AC-Hardware, Helix betreibt",
                           dict(capex_ac_point=0)),
    "gate_kvo": ("KVO-Abnahmevertrag (THG-Quote) über 3 Jahre: 5 ct/kWh", dict(thg_credit_eur_kwh=0.05)),
}


def apply_gates(a: dict) -> dict:
    """Annahmen nach erfuellten Gates (Schalter gate_* in config/assumptions.csv, 1 = erfuellt)."""
    out = dict(a)
    for key, (_, change) in GATES.items():
        if a.get(key, 0):
            out |= {k: max(v, out.get(k, 0)) if k == "thg_credit_eur_kwh" else v for k, v in change.items()}
    return out
DC_PER_HUB, DC_PER_BOX, AC_KW = 4, 2, 11
AC_MAX = {"wohnbau": 6, "garage": 6, "retail_large": 6}
# Partner, die in Wien schon an einen Ladebetreiber gebunden sind (research/P3_partner_handel_frei.md)
BLOCKED = {"spar": "Wien Energie", "eurospar": "Wien Energie", "interspar": "Wien Energie", "billa": "SMATRICS EnBW",
           "penny": "SMATRICS EnBW", "hofer": "EVN", "lidl": "Lidl selbst", "ikea": "SMATRICS EnBW",
           "xxxlutz": "EVN", "möbelix": "EVN", "mömax": "EVN", "obi": "Wien Energie", "hornbach": "Pfalzwerke",
           "best in parking": "eigene Lader/Partner", "bip-garagen": "Best in Parking", "wipark": "Wiener Stadtwerke", "payuca": "PAYUCA/Verbund",
           "sozialbau": "Sozialbau eigenes Angebot gemeinsam mobil", "bauhaus": "SMATRICS [unklar, Leadersnet 2022]"}
MIN_SPACING_M = 400  # neue Standorte nicht naeher als 400 m zueinander

# ---------- Stadtprofil ----------
# Standard ist Wien mit den Projektdateien. Eine andere Stadt laedt ihr Profil mit use_city("staedte/<name>")
# (Werkzeug: python ladeplan.py, Anleitung staedte/README.md).
CFG = dict(
    name="Wien",
    geojson=RAW / "bezirksgrenzen_wien.geojson", id_field="BEZNR", name_field="NAMEK_NUM",
    bezirke=None,  # Standardtabelle je Bezirk; None = die Wiener Quelldateien unten zusammenfuehren
    partners=RAW / "osm_partner_sites.json",
    charging=ROOT / "data/public/osm_charging_stations_vienna_2026-12-10.csv",
    bestand=ROOT / "helix_stations.csv",
    prices=RAW / "awattar_prices_365d.json", tz="Europe/Vienna",
    assumptions=ROOT / "config/assumptions.csv", weights=ROOT / "config/weights.csv",
    bestand_punkte=60, bestand_kwh_heute=17.3,
    freie_ketten=["Hagebau", "MediaMarkt"],
)


def use_city(folder) -> dict:
    """Laedt staedte/<name>/stadt.json: Dateipfade relativ zum Stadtordner, dazu Wellen, gebundene Partner,
    Mindestabstand und Bestand. Fehlende Eintraege behalten den Wiener Wert."""
    global WAVES, BLOCKED, MIN_SPACING_M
    folder = Path(folder).resolve()
    j = json.loads((folder / "stadt.json").read_text(encoding="utf-8"))
    for k in ("geojson", "bezirke", "partners", "charging", "bestand", "prices", "assumptions", "weights"):
        if j.get("dateien", {}).get(k):
            CFG[k] = (folder / j["dateien"][k]).resolve()
    for k in ("name", "id_field", "name_field", "tz", "bestand_punkte", "bestand_kwh_heute", "freie_ketten"):
        if k in j:
            CFG[k] = j[k]
    if "wellen" in j:
        WAVES = {int(y): dict(ac=w["ac"], hubs=w["hubs"], boxes=w.get("boxes", 0)) for y, w in j["wellen"].items()}
    if "gebundene_partner" in j:
        BLOCKED = {k.lower(): v for k, v in j["gebundene_partner"].items()}
    MIN_SPACING_M = j.get("mindestabstand_m", MIN_SPACING_M)
    return CFG


# ---------- Daten laden ----------
def load_assumptions() -> dict:
    a = pd.read_csv(CFG["assumptions"])
    return dict(zip(a["key"], a["value"].astype(float)))


def load_weights() -> pd.Series:
    return pd.read_csv(CFG["weights"]).set_index("criterion")["weight"]


def districts():
    gj = json.loads(Path(CFG["geojson"]).read_text(encoding="utf-8"))
    polys = [(int(f["properties"][CFG["id_field"]]), shape(f["geometry"])) for f in gj["features"]]
    if CFG["bezirke"]:  # Standardtabelle einer Stadt (staedte/_vorlage/bezirke.csv)
        d = pd.read_csv(CFG["bezirke"])
        d["private_pkw_per_km2"] = d["private_pkw"] / d["area_km2"]
        return polys, d
    pop = pd.read_csv(ROOT / "data/public/population_density_2025.csv")
    cars = pd.read_csv(ROOT / "data/public/car_stock_2025.csv")
    grid = pd.read_csv(ROOT / "grid_capacity.csv")
    d = (grid[["district_no", "district_name", "grid_capacity", "max_new_capacity_kw_per_site"]]
         .merge(pop[["district_no", "pop_density_per_km2", "area_km2"]], on="district_no")
         .merge(cars[["district_no", "pkw_owner_female", "pkw_owner_male"]], on="district_no"))
    d["private_pkw_per_km2"] = (d["pkw_owner_female"] + d["pkw_owner_male"]) / d["area_km2"]
    return polys, d


def district_of(lat, lon, polys):
    p = Point(lon, lat)
    for no, poly in polys:
        if poly.contains(p):
            return no
    return None


def blocked_by(name: str) -> str | None:
    n = name.lower()
    return next((v for k, v in BLOCKED.items() if k in n), None)


def partner_sites(polys) -> pd.DataFrame:
    """Kandidaten: oeffentliche Garagen, Wohnhausgaragen (Bautraeger) und freie Fachmaerkte.
    Supermaerkte und gebundene Ketten fallen raus (BLOCKED)."""
    els = json.loads(Path(CFG["partners"]).read_text(encoding="utf-8"))["elements"]
    rows = []
    for e in els:
        t = e.get("tags", {})
        lat = e.get("lat", e.get("center", {}).get("lat"))
        lon = e.get("lon", e.get("center", {}).get("lon"))
        if lat is None:
            continue
        oid = f'{e["type"]}/{e["id"]}'
        if t.get("shop") in ("furniture", "doityourself", "hardware"):
            name = (t.get("brand") or t.get("name") or "")
            chain = next((c for c in CFG["freie_ketten"]
                          if c.lower() in name.lower()), None)
            if chain:
                rows.append(dict(osm_id=oid, kind="retail_large", partner=chain, large=True, name=t.get("name", chain), lat=lat, lon=lon))
        elif t.get("amenity") == "parking":
            op = t.get("operator", "")
            if blocked_by(op) or blocked_by(t.get("name", "")):
                continue
            if t.get("access") in ("private", "no"):
                # Wohnhaus-/Buerogarage: Helix macht sie mit Zufahrt fuer alle und Ad-hoc-Zahlung oeffentlich [Annahme]
                rows.append(dict(osm_id=oid, kind="wohnbau", partner=op or "Wohnhausgarage (Bautraeger) [Annahme]",
                                 large=False, name=t.get("name", op or "Wohnhausgarage"), lat=lat, lon=lon))
            elif t.get("access") != "customers":
                rows.append(dict(osm_id=oid, kind="garage", partner=op or "Garage (Betreiber unbekannt)",
                                 large=True, name=t.get("name", op or "Garage"), lat=lat, lon=lon))
    s = pd.DataFrame(rows).drop_duplicates("osm_id")
    s["district_no"] = [district_of(a, b, polys) for a, b in zip(s.lat, s.lon)]
    return s.dropna(subset=["district_no"]).astype({"district_no": int})


def haversine_m(lat1, lon1, lat2, lon2):
    lat1, lon1, lat2, lon2 = map(np.radians, (lat1, lon1, lat2, lon2))
    a = np.sin((lat2 - lat1) / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2
    return 6371000 * 2 * np.arcsin(np.sqrt(a))


def load_bestand() -> pd.DataFrame:
    """Eigene Bestandsstandorte (lat/lon oder latitude/longitude). Ohne Datei: leere Tabelle."""
    if not CFG["bestand"] or not Path(CFG["bestand"]).exists():
        return pd.DataFrame(columns=["latitude", "longitude"])
    return pd.read_csv(CFG["bestand"]).rename(columns={"lat": "latitude", "lon": "longitude"})


# ---------- Bewertung ----------
def minmax(s):
    return (s - s.min()) / (s.max() - s.min()) if s.max() > s.min() else s * 0


def score_sites(sites: pd.DataFrame, d: pd.DataFrame, weights: pd.Series) -> pd.DataFrame:
    s = sites.merge(d, on="district_no")
    ch = pd.read_csv(CFG["charging"])
    ch = ch[ch["is_public"] == True]  # noqa: E712
    ch_pts = ch["capacity"].fillna(2).clip(upper=20).to_numpy()  # fehlende capacity = 2 Punkte [Annahme]
    hx = load_bestand()
    dist = haversine_m(s.lat.to_numpy()[:, None], s.lon.to_numpy()[:, None], ch.lat.to_numpy()[None], ch.lon.to_numpy()[None])
    s["public_points_500m"] = (ch_pts[None] * (dist < 500)).sum(axis=1)
    if len(hx):
        dh = haversine_m(s.lat.to_numpy()[:, None], s.lon.to_numpy()[:, None], hx.latitude.to_numpy()[None], hx.longitude.to_numpy()[None])
        s["dist_helix_m"] = dh.min(axis=1).round()
    else:  # noch kein eigener Bestand: kein Abzug fuer Doppelversorgung
        s["dist_helix_m"] = 1000.0

    s["f_density"] = minmax(s["pop_density_per_km2"])
    s["f_ev_potential"] = minmax(s["private_pkw_per_km2"])
    s["f_gap"] = minmax(1 / (1 + s["public_points_500m"]))
    s["f_grid"] = s["grid_capacity"].map({"constrained": 0.0, "medium": 0.5, "high": 1.0})
    s["f_distance_helix"] = (s["dist_helix_m"].clip(upper=1000) / 1000)
    s["score"] = 100 * sum(weights[k] * s[f"f_{k}"] for k in weights.index)
    return s.sort_values("score", ascending=False).reset_index(drop=True)


# ---------- Auswahl der 500 Punkte ----------
def plan(s: pd.DataFrame) -> pd.DataFrame:
    chosen = []

    def far_enough(r):
        return all(haversine_m(r.lat, r.lon, c["lat"], c["lon"]) >= MIN_SPACING_M for c in chosen)

    def take(cands, n, build):
        out = []
        for _, r in cands.iterrows():
            if len(out) == n:
                break
            if far_enough(r):
                row = dict(r) | build(r)
                chosen.append(row)
                out.append(row)
        return out

    n_hubs = sum(w["hubs"] for w in WAVES.values())
    n_boxes = sum(w["boxes"] for w in WAVES.values())
    n_ac = sum(w["ac"] for w in WAVES.values())
    # 1) DC-Hubs 4 x 150 kW nur bei 600 kW je Standort, grosse Maerkte und Garagen
    hub_c = s[(s.max_new_capacity_kw_per_site >= 600) & s.large].copy()
    hub_c["hub_rank"] = hub_c.f_density + hub_c.f_ev_potential  # Nachfrage, ohne Luecken-Malus
    hub_c = hub_c.sort_values("hub_rank", ascending=False)
    hub_c = hub_c[hub_c.groupby("district_no").cumcount() < 3]  # hoechstens 3 Kandidaten je Bezirk: Hubs verteilen
    hubs = take(hub_c, n_hubs,
                lambda r: dict(site_type="DC-Hub", dc_points=DC_PER_HUB, ac_points=0, power_kw=600,
                               anchor="Ankervertrag Taxifunk/Bolt/Carsharing [Annahme]"))
    # 2) Batterie-Boxen in den 44-kW-Innenbezirken
    boxes = take(s[(s.max_new_capacity_kw_per_site <= 44) & (s.kind != "wohnbau")], n_boxes,
                 lambda r: dict(site_type="Batterie-DC", dc_points=DC_PER_BOX, ac_points=0, power_kw=44))
    # 3) AC-Cluster, Anzahl Punkte durch Netzgrenze je Standort begrenzt
    ac, left = [], n_ac
    used = set()

    def add_ac(r):
        nonlocal left
        n = int(min(AC_MAX[r.kind], r.max_new_capacity_kw_per_site // AC_KW, left))
        row = dict(r) | dict(site_type="AC", dc_points=0, ac_points=n, power_kw=n * AC_KW)
        chosen.append(row)
        ac.append(row)
        used.add(r.osm_id)
        left -= n

    # 3a) Mindestabdeckung: jeder Bezirk bekommt zuerst min_points_per_district Punkte (DC zaehlt mit)
    min_pts = int(load_assumptions().get("min_points_per_district", 0))
    for dno, grp in s.groupby("district_no", sort=False):
        have = sum(c["dc_points"] + c["ac_points"] for c in chosen if c["district_no"] == dno)
        for _, r in grp.iterrows():
            if have >= min_pts or left <= 0:
                break
            if far_enough(r):
                add_ac(r)
                have += ac[-1]["ac_points"]
    # 3b) Rest nach Score
    for _, r in s.iterrows():
        if left <= 0:
            break
        if r.osm_id in used or not far_enough(r):
            continue
        add_ac(r)
    ac.sort(key=lambda c: -c["score"])

    # Wellen nach Score-Rang innerhalb jedes Typs
    def assign(rows, key, unit):
        i = 0
        for year, w in WAVES.items():
            quota = w[key]
            while quota > 0 and i < len(rows):
                rows[i]["wave"] = year
                quota -= unit(rows[i])
                i += 1
    assign(hubs, "hubs", lambda r: 1)
    assign(boxes, "boxes", lambda r: 1)
    assign(ac, "ac", lambda r: r["ac_points"])
    p = pd.DataFrame(hubs + boxes + ac)
    # AFIR (VO 2023/1804, Q&A Q2.13-2.16): oeffentliche Garagen zaehlen auch mit Schranke und Parkgebuehr,
    # Wohnhausgaragen nur, wenn die Zufahrt fuer alle offen ist (Kennzeichen/App) -> eigenes Gate
    p["afir_status"] = np.where(p.kind == "wohnbau", "bedingt (Garage öffnen)", "sicher")
    # Brandschutz MA 37 Leitfaden Ladeplaetze 2.3: ueber 22 kW in Garagen nur mit Sprinkler/BMA mit Alarm an Feuerwehr
    p["brandschutz"] = np.where(p.dc_points > 0,
                                "Gate 0: Sprinkler/BMA prüfen, sonst offenes Oberdeck", "AC 11 kW: Standard")
    return p.sort_values(["wave", "score"], ascending=[True, False]).reset_index(drop=True)


# ---------- Strompreis ----------
def price_profile() -> pd.DataFrame:
    """Mittlerer Day-Ahead-Preis AT je Stunde (EUR/kWh) aus den letzten 12 Monaten (aWATTar/EPEX)."""
    p = pd.DataFrame(json.loads(Path(CFG["prices"]).read_text()))
    p["t"] = pd.to_datetime(p.start_timestamp, unit="ms", utc=True).dt.tz_convert(CFG["tz"])
    return p.groupby(p.t.dt.hour)["marketprice"].mean().div(1000).rename("eur_per_kwh").to_frame()


def hourly_prices() -> pd.DataFrame:
    """Alle Stundenpreise der letzten 12 Monate (EUR/kWh)."""
    p = pd.DataFrame(json.loads(Path(CFG["prices"]).read_text()))
    p["t"] = pd.to_datetime(p.start_timestamp, unit="ms", utc=True).dt.tz_convert(CFG["tz"])
    p["spot"] = p.marketprice / 1000
    return p[["t", "spot"]]


def dc_price(spot, a: dict):
    """Ad-hoc-Kundenpreis DC netto je Stunde: fest oder Spot + Aufschlag mit Boden und Deckel."""
    if a["dc_dynamic"]:
        return (spot + a["dc_markup"]).clip(lower=a["dc_floor_net"], upper=a["dc_cap_net"])
    return spot * 0 + a["price_dc_net"]


def power_charge(a: dict) -> float:
    """Leistungspreis je geladener kWh an einem Hub: EUR/kW/Jahr x abgerechnete Spitze / Jahres-kWh.
    Lastmanagement begrenzt die Spitze, flexibler Netzzugang (Wiener Netze ab 2027) senkt den Preis."""
    kwh_year = DC_PER_HUB * a["dc_kwh_per_point_day"] * 365
    return a["power_price_kw_year"] * a["hub_peak_kw"] * (1 - a["flex_grid_discount"]) / kwh_year


def dc_margin_hours(a: dict, hp: pd.DataFrame | None = None) -> pd.Series:
    """DC-Marge je kWh und Stunde (8-20 Uhr) ueber 12 Monate mit echten Stundenpreisen.
    Mischung aus Ankerkunden (Flottenvertrag: Spot + anchor_markup) und Ad-hoc-Kunden."""
    hp = hourly_prices() if hp is None else hp
    h = hp[hp.t.dt.hour.between(8, 19)]
    spot = h["spot"] * a["spot_markup"]
    price = a["anchor_share"] * (spot + a["anchor_markup"]) + (1 - a["anchor_share"]) * dc_price(spot, a)
    return price - spot - a["grid_levies"] - power_charge(a) - a["partner_share_dc"] + a.get("thg_credit_eur_kwh", 0)


def energy_cost(a: dict, prof: pd.DataFrame | None = None) -> dict:
    """Beschaffungspreis je kWh nach Ladeprofil: DC tagsueber 8-20 Uhr, AC abends/nachts 18-7 Uhr
    (mit Smart Charging: nur die 6 billigsten Nachtstunden)."""
    prof = price_profile() if prof is None else prof
    spot = prof["eur_per_kwh"] * a["spot_markup"]
    dc = spot.loc[8:19].mean()
    night = pd.concat([spot.loc[18:23], spot.loc[0:6]])
    ac = night.nsmallest(6).mean() if a["smart_charging"] else night.mean()
    return dict(spot_dc=dc, spot_ac=ac, cost_dc=dc + a["grid_levies"], cost_ac=ac + a["grid_levies"])


# ---------- Business Case Welle 1 ----------
def business_case(p: pd.DataFrame, a: dict, years: int = 15) -> dict:
    a = apply_gates(a)
    # Standortabhaengige Auslastung [Annahme, Schalter loc_effect]: kWh je Punkt = Basis x Ortstyp x Lagefaktor.
    # Lagefaktor = 1 + loc_effect x (2 x Perzentil des Scores - 1) innerhalb AC bzw. DC: im Mittel aller 500 Punkte 1,0,
    # gute Lagen mehr, schwache weniger. Gesamtmenge bleibt gleich, nur die Verteilung folgt dem Score.
    loc = a.get("loc_effect", 0)
    p = p.copy()
    p["lage"] = 1.0
    for dc in (True, False):
        mask = (p.dc_points > 0) if dc else (p.ac_points > 0)
        p.loc[mask, "lage"] = 1 + loc * (2 * p.loc[mask, "score"].rank(pct=True) - 1)
    p["typ"] = p.kind.map({"garage": a.get("ac_factor_garage", 1.0), "wohnbau": a.get("ac_factor_wohnbau", 1.0)}).fillna(1.0)
    w1 = p[p.wave == min(WAVES)]  # erste Welle
    if w1.ac_points.sum():
        a = a | dict(ac_kwh_per_point_day=a["ac_kwh_per_point_day"]
                     * float((w1.ac_points * w1.lage * w1.typ).sum() / w1.ac_points.sum()))
    if w1.dc_points.sum():
        # Ankermenge ist vertraglich fix, nur der Ad-hoc-Anteil folgt der Lage
        f = float((w1.dc_points * w1.lage).sum() / w1.dc_points.sum())
        kwh, sh = a["dc_kwh_per_point_day"], a["anchor_share"]
        new = kwh * (sh + (1 - sh) * f)
        a = a | dict(dc_kwh_per_point_day=new, anchor_share=kwh * sh / new)
    n_hubs = int((w1.site_type == "DC-Hub").sum())
    n_dc = int(w1.dc_points.sum())
    n_ac = int(w1.ac_points.sum())
    capex = (n_dc * a["capex_dc_point"] + n_hubs * a["capex_grid_hub"]
             + int((w1.site_type == "Batterie-DC").sum()) * a["capex_battery_box"]
             + n_ac * a["capex_ac_point"] + a["capex_wave1_other"])
    subsidy = (a.get("subsidy_dc_share", 0) * (n_dc * a["capex_dc_point"] + n_hubs * a["capex_grid_hub"])
               + n_dc * a.get("subsidy_dc_point_eur", 0) + n_ac * a.get("subsidy_ac_point_eur", 0))
    capex_gross, capex = capex, capex - subsidy
    e = energy_cost(a)
    mh = dc_margin_hours(a)
    m_dc = mh.mean()
    e["dc_price_avg"] = mh.mean() + e["cost_dc"] + power_charge(a) + a["partner_share_dc"] - a.get("thg_credit_eur_kwh", 0)
    e["power_charge"] = power_charge(a)
    e["dc_loss_hours_share"] = float((mh < 0).mean())
    m_ac = a["price_ac_net"] - e["cost_ac"] - a["partner_share"] + a.get("thg_credit_eur_kwh", 0)
    m_ex = a["price_ac_net"] - e["cost_ac"]  # Bestand: kein Partneranteil
    full = (n_dc * a["dc_kwh_per_point_day"] * m_dc + n_ac * a["ac_kwh_per_point_day"] * m_ac
            + CFG["bestand_punkte"] * (a["existing_kwh_per_point_day"] - CFG["bestand_kwh_heute"]) * m_ex) * 365  # nur Mehrertrag Bestand
    cash, cum, payback = [], 0.0, None
    for y in range(1, years + 1):
        ramp = a["ramp_y1"] if y == 1 else a["ramp_y2"] if y == 2 else (1 + a["growth_from_y4"]) ** max(0, y - 3)
        cf = full * ramp + a["subscription_income"] - a["opex_wave1"]
        prev, cum = cum, cum + cf
        cash.append(dict(year=y, cashflow=round(cf), cumulative=round(cum - capex)))
        if payback is None and cum >= capex:
            payback = y - 1 + (capex - prev) / cf
    return dict(capex=capex, capex_gross=capex_gross, subsidy=subsidy, dc_points=n_dc, ac_points=n_ac, hubs=n_hubs, margin_dc=m_dc, margin_ac=m_ac,
                annual_full=full + a["subscription_income"] - a["opex_wave1"], payback_years=payback,
                cash=pd.DataFrame(cash), **e)


def markup_for_payback(p: pd.DataFrame, a: dict, target: float = 8.0) -> float | None:
    """Kleinster dynamischer DC-Aufschlag (Cent-Schritte), mit dem Welle 1 das Payback-Ziel erreicht."""
    for m in np.arange(0.20, 0.61, 0.01):
        pb = business_case(p, a | dict(dc_dynamic=1, dc_markup=float(m)))["payback_years"]
        if pb is not None and pb <= target:
            return round(float(m), 2)
    return None


def run(weights=None, a=None):
    polys, d = districts()
    sites = score_sites(partner_sites(polys), d, load_weights() if weights is None else weights)
    p = plan(sites)
    bc = business_case(p, load_assumptions() if a is None else a)
    return sites, p, bc


if __name__ == "__main__":
    sites, p, bc = run()
    (ROOT / "output").mkdir(exist_ok=True)
    sites.to_csv(ROOT / "output/sites_ranked.csv", index=False)
    cols = ["wave", "site_type", "partner", "name", "district_no", "district_name", "dc_points", "ac_points",
            "power_kw", "afir_status", "brandschutz", "score", "public_points_500m", "lat", "lon"]
    p[cols].to_csv(ROOT / "output/plan_500.csv", index=False)
    print(f"Kandidaten: {len(sites)} ({sites.kind.value_counts().to_dict()})")
    nb = CFG["bestand_punkte"]
    print(f"Neue Punkte: DC {p.dc_points.sum()}, AC {p.ac_points.sum()}, + {nb} Bestand = {p.dc_points.sum() + p.ac_points.sum() + nb}")
    print(p.groupby("wave")[["dc_points", "ac_points"]].sum())
    pts = p.dc_points + p.ac_points
    print(f"AFIR: sicher {pts[p.afir_status == 'sicher'].sum()} neue + {nb} Bestand, bedingt {pts[p.afir_status != 'sicher'].sum()}")
    print(p.groupby("partner")[["dc_points", "ac_points"]].sum().sort_values("ac_points", ascending=False).head(8))
    print(f"\nStrom: Spot DC {bc['spot_dc']:.3f}, Spot AC {bc['spot_ac']:.3f} EUR/kWh; Kosten inkl. Netz DC {bc['cost_dc']:.3f}, AC {bc['cost_ac']:.3f}")
    print(f"Marge DC {bc['margin_dc']:.3f}, AC {bc['margin_ac']:.3f} EUR/kWh; DC-Preis im Schnitt {bc['dc_price_avg']:.3f} netto; "
          f"DC-Stunden mit Verlust {bc['dc_loss_hours_share']:.1%}")
    a0 = load_assumptions()

    def pb(b):
        return f"{b['payback_years']:.1f} J." if b["payback_years"] else "> 15 J."
    print("\nStage-Gates (kumuliert), Payback Welle 1:")
    off = {k: 0 for k in GATES}
    print(f"  keine Gates erfuellt: {pb(business_case(p, a0 | off))}")
    on = {}
    for k, (label, _) in GATES.items():
        on[k] = 1
        print(f"  + {label}: {pb(business_case(p, a0 | off | on))}")
    print(f"Noetiger Aufschlag fuer 8 Jahre: {markup_for_payback(p, a0)} EUR/kWh netto")
    print(f"Welle 1: Capex {bc['capex']/1e6:.2f} Mio, {bc['hubs']} Hubs, {bc['dc_points']} DC, {bc['ac_points']} AC; "
          f"Ertrag voll {bc['annual_full']/1e3:.0f} T/a; Payback {bc['payback_years']:.1f} J." if bc['payback_years'] else "kein Payback in 15 J.")
