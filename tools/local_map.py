"""Draw the footprints around a camera position, with compass rays, to match against a photo.

Usage: python tools/local_map.py LAT LON OUT.png [RADIUS_M] [FROM_BEARING TO_BEARING]
Homes are labelled with ID, house number and storeys; other buildings are grey.
"""
import csv, json, math, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lat0, lon0, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
radius = float(sys.argv[4]) if len(sys.argv) > 4 else 800
b0, b1 = (float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (0, 360)
kx = 111320 * math.cos(math.radians(lat0))
xy = lambda lon, lat: ((lon - lon0) * kx, (lat - lat0) * 110540)

rows = {r["osm"]: r for r in csv.DictReader(open(os.path.join(here, "buildings_base.csv"), encoding="utf-8"))}
ident = {r["id"]: r for r in csv.DictReader(open(os.path.join(here, "identifications.csv"), encoding="utf-8"))}
fig, ax = plt.subplots(figsize=(14, 14), dpi=110)
for f in json.load(open(os.path.join(here, "osm", "buildings.geojson"), encoding="utf-8"))["features"]:
    p = f["properties"]
    cx, cy = xy(p["lon"], p["lat"])
    if math.hypot(cx, cy) > radius * 1.3:
        continue
    g = f["geometry"]
    ring = g["coordinates"][0] if g["type"] == "Polygon" else g["coordinates"][0][0]
    pts = [xy(a, b) for a, b in ring]
    home = rows.get(p.get("osm") or p.get("id") or "")
    if home is None:
        home = next((r for r in rows.values() if abs(float(r["lat"]) - p["lat"]) < 1e-6 and abs(float(r["lon"]) - p["lon"]) < 1e-6), None)
    if home:
        i = ident.get(home["id"], {})
        ax.fill(*zip(*pts), fc="#f2b28c", ec="k", lw=.6)
        num = (i.get("address_corrected") or (home["street"] + " " + home["number"])).split(" St ")[-1].split(" Ave ")[-1]
        ax.text(cx, cy, f'{home["id"]}\n{num} · {home["storeys"]}st', fontsize=6.5, ha="center", va="center")
    else:
        ax.fill(*zip(*pts), fc="#ccc", ec="#888", lw=.4)
        if p["area"] > 500:
            ax.text(cx, cy, f'{p.get("building:levels") or "?"}st {(p.get("name") or "")[:16]}', fontsize=5, ha="center", va="center", color="#555")
for b in range(0, 360, 10):
    if b0 <= b <= b1:
        r = math.radians(b)
        ax.plot([0, radius * math.sin(r)], [0, radius * math.cos(r)], color="#39f", lw=.5)
        ax.text(radius * 1.03 * math.sin(r), radius * 1.03 * math.cos(r), f"{b}°", color="#06c", fontsize=8, ha="center")
for d in range(200, int(radius) + 1, 200):
    ax.add_patch(plt.Circle((0, 0), d, fill=False, ec="#9cf", lw=.4))
ax.plot(0, 0, "o", color="blue")
ax.set_aspect("equal"); ax.set_xlim(-radius * 1.1, radius * 1.1); ax.set_ylim(-radius * 1.1, radius * 1.1); ax.axis("off")
fig.savefig(out, bbox_inches="tight")
