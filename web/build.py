"""Baut web/index.html aus template.html, data.json und assets/credits.json.  Aufruf: python web/build.py"""
import json
from pathlib import Path
H = Path(__file__).resolve().parent
t = (H / "template.html").read_text(encoding="utf-8")
d = json.loads((H / "data.json").read_text(encoding="utf-8"))
for s in d["sites"]:
    s["pa"] = s["pa"].replace("Bautraeger", "Bauträger")
cr = [c for c in json.loads((H / "assets/credits.json").read_text(encoding="utf-8")) if (H / c["file"]).exists()]
esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;")
credits = "; ".join(f'<a href="{c["page"]}">{esc(c["title"])}</a> von {esc(c["creator"])}, {c["license"]}, via {c["via"]}' for c in cr)
js = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
(H / "index.html").write_text(t.replace("__DATA__", js).replace("__CREDITS__", credits), encoding="utf-8")
print("ok", len(cr), "Fotos")
