# Synthese: Helix „lädt dort, wo Wien parkt“

## 1. Gesamturteil

1. Die Strategie bleibt die beste der geprüften Varianten. Keine Gegenprüfung hat eine Alternative gefunden, die uns in mehreren Jury-Kriterien schlägt.
2. Die stärkste Alternative heißt „Wien Energie macht es selbst“. Wien Energie hat für jeden unserer Bausteine schon ein Produkt: das Tanke-Komplettpaket für Wohnbaugaragen, den Taxi-Tarif Tanke kWh EXPERT, 1.000 weitere Ladestellen und 10 HPC-Parks (Stadt Wien, 19.02.2026). Exklusive Lösungen auf Privatgrund bietet Wien Energie ebenfalls an (ecarandbike.com, 09.12.2026).
3. Unser Vorsprung ist deshalb ein Wettlauf, kein freies Feld. Er beruht auf drei Dingen:
   - halböffentliche Garagenpunkte für Anrainer
   - Laden zusätzlich abrechenbar über die Helix-Stromrechnung
   - Take-or-Pay-Verträge mit Flottenbetreibern
4. Die reine Flotten-Strategie fällt weg. Sie bräuchte rund 600 der 655 Wiener E-Taxis (research/00_EMPFEHLUNG.md).
5. Asset-light gewinnt auch nicht. AC macht nur ca. 12 % des Capex von Welle 1 aus. Und Stadtwerke Stuttgart, das zitierte Gegenbeispiel, baut seine Ladepunkte selbst und kauft nur die Software zu (electrive 30.07.2026). Das ist ein Beleg für unser Modell.
6. Schwach sind nicht die Strategie, sondern drei Stellen in der Umsetzung:
   - Alle 10 DC-Hubs stehen in Garagen. Laut MA-37-Richtlinie (Punkt 2.3) sind dort über 22 kW nur mit automatischer Lösch- oder Brandmeldeanlage mit Alarm an die Feuerwehr erlaubt.
   - 152 bis ca. 180 der 500 Punkte zählen nach AFIR nur dann als öffentlich, wenn die Garage für alle geöffnet wird.
   - Unser Ad-hoc-Preis liegt im Schnitt bei 0,547 € brutto und in 56,5 % der Tagstunden über Wien Energie (0,56 €).
7. Zur Frage nach mehr Korrelation: Ehrlich herstellen lässt sie sich nicht. Die Auslastungsdaten sind fiktiv und verhalten sich wie Rauschen (n = 30). Gewichte so lange zu verschieben, bis die Korrelation steigt, wäre Überanpassung. Machbar sind eine feinere Datenbasis und eine offen benannte Teststärke.
8. Fazit: Strategie halten. Die freien 2 Stunden gehen in Absicherung (Brandschutz, AFIR, Preis), in eine belegte Gate-Logik und in eine bessere Pitch-Struktur.

## 2. Top 10 für die nächsten 2 Stunden (Jury-Punkte pro Minute)

**Wichtig vorab:** Die Maßnahmen 5, 6 und 7 ändern das Modell. Sie sollten in einem Durchgang eingebaut werden, danach `src/model.py` einmal neu laufen. Ins Deck kommen nur die Zahlen, die das Modell dann ausgibt. Die Payback-Werte unten stammen aus getrennten Läufen der Prüfer und lassen sich nicht addieren. Vorher den Stand committen. Deck-Freeze ca. 15:20.

