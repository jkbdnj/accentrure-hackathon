# 16 – Methoden der Standortbewertung für Ladeinfrastruktur

Stand: 10.12.2026. Recherche ca. 10 Min., Fokus auf Methoden, die sich jährlich nachrechnen lassen.

## Kernaussagen

1. **In der Forschung ist GIS + AHP der Standard.** Ein Review (IOP 2023) ordnet die Kriterien in vier Gruppen: Umwelt, Geografie, Urbanität, Verkehr. AHP gilt dort als die beliebteste Gewichtungsmethode, weil sie einfach ist. Neuere Arbeiten ergänzen TOPSIS zur Rangbildung, Fuzzy-AHP oder Entropie-Gewichte und machen eine Sensitivitätsanalyse.
2. **Typische Kriterien:** Erreichbarkeit/Verkehr, Nachfrage (Bevölkerungsdichte, Einkommen), Netz (Nähe zu Leitungen oder Netzkapazität), Flächennutzung, Konkurrenz (bestehende Ladepunkte). Islamabad 2026 kommt mit 5 Kriterien aus, Qatar und QGIS-Studie 2025 mit je 14, IET 2023 hat 72 Kandidaten auf 10 reduziert.
3. **In der Praxis wird gerastert.** Das deutsche StandortTOOL (NOW/Nationale Leitstelle) bildet den Bedarf auf 500 × 500 m Zellen ab und zieht die schon gedeckte Nachfrage durch bestehende Ladepunkte ab. Es ersetzt laut Betreiber aber keine Mikrostandortplanung. Eine Kommune im Leitfaden 2025 arbeitet mit 200 × 200 m: Eine zweite Säule pro Kachel wird genehmigt, wenn die Nutzungsdaten den Bedarf zeigen.
4. **Validierung:** POI allein erklären die Auslastung schlecht. Albany: R² 0,87 mit Verkehr und EV-Dichte, nur 0,43 mit POI allein (arXiv 2108.07772). Nanjing: R² 0,65–0,73 mit POI, 0,89–0,91 mit Transaktionen benachbarter Stationen (Energies 2026). Echte Auslastungsdaten sind daher der beste Prüfstein.
5. **Die Stadt Wien nennt selbst ihre Kriterien:** Lage (Öffi-Anbindung, Nähe zu Einkaufszentren, Erreichbarkeit), Frequenz, Auslastung, Netzanschluss und Wirtschaftlichkeit (wien.gv.at, Stand 2026).

## Zahlen mit Quelle

| Zahl | Quelle |
|---|---|
| ca. 1.200 öffentliche Normalladepunkte (≤ 22 kW) in Wien, Anfang 2026 | wien.gv.at/verkehr/ausbau-e-ladestationen (2026) |
| +1.000 öffentliche Ladepunkte geplant ab 2026 | ebd. |
| ca. 4.030 öffentliche + halböffentliche Ladepunkte | ebd. |
| 42 Schnellladepunkte auf öffentlichem Grund, 5 Ladeparks (150 kW bzw. 400 kW) | ebd. |
| StandortTOOL-Raster 500 × 500 m | ivv-aachen.de; photovoltaik.eu (ca. 2024) |
| Statistik-Austria-Raster: 100 m bis 10 km (LAEA); Geometrie gratis; Attributpaket Bevölkerung 250 m 5.767,60 (Preisliste 01.07.2026) | data.statistik.gv.at OGDEXT_RASTER_1; statistik.at Preisliste |
| AHP-Sensitivität: Gewichte ±10 % bis ±25 % variiert | MDPI IJGI 15/9/412 (Islamabad, 2026) |

## Vorschlag für ein nachrechenbares Framework für Helix [Annahme]

