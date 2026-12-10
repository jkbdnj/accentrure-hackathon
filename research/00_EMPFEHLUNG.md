# Empfehlung: Helix Charging – Laden im Wohnviertel auf der Stromrechnung

Basis: Option A, Rechnung netto und ohne Bindungswert korrigiert. [A…] = Annahme (Abschnitt 7), R… = Recherchedatei.

## 1. Strategie

**Positionierung:** Helix Charging ist das Ladenetz im Wohnviertel für Wiener ohne eigenen Stellplatz: in Gehweite, abgerechnet auf der Stromrechnung zu Hause.

**Zielsegment:** Laternenparker. 31 % der städtischen E-Fahrer können nicht privat laden, 77 % der Wiener wohnen zur Miete (R12). Einstieg über ca. 8.900 Helix-Haushalte mit E-Auto [A1].

**Geschäftsmodell:** Helix baut und betreibt auf Partnerflächen, nicht im Straßenraum, denn dessen Konzession hält Wien Energie (R11).
- Kombitarif „Helix Zuhause+Unterwegs“: 4,90 €/Monat, AC 0,39, DC 0,49 €/kWh brutto, Deckel 300 kWh/Monat [A2].
- Ad hoc nach AFIR: AC 0,49, DC 0,65 €/kWh [A2].
- Nachtvorrang 20–7 Uhr für Kombikunden, danach frei, damit die Punkte öffentlich bleiben.
- Tagsüber reservierbare DC-Slots für Taxi- und Sharingflotten: Auslastungshebel, kein zweites Segment [A3].

**Übernommen:** aus B Flotten-Grundlast und kWh-Ausbauregel; aus C Umsatzbeteiligung statt Festpacht, Stage-Gate, Netzreserve, Batterie-DC für die Innenbezirke.

**Nicht B:** ignoriert die Haushaltskunden, braucht ca. 600 der 655 E-Taxis, 12 × 150 kW an 600 kW Anschluss. **Nicht C:** zwei Zielsegmente, lebt von 200 kWh/Tag am Supermarkt.

**Kopierschutz:** Den Tarif kann Wien Energie kopieren, langfristige Wohnbauträger-Verträge nicht. **Graz, dann Linz:** ohne Kundenstamm wird der Kombitarif dort zum Akquisewerkzeug (R15).

## 2. Konkurrenzlandkarte Wien

| Anbieter | Netz | Preis €/kWh | Positionierung | Lücke für Helix | Quelle |
|---|---|---|---|---|---|
| Wien Energie | >3.000 Punkte, ca. ⅔ der 4.030 in Wien, Konzession | GO 0,43; SMART 0,40 + 5,90 €; PRO 0,36 + 29,90 €; ad hoc 0,56; Taxi DC 0,43 | Fläche, meist AC, Handelsparks (OBI) | kein beworbenes Strom-Lade-Bündel, keine Reservierung | R01, R05, R09 |
| SMATRICS EnBW | 815 HPC in AT, ca. 40 neu in Wien | ca. 0,75 im Handel | HPC bei Billa | nicht im Wohnviertel | R02, R04 |
| Tesla | 3 Standorte, 36 Punkte | 0,39–0,56 | Preisanker | wenige Standorte | R03 |
| Shell Recharge | 10 Tankstellen, 150–400 kW | 0,79 | Durchgangsverkehr | teuer | R03 |
| Verbund V-Go | Roaming-App | 0,35 Abo / 0,49 | Abo | keine eigenen Viertel-Punkte | R02 |
| OMV eMotion | Tankstellen | 0,69 / 0,45 + 14,99 € | Abo | Tankstelle | R03 |
| Lidl | Filialen, meist 50 kW | App: DC 0,29, AC 0,19 | Handelsbindung | Öffnungszeiten | R04 |
| Electra | Simmering, 8 × 300 kW + Speicher | k. A. | Batterie-HPC | keine Innenstadt | R08 |

Nur 535 von ca. 3.900 Punkten in Wien haben mindestens 50 kW (R09).

