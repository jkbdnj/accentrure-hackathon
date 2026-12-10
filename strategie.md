# Strategie (Entwurf für Checkpoint 1, 10:45)

Stand 10.12.2026. Alle Zahlen mit **[A]** sind Annahmen und müssen beim Kunden oder einer öffentlichen Quelle geprüft werden.

## Zielsegment
**Wienerinnen und Wiener ohne eigenen Stellplatz** (Laternenparker in Mehrparteienhäusern), die ein E-Auto haben oder in den nächsten Jahren kaufen. Sie können nicht zu Hause laden, also entscheidet der öffentliche Ladepunkt in Gehweite, ob sie umsteigen.

## Geschäftsmodell
**„Dein Helix-Strom, auch an der Straße“:** Helix betreibt AC-Ladepunkte (11/22 kW) in Wohnvierteln, über Nacht und tagsüber bei Partnern (Supermarkt, Garage). Helix-Stromkunden laden zu einem Tarif, der an ihren Haushaltsvertrag gebunden ist.

Warum Helix: 400.000 Haushalte sind schon Kunden. Ein eigener Ladetarif bindet diese Kunden und macht aus dem Netzbetreiber einen Mobilitätsanbieter. Das kann kein Fremd-Ladebetreiber.

## Warum dieses Segment zu den Daten passt
- Fünf Innenbezirke (1, 5–8) erlauben nur 44 kW pro Standort. Das reicht für 2–4 AC-Punkte, aber für keinen Schnelllader. Damit sind die Netzgrenzen kein Hindernis, sondern passen zum Segment.
- Die heutige Auslastung liegt bei 8 %. Der Hebel ist also die Standortwahl (Nachfrage in Gehweite), nicht mehr Leistung pro Punkt.

## Was die Strategie fürs Framework bedeutet
Ein Standort ist gut, wenn **viele Menschen ohne Stellplatz in der Nähe wohnen, es wenige Ladepunkte gibt und das Netz die geplanten Punkte trägt.**

| Kriterium | Messgröße | Quelle | Gewicht [A] |
|---|---|---|---|
| Nachfrage | E-Pkw bzw. Pkw je Bezirk, Bevölkerungsdichte | Statistik Austria, Stadt Wien | 35 % |
| Versorgungslücke | E-Autos bzw. Einwohner je vorhandenem öffentlichen Ladepunkt | OSM / E-Control, Helix-Register | 30 % |
| Kein privater Stellplatz | Anteil Mehrparteienhäuser, Kurzparkzone | Stadt Wien | 20 % |
| Netz | max. kW pro Standort (harte Grenze, plus Bonus für Reserve) | Helix grid_capacity.csv | 15 % + Grenze |

Prüfung: Wir testen das Ranking gegen Helix' eigene 30 Standorte (hat ein Standort mit hohem Score auch eine hohe Auslastung?) und rechnen mit anderen Gewichten nach (Sensitivität).

## Wirtschaftlichkeit, grob
- Helix-Daten: 2,16 kWh pro Tag je Prozentpunkt Auslastung. Bei 8 % sind das rund 17 kWh pro Tag und Punkt, etwa 6.300 kWh im Jahr.
- Marge [A] 0,20 €/kWh → ca. 1.260 € im Jahr je Punkt. Bei Investition [A] 8.000 € je AC-Punkt sind das ohne Betriebskosten rund 6 Jahre, mit Betriebskosten über 8 Jahre.
- **Kernaussage:** Die Wellen müssen auf eine Mindestauslastung kommen (Break-even-Auslastung ausrechnen, sobald der Kunde Kosten und Preise nennt). Das Framework sucht genau diese Standorte.
- Budget-Check: 25 Mio. € für 500 Punkte sind 50.000 € pro Punkt. Für reines AC ist das viel Spielraum, also Rest für Netzanschlüsse und einige DC-Hubs in Bezirken mit hoher Kapazität [A, mit Kunde klären].

## Wellen (Vorschlag)
- Welle 1 (2027): 100–150 Punkte in den Bezirken mit dem höchsten Score, vor allem dort, wo Helix noch gar nicht ist (11, 13, 17, 23 prüfen).
- Welle 2–3 (2028–2030): Rest, jedes Jahr mit neuen Daten neu gerechnet. Das Netzplanungsteam ändert dafür nur Eingabetabellen und Gewichte.

## Graz und Linz
Gleiches Framework, andere Eingabetabellen (Bezirke, Netz, Kfz-Bestand). Keine Wien-spezifische Logik im Code.
