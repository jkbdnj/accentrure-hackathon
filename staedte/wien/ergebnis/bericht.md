# Ladeplan Wien

Erzeugt mit `python ladeplan.py rechnen wien` am 10.12.2026 14:45.

## Plan
- Kandidaten bewertet: 350 (garage 193, wohnbau 157)
- Neue Ladepunkte: 440 an 83 Standorten (DC 48, AC 392), dazu 60 im Bestand = 500
- AFIR: sicher öffentlich 260 neue, bedingt 180 (Wohnhausgaragen müssen die Zufahrt öffnen)

| Welle | Standorte | DC | AC |
|---|---|---|---|
| 2027 | 14 | 24 | 40 |
| 2028 | 21 | 8 | 114 |
| 2029 | 25 | 8 | 124 |
| 2030 | 23 | 8 | 114 |

## Business Case Welle 2027
- Capex 3.20 Mio € (6 DC-Hubs, 24 DC, 40 AC)
- Ergebnis im Volllastjahr 364 T€, Marge DC 0.205 / AC 0.164 €/kWh
- Payback mit den Gates aus annahmen.csv: **7.8 J.**

| Gates (kumuliert) | Payback Welle 2027 |
|---|---|
| keine Gates | > 15 J. |
| + Ankervertrag Take-or-Pay mit Flottenbetreibern (Taxi-/Mietwagenunternehmen, Carsharing) | 11.9 J. |
| + Flexibler Netzzugang (E-Control-Entwurf 2027 § 10: -75 % Leistungspreis in der flexiblen Zone) | 9.9 J. |
| + Betreibermodell: Bauträger/Garage zahlt die AC-Hardware, Helix betreibt | 9.4 J. |
| + KVO-Abnahmevertrag (THG-Quote) über 3 Jahre: 5 ct/kWh | 7.8 J. |

## Top 10 Standorte
| Welle | Typ | Name | Bezirk | DC | AC | Score |
|---|---|---|---|---|---|---|
| 2029 | Batterie-DC | Garage Klieberpark | Margareten | 2 | 0 | 60 |
| 2027 | AC | Franzensgarage | Margareten | 0 | 4 | 59 |
| 2027 | AC | APCOA Parking | Margareten | 0 | 4 | 58 |
| 2027 | AC | Wohnhausgarage | Margareten | 0 | 4 | 58 |
| 2027 | AC | Wohnhausgarage | Margareten | 0 | 4 | 56 |
| 2027 | DC-Hub | Garage Wehlistraße | Brigittenau | 4 | 0 | 56 |
| 2027 | AC | Garage | Liesing | 0 | 6 | 56 |
| 2027 | AC | Wohnhausgarage | Liesing | 0 | 6 | 56 |
| 2027 | AC | 100 Parkhaus | Meidling | 0 | 6 | 56 |
| 2028 | DC-Hub | Garage | Meidling | 4 | 0 | 56 |

Dateien: `plan.csv` (alle Standorte mit Welle), `standorte_bewertet.csv` (alle Kandidaten mit Score), `karte.html`.
Alle Annahmen stehen in `annahmen.csv`, die Gewichte in `gewichte.csv`. Beides ändern und neu rechnen.