## 3. Kooperationen (erdacht)

| Partner | Modell | Nutzen |
|---|---|---|
| Gemeinnützige Bauvereinigungen (Höfe, Garagen) | 10 Jahre, 0,03 €/kWh Umsatzbeteiligung | Nachtlast; Bauträger erfüllt Garagengesetz (R14) |
| Spar-Märkte im Viertel | 0,03 €/kWh | Spar sucht lokale Versorger (R04); DC-Hub tagsüber |
| APCOA, Schul- und Pfarrparkplätze | 0,03 €/kWh | nachts freie Fläche |
| Taxi-Funkzentralen, Free2move | 3-Jahres-Rahmenvertrag mit Slots, vor Bau unterschrieben | Tagesgrundlast der Hubs |
| ADS-TEC | Liefervertrag Batterie-DC ab 2029 | Innenbezirke ohne Netzausbau (R08) |

## 4. Bewertungs-Framework

**Stufe 1, Netzfilter:** DC-Hub (4 × 150 kW) nur in den 600-kW-Bezirken 2, 3, 11, 12, 14, 19, 20, 23. 150-kW-Bezirke: AC-Cluster. Innenbezirke 1, 5–8: 4 × 11 kW mit Lastmanagement, ab 2029 Batterie-DC-Box.

**Stufe 2, Score 0–100 je Bezirk:**

| Kriterium | Messgröße | Daten | Gewicht |
|---|---|---|---|
| Laternenparker-Nachfrage | Einwohner/km² | population_density_2025.csv (Stadt Wien, CC BY) | 25 % |
| E-Auto-Potenzial | Pkw × 6,1 % [A9] | car_stock_2025.csv | 20 % |
| Versorgungslücke | öffentliche Ladepunkte je 1.000 Pkw, invers | charging_stations_osm_by_district_2026.csv (ODbL) | 20 % |
| Netzkapazität | 44/150/600 kW = 0/50/100 | Aufgabenstellung | 15 % |
| Helix-Kundendichte | Kunden je Bezirk, Proxy Einwohner | CRM [A10] | 10 % |
| Abstand zum Bestand | Bezirke mit Bestand abgewertet | Helix-Stationen | 10 % |

**Prüfung:** Min-Max-Normierung in einer nachrechenbaren CSV; Gewichte ±20 % auf Rangstabilität; ab 2028 jährlich mit Ist-Auslastung kalibrieren. **Ausbauregel:** über 25 % Zeitauslastung (AC) oder 250 kWh je DC-Punkt und Tag wird im Folgejahr erweitert (nach Amsterdam, R07).

## 5. AC/DC-Mix, Wellen, Budget

500 Punkte = 60 Bestand + 360 AC neu + 80 DC (17 Hubs × 4, 6 Batterie-Boxen × 2).

| Welle | AC neu | DC | Bedingung |
|---|---|---|---|
| 2027 | 40 + 60 Bestand | 24 (6 Hubs) | – |
| 2028 | 100 | 20 (5 Hubs) | Stage-Gate: W1-Hubs im Q4 2027 ≥ 150 kWh/Punkt/Tag |
| 2029 | 110 | 22 (4 Hubs, 3 Boxen) | Ausbauregel |
| 2030 | 110 | 14 (2 Hubs, 3 Boxen) | Ausbauregel |

| Budget | Mio € |
|---|---|
| DC 68 × 70 T€ | 4,76 |
| Netzanschluss 17 × 120 T€ | 2,04 |
| Batterie-Boxen 6 × 190 T€ | 1,14 |
| AC 360 × 8 T€ | 2,88 |
| Netz-Sonderfälle AC, Bestand, IT, Akquise/Marketing | 4,00 |
| Netzreserve, Stage-Gate-Reserve, Graz-Pilot, Puffer | 10,18 |
| **Summe** | **25,00** |

## 6. Business Case Welle 1

**Capex 3,52 Mio €:** 24 DC × 70 T€, 6 Anschlüsse × 120 T€, 40 AC × 8 T€, Bestand 0,30, IT 0,30, Akquise 0,20 [A4]. Förderung nicht eingerechnet.