| # | Maßnahme | Was sich ändert | Aufwand | Quelle |
|---|---|---|---|---|
| 1 | **Backtest-Zahl vereinheitlichen und Teststärke dazuschreiben.** Statt „−0,22, n = 19“ steht dann „−0,04, p = 0,83, n = 30“, mit dem Satz: „Erst ab \|rho\| ≥ 0,36 nachweisbar, die Power für rho = 0,3 liegt bei ca. 0,35. Belegen oder widerlegen lässt sich der Score damit nicht.“ Außerdem `src/score.py` reparieren: Es bricht mit KeyError `s_density` ab, die Zahl lässt sich derzeit also nicht nachrechnen. | Framework Abschnitt 9, Framework-Folie, Q&A | 10–20 min | research/K_korrelation.md; Fisher-z [eigene Rechnung] |
| 2 | **Gate 2 amtlich belegen.** Die Blog-Quelle fällt weg. Neu: E-Control, Begutachtungsentwurf SNE-T-V 2027, § 10. In Wien kostet der Leistungspreis für die flexible Zone auf NE6 119 statt 476 ct/kW pro Monat, also −75 %, bei 2 × 2 h Drosselung am Tag. Ehrlich dazuschreiben: gilt nur für die flexible Zone, ist ein Entwurf und greift frühestens 2027/28. | Gate-Folie, Fußnote, Pitch-Satz | 10 min | e-control.at/documents/d/guest/snt-v-2027-begutachtungsentwurf-pdf |
| 3 | **Brandschutz-Gate für die Hubs.** Neue Bedingung: Hub nur in Garagen mit Sprinkler- oder Brandmeldeanlage samt Alarm an die Feuerwehr, Lader nahe der Ein- und Ausfahrt bzw. im 1. Geschoß. Als Ausweichlösung das oberste offene Parkdeck. Dazu die Hub-Spalte „BMA prüfen“ und eine Zeile im Risiko-Register. | Framework (Gate 0), Hub-Tabelle, Risikofolie | 15 min | MA 37, Leitfaden Ladeplätze, Punkt 2.3 (2023), wien.gv.at/pdf/ma37/leitfaden-ladeplaetze-efahrzeuge.pdf |
| 4 | **Pitch nach SCQA aufbauen, Antwort zuerst.** Folie 1 zeigt die Gate-Regel („Freigabe je Welle, DC erst nach unterschriebenem Ankervertrag“), nicht „8,0 J.“. Der Business Case wird zum Wasserfall: >15 → 11,9 → 9,9 → 9,4 → 8,0. Dazu eine Fallback-Zeile ohne Gate 2 und 4. In der Demo die Gates in derselben Reihenfolge einschalten. | Deck Folie 1–2, BC-Folie, Demo-Skript | 25 min | Minto, Pyramid Principle; README-Zahlen |
| 5 | **Preis korrigieren.** `dc_cap_net` von 0,50 auf 0,466 netto setzen (= 0,56 brutto) und `anchor_markup` von 0,22 auf 0,23–0,24 anheben. Payback dann 8,03 bzw. 7,84 J. Danach stimmt der Satz „ad hoc nie teurer als Wien Energie“. Den Deckel allein zu senken reicht nicht: Dann steigt der Payback auf 8,23 J. Der Flottenpreis bleibt unter dem Wien-Energie-Taxitarif (0,43–0,47 brutto), wenn auch knapp. | assumptions.csv, Demo-Slider, Preisfolie | 15 min + Neulauf | Eigene Rechnung des Prüfers mit model.py und aWATTar-Daten; wienenergie.at Tanke-Tarife |
| 6 | **Gate 4 neu fassen: KVO-Erlös statt 30 % Förderung.** Neuer Parameter `thg_credit_eur_kwh = 0,05` [Annahme], wird auf die Marge von AC und DC aufgeschlagen. Gate 4 heißt dann „KVO-Abnahmevertrag ≥ 4 ct/kWh netto für 3 Jahre“. Im Basisfall wird Förderung mit 0 gerechnet, die Pauschale und 30–60 % stehen nur als Upside da. Gates 1–3 plus KVO 5 ct ergeben 7,65 J. | model.py, Gate-Tabelle, Demo-Regler | 20–25 min | ladestellenbonus.at 2026; KPC-Leitfaden eRide 2025 |
| 7 | **AFIR-Status pro Standort.** Neue Spalte `afir_status` (sicher/bedingt) in plan_500 und ein Zähler in der Demo: „AFIR-sicher ca. 320–348 von 500, bedingt 152–180“. Dazu das Gate „Öffnung Wohnhausgarage“ (Zufahrt per Kennzeichen oder App für alle). Pitch-Satz: „Die Stromrechnung ist ein Zusatzangebot. Ad hoc per QR (AC) bzw. Karte (DC) geht an jedem Punkt.“ | plan_500, Demo, Gate-Folie, Pitch | 30–35 min | VO (EU) 2023/1804 Art. 2 und 5; DG-MOVE-Q&A Q2.13–2.16, Q5.11 |
| 8 | **Wettbewerbsfolie „Wien Energie hat / Helix bietet zusätzlich“.** Inhalt: Wien Energie mit Komplettpaket (privat), EXPERT-Tarif, 1.000 Ladestellen und 10 HPC-Parks; Electra mit Rabatt für Uber-Taxis (seit 09.06.2026); PAYUCA+VERBUND als reines Mieter-Abo. Helix dagegen: halböffentlich, DC-Hub, Abrechnung auf der Stromrechnung möglich, Take-or-Pay für Flotten. Ohne Preisvorteil-Behauptung und ohne Reservierung als USP. | Deck, Pitch, Q&A | 20 min | Stadt Wien 19.02.2026; ecarandbike 09.12.2026; automotive.at 06/2026; OTS 13.05.2024 |
| 9 | **Gate 1 schärfen und Kennzahl „Vertragstaxis“.** Die Mengenzusage kommt von Flottenbetreibern mit eigenen Fahrzeugen (Taxi- und Mietwagenunternehmen, Carsharing). Funkzentralen und Bolt sind nur Vertriebskanal. Gate 1 bekommt Vertragsbausteine: Take-or-Pay in kWh, Slots im Zeitfenster, Blockiergebühr. Kennzahl: 24 × 200 × 0,6 = 2.880 kWh Ankerstrom am Tag, das sind ca. 64 Taxi-Tagesmengen bzw. ca. 10 % der 655 E-Taxis (90–120 Fahrzeuge [Annahme]). Plausibilisierung: 200 kWh entsprechen 5,6 % Energieauslastung, Wien-Schnitt aller Ladepunkte 19 %. Belegt wird das als „Planungswert, nicht gemessen“, nicht als „konservativ“. | Framework, Demo-Kachel, BC-Folie | 20 min | WKO-Taxi-Innung 01/2026; E-Control 25.02.2026; Klimafonds eTaxi Austria 05/2025 (11 kW zu langsam, ≥ 50 kW nötig) |
| 10 | **Folie „Robust statt kalibriert“, optional Zählbezirk-Dichte.** Bei ±20 % auf die Gewichte bleiben im Median 96 der Top-100-Standorte gleich, im 5-%-Fall 86, bei halbiertem Lücken-Gewicht 83. Dazu die Überlappung mit Gleichgewichtung und eine lernende Ausrollung (Kalibrierung ab ca. 85 gemessenen Standorten). Optional, falls Zeit bleibt (ca. 40 min, Abbruch bis spätestens 15:20): Bezirksdichte durch Zählbezirk-Dichte ersetzen (250 statt 23 Einheiten). Begründung ist die feinere Auflösung, nicht die Korrelation (+0,35, p = 0,058, nicht signifikant). Ehrlichste Antwort auf die Korrelationsfrage. | Methodikfolie, model.py (optional), Karte | 20 min (+40) | K_korrelation.md; MA 23 OGD-CSV und WFS ZAEHLBEZIRKOGD (CC BY 4.0, Stadt Wien – data.wien.gv.at) |

