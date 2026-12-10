# 08 Batteriegepufferte Schnelllader und PV-Überdachung

Stand: Recherche am 10.12.2026. Schätzungen und eigene Rechnungen sind als [Annahme] bzw. [Rechnung] markiert.

## Kernaussagen

1. **Ein 44-kW-Anschluss reicht technisch für einen Schnelllader.** Mehrere Serienprodukte laden mit 150 bis 320 kW, obwohl sie nur 22 bis 110 kW aus dem Netz ziehen. Damit passen sie genau in die Grenze der fünf Innenbezirke.
2. **Die Leistung ist kein Engpass mehr, die Energie schon.** 44 kW × 24 h ergeben höchstens ca. 1.056 kWh pro Tag. Bei 40 kWh pro Ladevorgang sind das etwa 25 Schnellladungen pro Tag und Standort, Spitzen fängt der Speicher ab [Rechnung]. Das ist für die Netzplanung jährlich einfach nachzurechnen.
3. **Der Anbietermarkt ist riskant.** FreeWire (Boost Charger) hat 2024 praktisch aufgegeben und wurde in OptiGrid überführt. Numbat (Kempten, rund 140 Mio. EUR Finanzierung) ist insolvent. Zaptec baut nur AC-Wallboxen ohne Speicher. Alpitronic bietet keinen eigenen Speicher an, nur Lastbegrenzung im Verbund mit Fremdspeichern (z. B. FENECON).
4. **Ein Praxisbeispiel steht in Wien:** Electra Simmering (1110, seit 08/2025) hat 8 DC-Punkte mit bis zu 300 kW und einen Pufferspeicher mit 436 kWh. Smatrics/Wien Energie betreibt am Verteilerkreis Favoriten einen Verbund-Speicher.
5. **PV-Überdachung ergänzt, ersetzt aber nicht.** Pro Stellplatz sind ca. 3 kWp möglich, das ergibt ca. 3.000 kWh im Jahr. Das deckt nur etwa 75 Schnellladungen à 40 kWh pro Stellplatz und Jahr [Rechnung]. PV wirkt also vor allem als Image- und Kostenbaustein, nicht als Netzersatz.

## Zahlen mit Quelle

| Produkt / Thema | Netz | Ausgang | Speicher | Quelle |
|---|---|---|---|---|
| ADS-TEC ChargeBox | 39–110 kW (EU) | 320 kW (2×160) | 140 kWh netto | energieloesung.de, ads-tec-energy.com (2025) |
| ADS-TEC ChargePost | 22–87 kW | bis 300 kW | 201 kWh, Werbeflächen, Fokus Innenstadt | pv-magazine.de / energieloesung (2024/25) |
| XCharge GridLink | 22 oder 44 kW | 194 kW (offgrid 150 kW) | 215 kWh LFP, auf 430 kWh erweiterbar | ampion.at, schwartzpr.de (2025) |
| Numbat (insolvent) | ca. 80–100 kW Hausnetz | 2×150 kW | 200 kWh | vision-mobility.de (2023), energate (2024) |
| FreeWire Boost | Niederspannung | – | – | automotivedive.com (2024): 113 Kündigungen, Schließung des Hauptsitzes |

- **Kosten:** Die Händler nennen für die ChargeBox den Preis „auf Anfrage“. Ein Suchtreffer bei energieloesung.at zeigte ca. 185.000 EUR für die ChargeBox mit 140 kWh. Das ließ sich nicht verifizieren, die Seite ist offline [Annahme: 180–220 TEUR pro Einheit ohne Tiefbau]. Für GridLink gibt es keinen öffentlichen Preis.
- **Ersparnis:** ADS-TEC nennt in einem US-Fallbeispiel (Ellensburg, WA) 57 % weniger Leistungsentgelt, also 68.000 USD pro Jahr (Broschüre ads-tec-energy.com).
- **PV-Carport:** ca. 3–4,5 kWp pro Stellplatz (carport.at). In Österreich bringt das 900–1.100 kWh pro kWp und Jahr. Ein Beispiel rechnet mit 1.800 EUR/kWp und 9–13 Jahren Amortisation (Power2Drive-Flyer, photovoltaik-bw.de 2023).

## Was heißt das für Helix?

