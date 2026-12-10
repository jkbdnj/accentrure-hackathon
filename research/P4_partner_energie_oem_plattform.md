# P4 Partner jenseits der Fläche: Autohersteller, Energie, Plattformen, Finanzierung

Stand: 10.12.2026, Recherche ca. 15 Minuten, nur Web. Zahlen aus Suchzusammenfassungen, Seiten nicht einzeln geprüft.
Nicht wiederholt: Kombitarife (06), Batteriespeicher und PV-Hardware (08), Flächenpartner Handel/Garagen/Wohnbau (14).
Eigene Rechnungen sind als [Rechnung], Schätzungen als [Annahme] markiert.

## Kernaussagen

1. **OEM und Versorger bündeln jetzt Auto und Strom.** BYD und E.ON starten am 02.11.2026 in Deutschland ein Paket: Heimstromtarif plus bis zu 20 €/Monat Bonus für gesteuertes Laden, 80 € Neukundenbonus, Ausweitung auf weitere EU-Märkte geplant. In Spanien macht BYD dasselbe mit Iberdrola, in UK mit Octopus. In Österreich fanden wir kein aktuelles OEM-Versorger-Bündel. Das einzige Beispiel ist Wien Energie und Renault von 2012.
2. **Porsche Holding hat mit Moon Power einen eigenen CPO.** Moon Power betreibt 2.903 Ladepunkte in Österreich (2.376 AC, 527 DC), viele davon an Händlerstandorten, auch in Wien (Donaustadt, Simmering). Für Helix ist Moon Power eher Roaming- und Standortpartner als Kunde.
3. **Asset-light geht, verdient aber kaum.** Roaming-Endpreise in Österreich liegen im Median bei 0,71 €/kWh. Der Einkaufspreis beim fremden Betreiber ist nicht öffentlich. Plattform und Abwicklung kosten zusammen 5–9 ct/kWh. Helix kann mit reinem Roaming Wien Energie (0,56 Direct Payment, 0,36–0,43 im Abo) nicht unterbieten.
4. **Der ÖAMTC zeigt das Hybridmodell.** Ca. 700 eigene Punkte, ca. 30.000 Partnerpunkte. Eigene Punkte DC 0,54 €/kWh, Partner in Österreich 0,64 €/kWh, kein Grundpreis. Der Aufschlag für Roaming ist damit nur 10 ct/kWh.
5. **Netzkosten senkt eher der Netzvertrag als der Speicher.** Ab 2027 gibt es den „flexiblen Netzzugang“ (§ 10 SNE-V): weniger Leistungspreis gegen Abregelrecht des Netzbetreibers (2 × 2 h/Tag). Eine Quelle nennt ca. 75 % Rabatt auf den Leistungspreis. Ein Anbieter schreibt, dass sich ein Speicher bei 60–70 €/kW/Jahr allein über Peak Shaving selten rechnet.
6. **Kapital von außen ist verfügbar.** Meridiam hält Allego mehrheitlich, hat es 2024 für ca. 1,46 Mrd. USD von der Börse genommen und 310 Mio. € Eigenkapital zugesagt. Allego hat 2026 bis zu 720 Mio. € Fremdkapital gesichert. Verbund baut im Wohnbau mit PAYUCA, bleibt Eigentümer und verrechnet per Abo.
7. **V2G ist in Österreich noch nicht marktreif.** Pilot Post, EVN und Netz NÖ seit 03/2026 mit 5 Transportern. Regulär frühestens 2027, wenn das ElWG es erlaubt. Für den Business Case bis 2030 nur als Option.

## Ideen-Tabelle

