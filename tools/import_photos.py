"""Fill the photos column of identifications.csv.

Takes up to three exterior Wikimedia Commons photos per building from
findings/commons_photos.md, then the catalogue's own photo page if the row has one.
"""
import csv, re
from collections import defaultdict

commons = defaultdict(list)
for line in open("findings/commons_photos.md", encoding="utf-8"):
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) == 6 and re.fullmatch(r"B\d{3}", cells[0]) and "nterior only" not in cells[5]:
        m = re.search(r"\]\((https://commons\.wikimedia\.org/[^)\s]+)\)", cells[2])
        if m and len(commons[cells[0]]) < 3:
            commons[cells[0]].append(m.group(1))

rows = list(csv.DictReader(open("identifications.csv", encoding="utf-8")))
for r in rows:
    catalogue = re.findall(r"https://photobuildings\.com/object/\d+/", r["sources"])
    r["photos"] = " ".join(commons[r["id"]] + catalogue[:2])
with open("identifications.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
print(sum(1 for r in rows if r["photos"]), "buildings with a photo link;", sum(1 for v in commons.values() if v), "with a Commons photo")
