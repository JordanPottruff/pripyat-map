"""List buildings visible from a camera position, sorted left to right.

Usage:
  python tools/view_from.py LAT LON [CENTRE_BEARING FIELD_OF_VIEW] [MAX_METRES] [--all]

Bearings are compass degrees (0 = north, 90 = east). By default lists residential
blocks (B###) plus major named non-residential landmarks (N###); pass --all to
include minor/unnamed non-residential footprints too.
"""
import csv, math, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
flags = {a for a in sys.argv[1:] if a.startswith("--")}
include_minor = "--all" in flags
only_res = "--res-only" in flags

lat, lon = float(args[0]), float(args[1])
centre = float(args[2]) if len(args) > 3 else None
fov = float(args[3]) if len(args) > 3 else 360.0
limit = float(args[4]) if len(args) > 4 else 1500.0

ident = {r["id"]: r for r in csv.DictReader(open(os.path.join(HERE, "identifications.csv"), encoding="utf-8"))}
rows = []
for b in csv.DictReader(open(os.path.join(HERE, "buildings_base.csv"), encoding="utf-8")):
    dx = (float(b["lon"]) - lon) * 111320 * math.cos(math.radians(lat))
    dy = (float(b["lat"]) - lat) * 110540
    dist, bearing = math.hypot(dx, dy), math.degrees(math.atan2(dx, dy)) % 360
    if dist < 15 or dist > limit:
        continue
    off = ((bearing - centre + 180) % 360 - 180) if centre is not None else bearing
    if centre is not None and abs(off) > fov / 2:
        continue
    i = ident[b["id"]]
    addr = i["address_corrected"] or f'{b["street"]} {b["number"]}'.strip()
    rows.append((off, bearing, dist, b["id"], addr, i["type"], b["storeys"], i["sections"], f'{b["long_m"]}x{b["short_m"]}'))

nr_base_path = os.path.join(HERE, "non_residential_base.csv")
nr_path = os.path.join(HERE, "non_residential.csv")
if not only_res and os.path.exists(nr_base_path) and os.path.exists(nr_path):
    nr_info = {r["id"]: r for r in csv.DictReader(open(nr_path, encoding="utf-8"))}
    for b in csv.DictReader(open(nr_base_path, encoding="utf-8")):
        info = nr_info.get(b["id"], {})
        if not include_minor and info.get("category") == "minor":
            continue
        dx = (float(b["lon"]) - lon) * 111320 * math.cos(math.radians(lat))
        dy = (float(b["lat"]) - lat) * 110540
        dist, bearing = math.hypot(dx, dy), math.degrees(math.atan2(dx, dy)) % 360
        if dist < 15 or dist > limit:
            continue
        off = ((bearing - centre + 180) % 360 - 180) if centre is not None else bearing
        if centre is not None and abs(off) > fov / 2:
            continue
        label = info.get("name_en") or info.get("name_local") or b["osm_kind"]
        if info.get("address"):
            label = f'{label} ({info["address"]})'
        rows.append((off, bearing, dist, b["id"], label, info.get("category", ""), b["storeys"], "", f'{b["long_m"]}x{b["short_m"]}'))

for off, bearing, dist, bid, addr, typ, st, sec, size in sorted(rows):
    print(f"{bearing:5.0f}°  {dist:5.0f} m  {bid}  {addr:42.42}  {typ:14.14} {st:>3} st  ent {sec:3}  {size}")