**Nicht machen** (von den Prüfern widerlegt oder zu riskant):
- Gewichte anhand des Backtests umbauen, die Lücke auf 15 % senken oder einen VCÖ-E-Anteil-Faktor einbauen (korreliert eher negativ, ca. −0,4).
- AUC-Rasterprüfung (Bezirkskonstanz macht sie fast trivial) und Validierung gegen die Ladepunktdichte (zirkulär).
- DC-Konkurrenz-Malus, Batterie-Schalter, BLOCKED-Liste je Stadt, Doppelnutzungsschalter.
- Pflichtfilter mit Leerstands-Anteil, 6-kWh-Sensitivität (das Helix-Ist liegt bei 17,3 kWh), SWM-Abo oder exklusive Quartiersplätze (nicht öffentlich).

## 3. Zahlen, die wir korrigieren müssen

| Alt | Neu | Quelle |
|---|---|---|
| Backtest Spearman −0,22, n = 19 | −0,04, p = 0,83, n = 30 | research/K_korrelation.md |
| Robustheit „Lücke 15 % → 83“ | 83 gilt für 12,5 % (halbiertes Gewicht) | K_korrelation.md |
| Kalibrierung ab n ≥ 60 | ab ca. 85 Standorten (Power 0,8 bei rho 0,3) | eigene Rechnung des Prüfers |
| Ad-hoc-Deckel 0,50 netto „günstiger als Wien Energie“ | 0,60 brutto, Schnitt 0,547 brutto, in 56,5 % der Tagstunden über 0,56 | model.py + aWATTar [Rechnung]; wienenergie.at |
| Flottenrabatt 35–40 % | ca. 28–30 % gegenüber ad hoc; gegenüber Wien-Energie-Taxitarif nur ca. 5–15 % günstiger | eigene Rechnung, DA 0,08–0,12 [Annahme]; WE B2B-Broschüre 12/2024 |
| EXPERT-Grundgebühr 29 €/Monat | 34,90 €/Monat | WE-Preisblatt ab 01.10.2025 |
| Wien Energie PRO 0,36 als Preisboden | PRO kostet 29,90 €/Monat Grundgebühr; fairer Vergleich ist GO mit 0,43 €/kWh | Preisblatt Tanke kWh 01.10.2026 |
| „2.500 Wien-Energie-Ladepunkte, 40 kWh/Punkt/Tag“ | 2.500 Ladestellen; ca. 20 kWh/Ladepunkt/Tag [Annahme: 2 LP je Ladestelle] | OTS Wien Energie 11.01.2026 |
| „3.000 Wien-Energie-Punkte in Wien“ | inklusive ca. 500 ella-Punkte außerhalb Wiens; Wien gesamt ca. 4.030 öffentliche LP, davon ca. 2/3 Wien Energie | OTS 06.11.2026; electrive 20.02.2026 |
| 250-m-Abstandsziel bis 2028 | kein Zieljahr genannt | Stadt Wien 19.02.2026 |
| Leistungspreis 83 €/kW/a für Hubs | 83 = NE7 2026. NE6 2026: 59,52; Entwurf 2027 NE6: 57,12; NE5: 53,16. Netzebene offen, als Sensitivität führen | Wiener Netze Preisblatt 2026; E-Control-Entwurf § 5 |
| Gate 2 „−75 % auf den Leistungspreis“ | −75 % nur für die flexible Zone; bei fixer Zone von 50 % wirkt der Rabatt nur zu ca. 37,5 % [Annahme] | E-Control-Entwurf § 10 |
| Netzanschluss-Rabatt −75 % | −25 %, nur in Einspeiserichtung, nicht für Ladestationen | E-Control-Entwurf § 12 Abs. 3 |
| Netzanschluss 120 TEUR (Forumswert) | NE7: 235,47 €/kW × 300 kW + 18.700 € Pauschale ≈ 89 TEUR plus Verkabelung; mit neuem Trafo 200–250 TEUR [Annahme]; Payback 7,7–9,1 J. | Wiener Netze Stromnetzbedingungen 2026 |
| Ankerstrom 4.800 kWh/Tag, 16 % der E-Taxis | 2.880 kWh/Tag (anchor_share 0,6), ca. 64 Taxi-Tagesmengen ≈ 10 % | assumptions.csv; WKO 01/2026 |
| „DC-Annahme = 10× die heutige Auslastung“ | 200 kWh = 5,6 % Energieauslastung (160 kWh = 4,4 %) | Rechnung 150 kW × 24 h |
| AC-Marge 0,17 €/kWh | 0,114 €/kWh (0,366 − 0,222 − 0,03) | model.py |
| Wohnhausgaragen 26 Standorte | 29 Standorte / 152 AC, dazu evtl. 5 Firmen- und Institutsgaragen / 28 AC | output/plan_500.csv |
| KVO 10,8 ct, MID-Zähler nötig | 10,8 ct brutto gilt für Private; Unternehmen ca. 9 ct netto; nötig ist eine EVSE-ID, kein MID | ladestellenbonus.at 2026 |
| Förderung 30 % auf DC (Gate 4) | Basis 0; die eRide-Pauschale (13 T€) war im März 2026 ausgeschöpft; 30 % ergeben 8,02 J. | KPC 2025; emcaustria 2026 |
| Oslo „87.000 Garagenpunkte“ | 87.000 private, geförderte Punkte in Wohnanlagen, nicht öffentlich | Klimaoslo 2025 |
| Electra „exklusiv“ mit Uber | Uber hat in AT einen Ladepartner (Electra), Exklusivität ist nicht belegt | automotive.at 09.06.2026 |
| Helix-Auslastung 8 % ohne Bezug | 8 % Zeitauslastung; Wien-Schnitt aller LP inkl. DC 19 %; Helix-AC-Ist 17,3 kWh/LP/Tag (fiktive Daten), die Annahme 12 kWh ist damit konservativ | E-Control 25.02.2026 Folie 9; helix_stations.csv |
| Budget „wir brauchen weniger als die Hälfte“ | ca. 8,7 Mio € sind nur Hardware und Netzanschluss; ohne Opex, Betriebsverluste und Kosten der Folgewellen. Den Rest als Reserve rahmen | assumptions.csv [Rechnung] |

