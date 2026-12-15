"""Validate photos.csv / photo_tags.csv and report photo coverage across B### and N###.

Usage:
  python tools/coverage_report.py [--gaps] [--render-pins OUT_DIR [FILE1 ...]]
"""
import csv, os, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def path(*p): return os.path.join(HERE, *p)
def table(name): return list(csv.DictReader(open(path(name), encoding="utf-8")))

def main():
    args = sys.argv[1:]
    show_gaps = "--gaps" in args
    render_dir = None
    render_files = None
    if "--render-pins" in args:
        idx = args.index("--render-pins")
        render_dir = args[idx + 1]
        render_files = set(args[idx + 2:]) if len(args) > idx + 2 else None

    base_b = {r["id"]: r for r in table("buildings_base.csv")}
    ident = {r["id"]: r for r in table("identifications.csv")}
    base_n = {r["id"]: r for r in table("non_residential_base.csv")} if os.path.exists(path("non_residential_base.csv")) else {}
    nr_info = {r["id"]: r for r in table("non_residential.csv")} if os.path.exists(path("non_residential.csv")) else {}
    photos = table("photos.csv")
    tags = table("photo_tags.csv")

    errors = []
    photo_files = set()
    for i, p in enumerate(photos, 2):
        fn = p["file"]
        if fn in photo_files:
            errors.append(f"photos.csv:{i} duplicate file {fn}")
        photo_files.add(fn)
        if not os.path.exists(path("photos", fn)):
            errors.append(f"photos.csv:{i} missing image photos/{fn}")

    seen_pairs = set()
    tags_by_id = defaultdict(list)
    tags_by_file = defaultdict(list)
    for i, t in enumerate(tags, 2):
        fn, bid = t["file"], t["id"]
        if fn not in photo_files:
            errors.append(f"photo_tags.csv:{i} unknown photo file {fn}")
        if bid not in base_b and bid not in base_n:
            errors.append(f"photo_tags.csv:{i} unknown building ID {bid}")
        if (fn, bid) in seen_pairs:
            errors.append(f"photo_tags.csv:{i} duplicate tag ({fn}, {bid})")
        seen_pairs.add((fn, bid))
        try:
            x, y = float(t["x"]), float(t["y"])
            if not (0.0 <= x <= 1.0 and 0.0 <= y <= 1.0):
                errors.append(f"photo_tags.csv:{i} out-of-range coords ({x}, {y})")
        except Exception:
            errors.append(f"photo_tags.csv:{i} invalid coords ({t['x']}, {t['y']})")
        if t["confidence"] not in ("high", "medium", "low"):
            errors.append(f"photo_tags.csv:{i} invalid confidence {t['confidence']}")
        tags_by_id[bid].append(t)
        tags_by_file[fn].append(t)

    unused_photos = [fn for fn in sorted(photo_files) if not tags_by_file[fn]]
    if unused_photos:
        errors.append(f"{len(unused_photos)} photos in photos.csv have 0 tags: {unused_photos[:5]}")

    print(f"=== VALIDATION: {len(errors)} errors ===")
    for e in errors[:30]:
        print("  ERROR:", e)

    # Residential stats
    b_zero = [bid for bid in sorted(base_b) if not tags_by_id[bid]]
    b_low_only = [bid for bid in sorted(base_b) if tags_by_id[bid] and all(t["confidence"] == "low" for t in tags_by_id[bid])]
    b_one = [bid for bid in sorted(base_b) if len(tags_by_id[bid]) == 1]
    b_two_plus = [bid for bid in sorted(base_b) if len(tags_by_id[bid]) >= 2]
    b_hm = [bid for bid in sorted(base_b) if any(t["confidence"] in ("high", "medium") for t in tags_by_id[bid])]

    print(f"\n=== INVENTORY ===")
    print(f"Photos: {len(photos)} | Total tags: {len(tags)} ({sum(1 for t in tags if t['id'].startswith('B'))} residential, {sum(1 for t in tags if t['id'].startswith('N'))} non-residential)")
    print(f"Residential ({len(base_b)}): {len(base_b) - len(b_zero)}/{len(base_b)} ({100*(len(base_b)-len(b_zero))/len(base_b):.1f}%) covered | {len(b_hm)} high/med | {len(b_two_plus)} with 2+ photos | {len(b_zero)} zero-photo | {len(b_low_only)} low-only | {len(b_one)} single-photo")

    if base_n:
        major_n = [nid for nid, r in nr_info.items() if r["category"] != "minor"]
        n_cov_all = sum(1 for nid in base_n if tags_by_id[nid])
        n_cov_maj = sum(1 for nid in major_n if tags_by_id[nid])
        print(f"Non-residential ({len(base_n)} total, {len(major_n)} notable): {n_cov_all} total tagged | {n_cov_maj}/{len(major_n)} notable tagged")
        by_cat = defaultdict(list)
        for nid, r in nr_info.items():
            by_cat[r["category"]].append(nid)
        for cat in sorted(by_cat):
            ids = by_cat[cat]
            cov = sum(1 for nid in ids if tags_by_id[nid])
            print(f"  {cat:12s}: {cov:3d}/{len(ids):3d} tagged")

    # By building type
    print("\n=== RESIDENTIAL BY TYPE (covered/total | zero | low-only | 2+) ===")
    by_type = defaultdict(list)
    for bid in base_b:
        by_type[ident[bid]["type"] or "(unknown)"].append(bid)
    for typ in sorted(by_type, key=lambda k: -len(by_type[k])):
        ids = by_type[typ]
        z = sum(1 for bid in ids if not tags_by_id[bid])
        lo = sum(1 for bid in ids if tags_by_id[bid] and all(t["confidence"] == "low" for t in tags_by_id[bid]))
        tp = sum(1 for bid in ids if len(tags_by_id[bid]) >= 2)
        print(f"  {typ:16s}: {len(ids)-z:2d}/{len(ids):2d} | zero={z:2d} | low-only={lo:2d} | 2+={tp:2d}")

    if show_gaps:
        print(f"\n=== ZERO-PHOTO RESIDENTIAL ({len(b_zero)}) ===")
        for bid in b_zero:
            addr = ident[bid]["address_corrected"] or f'{base_b[bid]["street"]} {base_b[bid]["number"]}'.strip()
            print(f"  {bid}  {addr:34s}  {ident[bid]['type'] or '?':14s}  {base_b[bid]['storeys']}st  ({base_b[bid]['lat']}, {base_b[bid]['lon']})")
        print(f"\n=== LOW-ONLY RESIDENTIAL ({len(b_low_only)}) ===")
        for bid in b_low_only:
            addr = ident[bid]["address_corrected"] or f'{base_b[bid]["street"]} {base_b[bid]["number"]}'.strip()
            print(f"  {bid}  {addr:34s}  {ident[bid]['type'] or '?':14s}  n={len(tags_by_id[bid])}")

    if render_dir:
        from PIL import Image, ImageDraw, ImageFont
        os.makedirs(render_dir, exist_ok=True)
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
        except Exception:
            font = ImageFont.load_default()
        count = 0
        for p in photos:
            fn = p["file"]
            if render_files and fn not in render_files:
                continue
            ts = tags_by_file[fn]
            if not ts:
                continue
            im = Image.open(path("photos", fn)).convert("RGB")
            im.thumbnail((1400, 1400))
            W, H = im.size
            draw = ImageDraw.Draw(im)
            for t in ts:
                px, py = float(t["x"]) * W, float(t["y"]) * H
                col = (30, 120, 255) if t["id"].startswith("B") else (30, 180, 90)
                if t["confidence"] == "low":
                    col = (230, 140, 20)
                draw.ellipse([px - 6, py - 6, px + 6, py + 6], fill=col, outline=(255, 255, 255), width=2)
                lbl = t["id"]
                draw.rectangle([px + 7, py - 9, px + 7 + len(lbl) * 9, py + 9], fill=(0, 0, 0))
                draw.text((px + 9, py - 8), lbl, fill=(255, 255, 255), font=font)
            im.save(os.path.join(render_dir, fn.rsplit(".", 1)[0] + "_pins.jpg"), "JPEG", quality=85)
            count += 1
        print(f"\nRendered {count} pin verification images to {render_dir}")

    if errors:
        sys.exit(1)

if __name__ == "__main__":
    main()