| Idee | Beispiel | Nutzen Helix | Aufwand | Quelle |
|---|---|---|---|---|
| **OEM/Importeur-Bündel** „E-Auto + Helix-Strom + Ladetarif“ | BYD + E.ON (DE, ab 11/2026): bis 20 €/Monat Bonus, 80 € Neukundenbonus; BYD + Iberdrola (ES): Wallbox, Tarif, Laderabatt | Neukunden ohne eigene Säulen. Stützt die Kundenbasis statt des Payback. [Annahme] Kontakt: BYD-Importeur Denzel, Hyundai/Kia-Importeure | mittel: Vertrag, Marketing, Bonus-Budget | autohaus.de 09/2026; firmenauto.de 2026; electrive.net 04.11.2026 |
| **Moon Power (Porsche Holding) als Roaming- und Standortpartner** | 2.903 Ladepunkte in AT, Händler in Wien 22 und 11 | Gegenseitiges Roaming zu Vorzugspreis gibt Helix-Kunden Abdeckung ohne Bau. VW-Händler als DC-Standorte in den 600-kW-Bezirken | mittel: B2B-Verhandlung | firmenwagen.co.at 2025; goingelectric.de |
| **Tesla Supercharger** | seit 2022 für alle Marken offen, AT 2026 ab ca. 0,37 €/kWh (Mitglieder), sonst ca. 0,50–0,65 | Konkurrent, kein Partner. Tesla verkauft nur über die eigene App, Roaming für Fremd-eMSPs nicht gefunden | – | futurezone.at 2022; chargecompass.app 2026; travelinformation.eu 2026 |
| **Asset-light: Kombitarif + Roaming (White-Label-eMSP)** | OB7 „Durchleitung“: Stadtwerke lassen Stromkunden mit dem Stromvertrag an fremden Säulen laden; Stadtwerke Stuttgart mit OB7 (07/2026); Stadtwerke Kassel über ladenetz.de (49/59 ct im Verbund) | Capex fast null, schnell am Markt (Monate). Aber keine Preisführerschaft, siehe Rechnung unten | gering bis mittel: eMSP-Software, Roamingverträge | ob7.com; electrive.net 30.07.2026; sw-kassel.de |
| **Hubject/Plattform-Roaming** | 90 % der AT-Ladepunkte roamingfähig; Plattform 2–4 ct/kWh, eMSP-Abwicklung 3–5 ct/kWh | Pflicht-Baustein für jedes Modell. Eigene Helix-Punkte über Roaming auslasten (Fremdkunden zahlen dort) | gering | energiefahrer.de (ca. 2024); energiemagazin.at 2026 |
| **Kooperation mit ÖAMTC ePower** | 700 eigene + 30.000 Partnerpunkte; DC 0,54 eigen / 0,64 Partner; ÖAMTC + Raiffeisen-EEG: bis 30 % Rabatt für EEG-Mitglieder | Helix-Säulen im ÖAMTC-Netz bringen Auslastung. ÖAMTC hat ca. 2,4 Mio. Mitglieder [Annahme, nicht geprüft] | mittel | oeamtc.at Preisblatt 07/2026; traktuell.at 12/2024 |
| **Erneuerbare-Energiegemeinschaft (EEG) mit Ladern** | EEG Göttweigblick: Sonnentarif an öffentlichen Ladern; EEG-Strom spart 4–8 ct/kWh (kein Förderbeitrag, keine Elektrizitätsabgabe, Netzentgelt 2026 −57 % lokal / −28 % regional) | Billigerer Strom an AC-Standorten mit PV in der Nähe. Bindet Haushaltskunden über Mitgliedschaft | mittel: EEG gründen, Zählpunkte, nur lokal wirksam | energiegemeinschaften.gv.at; ÖAMTC autotouring |
| **Flexibler Netzzugang mit Wiener Netze** (ab 2027) | § 10 SNE-V: reduzierter Leistungspreis gegen 2 × 2 h Abregelung/Tag, ca. −75 % | Direkter Hebel gegen den Leistungspreis (NE 6: 60,60 €/kW/Jahr, NE 7 gemessen: 85,44 €/kW/Jahr, 2025). Für Nachtlader und AC fast kostenlos | gering: Antrag beim Netzbetreiber; Ladesteuerung nötig | enercab.eu; phoenyra.com; Wiener Netze Preisblatt 2025 |
| **Batteriespeicher als Peak Shaving** | Leistungspreis in AT je Monatsmaximum (1/12) | Nur zusammen mit Netzengpass (siehe 08) sinnvoll, allein selten wirtschaftlich. Ab 2027 Mindestabrechnung 20 % der vereinbarten Leistung (NE 1–6) | hoch | oekovolt.com; enercab.eu |
| **Flexibilitätsvermarktung / V2G** | Post + EVN + Netz NÖ (seit 03/2026); E.ON + BMW iX3 mit V2G-Tarif (DE 2026, bis 720 €/Jahr Bonus) | Für Helix als Versorger strategisch, aber vor 2027/28 kein Erlös in AT | hoch, regulatorisch offen | ots.at 10.03.2026; photovoltaik-service.at 2026 |
| **Infrastrukturfonds als Kapitalgeber / JV** | Meridiam – Allego (Mehrheit seit 2018, 310 Mio. € Eigenkapital zugesagt, 720 Mio. € Finanzierung 2026); Ionity mit BlackRock als Finanzinvestor | Fonds trägt Capex, Helix bringt Kunden, Strom und Betrieb. Helix-Eigenkapital sinkt, damit trifft der Payback auf Helix-Anteil eher 8 Jahre [Annahme] | hoch: Strukturierung, Renditeforderung des Fonds | electrive.net 18.06.2024; drweb.de 2026; Wikipedia IONITY |
| **Charging-as-a-Service / Betreibermodell** | Verbund + PAYUCA (Verbund ist Eigentümer, Abo inkl. Strom; ÖVW 240 Punkte); Energie Steiermark Betreibermodell | Helix in der Rolle von Verbund: wiederkehrender Umsatz, langer Vertrag, kleine Investition pro Punkt (AC) | mittel | verbund.com; ots.at 13.05.2024; e-steiermark.com |
| **Konzession statt Eigenbau** | ASFINAG: Netzanschluss stellt der Eigentümer, Betreiber baut und betreibt; Vergabe 2026/27 | Vorbild für Verträge mit Stadt Wien oder Bezirken: Gemeinde trägt den Anschluss, Helix betreibt | mittel | bmimi.gv.at 2025; 5min.at |
| **Auto-Abo/Leasing mit Strom** | E.ON + BYD auch für Leasingnehmer | Wie OEM-Bündel, über Leasinggesellschaften (z. B. Porsche Bank) [Annahme] | mittel | firmenauto.de 2026 |

