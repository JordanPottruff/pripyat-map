# Pripyat buildings map

A per-building record of the housing and civic architecture in Pripyat: where each
block is, what standard design or civic function it served, what a typical floor of
each housing design holds, and geolocated historical and modern photos pinning every
identifiable building.

## What to open

Online: https://jordanpottruff.github.io/pripyat-map/

| File | What it is |
|---|---|
| `map/index.html` & `map/photos/` | The interactive map. Every residential (`B001`–`B168`) and non-residential (`N001`–`N454`) footprint is clickable, coloured by housing series or civic category, with lazy-loaded WebP photos in `map/photos/`. |
| `buildings_base.csv` | One row per residential block from OpenStreetMap: ID, address as mapped, storeys, footprint size, position. Generated, do not edit. |
| `identifications.csv` | One row per residential block, kept by hand: corrected address, type, confidence, entrances, year, photos, sources, notes. **Source of truth for housing.** |
| `types.csv` | One row per residential building type: description, typical floor, plan and photo links, map colour. Kept by hand. |
| `non_residential_base.csv`, `non_residential.csv`, `non_residential_categories.csv` | All 454 non-residential OSM footprints inside the town box (`N001`–`N454`), categorized into Education, Culture/Leisure, Healthcare, Retail/Services, Civic/Admin, Industrial/Utilities, and Minor. `non_residential.csv` is kept by hand. |
| `plans.csv` (kind `reconstruction` = our own drawing, not an original; the map flags it in red) and `plans/` | Saved floor-plan drawings and a table saying which type each belongs to. |
| `photos.csv`, `photo_tags.csv` and `photos/` | Full-resolution archive photos (tracked via Git LFS in `.gitattributes`) and verified building pins (`B###` and `N###`): normalised `(x, y)` position, confidence, and geometric/source basis. |
| `tools/` | Build and GeoGuessr verification scripts: `make_map.py` (external WebP by default; `--inline` for single-file HTML), `make_non_residential.py`, `view_from.py` (compass bearings), `local_map.py` (top-down footprint + compass rays), `project_view.py` (3D OSM wireframe perspective matcher), `coverage_report.py` (validator, coverage report, and pin-overlay renderer), and `merge_staging.py`. |
| `findings/` | Research notes each result came from, including `detective_notes.md` (PMK-169 / `B161` / `B059` identifications) and `non_residential_notes.md`. |

IDs (`B001`…`B168`, `B050`/`B051` unused) are fixed in `osm/id_registry.csv`, and
non-residential IDs (`N001`…`N454`) are fixed in `osm/non_residential_registry.csv`.

## Coverage summary

- **Residential (`166` blocks):** **166 / 166 (100%)** have a building type and **166 / 166 (100%)** are photographed with ≥3 verified photos (`165 / 166` with ≥4; all 166 have at least one `high`-confidence tag).
- **Non-residential (`454` footprints, `239` notable civic/commercial/industrial):** **176 / 239** notable buildings photographed, including **24 / 24** culture/leisure landmarks, **34 / 34** schools/kindergartens, **21 / 22** healthcare buildings, **15 / 18** civic/admin buildings, **42 / 51** retail/service buildings, and **40 / 90** industrial structures (including Jupiter Factory and PMK-169).
- **Photo inventory:** **487** verified photos across **3,460** building tags (`2,456` residential, `1,004` non-residential), combining Wikimedia Commons, PastVu (1970s–1996), Pripyat Fandom Wiki, archived 1982–2019 drone/helicopter/street video frames, and field reports.

## Confidence

- **high**: two independent sources name the same type/location, or unambiguous 3D wireframe / visual match.
- **medium**: one source names it, or strong geometric match with minor distance/occlusion caveats.
- **low**: sources disagree, inferred from footprint only, or distant/partially occluded.

## Rebuilding

```bash
python3 tools/osm_to_geojson.py osm/pripyat.osm osm/buildings.geojson
python3 tools/make_base_table.py osm/buildings.geojson buildings_base.csv osm/id_registry.csv osm/extra_residential.csv
python3 tools/make_non_residential.py
python3 tools/coverage_report.py
python3 tools/make_map.py
```

Only `python3 tools/make_map.py` is needed after editing `identifications.csv`,
`non_residential.csv`, `types.csv`, `plans.csv`, `photos.csv`, or `photo_tags.csv`.
It writes `map/index.html` (~1.4 MB) plus lazy-loaded WebP thumbnails in `map/photos/`
(kept in regular git so legacy GitHub Pages serves them directly, while full-resolution
originals in `photos/` are configured for Git LFS in `.gitattributes`). Pass `--inline`
to embed everything into a single standalone HTML file.

## Known gaps & notes

- House numbers on OpenStreetMap are wrong in about 20 places; corrected addresses
  are in `address_corrected`. The five far-west blocks formerly labelled "Zavodska St / RMK-169"
  (`B147`–`B150`, `B162`) are actually the Novoshepelychi **PMK-169** residential settlement
  (`B147` is 3 storeys, `B162` is 5 storeys; see `findings/detective_notes.md`).
- Floor plans: official drawings found for series 84, II-60, 111-96, BPS-6 and 1-447S-17.
  For the 111-60 five-storey slabs and the 121-60-25 tower only small or redrawn plans exist;
  nothing for 85-045/1, 111-125, or the PMK-169 brick blocks.

Map data © OpenStreetMap contributors (ODbL).
