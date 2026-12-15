"""List what can be seen from a camera position, sorted left to right.

Usage: python tools/view_from.py LAT LON [CENTRE_BEARING FIELD_OF_VIEW] [MAX_METRES]
Bearings are compass degrees (0 = north, 90 = east). Used when matching the
buildings in a photo against the map.
"""
import csv, math, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lat, lon = float(sys.argv[1]), float(sys.argv[2])
centre = float(sys.argv[3]) if len(sys.argv) > 4 else None
fov = float(sys.argv[4]) if len(sys.argv) > 4 else 360
limit = float(sys.argv[5]) if len(sys.argv) > 5 else 1500

ident = {r["id"]: r for r in csv.DictReader(open(os.path.join(HERE, "identifications.csv"), encoding="utf-8"))}
rows = []
for b in csv.DictReader(open(os.path.join(HERE, "buildings_base.csv"), encoding="utf-8")):
    dx = (float(b["lon"]) - lon) * 111320 * math.cos(math.radians(lat))
    dy = (float(b["lat"]) - lat) * 110540
    dist, bearing = math.hypot(dx, dy), math.degrees(math.atan2(dx, dy)) % 360
    if dist < 15 or dist > limit:
        continue
    off = ((bearing - centre + 180) % 360 - 180) if centre is not None else bearing
    if abs(off) > fov / 2 and centre is not None:
        continue
    i = ident[b["id"]]
    addr = i["address_corrected"] or f'{b["street"]} {b["number"]}'.strip()
    rows.append((off, bearing, dist, b["id"], addr, i["type"], b["storeys"], i["sections"], f'{b["long_m"]}x{b["short_m"]}'))
for off, bearing, dist, bid, addr, typ, st, sec, size in sorted(rows):
    print(f"{bearing:5.0f}°  {dist:5.0f} m  {bid}  {addr:38.38}  {typ:14.14} {st:>2} st  ent {sec:3}  {size}")