| Jahr 3, netto | T€/a |
|---|---|
| DC: 24 × 200 kWh/Tag × 0,207 € [A5, A6] | 363 |
| AC: 40 × 12 kWh/Tag × 0,167 € [A5, A7] | 29 |
| Bestand: 8 → 12 % Auslastung [A8] | 51 |
| Grundgebühr: 1.000 Kombikunden × 4,08 € × 12 [A1] | 49 |
| Flotten: 120 Fahrzeuge × 15 € × 12 [A3] | 22 |
| Opex: Backend 30 €/Port/Monat, Wartung 2 % DC / 1,2 % AC, Service 40 [R10] | −122 |
| **Netto** | **≈ 392** |

**DC-Marge:** 40 % Flotte 0,36 + 30 % Kombi 0,41 + 30 % ad hoc 0,54 (netto) = 0,437, minus Energie/Netz 0,17, Leistungspreis 0,03, Partner 0,03. **AC:** je 50 % Kombi 0,325 und ad hoc 0,408, minus 0,17 und 0,03.

**Payback 7,8 Jahre** (unverzinst; Jahr 1 50 %, Jahr 2 80 %, ab Jahr 4 +10 %/a [A11]).

| Szenario | Payback |
|---|---|
| 250 kWh/Tag | 6,9 J. |
| 200 kWh/Tag (Base) | 7,8 J. |
| 175 kWh/Tag | 8,4 J. |
| 150 kWh/Tag | 9,1 J. |
| 200, ohne Wachstum | 9,9 J. |
| 200, mit 13 T€ Förderung je DC-Punkt | 7,4 J. |

Die 8-Jahres-Grenze hält ab ca. 185 kWh/Tag, darunter bleibt DC-Geld der Welle 2 in der Reserve. Bindungswert nur als Upside, mit Kontrollgruppe messen.

## 7. Annahmen

- A1: 400.000 × 0,37 Pkw × 6,1 % = 8.900 E-Haushalte; 1.000 Kombikunden in Welle 1 (11 %).
- A2: Preise; Kombi bleibt unter Wien Energie GO (0,43).
- A3: Flotte zahlt 0,36 €/kWh netto plus 15 €/Monat; 120 Ankerfahrzeuge, 2 Flottenladungen je Punkt und Tag.
- A4: DC 70 T€ (untere Hälfte 60–140 T€ wegen Volumen), Netz 120 T€ je Hub, AC 8 T€ mit Lastmanagement, Batterie-Box 190 T€.
- A5: Energie und Netz 0,17 €/kWh, Partner 0,03 €/kWh.
- A6: 200 kWh je DC-Punkt und Tag (5 Ladungen à 40 kWh); Leistungspreis 0,03 €/kWh.
- A7: 12 kWh je AC-Punkt und Tag (DE: ca. 11, R13).
- A8: Bestand +14 kWh je Punkt und Tag nach Verlegung.
- A9: E-Anteil 6,1 % in allen Bezirken gleich; Kalibrierung mit Zulassungsdaten ab 2028.
- A10: Kundendichte proportional zu Einwohnern.
- A11: Nutzung je Punkt +10 %/a (E-Pkw Wien 46.000 → 120.000–160.000 bis 2030, R12).
- A12: Kooperationen erdacht; Straßenraum faktisch versperrt.

## 8. Quellen

Belege mit URLs in R01–R16 (research/). Kern: wienenergie.at Preisblatt 10/2026 (R01, R05); E-Control 02/2026 (R05); etankstellen.at 2026 (R03, R04); verbund.com (R02); WKO/Taxi-Innung 01/2026 (R09); ICCT 2022, T&E 2018, euenergy.live 2026 (R10); OTS 19.02.2026, AFIR (R11); Statistik Austria, VCÖ, BWB (R12); Hecht et al. 2022 (R13); ORF Wien 2025 (R14); beoe.at, holding-graz.at (R15); Daten: data/public/SOURCES.md.
