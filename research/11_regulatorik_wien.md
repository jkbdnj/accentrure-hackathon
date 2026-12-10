# 11 Regulatorik und Stadtpolitik Wien (Stand 10.12.2026)

## Kernaussagen
1. **AFIR (EU-VO 2023/1804, Art. 5):** Jeder öffentliche Ladepunkt, der seit 13.04.2024 errichtet wurde, muss Ad-hoc-Laden ohne Vertrag ermöglichen. **Unter 50 kW** reicht ein statischer QR-Code. **Ab 50 kW** braucht es einen Kartenleser oder ein kontaktloses Terminal. Ein Terminal darf mehrere Punkte eines Ladeparks bedienen, ein PIN-Pad ist nicht nötig. Ab 50 kW ist der Ad-hoc-Preis pro kWh (ggf. plus €/min) vor dem Laden an der Säule anzuzeigen. Unter 50 kW gilt die Reihenfolge kWh → Minute → Ladevorgang → Sonstiges. Die Nachrüstpflicht für ältere Punkte ab 50 kW gilt ab **01.01.2027**, laut Sekundärquellen nur für Punkte am TEN-V-Netz und auf sicheren Parkplätzen. (Nationale Leitstelle; netz-trends.de 2026)
2. **Stadt Wien vergibt den öffentlichen Raum faktisch an Wien Energie.** Den Ausbau regelt ein Vertrag zwischen Stadt und Wien Energie, der seit 2017 läuft. Er wurde im **Februar 2026 um bis zu 1.000 Ladestellen und 10 Schnellladeparks** erweitert. Das Ziel ist im Schnitt eine Ladestelle alle 250 m statt 400 m. Eine offene Ausschreibung des Straßenraums für Dritte wurde nicht gefunden. (OTS 19.02.2026)
3. **Markt Wien:** ca. **4.030 öffentliche Ladestellen**, davon betreibt Wien Energie zwei Drittel (Stand 01/2026). In Wien sind **46.271 E-Pkw** zugelassen (31.01.2026). Der Bedarf 2030 wird auf **70.500 bis 100.500 Ladepunkte** geschätzt, öffentliche und private zusammen. (OTS 2026; Wiener Stadtwerke „Stadt am Strom(e)“ 2025)
4. **Parken:** Die Kurzparkzone gilt in ganz Wien Mo–Fr 9–22 Uhr, ein Parkschein kostet **€1,70/30 min**, höchstens 2 h. An E-Ladestellen gilt **8–22 Uhr ein Halte- und Parkverbot**, außer für E-Autos, die gerade laden. **Während des Ladens fällt keine Parkgebühr an.** Nach dem Laden muss das Auto wegfahren. Die Praxis nennt dafür 15 min. (wien.gv.at; BFG-Entscheidung 2023)
5. **Eichrecht AT:** Strom ist nach dem Maß- und Eichgesetz eine eichpflichtige Größe. Wer nach kWh abrechnet, braucht eichrechtskonforme Ladetarifgeräte. Die **Übergangsfrist endete Ende 2025**. Nicht konforme Säulen dürfen nur noch nach Zeit abrechnen oder müssen stillgelegt werden. Es gibt nur wenige vom BEV anerkannte Eichstellen (OVE 2025). Ob die Frist 2026 verlängert wurde, ist nicht geprüft. (Salzburg AG; OVE-Positionspapier 09/2025)

## Zahlen mit Quelle
| Zahl | Quelle |
|---|---|
| AFIR-Schwelle Kartenterminal: 50 kW, Nachrüstung ab 01.01.2027 | nationale-leitstelle.de (AFIR), 2024–26 |
| 4.030 öffentliche Ladestellen Wien, 2/3 Wien Energie | OTS0019, 19.02.2026 |
| +1.000 Ladestellen, +10 Schnellladeparks, 400 m → 250 m | OTS0019, 19.02.2026 |
| Standard-AC Wien Energie: 11 kW, 2 Punkte je Säule | OTS0019, 2026 |
| 2025: 4 Schnellladeparks bis 400 kW, >900 Ladepunkte | Wien Energie Presse, 11.01.2026 |
| 46.271 E-Pkw Wien (31.01.2026) | OTS0019, 2026 |
| Bedarf 2030: 70.500–100.500 Ladepunkte | Wiener Stadtwerke, 2025 |
| Parkschein €1,70/30 min, max. 2 h, Mo–Fr 9–22 | wien.gv.at, 2026 |
| Übergangsfrist Eichrecht endete Ende 2025 | salzburg-ag.at, 2025 |

