# K: Erklärt irgendein Standortmerkmal die Helix-Auslastung?

Stand 10.12.2026, 13:15. Skript: Merkmale je Helix-Standort (n = 30, `helix_stations.csv`), Spearman gegen `avg_time_in_use_pct`.

| Merkmal | Ebene | rho | p |
|---|---|---|---|
| Öffentliche Ladepunkte im Umkreis 300 m | Standort | +0,30 | 0,10 |
| Inbetriebnahmejahr | Standort | +0,21 | 0,25 |
| Supermärkte im Umkreis 500 m | Standort | +0,17 | 0,38 |
| Abstand zum Stephansplatz | Standort | +0,16 | 0,39 |
| Öffentliche Ladepunkte 500 m | Standort | +0,14 | 0,47 |
| Einwohnerdichte | Bezirk | +0,06 | 0,77 |
| Pkw je km² | Bezirk | +0,02 | 0,93 |
| Netzkapazität | Bezirk | −0,03 | 0,87 |
| Ladeleistung je Punkt | Standort | −0,04 | 0,84 |
| Parkplätze/Garagen 500 m | Standort | −0,07 | 0,70 |
| **Unser Score (alle 5 Kriterien)** | | **−0,04** | 0,83 |

Ortstyp: Garage 8,9 %, Supermarkt 8,8 %, Straße 7,7 %, Büro 7,3 % (n = 4–14, Unterschiede im Rauschen).

## Befund

- **Kein Merkmal ist signifikant.** Bei 13 getesteten Merkmalen und reinem Zufall liegt das größte |rho| im Median bei 0,36 (Simulation, 2.000 Läufe). Unser bestes Merkmal (0,30) liegt darunter. Die fiktiven Auslastungsdaten verhalten sich wie Rauschen.
- **Mehr Korrelation herstellen hieße überanpassen.** Gewichte auf 30 Punkte zu fitten, würde Rauschen lernen. Das wäre vor der Jury angreifbar („Ihr habt euer Modell auf Zufall kalibriert“).
- **Einziger Hinweis, Richtung beachten:** Mehr öffentliche Ladepunkte in 300 m gehen eher mit *höherer* Auslastung einher, nicht mit niedrigerer. Lader stehen dort, wo Nachfrage ist. Unser Kriterium „Versorgungslücke“ (weniger ist besser) misst also eher Konkurrenz als Nachfrage. Nicht signifikant, aber ein ehrliches Argument, die Lücke niedriger zu gewichten.

## Was wir daraus machen

1. Im Pitch: „Die 30 Bestandsstandorte erklären keine Auslastung, weder mit unserem noch mit einem anderen Merkmal. Deshalb kalibrieren wir nicht auf Rauschen, sondern messen in Welle 1 und rechnen 2028 die Gewichte neu (Stage-Gate).“
2. Validierung über **Plausibilität und Sensitivität** statt Backtest: Top-Standorte stabil bei Gewichten ±20 %.
3. Ausblick: Nachfrage feiner messen (Zählbezirke, Wohnungen ohne Stellplatz, Kurzparkzonen), dann erneut testen.

## Robustheit statt Backtest (gerechnet)

- Gewichte zufällig je ±20 % (200 Läufe): Von den Top 100 Garagen bleiben im Median **96**, im schlechtesten 5-%-Fall **86** gleich.
- Lücken-Gewicht halbiert (25 % → 12,5 %): 83 der Top 100 bleiben. Die Auswahl hängt also nicht an einem einzelnen Gewicht.
