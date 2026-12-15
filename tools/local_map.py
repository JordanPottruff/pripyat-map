"""Draw building footprints around a camera position, with compass rays, using Pillow.

Usage: python tools/local_map.py LAT LON OUT.png [RADIUS_M] [FROM_BEARING TO_BEARING]

Residential blocks (B###) are orange; named non-residential landmarks (N###) are blue-grey;
minor buildings are light grey. No matplotlib dependency.
"""
import csv, json, math, os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lat0, lon0, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
radius = float(sys.argv[4]) if len(sys.argv) > 4 else 800.0
b0, b1 = (float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (0.0, 360.0)

SIZE = 1600
SCALE = (SIZE * 0.45) / radius
kx = 111320.0 * math.cos(math.radians(lat0))
def to_px(lon, lat):
    x = (lon - lon0) * kx
    y = (lat - lat0) * 110540.0
    return (SIZE / 2.0 + x * SCALE, SIZE / 2.0 - y * SCALE)

def in_cone(b):
    if b0 <= b1:
        return b0 <= b <= b1
    return b >= b0 or b <= b1

res_by_osm = {r["osm"]: r for r in csv.DictReader(open(os.path.join(HERE, "buildings_base.csv"), encoding="utf-8"))}
ident = {r["id"]: r for r in csv.DictReader(open(os.path.join(HERE, "identifications.csv"), encoding="utf-8"))}

nr_by_key = {}
nr_info = {}
nr_base_p = os.path.join(HERE, "non_residential_base.csv")
nr_info_p = os.path.join(HERE, "non_residential.csv")
if os.path.exists(nr_base_p) and os.path.exists(nr_info_p):
    nr_by_key = {r["key"]: r for r in csv.DictReader(open(nr_base_p, encoding="utf-8"))}
    nr_info = {r["id"]: r for r in csv.DictReader(open(nr_info_p, encoding="utf-8"))}

img = Image.new("RGB", (SIZE, SIZE), (250, 249, 245))
draw = ImageDraw.Draw(img)
try:
    font_s = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 11)
    font_xs = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 9)
    font_deg = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 13)
except Exception:
    font_s = font_xs = font_deg = ImageFont.load_default()

# Distance rings
for d in range(200, int(radius) + 1, 200):
    r_px = d * SCALE
    draw.ellipse([SIZE/2 - r_px, SIZE/2 - r_px, SIZE/2 + r_px, SIZE/2 + r_px], outline=(185, 215, 245), width=1)
    draw.text((SIZE/2 + 4, SIZE/2 - r_px + 2), f"{d}m", fill=(100, 140, 190), font=font_xs)

# Compass rays
for b in range(0, 360, 10):
    if in_cone(b):
        rad = math.radians(b)
        x2 = SIZE/2 + radius * SCALE * math.sin(rad)
        y2 = SIZE/2 - radius * SCALE * math.cos(rad)
        w = 2 if b % 30 == 0 else 1
        col = (60, 140, 230) if b % 30 == 0 else (160, 200, 245)
        draw.line([(SIZE/2, SIZE/2), (x2, y2)], fill=col, width=w)
        tx = SIZE/2 + (radius * 1.04) * SCALE * math.sin(rad)
        ty = SIZE/2 - (radius * 1.04) * SCALE * math.cos(rad)
        draw.text((tx - 12, ty - 7), f"{b}°", fill=(20, 90, 180), font=font_deg)

feats = json.load(open(os.path.join(HERE, "osm", "buildings.geojson"), encoding="utf-8"))["features"]
labels = []
for f in feats:
    p = f["properties"]
    dx = (p["lon"] - lon0) * kx
    dy = (p["lat"] - lat0) * 110540.0
    if math.hypot(dx, dy) > radius * 1.15:
        continue
    g = f["geometry"]
    ring = g["coordinates"][0] if g["type"] == "Polygon" else g["coordinates"][0][0]
    pts = [to_px(a, b) for a, b in ring]
    cx, cy = to_px(p["lon"], p["lat"])
    osm = p.get("osm", "")
    home = res_by_osm.get(osm)
    if home:
        i = ident.get(home["id"], {})
        st = int(home["storeys"] or 5)
        fc = (232, 140, 100) if st >= 16 else ((242, 178, 140) if st >= 9 else (180, 212, 238))
        draw.polygon(pts, fill=fc, outline=(40, 40, 40))
        num = (i.get("address_corrected") or (home["street"] + " " + home["number"])).split(" St ")[-1].split(" Ave ")[-1]
        labels.append((cx, cy, f'{home["id"]}\n{num}·{home["storeys"]}st', (20, 20, 20), font_s))
    else:
        nr = nr_by_key.get(osm) or nr_by_key.get(f'{osm}#{p.get("area")}')
        info = nr_info.get(nr["id"], {}) if nr else {}
        cat = info.get("category", "minor")
        if cat != "minor":
            draw.polygon(pts, fill=(195, 208, 220), outline=(80, 95, 115))
            if (p.get("area") or 0) >= 300:
                short_name = (info.get("name_en") or info.get("name_local") or "")[:18]
                labels.append((cx, cy, f'{nr["id"]} {short_name}', (30, 55, 95), font_xs))
        else:
            draw.polygon(pts, fill=(224, 222, 216), outline=(165, 162, 155))

for cx, cy, txt, col, fnt in labels:
    draw.multiline_text((cx, cy), txt, fill=col, font=fnt, anchor="mm", align="center")

# Camera marker
draw.ellipse([SIZE/2 - 7, SIZE/2 - 7, SIZE/2 + 7, SIZE/2 + 7], fill=(20, 80, 230), outline=(255, 255, 255), width=2)
img.save(out)
print(f"Saved {out} ({SIZE}x{SIZE})")
