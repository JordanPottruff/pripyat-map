# Pripyat residential buildings

A per-building record of the housing in Pripyat: where each block is, what
standard design it was built to, and what a typical floor of that design holds.
Researched 12 December 2026.

## What to open

Online: https://jordanpottruff.github.io/pripyat-map/

| File | What it is |
|---|---|
| `map/index.html` | The map. Every footprint, housing coloured by type; click a block for details. |
| `buildings_base.csv` | One row per housing block from OpenStreetMap: ID, address as mapped, storeys, footprint size, position. Generated, do not edit. |
| `identifications.csv` | One row per block, kept by hand: corrected address, type, confidence, entrances, year, photos, sources, notes. **This is the source of truth.** |
| `types.csv` | One row per building type: description, typical floor, plan and photo links, map colour. Kept by hand. |
| `plans.csv` (kind `reconstruction` = our own drawing, not an original; the map flags it in red) and `plans/` | The saved floor-plan drawings and a table saying which type each belongs to. The map shows them when you click a block. The drawings belong to their sources (listed in the table). |
| `photos.csv`, `photo_tags.csv` and `photos/` | Overview photos (aerial and rooftop) and the buildings marked in each: position in the photo, confidence and the reasoning. `tools/view_from.py` lists what lies in each compass direction from a camera position, which is how the marks were worked out. |
| `findings/` | The raw research notes each result came from. |

IDs (B001…B168) are fixed in `osm/id_registry.csv` and never change. B050 and
B051 are unused.

## Confidence

- **high**: two independent sources name the same type for this address.
- **medium**: one source names it (usually the photobuildings.com catalogue).
- **low**: sources disagree, or the type is taken from the footprint only.

## Rebuilding

```
python tools/osm_to_geojson.py osm/pripyat.osm osm/buildings.geojson
python tools/make_base_table.py osm/buildings.geojson buildings_base.csv osm/id_registry.csv osm/extra_residential.csv
python tools/make_map.py
```

Only the last line is needed after editing `identifications.csv`, `types.csv` or `plans.csv`.
Open `map/index.html` straight from the folder; the drawings and photos are built into it, so it is one file that needs nothing else.
The `import_*.py` scripts loaded the first research results and only fill empty
cells or add to them; they are kept for the record.

## Known gaps

- No type for 7 blocks: the vocational-school dormitory (Lazareva 8), the five
  4-storey houses on Zavodska, and one unaddressed 9-storey block (B161).
- House numbers on OpenStreetMap are wrong in about 20 places; corrected ones
  are in `address_corrected`, matched by position against Wikimapia and the
  Pripyat wiki.
- Floor plans: official drawings found for series 84, II-60, 111-96, BPS-6 and 1-447S-17.
  For the 111-60 five-storey slabs and the 121-60-25 tower only small or
  redrawn plans exist; nothing for 85-045/1 or 111-125.

Map data © OpenStreetMap contributors (ODbL).
