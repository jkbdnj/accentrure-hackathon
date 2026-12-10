"""Ergänzt web/data.json um den Payback aller 500 Punkte je Vertragskombination.  Aufruf: python web/programm.py

Welle 1 kommt aus src/model.py. Die Wellen 2 bis 4 sind ein Überschlag [Annahme]: dieselben Margen wie Welle 1,
DC 200 bzw. 160 kWh und AC 12 kWh je Punkt und Tag, derselbe Anlauf ab dem Startjahr der Welle.
Laufende Kosten je Punkt der späteren Wellen: 360 € im Jahr, wenn der Partner die AC-Hardware zahlt und wartet
(Helix trägt nur das Backend), sonst wie in Welle 1.
"""
import json
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H.parent / "src"))
import model as M  # noqa: E402

G = ["gate_anchor", "gate_flex", "gate_partner_capex", "gate_kvo"]
YEARS = range(2027, 2047)


def programm(p, a0, gates, sub=0.0):
    a = dict(a0) | gates | dict(subsidy_dc_share=sub)
    bc = M.business_case(p, a, years=len(YEARS))
    ag = M.apply_gates(a)
    net = {y: float(bc["cash"].cashflow.iloc[i]) for i, y in enumerate(YEARS)}
    net[2027] -= bc["capex"]
    cap, ann = bc["capex"], bc["annual_full"]
    opex_pt = 360 if gates["gate_partner_capex"] else a0["opex_wave1"] / (bc["dc_points"] + bc["ac_points"])
    for w in sorted(M.WAVES)[1:]:
        q = p[p.wave == w]
        dc, ac = int(q.dc_points.sum()), int(q.ac_points.sum())
        hubs, box = int((q.site_type == "DC-Hub").sum()), int((q.site_type == "Batterie-DC").sum())
        c = dc * ag["capex_dc_point"] + hubs * ag["capex_grid_hub"] + box * ag["capex_battery_box"] + ac * ag["capex_ac_point"]
        c -= sub * (dc * ag["capex_dc_point"] + hubs * ag["capex_grid_hub"])
        f = (dc * ag["dc_kwh_per_point_day"] * bc["margin_dc"] + ac * ag["ac_kwh_per_point_day"] * bc["margin_ac"]) * 365
        cap += c
        ann += f - (dc + ac) * opex_pt
        net[w] -= c
        for k, y in enumerate(range(w, YEARS.stop)):
            r = ag["ramp_y1"] if k == 0 else ag["ramp_y2"] if k == 1 else (1 + ag["growth_from_y4"]) ** max(0, k - 2)
            net[y] += f * r - (dc + ac) * opex_pt
    cum, pb, curve = 0.0, None, []
    for y in YEARS:
        prev, cum = cum, cum + net[y]
        curve.append(round(cum))
        if pb is None and cum >= 0 and y > YEARS.start:
            pb = (y - YEARS.start) + (-prev) / net[y]
    return dict(pb=round(pb, 2) if pb else None, cap=round(cap), ann=round(ann), curve=curve[:10])


if __name__ == "__main__":
    _, p, _ = M.run()
    a0 = M.load_assumptions()
    f = H / "data.json"
    d = json.loads(f.read_text(encoding="utf-8"))
    for key in d["combo"]:
        r = programm(p, a0, {g: int(ch) for g, ch in zip(G, key)})
        d["combo"][key] |= dict(pb500=r["pb"], cap500=r["cap"], ann500=r["ann"])
    d["curve500"] = programm(p, a0, {g: 1 for g in G})["curve"]
    d["subsidy30_500"] = programm(p, a0, {g: 1 for g in G}, sub=0.3)["pb"]
    f.write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print({k: v["pb500"] for k, v in d["combo"].items()}, d["subsidy30_500"])
