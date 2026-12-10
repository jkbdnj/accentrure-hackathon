# Option C: Partnernetz („Laden, wo das Auto sowieso steht“)

## Positionierung
**Helix Charging lädt Ihr Auto dort, wo es ohnehin steht (beim Einkauf, in der Wohnhausgarage, beim Arbeitgeber, am P&R), und Helix-Stromkunden zahlen dafür ihren Haushaltspreis.**

## Zielsegment
Wiener ohne eigene Wallbox: Mieter (77 %) und Laternenparker (31 % der städtischen E-Fahrer), Einstieg über die 400.000 Helix-Haushaltskunden. Zweitsegment: E-Taxis (655, Neuzulassungen nur noch elektrisch) für die DC-Hubs.

## Geschäftsmodell und Erlöse
Helix baut und betreibt (CPO). Der Partner stellt die Fläche und bekommt 0,03 €/kWh Umsatzbeteiligung statt Festpacht, also Interesse an hoher Auslastung [Annahme].
- **Kombitarif „Helix Strom + Laden“:** 4,90 €/Monat, 0,35 €/kWh an Helix-Punkten (AC und DC), unter Wien Energie GO (0,43) [Annahme]
- **Ad hoc / Roaming:** AC 0,49 €, DC 0,69 €/kWh, unter Shell (79 ct) und SMATRICS im Handel (75 ct) [Annahme]
- Blockiergebühr 0,10 €/min ab Ladeende
- **Kundenbindung:** weniger Kündigungen im Haushaltsstrom [Annahme]

## Kooperationen (erdacht)
| Partner | Verweildauer | Technik |
|---|---|---|
| Supermarkt/Fachmarkt (Spar sucht lokale Versorger für 535 Standorte) | 20–60 min | DC 150 kW |
| Gemeinnützige Bauträger, Wohnhausgaragen (Garagengesetz) | über Nacht | AC 11/22 kW |
| Arbeitgeber, Hotels, private Garagen (APCOA) | 4–9 h | AC 22 kW |
| ÖBB P&R (Ziel 400 Punkte) | ganztags | AC 11 kW |
| Taxi-Innung: reservierbare Slots | 20–30 min | DC-Hubs |

## AC/DC-Mix und Budget (25 Mio. €)
500 Punkte = 60 Bestand (an Partnerstandorte verlegt) + 440 neu: **380 AC, 120 DC** (100 × 150 kW in 150/600-kW-Bezirken, 20 batteriegepuffert an 44-kW-Anschlüssen in den Bezirken 1, 5–8).

| Posten | Mio. € |
|---|---|
| DC 150 kW, 100 × 75 T€ inkl. Anschluss [Annahme] | 7,5 |
| Batterie-DC, 10 Boxen à 2 Punkte × 190 T€ [Annahme] | 1,9 |
| AC neu, 320 × 8 T€ (Hausanschluss mit Lastmanagement) | 2,6 |
| Bestand verlegen | 0,3 |
| Netzausbau-Reserve | 4,0 |
| IT, App, Abrechnung, AFIR, Eichrecht | 1,5 |
| Partnerakquise, Planung, Marketing | 1,2 |
| Stage-Gate-Puffer (DC nur bei belegter Auslastung) | 6,0 |
| **Summe** | **25,0** |

**Wellen:** W1 2027/28: 40 DC + 60 AC + 60 Bestand verlegt. W2 2028/29: 40 DC (davon 20 Batterie) + 120 AC. W3 2029/30: 40 DC + 140 AC.

## Bewertungskriterien je Standort
| Kriterium | Gewicht | Daten |
|---|---|---|
| Netzkapazität | 20 % + Filter (4 DC: 600 kW; 2 DC: 150 kW; sonst Batterie/AC) | Netzkapazität je Bezirk |
| Nachfrage | 20 % | Pkw-Bestand je Bezirk × E-Anteil [Annahme, VCÖ-Neuzulassungen], da E-Pkw je Bezirk fehlt |
| Laternenparker-Anteil | 15 % | Einwohnerdichte je Bezirk |
| Wettbewerbslücke | 20 % | Abstand zur nächsten OSM-Ladestation, DC getrennt |
| Partnerfläche/Verweildauer | 15 % | OSM-POIs (shop=supermarket, amenity=parking) [ergänzend] |
| Helix-Bestand | 10 % | Helix-Stationen und ihre Auslastung |

Score 0–100, Gewichte ±20 % auf Sensitivität getestet, jährlich mit der Ist-Auslastung nachkalibriert (für die Netzplanung nachrechenbar).

## Business Case Welle 1 (alle Werte [Annahme])
**Invest 4,28 Mio. €:** 40 DC × 75 T€ = 3,0; 60 AC × 8 T€ = 0,48; IT 0,5; Akquise 0,3. Förderung nicht eingerechnet.

**DC:** 10 Handelsstandorte × 4 × 150 kW = 600 kW. 200 kWh pro Punkt und Tag (5 Ladungen à 40 kWh, ca. 10 % Belegung, mit Taxis) ergeben 2,92 GWh/a. Preismix 40 % Kombi, 60 % ad hoc ergibt 0,46 €/kWh netto, abzüglich 0,17 € Energie/Netz und 0,03 € Partner bleibt eine Marge von 0,26 €/kWh, also **765 T€/a**.
**AC:** 18 kWh pro Punkt und Tag × 0,10 € Marge = 39 T€/a.
**Kosten:** Betrieb DC 100, AC 30, Overhead 100 T€/a; Kundenbindung +50 T€/a.

| Jahr | 1 (50 %) | 2 (80 %) | ab 3 |
|---|---|---|---|
| Netto-Cashflow T€ | 198 | 453 | 624 |
| Kumuliert T€ | 198 | 651 | 1.275 → 4.395 in Jahr 8 |

**Payback ca. 7,8 Jahre** (unverzinst). Mit Förderung (13 T€ je DC-Punkt) etwa 7 Jahre, bei 150 statt 200 kWh/Tag über 10 Jahre. Daher Stage-Gate: DC-Budget für Welle 2 nur, wenn Welle 1 nach 12 Monaten mindestens 150 kWh pro DC-Punkt und Tag erreicht.

## Wettbewerbsvorteil
- **Wien Energie** hat die Konzession für den Straßenraum. Helix braucht keine, weil es auf privaten Partnerflächen baut. Wien Energie koppelt Laden nicht an den Stromvertrag, Helix schon.
- **SMATRICS/Shell/Tesla** konkurrieren über Preis an Tankstellen und Handel; Helix ist dort, wo man wohnt, arbeitet und einkauft.
- Übertragbar: zuerst **Graz** (Engpass öffentlicher Raum), dann Linz (LINZ AG dominant).

## Größte Risiken
1. **DC-Auslastung** unter Plan → Stage-Gate, nur Standorte aus dem oberen Score-Drittel.
2. **Partnerbindung:** 10-Jahres-Verträge; Wien Energie wirbt selbst Handelspartner (OBI).
3. **Preisreaktion:** Wien Energie PRO kostet 0,36 €/kWh, der Kombitarif drückt die Marge → kWh-Deckel pro Monat.
4. **Netzanschlusskosten** in 150-kW-Bezirken → 4 Mio. € Reserve.
5. **Compliance:** AFIR-Kartenterminal ab 50 kW, Eichrecht für kWh-Abrechnung.
6. **Batterie-DC:** Preise unklar, Herstellerpleiten → nur ADS-TEC, erst ab Welle 2.
