# Helix Energie AG: 500 public charging points in Vienna by 2030

> **Status (10.12.2026, 14:05): aligned with the team's model.** "Helix charges where Vienna parks": AC overnight in public and residential garages, DC hubs by day with fleet anchor customers. 500 points at 83 sites in 4 waves; wave 1 (EUR 3.20m) pays back in **7.8 years** once its four stage gates are met. Numbers come from `src/model.py` and `config/assumptions.csv`; the client page is `web/index.html`. Sections 1, 2, 8 and 9 are the market research (competitors, demand, funding, blocking fees).

## Strategy, evaluation framework, site plan, business case and payback model

Prepared for the Accenture Charging Network Hackathon, 10.12.2026. Client: Helix Energie AG (fictional Vienna utility).
Client facts (Hackathon_Kickoff.pdf): 400,000 households supplied, EUR 25m investment budget 2027-2030, 60 slow charging points today in use 8% of the time, board accepts max 8-year payback. Jury scoring: Strategy & framework 15, Data & Framework Quality 25, Solution & demo 25, Value beyond today 15, Rollout & business case 10, Pitch 10 (of 100).

All inputs are either client-provided (grid_capacity.csv, helix_stations.csv, fact sheet) or public sources cited inline. Modeled estimates are labeled as assumptions.

---

## 1. Competitor check in Vienna (public sources)

