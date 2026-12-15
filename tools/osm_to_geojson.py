"""Turn the raw OSM extract into a GeoJSON file of building footprints."""
import json, math, sys
import xml.etree.ElementTree as ET

src, dst = sys.argv[1], sys.argv[2]
root = ET.parse(src).getroot()
nodes = {n.get("id"): (float(n.get("lon")), float(n.get("lat"))) for n in root.iter("node")}
ways = {}
for w in root.iter("way"):
    ways[w.get("id")] = (
        [nodes[nd.get("ref")] for nd in w.iter("nd") if nd.get("ref") in nodes],
        {t.get("k"): t.get("v") for t in w.iter("tag")},
    )

def area_m2(ring):
    lat0 = math.radians(sum(p[1] for p in ring) / len(ring))
    pts = [(p[0] * 111320 * math.cos(lat0), p[1] * 110540) for p in ring]
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2

feats = []
def add(kind, oid, ring, tags):
    if len(ring) < 4:
        return
    cx = sum(p[0] for p in ring[:-1]) / (len(ring) - 1)
    cy = sum(p[1] for p in ring[:-1]) / (len(ring) - 1)
    props = dict(tags, osm=f"{kind}/{oid}", area=round(area_m2(ring)), lon=round(cx, 6), lat=round(cy, 6))
    feats.append({"type": "Feature", "properties": props,
                  "geometry": {"type": "Polygon", "coordinates": [ring]}})

for wid, (ring, tags) in ways.items():
    if "building" in tags:
        add("way", wid, ring, tags)
def stitch(parts):
    """Join the outer ways of a relation end to end into closed rings."""
    parts = [list(p) for p in parts if len(p) > 1]
    rings = []
    while parts:
        ring = parts.pop(0)
        while ring[0] != ring[-1]:
            for i, p in enumerate(parts):
                if p[0] == ring[-1]:
                    ring += parts.pop(i)[1:]; break
                if p[-1] == ring[-1]:
                    ring += parts.pop(i)[::-1][1:]; break
            else:
                break
        if ring[0] == ring[-1]:
            rings.append(ring)
    return rings

for r in root.iter("relation"):
    tags = {t.get("k"): t.get("v") for t in r.iter("tag")}
    if "building" in tags:
        outers = [ways[m.get("ref")][0] for m in r.iter("member")
                  if m.get("role") == "outer" and m.get("ref") in ways]
        for ring in stitch(outers):
            add("relation", r.get("id"), ring, tags)
json.dump({"type": "FeatureCollection", "features": feats}, open(dst, "w", encoding="utf-8"), ensure_ascii=False)
print(len(feats), "buildings")
