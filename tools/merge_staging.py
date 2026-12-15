"""Merge staged photos and tags from findings/staging/ into photos.csv and photo_tags.csv.

Usage:
  python tools/merge_staging.py [--dry-run]

Staging files:
  findings/staging/*_photos.csv  (same columns as photos.csv)
  findings/staging/*_tags.csv    (same columns as photo_tags.csv)
"""
import csv, glob, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def path(*p): return os.path.join(HERE, *p)

PHOTO_COLS = ["file", "title", "taken", "camera_lat", "camera_lon", "camera_note", "licence", "author", "source"]
TAG_COLS = ["file", "id", "x", "y", "confidence", "basis"]
CONF_RANK = {"low": 1, "medium": 2, "high": 3}

def main():
    dry = "--dry-run" in sys.argv[1:]
    valid_ids = {r["id"] for r in csv.DictReader(open(path("buildings_base.csv"), encoding="utf-8"))}
    if os.path.exists(path("non_residential_base.csv")):
        valid_ids |= {r["id"] for r in csv.DictReader(open(path("non_residential_base.csv"), encoding="utf-8"))}

    photos = list(csv.DictReader(open(path("photos.csv"), encoding="utf-8")))
    photo_map = {r["file"]: r for r in photos}
    added_photos = 0

    for fn in sorted(glob.glob(path("findings", "staging", "*_photos.csv"))):
        for r in csv.DictReader(open(fn, encoding="utf-8")):
            f = (r.get("file") or "").strip()
            if not f:
                continue
            if not os.path.exists(path("photos", f)):
                print(f"SKIP photo (missing file): {f} from {os.path.basename(fn)}")
                continue
            if f not in photo_map:
                clean = {c: (r.get(c) or "").strip() for c in PHOTO_COLS}
                photos.append(clean)
                photo_map[f] = clean
                added_photos += 1

    tags = list(csv.DictReader(open(path("photo_tags.csv"), encoding="utf-8")))
    tag_map = {(r["file"], r["id"]): idx for idx, r in enumerate(tags)}
    added_tags = 0
    upgraded_tags = 0
    skipped = 0

    for fn in sorted(glob.glob(path("findings", "staging", "*_tags.csv"))):
        for r in csv.DictReader(open(fn, encoding="utf-8")):
            f = (r.get("file") or "").strip()
            bid = (r.get("id") or "").strip()
            if not f or not bid:
                continue
            if f not in photo_map:
                print(f"SKIP tag (unknown photo {f}): {bid} from {os.path.basename(fn)}")
                skipped += 1
                continue
            if bid not in valid_ids:
                print(f"SKIP tag (unknown id {bid}): {f} from {os.path.basename(fn)}")
                skipped += 1
                continue
            try:
                x, y = float(r["x"]), float(r["y"])
                if not (0.0 <= x <= 1.0 and 0.0 <= y <= 1.0):
                    raise ValueError("out of range")
            except Exception:
                print(f"SKIP tag (bad coords {r.get('x')},{r.get('y')}): {f} {bid}")
                skipped += 1
                continue
            conf = (r.get("confidence") or "medium").strip().lower()
            if conf not in CONF_RANK:
                conf = "medium"
            clean = {
                "file": f, "id": bid,
                "x": f"{x:.3f}", "y": f"{y:.3f}",
                "confidence": conf,
                "basis": (r.get("basis") or "").strip(),
            }
            key = (f, bid)
            if key not in tag_map:
                tag_map[key] = len(tags)
                tags.append(clean)
                added_tags += 1
            else:
                cur = tags[tag_map[key]]
                if CONF_RANK[conf] > CONF_RANK.get(cur["confidence"], 0):
                    tags[tag_map[key]] = clean
                    upgraded_tags += 1

    print(f"Merge summary: +{added_photos} photos (total {len(photos)}), +{added_tags} tags, {upgraded_tags} upgraded, {skipped} skipped (total tags {len(tags)})")
    if not dry:
        with open(path("photos.csv"), "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, PHOTO_COLS); w.writeheader(); w.writerows(photos)
        with open(path("photo_tags.csv"), "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, TAG_COLS); w.writeheader(); w.writerows(tags)

if __name__ == "__main__":
    main()
