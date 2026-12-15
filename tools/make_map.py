"""Build map/index.html and map/photos/*.webp from footprints and hand-kept tables.

Inputs:  osm/pripyat.osm, osm/buildings.geojson, buildings_base.csv,
         identifications.csv (residential), types.csv, plans.csv,
         non_residential_base.csv, non_residential.csv, non_residential_categories.csv,
         photos.csv, photo_tags.csv
Outputs: map/index.html + map/photos/*.webp (fast lazy-loaded web assets for GitHub Pages).
         Pass --inline to base64-embed images into a single standalone HTML file.
"""
import base64, csv, io, json, math, os, sys
from PIL import Image
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def path(*p): return os.path.join(HERE, *p)
def table(name): return list(csv.DictReader(open(path(name), encoding="utf-8")))

INLINE = "--inline" in sys.argv[1:]

base = table("buildings_base.csv")
ident = {r["id"]: r for r in table("identifications.csv")}
types = table("types.csv")
plans = table("plans.csv")

nr_base = table("non_residential_base.csv") if os.path.exists(path("non_residential_base.csv")) else []
nr_ident = {r["id"]: r for r in table("non_residential.csv")} if os.path.exists(path("non_residential.csv")) else {}
nr_cats = table("non_residential_categories.csv") if os.path.exists(path("non_residential_categories.csv")) else []

MIME = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png", "gif": "image/gif", "webp": "image/webp"}
for p in plans:
    if INLINE:
        raw = open(path("plans", p["file"]), "rb").read()
        p["data"] = "data:" + MIME[p["file"].rsplit(".", 1)[1].lower()] + ";base64," + base64.b64encode(raw).decode()
    else:
        p["data"] = "../plans/" + p["file"]

by_osm_res = {r["osm"]: r for r in base}
by_key_nr = {r["key"]: r for r in nr_base}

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
    props = f["properties"]
    osm = props["osm"]
    row = by_osm_res.get(osm)
    if row and row["osm"] == osm and row["footprint_m2"] == str(props["area"]):
        homes.append(dict(row, ring=ring, c=xy(float(row["lon"]), float(row["lat"])), **{
            k: v for k, v in ident.get(row["id"], {}).items() if k != "id"}))
    elif not row:
        nr = by_key_nr.get(osm) or by_key_nr.get(f'{osm}#{props["area"]}')
        if nr:
            meta = nr_ident.get(nr["id"], {})
            others.append(dict(nr, ring=ring, c=xy(float(nr["lon"]), float(nr["lat"])), **{
                k: v for k, v in meta.items() if k != "id"}))
        else:
            others.append({"id": "", "ring": ring, "c": xy(props["lon"], props["lat"]),
                           "name": props.get("name", ""), "category": "minor"})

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

photos = table("photos.csv")
web_dir = path("map", "photos")
if not INLINE:
    os.makedirs(web_dir, exist_ok=True)
    expected_web = set()

total_web_bytes = 0
for p in photos:
    src_img = path("photos", p["file"])
    if INLINE:
        im = Image.open(src_img).convert("RGB")
        im.thumbnail((1400, 1400), Image.Resampling.LANCZOS)
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=72)
        p["data"] = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    else:
        stem = os.path.splitext(p["file"])[0]
        web_name = stem + ".webp"
        expected_web.add(web_name)
        dst_img = os.path.join(web_dir, web_name)
        if not os.path.exists(dst_img) or os.path.getmtime(src_img) > os.path.getmtime(dst_img):
            im = Image.open(src_img).convert("RGB")
            im.thumbnail((1400, 1400), Image.Resampling.LANCZOS)
            im.save(dst_img, "WEBP", quality=78, method=4)
        total_web_bytes += os.path.getsize(dst_img)
        p["data"] = "photos/" + web_name

if not INLINE:
    # Remove stale generated webp files no longer in photos.csv
    for fn in os.listdir(web_dir):
        if fn.endswith(".webp") and fn not in expected_web:
            os.remove(os.path.join(web_dir, fn))

data = {
    "box": [x0, y0, x1 - x0, y1 - y0],
    "view": [vx0, vy0, vx1 - vx0, vy1 - vy0],
    "homes": homes,
    "others": others,
    "roads": roads,
    "types": types,
    "nr_cats": nr_cats,
    "plans": plans,
    "photos": photos,
    "tags": table("photo_tags.csv"),
}
html = open(path("tools", "map_template.html"), encoding="utf-8").read()
os.makedirs(path("map"), exist_ok=True)
out = html.replace("/*DATA*/null", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
open(path("map", "index.html"), "w", encoding="utf-8").write(out)
mode = "inline" if INLINE else f"external ({total_web_bytes // 1024} KB across {len(photos)} webp files)"
print(f"{len(homes)} homes, {len(others)} non-residential buildings, {len(roads)} roads, map/index.html = {len(out) // 1024} KB [{mode}]")
