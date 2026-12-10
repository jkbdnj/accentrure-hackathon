# Option B: Schnelllade-Hubs für Profis

**Positionierung:** Helix Charging ist Wiens reservierbarer Schnellladeplatz für alle, die vom Fahren leben: in 20 Minuten voll, mit garantiertem Platz und einer Rechnung für die ganze Flotte.

## Zielsegment
Taxis, Uber/Bolt, Carsharing, Liefer- und Handwerkerflotten. Seit 2025 werden in Wien nur E-Taxis neu zugelassen, Anfang 2026 waren erst 655 von 8.175 elektrisch. Nur 535 von rund 3.900 Ladepunkten haben mindestens 50 kW, die Taxi-Innung fordert Reservierung (Recherche 09). Ein E-Taxi lädt etwa 36 kWh am Tag [Annahme].

## Geschäftsmodell und Erlöse
1. **Flottenvertrag:** 0,42 €/kWh brutto mit reserviertem Zeitfenster, dazu 19 €/Monat je Fahrzeug [Annahme]. Das ist das Preisniveau des Wien-Energie-Taxitarifs für DC (0,43), aber mit Platzgarantie.
2. **Ad hoc** nach AFIR: 0,59 €/kWh, unter Shell (0,79) und SMATRICS (ca. 0,75).
3. **AC über Nacht** auf den Hubs und in Depots für Sharing-Autos.
4. **Upside:** Förderung (30-Mio.-Nachfolgeprogramm), Batterie-Erlöse durch Lastspitzenkappung.

## Kooperationen (erdacht)
Rahmenvertrag mit den Taxi-Funkzentralen 40100 und 31300 sowie Uber/Bolt-Flottenpartnern als Ankerkunden. Free2move lädt nachts an Hub-AC-Punkten und elektrifiziert so seine Flotte. Flächen von ÖBB (Meidling, Praterstern), APCOA und Fachmärkten an Ausfallstraßen bei Festpacht. ADS-TEC liefert Batteriespeicher. Danach dasselbe Modell in Graz, dann Linz (Recherche 15).

## Die 500 Punkte: 240 DC, 260 AC

| Typ | Ort | Anzahl | DC | AC |
|---|---|---|---|---|
| Großhub (600 kW Netz + 400 kWh Batterie + PV) | 600-kW-Bezirke, 2 je Bezirk | 16 | 192 | 128 |
| Batterie-Hub (150 kW Netz) | 150-kW-Bezirke | 10 | 40 | 40 |
| City-Box (44 kW + Speicher) | Innenbezirke | 4 | 8 | 0 |
| Depot-AC bei Partnern | Flottendepots | – | 0 | 32 |
| Bestand (umgerüstet) | 30 Standorte | – | 0 | 60 |

**Wellen:** Welle 1 (2027) umfasst 6 Großhubs in den Bezirken 2, 3, 11, 12, 14 und 20 an Hauptachsen und Bahnhöfen (72 DC, 48 AC). Welle 2 (2028–29) bringt 10 weitere Großhubs (120 DC, 80 AC). Welle 3 (2029–30) bringt die Batterie-Hubs, City-Boxen und Depots (48 DC, 72 AC). Regel für die Netzplanung: Der nächste Hub in einem Bezirk wird erst gebaut, wenn die bestehenden mehr als 250 kWh pro DC-Punkt und Tag abgeben.

## Budget 25 Mio. € [Annahme, Stückkosten nach Recherche 08/10]
Großhubs 16,9 Mio. (DC 55 T€/Punkt, Netz 150 T€, Batterie/PV 180 T€). Batterie-Hubs 5,0 Mio., City-Boxen 0,7 Mio., Depot-AC 0,3 Mio., Umrüstung des Bestands 0,1 Mio., Software/Reservierungs-App 0,8 Mio., Reserve 1,2 Mio.

## Bewertungskriterien

| Kriterium | Gewicht | Datenquelle |
|---|---|---|
| Netzkapazität | 25 % | Netzkapazität je Bezirk |
| Verkehrs- und Flottennachfrage | 25 % | Pkw-Bestand je Bezirk; Hauptachsen aus OSM [zu ergänzen] |
| Schnelllade-Lücke | 20 % | OSM-Ladestationen: DC-Punkte je 1.000 Pkw |
| Dichte (Nachtladen Sharing) | 10 % | Einwohner/Dichte je Bezirk |
| Synergie mit Bestand | 10 % | Helix-Stationen |
| E-Pkw-Nähe | 10 % | fehlt; Ersatz: Pkw-Bestand × 6,1 % E-Anteil [Annahme] |

Gewichte werden um ±20 % variiert und ab Welle 1 jährlich mit der Ist-Auslastung kalibriert.

## Business Case Welle 1 [alle Werte Annahme]
- **Capex:** 6,6 Mio. € (72 DC à 55 T€, 6 Netzanschlüsse à 150 T€, 6 × Batterie/PV à 180 T€, 48 AC à 8 T€, Software 0,3 Mio.)
- **Absatz pro DC-Punkt und Tag:** Jahr 1 150 kWh, Jahr 2 250 kWh, ab Jahr 3 300 kWh. Das sind etwa 7 Taxiladungen, rund 16 % Zeitauslastung, zusammen etwa 600 Ankertaxis.
- **Deckungsbeitrag:** 0,22 €/kWh. Netto-Mischpreis 0,40 €, Beschaffung und Netz 0,18 €.
- **Weitere Erlöse:** AC 53 T€/a, Flottengebühren 114 T€/a.
- **Opex:** 550 T€/a (Wartung 2,5 % des Capex, Backend, Pacht, Service).
- **Ergebnis:** EBITDA 0,48 / 1,06 / 1,35 Mio. € in den Jahren 1 bis 3. **Payback nach etwa 5,9 Jahren.**
- **Sensitivität:** Die 8-Jahres-Grenze hält bis etwa 210 kWh pro Punkt und Tag, also rund 5 Ladungen. Darunter muss Welle 2 warten.

## Wettbewerbsvorteil
- **Wien Energie** hat die Fläche, aber vor allem AC und keine Reservierung; der Taxitarif bietet 8 Standplätze mit 11 kW.
- **Tesla** ist billiger, hat aber nur 3 Standorte.
- **Shell, SMATRICS und OMV** zielen auf Privatkunden an Tankstellen und im Handel.

Helix bietet als einziger Anbieter Platzgarantie, eine Flottenrechnung und Depot plus Hub aus einer Hand. Als Energieversorger steuert Helix die Batterien so, dass 600 kW Anschluss bis zu 1,1 MW Spitzenleistung liefern.

## Größte Risiken
1. Taxis elektrifizieren langsamer als erwartet. Gegenmittel: Sharing- und Lieferflotten als zweiter Anker, Wellen an Auslastung koppeln.
2. Wien Energie kopiert die Reservierung oder senkt den DC-Preis. Gegenmittel: SLA-Verträge über 3 bis 5 Jahre.
3. Leistungspreis und Kosten für den Netzanschluss liegen über der Annahme.
4. Flächen an Hauptachsen sind knapp.
5. Batterieanbieter fallen aus (wie FreeWire); nur etablierte Lieferanten.
6. Eichrecht und AFIR: Kartenterminals und geeichte Zähler ab Tag 1.
