# Detective Investigation Notes — Zavodska St / PMK-169 (B147–B150, B162), B161, B059 & Non-Residential Identifications

Investigation conducted for `JordanPottruff/pripyat-map` (Worker 5).

---

## 1. Zavodska St & Far-West Cluster (`B147`, `B148`, `B149`, `B150`, `B162`)

### Executive Summary: The "Zavodska / RMK-169" Mystery Solved

**None of B147–B150 or B162 are on Zavodska Street in Pripyat, nor are they part of any "Radiometric Complex RMK-169"!**

They are the **residential housing settlement of PMK-169** — **Новошепеличская передвижная механизированная колонна № 169** (*Novoshepelychi Mobile Mechanized Column No. 169*, trust *"Kievvodstroy"*, Ministry of Land Reclamation and Water Management of the Ukrainian SSR), located on the **southeast outskirts of the village of Novoshepelychi** (~1.2 km west of Jupiter Factory and outside the Pripyat city limits).

- **Origin of the OSM "RMK-169" / "Radiometric Complex" bug:** In Cyrillic, `ПМК-169` (*Передвижная механизированная колонна № 169*) transliterates to Latin `PMK-169`. Later OSM mappers misread Latin `PMK` as Cyrillic `РМК` (`way/776885509` still preserves the smoking gun: `name="Автобусна зупинка РМК"` alongside `name:en="PMK Bus Stop"`!), and on `way/352169975` (`landuse=industrial`) someone expanded `РМК-169` into a completely fictional **"Радіометричний комплекс РМК-169" / "Radiometric Complex RMK-169"**.
- **Origin of the OSM `addr:street=Заводська вулиця` tag:** Official Pripyat street inventories (e.g. Pripyat Wiki, Habr architectural survey, Soviet housing counts) confirm **Zavodska Street had zero residential apartment houses** — it was strictly the industrial street serving the Jupiter Factory. OSM mapper `Innoventions` (changeset `81568159`, 2020-02-28) tagged the four echelon buildings B147–B150 with `addr:street=Заводська вулиця` and `building:levels=4` simply because the road continuing west from Zavodska St passes PMK-169 toward Novoshepelychi. Actual surviving street signs in the PMK-169 / Novoshepelychi cottage area read **`ВУЛИЦЯ ПРИПЯТСЬКА`** (e.g. `вул. Припятська, 2` photographed on a red-brick cottage in `При5 пмк 13.jpg`).
- **Historical context:** PMK-169 was established *before* construction of Pripyat and ChNPP to drain the Polesian marshes, clear stumps, and build drainage/water infrastructure. Alongside its vehicle/equipment base and workshops, it had a self-contained residential micro-settlement: a 3-storey dormitory with built-in grocery shop, three 4-storey apartment blocks, one 5-storey apartment block, one 3-storey panel apartment block, a 2-storey kindergarten ("Molodoy Komsomolets"), an office/headquarters building, and ~20 semi-detached cottages. Because it fell under Novoshepelychi village administration rather than Pripyat city, its residents were **not evacuated on 27 April 1986** — they were evacuated a week later on **3 May 1986** despite high northern-plume radiation levels.

### Building-by-Building Identifications

