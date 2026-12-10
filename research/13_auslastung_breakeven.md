# 13 – Auslastung und Break-even öffentlicher Ladepunkte (AC vs. DC)

Stand: 10.12.2026. Abgeleitete Rechnungen sind als [Rechnung] markiert, Schätzungen als [Annahme].

## Kernaussagen

1. **AC-Punkte rechnen sich mit reinem Stromverkauf fast nie.** In Deutschland erreichen nur 9 % der 12–25-kW-AC-Ladepunkte den Break-even, wenn die Marge 10 ct/kWh beträgt (Hecht et al. 2022).
2. **DC-Punkte werden pro Punkt etwa 4-mal so oft genutzt.** Im Dezember 2025 kamen AC-Punkte auf 0,63 Ladevorgänge pro Tag, DC/HPC-Punkte auf über 2,5 (Cirrantic/Edison 2026).
3. **Die zeitliche Belegung ist überall niedrig.** In Deutschland waren öffentliche Ladepunkte 2025 im Schnitt zu 12 % gleichzeitig belegt (BDEW 2025, zitiert nach Suchergebnis). Ein DC-Lader braucht laut Atlas Public Policy (USA, 2026) rund 13 % Auslastung für den Break-even.
4. **Die Nutzung konzentriert sich auf wenige Standorte.** 80 % der DC-Ladevorgänge entfallen auf 30 % der Standorte (Cirrantic/Edison 2026). Der Standort entscheidet über die Wirtschaftlichkeit, nicht die Zahl der Punkte.
5. **Was die Auslastung treibt:** Nähe zu Geschäften und Dienstleistungen, die Dichte von E-Autos im Umfeld, Lage an stark befahrenen Straßen, mehrere Anschlüsse pro Standort, Wohngebiete mit vielen Wohnungen ohne eigenen Stellplatz (nachts) und der Preis. Kostenloses Laden erhöht die Nutzung, Bezahlpflicht senkt sie (NREL/OSTI 2023; TR-D 2024/2025; arXiv 2025).

## Zahlen mit Quelle

| Kennzahl | Wert | Quelle |
|---|---|---|
| Ladevorgänge/Tag, AC (DE, Dez. 2025) | 0,63 | Cirrantic für Edison, 2026 |
| Ladevorgänge/Tag, DC/HPC (DE, Dez. 2025) | > 2,5 | ebd. |
| Energie je Ladevorgang AC / DC (>100 kW) | ca. 16–20 kWh / ca. 40 kWh | Hecht et al., iScience 2022 |
| kWh/Tag AC / DC | ca. 11 / ca. 100 | [Rechnung] aus den beiden Zeilen oben |
| kWh/Port/Tag, USA: L2 / DCFC | 5,6 / 13,5 | NREL/OSTI (Daten bis 03/2022) |
| Gleichzeitige Belegung, öffentl. Ladepunkte DE 2025 | 12 % (tagsüber AC knapp 17 %, DC 12 %) | BDEW E-Mobilitätsmonitor, 2025 (nur Suchauszug, PDF nicht lesbar) |
| HPC-Auslastung DE 2025 | von 7,1 auf 9,5 % | Elvah-Report H2/2025, laut Suchauszug |
| Anteil AC-Punkte im Break-even, Marge 10 ct/kWh | 9 % (12–25 kW) | Hecht et al. 2022 |
| Anteil DC 100–200 kW im Break-even, Marge 50 ct/kWh | 58,9 % | ebd. (8 Jahre Laufzeit, 4 % Realzins) |
| DC-Auslastung für Break-even (IRR) | ca. 13 % | Atlas Public Policy, Okt. 2026 (USA) |
| Prognose 2030: kWh/Tag Normal- / HPC-Ladepunkt | 43–49 / ca. 350 (ca. 11 Ladevorgänge) | NOW GmbH, „Ladeinfrastruktur nach 2025/2030“, 2024 |
| Amortisation 120-kW-DC bei 5 / 10 / 15 % Auslastung | 7–8 / 3–4 / 2–2,5 Jahre | Anari (Herstellerblog, Beispielrechnung) |

## Was heißt das für Helix