## Rechnet sich ein asset-light Roaming-Modell?

**Kurz: Als Ergänzung ja, als Ersatz für die 500 Punkte nein.**

Rechnung pro kWh, DC, Österreich, netto (Verkauf ohne 20 % USt):

| Posten | Wert | Quelle |
|---|---|---|
| Verkaufspreis an Helix-Kunden | 0,64 € brutto = 0,533 € netto (wie ÖAMTC-Partnerpreis) | oeamtc.at 07/2026 |
| Einkauf beim fremden CPO (B2B) | 0,42–0,48 € netto [Annahme: nicht öffentlich, aus Endpreisen zurückgerechnet] | energiemagazin.at 2026 |
| Plattform (Hubject o. ä.) | 0,02–0,04 € | energiefahrer.de |
| eMSP-Abwicklung | 0,03–0,05 € | energiefahrer.de |
| **Marge** | **ca. −0,04 bis +0,06 €/kWh, Mitte ca. 0,02** [Rechnung] | |

- [Rechnung] 20.000 Helix-Kunden × 1.500 kWh öffentliches Laden pro Jahr [Annahme] × 0,02 € = ca. 0,6 Mio. €/Jahr Deckungsbeitrag. Dem stehen White-Label-Software und Vertrieb gegenüber [Annahme: 0,2–0,5 Mio. €/Jahr]. Der Gewinn liegt nahe null.
- Kein Preisvorteil: Wien Energie verkauft an eigenen Säulen für 0,36–0,56 €/kWh. Helix müsste dort selbst teurer einkaufen. Das Versprechen „günstiger laden mit Helix“ geht nur an **eigenen** Säulen (siehe 06).
- Der Wert liegt in der Kundenbindung. [Rechnung] 1 Prozentpunkt weniger Wechsler bei 400.000 Haushalten = 4.000 Kunden × [Annahme] 100–150 € Deckungsbeitrag/Jahr = 0,4–0,6 Mio. €/Jahr.
- Kein Capex, also kein Payback-Problem. Aber Helix steht dann für nichts Eigenes. Wien Energie hat dasselbe Roaming-Angebot schon (0,70 €/kWh).