| ID | OSM Way | Coords | Footprint | OSM Tags (Erroneous) | Verified Reality | Storeys | Construction / Type | Confidence |
|---|---|---|---|---|---|---|---|---|
| **B147** | `way/279667044` | 51.410845, 30.031857 | 33 × 14 m | `dormitory`, 4st, `addr:street=Заводська`, `shop=bakery` | **PMK-169 Dormitory with built-in ground-floor grocery store (`ПРОДОВОЛЬСТВЕННЫЙ`) & admin section** | **3** (OSM wrong: 4) | White silicate brick, pitched corrugated slate roof, flanking stair bays, 4 large ground-floor shop windows under rusted blue-and-white `ПРОДОВОЛЬСТВЕННЫЙ` sign, patterned breeze-block entrance porch | **High** |
| **B148** | `way/279666944` | 51.411038, 30.031486 | 40 × 16 m | `apartments`, 4st, `addr:street=Заводська` | **PMK-169 Residential Apartment Block (1 of 3 identical blocks)** | **4** | White silicate brick, 2 sections, low-pitched corrugated slate roof, distinctive pairs of full-width recessed loggias spanning the short end wall (4 floors visible in ground photos) | **High** |
| **B149** | `way/279666983` | 51.411323, 30.031144 | 39 × 15 m | `apartments`, 4st, `addr:street=Заводська` | **PMK-169 Residential Apartment Block (2 of 3 identical blocks)** | **4** | Identical to B148 (white silicate brick, 4st, 2 sections, double wide end-wall loggias) | **High** |
| **B150** | `way/279667034` | 51.411598, 30.030767 | 37 × 16 m | `apartments`, 4st, `addr:street=Заводська` | **PMK-169 Residential Apartment Block (3 of 3 identical blocks)** | **4** | Identical to B148–B149 (white silicate brick, 4st, 2 sections, double wide end-wall loggias) | **High** |
| **B162** | `way/279667028` | 51.411226, 30.028582 | 82 × 15 m | `apartments`, 4st (no street) | **PMK-169 / Novoshepelychi 5-Storey Residential Apartment Slab ("the only 5-storey house in the village")** | **5** (OSM wrong: 4) | White silicate brick, ~4–5 sections (5 regular ventilation chimneys along pitched corrugated slate roof ridge visible in Esri World Imagery satellite), blank gable end wall with single central vertical window column, projecting balconies on floors 2–5 along the long facades (brick Khrushchevka family, visually akin to 1-438 / 1-447S) | **High** |

*(Note: Wikimapia's text for `32886796` mentions "три двухэтажных, многоквартирных дома", which undercounts the storeys — direct ground photography of B148–B150 clearly shows 4 full storeys, and `zametkiev`'s on-site photo report explicitly confirms "Три 4-этажных дома расположены рядом", "Трехэтажное общежитие, с встроенным магазином", and "Единственная в селе 5-этажка".)*

### Key Supporting Evidence & URLs for PMK-169
1. **Wikimapia — ПМК-169 (Novoshepelychi):** `http://wikimapia.org/32886796/ru/%D0%9F%D0%9C%D0%9A-169` — identifies full Soviet organization name (*Новошепеличская ПМК № 169 треста «Киевводстрой» Минводхоза УССР*), pre-Pripyat swamp-drainage purpose, residential complex, and delayed evacuation.
2. **Zametkiev LiveJournal field report (2015-04-13):** `https://zametkiev.livejournal.com/90560.html` — sequential photographic walkthrough of PMK-169 & Novoshepelychi:
   - #1: Bus stop PMK-169 (`N146`)
   - #2: Office/headquarters (`N191`)
   - #3: 3-storey dormitory with built-in `ПРОДОВОЛЬСТВЕННЫЙ` shop (`B147`, photo `При5 пмк жил 23.jpg`)
   - #7: Kindergarten (`N061`)
   - #10: Three 4-storey apartment houses side by side (`B148`, `B149`, `B150`, photo `При5 пмк жил 22.jpg`)
   - #15: "The only 5-storey block in the village" (`B162`)
   - #19: 3-storey panel apartment building built from Pripyat-style concrete panels (`N246`, photo `При5 пмк жил 21.jpg`, which also captures the north end of 5-storey `B162` directly behind it on the right!)
   - #20: Street sign `вул. Припятська, 2` on cottage (`При5 пмк 13.jpg`)
