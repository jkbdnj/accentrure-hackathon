# Helix Charging – die ersten 500 Ladepunkte in Wien

Hackathon-Lösung für die (fiktive) Helix Energie AG: Wo sollen Wiens nächste 500 öffentliche Ladepunkte hin?

**Strategie: „Helix lädt dort, wo Wien parkt.“** Nachts AC in Wohnhausgaragen gemeinnütziger Bauträger und in öffentlichen Garagen, tagsüber DC-Hubs mit Flotten-Ankerkunden (Taxifunk, Bolt, Carsharing), abgerechnet auf der Helix-Stromrechnung [Kooperationen angenommen]. Straßenraum und große Handelsketten sind in Wien schon an Wien Energie, SMATRICS EnBW, EVN und andere gebunden und werden deshalb ausgeschlossen (`research/P1`–`P4`).

**Investitionsregel (Stage-Gates):** Mit realistischen Wiener Netzkosten (8 ct/kWh, Leistungspreis 83 €/kW/Jahr) rechnet sich öffentliches Laden nicht von selbst. Welle 1 erreicht 8 Jahre Payback nur, wenn vier Gates erfüllt sind: Ankervertrag je Hub, flexibler Netzzugang, Partner zahlt AC-Hardware, Förderzusage 30 % auf DC. Ohne Gates: über 15 Jahre.

## Starten

```bash
pip install -r requirements.txt
python src/fetch_data.py   # Partnerstandorte + POI (OSM) und Strompreise (Day-Ahead AT) aktualisieren
python src/model.py        # Bewertung, Plan der 500 Punkte, Business Case Welle 1
python src/heatmap.py      # Heatmap 250x250 m ueber Wien (output/heatmap_250m.csv/.geojson)
python src/mapviz.py       # Pitch-Export: output/strategy_map.html + strategy_map.png
streamlit run app.py       # Demo mit Karte (LayerControl: Heatmap, POI, Wellen), Schiebereglern und Live-Strompreis
```

## Aufbau

| Pfad | Inhalt |
|---|---|
| `config/weights.csv` | Kriterien und Gewichte des Bewertungs-Frameworks |
| `config/assumptions.csv` | Alle Annahmen des Business Case, gekennzeichnet mit [Annahme] |
| `src/fetch_data.py` | Holt Partnerflächen + POI-Layer (OSM) und Day-Ahead-Preise |
| `src/model.py` | Standort-Score, Netzfilter, Auswahl, Wellen 2027–2030, Business Case |
| `src/score.py` | Erste Bezirksbewertung (Vorstufe) |
| `src/heatmap.py` | 250x250-m-Raster über Wien: Nachfrage + Wettbewerbs-Weißfläche + Netz je Zelle, Score wie Standortbewertung |
| `src/mapviz.py` | Kartenaufbau (Layer: Heatmap, POI, Wettbewerber, Bestand, Wellen) + Export `strategy_map.html/.png` |
| `app.py` | Streamlit-Demo |
| `data/public/` | Öffentliche Daten mit Quellen und Lizenzen in `SOURCES.md` |
| `entscheidungs_framework.md` | Wie das Entscheidungs-Framework aufgebaut ist und geprüft wird |
| `research/` | Recherche zu Konkurrenz, Preisen, Kooperationen, Kosten, Regulierung; drei Strategieoptionen und Empfehlung |
| `output/` | Ergebnisse: `plan_500.csv`, `sites_ranked.csv`, `district_ranking.csv`, `heatmap_250m.csv/.geojson`, `strategy_map.html/.png` |
| `helix_stations.csv`, `grid_capacity.csv` | Kundendaten der Helix Energie AG (fiktiv) |

## Methode

1. **Kandidaten:** 350 Garagen aus OpenStreetMap (193 öffentliche, 157 Wohnhausgaragen). Ausgeschlossen sind gebundene Partner (Liste `BLOCKED` in `src/model.py`): Spar, Billa, Penny, Hofer, Lidl, IKEA, XXXLutz-Gruppe, OBI, Hornbach, Bauhaus, Best in Parking, WIPARK, PAYUCA, Sozialbau.
2. **Score 0–100 je Standort:** Einwohnerdichte (Laternenparker), private Pkw je km² (E-Auto-Potenzial), öffentliche Ladepunkte im Umkreis von 500 m (Versorgungslücke), Netzkapazität, Abstand zum Helix-Bestand.
3. **Netzfilter:** DC-Hubs (4 × 150 kW) nur bei 600 kW je Standort, gereiht nach Nachfrage ohne Lücken-Malus und mit Ankerkunde, Batterie-DC in den 44-kW-Innenbezirken, Zahl der AC-Punkte durch die Leistung je Standort begrenzt.
4. **Auswahl:** jeder Bezirk mindestens 8 Punkte, Rest nach Score, mindestens 400 m Abstand. 500 Punkte = 60 Bestand + 392 AC + 48 DC (10 Hubs, 4 Batterie-Boxen).
5. **Wellen** 2027–2030 nach Rang; **Business Case Welle 1** mit Stromkosten aus dem stündlichen Day-Ahead-Profil der letzten 12 Monate, Netzentgelt, Leistungspreis, dynamischem Preis (Flotten Börse + 0,22, ad hoc Börse + 0,35, max. 0,50 netto) und den vier **Stage-Gates** (`gate_*` in `config/assumptions.csv`, in der App als Schalter).

6. **Karte/Heatmap:** 250-m-Zellen über Wien mit Score (Einwohnerdichte, Pkw/km², Wettbewerber-Ladepunkte im Umkreis 500 m, Netzkapazität, Abstand zum Helix-Bestand – gleiche Gewichte wie der Standort-Score), dazu Layer für Supermärkte, Garagen, P+R, Bahnhöfe/U-Bahn (OSM), Wettbewerber-Punkte und die geplanten Standorte nach Welle. In der App: Tab **„Übersicht Wien“** zeigt alle POI-Kategorien auf einen Blick; Tab **„Karte & Plan“** hat einen Strategie-Schalter (Gesamtplan / Garagen & Wohnbau / DC-Hubs & Flotten / Supermarkt & Retail), der Karte, POI-Layer und Kandidaten auf die gewählte Strategie filtert, plus Wellen-Schalter. Standalone-Export: `output/strategy_map.html` (interaktiv) und `strategy_map.png` (Folien).

Jährliche Pflege: Tabellen in `config/` anpassen und die Befehle oben ausführen. Für Graz oder Linz Bezirksgrenzen, Netztabelle und Bevölkerungsdaten tauschen.

## Quellen

- Stadt Wien Open Data: Bevölkerung, Pkw-Bestand, Bezirksgrenzen (CC BY 4.0)
- © OpenStreetMap-Mitwirkende: Partnerstandorte, Ladestationen (ODbL)
- aWATTar API, EPEX Spot Day-Ahead Österreich
- Wiener Netze, Systemnutzungsentgelte 2026
- Helix Energie AG, Bestand und Netzkapazität (fiktiv, vom Veranstalter bereitgestellt)
- Recherchequellen mit Links in `research/`

## KI-Nutzung

KI-Assistenten wurden für Recherche (Marktüberblick, Quellen), das Entwerfen von Strategieoptionen und das Programmieren genutzt. Zahlen und Quellen wurden stichprobenartig geprüft; alle Annahmen sind gekennzeichnet.
