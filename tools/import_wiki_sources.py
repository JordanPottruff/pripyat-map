"""Fold findings/wiki_sources.md (Wikimapia, forum, Wikipedia) into identifications.csv.

Adds build years and entrance counts, and raises confidence to "high" where this
second set of sources names the same series as the catalogue.
"""
import csv, re

TOKEN = {"121-60-25": "121-60-25", "II-60": "II-60", "BPS-6": "БПС-6", "111-96": "96", "84 (9-storey)": "84",
         "111-125": "111-125", "1-447S-17": "447", "85-045/1": "85-045", "111-60-12": "111-60-12"}
YEAR = re.compile(r"((?:by |after |started |early |late |Q\d )*(?:19[678]\d)(?:[-/]\d{2,4})?)")
WM = "https://wikimapia.org/"

rows = list(csv.DictReader(open("identifications.csv", encoding="utf-8")))
byid = {r["id"]: r for r in rows}
n = 0
for line in open("findings/wiki_sources.md", encoding="utf-8"):
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) != 5 or not re.match(r"B\d{3}", cells[0]):
        continue
    said, src = cells[3], cells[4]
    for bid in re.findall(r"B\d{3}", cells[0]):
        r = byid.get(bid)
        if not r:
            continue
        y = YEAR.search(said)
        if y:
            r["year"] = y.group(1).replace("Q", "quarter ")
        e = re.search(r"(\d)-(?:entrance|section)", said)
        if e and r["type"] in ("121-60-25", "121T"):
            r["sections"] = e.group(1)
        tok = TOKEN.get(r["type"])
        if tok and re.search(r"(?<![\d-])" + re.escape(tok), said) and r["confidence"] == "medium":
            r["confidence"] = "high"
        ids = re.findall(r"\[(\d+)\]", src)
        links = " ".join(WM + i for i in ids if WM + i not in r["sources"])
        r["sources"] = (r["sources"] + " " + links).strip()
        n += 1
with open("identifications.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
print(n, "rows updated")