- **Raster:** 250 m LAEA (Statistik Austria). Bevölkerung aus dem 100 m INSPIRE-Layer zu 250 m aggregieren; ob dieser Layer gratis ist, muss noch geprüft werden.
- **Score je Zelle = Σ wᵢ · normierter Indikatorᵢ**, mit 5–6 Kriterien: Wohndichte ohne Garage (Nachfrage Laternenparker), POI mit 1–3 h Verweildauer (Handel, Freizeit), Verkehrsfrequenz, Abstand zum nächsten bestehenden Ladepunkt (Konkurrenz/Lücke) und Netzklasse je Bezirk (44 / 150 / 600 kW) als harte Restriktion (Ausschluss), nicht als Gewicht.
- **Gewichte** per AHP-Workshop mit Netzplanung, CEO und CFO, Konsistenzquote < 0,1 (übliche AHP-Regel). Dazu ±20 % Sensitivität, die zeigt, welche Zellen in jedem Szenario oben bleiben.
- **Jährlicher Zyklus:** Open-Data-Layer neu laden, Score neu rechnen, mit der Ist-Auslastung der eigenen Punkte kalibrieren (Regression der Auslastung auf die Kriterien) und Gewichte anpassen. Für Ingenieure ist das eine Tabelle mit Formeln, keine Black Box.
- **Übertragbarkeit:** Dieselben Datentypen gibt es bundesweit (Statistik-Austria-Raster, OSM). Damit lässt sich das Framework für Graz und Linz wiederverwenden.

## Was heißt das für Helix?

- **Chancen:** Als Energieversorger hat Helix eigene Netz- und Kundendaten (z. B. Haushalte ohne Wallbox), die Konkurrenten fehlen [Annahme]. Ein transparenter Score lässt sich vor Netzplanung und Bezirken begründen.
- **Risiken:** Wien baut selbst +1.000 Punkte aus. Ein reiner Lückenfüller-Score kann mit städtischen Standorten kollidieren. Deshalb den ELADESTELLEOGD-Layer jedes Jahr als Konkurrenzlayer einspielen. POI-Gewichte nicht überschätzen (Validierungsbefunde oben).
- **Abgrenzung:** Wien Energie und die Stadt planen nach Frequenz und Netz. Helix kann sich über ein offen dokumentiertes, jährlich auditierbares Modell und ein klares Zielsegment profilieren (z. B. Laternenparker im eigenen Kundenstamm) [Annahme].

## Quellen (Herausgeber, Lizenz)

- Stadt Wien, „Ladestationen für E-Autos – Standorte und Ausbau“, https://www.wien.gv.at/verkehr/ausbau-e-ladestationen (2026); Webseite, © Stadt Wien
- Stadt Wien OGD, WFS-Layer `ogdwien:ELADESTELLEOGD`, https://data.wien.gv.at/daten/geo?service=WFS&request=GetFeature&version=1.1.0&typeName=ogdwien:ELADESTELLEOGD&srsName=EPSG:4326&outputFormat=csv; CC BY 4.0, Namensnennung „Datenquelle: Stadt Wien – data.wien.gv.at“ (einzelne Datensätze ggf. CC BY-NC, prüfen)
- Statistik Austria, Regionalstatistische Rastereinheiten, https://data.statistik.gv.at/web/meta.jsp?dataset=OGDEXT_RASTER_1; OGD (CC BY 4.0) für die Geometrie; Attribute kostenpflichtig: https://www.statistik.at/fileadmin/pages/454/RegionalstatistischeRasterDatenPreise.pdf (01.07.2026)
- OpenStreetMap (POI, Parkplätze, Straßen); ODbL
- NOW GmbH / Nationale Leitstelle Ladeinfrastruktur, StandortTOOL, https://www.ivv-aachen.de/news/detail/standorttool-fuer-den-ladeinfrastrukturausbau-in-deutschland ; Leitfaden Kommunen 2025: https://nationale-leitstelle.de/wp-content/uploads/2025/09/Aktualisierung-Leitfaden-Ladeinfrastruktur-Kommunen_web.pdf
- Review GIS-MCDM (AHP/FAHP/TOPSIS), IOP Conf. Ser. EES 1274 (2023), https://iopscience.iop.org/article/10.1088/1755-1315/1274/1/012019 ; CC BY
- QGIS+AHP+TOPSIS, ScienceDirect 2025, https://www.sciencedirect.com/science/article/pii/S2772370425000574
- Islamabad GIS-MCDM, MDPI IJGI 2026, https://www.mdpi.com/2220-9964/15/9/412 ; CC BY
- Qatar GIS-AHP-Sensitivität, MDPI IJGI, https://www.mdpi.com/2220-9964/15/2/54 ; CC BY
- Deep-RL-Platzierung Albany, arXiv 2108.07772, https://arxiv.org/pdf/2108.07772
- Nachfrage neuer Stationen Nanjing, Energies 19(2):378 (2026), https://www.mdpi.com/1996-1073/19/2/378 ; CC BY
