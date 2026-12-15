"""Copy series, year and link from findings/photobuildings.md into identifications.csv.

Only fills rows whose type is still empty, so hand edits are never overwritten.
"""
import csv, re

TYPE = [  # (text the catalogue uses, our short type name)
    ("84-05", "84 (9-storey)"), ("84 (секции 5", "84 (5-storey)"), ("111-96", "111-96"), ("96 (секции", "111-96"),
    ("121-60-25", "121-60-25"), ("121Т", "121T"), ("111-60-11", "111-60-11"), ("111-60-12", "111-60-12"),
    ("111-60-9", "111-60-9"), ("II-60", "II-60"), ("БПС-6", "BPS-6"), ("1-447С-17", "1-447S-17"),
    ("1У-438А-38", "1U-438A-38"), ("111-94-3", "94"), ("161-125-7", "161-125-7"), ("87 (кирпичные)", "87"),
    ("no series", ""), ("125", "125"), ("121", "121"), ("94", "94"), ("84", "84 (9-storey)"),
]
def short(text):
    for key, name in TYPE:
        if text.startswith(key):
            return name
    return ""

found = {}
for line in open("findings/photobuildings.md", encoding="utf-8"):
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) != 8 or not re.match(r"B\d{3}", cells[0]) or cells[2] == "—":
        continue
    for bid in re.findall(r"B\d{3}", cells[0]):
        found[bid] = cells

rows = list(csv.DictReader(open("identifications.csv", encoding="utf-8")))
n = 0
for r in rows:
    c = found.get(r["id"])
    if not c or r["type"]:
        continue
    series = c[5].split(" (object")[0]
    r["type"] = short(series)
    r["year"] = c[4].replace("*", "").strip()
    r["sources"] = " ".join(re.findall(r"https?://\S+", c[6]))
    exact = c[7].startswith("exact")
    r["confidence"] = "medium" if exact and r["type"] else "low"
    note = f"Catalogue lists it as: {series}."
    if not exact:
        note += f" Match to this footprint: {c[7]}."
    r["notes"] = (r["notes"] + " " + note).strip()
    n += 1
with open("identifications.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
print(n, "rows filled")
