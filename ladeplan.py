"""Ladeplan-Werkzeug: dieselbe Standortplanung wie fuer Helix in Wien, fuer jede andere Stadt.

  python ladeplan.py neu graz        legt staedte/graz/ aus der Vorlage an
  python ladeplan.py holen graz      holt Garagen, Fachmaerkte, Ladepunkte (OpenStreetMap) und Strompreise (aWATTar)
  python ladeplan.py pruefen graz    prueft, ob alle Dateien und Spalten passen
  python ladeplan.py rechnen graz    Bewertung, Plan, Business Case -> staedte/graz/ergebnis/

Anleitung: staedte/README.md. Wien liegt als fertiges Beispiel in staedte/wien.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
import time
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
import model as m  # noqa: E402

STAEDTE = ROOT / "staedte"
UA = {"User-Agent": "Ladeplan-Werkzeug/1.0 (TU-Wien-Hackathon, python-requests)"}
MIRRORS = ["https://overpass-api.de/api/interpreter", "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
           "https://overpass.private.coffee/api/interpreter", "https://overpass.kumi.systems/api/interpreter"]
BEZIRKE_SPALTEN = ["district_no", "district_name", "pop_density_per_km2", "area_km2", "private_pkw",
                   "grid_capacity", "max_new_capacity_kw_per_site"]
NETZ = {"constrained", "medium", "high"}


def ordner(name: str) -> Path:
    return STAEDTE / name.lower()


def profil(name: str) -> dict:
    f = ordner(name) / "stadt.json"
    if not f.exists():
        sys.exit(f"{f} fehlt. Zuerst: python ladeplan.py neu {name}")
    return json.loads(f.read_text(encoding="utf-8"))


def datei(name: str, key: str) -> Path:
    return ordner(name) / profil(name)["dateien"][key]


# ---------- neu ----------
def cmd_neu(name: str):
    ziel = ordner(name)
    if ziel.exists():
        sys.exit(f"{ziel} gibt es schon.")
    shutil.copytree(STAEDTE / "_vorlage", ziel)
    shutil.copy(ROOT / "config/assumptions.csv", ziel / "annahmen.csv")
    shutil.copy(ROOT / "config/weights.csv", ziel / "gewichte.csv")
    j = json.loads((ziel / "stadt.json").read_text(encoding="utf-8"))
    j["name"] = name.capitalize()
    (ziel / "stadt.json").write_text(json.dumps(j, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Angelegt: {ziel}")
    print("Jetzt: bezirke.geojson und bezirke.csv fuellen (staedte/README.md, Schritt 2), dann 'holen'.")


# ---------- holen ----------
def overpass(query: str) -> dict:
    import requests
    for url in MIRRORS:
        try:
            r = requests.post(url, data={"data": query}, headers=UA, timeout=(10, 240))
            r.raise_for_status()
            return r.json()
        except (requests.RequestException, ValueError) as e:
            print("  Overpass nicht erreichbar:", url, type(e).__name__)
    sys.exit("Kein Overpass-Server erreichbar. Spaeter noch einmal versuchen.")


def bbox(name: str) -> str:
    from shapely.geometry import shape
    from shapely.ops import unary_union
    gj = json.loads(datei(name, "geojson").read_text(encoding="utf-8"))
    w, s, e, n = unary_union([shape(f["geometry"]) for f in gj["features"]]).bounds
    return f"{s:.4f},{w:.4f},{n:.4f},{e:.4f}"


def cmd_holen(name: str, nur: str | None = None):
    import requests
    j, bb = profil(name), bbox(name)
    if nur in (None, "osm"):
        print(f"OSM-Kandidaten im Rechteck {bb} ...")
        q = f"""[out:json][timeout:180];