**Chancen**
- Das Geschäftsmodell „Schnelllader ohne Netzausbau“ ist das Einzige, das Ultraschnellladen in den Bezirken 1, 5, 6, 7 und 8 überhaupt erlaubt. Das ist ein begründbares Alleinstellungsmerkmal für den CEO.
- Helix ist selbst Versorger und kann den Speicher doppelt nutzen: tagsüber zum Laden, nachts zum Nachladen zu günstigen Tarifen. Dazu kommen Netzdienstleistungen (Rückspeisung bei ChargePost und GridLink) [Annahme: Zusatzerlös].
- Die Lösung lässt sich auf Graz und Linz übertragen, weil es dort dieselben Netzengpässe gibt. Electra ist dort bereits aktiv.
- Die Werbeflächen (ChargePost, GridLink-Screen) bringen Zusatzerlöse für den CFO.

**Risiken**
- Investition pro Ladepunkt ca. 90–110 TEUR statt ca. 40–60 TEUR für einen 150-kW-Lader ohne Speicher [Annahme]. Das belastet die 8-Jahres-Amortisation.
- Der Speicher altert; GridLink gibt 5 Jahre Garantie (ampion.at). Bei 8 Jahren Laufzeit ist ein Tausch einzuplanen [Annahme].
- Die Insolvenzen von Herstellern (Numbat, FreeWire) zeigen das Lieferantenrisiko. Deshalb nur etablierte Anbieter wählen: ADS-TEC hat über 1.500 Anlagen installiert.
- Die Tagesenergie ist begrenzt (siehe Kernaussage 2). Für Taxi- oder Flottenhubs reicht das nicht.

**Abgrenzung zur Konkurrenz**
- Smatrics/EnBW, Electra und Ionity bauen große HPC-Parks in Außenbezirken (z. B. Liesing, Simmering, Penzing).
- Helix könnte „Schnellladen im Grätzel“ besetzen: 1–2 batteriegepufferte Punkte an vielen kleinen Innenstadt-Standorten, wo die Konkurrenz am Netz scheitert. In den 600-kW-Bezirken braucht es dagegen keinen Speicher, dort ist die netzgebundene Ladung billiger.

## Quellen

| Quelle | Herausgeber / Lizenz |
|---|---|
| https://www.ads-tec-energy.com/products/charging/system | ADS-TEC Energy, Herstellerangabe, (c) |
| https://www.ads-tec-energy.com/fileadmin/Docs/product_data/ADS_TEC_Energy_ChargeBox_Brochure_US.pdf | ADS-TEC Energy, Broschüre, (c) |
| https://www.energieloesung.de/p/ads-tec-energy-chargebox-dc-ladesaeule-bis-320-kw-mit-externem-batteriespeicher-140-kwh_EL1005122 | energieloesung.de, Händler, (c) |
| https://www.ampion.at/xcharge | Ampion (AT), Händler, (c) |
| https://schwartzpr.de/newsroom/xcharge/xcharge-fuehrt-gridlink-europaweit-ein-mit-proprietaerer-batterietechnologie-fuer-mehr-sicherheit/ | XCharge-Pressemitteilung, 2025, (c) |
| https://www.energate-messenger.com/news/246334/charging-technology-start-up-numbat-insolvent | energate messenger, 2024, (c) |
| https://vision-mobility.de/en/news/vm-visit-numbat-fast-charger-for-allgau-and-for-everyone-238126.html | Vision Mobility, 2023, (c) |
| https://automotivedive.com/news/freewire-technologies-near-terminating-operations/716444 | Automotive Dive, 2024, (c) |
| https://www.energizeinnovation.fund/projects/freewire-boost-20-development-and-demonstration-project | California Energy Commission / EIF, (c) |
| https://ecarandbike.com/erster-schnelladestandort-von-electra-in-wien/ | ecarandbike, 2025, (c) |
| https://ecarandbike.com/smatrics-enbw-und-wien-energie-erweitern-den-ersten-ultra-schnellladestandort-oesterreichs/ | ecarandbike, 2024, (c) |
| https://www.photovoltaik-bw.de/fileadmin/user_upload/Themen/Photovoltaik-Parkplaetze/Downloads/P2DEU2023_Flyer_PV-Parkplatz-end.pdf | Photovoltaik-Netzwerk BW, 2023, (c) |
| https://www.carport.at/photovoltaik | carport.at, Anbieter, (c) |
| https://docs.fenecon.de/en/emobility/Installationsanleitung_Alpitronic.html | FENECON, Handbuch, (c) |
