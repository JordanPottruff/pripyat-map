"""Project 3D extruded OSM buildings onto a photo to verify GeoGuessr camera & pin coords.

Usage:
  python tools/project_view.py IMAGE OUT.png LAT LON ALT_M HEADING_DEG PITCH_DEG HFOV_DEG [MAX_M] [--all]

Example:
  python tools/project_view.py photos/roof_hs12_east_2015.jpg /tmp/check.png \
      51.411424 30.048782 52 105 -8 62 1200

Outputs:
  1. An overlay image (OUT.png) drawing 3D roof/wall outlines and IDs onto IMAGE.
  2. A stdout table of every projected building inside the frame with normalized (x, y)
     coords suitable for photo_tags.csv, plus compass bearing and distance.
"""
import csv, json, math, os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
flags = {a for a in sys.argv[1:] if a.startswith("--")}
include_minor = "--all" in flags

img_path, out_path = args[0], args[1]
lat0, lon0, alt0 = float(args[2]), float(args[3]), float(args[4])
heading_deg = float(args[5])
pitch_deg = float(args[6])
hfov_deg = float(args[7])
max_dist = float(args[8]) if len(args) > 8 else 1500.0
roll_deg = float(args[9]) if len(args) > 9 else 0.0

im = Image.open(img_path).convert("RGB")
W, H = im.size
# Cap overlay width for fast visual inspection while keeping aspect ratio
if W > 1600:
    nh = int(H * 1600 / W)
    im = im.resize((1600, nh), Image.Resampling.LANCZOS)
    W, H = im.size

overlay = im.convert("RGBA")
draw = ImageDraw.Draw(overlay)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", max(11, W // 110))
    font_sm = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", max(10, W // 130))
except Exception:
    font = font_sm = ImageFont.load_default()

f_px = (W / 2.0) / math.tan(math.radians(hfov_deg / 2.0))
kx = 111320.0 * math.cos(math.radians(lat0))
ky = 110540.0

# Camera basis in ENU (East=+x, North=+y, Up=+z)
hd = math.radians(heading_deg)
pt = math.radians(pitch_deg)
rl = math.radians(roll_deg)

# Forward vector (horizontal heading, then tilted by pitch)
fx = math.sin(hd) * math.cos(pt)
fy = math.cos(hd) * math.cos(pt)
fz = math.sin(pt)

# Right vector (before roll) = normalize(forward x world_up) = (cos(hd), -sin(hd), 0)
rx0, ry0, rz0 = math.cos(hd), -math.sin(hd), 0.0
# Up vector (before roll) = right x forward
ux0 = ry0 * fz - rz0 * fy
uy0 = rz0 * fx - rx0 * fz
uz0 = rx0 * fy - ry0 * fx

# Apply roll
cr, sr = math.cos(rl), math.sin(rl)
rx, ry, rz = cr * rx0 + sr * ux0, cr * ry0 + sr * uy0, cr * rz0 + sr * uz0
ux, uy, uz = -sr * rx0 + cr * ux0, -sr * ry0 + cr * uy0, -sr * rz0 + cr * uz0

def project_pt(e, n, z):
    de, dn, dz = e, n, z - alt0
    cz = de * fx + dn * fy + dz * fz
    if cz <= 1.0:
        return None
    cx = de * rx + dn * ry + dz * rz
    cy = de * ux + dn * uy + dz * uz
    px = W / 2.0 + f_px * (cx / cz)
    py = H / 2.0 - f_px * (cy / cz)
    return (px, py, cz)

res_by_osm = {r["osm"]: r for r in csv.DictReader(open(os.path.join(HERE, "buildings_base.csv"), encoding="utf-8"))}
ident = {r["id"]: r for r in csv.DictReader(open(os.path.join(HERE, "identifications.csv"), encoding="utf-8"))}
nr_by_key, nr_info = {}, {}
if os.path.exists(os.path.join(HERE, "non_residential_base.csv")):
    nr_by_key = {r["key"]: r for r in csv.DictReader(open(os.path.join(HERE, "non_residential_base.csv"), encoding="utf-8"))}
    nr_info = {r["id"]: r for r in csv.DictReader(open(os.path.join(HERE, "non_residential.csv"), encoding="utf-8"))}

