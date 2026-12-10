# Entscheidungs-Framework: wie Helix Charging Ladestandorte auswählt

Stand 10.12.2026. [Annahme] = Annahme des Teams, sonst Quelle im Repo (`research/`, `data/public/SOURCES.md`).

## Der Grundsatz

Ein gutes Framework beginnt nicht mit den Daten, sondern mit der Strategie:

**Strategie → Ziel → Ausschlüsse → Kriterien → Gewichte → Auswahl → Wirtschaftlichkeit → Prüfung → Pflege**

Jeder Schritt muss sich auf den vorherigen berufen können. Dann kann der CEO jede Entscheidung begründen, und die Netzplanung kann sie jedes Jahr nachrechnen.

## 1. Strategie: wofür wir stehen

*„Helix lädt dort, wo Wien parkt: nachts in der Garage, tagsüber am Flotten-Hub, abgerechnet auf der Stromrechnung.“*

- **Segment:** Wienerinnen und Wiener ohne eigenen Stellplatz (Laternenparker) und E-Flotten (Taxi, Bolt, Carsharing).
- **Versprechen:** Helix-Kunden laden über Nacht in der Garage ihres Wohnhauses oder einer öffentlichen Garage; Flotten laden tagsüber mit reserviertem Slot.
- **Folge fürs Framework:** Wir suchen Orte, an denen unsere Zielgruppe **lange genug parkt**, und wählen die Ladeleistung nach der **Parkdauer**.

## 2. Ziel: eine Zielgröße, eine Nebenbedingung

| | |
|---|---|
| **Zielgröße** | Möglichst viele geladene kWh von Laternenparkern je investiertem Euro |
| **Nebenbedingung** | Payback je Welle höchstens 8 Jahre (Vorstand) |
| **Rahmen** | 500 Punkte, 25 Mio € bis 2030, Netzgrenze je Standort |

Wichtig: Gewinn und Abdeckung sind zwei verschiedene Ziele. Wir trennen sie bewusst:
- **DC = Gewinn.** DC-Standorte werden nur nach Nachfrage und Netz gewählt.
- **AC = Kundenbindung und Abdeckung.** Ein AC-Punkt rechnet sich an keinem Standort allein (ca. 590 € Ertrag pro Jahr bei 8.000 € Investition [Annahme]), er bindet Kunden. Darum zahlt im Betreibermodell der Garageneigentümer die Hardware (Gate 3).

## 3. Harte Ausschlüsse zuerst (ja/nein, kein Score)

Was nicht geht, wird nicht bewertet, sondern aussortiert:

| Ausschluss | Warum | Daten |
|---|---|---|
| Straßenraum | Per Vertrag der Stadt faktisch bei Wien Energie | research/R11 |
| Keine Partnerfläche | Helix baut nur auf Partnerflächen | OSM: öffentliche und Wohnhausgaragen |
| Partner schon gebunden | Handelsketten, Best in Parking, PAYUCA, Sozialbau haben schon einen Ladebetreiber | research/P3, `BLOCKED` in src/model.py |
| Private Garagen, WIPARK | Nicht öffentlich bzw. Wiener Stadtwerke | OSM `access`, `operator` |
| Netzgrenze | Leistung je Standort nicht überschreiten (44/150/600 kW) | grid_capacity.csv (Helix) |
| Brandschutz (DC in Garagen) | Über 22 kW in Garagen nur mit Sprinkler oder Brandmeldeanlage mit Alarm an die Feuerwehr, Lader nahe der Einfahrt (MA 37, Leitfaden Ladeplätze, Pkt. 2.3) | Gate 0, Spalte `brandschutz` in plan_500 |
| Zu nah an anderem neuen Standort | Unter 400 m nur Doppelversorgung | Berechnet |

## 4. Parkdauer bestimmt die Leistung

Die Leistung folgt aus der Parkdauer, nicht aus dem Wunsch nach „schnell“. Ein 150-kW-Lader an einem Ort mit 2 Stunden Parkdauer ist nach 30 Minuten fertig und blockiert dann das teuerste Gerät.

| Parkdauer | Typischer Ort | Leistung | Rolle |
|---|---|---|---|
| unter 30 min | Hauptachse, Taxi-Hub, großer Markt | DC 150 kW | Gewinn |
| 30–60 min | Supermarkt | DC 50 kW oder AC 22 kW | Gewinn und Bindung |
| 1–3 h | Fitnessstudio, Sportplatz, Möbelhaus, Kino | AC 22 kW | Bindung |
| über Nacht | Garage, Supermarkt-Parkplatz nachts | AC 11 kW | Bindung (Kernsegment) |

