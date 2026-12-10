# P2 Flotten als Ankerkunden für DC-Hubs in Wien

Stand: 10.12.2026, Recherche ca. 15 Minuten. Diese Datei baut auf `09_flotten_taxi_sharing.md` auf und wiederholt sie nicht. Quellen dort heißen Q1 bis Q9, neue Quellen hier P1 bis P12. Schätzungen sind als [Annahme] markiert.

**Frage:** Welche Flotte kann einem Helix-DC-Hub planbar 150 bis 200 kWh je Punkt und Tag liefern?

## Neue Fakten gegenüber 09

1. **Uber hat schon einen Ladepartner: Electra.** Seit Juni 2026 erhalten alle Taxifahrer, die in der Uber-App aktiv sind, vergünstigte Tarife an allen Electra-Schnellladern in Österreich. Abgerechnet wird pro kWh ohne Grundgebühr, Stationen haben bis zu 600 kW [P1]. Uber und BYD verbilligen zusätzlich E-Autos für Uber-Taxler [P2].
2. **Bolt hat in Österreich noch keinen Ladepartner** (nichts gefunden). In Deutschland startete Bolt im Dezember 2026 einen Pilot mit Vattenfall InCharge [P3]. Bolt sucht also aktiv solche Deals.
3. **Der WKO-Taxitarif ist Wien Energie.** Die WKO-Seite nennt nur Wien Energie als Partner und gibt keine Preise an. Sie verweist auf einen Flyer mit Dateinamen von 2024 [Q2, geprüft 10.12.2026]. Eine Reservierung ist dort nicht erwähnt.
4. **Der Wunsch nach Reservierung ist belegt.** Die Wiener Zeitung zitiert Fahrer: Es fehle ein Online-Reservierungssystem für Ladestellen [P4, 02.05.2025]. Die Innung fordert das auch [Q1].
5. **Der eTaxi-Pilot zeigt, wie Taxis laden** [P5, FFG-Erfahrungsbericht 2025]:
   - 20 Fahrzeuge in Wien, meist Hyundai IONIQ 5 (77,4 kWh, 17 kWh/100 km). Der VW ID.4 im Projekt brauchte 19,5 kWh/100 km.
   - Schnellladen ist laut Unternehmern das Rückgrat, im Zweischichtbetrieb ist es unverzichtbar. Gewünscht sind mindestens 150 kW, damit das Auto in 15 bis 20 Minuten auf 80 % kommt.
   - Oft reicht ein HPC-Ladevorgang für den ganzen Tag. Die Fahrer halten den Akku über 60 bis 70 %, damit sie auch lange Fahrten annehmen können.
   - Wien fährt überwiegend im Einschichtbetrieb.
6. **Fahrleistung eines Taxis.** Die Tarifstudie der Stadt Wien rechnet mit 80.000 km im Jahr. Für die neue Konzession (Einheitsgewerbe, also Taxi plus Uber und Bolt) erwartet sie 140.000 km [P6].
7. **Die Wiener Linien laden selbst.** In Siebenhirten gibt es 60 Bus-Ladepunkte mit 100 bis 150 kW (40 Mio. €). Die Busse der Linie 57A laden nachts an einem eigenen Standort mit vier 150-kW-Ladern [P7]. Als Kunde für öffentliches Laden fällt das weg.
8. **DPD stellt in Wien teils elektrisch zu.** Mindestens 10 E-Fahrzeuge bringen täglich rund 1.500 Pakete im 1. und 2. Bezirk aus. DPD hatte 2024 über 10 Mio. Pakete in Wien. Der City-Hub in Aspern wird von Gebrüder Weiss betrieben. Ziel ist eine vollelektrische Zustellung in allen Landeshauptstädten bis 2027 [P8].
9. **Die Essenslieferung fährt Rad, E-Bike und E-Moped.** Foodora hat rund 3.000 freie Dienstnehmer in Österreich [P9]. In Wien gibt es geschätzt 5.000 E-Mopeds im Lieferdienst [P10, Aggregator, schwache Quelle]. DC-Laden für Autos spielt dort keine Rolle.
10. **Free2move hat erste E-Autos.** Auf der Wien-Seite steht der Opel Mokka Electric, ohne Stückzahl [P11]. 2024 gab es noch kein einziges [Q8]. Die Flotte umfasst rund 1.100 Autos [P11].
11. **Wien Energie baut weiter aus.** 2025 kamen vier neue Schnellladeparks mit bis zu 400 kW dazu (Erdberger Lände, Erdbergstraße, Simmeringer Hauptstraße, Brunner Straße). Am stärksten ausgelastet sind Margaretengürtel, Währinger Gürtel und Verteilerkreis [P12]. Einen eigenen Taxi-Ladepark gibt es nicht. Taxis laden an 7 bis 8 eTaxi-Standplätzen mit 11 kW [P4, Q5].