(
  nwr["amenity"="parking"]["parking"~"multi-storey|underground"]({bb});
  nwr["shop"~"furniture|doityourself|hardware"]({bb});
);
out center tags;"""
        data = overpass(q)
        datei(name, "partners").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        print(f"  {len(data['elements'])} Garagen und Fachmaerkte -> {j['dateien']['partners']}")
        print("Bestehende Ladepunkte ...")
        data = overpass(f'[out:json][timeout:180];nwr["amenity"="charging_station"]({bb});out center tags;')
        rows = []
        for e in data["elements"]:
            t = e.get("tags", {})
            lat = e.get("lat", e.get("center", {}).get("lat"))
            lon = e.get("lon", e.get("center", {}).get("lon"))
            cap = pd.to_numeric(t.get("capacity"), errors="coerce")
            rows.append(dict(osm_id=f'{e["type"]}/{e["id"]}', lat=lat, lon=lon, capacity=cap,
                             access=t.get("access", ""), operator=t.get("operator", ""), name=t.get("name", ""),
                             is_public=t.get("access", "") not in
                             ("private", "no", "permit", "employees", "delivery", "residents", "customers")))
        pd.DataFrame(rows).dropna(subset=["lat"]).to_csv(datei(name, "charging"), index=False)
        print(f"  {len(rows)} Ladestationen -> {j['dateien']['charging']}")
    if nur in (None, "preise"):
        zone = j.get("preiszone", "AT").lower()
        print(f"Day-Ahead-Preise {zone.upper()} der letzten 365 Tage (aWATTar) ...")
        end = int(time.time() // 3600 * 3600 * 1000) + 36 * 3600 * 1000
        rows, t = [], end - 365 * 86400 * 1000
        while t < end:
            t2 = min(t + 30 * 86400 * 1000, end)
            r = requests.get(f"https://api.awattar.{zone}/v1/marketdata", params={"start": t, "end": t2},
                             headers=UA, timeout=60)
            r.raise_for_status()
            rows += r.json()["data"]
            t = t2
        datei(name, "prices").write_text(json.dumps(rows), encoding="utf-8")
        print(f"  {len(rows)} Stundenpreise -> {j['dateien']['prices']}")


# ---------- pruefen ----------
def cmd_pruefen(name: str) -> bool:
    j, ok = profil(name), True

    def melde(gut: bool, text: str, hinweis: str = ""):
        nonlocal ok
        ok &= gut
        print(f"  [{'ok' if gut else 'FEHLER'}] {text}" + (f"  -> {hinweis}" if not gut and hinweis else ""))

    print(f"Pruefe {ordner(name)}")
    for key, was in [("geojson", "Bezirksgrenzen"), ("bezirke", "Bezirkstabelle"), ("partners", "OSM-Kandidaten"),
                     ("charging", "bestehende Ladepunkte"), ("prices", "Strompreise"),
                     ("assumptions", "Annahmen"), ("weights", "Gewichte")]:
        f = datei(name, key) if j["dateien"].get(key) else None
        melde(bool(f and f.exists()), f"{was}: {j['dateien'].get(key)}",
              "python ladeplan.py holen " + name if key in ("partners", "charging", "prices") else "README Schritt 2")
    if not ok:
        return False
    gj = json.loads(datei(name, "geojson").read_text(encoding="utf-8"))
    try:
        ids = {int(f["properties"][j["id_field"]]) for f in gj["features"]}
        melde(True, f"{len(ids)} Bezirke in der GeoJSON (Feld {j['id_field']})")
    except (KeyError, ValueError, TypeError):
        melde(False, f"Feld '{j['id_field']}' fehlt oder ist keine Zahl in der GeoJSON",
              "id_field in stadt.json auf das Nummernfeld der Bezirke setzen")
        return False
    b = pd.read_csv(datei(name, "bezirke"))
    fehlt = [c for c in BEZIRKE_SPALTEN if c not in b.columns]
    melde(not fehlt, "Spalten der Bezirkstabelle", f"es fehlen {fehlt}")
    if fehlt:
        return False
    melde(not b[BEZIRKE_SPALTEN].isna().any().any(), "keine leeren Zellen in der Bezirkstabelle")
    melde(set(b.grid_capacity) <= NETZ, "grid_capacity nur constrained/medium/high",
          f"gefunden: {sorted(set(b.grid_capacity) - NETZ)}")
    melde(set(b.district_no) == ids, "Bezirksnummern in Tabelle und GeoJSON gleich",
          f"nur Tabelle {sorted(set(b.district_no) - ids)}, nur GeoJSON {sorted(ids - set(b.district_no))}")
    ch = pd.read_csv(datei(name, "charging"))
    melde({"lat", "lon", "capacity", "is_public"} <= set(ch.columns), f"Ladepunkte-Spalten ({len(ch)} Zeilen)")
    pr = json.loads(datei(name, "prices").read_text())
    melde(len(pr) >= 24 * 300, f"{len(pr)} Stundenpreise (mindestens 7.200)")
    w = pd.read_csv(datei(name, "weights"))
    melde(abs(w.weight.sum() - 1) < 1e-6, f"Gewichte ergeben {w.weight.sum():.2f}", "auf 1,00 bringen")
    if not ok:
        return False
    m.use_city(ordner(name))
    polys, d = m.districts()
    s = m.partner_sites(polys)
    soll = sum(x["ac"] for x in m.WAVES.values()) // 4 + sum(x["hubs"] + x["boxes"] for x in m.WAVES.values())
    melde(len(s) >= soll, f"{len(s)} Kandidaten {s.kind.value_counts().to_dict()}, grob noetig {soll}",
          "Wellen in stadt.json verkleinern oder Mindestabstand senken")
    hub = int(((s.merge(d, on="district_no").max_new_capacity_kw_per_site >= 600) & s.large.values).sum())
    melde(hub > 0 or not any(x["hubs"] for x in m.WAVES.values()),
          f"{hub} Kandidaten fuer DC-Hubs (Garage/Fachmarkt in Bezirk mit 600 kW)")
    print("Alles bereit: python ladeplan.py rechnen " + name if ok else "Bitte die Fehler beheben.")
    return ok


# ---------- rechnen ----------
def karte(name: str, p: pd.DataFrame, d: pd.DataFrame, ziel: Path):
    import folium
    from shapely.geometry import mapping, shape
    gj = json.loads(Path(m.CFG["geojson"]).read_text(encoding="utf-8"))
    for f in gj["features"]:  # Grenzen vereinfachen (~20 m), damit die Karte klein bleibt
        f["geometry"] = mapping(shape(f["geometry"]).simplify(0.0002, preserve_topology=True))
    farbe = {"constrained": "#f4cccc", "medium": "#fff2cc", "high": "#d9ead3"}
    gcap = d.set_index("district_no")["grid_capacity"].to_dict()
    welle = dict(zip(sorted(m.WAVES), ["#d7301f", "#fc8d59", "#4575b4", "#91bfdb", "#555555", "#999999"]))
    mp = folium.Map(location=[p.lat.mean(), p.lon.mean()], zoom_start=12, tiles="cartodbpositron")
    folium.GeoJson(gj, style_function=lambda f: dict(
        fillColor=farbe.get(gcap.get(int(f["properties"][m.CFG["id_field"]])), "#eee"),
        color="#888", weight=1, fillOpacity=0.35)).add_to(mp)
    for _, r in p.iterrows():
        folium.CircleMarker([r.lat, r.lon], radius=9 if r.dc_points else 4 + r.ac_points * 0.5,
                            color=welle.get(r.wave, "#333"), fill=True, fill_opacity=0.85,
                            tooltip=f"{r.wave} · {r.site_type} · {r['name']} · DC {r.dc_points} / AC {r.ac_points} "
                                    f"· Score {r.score:.0f}").add_to(mp)
    mp.save(str(ziel / "karte.html"))


def cmd_rechnen(name: str):
    if not cmd_pruefen(name):
        sys.exit(1)
    m.use_city(ordner(name))
    sites, p, bc = m.run()
    a0 = m.load_assumptions()
    ziel = ordner(name) / "ergebnis"
    ziel.mkdir(exist_ok=True)
    sites.to_csv(ziel / "standorte_bewertet.csv", index=False)
    cols = ["wave", "site_type", "kind", "partner", "name", "district_no", "district_name", "dc_points", "ac_points",
            "power_kw", "afir_status", "brandschutz", "score", "public_points_500m", "lat", "lon"]
    p[[c for c in cols if c in p.columns]].to_csv(ziel / "plan.csv", index=False)
    karte(name, p, m.districts()[1], ziel)

    def pb(b):
        return f"{b['payback_years']:.1f} J." if b["payback_years"] else "> 15 J."
    off, on = {k: 0 for k in m.GATES}, {}
    leiter = [f"| keine Gates | {pb(m.business_case(p, a0 | off))} |"]
    for k, (label, _) in m.GATES.items():
        on[k] = 1
        leiter.append(f"| + {label} | {pb(m.business_case(p, a0 | off | on))} |")
    nb = m.CFG["bestand_punkte"]
    neu = int(p.dc_points.sum() + p.ac_points.sum())
    je_welle = p.groupby("wave").agg(standorte=("name", "size"), dc=("dc_points", "sum"), ac=("ac_points", "sum"))
    pts = p.dc_points + p.ac_points
    w1 = min(m.WAVES)
    bericht = f"""# Ladeplan {m.CFG['name']}