[Annahme] Parkdauern als Erfahrungswerte; im Pilot mit echten Ladevorgängen messen.

## 5. Kriterien aus der Strategie ableiten

Jedes Kriterium braucht vier Antworten: **Warum (Strategiebezug)? Wie gemessen? Welche Daten mit welcher Lizenz? In welche Richtung (mehr ist besser oder schlechter)?**

| Kriterium | Warum | Messgröße | Daten | Gewicht |
|---|---|---|---|---|
| Laternenparker-Nachfrage | Kernsegment | Einwohner je km² im Bezirk | Stadt Wien 2025, CC BY 4.0 | 30 % |
| Versorgungslücke | Dort laden, wo es fehlt | Öffentliche Ladepunkte im Umkreis 500 m (weniger ist besser) | OSM 2026, ODbL | 25 % |
| E-Auto-Potenzial | Künftige Nachfrage | Private Pkw je km² × E-Anteil 6,1 % | Stadt Wien/Statistik Austria | 20 % |
| Netzkapazität | Ausbaufähigkeit | 44/150/600 kW je Standort | Helix | 15 % |
| Abstand zum Bestand | Keine Doppelversorgung | Entfernung zum nächsten Helix-Standort | Helix | 10 % |
| *Parkdauer-Fit (nächster Schritt)* | *Leistung passt zum Ort* | *Ortstyp → Parkdauer → Leistung (Tabelle 4)* | *OSM-Kategorie* | *Filter* |

Regeln für gute Kriterien:
- **Nicht doppelt zählen.** Einwohnerdichte und „Kundendichte“ messen fast dasselbe, deshalb nur eines.
- **Nur, was messbar ist.** E-Pkw je Bezirk gibt es nicht offen; wir nehmen den Wiener Durchschnitt und sagen das.
- **Kleinste sinnvolle Ebene.** Lücke auf 500 m genau, Nachfrage leider nur je Bezirk (Ausblick: Zählbezirke).

## 6. Gewichte begründen, nicht raten

1. **Rangfolge aus der Strategie:** Was ist für das Segment am wichtigsten? Nachfrage vor Lücke vor Potenzial vor Netz.
2. **Stakeholder abfragen:** CEO (Begründbarkeit), CFO (Wirtschaftlichkeit), Netzplanung (Machbarkeit) geben je 100 Punkte auf die Kriterien; Mittelwert als Start (vereinfachtes AHP).
3. **Offenlegen:** Gewichte stehen in `config/weights.csv`, nicht im Code.
4. **Testen:** Jedes Gewicht ±20 % ändern und schauen, ob die Top-Standorte stabil bleiben. In der Demo live mit Schiebereglern.

## 7. Score und Auswahl

1. **Normieren:** Jedes Kriterium auf 0–1 (Min-Max), Richtung beachten.
2. **Score:** Gewichtete Summe, 0–100. Jeder Wert ist in einer CSV-Zeile nachrechenbar.
3. **Auswahl unter Nebenbedingungen**, in dieser Reihenfolge:
   - DC-Hubs nur bei 600 kW und Parkdauer unter 1 h, nach Score.
   - Batterie-DC in den 44-kW-Innenbezirken.
   - Mindestabdeckung: jeder Bezirk zuerst 8 Punkte, damit der Kombitarif überall gilt [Annahme, einstellbar 0/4/8].
   - Rest nach Score, mindestens 400 m Abstand, bis 500 Punkte erreicht sind.
4. **Wellen:** Nach Rang innerhalb jedes Typs, DC zuerst (bringt das Geld für die nächste Welle).

## 8. Wirtschaftlichkeit je Standorttyp: die Break-even-Regel

Ein Standort kommt nur in eine Welle, wenn er die Mindest-Ladung schaffen kann:

**Break-even kWh pro Punkt und Tag = Investition je Punkt ÷ (Marge je kWh × 365 × 8 Jahre)**

| Typ | Investition je Punkt | Marge je kWh | Break-even |
|---|---|---|---|
| DC 150 kW | 70 T€ + ¼ Netzanschluss = 100 T€ | 0,155 € (ohne KVO) / 0,205 € (mit KVO 5 ct) | **≈ 221 / 171 kWh/Tag** |
| AC 11 kW | 8 T€ | 0,114 € / 0,164 € | **≈ 24 / 17 kWh/Tag** |

