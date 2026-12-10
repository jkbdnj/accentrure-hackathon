# 10 Kosten und Förderung öffentlicher Ladepunkte

Stand: 10.12.2026. Ich habe etwa 10 Minuten recherchiert. Die Zahlen sind Richtwerte für den Business Case und keine Angebote.

## Kernaussagen

1. **Die Kosten pro Ladepunkt steigen mit der Leistung stark an.** Ein AC-Punkt mit 22 kW kostet installiert rund 7–14 T€. Ein DC-Punkt mit 150 kW kostet 60–140 T€, einer mit 300/350 kW 130–420 T€. Der Netzanschluss ist darin meist **nicht** enthalten.
2. **Der Netzanschluss bestimmt die Kosten, wenn ein Standort schwierig ist.** Wo Trafo oder Mittelspannung nötig sind, liegen die Kosten bei 30–500 T€ je Standort.
3. **Die laufenden Kosten sind im Verhältnis zur Investition klein.** Wartung und Betrieb liegen bei etwa 1,2 % der Investition pro Jahr (ICCT). Für das Backend kommen 30–150 € pro Port und Monat dazu.
4. **Die Bundesförderung ist 2026 weitgehend ausgelaufen.** Die Pauschalen der eMobilitätsoffensive sind vorzeitig beendet, weil das Budget ausgeschöpft war. LADIN ist abgeschlossen. Ein Nachfolgeprogramm mit 30 Mio. € ist angekündigt und umfasst auch „städtische Knoten“. Ob es schon ausgeschrieben ist, konnte ich nicht bestätigen.
5. **Die EU-Förderung AFIF 2026 passt nicht zu Helix.** Der Call 2026 fördert nur Ladeparks für Lkw (MCS ≥ 1 MW). Gefördert werden höchstens 30 % der Baukosten, die beantragte Mindestsumme liegt bei rund 1 Mio. €.

## Zahlen mit Quelle

| Posten | Wert | Quelle |
|---|---|---|
| AC 22 kW, Hardware + Installation | 7.000–14.000 € | euenergy.live, 04/2026 |
| AC 22 kW (ICCT): Hardware 3.280 €, Installation 2.700 €, Planung 900 € | ca. 6.880 € | ICCT, 09/2022 |
| DC 50 kW installiert | 25.000–55.000 € (ICCT: 44.700 €) | euenergy.live 2026; ICCT 12/2022 |
| DC 150 kW installiert | 60.000–140.000 € (ICCT: 91.700 €) | euenergy.live 2026; ICCT 12/2022 |
| DC 300/350 kW installiert | 130.000–420.000 € (ICCT 350 kW: 231.700 €) | euenergy.live 2026; ICCT 12/2022 |
| 150 kW inkl. Netzkosten | 152.750 €, davon 86.250 € Netz | T&E, 2018 |
| Netz: Trafo- bzw. Umspannwerk-Ausbau | 30.000–500.000 € je Standort | euenergy.live 2026 |
| Wartung und Betrieb | 1,2 % der Investition pro Jahr (150 kW: 840 €/a) | ICCT 2021/2022 |
| Backend | 30–150 € pro Port und Monat | euenergy.live 2026 |
| Betriebskosten Standort mit 4 × 150 kW | 15.000–35.000 €/a | euenergy.live 2026 |
| Pauschale eMobilitätsoffensive (öffentlich) | AC 900 €; DC <100 kW 7.000 €; 100–<300 kW 13.000 €; ≥300 kW 22.500 €; max. 30 % | dorf-stadterneuerung.at, 2026 |
| LADIN-Bilanz | 81 Projekte, 249 Ladepunkte, 10,4 Mio. €, Förderquote 60 % | BMIMI/eMove Austria 11/2025; FFG |
| LADIN-Nachfolger 2026 | 30 Mio. €, auch für städtische Knoten | BMIMI/eMove Austria 11/2025 |
| AFIF 2026 (CEF-T-2026-AFIFGEN) | 130 Mio. €, Frist 06.10.2026, max. 30 %, max. 10 Mio. € je Vertrag | EU-Call-Dokument 18.06.2026 |

