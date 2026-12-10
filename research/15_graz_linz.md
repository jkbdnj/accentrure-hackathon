# 15 – Übertragbarkeit auf Graz und Linz

Stand: 10.12.2026, Recherche ca. 10 Min. Zahlen aus Pressemitteilungen und Netzplänen der Betreiber.

## Kernaussagen

1. **Linz ist schon besetzt.** Die LINZ AG betrieb Ende 2025 rund 1.755 Ladepunkte an 680 Standorten. 1.086 davon stehen in der Stadt Linz, 375 davon öffentlich. 2025 gab es rund 654.000 Ladevorgänge (ca. 1.800 pro Tag) und 30.530 Ladekarten (+9,6 %). [Q1]
2. **Graz ist dünner versorgt und wächst.** Energie Graz meldet rund 260 Ladepunkte im Stadtgebiet (GB 2025), Ende 2025 rund 280. Ziel sind knapp 500 bis 2028. Laut Energie Graz ist der Platz im öffentlichen Raum der Engpass. [Q2, Q3, Q4]
3. **Beide Platzhirsche setzen auf Handelsflächen mit Schnellladern.** Energie Graz baut bei HOFER (16 Plätze bis 150 kW, 7 weitere Standorte bis 2026 mit über 1.500 kW) und im Shopping Nord (4 Punkte bis 400 kW). Die LINZ AG baut bei Lebensmittelhändlern in OÖ. [Q2, Q5, Q7]
4. **Netz:** Stromnetz Graz versorgt nur rund ein Drittel der Stadtfläche, aber zwei Drittel der Bevölkerung. Den Rest versorgen die Energienetze Steiermark, also zwei Netzbetreiber in einer Stadt. Die Prognose bis 2030 lautet rund 20.500 private und 2.300 kommerzielle E-Fahrzeuge im Netzgebiet, also ca. 10 % Anteil. [Q6] LINZ NETZ investiert in 10 Jahren rund 700 Mio. EUR und stellt von 30 kV auf 110 kV um. Das Projekt „Zentralraum OÖ“ hebt die Netzkapazität von ca. 780 auf ca. 3.400 MVA. [Q7, Q8]
5. **Nachfrage:** Linz hatte im 1. Halbjahr 2025 mit 28,8 % den höchsten E-Anteil an Neuzulassungen unter den Landeshauptstädten. Österreichweit sind 4,9 % aller Pkw elektrisch (Ende 2025). [Q9, Q10]
6. **Daten:** Die Open-Data-Portale data.graz.gv.at und data.linz.gv.at stehen unter CC BY, aber in der Recherche fand sich dort **kein Ladestationen-Datensatz**. Die einheitliche Quelle für alle drei Städte ist das E-Control-Ladestellenverzeichnis (API, DATEX II). Es ist kostenlos, braucht aber eine Registrierung und hat eigene Nutzungsbedingungen statt CC BY. [Q11, Q12]

## Unterschiede zu Wien

| | Wien (Case) | Graz | Linz |
|---|---|---|---|
| Platzhirsch öffentlich | Wien Energie [Annahme: bekannt, hier nicht recherchiert] | Energie Graz, ca. 280 LP | LINZ AG, 375 öffentliche LP in der Stadt |
| Netzbetreiber Stadt | Wiener Netze | Stromnetz Graz und E-Netze Steiermark | LINZ NETZ |
| Netz-Engpass | im Case nach Bezirk vorgegeben | Platz und Trafos, keine Bezirkswerte öffentlich | großer Umbau läuft, Kapazität steigt stark |
| Offene Lade-Daten | Case-Daten | nur E-Control | nur E-Control |

## Was heißt das für Helix?

**Chancen**
- In Graz ist die Lücke am größten. Energie Graz plant knapp 500 Punkte bis 2028 und nennt Platz als Engpass. Helix kann auf **privaten Flächen mit Partnern** bauen (Handel, Wohnbauträger, Parkgaragen) statt im öffentlichen Raum.
- Das **Bewertungs-Framework** lässt sich übertragen, wenn es nur auf E-Control-Daten, Bevölkerungsrastern (Statistik Austria) und Netz-Klassen beruht. Wiener Sonderdaten würden die Übertragung verhindern.
- Gibt es keine Netzwerte nach Bezirk wie im Wien-Case, muss Helix die Netzklassen pro Standort beim Netzbetreiber anfragen. [Annahme: Anschlussanfrage pro Standort, wie im Wien-Case]

