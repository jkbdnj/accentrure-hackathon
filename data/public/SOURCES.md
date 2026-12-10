# Quellen – öffentliche Daten je Wiener Gemeindebezirk (1–23)

Abrufdatum aller Dateien: **10.12.2026**. Rohdateien unverändert in `raw/`. Aufbereitung: `build.py` (Aufruf: `python build.py data/public`), Bezirksnummer = `DISTRICT_CODE // 100 - 900`.

## Rohdaten (`raw/`)

| Datei | Herausgeber | URL | Stand | Lizenz |
|---|---|---|---|---|
| `bezirksgrenzen_wien.geojson` | Stadt Wien – data.wien.gv.at (Bezirksgrenzen, WFS `ogdwien:BEZIRKSGRENZEOGD`) | https://data.wien.gv.at/daten/geo?service=WFS&request=GetFeature&version=1.1.0&typeName=ogdwien:BEZIRKSGRENZEOGD&srsName=EPSG:4326&outputFormat=json | AKT_TIMESTAMP 2026-11-26 | CC BY 4.0 (Stadt Wien – data.wien.gv.at) |
| `wien_bez_bevoelkerungsdichte_2002f.csv` | Stadt Wien, MA 23 (Datensatz „Bevölkerungsdichte seit 2002 – Bezirke Wien“, data.gv.at-ID dc56ea9e-57be-47d5-ab50-d1e74fda7118) | https://www.wien.gv.at/gogv/l9ogdviebezbizpopden2002f | letzter Stichtag 01.01.2025 | CC BY 4.0 (Stadt Wien – data.wien.gv.at) |
| `wien_bez_pkw_kw_2011f.csv` | Stadt Wien, MA 23, Datenbasis Statistik Austria Kfz-Bestand („Pkw-Bestand nach Kilowatt Leistung seit 2011 – Bezirke Wien“, ID 3828fd26-5284-444b-ba25-a68a84e91bdf) | https://www.wien.gv.at/gogv/l9ogdviebeztecsexvehkw2011f | letzter Stichtag 31.12.2025 | CC BY 4.0 (Stadt Wien – data.wien.gv.at) |
| `osm_charging_stations_wien.json` | OpenStreetMap-Mitwirkende, Overpass API (Mirror `maps.mail.ru`, da overpass-api.de nicht antwortete und kumi.systems 504 lieferte) | Query: `nwr["amenity"="charging_station"](48.11,16.17,48.33,16.58); out center tags;` | OSM-Stand 2026-12-10T09:14Z | ODbL 1.0 („© OpenStreetMap-Mitwirkende“) |
| `osm_pois_vienna.json` | OpenStreetMap-Mitwirkende, Overpass API (`overpass-api.de`) | Query in `src/fetch_data.py` (`Q_POI`): Supermaerkte (`shop~supermarket|convenience`), Garagen (`amenity=parking` + `parking~multi-storey|underground`), P+R (`park_ride=yes`, `public_transport=park_ride`, Name „P+R / Park & Ride / Parken und Reisen“), Bahnhoefe (`railway=station`), U-Bahn (`station=subway`); Bounding Box Wien | OSM-Stand 2026-12-10 | ODbL 1.0 („© OpenStreetMap-Mitwirkende“) |
| `statistik_austria_kfz_bestand_2025_presse.pdf` | Statistik Austria, Pressemitteilung Kfz-Bestand 2025 | https://www.statistik.at/fileadmin/announcement/2026/02/20260224KfzBestand2025.pdf | 31.12.2025 | Statistik Austria, Nutzung mit Quellenangabe (CC BY 4.0 lt. Nutzungsbedingungen statistik.at) – bitte vor Veröffentlichung prüfen |

## Aufbereitete Dateien (`data/public/`)

### `population_density_2025.csv`
Spalten: `district_no,district_name,year,ref_date,population,area_km2,pop_density_per_km2,area_km2_geojson_check`. Jahr 2025 (Stichtag 01.01.2025, aktuellster Wert im Datensatz). Quelle: Bevölkerungsdichte-CSV (Einwohner, Fläche, Dichte direkt übernommen, deutsche Zahlenformate umgewandelt).
Geprüft: Summe 2.028.289 Einw. ≈ Gesamtwert Wien; Fläche stimmt mit `FLAECHE` aus dem GeoJSON auf 0,01 km² überein (Spalte `area_km2_geojson_check`).