## Was heißt das für Helix

**Chancen**
- In den Innenbezirken sind nur 44 kW möglich. AC mit rund 10 T€ je Punkt ist dort die günstige Lösung, und Helix kann den Netzanschluss als Netzbetreiber-nahes Unternehmen selbst einschätzen. [Annahme]
- In den 600-kW-Bezirken ist ein Hub mit 4 × 150 kW machbar. Er kostet rund 350–700 T€ je Standort (euenergy.live), ohne Batterie.
- Pufferspeicher (Batterie) in 150-kW-Bezirken umgehen teure Netzausbauten. Ob sich das rechnet, hängt vom Einzelfall ab. [Annahme]
- Grobrechnung mit 400 AC-Punkten à 10 T€ und 100 DC-Punkten à 100 T€: rund 14 Mio. € ohne größere Netzausbauten. Das passt ins Budget von 25 Mio. € und lässt Reserve für Netz und Standorte. [Annahme, Mittelwerte der Spannen oben]

**Risiken**
- Förderung bitte **nicht fest einplanen**. Die Bundesprogramme sind ausgeschöpft bzw. beendet, und AFIF 2026 ist auf Lkw ausgerichtet. Im Business Case die Förderung als Upside rechnen, zum Beispiel mit 0 % im Basisfall und 30–60 % im Szenario. [Annahme]
- Die Kostenspannen streuen um den Faktor 2–3. Die euenergy-Werte stammen aus einem Branchenblog, die ICCT-Werte von 2022 rechnen den Netzanschluss nicht ein.
- Bei 8 % Auslastung ist jeder DC-Lader ein Payback-Risiko. Die Auslastung ist für das Ergebnis wichtiger als die Investitionssumme. [Annahme]

**Abgrenzung zur Konkurrenz**
- Ein Kombitarif mit Haushaltsstrom und eigene Netzkenntnis senken die Kosten für Akquise und Netzanschluss. Reine Ladenetzbetreiber haben diesen Vorteil nicht. [Annahme]

## Quellenliste

- euenergy.live, „EV charging stations cost — full breakdown“ (29.04.2026), Branchenblog, Urheberrecht beim Herausgeber: https://euenergy.live/articles/ev-charging-stations-cost
- ICCT, „Deploying charging infrastructure…“ (09/2022), Lizenz CC BY-SA (ICCT-Standard): https://theicct.org/wp-content/uploads/2022/09/Charging-Infrastructure-ZEVTC-final.pdf
- ICCT, „Charging solutions for battery electric trucks“ (12/2022): https://theicct.org/wp-content/uploads/2022/12/charging-infrastructure-trucks-zeva-dec22.pdf
- Transport & Environment, „Roll-out of public EV charging infrastructure in the EU“ (2018): https://uploads.transportenvironment.org/production/files/Charging-Infrastructure-Report_September-2018_FINAL-1.pdf
- BMIMI/eMove Austria, Seper, „Förderlandschaft“ (naBe-Fachtag 11/2025), Behörde: https://www.nabe.gv.at/wp-content/uploads/2025/11/K_Seper_naBeFT2025_Foerderlandschaft.pdf
- FFG, LADIN (Programm beendet): https://www.ffg.at/LADIN
- Förderzentrum Dorf- und Stadterneuerung, „E-Ladeinfrastruktur Bund“ (2026): https://www.dorf-stadterneuerung.at/foerderzentrum/foerderung-e-ladeinfra_bund
- Europäische Kommission/CINEA, Call-Dokument CEF-T-2026-AFIFGEN (18.06.2026), EU-Wiederverwendung nach Beschluss 2011/833/EU: https://ec.europa.eu/info/funding-tenders/opportunities/docs/2021-2027/cef/wp-call/2026/call-fiche_cef-t-2026-afifgen_en.pdf