**Chancen**
- Die heutigen 8 % Auslastung der Helix-AC-Punkte liegen im deutschen Durchschnitt. Das Problem ist das Geschäftsmodell, nicht der Betrieb.
- In den 8 Bezirken mit 600 kW Netzkapazität sind DC-Hubs möglich. Dort liegt der einzige belegte Weg zu 8 Jahren Payback: Hecht rechnet mit 8 Jahren Lebensdauer, und bei hoher Marge ist mehr als die Hälfte der 100–200-kW-Punkte wirtschaftlich.
- AC lässt sich mit Haushaltsstrom bündeln (Kombitarif für die 400.000 Kunden). Ein AC-Punkt muss sich dann nicht allein über den Strompreis tragen, sondern hält Kunden. [Annahme]
- Innenbezirke mit 44 kW: AC-Laternen- und Anwohnerladen in Wohnblöcken mit vielen Wohnungen ohne Stellplatz. Diese Lage treibt die Nachtnutzung (London-Befund).

**Risiken**
- 500 AC-Punkte nach Fläche verteilt wiederholen das deutsche Muster (0,63 Ladevorgänge pro Tag) und verfehlen die 8 Jahre Payback.
- Die Nutzung konzentriert sich stark (80/30). Eine falsche Standortwahl in Welle 1 belastet den Business Case direkt.
- Die Benchmarks stammen aus Deutschland und den USA. Daten für Wien fehlen. [Annahme: Wien liegt nahe am deutschen Stadtniveau]

**Abgrenzung zur Konkurrenz**
- Wer nach Fläche ausbaut, stößt auf AC-Überangebot. Helix sollte nicht über die Zahl der Punkte konkurrieren, sondern über die Standortauswahl (POI, E-Auto-Dichte, Verkehr) und über die Kundenbindung mit dem Tarif. [Annahme]
- Bewertungs-Framework: Die Treiber oben werden als gewichtete Kriterien je Standort verwendet und jährlich mit den gemessenen kWh pro Tag nachgerechnet (für die Netzplanung).

## Quellen

- Hecht, Figgener, Sauer: *Analysis of EV charging station usage and profitability in Germany based on empirical data*, iScience 25(12), 2022. https://pmc.ncbi.nlm.nih.gov/articles/PMC9763839/ – CC BY 4.0
- Edison/Cirrantic: *Charging Radar: 200.000 Ladepunkte geknackt*, 23.02.2026. https://edison.media/verkehr/charging-radar-200-000-ladepunkte-geknackt/25265971/ – Presseartikel, © Edison
- BDEW: *Elektromobilitätsmonitor Ausgabe 7*, 2025. https://www.bdew.de/media/original_images/2025/11/04/251104_bdew-elektromobilitatsmonitor-ausgabe-7.pdf – Verbandspublikation (Zahl nur über Suchauszug geprüft)
- NREL/OSTI: *Public EV Charging Station Utilization in the United States*, 2023. https://www.osti.gov/pages/servlets/purl/1907610 – US-Regierung, gemeinfrei (Zahlen über Suchauszug)
- Atlas Public Policy: *Impacts of EV-Specific Electricity Rates on Charger Economics*, Okt. 2026. https://atlaspolicy.com/wp-content/uploads/2026/10/2026-10-23-Impacts-of-EV-Specific-Electricity-Rates-on-Charger-Economics_reissue.pdf – Studie, © Atlas
- NOW GmbH: *Ladeinfrastruktur nach 2025/2030*, Neuauflage 2024. https://www.now-gmbh.de/wp-content/uploads/2024/06/Studie_Ladeinfrastruktur-2025-2030_Neuauflage-2024.pdf – Bundesgesellschaft (BMDV)
- Standortfaktoren: Transportation Research Part D (2024), https://www.sciencedirect.com/science/article/abs/pii/S1361920924004632 ; TR-D (2025), https://www.sciencedirect.com/science/article/pii/S1361920925004766 ; arXiv 2503.17055 (2025) – Fachartikel, © Elsevier bzw. arXiv-Lizenz
- Anari: *The Real Economics of a DC Fast Charger*, https://www.anariev.com/the-real-economics-of-a-dc-fast-charger-utilization-spread-and-your-break-even-line/ – Herstellerblog, nur als Orientierung
