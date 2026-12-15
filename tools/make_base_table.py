"""Build buildings_base.csv: one row per residential footprint, with a stable ID.

IDs are kept in osm/id_registry.csv (OSM object -> ID) so they never change once
given out. A footprint not yet in the registry gets the next free number.
"""
import csv, json, math, re, sys

src, dst, reg_path = sys.argv[1], sys.argv[2], sys.argv[3]
RESIDENTIAL = {"apartments", "dormitory"}
STREET_EN = {
    "вулиця Лесі Українки": "Lesi Ukrainky St", "проспект Леніна": "Lenina Ave",
    "вулиця Курчатова": "Kurchatova St", "Спортивна вулиця": "Sportyvna St",
    "вулиця Дружби Народів": "Druzhby Narodiv St", "проспект Будівельників": "Budivelnykiv Ave",
    "вулиця Героїв Сталінграду": "Heroiv Stalinhradu St", "Набережна вулиця": "Naberezhna St",
    "вулиця Сержанта Лазарева": "Lazareva St", "Заводська вулиця": "Zavodska St",
    "вулиця Ентузіастів": "Entuziastiv St", "Гідропроектовська вулиця": "Hidroproektivska St",
    "Семіходська вулиця": "Semikhodska St",
}

# Housing that the map tags as something else (see the "why" column of the file).
EXTRA = {r["osm"]: r["kind"] for r in csv.DictReader(open(sys.argv[4], encoding="utf-8"))}

def metres(ring):
    lat0 = math.radians(ring[0][1])
    return [(x * 111320 * math.cos(lat0), y * 110540) for x, y in ring]

def box(ring):
    """Smallest enclosing rectangle (long side, short side), tried along every edge."""
    pts = metres(ring)
    best = None
    for a, b in zip(pts, pts[1:]):
        ang = math.atan2(b[1] - a[1], b[0] - a[0])
        c, s = math.cos(-ang), math.sin(-ang)
        xs = [p[0] * c - p[1] * s for p in pts]
        ys = [p[0] * s + p[1] * c for p in pts]
        w, h = max(xs) - min(xs), max(ys) - min(ys)
        if best is None or w * h < best[0] * best[1]:
            best = (w, h)
    return max(best), min(best)

def numkey(n):
    m = re.match(r"(\d+)", n or "")
    return (int(m.group(1)) if m else 9999, n or "")

rows = []
for f in json.load(open(src, encoding="utf-8"))["features"]:
    p = f["properties"]
    if p["osm"] in EXTRA:
        p["building"] = EXTRA[p["osm"]]
    if p["building"] not in RESIDENTIAL:
        continue
    ring = f["geometry"]["coordinates"][0]
    long_, short = box(ring)
    street = p.get("addr:street", "")
    rows.append({
        "street_uk": street, "street": STREET_EN.get(street, street),
        "number": p.get("addr:housenumber", ""), "osm_kind": p["building"],
        "storeys": p.get("building:levels", ""), "name": p.get("name", ""),
        "footprint_m2": p["area"], "long_m": round(long_), "short_m": round(short),
        "fill": round(p["area"] / (long_ * short), 2), "corners": len(ring) - 1,
        "lat": p["lat"], "lon": p["lon"], "osm": p["osm"],
    })
rows.sort(key=lambda r: (r["street"] == "", r["street"], numkey(r["number"]), r["lat"]))
registry = {r["osm"]: r["id"] for r in csv.DictReader(open(reg_path, encoding="utf-8"))}
next_free = max((int(v[1:]) for v in registry.values()), default=0) + 1
for r in rows:
    if r["osm"] not in registry:
        registry[r["osm"]] = f"B{next_free:03d}"
        next_free += 1
    r["id"] = registry[r["osm"]]
with open(reg_path, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["osm", "id"]); w.writerows(sorted(registry.items(), key=lambda kv: kv[1]))
rows.sort(key=lambda r: r["id"])
cols = ["id", "street", "number", "osm_kind", "storeys", "footprint_m2", "long_m", "short_m",
        "fill", "corners", "name", "street_uk", "lat", "lon", "osm"]
with open(dst, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, cols); w.writeheader(); w.writerows(rows)
print(len(rows), "residential buildings")