**Risiken**
- **Linz ist schon dicht besetzt.** Die LINZ AG ist Stadtwerk, Netzbetreiber und Ladebetreiber zugleich und hat 30.000 Ladekarten-Kunden. Ein Markteintritt dort lohnt sich nur mit klar anderem Angebot, etwa einem Kombitarif oder Roaming.
- Energie Graz und die LINZ AG haben ihre Kundenbindung bereits über Ladekarten und Roaming (rund 16.000 Roaming-Punkte bei Energie Graz). [Q2]
- Bei den E-Control-Daten ist eine Weitergabe als Datei oder Web-Service laut Bericht untersagt. Die Karte im Pitch ist daher rechtlich zu prüfen. [Q12]

**Abgrenzung**
- Gegen Energie Graz und die LINZ AG gewinnt Helix nicht über die Zahl der Ladepunkte. Mögliche Ansätze sind ein **Kombitarif Haushaltsstrom und Laden, der in allen drei Städten gilt** (die Platzhirsche sind lokal), oder **Kooperation statt Konkurrenz** (Roaming bzw. gemeinsame Standorte mit Energie Graz). [Annahme]
- Reihenfolge-Empfehlung: **Graz vor Linz**, weil dort die Versorgungslücke größer und die Netzerneuerung in Linz ohnehin schon von der LINZ AG besetzt ist. [Annahme]

## Quellen

| # | Inhalt | Herausgeber, Jahr | URL | Lizenz |
|---|---|---|---|---|
| Q1 | LINZ AG E-Mobilitäts-Bilanz 2025 | BEÖ / meinbezirk.at, 2026 | https://www.beoe.at/linz-ag-zieht-starke-jahresbilanz-emobilitaet/ ; https://www.meinbezirk.at/linz/c-wirtschaft/linz-ag-zufrieden-mit-e-mobilitaets-jahresbilanz-fuer-2025_a7981372 | Presse |
| Q2 | Energie Graz bei HOFER, ca. 260 LP | Holding Graz, 2025 | https://www.holding-graz.at/de/energie-graz-e-ladestationen-bei-hofer-filialen/ | Presse |
| Q3 | Geschäftsbericht 2025 | Energie Graz, 2026 | https://geschaeftsbericht.energie-graz.at/ | © Energie Graz |
| Q4 | ca. 280 LP, Pfalzwerke-Roaming; Ziel knapp 500 bis 2028 | BEÖ, 2025 | https://www.beoe.at/energie-graz-laden-bei-hornbach-pfalzwerke/ ; https://www.beoe.at/graz-das-ladenetz-wird-dichter/ | Presse |
| Q5 | Shopping Nord, bis 400 kW | austria.com, 2025 | https://www.austria.com/artikel/energie-graz-baut-schnelllader-im-shopping-nord-aus/10032806 | Presse |
| Q6 | Netzentwicklungsplan 2024 | Stromnetz Graz GmbH, 2024 | https://www.ebutilities.at/api/files/oee-db-app/VNEP/Netzentwicklungsplan_Stromnetz_Graz_2024.pdf | © Betreiber |
| Q7 | Geschäftsbericht 2025, Netz 700 Mio. EUR | LINZ AG, 2026 | https://www.linzag.at/media/dokumente/infomaterial_2/LINZ_AG_Geschaeftsbericht_2025.pdf | © LINZ AG |
| Q8 | Zentralraum OÖ 780 auf 3.400 MVA | tips.at, 2026 | https://www.tips.at/nachrichten/linz/wirtschaft-politik/718648-sichere-stromversorgung-fuer-den-zentralraum-oberoesterreich | Presse |
| Q9 | E-Anteil Neuzulassungen Linz 28,8 % | VCÖ, 2025 | https://vcoe.at/presse/presseaussendungen/detail/vcoe-erstmals-in-oesterreich-bezirke-mit-mehr-als-50-prozent-e-pkw-anteil | Presse |
| Q10 | Kfz-Bestand 2025 | Statistik Austria, 2026 | https://www.statistik.at/fileadmin/announcement/2026/02/20260224KfzBestand2025.pdf | Statistik Austria (frei mit Quellenangabe) |
| Q11 | Open Data Graz / Linz | Stadt Graz, Stadt Linz | https://data.graz.gv.at/graz/open-government-data/ ; https://www.data.gv.at/katalog/dataset/linien-der-linz-ag-linien-2015 | CC BY |
| Q12 | Ladestellenverzeichnis (nationales Register) | E-Control, 2026 | https://mobilitaetsdaten.gv.at/daten/ladestellenverzeichnis-der-e-control-nationales-ladepunkteregister ; https://eliofleet.com/de/wissen/offene-ladestationsdaten-europa | E-Control-Nutzungsbedingungen (Registrierung) |

Hinweis: Die Zahlen stammen aus Suchergebnis-Zusammenfassungen. Vor der Abgabe sollten Q1, Q2 und Q6 im Original gegengeprüft werden.