Erzeugt mit `python ladeplan.py rechnen {name}` am {time.strftime('%d.%m.%Y %H:%M')}.

## Plan
- Kandidaten bewertet: {len(sites)} ({', '.join(f'{k} {v}' for k, v in sites.kind.value_counts().items())})
- Neue Ladepunkte: {neu} an {len(p)} Standorten (DC {int(p.dc_points.sum())}, AC {int(p.ac_points.sum())}), dazu {nb} im Bestand = {neu + nb}
- AFIR: sicher öffentlich {int(pts[p.afir_status == 'sicher'].sum())} neue, bedingt {int(pts[p.afir_status != 'sicher'].sum())} (Wohnhausgaragen müssen die Zufahrt öffnen)

| Welle | Standorte | DC | AC |
|---|---|---|---|
""" + "\n".join(f"| {w} | {r.standorte} | {r.dc} | {r.ac} |" for w, r in je_welle.iterrows()) + f"""

## Business Case Welle {w1}
- Capex {bc['capex'] / 1e6:.2f} Mio € ({bc['hubs']} DC-Hubs, {bc['dc_points']} DC, {bc['ac_points']} AC)
- Ergebnis im Volllastjahr {bc['annual_full'] / 1e3:.0f} T€, Marge DC {bc['margin_dc']:.3f} / AC {bc['margin_ac']:.3f} €/kWh
- Payback mit den Gates aus annahmen.csv: **{pb(bc)}**

