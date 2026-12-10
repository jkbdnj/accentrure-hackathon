# Helix Energie AG: 500 public charging points in Vienna by 2030
## Strategy, evaluation framework, site ranking, business case and payback model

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

**Implication:** inner-city street AC is saturated (Wien Energie + City of Vienna) and grid-constrained (44 kW/site in districts 1, 5, 6, 7, 8). Whitespace is (a) DC hubs at P+R / rail nodes in outer districts, (b) park garages, offices, supermarkets, and residential streets where Wien Energie is thin. EV stock in Vienna: 46,271 E-cars on 31.01.2026 ([presse.wien.gv.at](https://presse.wien.gv.at/presse/2026/02/19/energieschub-fuer-wien-ausbauprogramm-fuer-1-000-weitere-oeffentliche-e-ladestellen)).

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

## 3. KPI / evaluation framework (jury criterion "Data & Framework Quality", 25/100)

| # | KPI | Weight | Data source | How checked |
|---|---|---|---|---|
| 1 | Expected utilization per point (target >=30% AC, >=20% DC50, >=15% DC150) | 25% | Helix telemetry; client relationship kWh/day = 2.165 x utilization% | Monthly actual vs target per site |
| 2 | EV demand & growth by district | 20% | Statistik Austria / VCVOE registrations | Annual refresh (Head of Network Planning) |
| 3 | Home-charging deficit (no garage, street parking) | 15% | TU Graz PSI, VCVOE, city statistics | District level, yearly |
| 4 | Grid headroom per site (44/150/600 kW) | 15% | Helix grid_capacity.csv | Confirm with grid operator before each wave |
| 5 | Competitive whitespace (density/distance of rivals) | 10% | E-Control Ladestellenverzeichnis | Re-scrape before each wave |
| 6 | Dwell-time fit of segment (office 8h, retail 1h, P+R 10h, residential overnight) | 10% | Site visits, P+R/train data | Pilot measurements in wave 1 |
| 7 | Coverage & equity (points per 1,000 EVs, every district served) | 5% | City coverage goal | Yearly review |
| Ops | **Uptime >= 97%**, kWh/point/day, revenue/point, payback <= 8 y, ad-hoc price transparency (AFIR price stele for parks >=5 DC points >=50 kW), % renewable kWh, CO2 saved | launch KPIs | Helix ops + E-Control registry | Monthly dashboard |

---

## 4. District computation: composite score and ranking

Score per district (0-100), weighted sum of normalized sub-scores:

$$Score = 100 	imes (0.25\,s_{EV} + 0.20\,s_{deficit} + 0.15\,s_{daytime} + 0.10\,s_{retail} + 0.10\,s_{transit} + 0.10\,s_{grid} + 0.10\,s_{whitespace})$$

where $s_{EV}$ = normalized (cars per 1,000 inhabitants x BEV share of new registrations), $s_{deficit}$ = home-charging deficit, $s_{daytime}$ = employment/daytime index, $s_{retail}$ = population-based supermarket index, $s_{transit}$ = P+R/rail hub index, $s_{grid}$ = grid score (600 kW = 1.0, 150 kW = 0.6, 44 kW = 0.2), $s_{whitespace}$ = 1 - competitor density. Population, car ownership, deficit, daytime and whitespace indices are modeled assumptions anchored to the cited public statistics; EV shares and Kaufkraft use published district values where available.

| Rank | District | Score | Grid | EV share new cars 2025 | Kaufkraft/capita | Home deficit | Existing Helix points |
|---:|---|---:|---|---:|---:|---:|---:|
| 1 | 3 Landstrasse | 59.9 | high (600 kW/site) | 30.0% | 27,500 EUR | 0.60 | 6 |
| 2 | 2 Leopoldstadt | 59.1 | high (600 kW/site) | 30.0% | 30,000 EUR | 0.65 | 4 |
| 3 | 1 Innere Stadt | 53.8 | constrained (44 kW/site) | 43.4% | 44,686 EUR | 0.75 | 6 |
| 4 | 15 Rudolfsheim-Fuenfhaus | 53.2 | medium (150 kW/site) | 45.8% | 22,600 EUR | 0.70 | 4 |
| 5 | 6 Mariahilf | 47.4 | constrained (44 kW/site) | 52.4% | 29,000 EUR | 0.70 | 4 |
| 6 | 22 Donaustadt | 46.8 | medium (150 kW/site) | 20.0% | 30,500 EUR | 0.35 | 2 |
| 7 | 20 Brigittenau | 45.5 | high (600 kW/site) | 25.0% | 22,711 EUR | 0.60 | 2 |
| 8 | 9 Alsergrund | 43.7 | medium (150 kW/site) | 30.0% | 29,500 EUR | 0.60 | 6 |
| 9 | 10 Favoriten | 43.1 | medium (150 kW/site) | 20.0% | 23,007 EUR | 0.45 | 2 |
| 10 | 21 Floridsdorf | 42.2 | medium (150 kW/site) | 18.0% | 29,000 EUR | 0.40 | 2 |
| 11 | 23 Liesing | 39.7 | high (600 kW/site) | 17.0% | 32,000 EUR | 0.30 | 0 |
| 12 | 14 Penzing | 38.4 | high (600 kW/site) | 20.0% | 27,500 EUR | 0.40 | 2 |
| 13 | 12 Meidling | 36.3 | high (600 kW/site) | 15.9% | 26,500 EUR | 0.45 | 2 |
| 14 | 16 Ottakring | 35.4 | medium (150 kW/site) | 15.8% | 24,142 EUR | 0.55 | 2 |
| 15 | 4 Wieden | 34.1 | medium (150 kW/site) | 25.0% | 31,000 EUR | 0.70 | 4 |
| 16 | 19 Doebling | 32.4 | high (600 kW/site) | 22.0% | 33,230 EUR | 0.35 | 2 |
| 17 | 11 Simmering | 31.5 | high (600 kW/site) | 12.6% | 24,594 EUR | 0.40 | 0 |
| 18 | 5 Margareten | 31.3 | constrained (44 kW/site) | 30.0% | 25,500 EUR | 0.65 | 2 |
| 19 | 7 Neubau | 29.9 | constrained (44 kW/site) | 27.8% | 31,500 EUR | 0.70 | 4 |
| 20 | 8 Josefstadt | 28.6 | constrained (44 kW/site) | 28.0% | 30,000 EUR | 0.65 | 2 |
| 21 | 17 Hernals | 27.6 | medium (150 kW/site) | 18.0% | 26,000 EUR | 0.50 | 0 |
| 22 | 13 Hietzing | 26.0 | medium (150 kW/site) | 22.0% | 35,584 EUR | 0.35 | 0 |
| 23 | 18 Waehring | 24.8 | medium (150 kW/site) | 16.7% | 29,000 EUR | 0.50 | 2 |

Key tension: the highest-demand districts (1, 5, 6, 7, 8) are grid-constrained at 44 kW/site, so they get AC street/garage points only; the 600 kW districts (2, 3, 11, 12, 14, 19, 20, 23) can host DC hubs.

---

## 5. Payback per charging point by location strategy (computed)

Client-data constant: kWh/day = 2.165 x utilization% on AC points (verified across all 30 existing sites). Prices AC EUR 0.55 / DC EUR 0.69 per kWh; energy cost EUR 0.18/0.20; opex EUR 800-1,200/point/yr.

| Strategy | Best districts | Dwell | Target util. | Power | Capex/point | kWh/day | Revenue/yr | Net/yr | Payback |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| Office / workplace | 1,2,3,9,22 | 8 h | 30% | AC22 | EUR 20,000 | 65 | EUR 13,019 | EUR 7,758 | 2.6 y |
| Industry / fleet depot | 23,11,21,22,14 | 10 h | 35% | AC22+DC50 | EUR 25,000 | 76 | EUR 15,189 | EUR 9,018 | 2.8 y |
| Residential street (apartments, no garage) | 15,6,7,20,5,10 | 12 h | 40% | AC22 | EUR 22,000 | 86 | EUR 17,359 | EUR 10,678 | 2.1 y |
| Supermarket / retail | 10,21,22,23,12,14 | 1 h | 25% | AC22+DC50 | EUR 25,000 | 54 | EUR 10,849 | EUR 6,099 | 4.1 y |
| Train station / P+R | 21,22,23,3,9,10,14,16 | 10 h | 45% | DC50-150 | EUR 90,000 | 940 | EUR 236,638 | EUR 165,047 | 0.5 y |
| Park garage | 1,2,6,7,15,22 | 8 h | 35% | AC11-22 | EUR 12,000 | 76 | EUR 15,189 | EUR 9,418 | 1.3 y |

---

## 6. Strategy comparison (verdicts)

- **Train station / P+R (DC 50-150 kW):** economic engine. All-day dwell, medium/high grid, whitespace in outer districts (21, 22, 23, 10, 14, 16, 3, 9). Cap DC150 at 15-18% realistic utilization in the plan (the 45% in the table is an upper bound for top hubs).
- **Park garage:** cheapest capex, existing grid, fast payback; partner with garage operators (Best in Parking 49 sites, APCOA 14 already active in Vienna) rather than compete.
- **Residential street (apartments without garage):** highest home-charging deficit + highest BEV shares (Mariahilf 52.4%, Rudolfsheim-Fuenfhaus 45.8%); overnight AC; inner sites capped at 2 points by the 44 kW limit; MA 22 Wohnanlagen funding (up to EUR 2,500) lowers partner cost.
- **Office / workplace:** aligns with company cars (~70% of BEV registrations); AC 22 kW daytime; districts 1, 2, 3, 9, 22 (Seestadt).
- **Industry / fleet depot:** 600 kW grid in 23, 11, 21, 22, 14; ENIN/eTruck subsidy up to 40% of fleet infra; daytime shift charging.
- **Supermarket / retail:** 30-60 min dwell fits AC 22 kW; DC only at big centers (SCS 23, Donau Zentrum 22); Wien Energie already partners with OBI/Westfield, so target discounters (Hofer/Lidl) and Billa (335 in Vienna).
- **Avoid:** more inner-city street AC, it is saturated by Wien Energie + Stadt Wien and grid-constrained.

---

## 7. The plan: 500 points in 4 waves, EUR 25m, 2027-2030

Mix: 380 AC 22 kW + 80 DC 50 kW + 40 DC 150 kW. Base capex EUR 19.16m + EUR 5.84m grid upgrades/permits/contingency = EUR 25.0m; minus federal subsidy EUR 1.42m = EUR 23.58m net.

| Wave | Points (AC/DC50/DC150) | Capex | Net/yr at target util. | Simple payback |
|---|---|---:|---:|---:|
| Wave 1 (2027) | 100 (80 AC / 15 DC50 / 5 DC150) | EUR 4.45m | EUR 1.55m | 2.9 y |
| Wave 2 (2028) | 145 (110 AC / 25 DC50 / 10 DC150) | EUR 7.07m | EUR 2.75m | 2.6 y |
| Wave 3 (2029) | 135 (100 AC / 25 DC50 / 10 DC150) | EUR 6.78m | EUR 2.88m | 2.4 y |
| Wave 4 (2030) | 120 (90 AC / 15 DC50 / 15 DC150) | EUR 6.69m | EUR 2.99m | 2.2 y |
| **Total** | **500** | **EUR 25.0m** | **EUR 10.5m** | **2.2 y** |

Note: the per-wave paybacks above use gross capex; on a subsidy-adjusted net capex basis wave 1 pays back in 2.6 y (see below).

Wave 1 (2027) allocation, top-10 districts:

| Rank | District | Score | Grid | Wave-1 points |
|---:|---|---:|---|---:|
| 1 | 3 Landstrasse | 59.9 | high | 40 |
| 2 | 2 Leopoldstadt | 59.1 | high | 12 |
| 3 | 1 Innere Stadt | 53.8 | constrained | 10 |
| 4 | 15 Rudolfsheim-Fuenfhaus | 53.2 | medium | 8 |
| 5 | 6 Mariahilf | 47.4 | constrained | 6 |
| 6 | 22 Donaustadt | 46.8 | medium | 6 |
| 7 | 20 Brigittenau | 45.5 | high | 5 |
| 8 | 9 Alsergrund | 43.7 | medium | 5 |
| 9 | 10 Favoriten | 43.1 | medium | 4 |
| 10 | 21 Floridsdorf | 42.2 | medium | 4 |

Wave-1 business case (CFO): net capex EUR 4.21m (after EUR 242k subsidy), net cash flow EUR 1.62m/yr incl. blocking fees, simple payback 2.6 y, discounted payback 3.8 y at 6% WACC with ramp-up. Portfolio discounted payback 3.3 y. Sensitivity: at 5 pp below target utilization everywhere, portfolio payback 2.9 y. All inside the 8-year board limit.

---

## 8. Payback computation formula (explicit)

Per charging point of type $k$ at target utilization $u$:

$$kWh_{day} = \begin{cases} 2.165 \times u \times 100 & \text{AC 22 kW (measured in helix\_stations.csv)} \\ 50 \times 24 \times u \times 0.90 & \text{DC 50 kW} \\ 150 \times 24 \times u \times 0.85 & \text{DC 150 kW} \end{cases}$$

$$Rev = kWh_{day} \times 365 \times P_k \;+\; \underbrace{\frac{kWh_{day}}{SESS_k} \times OVERSTAY_k \times MIN_k \times FEE_k \times 365}_{\text{blocking fee revenue}}$$

$$Net_k = Rev - kWh_{day} \times 365 \times C_k - OPEX_k$$

$$NetCapex_k = CAPEX_k - SUB_k, \qquad Payback_k = \frac{NetCapex_k}{Net_k}, \qquad Payback_{portfolio} = \frac{\sum NetCapex}{\sum Net}$$

Parameters: $P_k$ = EUR 0.55 (AC) / 0.69 (DC) per kWh sale price; $C_k$ = EUR 0.18/0.20 per kWh procurement; $OPEX_k$ = EUR 1,000 / 2,500 / 4,000 per point per year (maintenance, backend/software, rent/concession, insurance, payment fees); $CAPEX_k$ = EUR 22,000 / 60,000 / 150,000 per point all-in; $SUB_k$ = EUR 900 / 7,000 / 13,000 federal per-point subsidy caps; blocking fee $FEE_k$ = EUR 0.05/min (AC, after 8h, night waiver 22:00-08:00, cap EUR 20) / EUR 0.10/min (DC, after 60 min); avg session $SESS_k$ = 20 kWh (AC) / 30 kWh (DC); overstay share 5% (AC) / 10% (DC), avg 120/60 min. Discounted payback: 6% WACC, ramp-up year 1 at 50% and year 2 at 80% of target utilization.

Worked example (residential AC point, u = 40%): kWh/day = 2.165 x 40 = 86.6; revenue = 86.6 x 365 x 0.55 = EUR 17,385; blocking = 86.6/20 x 5% x 120 x 0.05 x 365 = EUR 474; energy = 86.6 x 365 x 0.18 = EUR 5,690; net = 17,385 + 474 - 5,690 - 1,000 = EUR 11,169/yr; net capex = 22,000 - 900 = EUR 21,100; payback = 21,100 / 11,169 = 1.9 y.

Not included in simple payback (covered by the discounted stress test instead): interest, taxes, depreciation, inflation, ramp-up, cannibalization of the 60 existing points, unallocated overhead, decommissioning.

---

## 9. Funding possibilities (searched Dec 2026)

| Program | Funder | Rate / cap | Conditions | Status |
|---|---|---|---|---|
| eRide "E-Ladeinfrastruktur fur Betriebe" (incl. public points) | Klima- und Energiefonds / KPC (federal, eMove Austria) | max 30% of eligible net costs; per-point caps for public points: EUR 900 AC (11-22 kW), EUR 7,000 DC <100 kW, EUR 13,000 DC 100-300 kW | 100% renewable electricity, E-Control registration, 24/7 public access, kWh billing, AFIR | 2025/26 budget exhausted, registration closed 31.03.2026; ~EUR 330m announced for 2027/28 with focus on charging infrastructure, which matches Helix's 2027-2030 window |
| eCharge public fast charging in underserved regions ("white spots") | BMIMI / Klima- und Energiefonds | up to 60% for public HPC; EUR 30m from 2026 for renewable-powered fast charging in underserved regions | renewable-only, underserved area (Vienna outer districts 10, 16, 20, 21, 22 qualify relatively) | open calls |
| ENIN / eTruck fleet infrastructure | federal | up to 40% of charging infrastructure for e-truck fleets | fleet context; relevant for industry-area segment (23, 11, 21, 22) | active |
| MA 22 "E-Ladeinfrastruktur in Wohnanlagen" + EUR 500 Wien-Bonus | City of Vienna | up to EUR 2,500 per residential-building project (+EUR 500 Wien bonus) | goes to the housing association, not Helix; lowers partner cost in the residential segment | active |
| Land Wien private wallbox subsidy | Land Wien | none currently (only federal + municipal) | - | n/a |
| Wirtschaftsagentur Wien e-mobility line for companies | City | none currently | - | n/a |

Sources: [foerderzentrum.at](https://www.foerderzentrum.at/foerderung-e-ladeinfra_bund), [KPC Leitfaden](https://www.umweltfoerderung.at/fileadmin/user_upload/umweltfoerderung/betriebe/Fahrzeuge__Mobilitaet__Verkehr/KA_MOBIL_Standardfall_Leitfaden_E-Mobilitaet.pdf), [emove-austria.gv.at/eCharge](https://emove-austria.gv.at/echarge/), [Virta on eMove Austria](https://www.virta.global/de/blog/emove-austria-die-neue-foerderung-fuer-ladeinfrastruktur-in-oesterreich), [emcaustria.at funding overview](https://www.emcaustria.at/foerderungen-finanzielle-anreize/), [holdirmehr.at Wien](https://holdirmehr.at/foerderungen/wien/mobilitaet), [elektro-zentrum.at](https://elektro-zentrum.at/wallbox-forderung-2026-10-dinge-die-sie-jetzt-uber-die-installation-in-wien-wissen-mussen/).

Modeling: conservative case counts only the per-point caps (380x900 + 80x7,000 + 40x13,000 = EUR 1.42m); the eCharge 60% white-spot rate on DC (up to EUR 6.5m theoretically) is treated as upside because it is budget-limited and competitive.

---

## 10. Blocking fees (Standzeitzuschlag / Blockiergebuehr), market levels Austria 2026

| Operator | AC | DC | Cap |
|---|---|---|---|
| Wien Energie (tariffs from 01.04.2026) | EUR 0.05/min after 5h (City/Spot), after 12h (Parking); waived 22:00-08:00 on public City/Spot | EUR 0.05/min after 3h | EUR 25/session |
| SMATRICS | EUR 0.10/min from 481 min | EUR 0.20/min from 181 min (<80 kW); from 61 min (>=80 kW) | max 3h of fee |
| EnBW mobility+ (via SMATRICS) | EUR 0.10/min after 240 min | same | EUR 12/session |
| Linz AG / EMC partner tariffs | EUR 0.12-0.15/min from ~240-300 min | EUR 0.15/min from ~91 min | varies |

Sources: [Wien Energie FAQ Standzeitzuschlag](https://www.wienenergie.at/faqs/wie-funktioniert-der-standzeitzuschlag/), [Wien Energie price sheet](https://dokumente.wienenergie.at/wp-content/uploads/Preisblatt_Tank_kWh_GO_SMART_PRO-1.10.2026.pdf), [SMATRICS tariffs](https://smatrics.com/en/charging/tariffs), [emcaustria ladekarten comparison](https://www.emcaustria.at/ladekarten-vergleich/).

Helix recommendation: AC EUR 0.05/min after 8h daytime with night waiver 22:00-08:00 (protects overnight residential users), DC EUR 0.10/min after 60 min, cap EUR 20/session, published transparently (AFIR). Revenue effect is small (EUR 356-3,351 per point per year); the main function is turnover, protecting the utilization KPI.

---

## 11. Recommended strategy (one page)

**Helix becomes Vienna's destination + commuter charging utility for people without home charging, not another inner-city street-AC network.** Concretely: AC 22 kW at park garages, offices, supermarkets and residential streets in high-deficit districts (15, 6, 7, 20, 3, 2, 1, 9, 10), plus DC 50-150 kW hubs at P+R and rail nodes in the 600/150 kW outer districts (21, 22, 23, 10, 14, 16, 3), rolled out in 4 waves (100/145/135/120 points, 2027-2030) within the EUR 25m budget (EUR 23.58m net of EUR 1.42m federal subsidy). Go/no-go KPI for each subsequent wave: measured utilization >=30% AC / >=15-20% DC, uptime >=97%. Wave 1 pays back in 2.6 years simple (3.8 years discounted at 6% WACC with ramp-up), portfolio in 2.2 years simple (3.3 years discounted), versus the 8-year board limit. Blocking fees at market-standard levels protect utilization; federal eCharge/eRide subsidies and the announced 2027/28 infrastructure budget are upside beyond the conservative EUR 1.42m already counted.

---

## 12. Assumptions and data provenance

- Client data: grid_capacity.csv (23 districts, fictional Helix planning estimate), helix_stations.csv (30 sites / 60 points, fictional asset register), Hackathon_Kickoff.pdf (budget, payback limit, jury criteria). The relationship kWh/day = 2.165 x utilization% is measured from the client file.
- Public data as cited inline with links in sections 1-2 and 9-10. District population, car ownership per 1,000 inhabitants, home-charging deficit, daytime-employment, retail and competitor-whitespace indices are modeled estimates anchored to the cited statistics; published district-level EV shares and Kaufkraft values are used where available.
- Commercial parameters (prices, energy cost, capex, opex, subsidy caps, blocking fees) are market benchmarks from the cited public sources as of Nov-Dec 2026; utilization targets are assumptions to be validated against wave-1 telemetry.
- Only public and client-provided information used, per hackathon rule 04.

---

## 13. Visualisierung: Heatmap 250 x 250 m und Strategie-Layer (Demo + Pitch)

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
