# Option A: Kundenbindung – Laden vor der Haustür zum Haushaltspreis

## Positionierung
**Helix Charging ist die Ladestation im Wohnviertel für Wiener ohne eigenen Stellplatz: zum Haushaltsstrompreis, auf einer Rechnung mit dem Strom zu Hause.**

## Zielsegment
Laternenparker: Mieter mit E-Auto ohne Garage, vor allem Helix-Haushaltskunden. 31 % der städtischen E-Fahrer können nicht privat laden, 77 % der Wiener wohnen zur Miete (Recherche 12). Helix hat rund 8.900 Kundenhaushalte mit E-Auto (400.000 × 0,37 Pkw × 6,1 % E-Anteil) [Annahme].

## Geschäftsmodell und Erlöse
- **Kombitarif „Helix Zuhause+Unterwegs“**: 4,90 €/Monat zum Stromvertrag, 0,35 €/kWh AC und 0,45 €/kWh DC an Helix-Punkten. Unter Wien Energie GO (0,43). kWh-Deckel 300/Monat gegen Vielnutzer [Annahme].
- **Nachtstammplatz**: Kombikunden reservieren 20–7 Uhr einen festen AC-Punkt.
- **Ad hoc** (AFIR-Pflicht, QR/Karte): 0,49 €/kWh AC, 0,59 €/kWh DC [Annahme].
- **Bindungswert**: Kombikunden kündigen seltener (4 % statt 12 % pro Jahr) und gewinnen Wechsler [Annahme].

## Kooperationen (erdacht, als [Annahme])
Der Straßenraum ist per Konzession an Wien Energie vergeben (Recherche 11). Helix baut deshalb auf **Partnerflächen**:
1. **Gemeinnützige Bauvereinigungen**: Höfe und Garagen, öffentlich zugänglich, nachts für Bewohner reserviert.
2. **Spar-Märkte im Wohnviertel** (Spar baut mit lokalen Versorgern aus, Recherche 04): tagsüber Kunden, nachts Anrainer.
3. **APCOA und private Garagen, Schul- und Pfarrparkplätze** (nachts frei).
4. **Carsharing (z. B. Free2move)**: garantiertes Nachtladen als Grundlast.
Festpacht 300 €/AC-Punkt und 1.500 €/DC-Punkt pro Jahr [Annahme, nach Düsseldorf 450–750 €/Säule].

## AC/DC-Mix und Budget
500 Punkte = 60 Bestand (aufgerüstet, schwache Standorte verlegt) + 360 AC neu + 80 DC neu.
- AC 11/22 kW, 4 Punkte pro Standort mit Lastmanagement: passt in die 44-kW-Grenze der Innenbezirke.
- DC: 20 Quartiers-Hubs à 4 × 150 kW (dynamisch auf 600 kW geteilt), nur in den 600-kW-Bezirken 2, 3, 11, 12, 14, 19, 20, 23.

| Posten | Mio € |
|---|---|
| 360 AC à 10 T€ inkl. Anschluss auf Partnerfläche | 3,6 |
| 80 DC à 100 T€ | 8,0 |
| Netzanschluss 20 Hubs à 120 T€ | 2,4 |
| Netz-Sonderfälle AC | 1,0 |
| Bestand aufrüsten (Eichrecht, AFIR) | 0,3 |
| IT, App, Abrechnung über die Stromrechnung | 1,0 |
| Marketing an Bestandskunden | 1,0 |
| Puffer (ca. 10 %) | 1,7 |
| **Summe** | **19,0** |
| Nicht verplant: Graz-Pilot 2030, Risiko | 6,0 |

Wellen: 2027: 80 AC + 20 DC · 2028: 120 + 20 · 2029: 100 + 20 · 2030: 60 + 20.

## Bewertungs-Framework (Bezirksebene, jährlich neu gerechnet)
| Kriterium | Gewicht | Daten |
|---|---|---|
| Laternenparker-Nachfrage | 25 % | Einwohnerdichte je Bezirk |
| E-Auto-Potenzial | 20 % | Pkw-Bestand je Bezirk × E-Anteil Neuzulassungen; E-Pkw je Bezirk fehlt, später mit Zulassungsdaten kalibrieren [Annahme] |
| Versorgungslücke | 20 % | OSM-Ladestationen je 1.000 Pkw (invers) |
| Helix-Kundendichte | 15 % | intern aus dem CRM; im Hackathon ersetzt durch Einwohner [Annahme] |
| Netzkapazität | 10 % | Klasse 44/150/600 kW; zugleich Ausschluss für DC unter 600 kW |
| Abstand zum Helix-Bestand | 10 % | Helix-Stationen (Kannibalisierung vermeiden) |

Mikroebene: Partnerfläche ist Pflicht. Ausbauregel für die Netzplanung (nach Amsterdam): Standort über 25 % Zeitauslastung wird im Folgejahr erweitert. Sensitivität: Gewichte ±20 %.

## Business Case Welle 1 (2027, statisch, undiskontiert)
**Capex 4,0 Mio €**: 80 AC (0,8) + 20 DC (2,0) + Netz für 5 Hubs (0,6) + Bestand (0,3) + IT-Anteil (0,3).

| Pro Jahr, ab Jahr 3 | T€ |
|---|---|
| AC neu: 80 × 18 kWh/Tag × 0,22 € Marge [Annahme] | 116 |
| Bestand: Auslastung 8 → 12 % | 51 |
| DC: 20 × 100 kWh/Tag × 0,30 € Marge [Annahme, DE-Daten] | 219 |
| Abo: 3.000 Kombikunden × 4,90 € × 12 [Annahme] | 176 |
| Bindung: 240 gehaltene Kunden + 500 Neukunden [Annahme] | 135 |
| Opex: Backend, Wartung, Pacht, Hotline | −240 |
| **Netto** | **≈ 460** |

Anlauf: Jahr 1 250 T€, Jahr 2 400 T€, danach +8 % pro Jahr durch den E-Auto-Hochlauf [Annahme]. Kumuliert sind es 3,4 Mio nach 7 Jahren und 4,0 Mio nach rund **7,9 Jahren**: knapp im 8-Jahres-Rahmen. Ohne Bindungswert wären es über 10 Jahre, mit 30 % Förderung auf DC (LADIN-Nachfolger, nur Upside) rund 7 Jahre.

## Wettbewerbsvorteil
- Wien Energie koppelt Laden nicht an den Stromvertrag (Recherche 06). Helix wäre der erste Wiener Anbieter mit Haushaltspreis-Logik, einer Rechnung und einem Nachtstammplatz.
- Tesla und Lidl sind billiger, aber nicht vor der Haustür. Shell und SMATRICS bedienen Hauptstraßen, Helix das Wohnviertel.
- Übertragbar: zuerst **Graz** (Energie Graz fehlt öffentlicher Raum), dann Linz (Recherche 15).

## Größte Risiken
1. **AC trägt sich allein kaum** (Recherche 13). Der Payback hängt am Bindungseffekt und an den DC-Hubs. Bindung in Welle 1 mit Kontrollgruppe messen.
2. **Wien Energie kontert** mit eigenem Kombitarif (HOME GO existiert bereits).
3. **Partnerflächen-Akquise dauert** Monate.
4. **E-Pkw je Bezirk fehlt**: Proxys bis zur ersten Kalibrierung.
5. **Eichrecht und AFIR**: nur konforme Hardware, Bestand 2027 nachrüsten.
6. **Vielnutzer und Taxis** im Kombitarif: kWh-Deckel, gewerbliche Nutzung ausgeschlossen.