## 4. Die 8 wahrscheinlichsten Jury-Fragen

1. **„Macht Wien Energie das nicht schon?“**
   Teilweise. Wien Energie hat private Wohnbau-Punkte, einen Taxi-Tarif und baut im Straßenraum. Der öffentliche Raum ist laut Wien Energie „für alle da“, Exklusivität gibt es dort nur auf Privatgrund (09.12.2026). Genau dort sind wir mit halböffentlichen Garagen, Flotten-Take-or-Pay und dem Kombitarif schneller. Ein Preisvorteil ist nicht unser Argument.
2. **„Zählen Garagenpunkte überhaupt als öffentlich?“**
   Öffentliche Garagen und alle Hubs ja, auch mit Parkgebühr und Schranke (AFIR-Q&A Q2.13). Wohnhausgaragen zählen nur mit Öffnung für alle (Q2.15). Deshalb weisen wir aus: AFIR-sicher ca. 320–348 Punkte, bedingt 152–180. Die Öffnung ist ein eigenes Gate.
3. **„Sind 200 kWh pro Punkt und Tag realistisch, und wer unterschreibt?“**
   200 kWh entsprechen 5,6 % Energieauslastung. Zum Vergleich: Wien liegt im Schnitt bei 19 % Belegung über alle Punkte, EnBW bei ca. 5,6 Ladevorgängen pro Punkt und Tag (ChargePointRadar 2026). Gebraucht werden ca. 64 Taxi-Tagesmengen, also ca. 10 % der 655 E-Taxis. Unterschreiben sollen Flottenbetreiber mit eigenen Fahrzeugen, nicht Funkzentralen. Der Wert ist ein Planungswert, nicht gemessen.