## Tabelle Flotten

| Flotte | Größe Wien | E-Anteil | Lädt heute wo/bei wem | kWh/Tag Potenzial (öffentl. DC) | Vertragsmodell | Quelle |
|---|---|---|---|---|---|---|
| **Taxi (inkl. Uber/Bolt-Fahrer, Einheitsgewerbe)** | 8.175 Taxis (Jän. 2026) | 655 E (8 %), Vorjahr 229; seit 2025 nur E-Neuzulassung | Wien Energie (Taxi-Tarif, Schnellladeparks, 7–8 eTaxi-Standplätze mit 11 kW), Electra (Uber-Rabatt seit 06/2026), zuhause/Betriebshof | ca. **50 kWh je E-Taxi** [Annahme, Rechnung unten]. Heute 655 × 50 ≈ 33 MWh/Tag, 2030 bei 3.500–6.500 E-Taxis [Annahme] ca. 175–325 MWh/Tag | Rahmenvertrag mit Funkzentrale oder Innung: reservierbare Slots, Flottenkarte, Mindestabnahme kWh/Monat gegen Preisnachlass | Q1, Q2, P1, P4, P5, P6 |
| Taxifunk 40100 / 31300 | Zentralen vermitteln einen Großteil der Wiener Taxis; 40100 hatte 2014 rund 1.850 Autos [P13] | nicht veröffentlicht | wie oben, beide waren Partner im eTaxi-Projekt [P4] | Teil der Taxi-Zeile | Bündler: Zentrale schließt Vertrag, Taxler buchen Slots über die Funk-App | P4, P13 |
| Uber (Plattform) | keine Wien-Zahl gefunden | keine Zahl, aber Kategorie „Electric“ in Wien | **Electra** (exklusiver Rabatt seit 06/2026) | Teil der Taxi-Zeile | für Helix vorerst blockiert; nur ein Zweitpartner wäre denkbar | P1, P2 |
| **Bolt (Plattform)** | keine Wien-Zahl gefunden | keine Zahl | kein Ladepartner in AT gefunden; in DE Vattenfall-Pilot (12/2026) | Teil der Taxi-Zeile | Rabatt-Tarif in der Bolt-App (wie Electra/Uber), Helix bekommt Volumen, Bolt die Fahrerbindung | P3 |
| Post AG | ca. 1.100 Fz. Wien | Zustellung Wien seit Ende 2025 elektrisch | eigene Depots (17 Brief-, 3 Paketbasen) | ≈ 0 öffentlich [Annahme] | höchstens Depot-Laden als Dienstleistung (Bau, Betrieb, Strom) | Q7 |
| DPD | ≥ 10 E-Fz. im 1./2. Bezirk; > 10 Mio. Pakete/Jahr Wien | wachsend, Ziel 100 % E bis 2027 | City-Hub Aspern (Gebrüder Weiss), Depots | gering; Subunternehmer ohne Depot ca. 25–40 kWh je Transporter und Tag [Annahme: 120–150 km × 25 kWh/100 km] | Nachtladen im Depot oder Ladekontingent für Subunternehmer am Hub | P8 |
| Amazon, GLS | keine Wien-Zahlen gefunden | Europa: > 10.000 E-Vans bei Amazon (Ende 2025) | unbekannt | unbekannt | wie DPD | P8 (Suchauszug) |
| Lieferdienste (Foodora, Wolt, Lieferando) | Foodora ca. 3.000 Rider in AT, Lieferando ca. 800–1.000 | E-Bikes und E-Mopeds, ca. 5.000 E-Mopeds in Wien | Akku zuhause oder im Hub | ≈ 0 DC | kein Ankerkunde für DC | P9, P10 |
| Carsharing Free2move | ca. 1.100 Autos | erste E-Autos (Mokka Electric), Zahl unbekannt; 2024: 0 | Grund für Verbrenner laut Free2move: fehlende Ladeinfrastruktur in Wien | 1 E-Auto ca. 15–20 kWh/Tag [Annahme: 100 km × 17 kWh/100 km]. 300 E-Autos ≈ 5–6 MWh/Tag [Annahme] | Kontingent nachts und mittags (Off-Peak), Laden durch Free2move-Personal, Reservierung, Zahlung pro Monat | Q8, P11 |
| WienMobil Auto (sharetoo), ÖBB Rail & Drive | 100 E-Autos bzw. 14 von 74 | 100 % bzw. ca. 19 % | eigene Stationen (AC) | gering | eher nicht, laden an Stationen | Q8 |
| Pflege- und Sozialdienste (Caritas, Volkshilfe, Hilfswerk, FSW) | keine Flottenzahl gefunden | keine Zahl gefunden | vermutlich am Standort (AC) [Annahme] | gering (kurze Wege) [Annahme] | AC-Depotladen und Kombitarif, kein DC-Anker | P14 |
| Handwerk/KMU | keine Zahl gefunden | keine Zahl gefunden | zuhause/Betrieb [Annahme] | gering je Fahrzeug, verstreut | Flottenkarte, kein Anker | Q9 |
| Wiener Linien, Stadtflotten | E-Busse: 13 Linien (25 %), 60 Ladepunkte Siebenhirten | Busse teils E, Rest H2/Diesel | eigene Depots (Wiener Stadtwerke, also Konzern Wien Energie) | 0 für Helix | keiner, Konzern des Wettbewerbers | P7 |