Werte aus `config/assumptions.csv` [Annahme], ohne Betriebskosten. Bei 8 % Zeitauslastung schaffen die heutigen Helix-Punkte 17,3 kWh (Wien-Schnitt aller Ladepunkte: 19 %, E-Control 25.02.2026). Deshalb ist AC Kundenbindung, und die Hardware trägt der Garagenpartner.

## 8a. Stage-Gates: Investitionsregel statt Hoffnung

Mit realistischen Wiener Netzkosten (8 ct/kWh, Leistungspreis 83 €/kW/Jahr auf NE7) erreicht Welle 1 ohne Bedingungen keinen Payback in 15 Jahren. Deshalb wird eine Welle erst freigegeben, wenn ihre Gates erfüllt sind. **DC wird nur nach unterschriebenem Ankervertrag gebaut.**

| Gate | Bedingung | Payback Welle 1 (kumuliert) |
|---|---|---|
| 0 Brandschutz | Hub nur in Garagen mit Sprinkler/BMA und Alarm an die Feuerwehr, sonst offenes Oberdeck (MA 37, Pkt. 2.3) | Voraussetzung |
| – | keines erfüllt | > 15 J. |
| 1 Ankervertrag | Take-or-Pay mit Flottenbetreibern mit eigenen Fahrzeugen (Taxi-/Mietwagenunternehmen, Carsharing): Mindest-kWh, Slots im Zeitfenster, Blockiergebühr. Funkzentralen und Bolt sind Vertriebskanal. Blockiergebühr DC 0,10 €/min ab 60 min (Markt: Wien Energie 0,05 ab 3 h, SMATRICS 0,20 ab 61 min) hält die Slots frei. → 200 kWh/Punkt/Tag, Spitze 200 kW | 11,9 J. |
| 2 Flexibler Netzzugang | Leistungspreis −75 % in der flexiblen Zone gegen 2 × 2 h Drosselung am Tag (E-Control, Begutachtungsentwurf SNE-T-V 2027, § 10: Wien NE6 119 statt 476 ct/kW/Monat; Entwurf, frühestens 2027/28) | 10,0 J. |
| 3 Betreibermodell | Bauträger/Garage zahlt die AC-Hardware, Helix betreibt. MA 22 fördert den Bauträger mit bis zu 2.500 € je Wohnanlage + 500 € Wien-Bonus | 9,4 J. |
| 4 KVO-Abnahmevertrag | Erlös aus der THG-Quote (Kraftstoffverordnung) ≥ 4 ct/kWh netto für 3 Jahre; gerechnet 5 ct [Annahme; ladestellenbonus.at 2026: ca. 9 ct netto für Unternehmen] | **7,8 J.** |

- **Auslastung je Standort statt pauschal:** kWh je Punkt = Basis × Ortstyp × Lagefaktor. Ortstyp: öffentliche Garage 1,1 (Helix-Bestand Garage 19,2 vs. 17,3 kWh), Wohnhausgarage 1,0. Lagefaktor (Schalter `loc_effect`): bester Score +x, schwächster −x, im Mittel aller Punkte 1,0, die Gesamtmenge bleibt also gleich. Bei DC folgt nur der Ad-hoc-Anteil der Lage, die Ankermenge ist vertraglich fix. Wirkung auf Welle 1 (die Top-Standorte): ±20 % → 7,6 J., ±30 % → 7,55 J., ±50 % → 7,4 J. Im Basisfall 0, weil der Backtest keinen Zusammenhang zwischen Score und Auslastung zeigt; Welle 1 misst ihn.
- **Konservative AC-Basis:** 12 kWh je Punkt und Tag, der Helix-Bestand schafft heute 17,3. Mit 17,3 → 7,6 J., zusammen mit Lageeffekt ±30 % → 7,35 J.
- **Förderung rechnen wir nicht ein** (eRide-Pauschale im März 2026 ausgeschöpft). Für 2027/28 sind rund 330 Mio € mit Schwerpunkt Ladeinfrastruktur angekündigt [laut foerderzentrum.at/emcaustria, nicht bestätigt]. 30 % auf DC wären Upside: 6,6 J.
- **Blockiergebühr AC:** 0,05 €/min ab 8 h tagsüber, nachts 22–8 Uhr frei (schützt Laternenparker), Deckel 20 €. Erlös klein, Zweck ist Umschlag.
- **Fallback ohne Gate 2:** 9,0 J. → Welle wird nicht freigegeben, bis Gate 2 oder eine Batterie die Spitze senkt. Ohne Gate 2 und 4: 11,3 J.
- **Ankerstrom:** 24 DC × 200 kWh × 60 % = 2.880 kWh/Tag ≈ 64 Taxi-Tagesmengen ≈ 10 % der 655 Wiener E-Taxis (WKO-Taxi-Innung 01/2026). 200 kWh entsprechen 5,6 % Energieauslastung eines 150-kW-Punkts. Planungswert, nicht gemessen.
- **Preis:** Ad hoc Börse + 0,35, Deckel 0,466 netto = 0,56 brutto, also nie teurer als Wien Energie Direct Payment (Schnitt 0,53 brutto). Flotten Börse + 0,23 (Schnitt 0,44 brutto, knapp unter dem Wien-Energie-Taxitarif EXPERT 0,43–0,47 € + 34,90 €/Monat).

