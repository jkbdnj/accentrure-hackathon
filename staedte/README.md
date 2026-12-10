# Ladeplan für deine Stadt

Mit diesem Werkzeug planst du für eine andere Stadt, wohin neue öffentliche Ladepunkte kommen. Es rechnet genauso wie der Helix-Plan für Wien.

Für jeden Bezirk vergibt es einen Score aus Einwohnerdichte, Pkw-Bestand, Versorgungslücke, Netzkapazität und Abstand zum eigenen Bestand. Daraus verteilt es die Punkte in Wellen auf echte Garagen aus OpenStreetMap. Für die erste Welle rechnet es den Business Case mit Stage-Gates.

Wien liegt als fertiges Beispiel in `staedte/wien`. `python ladeplan.py rechnen wien` ergibt denselben Plan wie die App: 83 Standorte, 500 Punkte und 7,8 Jahre Payback in Welle 1.

## In fünf Schritten

```
pip install -r requirements.txt
python ladeplan.py neu graz
```

**1. Ordner anlegen.** `neu` kopiert die Vorlage nach `staedte/graz/`. Annahmen und Gewichte kommen aus `config/`.

**2. Zwei Dateien selbst füllen.** Nur diese beiden Dateien musst du selbst besorgen:

| Datei | Inhalt | Woher |
|---|---|---|
| `bezirke.geojson` | Bezirksgrenzen als Polygone, WGS84. Jedes Feature hat eine Bezirksnummer (Ganzzahl). | Open-Data-Portal der Stadt, sonst OSM (`boundary=administrative`, passende `admin_level`) |
| `bezirke.csv` | Eine Zeile je Bezirk, Spalten siehe unten | Statistikamt der Stadt, Verteilnetzbetreiber |

Spalten von `bezirke.csv`:

| Spalte | Bedeutung | Beispiel Wien |
|---|---|---|
| `district_no` | dieselbe Nummer wie in der GeoJSON | 2 |
| `district_name` | Name | Leopoldstadt |
| `pop_density_per_km2` | Einwohner je km² | 5.856 |
| `area_km2` | Fläche in km² | 19,2 |
| `private_pkw` | private Pkw im Bezirk (Zulassungen) | 26.591 |
| `grid_capacity` | Netz für neue Lader: `constrained`, `medium` oder `high` | high |
| `max_new_capacity_kw_per_site` | freie Anschlussleistung je Standort in kW (44, 150, 600 …) | 600 |

Die Netzwerte kommen vom Verteilnetzbetreiber. Fehlen sie, setze `medium` und `150` als vorläufige Annahme und kennzeichne sie so.

**3. Profil einstellen** in `stadt.json`:

- `id_field`: Name des Nummernfelds in der GeoJSON.
- `preiszone`: `AT` oder `DE`, für die aWATTar-Strompreise.
- `wellen`: Punkte je Jahr. `ac` sind AC-Punkte, `hubs` DC-Hubs mit 4 × 150 kW, `boxes` Batterie-DC mit 2 Punkten.
- `gebundene_partner`: Ketten und Betreiber, die schon an einen Ladebetreiber gebunden sind. Sie fallen als Kandidaten raus.
- `freie_ketten`: Fachmärkte, die als Partner in Frage kommen.
- `bestand_punkte` und `bestand_kwh_heute`: eigener Bestand, sonst 0.
- `bestand.csv`: die eigenen Standorte mit `lat` und `lon`. Leer lassen, wenn es keine gibt.

**4. Öffentliche Daten holen.**

```
python ladeplan.py holen graz
```

`holen` lädt aus OpenStreetMap alle Tief- und Hochgaragen, Fachmärkte und Ladestationen im Gebiet der GeoJSON. Dazu kommen die Day-Ahead-Strompreise der letzten 365 Tage von aWATTar. Das dauert ein bis drei Minuten. Mit `--nur osm` oder `--nur preise` lädt es nur einen Teil.

**5. Prüfen und rechnen.**

```
python ladeplan.py pruefen graz
python ladeplan.py rechnen graz
```

`pruefen` meldet fehlende Dateien, falsche Spalten, Bezirksnummern ohne Gegenstück und zu wenige Kandidaten. `rechnen` prüft vorher selbst und schreibt nach `staedte/graz/ergebnis/`:

- `bericht.md`: Plan je Welle, AFIR-Status, Business Case, Gate-Leiter und die Top 10.
- `plan.csv`: alle gewählten Standorte mit Welle, Typ, Punkten, Score und Koordinaten.
- `standorte_bewertet.csv`: alle Kandidaten mit Teilscores.
- `karte.html`: Karte mit Bezirken nach Netzkapazität und Standorten nach Welle.

## Was du anpassen solltest

- **`annahmen.csv`**: Preise, Capex, Opex, Auslastung und Förderung sind auf Wien und Helix kalibriert. Besonders wichtig: `price_ac_net`, `price_dc_net`, `grid_levies` (Netzentgelte der Stadt), `power_price_kw_year`, `opex_wave1`, `capex_wave1_other` und `subscription_income`.
- **Gates**: Die Schalter `gate_*` in `annahmen.csv` gelten auch für andere Städte. Inhaltlich sind sie österreichisch: E-Control-Entwurf zum flexiblen Netzzugang und KVO/THG-Quote. In Deutschland entsprechen ihnen § 14a EnWG und die THG-Quote. Die Beträge prüfst du für deine Stadt.
- **`gewichte.csv`**: Die fünf Gewichte müssen zusammen 1,00 ergeben.
- **Brandschutz und AFIR** kommen als Spalten in `plan.csv`. Die Regeln dahinter stammen aus Wien (MA 37) und der EU-Verordnung 2023/1804. Die örtliche Brandschutzbehörde gibt ihre eigenen Regeln vor.

## Grenzen

- Kandidaten sind nur Garagen und Fachmärkte, die in OpenStreetMap eingetragen sind. Wo OSM lückenhaft ist, fehlen Standorte.
- Wohnhausgaragen (`access=private`) zählen für AFIR nur, wenn die Zufahrt für alle offen ist.
- Für den Score brauchen alle Bezirke Werte. Ein Bezirk ohne Daten fällt aus der Bewertung.
- Der Business Case rechnet nur die erste Welle. Die späteren Wellen folgen nach dem Stage-Gate.