**Empfehlung: Hybrid.** Weniger eigene Punkte bauen, und zwar dort, wo Wien Energie nicht ist (Innenbezirke mit Speicher, Wohnbau, Partnerflächen). Dazu ein Helix-Kombitarif mit Roaming als Abdeckung, nach dem ÖAMTC-Muster: eigene Säule günstig, Partner +10 ct.

## Top 3

1. **Hybrid: Kombitarif + Roaming + weniger eigene Punkte.** Senkt Capex sofort und gibt den 400.000 Haushalten ab Tag 1 ein Ladeprodukt. Software als White Label (OB7-Modell), Roaming über Hubject. Die eigenen Punkte bleiben der Grund für den Preisvorteil. Nutzen hoch, Aufwand gering bis mittel.
2. **OEM-/Importeursbündel nach BYD-E.ON-Vorbild.** In Österreich ist das Feld frei: Kein Versorger hat aktuell ein solches Paket. Helix bringt Strom, Ladetarif und Wallbox, der Händler die Käufer. Moon Power (Porsche Holding) als Roaming-Partner und Händlerflächen als DC-Standorte. Nutzen: Neukunden mit wenig Capex. Aufwand mittel.
3. **Kapitalpartner und Netzvertrag statt Eigenfinanzierung.** Ein Infrastrukturfonds (Muster Meridiam/Allego) oder ein Betreibermodell (Muster Verbund/PAYUCA) trägt einen Teil der 25 Mio. €. Dazu ab 2027 der flexible Netzzugang bei Wiener Netze (ca. −75 % Leistungspreis gegen Abregelung). Beides greift direkt am Payback-Problem an. Aufwand hoch beim Fonds, gering beim Netzvertrag.

## Lücken
- B2B-Roamingpreise (CPO an eMSP) sind nicht öffentlich. Die Einkaufsspanne ist eine Annahme und sollte mit einem Angebot von Hubject oder einem CPO geprüft werden.
- Die 75 % beim flexiblen Netzzugang stammen von einem Anbieter-Blog, nicht aus der Verordnung.
- Moon-Power-Tarife und Eigentümeranteile bei Smatrics EnBW nicht gefunden.

## Quellen