| Gates (kumuliert) | Payback Welle {w1} |
|---|---|
""" + "\n".join(leiter) + """

## Top 10 Standorte
| Welle | Typ | Name | Bezirk | DC | AC | Score |
|---|---|---|---|---|---|---|
""" + "\n".join(f"| {r.wave} | {r.site_type} | {r['name']} | {r.district_name} | {r.dc_points} | {r.ac_points} | {r.score:.0f} |"
                for _, r in p.sort_values("score", ascending=False).head(10).iterrows()) + """

Dateien: `plan.csv` (alle Standorte mit Welle), `standorte_bewertet.csv` (alle Kandidaten mit Score), `karte.html`.
Alle Annahmen stehen in `annahmen.csv`, die Gewichte in `gewichte.csv`. Beides ändern und neu rechnen.
"""
    (ziel / "bericht.md").write_text(bericht, encoding="utf-8")
    print(f"\n{m.CFG['name']}: {neu} neue Punkte an {len(p)} Standorten (+{nb} Bestand), Payback Welle {w1} {pb(bc)}")
    print(f"Ergebnis: {ziel}  (bericht.md, plan.csv, standorte_bewertet.csv, karte.html)")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("befehl", choices=["neu", "holen", "pruefen", "rechnen"])
    ap.add_argument("stadt")
    ap.add_argument("--nur", choices=["osm", "preise"], help="bei 'holen' nur einen Teil laden")
    x = ap.parse_args()
    {"neu": cmd_neu, "pruefen": cmd_pruefen, "rechnen": cmd_rechnen}.get(x.befehl, lambda n: cmd_holen(n, x.nur))(x.stadt)