## Top-3 Ankerkunden

**1. Taxifunkzentralen 40100 und 31300 mit der Taxi-Innung**
- Das ist die größte und am schnellsten wachsende DC-Nachfrage in Wien. Seit 2025 sind nur noch E-Taxis erlaubt, und es gibt schon 655 davon [Q1].
- Der Bedarf ist ungelöst: Reservierung fehlt [P4, Q1]. Wien Energie bietet einen Tarif, aber keine garantierte Ladezeit [Q2].
- Die Zentralen bündeln hunderte Betriebe. Ein Vertrag deckt viele Fahrzeuge ab, und die Slots lassen sich über die vorhandene Funk-App buchen [Annahme].
- Angebot: Slot-Reservierung, Hubs an den Ausfallstraßen in den 8 Bezirken mit 600 kW, Mindestabnahme pro Monat gegen einen Preis unter dem Ad-hoc-Tarif.

**2. Bolt als Plattform**
- Uber hat sich Electra gesichert [P1]. Bolt hat in Österreich nichts dergleichen, testet so ein Modell aber gerade in Deutschland [P3]. Das Zeitfenster ist offen.
- Bolt-Fahrer sind Taxler mit Konzession, unterliegen also auch der E-Pflicht [Q6]. Laut Stadt Wien fahren sie mit der neuen Konzession bis 140.000 km im Jahr [P6], also mehr als klassische Taxis.
- Modell: Helix-Rabatt in der Bolt-App. Bolt bindet damit Fahrer, Helix bekommt planbares Volumen. Helix investiert dafür nicht zusätzlich.

**3. Free2move-Carsharing (Füller für die Randzeiten)**
- Free2move begründet seine Verbrenner-Flotte mit fehlender Ladeinfrastruktur [Q8]. Die ersten E-Autos stehen jetzt im Angebot [P11].
- Carsharing-Autos lädt eigenes Personal. Das kann nachts und mittags passieren, wenn Taxis wenig laden [Annahme]. So füllt Free2move die Lücken im Lastprofil des Hubs.
- Modell: festes Kontingent in kWh pro Monat zu festen Zeitfenstern, Vertragslaufzeit 3 bis 5 Jahre [Annahme].