| Quelle | Herausgeber, Jahr |
|---|---|
| https://www.autohaus.de/nachrichten/autohandel/byd-und-e-on-kooperation-bei-e-mobilitaet-und-energieloesungen-3904563 | autohaus.de, 2026 |
| https://www.firmenauto.de/branche/byd-eon-partnerschaft-ladebonus-smarter-stromtarif-elektroauto/ | firmenauto.de, 2026 |
| https://vision-mobility.de/news/e-on-und-byd-80-euro-extra-und-monatlicher-bonus-fuers-laden-daheim-395603.html | Vision Mobility, 2026 |
| https://www.electrive.net/2026/11/04/byd-und-iberdrola-initiieren-gemeinsames-ladeangebot-in-spanien/ | electrive.net, 2026 |
| https://elektroautor.com/wien-energie-und-renault-kooperieren-im-bereich-der-elektromobilitat-wallbox-und-okostrom-inklusive/ | elektroautor.com, 2012 |
| https://firmenwagen.co.at/news/moon-power-feiert-wichtigen-meilenstein/ | Firmenwagen, 2025 |
| https://www.goingelectric.de/stromtankstellen/Oesterreich/Wien/Porsche-Donaustadt-Hirschstettner-Strasse-38/82927/ | GoingElectric |
| https://futurezone.at/produkte/tesla-supercharger-ladestationen-oesterreich-alle-elektroautos-e-autos/402011961 | futurezone, 2022 |
| https://chargecompass.app/tesla-supercharger-prices-austria | ChargeCompass, 2026 |
| https://travelinformation.eu/austria/ev-charging/ | travelinformation.eu, 2026 |
| https://energiefahrer.de/kostenfaktor-roaminggebuehren-bei-elektroautos-wie-sieht-die-zukunft-aus/ | energiefahrer.de, ca. 2024 |
| https://www.energiemagazin.at/ladetarife-oesterreich-vergleich/ | energiemagazin.at, 2026 |
| https://eliofleet.com/de/wissen/ladekarten-tarife-oesterreich | Elio Fleet, 11/2026 |
| https://www.oeamtc.at/0888_26_Preisliste_ePower_aktualisiert+1.pdf/87.780.714 | ÖAMTC, 07/2026 |
| https://traktuell.at/news/e-autos-laden-oeamtc-raiffeisen-und-siemens-starten-eine-mobilitaetspartnerschaft/ | traktuell, 12/2024 |
| https://ob7.com/de/resources/durchleitung-modell-2 | OB7 |
| https://www.electrive.net/2026/07/30/stadtwerke-stuttgart-bauen-digitales-ladeangebot-zusammen-mit-ob7-aus/ | electrive.net, 2026 |
| https://www.sw-kassel.de/emob-ladekarte | Städtische Werke Kassel |
| https://energiegemeinschaften.gv.at/e-mobilitaet-in-der-gemeinsamen-energienutzung/ | Klima- und Energiefonds |
| https://autotouring-digital.oeamtc.at/de/profiles/85dbe60761d6/editions/a3507b1f6e2ac30e2f7e/contents/M141d1ac38d34abd5c8da | ÖAMTC autotouring |
| https://www.wienernetze.at/o/document/wn_ex0105-netznutzungs-und-netzverlustentgelt_2025_v1_geschutzt | Wiener Netze, 2025 |
| https://www.enercab.eu/leistungstarif-2027.html | enercab, 2026 |
| https://phoenyra.com/netzentgelte-oesterreich/ | phoenyra, 2026 |
| https://www.oekovolt.com/ratgeber/peak-shaving-leistungspreis | ökovolt, 2026 |
| https://www.ots.at/presseaussendung/OTS_20260310_OTS0044/pilotprojekt-post-evn-und-netz-noe-verwandeln-e-fahrzeuge-in-mobile-stromspeicher | OTS / EVN, 2026 |
| https://photovoltaik-service.at/bidirektionales-laden | photovoltaik-service.at, 2026 |
| https://www.electrive.net/2024/06/18/meridiam-nimmt-allego-von-der-boerse/ | electrive.net, 2024 |
| https://www.drweb.de/allego-finanzierung-720-millionen-euro/ | Dr. Web, 2026 |
| https://en.wikipedia.org/wiki/IONITY | Wikipedia |
| https://verbund.com/de-at/geschaeftskunden/gewerbe/immo-charging | VERBUND |
| https://www.ots.at/presseaussendung/OTS_20240513_OTS0011/groesstes-e-ladenetzwerk-im-wohnbau | OTS, 2024 |
| https://www.e-steiermark.com/elektromobilitaet/produkte/komplettloesung-wohnbau | Energie Steiermark |
| https://infothek.bmimi.gv.at/asfinag-konzession-planung-errichtung-betrieb-e-ladeinfrastruktur/ | BMIMI, 2025 |
| https://www.electrive.net/2026/01/30/smatrics-enbw-plant-250-neue-schnellladepunkte-in-2026/ | electrive.net, 2026 |
