"""Build map/index.html from the footprints, the base table and the hand-kept tables.

Inputs:  osm/pripyat.osm, osm/buildings.geojson, buildings_base.csv,
         identifications.csv (one row per building), types.csv (one row per type),
         plans.csv (one row per saved drawing in plans/),
         photos.csv and photo_tags.csv (overview photos in photos/ and the buildings marked in them)
Output:  map/index.html (self-contained page, drawings included)
"""
import base64, csv, io, json, math, os
from PIL import Image
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def path(*p): return os.path.join(HERE, *p)
def table(name): return list(csv.DictReader(open(path(name), encoding="utf-8")))

base = table("buildings_base.csv")
ident = {r["id"]: r for r in table("identifications.csv")}
types = table("types.csv")
plans = table("plans.csv")  # drawings saved in plans/, shown in the panel
# The drawings are written into the page itself, so the one file works wherever it is opened.
MIME = {"jpg": "image/jpeg", "png": "image/png", "gif": "image/gif", "webp": "image/webp"}
for p in plans:
    raw = open(path("plans", p["file"]), "rb").read()
    p["data"] = "data:" + MIME[p["file"].rsplit(".", 1)[1]] + ";base64," + base64.b64encode(raw).decode()
by_osm = {r["osm"]: r for r in base}

LAT0, LON0 = 51.4065, 30.0500
KX, KY = 111320 * math.cos(math.radians(LAT0)), 110540
def xy(lon, lat): return [round((lon - LON0) * KX, 1), round(-(lat - LAT0) * KY, 1)]

xs = [xy(float(r["lon"]), float(r["lat"])) for r in base]
x0, x1 = min(p[0] for p in xs) - 200, max(p[0] for p in xs) + 200
y0, y1 = min(p[1] for p in xs) - 200, max(p[1] for p in xs) + 200
def inside(p): return x0 <= p[0] <= x1 and y0 <= p[1] <= y1

homes, others = [], []
for f in json.load(open(path("osm", "buildings.geojson"), encoding="utf-8"))["features"]:
    ring = [xy(*c) for c in f["geometry"]["coordinates"][0]]
    if not any(inside(p) for p in ring):
        continue
    row = by_osm.get(f["properties"]["osm"])
    if row and row["osm"] == f["properties"]["osm"] and row["footprint_m2"] == str(f["properties"]["area"]):
        homes.append(dict(row, ring=ring, c=xy(float(row["lon"]), float(row["lat"])), **{
            k: v for k, v in ident.get(row["id"], {}).items() if k != "id"}))
    elif not row:
        others.append({"ring": ring, "name": f["properties"].get("name", "")})

roads = []
root = ET.parse(path("osm", "pripyat.osm")).getroot()
nodes = {n.get("id"): xy(float(n.get("lon")), float(n.get("lat"))) for n in root.iter("node")}
for w in root.iter("way"):
    tags = {t.get("k"): t.get("v") for t in w.iter("tag")}
    if tags.get("highway") in {"primary", "secondary", "tertiary", "residential", "unclassified", "service", "pedestrian"}:
        line = [nodes[n.get("ref")] for n in w.iter("nd") if n.get("ref") in nodes]
        if any(inside(p) for p in line):
            roads.append({"line": line, "name": tags.get("name:en") or tags.get("name", ""),
                          "minor": tags["highway"] in {"service", "pedestrian"}})

def spread(vals):  # middle 94 % of the homes, so a few outlying blocks do not shrink the town
    v = sorted(vals); return v[int(len(v) * 0.03)] - 250, v[int(len(v) * 0.97)] + 250
(vx0, vx1), (vy0, vy1) = spread(p[0] for p in xs), spread(p[1] for p in xs)
photos = table("photos.csv")  # built into the page too, so it is one file
for p in photos:
    im = Image.open(path("photos", p["file"])).convert("RGB")
    im.thumbnail((1400, 1400))  # keeps the one-file page a manageable size
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=72)
    p["data"] = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
data = {"box": [x0, y0, x1 - x0, y1 - y0], "view": [vx0, vy0, vx1 - vx0, vy1 - vy0], "homes": homes, "others": others, "roads": roads, "types": types, "plans": plans,
        "photos": photos, "tags": table("photo_tags.csv")}
html = open(path("tools", "map_template.html"), encoding="utf-8").read()
os.makedirs(path("map"), exist_ok=True)
out = html.replace("/*DATA*/null", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
open(path("map", "index.html"), "w", encoding="utf-8").write(out)
print(len(homes), "homes,", len(others), "other buildings,", len(roads), "roads,", len(out) // 1024, "KB")
