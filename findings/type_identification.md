# Pripyat residential building types: series identification

Researched 2026-12-12. Web reading only. Base table: `../buildings_base.csv` (OSM footprints).

## How to read this

Three kinds of evidence are kept apart throughout:

- **STATED** = a source names the series for that address or type outright.
- **MY COMPARISON** = my own reading of photos, drawings or footprint arithmetic.
- **NOT CHECKED** = a link I could not open or did not view; listed only as a lead.

Main sources of STATED attributions:

1. **PhotoBuildings (photobuildings.com, the domofoto project)**: a community database that lists 225 Pripyat objects with a project/series per address. City statistics: <https://photobuildings.com/show.php?cid=2474>; full list: <https://photobuildings.com/list.php?cid=2474> (8 pages, `&st=30`, `60` ... `210`). It is volunteer-edited, has no citations, and contains at least one internal contradiction (see group C, "94"). Treat it as a good secondary source, not proof.
2. **Pripyat wiki (pripyat.fandom.com/ru)**: per-address pages with photo galleries; only a few pages name a series (II-60, 111-125, I-447С-17). WebFetch gets HTTP 402 on it; it opens in a normal browser.
3. **ru.wikipedia** series articles (II-60, 84, 121-60-25) and the **tipdoc.ru** type-design catalogue.

Sites I could not read: cyclowiki.org (connection refused), zdanija.ru forum (403), yastalker.site (403), forum.pripyat.com (DNS failure), kvmeter.ru II-60 page (socket error).

### Important: OSM house numbers are often wrong

I matched each OSM footprint to the Pripyat wiki's per-address coordinates (wiki coordinates are rounded to 1 arc-second, so about 20-30 m precision). Several OSM numbers in `buildings_base.csv` do not match the real addresses used by PhotoBuildings and the wiki. The ones that matter:

| CSV id | CSV address | Real address (wiki match, distance) | Series per PhotoBuildings |
|---|---|---|---|
| B003 | Budivelnykiv 12 | Stroiteley 14 (24 m) | 84 |
| B004 | Budivelnykiv 13 | Stroiteley 21 (17 m) | 111-125-8 |
| B005 | Budivelnykiv 15 | Heroiv Stalinhradu 15 (16 m) | 111-96-3 |
| B006 | Budivelnykiv 17 | Heroiv Stalinhradu 17 (29 m) | 111-96-3 |
| B007 | Budivelnykiv 19 | Stroiteley 19 (5 m) | 84, 5-storey sections |
| B037 | Heroiv Stalinhradu 13-А | Heroiv Stalinhradu 13 (10 m) | 111-96-3 |
| B038 | Heroiv Stalinhradu 16 | Heroiv Stalinhradu 9 / Stroiteley 18 (25 m) | II-60 |
| B014 / B016 | Druzhby Narodiv 2 / 4 | Druzhby Narodiv 4 / 8 (dormitories No. 4 / No. 2) | 1-447С-17 |
| B027 | Entuziastiv 6 | Entuziastiv 5 (dormitory No. 17) | brick, no series given |
| B109 | Lesi Ukrainky 26 (5-storey) | Kurchatova 26 (10 m) | 111-60-9 |
| B130 | Naberezhna 5 | Naberezhna 9 (24 m) | 85-045/1 |
| B131 | Semikhodska 7 | Hidroproektivska 7 (5 m) | 84 |
| B146 | Sportyvna 19/13 | Sportyvna 19 = dormitory No. 10 | 121-60-25 |
| B151-B158 | no street, 4 / 6 / 14 / 30 / 32 / 36 / 38 / 40 | Stroiteley 4 / 6 / 16 / 30 / 32 / 36 / 38 / 40 | 84 (32 = series 96) |
| B159 | no address | Lesi Ukrainky 6 (9 m) | 121-60-25 |
| B160, B161 | no address | near Heroiv Stalinhradu 3 (20 m, 53 m) | not in the list as a house |

("Stroiteley" = Budivelnykiv; PhotoBuildings and the wiki use the Russian street names.)

## Summary