Nicht in den Top-3: Post, Wiener Linien und Pflegedienste laden im eigenen Depot. Essenslieferdienste fahren Rad oder Moped. DPD und Amazon kommen nur über Subunternehmer ohne Depot in Frage. Wie viele solche Subunternehmer es in Wien gibt, ist offen.

## Taxi-Rechnung: Wie viele E-Taxis braucht ein 4×150-kW-Hub?

**Bedarf je E-Taxi und Tag**
- Fahrleistung: 80.000 km/Jahr [P6] ÷ 300 Betriebstage [Annahme] ≈ **265 km/Tag**. Ältere Werte aus VwGH-Verfahren nennen 200–225 km je Fahrtag [P6 Suchauszug]. Rechenwert: **250 km/Tag** [Annahme].
- Verbrauch: 17–19,5 kWh/100 km [P5], mit Winter und Ladeverlust **20 kWh/100 km** [Annahme].
- Ergebnis: **ca. 50 kWh je E-Taxi und Tag**. Bei Zweischicht (140.000 km/Jahr [P6]) sind es ca. 90 kWh [Annahme].

**Bedarf des Hubs**
- 4 Punkte × 150–200 kWh = **600–800 kWh/Tag**.

**Benötigte Stammtaxis**

| Szenario | kWh je Taxi am Hub | Taxis für 600 kWh | Taxis für 800 kWh |
|---|---|---|---|
| Taxi lädt alles am Hub (Einschicht) | 50 | 12 | 16 |
| Taxi lädt 70 % am Hub, Rest zuhause/Standplatz [Annahme] | 35 | 17 | 23 |
| Zweischicht-Taxi, 70 % am Hub [Annahme] | 63 | 10 | 13 |

**Ergebnis:** Ein 4×150-kW-Hub braucht **ca. 12 bis 23 fest gebundene E-Taxis**, je nach Treue. Rechenwert: rund **20 Taxis pro Hub**.

**Plausibilität**
- 200 kWh pro Punkt entsprechen etwa 5 Ladungen à 40 kWh (15–20 Minuten bei 150 kW [P5]), also rund 2 Stunden reiner Ladezeit pro Punkt und Tag. Das ist technisch leicht machbar. Der Engpass ist die Nachfrage, nicht die Leistung.
- Heute gibt es 655 E-Taxis. Bei 20 Taxis je Hub reicht das rechnerisch nur für **ca. 30 Hubs (ca. 130 DC-Punkte)**, und auch nur dann, wenn jedes E-Taxi exklusiv bei Helix lädt. Wien Energie und Electra/Uber konkurrieren um dieselben Fahrzeuge.
- Bis 2030 wächst die Zahl auf 3.500–6.500 E-Taxis [Annahme: 600–1.200 E-Neuzulassungen pro Jahr; 2024 wurden im Schnitt 159 Taxis pro Monat zugelassen, P4]. Mit 20–30 % Marktanteil [Annahme] trägt das 35–100 Taxi-Hubs.

**Folge für den Business Case:** Taxis allein tragen 2027/28 nur wenige Hubs. Bis 2030 könnten sie 150–400 DC-Punkte grundauslasten, allerdings nur mit einem Bündelvertrag über eine Zentrale oder Plattform. Einzelne Taxler zu gewinnen reicht dafür nicht [Annahme].

## Quellen (neu, zusätzlich zu Q1–Q9 in Datei 09)

