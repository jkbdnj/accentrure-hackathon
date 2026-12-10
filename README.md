# Helix Charging – die ersten 500 Ladepunkte in Wien

Hackathon-Lösung für die (fiktive) Helix Energie AG: Wo sollen Wiens nächste 500 öffentliche Ladepunkte hin?

**Strategie:** Laden im Wohnviertel für Wienerinnen und Wiener ohne eigenen Stellplatz, abgerechnet auf der Stromrechnung (Kombitarif für Helix-Haushaltskunden). Gebaut wird auf Partnerflächen (Spar, Billa, Penny, öffentliche Garagen) [Kooperationen angenommen]. Details: `research/00_EMPFEHLUNG.md`.

## Starten

```bash
pip install -r requirements.txt
python src/fetch_data.py   # Partnerstandorte (OSM) und Strompreise (Day-Ahead AT) aktualisieren
python src/model.py        # Bewertung, Plan der 500 Punkte, Business Case Welle 1
streamlit run app.py       # Demo mit Karte, Schiebereglern und Live-Strompreis
```

## Aufbau

| Pfad | Inhalt |
|---|---|
| `config/weights.csv` | Kriterien und Gewichte des Bewertungs-Frameworks |
| `config/assumptions.csv` | Alle Annahmen des Business Case, gekennzeichnet mit [Annahme] |
| `src/fetch_data.py` | Holt Partnerflächen aus OpenStreetMap und Day-Ahead-Preise |
| `src/model.py` | Standort-Score, Netzfilter, Auswahl, Wellen 2027–2030, Business Case |
| `src/score.py` | Erste Bezirksbewertung (Vorstufe) |
| `app.py` | Streamlit-Demo |
| `data/public/` | Öffentliche Daten mit Quellen und Lizenzen in `SOURCES.md` |
| `entscheidungs_framework.md` | Wie das Entscheidungs-Framework aufgebaut ist und geprüft wird |
| `research/` | Recherche zu Konkurrenz, Preisen, Kooperationen, Kosten, Regulierung; drei Strategieoptionen und Empfehlung |
| `output/` | Ergebnisse: `plan_500.csv`, `sites_ranked.csv`, `district_ranking.csv` |
| `helix_stations.csv`, `grid_capacity.csv` | Kundendaten der Helix Energie AG (fiktiv) |

## Methode

1. **Kandidaten:** 939 Partnerflächen aus OpenStreetMap (Spar, Billa, Penny, öffentliche Garagen; ohne WIPARK und private Garagen).
2. **Score 0–100 je Standort:** Einwohnerdichte (Laternenparker), private Pkw je km² (E-Auto-Potenzial), öffentliche Ladepunkte im Umkreis von 500 m (Versorgungslücke), Netzkapazität, Abstand zum Helix-Bestand.
3. **Netzfilter:** DC-Hubs (4 × 150 kW) nur bei 600 kW je Standort, Batterie-DC in den 44-kW-Innenbezirken, Zahl der AC-Punkte durch die Leistung je Standort begrenzt.
4. **Auswahl:** nach Score, neue Standorte mindestens 400 m voneinander entfernt. 500 Punkte = 60 Bestand + 360 AC + 80 DC.
5. **Wellen** 2027–2030 nach Rang; **Business Case Welle 1** mit Stromkosten aus dem stündlichen Day-Ahead-Profil der letzten 12 Monate.

Jährliche Pflege: Tabellen in `config/` anpassen und die drei Befehle oben ausführen. Für Graz oder Linz Bezirksgrenzen, Netztabelle und Bevölkerungsdaten tauschen.

## Quellen

- Stadt Wien Open Data: Bevölkerung, Pkw-Bestand, Bezirksgrenzen (CC BY 4.0)
- © OpenStreetMap-Mitwirkende: Partnerstandorte, Ladestationen (ODbL)
- aWATTar API, EPEX Spot Day-Ahead Österreich
- Helix Energie AG, Bestand und Netzkapazität (fiktiv, vom Veranstalter bereitgestellt)
- Recherchequellen mit Links in `research/`

## KI-Nutzung

KI-Assistenten wurden für Recherche (Marktüberblick, Quellen), das Entwerfen von Strategieoptionen und das Programmieren genutzt. Zahlen und Quellen wurden stichprobenartig geprüft; alle Annahmen sind gekennzeichnet.
