"""Holt Partnerstandorte (OSM, ODbL) und Strom-Day-Ahead-Preise AT (aWATTar API, EPEX-Daten).
Neu ausfuehren, um die Daten zu aktualisieren: python src/fetch_data.py
"""
import json, time
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/public/raw"
UA = {"User-Agent": "TU-Wien-Hackathon-Ladeplanung/1.0 (studentisches Projekt, python-requests)"}

MIRRORS = ["https://maps.mail.ru/osm/tools/overpass/api/interpreter", "https://overpass.private.coffee/api/interpreter", "https://overpass.kumi.systems/api/interpreter",
           "https://overpass-api.de/api/interpreter"]

Q = """[out:json][timeout:120];
(
  nwr["shop"="supermarket"]["brand"~"spar|billa|penny",i](48.117,16.18,48.323,16.578);
  nwr["shop"="supermarket"]["name"~"spar|billa|penny",i](48.117,16.18,48.323,16.578);
  nwr["shop"~"furniture|doityourself|hardware"]["brand"~"ikea|xxxlutz|lutz|m.belix|m.max|kika|leiner|obi|bauhaus|hornbach|hagebau",i](48.117,16.18,48.323,16.578);
  nwr["shop"~"furniture|doityourself|hardware"]["name"~"ikea|xxxlutz|m.belix|m.max|obi|bauhaus|hornbach",i](48.117,16.18,48.323,16.578);
  nwr["amenity"="parking"]["parking"~"multi-storey|underground"](48.117,16.18,48.323,16.578);
);
out center tags;"""

# POI-Layer fuer Karte/Heatmap: alle Supermaerkte, Garagen, P+R und Bahnhoefe/U-Bahn
Q_POI = """[out:json][timeout:240];
(
  nwr["shop"~"^(supermarket|convenience)$"](48.117,16.18,48.323,16.578);
  nwr["amenity"="parking"]["parking"~"multi-storey|underground"](48.117,16.18,48.323,16.578);
  nwr["amenity"="parking"]["park_ride"~"yes|true|1",i](48.117,16.18,48.323,16.578);
  nwr["amenity"="parking"]["name"~"P\\+R|Park & Ride|Parken und Reisen|Park\\+Ride",i](48.117,16.18,48.323,16.578);
  nwr["public_transport"="park_ride"](48.117,16.18,48.323,16.578);
  nwr["railway"="station"](48.117,16.18,48.323,16.578);
  nwr["public_transport"="station"]["station"="subway"](48.117,16.18,48.323,16.578);
);
out center tags;"""


def post_overpass(query: str):
    for url in MIRRORS:
        try:
            r = requests.post(url, data={"data": query}, headers=UA, timeout=(10, 300))
            r.raise_for_status()
            r.json()
            return r
        except (requests.RequestException, ValueError) as e:
            print("Overpass nicht erreichbar:", url, type(e).__name__)
    raise SystemExit("Kein Overpass-Server erreichbar")


def fetch_pois():
    r = post_overpass(Q_POI)
    (RAW / "osm_pois_vienna.json").write_text(r.text, encoding="utf-8")
    print("POI Elemente:", len(r.json()["elements"]))


def fetch_osm():
    r = post_overpass(Q)
    (RAW / "osm_partner_sites.json").write_text(r.text, encoding="utf-8")
    print("OSM Elemente:", len(r.json()["elements"]))


def fetch_prices(days=365):
    end = int(time.time() // 3600 * 3600 * 1000) + 36 * 3600 * 1000
    start = end - days * 86400 * 1000
    rows, t = [], start
    while t < end:
        t2 = min(t + 30 * 86400 * 1000, end)
        r = requests.get("https://api.awattar.at/v1/marketdata", params={"start": t, "end": t2}, headers=UA, timeout=60)
        r.raise_for_status()
        rows += r.json()["data"]
        t = t2
    (RAW / "awattar_prices_365d.json").write_text(json.dumps(rows), encoding="utf-8")
    print("Preisstunden:", len(rows))


if __name__ == "__main__":
    fetch_prices()
    fetch_osm()
    fetch_pois()