| Group | Most likely series | Confidence |
|---|---|---|
| A. 5-storey slabs, 10 m deep, 52 / 77 / 101 m | **Series 60: type designs 111-60-9 (4 sections), 111-60-11 (6), 111-60-12 (8)**, TsNIIEP zhilishcha, 1967 | high |
| B. 5-storey slabs, 13 m deep, 92-97 m | **111-125** (four buildings, 6 sections); the fifth (Stroiteley 19) is **series 84, 5-storey sections** | medium-high / medium |
| C. 9-storey straight slabs | Mostly **series 84** (block sections 84-05/-06/-07/-017/-018). Exceptions: series 121, 121Т, 94, 111-96 | medium-high for 84; low for the exceptions |
| D. 9-storey "chains" | Mixed. 3rd/4th microdistrict chains = **joined 121-60-25 sections**. Lazareva 3 and 9 = stepped slab, **"series 121"**. 5th-microdistrict long stepped blocks = **series 84** | medium / low-medium / medium |
| E. 9-storey blocks about 41-47 x 32-37 m | **Two joined 121-60-25 sections** | medium-high |
| F. 16-storey slabs about 42 x 14 m | **II-60** ("Tashkent layout"), all five | high |
| G. Lenina 9 and 17 | **1У-438А-38**, brick, one section, 54 flats (Kyiv Giprograd) | medium |
| G. "White House" Lenina 32/13 | **Series 87 (brick)**, 1979 | low-medium |
| G. small 26 x 13 m 9-storey blocks | **Series 84**, a single block section | medium |
| H. 5-storey dormitories No. 1-4 | **1-447С-17**, brick | medium-high |
| H. other dormitories | several different projects, some unknown (see below) | low / unknown |

## Group A: 5-storey slabs, about 10 m deep, 52 / 77 / 101 m long

**Most likely: Series 60, type designs 111-60-9, 111-60-11 and 111-60-12. Confidence: high.**