| Player | Footprint in Vienna (status ~Nov-Dec 2026) | Source |
|---|---|---|
| Wien Energie (incumbent) | 745 sites in Vienna; 961 sites / 2,695 points nationwide; >2,500 publicly accessible points in greater Vienna; +900 points added in 2025, >=1,000 planned 2026; new HPC parks up to 400 kW at Erdberg (3.), Simmering (11.), Liesing/Brunner Str. (23.); 7 OBI-Baumakt parks with 102 points (incl. Penzing, Favoriten, Dec 2026); Westfield Donau Zentrum + SCS 150 points, doubling to 300 by 2030 | [Wien Energie press release 2025](https://www.wienenergie.at/pressrelease/e-mobilitaet-auf-der-ueberholspur-wien-energie-nahm-2025-vier-neue-schnellladeparks-und-ueber-900-ladepunkte-in-betrieb/), [OTS 09.12.2026](https://www.ots.at/presseaussendung/OTS_20261209_OTS0046/einkaufswagen-voll-akku-voll-wien-energie-errichtet-7-schnellladeparks-fuer-baumaerkte) |
| City of Vienna (public ground) | ~1,200 public AC 22 kW street points by early 2026, +1,000 more being built (procured via Wien Energie); 5 DC fast-charging parks with 42 DC points on public ground | [wien.gv.at](https://www.wien.gv.at/verkehr/ausbau-e-ladestationen), [presse.wien.gv.at 19.02.2026](https://presse.wien.gv.at/presse/2026/02/19/energieschub-fuer-wien-ausbauprogramm-fuer-1-000-weitere-oeffentliche-e-ladestellen) |
| Total market | ~4,030 publicly accessible points in Vienna (Jan 2026), two-thirds Wien Energie; ~1,490 stations listed; Austria-wide ~14,760 points from 342 operators registered with E-Control | [presse.wien.gv.at](https://presse.wien.gv.at/presse/2026/02/19/energieschub-fuer-wien-ausbauprogramm-fuer-1-000-weitere-oeffentliche-e-ladestellen), [etankstellen.at Wien](https://etankstellen.at/wien/), [E-Control data via fuhrparknews](https://www.fuhrparknews.at/club/ladekostenrechner/), [operator list](https://etankstellen.at/betreiber/) |
| Other CPOs in Vienna | SMATRICS ~49-58, Best in Parking garages 49, EVN 28, MOON 25, da emobil 20, OMV 19, ChargePoint 17, Shell, APCOA 14, OAMTC 12, Lidl 10; Tesla Supercharger 2 sites (Triester Str. 1100, 8x250 kW; Hackinger Str. 1140); IONITY/Fastned mainly on highway axes | [etankstellen.at Betreiber](https://etankstellen.at/betreiber/) |
| Prices | Ad-hoc Austria average AC EUR 0.57/kWh, DC EUR 0.67/kWh (E-Control, 05.10.2026); Wien Energie Tanke kWh GO AC EUR 0.43/kWh, direct payment EUR 0.56/kWh; IONITY EUR 0.69 (0.49 with passport); SMATRICS EUR 0.65 (0.55+fee) | [fuhrparknews Ladekostenrechner](https://www.fuhrparknews.at/club/ladekostenrechner/), [Wien Energie price sheet 10/2026](https://dokumente.wienenergie.at/wp-content/uploads/Preisblatt_Tank_kWh_GO_SMART_PRO-1.10.2026.pdf), [Wien Energie tariffs](https://www.wienenergie.at/privat/produkte/e-mobilitaet/tanke-tarife/) |

**Implication:** street space and the large retail chains are taken (Wien Energie with the City; SMATRICS and EVN at Billa, IKEA, Hofer), and inner districts are grid-constrained (44 kW/site in 1, 5, 6, 7, 8). The free space is garages nobody has bound yet: residential garages of non-profit developers (overnight AC) and independent public garages, plus DC hubs with fleet anchor customers where the grid offers 600 kW. EV stock in Vienna: 46,271 E-cars on 31.01.2026 ([presse.wien.gv.at](https://presse.wien.gv.at/presse/2026/02/19/energieschub-fuer-wien-ausbauprogramm-fuer-1-000-weitere-oeffentliche-e-ladestellen)).

---

## 2. Demand signals by district (public sources)

- **EV adoption (new registrations 2025, share BEV):** Mariahilf 52.4% (272), Rudolfsheim-Fuenfhaus 45.8% (421), Innere Stadt 43.4% (683), Neubau 27.8%; H1-2025 leaders Rudolfsheim-Fuenfhaus 58%, Mariahilf 56%, Innere Stadt 46%, Leopoldstadt 45%; low: Liesing 17% (1,084), Simmering 12.6%, Meidling 15.9%, Ottakring 15.8%, Waehring 16.7%. Vienna overall ~23-24%; Austria 21.3% in 2025; ~70% of BEVs are company cars. Sources: [VCVOE H1-2025](https://vcoe.at/presse/presseaussendungen/detail/vcoe-erstmals-in-oesterreich-bezirke-mit-mehr-als-50-prozent-e-pkw-anteil), [VCVOE 2025 full year](https://vcoe.at/presse/presseaussendungen/detail/vcoe-wien-mariahilf-ist-oesterreichs-erster-bezirk-mit-mehr-als-50-prozent-e-pkw-anteil-bei-neuwagen), [electrive 20.01.2026](https://www.electrive.net/2026/01/20/e-auto-boom-im-bezirk-wien-mariahilf/).
- **Income (Kaufkraft per capita 2025, RegioData ranking):** Innere Stadt EUR 44,686; Hietzing EUR 35,584; Doebling EUR 33,230; lowest: Rudolfsheim-Fuenfhaus EUR 22,600, Brigittenau EUR 22,711, Favoriten EUR 23,007, Ottakring EUR 24,142, Simmering EUR 24,594.
- **Home-charging deficit:** Vienna has only 0.67 parking spaces per resident (TU Graz Parking Space Insight study); 47% of Vienna households are car-free (VCVOE 2021) so car owners are concentrated in dense districts with street parking; inner districts 1-9, 15, 20 have the highest assumed share of car households without private parking. Sources: [VCVOE factsheet](https://vcoe.at/publikationen/vcoe-factsheets/detail/vcoe-factsheet-parkraumbewirtschaftung-fuer-mobilitaetswende-nutzen), TU Graz PSI (public study).
- **Offices / daytime population:** Innere Stadt ~155k commuters/day (AEST 2021; WKCO 121,122 in Dec 2025), then Landstrasse, Leopoldstadt; all districts inside the Guertel except Margareten are net importers; Donaustadt growing (Seestadt Aspern, Viertel Zwei). Source: [AK Pendlerstatistik](https://www.arbeiterkammer.at/infopool/wien/Verkehr_und_Infrastruktur_57.pdf).
- **P+R / rail hubs:** Erdberg (3., U3), Spittelau (9., U4/U6), Huetteldorf (14., U4), Ottakring (16., U3), Aderklaaer Str. + Leopoldau (21., U1), Donaustadtbruecke (22., U2), Siebenhirten + Perfektastrasse (23., U6), Laaer Berg (10., U1); main stations Hbf (10.), Westbahnhof (15.), Meidling (12.), Praterstern (2.), Floridsdorf (21.), Simmering (11.), Liesing (23.), Aspern Nord (22.). Source: [wien.info P+R](https://www.wien.info/en/travel-info/arrival-departure/park-ride-354906).
- **Industry areas:** Liesing/Inzersdorf incl. Grossmarkt Wien (23.), Simmeringer Haide (11.), Floridsdorf (Schererstrasse, Strebersdorf, Jedlersdorf; 21.), Seestadt Aspern (22.). Source: [standort-wien.at](https://standort-wien.at/gebiete/).
- **Supermarkets:** Vienna has the most Billa stores in Austria (335); Big 4 (Spar, REWE/Billa, Hofer, Lidl) hold ~75% of locations, discounters ~29% share. Sources: [Geolocet Billa report](https://geolocet.com/pages/austria-billa-grocery-report), RegioData via press.
- **Grid capacity (client data, grid_capacity.csv):** high 600 kW/site in districts 2, 3, 11, 12, 14, 19, 20, 23; medium 150 kW in 4, 9, 10, 13, 15, 16, 17, 18, 21, 22; constrained 44 kW in 1, 5, 6, 7, 8 (max 2x22 kW AC per site, no DC without upgrade).

---

## 3. Evaluation framework: exclude first, then score

**Step 1, exclusions (hard filters).** Street space (Wien Energie procures it for the City), retail chains already bound (Spar, OBI: Wien Energie; Billa, IKEA: SMATRICS; Hofer: EVN), garage operators with their own charging partners (WIPARK, Best in Parking, PAYUCA), Sozialbau, and any site closer than 400 m to another candidate. DC in a garage only with sprinkler or fire-alarm system (MA 37, gate 0), otherwise on an open top deck. About 350 garages remain.

**Step 2, score 0-100 per garage** (`src/model.py`, weights in `config/weights.csv`):

| Criterion | Weight | Source |
|---|---:|---|
| Residents without own parking (population density of the district) | 30 % | Stadt Wien Open Data |
| Charging gap: public points within 500 m (fewer = better) | 25 % | E-Control / OSM |
| Cars per km² | 20 % | Statistik Austria |
| Grid capacity (600 / 150 / 44 kW) | 15 % | `grid_capacity.csv` |
| Distance to existing Helix stations | 10 % | `helix_stations.csv` |

**Validation (`src/score.py`, `research/K_korrelation.md`).** The score does not explain the fictional Helix utilization (Spearman -0.04, p = 0.83, n = 30), and no other feature does either; with n = 30, only |rho| >= 0.36 would be detectable. We therefore do not calibrate on noise. The selection is robust instead: with all weights varied by +-20 %, 96 of the top 100 garages stay the same (5 % worst case: 86). Wave 1 measures real kWh; weights are re-fitted in 2028.

**Operating KPIs per wave:** kWh per point and day (AC >= 12, DC >= 160), anchor kWh vs. contract, uptime >= 97 %, payback of the wave <= 8 years, share of points publicly accessible under AFIR.

---

## 4. The plan: 500 points at 83 sites, 4 waves, 2027-2030

Mix: 48 DC 150 kW (hubs of 4 points, battery-DC boxes where the grid allows only 44 kW) + 392 AC 11 kW in garages + 60 existing points relocated = 500. 260 points in public garages, 180 in residential garages of non-profit developers. Full list: `output/plan_500.csv`.

| Wave | Sites | DC | AC | Released when |
|---|---:|---:|---:|---|
| 2027 | 14 | 24 | 40 (+ 60 existing) | gates 0-4 met for wave 1 |
| 2028 | 21 | 8 | 114 | wave 1 reaches kWh targets |
| 2029 | 25 | 8 | 124 | same |
| 2030 | 23 | 8 | 114 | same |
| **Total** | **83** | **48** | **392** | |

**AFIR:** 320 points count as public with certainty (260 new + 60 existing); 180 residential-garage points count only if the partner opens access to everyone.

---

## 5. Business case wave 1 (computed, `src/model.py`)

Wave 1: 6 hubs with 24 DC points, 40 AC points, 60 existing points relocated. Capex EUR 3.20m without any subsidy. Annual result in a full year after opex: EUR 364k. Payback is cumulative cash flow with ramp-up (year 1 at 50 %, year 2 at 80 %) and 10 % growth from year 4.

**Without conditions, public charging in Vienna does not pay back.** Grid charges (~8 ct/kWh) and the demand charge (83 EUR/kW/yr) make DC unprofitable without planned utilization. Each wave is therefore released only when its gates are met:

| Gate | Content | Payback wave 1 (cumulative) |
|---|---|---:|
| 0 | Fire safety (MA 37): sprinkler / fire alarm for DC in garages | mandatory |
| none | – | > 15 y |
| 1 | Anchor contract with fleets: take-or-pay 200 kWh per DC point and day, peak 200 kW via slot reservation | 11.9 y |
| 2 | Flexible grid access: -75 % demand charge (E-Control draft SNE-T-V 2027 § 10) | 9.9 y |
| 3 | Partner pays AC hardware (developer / garage invests, Helix operates) | 9.4 y |
| 4 | KVO offtake contract (GHG quota), 5 ct/kWh for 3 years [assumption] | **7.8 y** |

Sensitivities (all gates met unless stated): without gate 2: 9.0 y; spot price x1.5: 8.9 y; no growth: 9.6 y; location effect +-30 % on utilization: 7.55 y; 30 % subsidy on DC (eRide 2027/28, upside only): 6.6 y. Margin per kWh: DC EUR 0.205, AC EUR 0.164 (incl. KVO).

**Prices customers see:** ad hoc DC = day-ahead + EUR 0.35, capped at EUR 0.56 gross (never above Wien Energie direct payment), average ~0.53; fleet = day-ahead + EUR 0.23, average ~0.44 gross; AC combined tariff EUR 0.39 gross on the Helix power bill.

---

## 6. Payback formula (as implemented)

Per year $y$:

$$CF_y = r_y \cdot \big[\,N_{DC}\cdot kWh_{DC}\cdot 365\cdot m_{DC} + N_{AC}\cdot kWh_{AC}\cdot 365\cdot m_{AC}\big] - P_{kW}\cdot(1-d_{flex})\cdot kW_{peak}\cdot H + S - OPEX$$

- $m_{DC}$ = hourly price (spot + markup, capped) - spot - grid charges 0.08 - partner share 0.01 + KVO; $m_{AC}$ = AC net price - night spot (smart charging, 6 cheapest hours) - 0.08 - partner share 0.03 + KVO.
- $kWh_{DC}$ = 160 (200 with anchor), $kWh_{AC}$ = 12 (garage factor 1.1), existing points 26.
- $P_{kW}$ = 83 EUR/kW/yr, $kW_{peak}$ = 300 per hub (200 with anchor), $H$ = 6 hubs, $d_{flex}$ = 0.75 with gate 2.
- $S$ = subscriptions EUR 71k/yr, $OPEX$ = EUR 122k/yr, $r_y$ = ramp-up (0.5, 0.8, 1, then +10 %/yr).
- Capex = 24 x 70k (DC) + 6 x 120k (grid per hub) + 40 x 8k (AC, 0 with gate 3) + 0.8m (relocation, IT, acquisition).

Payback = first year in which cumulative $CF$ exceeds capex (interpolated). All parameters with source and label: `config/assumptions.csv`.

---

## 7. Why the earlier draft of this plan showed 2.2-2.9 years

The first version of this document (commit history) assumed 30-45 % utilization (Helix today: 8 %), energy cost 0.18 EUR/kWh without grid charges or demand charge, gross prices (0.55/0.69 incl. VAT) as revenue, a fixed federal subsidy, and partners that are already bound to Wien Energie, SMATRICS or EVN. Correcting these brings payback above 15 years without gates. The research in sections 1, 2, 8 and 9 remains valid and is used in the model.

---

## 8. Funding possibilities (searched Dec 2026)

| Program | Funder | Rate / cap | Conditions | Status |
|---|---|---|---|---|
| eRide "E-Ladeinfrastruktur fur Betriebe" (incl. public points) | Klima- und Energiefonds / KPC (federal, eMove Austria) | max 30% of eligible net costs; per-point caps for public points: EUR 900 AC (11-22 kW), EUR 7,000 DC <100 kW, EUR 13,000 DC 100-300 kW | 100% renewable electricity, E-Control registration, 24/7 public access, kWh billing, AFIR | 2025/26 budget exhausted, registration closed 31.03.2026; ~EUR 330m announced for 2027/28 with focus on charging infrastructure, which matches Helix's 2027-2030 window |
| eCharge public fast charging in underserved regions ("white spots") | BMIMI / Klima- und Energiefonds | up to 60% for public HPC; EUR 30m from 2026 for renewable-powered fast charging in underserved regions | renewable-only, underserved area (Vienna outer districts 10, 16, 20, 21, 22 qualify relatively) | open calls |
| ENIN / eTruck fleet infrastructure | federal | up to 40% of charging infrastructure for e-truck fleets | fleet context; relevant for industry-area segment (23, 11, 21, 22) | active |
| MA 22 "E-Ladeinfrastruktur in Wohnanlagen" + EUR 500 Wien-Bonus | City of Vienna | up to EUR 2,500 per residential-building project (+EUR 500 Wien bonus) | goes to the housing association, not Helix; lowers partner cost in the residential segment | active |
| Land Wien private wallbox subsidy | Land Wien | none currently (only federal + municipal) | - | n/a |
| Wirtschaftsagentur Wien e-mobility line for companies | City | none currently | - | n/a |

Sources: [foerderzentrum.at](https://www.foerderzentrum.at/foerderung-e-ladeinfra_bund), [KPC Leitfaden](https://www.umweltfoerderung.at/fileadmin/user_upload/umweltfoerderung/betriebe/Fahrzeuge__Mobilitaet__Verkehr/KA_MOBIL_Standardfall_Leitfaden_E-Mobilitaet.pdf), [emove-austria.gv.at/eCharge](https://emove-austria.gv.at/echarge/), [Virta on eMove Austria](https://www.virta.global/de/blog/emove-austria-die-neue-foerderung-fuer-ladeinfrastruktur-in-oesterreich), [emcaustria.at funding overview](https://www.emcaustria.at/foerderungen-finanzielle-anreize/), [holdirmehr.at Wien](https://holdirmehr.at/foerderungen/wien/mobilitaet), [elektro-zentrum.at](https://elektro-zentrum.at/wallbox-forderung-2026-10-dinge-die-sie-jetzt-uber-die-installation-in-wien-wissen-mussen/).

Modeling: the base case counts **no subsidy** (eRide 2025/26 is exhausted; the 2027/28 budget is announced but not yet open). A 30 % subsidy on DC would bring wave 1 from 7.8 to 6.6 years and is treated as upside only. MA 22 funding lowers the partner's cost for AC in residential garages (gate 3).

---

## 9. Blocking fees (Standzeitzuschlag / Blockiergebuehr), market levels Austria 2026

| Operator | AC | DC | Cap |
|---|---|---|---|
| Wien Energie (tariffs from 01.04.2026) | EUR 0.05/min after 5h (City/Spot), after 12h (Parking); waived 22:00-08:00 on public City/Spot | EUR 0.05/min after 3h | EUR 25/session |
| SMATRICS | EUR 0.10/min from 481 min | EUR 0.20/min from 181 min (<80 kW); from 61 min (>=80 kW) | max 3h of fee |
| EnBW mobility+ (via SMATRICS) | EUR 0.10/min after 240 min | same | EUR 12/session |
| Linz AG / EMC partner tariffs | EUR 0.12-0.15/min from ~240-300 min | EUR 0.15/min from ~91 min | varies |

Sources: [Wien Energie FAQ Standzeitzuschlag](https://www.wienenergie.at/faqs/wie-funktioniert-der-standzeitzuschlag/), [Wien Energie price sheet](https://dokumente.wienenergie.at/wp-content/uploads/Preisblatt_Tank_kWh_GO_SMART_PRO-1.10.2026.pdf), [SMATRICS tariffs](https://smatrics.com/en/charging/tariffs), [emcaustria ladekarten comparison](https://www.emcaustria.at/ladekarten-vergleich/).

Helix recommendation: DC EUR 0.10/min after 60 min (part of the anchor contract slot rules), AC EUR 0.05/min after 8h daytime with night waiver 22:00-08:00, cap EUR 20/session, published transparently (AFIR). Revenue effect is small (EUR 356-3,351 per point per year); the main function is turnover, protecting the utilization KPI.

---

## 10. Recommended strategy (one page)

**Helix charges where Vienna parks.** Overnight AC 11 kW in residential garages of non-profit developers and in independent public garages, where Helix operates and bills on the Helix power bill (combined tariff). By day, DC hubs (4 x 150 kW) only where the grid offers 600 kW and a fleet operator (taxi, ride-hailing, car sharing) signs a take-or-pay contract. 500 points at 83 sites in four waves 2027-2030; each wave is released only when its gates are met: fire safety, anchor contract, flexible grid access, partner-funded AC hardware, KVO offtake. With all gates, wave 1 (EUR 3.20m, no subsidy) pays back in 7.8 years, inside the 8-year board limit; subsidies are upside. Ad hoc prices never exceed Wien Energie (cap EUR 0.56 gross).

What Helix must sign by mid-2027: anchor contracts with fleets (wave 1 needs 2,880 kWh/day, about 10 % of Vienna's 655 e-taxis), flexible grid access with Wiener Netze for the 6 hubs, operator model with developers and garages (open access for AFIR), a 3-year KVO offtake contract at >= 4 ct/kWh net.

---

## 11. Assumptions and data provenance

- Client data: grid_capacity.csv (23 districts, fictional Helix planning estimate), helix_stations.csv (30 sites / 60 points, fictional asset register), Hackathon_Kickoff.pdf (budget, payback limit, jury criteria).
- Public data as cited inline with links in sections 1-2 and 8-9; garages from OpenStreetMap (ODbL), districts from Stadt Wien Open Data (CC BY 4.0), day-ahead prices EPEX Spot via aWATTar, grid tariffs Wiener Netze 2026 and E-Control.
- Every commercial parameter (capex, kWh per point, prices, grid charges, opex, ramp-up, growth) is in `config/assumptions.csv` with its source or an [assumption] label; utilization targets are validated against wave-1 telemetry before wave 2 is released.
- Only public and client-provided information used, per hackathon rule 04.

---

## 12. Visualisierung: Heatmap 250 x 250 m und Strategie-Layer (Demo + Pitch)

**Beste Darstellungsoption:** eine interaktive Karte (Folium/Leaflet) in der Streamlit-Demo (`streamlit run app.py`, Tab „Karte und Wellen") mit per LayerControl schaltbaren Layern — das ist das „Solution & demo“-Kriterium (25/100). Für den Pitch zusätzlich ein Standalone-Export ohne Streamlit: `python src/mapviz.py` erzeugt `output/strategy_map.html` (interaktiv) und `output/strategy_map.png` (statisch für Folien).

**Layer:**

| Layer | Inhalt | Quelle |
|---|---|---|
| Heatmap 250 m | 6.626 Zellen über Wien (EPSG:32633, echte 250-m-Raster), Farbe = Score 0-100 in 7 Klassen (YlOrRd) | `src/heatmap.py` → `output/heatmap_250m.csv/.geojson` |
| Score je Zelle | gleiches Framework wie die Standortbewertung (`config/weights.csv`): Einwohnerdichte + private Pkw/km² (Bezirk) + Weißfläche (1/(1+öffentliche Wettbewerber-Punkte im Umkreis 500 m)) + Netzkapazität (44/150/600 kW) + Abstand zum Helix-Bestand | OSM-Ladestationen 2026, `grid_capacity.csv`, `helix_stations.csv`, Stadt-Wien-Bevölkerung/Pkw 2025 |
| POI | Supermärkte (1.459), Garagen (509), P+R (14), Bahnhöfe (44), U-Bahn (84) — die Strategie-Standorttypen aus Abschnitt 5/6 | `data/public/raw/osm_pois_vienna.json` (Overpass, Query in `src/fetch_data.py`) |
| Wettbewerber | 768 öffentliche OSM-Ladepunkte (grau, geclustert) | `osm_charging_stations_vienna_2026-12-10.csv` |
| Helix-Bestand | 30 Stationen / 60 Punkte | `helix_stations.csv` |
| Plan | 392 neue Standorte, Farbe = Welle 2027-2030, DC-Hubs groß mit Rand | `output/plan_500.csv` |
| Bezirke | Füllung = Netzkapazität (rot 44 / gelb 150 / grün 600 kW) | `bezirksgrenzen_wien.geojson` + `grid_capacity.csv` |

Klick auf eine Heatmap-Zelle zeigt Bezirk, Score, Wettbewerber-Punkte und POI im Umkreis. Top-Zellen liegen wie erwartet in den äußeren 600-kW-Bezirken mit wenig Wettbewerb (Brigittenau, Landstraße), die Innenstadt ist durch den 500-m-Wettbewerb und 44-kW-Netz abgewertet — siehe Abschnitte 1 und 4. Regenerieren: `python src/fetch_data.py && python src/model.py && python src/heatmap.py && python src/mapviz.py`.