3. **Pripyat Wiki (Fandom, CC-BY-SA) galleries with exact coordinates:**
   - `https://pripyat.fandom.com/ru/wiki/%D0%9F%D0%9C%D0%9A_169` (`51°24'36"N 30°1'51"E` — 44 photos of industrial depot, bus stop, garages, cottages)
   - `https://pripyat.fandom.com/ru/wiki/%D0%9F%D0%9C%D0%9A_169,_%D0%B6%D0%B8%D0%BB%D1%8B%D0%B5_%D0%B4%D0%BE%D0%BC%D0%B0` (`51°24'40"N 30°1'52"E` — 29 photos of B147, B148–B150, B162, N246)
   - `https://pripyat.fandom.com/ru/wiki/%D0%9F%D0%9C%D0%9A_169,_%D0%BA%D0%BE%D0%BD%D1%82%D0%BE%D1%80%D0%B0` (`51°24'37"N 30°1'56"E` — 35 photos of `N191`)
   - `https://pripyat.fandom.com/ru/wiki/%D0%9F%D0%9C%D0%9A_169,_%D0%B4%D0%B5%D1%82%D1%81%D0%B0%D0%B4` (`51°24'40"N 30°1'47"E` — 12 photos of `N061`)
4. **Chernobyl.one — Komsomol Kindergarten PMK-169:** `https://www.chernobyl.one/komsomol-kindergarten-pmk-169/`
5. **Esri World Imagery satellite verification (zoom 18, centered 51.4110, 30.0303):** Visually confirms pitched slate roofs & 5 evenly spaced chimney stacks on `B162` (with longer shadow than 4-storey `B148–B150`), identical pitched-roof footprints for `B148–B150`, slightly shorter pitched roof for 3-storey `B147`, flat dark roof for 3-storey panel block `N246` immediately north of `B162`, H-shaped pitched roof for `N061`, and vehicle repair sheds/workshops south of the residential zone.