feats = json.load(open(os.path.join(HERE, "osm", "buildings.geojson"), encoding="utf-8"))["features"]
candidates = []
for f in feats:
    p = f["properties"]
    e = (p["lon"] - lon0) * kx
    n = (p["lat"] - lat0) * ky
    dist = math.hypot(e, n)
    if dist < 15.0 or dist > max_dist:
        continue
    osm = p.get("osm", "")
    home = res_by_osm.get(osm)
    if home:
        bid = home["id"]
        st = float(home["storeys"] or 5)
        h_m = st * 3.0 + 1.5
        i = ident.get(bid, {})
        label = i.get("address_corrected") or f'{home["street"]} {home["number"]}'.strip()
        kind = "res"
        col = (255, 90, 40, 210) if st >= 16 else ((255, 190, 40, 200) if st >= 9 else (60, 210, 255, 200))
    else:
        nr = nr_by_key.get(osm) or nr_by_key.get(f'{osm}#{p.get("area")}')
        if not nr:
            continue
        info = nr_info.get(nr["id"], {})
        if not include_minor and info.get("category") == "minor":
            continue
        bid = nr["id"]
        raw_st = str(nr.get("storeys") or "").strip()
        try:
            st = max(1.0, float(raw_st))
        except Exception:
            st = 2.0
        # Ferris wheel height ~26m
        if "Колесо" in (nr.get("name") or ""):
            h_m = 26.0
        else:
            h_m = st * 3.2 + 1.0
        label = info.get("name_en") or info.get("name_local") or nr["osm_kind"]
        kind = "nr"
        col = (140, 255, 120, 195)

    g = f["geometry"]
    ring = g["coordinates"][0] if g["type"] == "Polygon" else g["coordinates"][0][0]
    ring_en = [((a - lon0) * kx, (b - lat0) * ky) for a, b in ring]
    c_proj = project_pt(e, n, h_m * 0.65)
    if not c_proj:
        continue
    cx, cy, depth = c_proj
    if not (-W * 0.1 <= cx <= W * 1.1 and -H * 0.1 <= cy <= H * 1.1):
        continue
    bearing = math.degrees(math.atan2(e, n)) % 360
    candidates.append((depth, dist, bearing, bid, label, kind, h_m, ring_en, col, cx, cy))

# Draw back-to-front so nearer wireframes appear on top
candidates.sort(key=lambda x: -x[0])
visible_rows = []
for depth, dist, bearing, bid, label, kind, h_m, ring_en, col, cx, cy in candidates:
    top_pts = [project_pt(e, n, h_m) for e, n in ring_en]
    bot_pts = [project_pt(e, n, 0.0) for e, n in ring_en]
    # Draw roof ring
    for i in range(len(top_pts) - 1):
        a, b = top_pts[i], top_pts[i + 1]
        if a and b:
            draw.line([(a[0], a[1]), (b[0], b[1])], fill=col, width=2)
    # Draw vertical corner edges (sparse if many corners)
    step = max(1, len(top_pts) // 12)
    for i in range(0, len(top_pts), step):
        a, b = top_pts[i], bot_pts[i]
        if a and b:
            draw.line([(a[0], a[1]), (b[0], b[1])], fill=(col[0], col[1], col[2], 120), width=1)
    if 0 <= cx <= W and 0 <= cy <= H:
        r = 4
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=(0, 0, 0, 255))
        draw.text((cx + 5, cy - 6), bid, fill=(0, 0, 0, 230), font=font if kind == "res" else font_sm)
        draw.text((cx + 4, cy - 7), bid, fill=col, font=font if kind == "res" else font_sm)
        visible_rows.append((cx / W, cy / H, dist, bearing, bid, label, kind))

out_img = Image.alpha_composite(im.convert("RGBA"), overlay).convert("RGB")
out_img.save(out_path)
visible_rows.sort(key=lambda r: r[0])
print(f"Saved wireframe overlay {out_path} ({len(visible_rows)} buildings in frame)")
print(f"{'ID':5s} {'x':>6s} {'y':>6s} {'brg':>5s} {'dist':>6s}  Label")
for x, y, dist, brg, bid, label, kind in visible_rows:
    print(f"{bid:5s} {x:6.3f} {y:6.3f} {brg:4.0f}° {dist:5.0f}m  {label}")