- **P1** automotive.at, „Electra und Uber kooperieren beim Schnellladen für E-Taxis“, 09.06.2026: https://www.automotive.at/allgemein/electra-und-uber-kooperieren-beim-schnellladen-fuer-e-taxis/
- **P2** BYD Österreich, „BYD x Uber“: https://www.bydauto.at/presse/byd-x-uber-eine-ambitionierte-partnerschaft-mit-attraktiven-angeboten (Herstellerpresse, Datum nicht geprüft)
- **P3** Vattenfall, „Vattenfall und Bolt verbessern Ladeangebot für gewerbliche Fahrer:innen“, Dez. 2026: https://group.vattenfall.com/de/newsroom/pressemitteilungen/2026/vattenfall-und-bolt-verbessern-ladeangebot-fur-gewerbliche-fahrerinnen
- **P4** Wiener Zeitung, „An der Realität vorbei: Wie es mit den E-Taxis läuft“, 02.05.2025: https://www.wienerzeitung.at/a/an-der-realitaet-vorbei-wie-es-mit-der-e-taxi-verordnung-laeuft
- **P5** eTaxi Austria, Erfahrungsbericht „Dekarbonisierung von Taxiflotten“, 2025 (FFG-Projekt; Seiten 17/51, 45/51, 48/51 sowie Kapitel „Erkenntnisse Fahrzeuge“): https://projekte.ffg.at/anhang/6879e4114b612_eTaxiAustria_Erfahrungsbericht_2025.pdf
- **P6** Stadt Wien, Auftragsstudie „Evaluierung des Tarifs für die neue Konzessionsart“ (Jahr nicht geprüft): https://www.wien.gv.at/wirtschaft/standort/pdf/personenbefoerderungsgewerbe-tarife.pdf; ältere Tageskilometer aus VwGH-Entscheidungen im RIS, nur im Suchauszug gelesen
- **P7** Wiener Linien, Eröffnung E-Kompetenzzentrum: https://www.wienerlinien.at/news/eroeffnung-e-kompetenzzentrum; futurezone: https://futurezone.at/digital-life/wiener-linien-e-bus-elektro-omnibus-oeffentlicher-verkehr-kompetenzzentrum-e-mobilitaet/402784261; busplaner.de (57A, April 2026): https://www.busplaner.de/de/news/wien-25-der-buslinien-elektrifiziert-221915.html
- **P8** Logistikhero, „Paketlogistik ohne CO₂ im Zentrum Wiens“: https://www.logistikhero.at/stories/paketlogistik-ohne-co2-im-zentrum-wiens; DPD Depot-Finder 03/2026: https://www.dpd.com/wp-content/uploads/sites/224/2026/03/DPD_Depot-Finder_03.26_screen.pdf; Amazon Europa: https://www.elektroauto-news.net/news/logistik-immer-mehr-e-transporter (nur im Suchauszug gelesen)
- **P9** Falter, 26.03.2025: https://www.falter.at/morgen/20250326/darf-man-noch-bei-foodora-lieferando-und-co-bestellen; Wiener Zeitung zu Wolt: https://www.wienerzeitung.at/a/essenszustellung-bei-wolt-das-funktioniert-nur-mit-uns-auslaendern
- **P10** headtopics (Aggregator, schwache Quelle) zu E-Mopeds auf Radwegen: https://at.headtopics.com/news/foodora-und-wolt-reagieren-auf-neue-gesetzeslage-e-mopeds-87707054
- **P11** Free2move Wien: https://www.free2move.com/at/de/car-sharing/vienna/; carsharing.co.at: https://carsharing.co.at/anbieter-wien/
- **P12** oekonews, Wien Energie Schnellladeparks bis 400 kW: https://oekonews.at/wien-energie-treibt-e-mobilitaet-voran-vier-neue-schnellladeparks-mit-bis-zu-400-kw-ladeleistung+2400+1226118; ORF Wien: https://wien.orf.at/stories/3290569/
- **P13** OTS Taxi 40100, 20.05.2014: https://www.ots.at/presseaussendung/OTS_20140520_OTS0128/taxi-40100-praesentiert-das-erste-e-taxi-in-wien (alt, nur Größenordnung)
- **P14** FSW, anerkannte Einrichtungen Hauskrankenpflege: https://www.fsw.at/p/hauskrankenpflege

Alle Quellen sind urheberrechtlich geschützt. Übernommen wurden nur Fakten, keine Texte. Viele Werte stammen aus Suchauszügen, nicht aus dem vollen Text; das steht jeweils bei der Quelle.