This is the 5-storey part of the same "series 60" family that the 9-storey 121-60-25 tower belongs to (PhotoBuildings files 121-60-25 under "Серия 60": <https://photobuildings.com/projects/2121/>). None of the candidates you listed (1-480А, 1-464А, 1-438, 87, 111-121) is supported.

STATED:

- PhotoBuildings assigns 39 Pripyat five-storey houses to these three projects (111-60-11: 17, 111-60-12: 11, 111-60-9: 11). Examples: Lenina 5, 7А, 13, 16, 21, 26 = 111-60-9; Lenina 6, 10, 12, 20, 22, 30, Kurchatova 9, 11, Lesi Ukrainky 1 = 111-60-11; Lenina 1, 3, 8, 14, 15, 18, 19, 23, 24, 28, Kurchatova 33 = 111-60-12.
- tipdoc.ru catalogue: 111-60-9 = "five-storey four-section 50-flat large-panel house (20 one-room, 20 two-room, 10 three-room)", TsNIIEP zhilishcha, 1967, series 60: <https://tipdoc.ru/catalog/27351/1623174/>. 111-60-11 = "five-storey six-section 70-flat (20 / 30 / 20)": <https://tipdoc.ru/catalog/27351/1623175/>.
- PhotoBuildings: 111-60-11 is "6-секционный дом", 70 flats: <https://photobuildings.com/projects/1394/>. The same projects are also recorded in Kurchatov, Kashira, Tikhvin and Severodvinsk.
- PhotoBuildings lists Lenina 1А as 111-60-9 with "5-6" storeys, which fits the blogger's "two-level flat as a 6th-storey add-on".

MY COMPARISON:

- Footprint length follows the project number almost perfectly: houses labelled 111-60-9 are 52-54 m in OSM, 111-60-11 are 75-78 m, 111-60-12 are 98-106 m. So one section is about 12.8 m (4, 6 and 8 sections). Your "25 m per section, 2/3/4 sections" guess should be halved.
- A hobbyist 3D model of Lenina 13 (52 m) shows 4 entrances; photos of Kurchatova 9 show about 4 window bays per entrance.
- The tipdoc facade drawing of 111-60-9 (4 sections, one long two-room balcony stack plus one narrow window per section, single window at each end) matches the Pripyat photos.
- Flats per floor, derived by me from the catalogue flat counts (not stated anywhere): row section = 2 flats (one 2-room + one 3-room); end section = 3 flats (two 1-room + one 2-room). That reproduces 50 flats for 4 sections and 70 for 6 sections exactly. A forum snippet (zdanija.ru, NOT CHECKED in full) says the same: sections mirrored, end sections have two one-room corner flats.
- Building depth: about 10 m from OSM. I found no published depth or section plan for 111-60.

Exceptions and doubts inside the group:

- PhotoBuildings labels some 101 m houses as the 6-section 111-60-11 (Lenina 7, Kurchatova 27, 31) and has odd labels on Druzhby Narodiv (5 and 13 are about 99 m but labelled -11; 9 is 102 m but labelled -9; 7 and 11 are 53 m but labelled -11). I read these as data-entry errors; by length they should be -12, -12, -12, -9, -9. Worth a photo check.
- Kurchatova 18 (B047) is 112 x 13 m in OSM, too deep and long for this series, though PhotoBuildings calls it 111-60-11. Possibly a different type or a merged outline. Open.
- Lenina 1А (B062, 108 x 14 m, fill 0.74) has the 6th-storey two-level flats and an irregular outline.
- Lenina 3 (B065) has a kindergarten attached.
- Many Lesi Ukrainky five-storey houses (4А, 8, 12, 12А, 14, 16, 18, 20, 22) are not in the PhotoBuildings list at all. By size they belong here, but that is my inference.
- Some houses have continuous balcony bands along the whole street front (Kurchatova 9, Lenina 21), others separate balcony stacks. Same series, different facade variant, as far as I can tell.

Reference photos (Pripyat):

- Lenina 7 (101 m), 1980s street view: <https://static.wikia.nocookie.net/pripyat/images/d/d9/При5_ленина%2C_07_01.jpg>; gallery: <https://pripyat.fandom.com/ru/wiki/Ленина_07>
- Kurchatova 9 (77 m), pre-accident, continuous balconies: <https://static.wikia.nocookie.net/pripyat/images/0/08/При5_курчатова%2C_09_01.jpg>
- Kurchatova 9, entrance side: <https://static.wikia.nocookie.net/pripyat/images/a/ac/При5_курчатова%2C_09_02.jpg>
- Lenina 22 (77 m), entrance side: <https://commons.wikimedia.org/wiki/File:Ukraine,_Kyyivska,_Prypyat,_Prypiat,_prospekt_Lenina,_22_WMID6452665.jpg>
- Lenina 28 (101 m), end wall: <https://commons.wikimedia.org/wiki/File:Ukraine,_Kyyivska,_Prypyat,_Prypiat,_prospekt_Lenina,_28_WMID6452647.jpg>

Plans and drawings:

- Facade drawing, 111-60-9: <https://tipdoc.ru/upload/iblock/392/yjn26z0wu1gbeeu2rlcjsjjch3cc03z3.webp>
- Facade drawing, 111-60-11: <https://tipdoc.ru/upload/iblock/9a4/rd0mnq7nya25te9czo1k8cpzlr2fmunq.webp>
- Flat plans: zdanija.ru "Общесоюзная серия 111-60" <https://www.zdanija.ru/forum/topic-755-seriya-111-60.html> (NOT CHECKED, 403 for me).
- No floor plan of a 111-60 section was found that I could open.

Ruled out: 1-480 / 1-480А (Kyiv). Its depth (10.56 m) fits, but published sections are 14.8-17.7 m, no source links it to Pripyat, and the per-address database says series 60. 1-464 is about 12 m deep. No source supports 1-438, 87 or 111-121 for these slabs.

## Group B: 5-storey slabs, about 13 m deep, 92-97 m long

**Most likely: 111-125 for four of them; Stroiteley 19 is series 84 (5-storey sections). Confidence: medium-high for 111-125, medium for the 84 one.**

STATED:

- Pripyat wiki, on each of the four pages: "Всего в Припяти четыре 5-этажных 6-секционных дома серии 111-125, облицованных мелкой голубоватой плиткой": Sportyvna 3, Sportyvna 13, Stroiteley 21, Lesi Ukrainky 58. <https://pripyat.fandom.com/ru/wiki/Леси_Украинки_58>
- PhotoBuildings: Stroiteley 21 = 111-125-8 (built about 1982-84). The other three are not in its list.
- PhotoBuildings: Stroiteley 19 = "84 (секции 5-этажных домов)", about 1984-86: <https://photobuildings.com/projects/1234/> (row section 84-08 = 28 flats, end sections 84-09/-010 = 24 flats).

MY COMPARISON:

- CSV mapping: B133 = Sportyvna 3, B143 = Sportyvna 13, B125 = Lesi Ukrainky 58, B004 ("Budivelnykiv 13") = Stroiteley 21. These four have 16-18 corners (stepped outline). B007 ("Budivelnykiv 19") = Stroiteley 19 is a plain 92 x 12 m rectangle, consistent with it being a different type.
- 6 sections in 95-97 m gives about 16 m per section.
- In the photos Stroiteley 19 (white and brown-red panels, loggias) looks different from Stroiteley 21 (grey-blue tile).

Reference photos:

- Stroiteley 21 (111-125): <https://static.wikia.nocookie.net/pripyat/images/7/7e/При5_строителей%2C_21_01.jpg>; gallery <https://pripyat.fandom.com/ru/wiki/Строителей_21>
- Lesi Ukrainky 58: <https://commons.wikimedia.org/wiki/File:Ukraine,_Kyyivska,_Prypyat,_Prypiat,_vulytsia_Lesi_Ukrainky,_58_WMID3439158.jpg> (NOT CHECKED visually); gallery <https://pripyat.fandom.com/ru/wiki/Леси_Украинки_58>
- Stroiteley 19 (series 84, 5-storey): <https://static.wikia.nocookie.net/pripyat/images/f/fa/При5_строителей%2C_19_01.jpg>

Plans:

- 111-125 overview with two section plans: <https://t-j.ru/111-125-plan/>. Plan images: <https://opis-cdn.tinkoffjournal.ru/mercury/MXIvccLm3w.section-plan-1280x642.png>, <https://opis-cdn.tinkoffjournal.ru/mercury/jq3KCb9avt.section-plan-02-1280x642.png> (NOT CHECKED visually; the article does not say which project they show). Per that article: designed by the Yakushev reinforced-concrete design bureau; 5-storey sections 125-010 (row: 1-, 2-, 3-room flats) and 125-011 / -012 (end: 1-, 2-, 4-room); base 5-storey project 111-125-1 has 6 entrances and 79 flats; loggias, not balconies; ceilings about 2.55 m.

## Group C: 9-storey straight slabs, 12-13 m deep, 45-47 / 75-80 / 100 m long

**Most likely: series 84 (9-storey block sections 84-05, -06, -07, -017, -018) for most of them. Confidence: medium-high. Several buildings in the group are other types.**

STATED:

- PhotoBuildings gives "84-05, -06, -07, -017, -018" (row, end and corner block sections: <https://photobuildings.com/projects/1777/>) for 21 Pripyat houses: Stroiteley 1, 4, 6, 7, 8, 14, 14А, 16, 22, 24, 26, 28, 30, 34, 36, 38, 40; Hidroproektivska 1, 3, 7; Lesi Ukrainky 50 / Stroiteley 2. Plain "84" for Heroiv Stalinhradu 7, 8, Lesi Ukrainky 54 and one object at Heroiv Stalinhradu 1. Built about 1982-86.
- ru.wikipedia "84 (серия домов)": designed by TsNIIEP zhilishcha in 1971 on the basis of series 60; 4, 5 and 9 storeys; Pripyat is in its city list. <https://ru.wikipedia.org/wiki/84_(серия_домов)>
- The same project set is recorded in Enerhodar (147), Netishyn (37), Desnogorsk (7), Yuzhnoukrainsk (5), so identifications there should transfer.
- The Habr article captions a Pripyat photo "Девятиэтажки серии 111-84": <https://habr.com/ru/companies/timeweb/articles/1029190/>
- These are almost certainly the "Czech panel blocks" (чешки) of the 5th microdistrict that the blogger mentions; that link is my inference, no source says it.

MY COMPARISON:

- The smallest blocks (26 x 13 m: Stroiteley 26, 34, 40, Hidroproektivska 7) are labelled series 84, so one block section is about 23-26 m long and 12-13 m deep. That gives 45-47 m = 2 sections, 75-80 m = 3, 100 m = 4, matching the footprints.

Buildings in this group that are a different type (all STATED by PhotoBuildings unless noted):

- **Heroiv Stalinhradu 4 and 10** (B031, B035, 44-45 x 14 m): "series 121", no sub-project. Low confidence.
- **Kurchatova 20** (B048): "121Т (тольяттинская)", TsNIIEP zhilishcha 1971; the only one in Pripyat. <https://photobuildings.com/projects/3357/>
- **Kurchatova 7-А** (B044): "111-94-3"; **Lenina 1Б** (B063, 22 x 14 m) and **Sportyvna 17А** (B145): "94". PhotoBuildings' own page for 111-94-3 describes a 5-storey 8-section house, which contradicts a 9-storey building, so only "series 94, project uncertain" is safe. Low confidence.
- **"Budivelnykiv 15 and 17"** (B005, B006) are really Heroiv Stalinhradu 15 and 17 = 111-96-3; **B037** = Heroiv Stalinhradu 13 = 111-96-3; **B155** = Stroiteley 32 = "96 (9-storey sections)". So PhotoBuildings has **four** series-96 buildings (H. Stalinhradu 13, 15, 17 and Stroiteley 32), not two. ru.wikipedia names only Stroiteley 32 and H. Stalinhradu 15.
- B160 and B161 (near Heroiv Stalinhradu 3): not identified.

Reference photos:

- Stroiteley 28, long stepped series-84 block: <https://static.wikia.nocookie.net/pripyat/images/4/49/При5_строителей%2C_28_01.jpg>
- Stroiteley 26, single section: <https://static.wikia.nocookie.net/pripyat/images/e/ef/При5_строителей%2C_26_01.jpg> (NOT CHECKED visually)
- Hidroproektivska 3: <https://commons.wikimedia.org/wiki/File:Вул._Гідропроектівська,_3.jpg> (NOT CHECKED visually)
- Heroiv Stalinhradu 4 ("121"): <https://static.wikia.nocookie.net/pripyat/images/a/ad/При5_героев_сталинграда%2C_04_01.jpg>
- Kurchatova 20 (121Т): <https://static.wikia.nocookie.net/pripyat/images/d/db/При5_курчатова%2C_20_01.jpg>

Plans:

- zdanija.ru "Серия 84 с планировками квартир (спаренные лоджии, 5 и 9 этажей)": <https://www.zdanija.ru/forum/topic-1612.html> (NOT CHECKED, 403 for me).
- I found no readable plan of sections 84-05/-06/-07. Flats per floor and room mix: not found.

## Group D: 9-storey "chains"

**This group is not one type. Confidence varies.**

**D1. Chains of tower sections joined corner to corner (3rd and 4th microdistricts): joined 121-60-25 sections. Confidence: medium.**

- STATED: PhotoBuildings lists Lesi Ukrainky 28, 28А, 34, 34А, 42 and Sportyvna 1/40, 5, 12, 19 simply as 121-60-25, the same project as the single towers. It has no separate project such as 121-041 or 121-043 for them.
- STATED (series-wide): the wiki text mirrored at <https://dic.academic.ru/dic.nsf/ruwiki/1692008> says 121-60-25 is a one-entrance design that can stand alone or in a row forming a multi-entrance stepped block (nickname "гармошка"); another snippet says "from one to five entrances".
- MY COMPARISON: an aerial photo of Sportyvna 12 shows four tower-like volumes of the 121-60-25 look joined in a row. About 3 sections for the 70 x 40 m footprints and 4 for 93 x 48 m.
- Sportyvna 10 (B140, 170 x 61 m) is not in the PhotoBuildings list. By footprint it is a longer chain of the same kind (my guess, low confidence).
- Sportyvna 19 (B146) was dormitory No. 10 (wiki), in the same building type.
- Count check: cyclowiki's "about 78" 121-60-25 in Pripyat does not match PhotoBuildings (42 objects). 78 is plausible only if sections are counted, not addresses. Not verified.

**D2. Lazareva 3 and 9 (104 x 36 m, 48 corners): "series 121". Confidence: low-medium.**

- STATED: PhotoBuildings gives "121" (the general TsNIIEP zhilishcha series 121, no sub-project) for both.
- MY COMPARISON: photos show a long saw-tooth slab with long loggias, visibly not a chain of 121-60-25 towers. I could not tell which 121 block section it is, and could not rule out a 9-storey series-60 or series-84 variant.
- Photos: <https://static.wikia.nocookie.net/pripyat/images/9/96/При5_лазарева%2C_03_02.jpg>; <https://commons.wikimedia.org/wiki/File:Прип'ять,_вул._Лазарєва,_3.jpg> (NOT CHECKED visually); gallery <https://pripyat.fandom.com/ru/wiki/Лазарева_03>

**D3. Long stepped blocks in the 5th microdistrict: series 84. Confidence: medium.**

- "Budivelnykiv 1, 12, 28" and the unnamed "36" (B001, B003, B011, B156; about 88-154 x 33-39 m) = Stroiteley 1, 14, 28, 36: PhotoBuildings says series 84 block sections. Photo of Stroiteley 28 shows a continuous slab with sections offset in plan, not corner-joined towers. Same type as group C, just stepped.
- B155 (unnamed "32", 93 x 55 m) = Stroiteley 32 = series 96.
- Heroiv Stalinhradu 1 (B029, 69 x 63 m): PhotoBuildings has two objects at this address, one 121-60-25 and one series 84. Mixed; not resolved.

Reference photos for D1: Sportyvna 12 <https://static.wikia.nocookie.net/pripyat/images/9/97/При5_спортивная%2C_12_01.jpg>; Lesi Ukrainky 28А <https://commons.wikimedia.org/wiki/File:Ukraine,_Kyyivska,_Prypyat,_Prypiat,_vulytsia_Lesi_Ukrainky,_28a_WMID4570908.jpg> (NOT CHECKED visually); gallery <https://pripyat.fandom.com/ru/wiki/Леси_Украинки_28>.

Plans: same as the settled 121-60-25 section (4 flats per floor). No drawing of the joined arrangement was found.

## Group E: 9-storey blocks about 41-47 x 32-37 m, fill about 0.47

**Most likely: two 121-60-25 sections joined corner to corner. Confidence: medium-high.**

- STATED: PhotoBuildings gives 121-60-25 for Sportyvna 4, 6, 8, 9, 17, Heroiv Stalinhradu 2, 6, Lesi Ukrainky 26, and Naberezhna 1 and 3 (dormitories No. 21 and No. 20, about 1980-81).
- MY COMPARISON: footprint area 660-730 m2 is twice a single tower (about 350 m2); the aerial photo of Sportyvna 4 shows two joined tower volumes. Heroiv Stalinhradu 6 (B032, 46 x 25 m, fill 0.53) is joined with less offset. B159 (unnamed, 47 x 31 m) = Lesi Ukrainky 6, also 121-60-25.
- The dormitories use the same building type as the flats; I found nothing on how their interiors differ.

Reference photos: Sportyvna 4 <https://static.wikia.nocookie.net/pripyat/images/b/bc/При5_спортивная%2C_04_01.jpg>; galleries <https://pripyat.fandom.com/ru/wiki/Спортивная_04>, <https://pripyat.fandom.com/ru/wiki/Набережная_01>.

## Group F: 16-storey slabs about 42 x 14 m

**Most likely: II-60 ("Ташкентская планировка"). Confidence: high.**

STATED:

- ru.wikipedia II-60: the series is best known from Pripyat; the two towers on Lazareva carry the USSR and UkrSSR arms; "Всего в Припяти 5 таких домов" (no citation on that sentence). Built mainly by Minatomstroy, usually together with 121-60-25. <https://ru.wikipedia.org/wiki/II-60>
- PhotoBuildings lists exactly five: Lazareva 1 / Kurchatova 14, Lazareva 7, Heroiv Stalinhradu 12, Heroiv Stalinhradu 9 / Stroiteley 18 (1983), Lesi Ukrainky 38/2. <https://photobuildings.com/projects/757/>
- Pripyat wiki, Lazareva 1/14: "Шестнадцатиэтажный одноподъездный панельный жилой дом серии II-60 (ташкентский). Квартиры 1-, 2-, 3-комнатные. Производитель - местный ЖБК"; two lifts (passenger and freight), refuse chute. <https://pripyat.fandom.com/ru/wiki/Лазарева_01>
- tipdoma.com lists Pripyat among the II-60 cities. Design by MNIITEP with TsNIIEP zhilishcha, 1964.

So these are not Kyiv designs. That agrees with the news claim that only the two BPS-6 towers (plus one 9-storey slab) were Kyiv projects. Series 96 16-storey, КТ, Т and 87 are ruled out for these five.

Note: CSV "Heroiv Stalinhradu 16" (B038) is the building PhotoBuildings calls H. Stalinhradu 9 / Stroiteley 18.

Reference photos:

- Lazareva 7: <https://static.wikia.nocookie.net/pripyat/images/5/5f/При5_лазарева%2C_07_01.jpg> (NOT CHECKED visually); gallery <https://pripyat.fandom.com/ru/wiki/Лазарева_07>
- Commons category (63 files): <https://commons.wikimedia.org/wiki/Category:16-story_building_in_Pripyat>
- Lazareva 1/14 next to Lazareva 3: <https://static.wikia.nocookie.net/pripyat/images/9/96/При5_лазарева%2C_03_02.jpg>

Plans (NOT CHECKED visually):

- <https://tipdoma.com/wp-content/uploads/2010/03/II-60-2.jpg> and <https://tipdoma.com/wp-content/uploads/2010/03/II-60-p.jpg>, from <https://tipdoma.com/2010/03/seriya-domov-ii-60/>
- zdanija.ru "Серия II-60 Ташкентка - планировки квартир": <https://www.zdanija.ru/forum/topic-601-seriya-ii60.html> (403 for me)
- <https://www.kvmeter.ru/information/homes_series/ii_60/> (did not load)
- Flats per floor and section size: not found in any text I could read. Room mix 1-, 2-, 3-room is stated.

## Group G: Lenina 9 and 17, the "White House", small 9-storey blocks

**Lenina 9 and 17: 1У-438А-38. Confidence: medium.**

- STATED: PhotoBuildings: series 1У-438А (brick), project 1У-438А-38, "9-этажный 1-секционный жилой дом на 54 квартиры", Kyiv Giprograd (architects Volyk, Kovshun, Tatevosyan). Also recorded in Zaporizhzhia, Kharkiv, Svitlodarsk, Melitopol. <https://photobuildings.com/projects/1725/>
- 54 flats over 9 storeys = 6 flats per floor (my arithmetic).
- Conflict: OSM says 10 storeys; PhotoBuildings and the project say 9. Probably a raised ground floor or technical floor. Not checked.
- A Kyiv Giprograd brick design is a Ukrainian project, which the "only three Kyiv designs" news claim does not count. Another reason not to lean on that claim.
- Photo: <https://static.wikia.nocookie.net/pripyat/images/4/42/При5_ленина%2C_09_01.jpg>; Commons <https://commons.wikimedia.org/wiki/File:Ukraine,_Kyyivska,_Prypyat,_Prypiat,_prospekt_Lenina,_17_WMID3189099.jpg> (NOT CHECKED visually); gallery <https://pripyat.fandom.com/ru/wiki/Ленина_09>
- Plans: none found.

**"White House", Lenina 32 / Kurchatova 13: series 87 (brick). Confidence: low-medium.**

- STATED: PhotoBuildings: "87 (кирпичные)", 9 storeys, 1979; the attached shop (Raduga) is project 272-13-86. One source only. Earlier notes already had it as brick with improved layouts.
- MY COMPARISON: none beyond confirming a brick L-shaped 9-storey block in the photo. Series 87 is a Ukrainian series, so it is plausible, but the L plan suggests an adapted or individual layout.
- Photo: <https://static.wikia.nocookie.net/pripyat/images/9/93/При5_ленина%2C_32_01.jpg>; Commons category <https://commons.wikimedia.org/wiki/Category:32-13_Lenin_Avenue_residential_building_in_Pripyat>
- Plans: none found.

**Small 9-storey blocks about 26 x 13 m (Budivelnykiv 26, 34; "Semikhodska 7"; unnamed "40"): one block section of series 84. Confidence: medium.**

- STATED: PhotoBuildings gives the series-84 9-storey section set for Stroiteley 26, 34, 40 and Hidroproektivska 7 (= CSV "Semikhodska 7"). See group C.

## Group H: dormitories

**5-storey brick dormitories No. 1-4 (Druzhby Narodiv 10, 8, 3, 4): 1-447С-17. Confidence: medium-high.**

- STATED: Pripyat wiki, on each page: "Пять этажей, три подъезда, стены из кирпича, жилой дом серии I-447С-17. Стены снаружи облицованы желтой плиткой. Общежитие на 656 мест." Dormitory No. 1 (Druzhby Narodiv 10) was the first building of the town; PhotoBuildings dates it 1971. <https://pripyat.fandom.com/ru/wiki/Общежитие_N_1>
- STATED: PhotoBuildings independently lists the same four as 1-447С-17.
- Doubt: "656 places" in each looks high for a 70 x 13 m five-storey block; it may be a combined figure.
- CSV numbering: B020 = No. 1 (D.N. 10); B016 = No. 2 (real address D.N. 8); B015 = No. 3 (D.N. 3); B014 = No. 4 (real address D.N. 4).

**Other dormitories: several different projects.**

| Building | What sources say | Confidence |
|---|---|---|
| Druzhby Narodiv 12, dormitory No. 5 (B022) | Wiki: 5 storeys, two entrances, brick, yellow tile, also post office and library. No series. PhotoBuildings: generic public building | unknown |
| Entuziastiv 1, 3, 5, dormitories No. 6, 7, 17 (B025, B026, B027) | PhotoBuildings: brick, "typical and reused brick projects", about 1975-76, no series. Wiki: No. 6 and No. 7 have near-identical fronts | unknown |
| Entuziastiv 15, dormitory No. 18 (B028) | PhotoBuildings: 161-125-7, 4 storeys, 1982. (CSV says 5 storeys) | low |
| Naberezhna 2А, family dormitories No. 15 and 16 (B127, B128) | PhotoBuildings: "series 125", 5 storeys, about 1975. One address covers both buildings | low |
| "Naberezhna 2" in PhotoBuildings | A 2-storey brick building, not the family dormitory; ignore for this group | - |
| Naberezhna 4, dormitory No. 19, 9 storeys | PhotoBuildings: series 60, projects "4750-10, 4750-11, 9253" (VIEZhIP); also in Volgodonsk and Desnogorsk. Not in the CSV | low-medium |
| Naberezhna 1 and 3, dormitories No. 21 and 20 | 121-60-25, see group E | medium-high |
| Sportyvna 19, dormitory No. 10 | 121-60-25, see group D1 | medium |
| Lesi Ukrainky 46 and 46Б, 9-storey dormitories | PhotoBuildings: 164-80-4, brick, "nine-storey dormitories for 537 places", TsNIIEP of educational buildings, 1969. Not in the CSV | low-medium |
| Lazareva 8, vocational-school dormitory No. 8 (B059, 110 x 13 m) | Nothing found | unknown |
| Zavodska 4-storey houses (B147-B150, B162; PMK-169 housing) | Nothing found | unknown |

Related, not a dormitory: **Naberezhna 9** (CSV "Naberezhna 5", B130) and **Stroiteley 10** = 85-045/1, a brick 9-storey small-family ("малосемейка") block by TsNIIEP zhilishcha, 1978. <https://photobuildings.com/projects/538/>. Photo of Stroiteley 10: <https://static.wikia.nocookie.net/pripyat/images/6/64/При5_строителей%2C_10_01.jpg>

Dormitory photo galleries: <https://pripyat.fandom.com/ru/wiki/Общежития>. Plans: none found for any dormitory type.

## Things that conflict with the "already settled" list

- **111-96**: PhotoBuildings lists four series-96 buildings (Heroiv Stalinhradu 13, 15, 17 as 111-96-3, and Stroiteley 32), not two. Three of them sit in the CSV under wrong numbers (B037, B005, B006) and one without a street (B155).
- **121-60-25 count**: 42 addresses in PhotoBuildings (single towers, pairs and chains together) versus cyclowiki's "about 78".
- **Series 60 as a family**: PhotoBuildings puts 82 Pripyat buildings in series 60 (39 five-storey 111-60 slabs + 42 of 121-60-25 + dormitory No. 19). The 5-storey slabs and the 9-storey towers are siblings.

## Open questions

1. Published plans and dimensions for the 111-60 five-storey sections (section length, depth, flat layouts). Only facade drawings and flat counts were found. The zdanija.ru topic probably has them but blocked me.
2. Plans and flats per floor for the series-84 nine-storey sections 84-05/-06/-07, and for II-60.
3. Which "series 121" project Lazareva 3, 9 and Heroiv Stalinhradu 4, 10 are; and what the "94" buildings (Kurchatova 7А, Lenina 1Б, Sportyvna 17А) really are.
4. Kurchatova 18 (112 x 13 m five-storey): type not confirmed.
5. Sportyvna 10 and Heroiv Stalinhradu 1: composition not confirmed.
6. Brick dormitories on Entuziastiv, dormitory No. 5, dormitory No. 8, and the Zavodska houses: no series found.
7. The "White House" as series 87 rests on one database entry.
8. Lesi Ukrainky five-storey houses 4А-22 are missing from PhotoBuildings; assigned to group A by size only.
9. The CSV address column needs correcting against real numbering before per-address series are joined to it (table at the top).