4. **„Was, wenn Flex-Netz und Förderung nicht kommen?“**
   Förderung rechnen wir gar nicht ein. Stattdessen gibt es einen KVO-Erlös pro kWh mit Abnahmevertrag (≥ 4 ct). Ohne Gate 2 liegt der Payback bei KVO 5 ct bei ca. 8,8 J. Dann wird die Welle nicht gebaut. DC entsteht nur mit Ankervertrag.
5. **„Euer Score erklärt die Auslastung nicht. Warum vertrauen?“**
   Mit 30 fiktiven Werten lässt sich ein Score weder belegen noch widerlegen, nachweisbar wäre erst |rho| ≥ 0,36. Außerdem passt die Zielgröße nicht: Der Backtest misst Bestands-AC, gerankt werden Garagen. Der Score ist robust (96 von 100 Top-Standorten bleiben bei ±20 %), kalibriert wird mit Messdaten aus Welle 1.
6. **„Dürft ihr 150 kW in eine Garage stellen?“**
   Nur mit automatischer Lösch- oder Brandmeldeanlage samt Alarm an die Feuerwehr und mit Ladern nahe der Einfahrt (MA 37, Punkt 2.3). Das ist Gate 0. Als Ausweichlösung bleibt das offene Oberdeck.
7. **„Seid ihr nicht teurer als Wien Energie?“**
   Mit dem neuen Deckel von 0,466 netto (0,56 brutto) ist der Ad-hoc-Preis nie teurer. Der Flottenpreis liegt knapp unter dem EXPERT-Tarif (0,43–0,47 brutto plus 34,90 €/Monat). Nach AFIR Art. 5 wird der Preis vor dem Laden angezeigt.