### `car_stock_2025.csv`
Spalten: `district_no,district_name,year,ref_date,pkw_total,pkw_owner_female,pkw_owner_male,pkw_owner_sex3,pkw_per_1000_pop_assumption_mixed_dates`. Stichtag 31.12.2025. `pkw_total` = Summe aller kW-Klassen über alle Besitzer-Kategorien (SEX 1/2/3).
Geprüft: Summe Bezirke 1–23 = 732.728 Pkw (Codes 991xx–993xx im Rohfile sind keine Bezirke und wurden weggelassen). Annahmen: SEX=1 männlich, 2 weiblich, 3 vermutlich juristische Personen/Firmen (nicht im File dokumentiert; Innere Stadt hat dort sehr hohe Werte → Firmensitze, Pkw-Dichte dort nicht als Wohnbevölkerungs-Kennzahl lesen). `pkw_per_1000_pop…` ist abgeleitet und mischt Stichtage (Pkw 31.12.2025 / Bevölkerung 01.01.2025).
**Fehlt: Elektro-Pkw (BEV) je Bezirk.** Kein freier OGD-Datensatz gefunden; Stadt-Wien-Tabellen nach Kraftstoff nur für ganz Wien, Statistik Austria nach Kraftstoff frei nur je Bundesland (Bezirke nur in kostenpflichtiger Publikation/STATcube). Laut Statistik-Austria-Pressemitteilung (Suchergebnis, PDF in `raw/`) lag der E-Pkw-Anteil in Wien am 31.12.2025 bei 6,1 % – ein Bezirkswert daraus wäre nur eine Annahme (gleicher Anteil überall) und wurde nicht eingetragen.

### `osm_charging_stations_vienna_2026-12-10.csv`
Eine Zeile je OSM-Objekt mit `amenity=charging_station` innerhalb Wiens: `osm_type,osm_id,lat,lon,district_no,district_name,access,capacity,max_socket_output_kw,sockets,operator,network,name,is_public`. Ways/Relations über ihren Mittelpunkt (`out center`). Bezirkszuordnung per eigenem Punkt-in-Polygon-Test (Ray-Casting, mit Löchern) gegen die Bezirksgrenzen.
924 Objekte in der Bounding-Box, 803 liegen in Wien. `is_public` = false bei access ∈ {private, no, permit, employees, delivery, residents}; fehlendes access zählt als öffentlich (Annahme).

### `charging_stations_osm_by_district_2026.csv`
Spalten: `district_no,district_name,year,ref_date,osm_public_stations,osm_stations_with_capacity,osm_capacity_sum_tagged,osm_points_est_assumption,osm_stations_ge_50kw,osm_stations_with_power_tag,osm_nonpublic_stations`. Stand 10.12.2026.
- `osm_public_stations`: 768 öffentliche Stationen gesamt.
- `capacity` nur bei 561 Stationen getaggt; `osm_points_est_assumption` = Summe capacity, fehlende Werte als 1 Ladepunkt angenommen (**Annahme**, unterschätzt eher).
- Leistung (`socket:*:output`) nur bei 514 Stationen; `osm_stations_ge_50kw` zählt nur getaggte → Untergrenze.
- OSM ist nicht vollständig/amtlich. E-Control-Ladestellenverzeichnis wurde aus Zeitgründen nicht abgerufen (Abgleich empfohlen).

## Nicht beschafft (Priorität 4)
Haushalte/Wohnungen, Arbeitsplätze/Pendler und Kurzparkzonen je Bezirk wurden in der verfügbaren Zeit nicht geladen. Kandidaten: data.gv.at „Bevölkerung nach Lebensform seit 2012 – Bezirke Wien“ (https://www.wien.gv.at/gogv/l9ogdviebezpopsexhhstatus2012f, ungeprüft), Kurzparkzonen-WFS auf data.wien.gv.at.