## Was heißt das für Helix?
**Chancen**
- Unter 50 kW ist Ad-hoc-Zahlung per QR-Code billig umsetzbar. Das passt für AC-Punkte in den Innenbezirken mit 44-kW-Grenze.
- Gratis Parken während des Ladens ist im Kurzparkzonen-Wien ein starkes Kundenargument (€3,40/h gespart). Das Gesetz gibt diesen Vorteil allen Anbietern, Helix kann ihn aber in der Kommunikation nutzen.
- Mit nur zwei Großanbietern ist ein Duopol mit Wien Energie absehbar. [Annahme] Ein Kombitarif aus Haushaltsstrom und Laden für 400.000 Bestandskunden hebt sich von Wien Energie nur über Preis oder Bündelung ab.
- AFIR, Eichrecht und Preisangaben gelten EU- bzw. bundesweit gleich. Ein Konzept, das sie erfüllt, lässt sich 1:1 auf **Graz und Linz** übertragen.

**Risiken**
- **Der Straßenraum ist faktisch an Wien Energie vergeben.** [Annahme] Helix bekommt öffentliche Kerbside-Flächen nur über eine Kooperation mit der Stadt oder eine Ausschreibung. Realistischer sind halböffentliche Flächen: Supermärkte, Parkgaragen, Wohnbau (Wiener Wohnen), Firmenparkplätze.
- DC ab 50 kW braucht ein Kartenterminal. Das bringt Capex und Fixkosten pro Ladepark [Annahme: ein Terminal pro Park].
- Wer nach kWh abrechnet, braucht eichrechtskonforme Hardware. Nur zertifizierte AC/DC-Modelle kaufen und Eichstellen-Engpässe im Zeitplan einplanen.
- Wer nach dem Laden stehen bleibt, wird zur Parkverbots-Sache. Eine Blockiergebühr nach Ladeende ist sinnvoll und muss nach AFIR transparent ausgewiesen werden.

**Abgrenzung zur Konkurrenz**
- Wien Energie besetzt das dichte 11-kW-Netz im Straßenraum. Helix sollte nicht dasselbe Produkt bauen.
- Positionierung [Annahme]: Helix-Hubs auf Partnerflächen mit transparentem kWh-Preis, Ad-hoc-Zahlung per Karte und Rabatt im Kombitarif mit Haushaltsstrom.

## Quellen
- Nationale Leitstelle Ladeinfrastruktur (DE, Bundesgesellschaft): AFIR-Überblick, https://nationale-leitstelle.de/en/bestand-ausbau/afir/
- netz-trends.de, Kartenzahlung ab 2027 (Fachblog, 2026): https://www.netz-trends.de/kartenzahlung-ladesaeulen-bestand-2027/
- Verordnung (EU) 2023/1804 (AFIR), Amtsblatt der EU, frei nutzbar (EUR-Lex)
- Stadt Wien / Wien Energie, OTS-Presseaussendung 19.02.2026 (Pressetext, frei zur Verwendung): https://www.ots.at/presseaussendung/OTS_20260219_OTS0019/
- Wien Energie, Presse 11.01.2026: https://www.wienenergie.at/pressrelease/e-mobilitaet-auf-der-ueberholspur-wien-energie-nahm-2025-vier-neue-schnellladeparks-und-ueber-900-ladepunkte-in-betrieb/
- Wiener Stadtwerke, „Stadt am Strom(e)“ (2025): https://positionen.wienerstadtwerke.at/wissenshub/studien/stadt-am-strome
- Stadt Wien, Kurzparkzonen (Amtsinformation, wien.gv.at, Nutzung mit Quellenangabe): https://www.wien.gv.at/verkehr/kurzparkzonen
- Salzburg AG, Ratgeber Eichrecht (Energieversorger, 2025): https://www.salzburg-ag.at/e-mobilitaet/ratgeber/eichrecht.html
- OVE, Positionspapier Ladetarifgeräte (Fachverband, 09/2025): https://www.ove.at/fileadmin/userdaten/docs/positionspapier/OVE-Positionspapier_Eichvorschriften_Ladetarifgeraete_01.pdf