## 8b. AFIR: welche Punkte zählen als öffentlich?

Öffentliche Garagen und alle DC-Standorte zählen auch mit Schranke und Parkgebühr (VO (EU) 2023/1804 Art. 2, DG-MOVE-Q&A Q2.13). Wohnhausgaragen zählen nur, wenn die Zufahrt für alle offen ist (Q2.15), z. B. per Kennzeichen oder App. Deshalb weist `plan_500.csv` je Standort `afir_status` aus: **sicher 320 Punkte (260 neu + 60 Bestand), bedingt 180** (Gate „Öffnung Wohnhausgarage“). Die Stromrechnung ist ein Zusatzangebot; ad hoc per QR-Code (AC) bzw. Karte (DC) geht an jedem Punkt (AFIR Art. 5).

## 9. Prüfen: woher wissen wir, dass es stimmt?

| Prüfung | Was | Ergebnis heute |
|---|---|---|
| Plausibilität | Liegen die Top-Standorte dort, wo es dicht und unterversorgt ist? | Ja: Landstraße, Meidling, Rudolfsheim-Fünfhaus, Brigittenau |
| Sensitivität | Gewichte ±20 %, Strompreis ×1,5, kWh 150–250 | In Demo und Business-Case-Folie |
| Rückblick (Backtest) | Erklärt der Score die Auslastung der 30 Helix-Standorte? | **Nein** (Spearman −0,04, p = 0,83, n = 30; kein anderes Merkmal signifikant, research/K_korrelation.md). Nachweisbar wäre erst \|rho\| ≥ 0,36: Die fiktiven Daten belegen oder widerlegen den Score nicht. Deshalb nicht auf Rauschen kalibrieren. `python src/score.py` |
| Robustheit | Bleiben die Top-Standorte, wenn sich die Gewichte ändern? | **Ja:** Gewichte je ±20 % (200 Läufe) → 96 der Top 100 bleiben (5-%-Fall 86); Lücke halbiert → 83 |
| Pilot und Stage-Gate | Welle 1 misst echte kWh je Standort | DC-Ausbau 2028 nur bei ≥ 175 kWh je Punkt und Tag; Gewichte kalibrieren ab ca. 85 gemessenen Standorten (Power 0,8 bei rho 0,3) |
| Betrieb | Laufen die Punkte? | Verfügbarkeit ≥ 97 %, kWh je Punkt und Tag, Erlös je Punkt, Preisanzeige nach AFIR Art. 5; monatliches Dashboard |
| Ausbauregel | Wo die Auslastung hoch ist, wird nachverdichtet | > 25 % Zeit (AC) oder > 250 kWh (DC) → Erweiterung |

## 10. Pflege und Übertragung

- **Jährlich (Netzplanung, ohne Data Science):** Tabellen in `config/` anpassen, `python src/fetch_data.py`, `python src/model.py`. Ab 2028 die angenommenen kWh durch gemessene ersetzen und die Gewichte kalibrieren.
- **Graz und Linz:** Gleicher Code. Getauscht werden Bezirksgrenzen, Netztabelle und Bevölkerung. Partnerliste und Parkdauer-Tabelle bleiben.

## Checkliste: ist das Framework gut?

| Gütekriterium | Erfüllt durch |
|---|---|
| **Zielgerichtet** | Jedes Kriterium hat einen Strategiebezug (Abschnitt 5) |
| **Nachvollziehbar** | Score als gewichtete Summe, alles in CSV |
| **Datenbasiert** | Öffentliche Quellen mit Lizenz, Annahmen markiert |
| **Robust** | Sensitivität ±20 %, Szenarien |
| **Überprüfbar** | Pilot, Stage-Gate, Ausbauregel |
| **Pflegbar** | Zwei Tabellen, drei Befehle |
| **Übertragbar** | Keine Wien-Logik im Code |