8. **„Warum nicht Electra, die mit Uber schon Taxis binden?“**
   Electra gibt Rabatte ohne Mengenzusage. Wir bieten Take-or-Pay mit Laden in der Garage nachts, einem DC-Top-up tagsüber und Abrechnung über die Stromrechnung. Bolt hat in Österreich keinen Ladepartner (research/P2).

## 5. In den Pitch als Ausblick, nicht ins Modell

- **„Punkt folgt Auto“ ab Welle 2.** Helix-Kunden ohne Stellplatz beantragen einen Punkt, nachgerüstet wird ab ca. 4.500 kWh pro Jahr. Das ist ein Gemeindebeispiel aus Wijchen (2026), kein NL-Standard.
- **International richtig formuliert.** Oslo: 87.000 geförderte private Punkte in Wohnanlagen, aber nur ca. 2.600 an der Straße, das Laden wandert in die Garagen. Amsterdam: 34 % Zeitauslastung in einem reifen Markt (ICCT 2024). TfL: 93 % bzw. 64 % der Haushalte haben keinen eigenen Stellplatz. Fastned plus Places for London als Beispiel für DC-Hubs.
- **Ziel-KPI für die Auslastung:** von 8 % auf 15–20 % bis 2030 [Annahme].
- **Batterie:** überbrückt die Drosselfenster von Gate 2, ersetzt es aber nicht. Dazu Arbitrage und Regelenergie als nicht gerechneter Upside.
- **Skalierung:** Taxi 40100 (Wien) und 2244 (Linz) gehören zur selben Gruppe (Taxi Times 20.07.2026), eine Übertragung ist [Annahme]. In Graz wäre Taxi 878 der Anker. In Linz sind die Garagen bei der LINZ AG belegt.
- **Weitere Ideen:**
  - Doppelnutzung von Arbeitgebergaragen nach Basler Vorbild („ein Punkt, zwei Kunden“)
  - PAYUCA als möglicher Plattformpartner [Annahme]
  - Nachttarif nach dem char.gy-Muster, beworben als „nachts günstiger“
- **Bessere Daten:** 250-m-Raster von Statistik Austria (kostenpflichtig), StandortTOOL-Lücke (Bedarf minus Angebot), Hub-Score aus OSM-POIs.
- **Kurzparkzone:** nur als Argument („ganz Wien ist Kurzparkzone, also ist die Garage mit Lader ein Angebot“), nicht als Kriterium, weil 28 von 30 Standorten ohnehin drinliegen.

Die geprüften Rohdaten liegen im Repo `C:\Users\masho\Documents\TU\Sachen\TU-Hackathon-Helix`, vor allem in `research/K_korrelation.md`, `config/assumptions.csv`, `output/plan_500.csv` und `src/model.py`.