### Non-Residential Buildings Identified in PMK-169 (`non_residential.csv` recommendations)
- **`N246`** (`way/279667041`, 51.411820, 30.028959, 24 × 11 m, 3st, currently `minor` / unnamed): **Actually a 3-storey, 2-entrance large-panel residential apartment house** constructed from Pripyat-style flat-roof concrete panels with a pinkish/terracotta upper attic band (`zametkiev` #19, `При5 пмк жил 01–15, 19–21.jpg`). Should be noted or reclassified as a residential building of PMK-169!
- **`N061`** (`way/279666941`, 51.411089, 30.029680, 38 × 27 m, 2st, `education`): **PMK-169 Kindergarten ("Molodoy Komsomolets" / Детский сад ПМК-169)** — 2-storey H-shaped white silicate brick building with brick-mosaic animal panels on facade (`При5 пмк детсад 01, 02.jpg`).
- **`N191`** (`way/279667065`, 51.410383, 30.032281, 37 × 23 m, 1st, `civic`): **PMK-169 Headquarters / Office Building (`Контора ПМК-169`)** — 1-storey white-tiled pitched-roof building with semi-circular lunette gable window (`При5 пмк контора 01–03.jpg`); photo `web_pmk169_office.jpg` preserves the legible Ukrainian official plaque by the entrance: **`УРСР ... НОВОШЕПЕЛИЦЬКА ПЕРЕСУВНА МЕХАНІЗОВАНА КОЛОНА № 169`**, definitively refuting the OSM "Radiometric Complex RMK-169" name.
- **`N146`** (`way/776885509`, 51.411565, 30.031949, 8 × 3 m, `civic`): **PMK-169 Bus Stop (`Автобусная остановка ПМК-169`)** — currently misnamed *"RMK Bus Stop (Zavodska)"* due to the OSM `PMK -> РМК` error (`При5 пмк 12, 25, 41.jpg`); photo `web_pmk169_bus_stop.jpg` shows the large physical metal roof sign reading Cyrillic **`ПМК`** (`PMK`, not `РМК`).
- **`N164`, `N175`, `N197`, `N198`, `N223`, `N257`, `N294`, `N297`**: **PMK-169 Industrial/Vehicle Base** — brick garages, vehicle repair bays, workshops, concrete/boiler plant (`При5 пмк 01–11, 17–20, 22, 28, 29, 35, 39, 43, 44.jpg`).
- **`N237`, `N247` (2st) & `N311–N317` (1st, 11×9 m)**: Residential 2-storey houses and semi-detached red-brick cottages of the PMK-169 / Novoshepelychi settlement (`вул. Припятська`).

---

## 2. `B161` (`way/84141915`, 51.41019, 30.047368, 9st, 46 × 13 m)

### Verdict: North-East 2-Section Wing of **Heroiv Stalinhradu St 3** — **Series `84 (9-storey)` (`111-84`)** — **HIGH Confidence**

- **Disproves the "Heroiv Stalinhradu 10а" hypothesis:** `identifications.csv` previously left `B161` untyped with note *"Possibly the forum's 'Heroiv Stalinhradu 10а' (series 84), unconfirmed"*.
- **Direct visual proof:**
  - Elevated roof-level overview photos on Pripyat Wiki (`https://pripyat.fandom.com/ru/wiki/%D0%93%D0%B5%D1%80%D0%BE%D0%B5%D0%B2_%D0%A1%D1%82%D0%B0%D0%BB%D0%B8%D0%BD%D0%B3%D1%80%D0%B0%D0%B4%D0%B0_03`, especially `При5 героев сталинграда, 03 01.jpg`, `05.jpg`, `09.jpg`, `12.jpg`) prove conclusively that **`B161` and `B160` (`way/245757484`, 75 × 18 m) are physically connected into ONE SINGLE continuous 5-section L-shaped 9-storey building — `ул. Героев Сталинграда, 3` (Heroiv Stalinhradu St 3)**!
  - OSM simply digitized the two wings of the L-shaped building as two adjacent polygons meeting at the west corner.
  - Both wings exhibit the exact, unmistakable **Series 84 (`111-84`)** architectural signature: light-grey/white concrete panels, distinctive **dark brown/terracotta ceramic-tiled top attic frieze (`техэтаж`)**, standard Series 84 paired narrow kitchen/bathroom windows flanking staircase bays, dark flat roof with paired Series 84 vent shafts, and fire-escape balconies on the short end wall (`03 01.jpg`, `03 06.jpg`).
  - Photo `При5 героев сталинграда, 03 04.jpg` (by *Хемуль*, 2010) shows the surviving enamel address plaque mounted on the corner panel: **`Улица Героев Сталинграда 3`**.
  - Footprint confirmation: `B161` is **46 × 13 m** (2 standard 24–26 m Series 84 sections), matching adjacent 2-section Series 84 block `B033` (Heroiv Stalinhradu 7, **47 × 13 m**).
- **Recommended update for `identifications.csv`:**
  - `address_corrected`: `Heroiv Stalinhradu St 3 (NE wing)`
  - `type`: `84 (9-storey)`
  - `confidence`: `high`
  - `sections`: `2` (forming 5 sections together with SW wing `B160`)
  - `year`: `by 1984`

---

## 3. `B059` (`way/84141224`, Lazareva St 8, 5st, 110 × 13 m — GPTU-8 Dormitory)

### Verdict: **Series `125`** 5-Storey Large-Panel Dormitory (Two Paired 18-Bay Blocks Joined End-to-End; Likely Project **`161-125-33/1`**) — **HIGH Confidence for Series `125`**

- **Architectural & photographic comparison:**
  - Previously untyped (`identifications.csv` had no series; `type_identification.md` grouped it under unknown dormitories).
  - Direct visual inspection of pre-1986 archival photo `При5 общежитие 08 19.jpg` and modern exterior photos (`photos/lazareva_8.jpg`, `При5 общежитие 08 01–17, 20.jpg` from `https://pripyat.fandom.com/ru/wiki/%D0%9B%D0%B0%D0%B7%D0%B0%D1%80%D0%B5%D0%B2%D0%B0_08`) alongside immediately adjacent **Dormitories №15 & №16 (`B127` / `B128`, Naberezhna St 2/2A, `При5 общежитие 15-16 01.jpg`)** — which stand just 15 m away, were built in the exact same years (**1974–76**), and are already catalogued as **Series `125`** on PhotoBuildings (`https://photobuildings.com/object/335148/`) — proves **100% architectural identity**:
    1. Identical large concrete wall panels clad in small light bluish-white ceramic tiles.
    2. Identical single small square attic ventilation hole centered directly above every 5th-floor window in each panel.
    3. Identical 3-pane casement windows (2 wide + 1 narrow sash) in every room panel.
    4. Identical main entrance design: wide concrete steps flanked by low brick/concrete planters, flat projecting concrete canopy supported by two slender round columns, twin entrance doors flanking a solid central tiled panel, and a 2nd-floor balcony railing directly above the canopy.
  - **Twin-block length explained:** Counting panels in archival photo `При5 общежитие 08 19.jpg` reveals **18 room panels (~55–58 m)** from the left end to a visible **vertical expansion joint** (between bay 18 and bay 19), followed by a second identical 18-panel wing — totaling 36 bays (**110 × 13 m**), i.e., **two `B127`/`B128`-sized (58 × 12 m) Series 125 dormitory blocks joined end-to-end**. Drone photo `При5 общежитие 08 20.jpg` captures `B059`, `B127`, and `B128` together in one frame, visually confirming they belong to the exact same building family.
  - **Specific Soviet standard project:** The VTsIS standard-project catalogue (`https://tipdoc.ru/catalog/obsh/5/`) lists five 5-storey Series 125 precast-panel dormitories, specifically including **`161-125-33/1`** (*"Общежитие пятиэтажное на 400 мест для студентов и учащихся профтехучилищ"* — 5-storey dormitory for 400 students & vocational school [ГПТУ] pupils!) and **`161-125-34/1`** (400-place workers' variant). Note that `B028` (Entuziastiv St 15, Dormitory №18) is already classified under the same Series 125 dormitory family (`161-125-7`, 400 places).
- **Recommended update for `identifications.csv`:**
  - `type`: `125` (matching existing `types.csv` entry `125 · panel dormitory` used for `B127` and `B128`)
  - `confidence`: `high`
  - `notes`: `Twin-block (2 × 18-bay, joined end-to-end) 5-storey large-panel Series 125 dormitory, visually identical to adjacent Dormitories No. 15–16 (B127/B128, built 1974–76); likely standard project 161-125-33/1 (vocational-school dormitory).`

---

## 4. Additional Non-Residential Architectural / Project Notes Discovered

From Pripyat Wiki (`pripyat.fandom.com`) and Habr architectural survey (`https://habr.com/ru/companies/timeweb/articles/1029190/`):
- **Heroiv Stalinhradu St 3A (`N028` Kulttovary Shop + `N073` Canteen + `N086` Pharmacy + `N094` Grocery Shop):** Standard project **`272-12-33`** (1,000 m² 4-pavilion trade/catering complex in Microdistrict IV: N = canteen, E = manufactured goods, S = pharmacy, W = household goods).
- **Heroiv Stalinhradu St 5 (`N030` Kindergarten №11 "Skazka"):** 2-storey block project **`VI-44`** (Moscow series).
- **Heroiv Stalinhradu St 8A (`N025` Kindergarten №10 "Cheburashka"):** Standard project **`214-2-72` / `214-2-136пв`**.
- **Prometey Cinema (`N051`):** Based on standard project **`264-13-53`** (modified by architect Vlasov, 1972–73, 2 halls of 400 and 600 seats).
- **Kindergartens №2 "Ivushka", №3 "Solnyshko":** Project **`2С-04-14`** (or `214-2-22` per Czech Wikipedia / PhotoBuildings — verify against structural panels).
- **Kindergarten №5 "Medvezhonok":** Standard project **`214-2-22`**.
