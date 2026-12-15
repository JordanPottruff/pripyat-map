# Pripyat housing types: typical-floor plans and layout facts

Researched 2026-12-12. Web reading and image viewing only; nothing downloaded. Follows `type_identification.md`.

## How to read this

- **STATED** = the source says it in text, or it is printed as a number on the drawing.
- **READ OFF DRAWING** = my own reading of a plan image (counting flats, locating stairs, scaling). Small scans; treat as approximate.
- **MY ARITHMETIC** = derived by me from stated numbers.
- **NOT OPENED** = refused or unavailable; listed only as a lead.

Each design has the same six points: (a) plan image, (b) outer dimensions, (c) flats per floor and room mix, (d) stair / lift / refuse chute, (e) balconies / loggias, (f) floor-to-floor height.

Flat-type codes on Soviet drawings: "2Б" = two-room, larger variant; "3Б" = three-room, larger variant; "1А" = one-room, smaller variant. Fractions such as 27.34/48.08 are living area / total area in m2.

Best sources found this round:

- **Stroitelny katalog (TsITP) project passports**, scanned page by page at files.stroyinf.ru. Official: facade, section, typical-floor plan, flat schedule. Found for series 84.
- **VK group "Современная типовая архитектура", album "111-60-9, 111-60-11, 111-60-12"**: <https://m.vk.ru/album-1618109_120284692>. Opens without login. Has the catalogue sheet and one facade+plan sheet per project.
- **my-realty.kiev.ua "Проекты и планировки"**: <https://my-realty.kiev.ua/projects-and-plans/>. Redrawn plans with data tables for Kyiv designs (БПС-6, series 96, 1у-438А-38, 164-80-4).
- **tipdoma.com** series pages (II-60, 96).
- **stalker-tour.com.ua forum topic "Серии жилых домов в г.Припяти"**: <https://stalker-tour.com.ua/viewtopic.php?t=2887>. Hobbyist; embeds kvmeter.ru plan images.

---

## 1. Series 60 five-storey: 111-60-9, 111-60-11, 111-60-12

**(a) Plan images — FOUND (small scans, whole-building plans, no room dimensions)**

- Catalogue data sheet (photo of a printed table, series 60): <https://m.vk.ru/photo-1618109_457356980>
- 111-60-9, facade + "План типового этажа": <https://m.vk.ru/photo-1618109_457333971> (caption on the page: "Типовой проект 111-60-9 ... tipdoc.ru")
- 111-60-11, facade + plan: <https://m.vk.ru/photo-1618109_457333972>
- 111-60-12, facade + plan: <https://m.vk.ru/photo-1618109_457333973>
- Largest size offered is about 640 px wide. The plans show walls, stairs, kitchens/bathrooms blocks and balcony outlines, but no room sizes and no flat labels.
- The tipdoc.ru images (<https://tipdoc.ru/upload/iblock/392/yjn26z0wu1gbeeu2rlcjsjjch3cc03z3.webp>, 1139x869) are the facade only, no plan. tipdoc pages <https://tipdoc.ru/catalog/27351/1623174/> and `/1623175/` have no plan sheets, only a paid passport.
- photobuildings.com project pages (/projects/2118/, /1394/) have no drawings.

**(b) Outer dimensions**

STATED on the catalogue sheet (small footprint sketch with dimensions) and on each plan (overall dimension line between end axes):

| Project | Length | Depth | End axes | Sections / flats |
|---|---|---|---|---|
| 111-60-9 | 52.80 m (plan: "52800") | 9.60 m | 1 to 15 | 4 / 50 |
| 111-60-11 | 76.80 m (plan: "76800") | 9.60 m (the digit is blurred on this row; reads 9.40 or 9.60) | 1 to 21 | 6 / 70 |
| 111-60-12 | 98.40 m (plan: "98400") | 9.60 m | 1 to 27 | 8 / 90 |

These are axis dimensions. They fit the OSM footprints (52-54, 75-78, 98-106 m long, about 10 m deep).

MY ARITHMETIC (not stated anywhere):

- 111-60-9 to 111-60-11 adds two sections and 24.0 m, and 6 axis steps. So a **row section is 12.0 m long (3 axis steps)**.
- That leaves **end sections of 14.4 m (4 axis steps)** in 111-60-9 and 111-60-11 (52.8 = 2 x 14.4 + 2 x 12.0; 76.8 = 2 x 14.4 + 4 x 12.0).
- 111-60-12 does not follow the same sum (2 x 14.4 + 6 x 12.0 = 100.8, not 98.4). With 6 row sections of 12.0 m its end sections come to 13.2 m. This agrees with its smaller one-room flats (see c). So "about 12.8 m per section" from the earlier note is only an average; the real pattern is 12.0 m row sections and longer end sections.
- Other totals on the sheet: 111-60-9 living area 1337.7 m2, useful area 2068.6 m2, volume 8692.9 m3 (of which basement 1436.4). 111-60-11: 1963.8 / 3014.8 m2, 12614.5 m3. 111-60-12: 2484.90 / 3855.80 m2, 16143.90 m3. The sheet says the projects are designed with a basement and a technical underfloor variant, and with three-layer outer wall panels.

**(c) Flats per floor and room mix**

STATED (catalogue sheet; the number in brackets is the average living area per flat, which I checked against the total living area for -9):

| Project | 1-room | 2-room | 3-room |
|---|---|---|---|
| 111-60-9 | 20 (21.44 m2 living) | 20 (27.65) | 10 (35.59) |
| 111-60-11 | 20 (21.44) | 30 (27.65) | 20 (35.59) |
| 111-60-12 | 20 (about 15.6-15.9; digits blurred) | 40 (27.65) | 30 (35.59) |

No 4-room flats. Total flat areas are not on the sheet (only living area).

MY ARITHMETIC: per floor = 10 / 14 / 18 flats. This fits **row section = 2 flats (one 2-room + one 3-room), end section = 3 flats (two 1-room + one 2-room)**, the same split derived in `type_identification.md`. Still not labelled on any drawing I could read.

READ OFF DRAWING: each end section has an extra transverse division at the gable end (the two one-room flats sit side by side across the end, one facing each long side); row sections repeat as mirrored pairs.

**(d) Stairs / lift / refuse chute**

READ OFF DRAWING: one two-flight stair per section, all on the same long side (the entrance side), against the outer wall. No lift, no refuse chute drawn (5 storeys). An external ladder symbol ("Т") is drawn at each gable end.

**(e) Balconies**

READ OFF DRAWING: projecting balconies (outline brackets) on both long sides: long ones on the side opposite the stairs, one per section, and shorter ones on the stair side near the end sections. The facade drawing (garden side) shows one long balcony stack per section plus a narrow window, and a single window at each end, matching the Pripyat photos. Not loggias.

**(f) Floor height**

- STATED (VK album text): "Высота жилых помещений - 260 см" (clear room height). Also: manufacturer Podporozhsky DSK; towns Podporozhye, Konakovo, Pripyat, Desnogorsk, Polyarnye Zori.
- Floor-to-floor height is not stated for these projects. For the sibling 121-60-25, PhotoBuildings gives "Высота этажа: 270 см" (<https://photobuildings.com/projects/2188/>). 2.60 m clear + slab would give about 2.7-2.8 m; that is my inference only.

---

## 2. Series 84: nine-storey block sections (84-05, -06, -07, -017, -018) and five-storey sections

**(a) Plan images — FOUND for 84-05 (row) and 84-018 (corner, right); not found for 84-06 / -07 (end)**

Official passport pages (Stroitelny katalog, TsITP, November 1982), each page is a GIF scan about 2360 x 3425 px:

- **84-05/1.2 "Блок-секция рядовая 9-этажная 36-квартирная 2Б-2Б-3Б-3Б"**: index page <https://files.stroyinf.ru/Index2/2/4294852/4294852575.htm>; page 1 (facade, section, typical-floor plan, flat schedule) <https://files.stroyinf.ru/Data2/2/4294852/4294852575.files/0.gif>; pages 2-4 `.../1.gif`, `2.gif`, `3.gif`.
- **84-018/1.2 "Блок-секция угловая 9-этажная 36-квартирная 2Б-2Б-3Б-3Б (правая)"**: <https://files.stroyinf.ru/Data2/2/4294852/4294852586.files/0.gif>
- 84-017/1.2 (corner, the mirror of 018): title page seen at <https://files.stroyinf.ru/Data2/2/4294852/4294852592.files/0.gif>; I did not read its plan.
- Same folder, seen by title only: 84-035/1.2 (9-storey, 54 flats, with passage), 84-039/1.2 (9-storey 72-flat row), 84-036/1.2 (5-storey 30-flat row, 1Б.2Б.3Б-1Б.2Б.3Б; id 4294852582), 84-037/1.2 (5-storey 20-flat row with passage; id ...581), 84-043/1.2 (5-storey 15-flat corner; id ...577), 121-84-4/1.2 ("9-storey single-section 36-flat house"; id ...590).

Unofficial images embedded in the stalker-tour forum post on series 84 (hosted on kvmeter.ru; no captions, section not named):

- Colour plan, 4 flats, symmetric: <https://www.kvmeter.ru/upload/iblock/327/3271e736c726affdea42900e8fa78110.jpg>. Room areas match 84-05 closely (see c).
- Book plan "a", 22.80 m long: <https://www.kvmeter.ru/upload/iblock/b02/b028eeb7cb953dba774c30cda94b4eee.jpg>. A different series-84 section (1-, 2-, 3-, 3-room); not identified.
- Book plan with a stepped outline: <https://www.kvmeter.ru/upload/iblock/6ba/6ba151a30eed6934e12c4b70771ac598.jpg>. Flats 27.72/50.07, 41.66/65.32, 38.53/60.63, 28.18/47.92; probably a corner section.

**(b) Dimensions**

STATED on the passports:

- **84-05/1.2 (row): 26.40 m long x 12.00 m deep** (axes 1с-11с and Ас-Дс). Bays along the length: 3.6 + 3.6 + 6.0 + 6.0 + 3.6 + 3.6 m. Depth is two 6.0 m spans. Built volume 8104 m3, footprint 312.56 m2, total flat area 2021.44 m2, living 1222.51 m2, summer rooms (loggias) 122.54 m2.
- **84-018/1.2 (corner, right): 24.00 m along the front** (3.6 + 3.6 + 6.0 + 6.0 + 3.6 + 1.2) x 12.00 m deep, with a return wing at one end giving 15.60 m overall depth there.
- Both match the 26 x 13 m single-section footprints in Pripyat (Stroiteley 26, 34, 40, Hidroproektivska 7).

STATED elsewhere: uk.wikipedia "84 (серія будинків)" (<https://uk.wikipedia.org/wiki/84_(серія_будинків)>): module 1.2 m, wall steps 2.4 / 3.6 / 4.8 / 6.0 m, transverse bearing walls, outer walls 35 cm expanded-clay concrete, inner walls 16 cm, slabs 16 cm, partitions 8 cm. It lists 9-storey 36-flat sections 84-05/1 (row), 84-06/1 (end, left), 84-07/1 (end, right), 84-017/1 and 84-018/1 (corner-end, left/right).

**(c) Flats per floor and room mix**

- **84-05 (row): 4 flats per floor, two 2-room + two 3-room** (STATED in the title "2Б-2Б-3Б-3Б" and the schedule). Schedule: 2Б x 18 at 27.34 / 48.08 m2; 3Б x 17 at 41.67 / 65.57 m2; one 2А at 22.00 / 41.31 m2 (my reading: the ground-floor flat beside the entrance). Average flat 33.96 / 56.15 m2.
- READ OFF DRAWING (84-05): mirror-symmetric about the centre line. The two 3-room flats take the outer ends and run through the full depth (rooms 19.67, 12.04 and 9.96 m2, kitchen 7.90). The two 2-room flats sit in the middle on the side away from the stair (rooms 15.89 and 11.45 m2, kitchen 8.83). The kvmeter colour plan shows the same arrangement with rounded areas (3-room: 16.7, 12.2, 13.5, kitchen 8.8; 2-room: 16.1, 11.5, kitchen 8.4), so it is probably a later variant of the same section.
- **84-018 (corner): 4 flats per floor, two 2-room + two 3-room.** Schedule: 2Б x 9 at 27.34 / 48.08; 2Б x 9 at 27.25 / 47.99; 3Б x 9 at 37.89 / 66.35; 3Б x 8 at 41.67 / 65.57; one 2А at 22.00 / 41.31.
- **84-06 / 84-07 (end): 36 flats** each (STATED by uk.wikipedia), so 4 per floor (MY ARITHMETIC). Room mix not found.
- The forum post says series 84 has 1- to 5-room flats overall.

**(d) Stairs / lift / refuse chute**

- STATED (84-05 passport, page 2): one passenger lift, 320 kg, machine room at attic level; refuse chute "по серии 83 с камерой на 1 этаже"; warm attic with internal drainage; gas cookers; sanitary cabins.
- READ OFF DRAWING: one stair, one lift and the chute together in the middle of the entrance side, in the 6.0 m central bays; a short landing corridor serves all four flats.
- uk.wikipedia: two windows on the stair panel are a recognisable feature; many houses have no lift superstructure on the roof.

**(e) Loggias**

- STATED: loggia slabs and loggia railings are in the parts list; summer rooms total 122.54 m2 per section.
- READ OFF DRAWING (84-05): recessed loggias on the side away from the stair, in the two outer 3.6 m bays at each end (marked 3.78 and 3.43 m2), so paired loggias at each end of that facade; the 3-room flats also have a loggia on the entrance side. The zdanija title "спаренные лоджии" fits.

**(f) Floor height**

STATED on the section drawing of both passports: floor levels 0.00, 2.80, 5.60, 8.40, 11.20, 14.00, 16.80, 19.60, 22.40; top of building 27.98; ground at -1.10. **Floor-to-floor 2.80 m.** uk.wikipedia agrees (2.8 m).

**Five-storey sections (Stroiteley 19)**

Not resolved. PhotoBuildings names 84-08 (row, 28 flats) and 84-09 / -010 (end, 24 flats). I did not find those passports. The stroyinf folder has other 5-storey series-84 sections (84-036/1.2, 84-037/1.2, 84-043/1.2, ids above) whose plans I did not read.

---

## 3. II-60 sixteen-storey tower ("Tashkent layout")

**(a) Plan image — FOUND**

- <https://tipdoma.com/wp-content/uploads/2010/03/II-60-p.jpg> (596 x 259), from <https://tipdoma.com/2010/03/seriya-domov-ii-60/>. A book-style typical-floor plan with bay dimensions and room areas. The same image is on kvmeter.ru (<https://www.kvmeter.ru/upload/iblock/ce8/ce8a0bb794ce92498aaa2470fd5b678d.jpg>).
- `II-60-2.jpg` on the same page is a photo, not a plan.
- Caution: a forum user who knows the Tolyatti and Pripyat houses says this picture "не совсем соответствует этой серии": in the real building the corridor runs through to emergency stairs at both gable ends, and the main stair is reached across a balcony at every floor (smoke-free stair). <https://stalker-tour.com.ua/viewtopic.php?t=2887>

**(b) Dimensions**

STATED on the drawing: length **39.00 m** ("3900", bays 6.0 + 3.0 + 3.0 + 6.0 + 6.0 + 6.0 + 3.0 + 6.0); depth **13.80 m** ("1380" = 6.0 + 1.8 corridor + 6.0). Fits the 42 x 14 m OSM footprints (which include loggias and end stairs).

**(c) Flats per floor**

READ OFF DRAWING: **8 flats per floor: one 1-room, four 2-room, three 3-room**, on both sides of a central corridor.

- 3-room 33.1 / 51.7 m2 (rooms 15.9, 8.0, 9.2), two of them, at one gable end, one each side of the corridor.
- 2-room 26.2 / 43.2 (rooms 17.0 and 9.2), two, next to those.
- 1-room 16.8 / 32.4 (kitchen 8.1), one, beside the lifts.
- 3-room 38.4 / 60.2 (rooms 17.0, 12.2, 9.2), one, opposite the stair.
- 2-room 29.2 / 47.1 (rooms 20.0 and 9.2), two, at the other gable end.
- Kitchens 6.9 m2 in most flats.

MY ARITHMETIC: 8 x 16 = 128 flats if every floor is typical. STATED: flats are 1-, 2-, 3-room (tipdoma, ru.wikipedia, Pripyat wiki).

**(d) Stairs / lifts / chute**

- READ OFF DRAWING: one stair and two lift shafts (one larger) together near the middle of one long side; central corridor 1.8 m wide along the whole length; a small extra element at one corridor end.
- STATED: 2 lifts, passenger and freight-passenger (forum post, Pripyat wiki). ru.wikipedia: two fire-ventilation shafts per floor; one- and two-entrance versions; versions with and without external fire stairs on the gable ends.
- Refuse chute: Pripyat wiki says there is one; not visible on the plan.

**(e) Balconies / loggias**

READ OFF DRAWING: long loggia bands in the 6.0 m bays on both long sides, and loggias on the gable end with the two 20.0 m2 rooms. STATED (forum post): balconies in every flat except on the ground floor.

**(f) Floor height**

Not stated. The forum post gives "Высота потолков: 2,7 м" for II-60, which is more likely the storey height than the clear height. Unconfirmed.

---

## 4. 121-60-25 nine-storey point block

**(a) Plan image — FOUND, but only a hobbyist redraw without dimensions**

- <https://www.kvmeter.ru/upload/iblock/07e/07e5f91e027bd963281f442e12776548.jpg> (541 x 600), embedded in <https://stalker-tour.com.ua/viewtopic.php?t=2887>. Four flats outlined in four colours around a central hall, arranged as a pinwheel. Labels are in English ("Office", "sq ft"), so it was made in a consumer floor-plan tool, not taken from the project.
- No official plan found. A Reddit r/chernobyl thread said to show the plan of Lenina 2 could not be opened (site blocked for me). ru.wikipedia has no article under this title (404); dic.academic.ru mirror returned 502.

**(b) Dimensions**

Not found. Nothing stated anywhere I could open.

**(c) Flats per floor**

- STATED: 36 flats, 9 storeys, one section (PhotoBuildings <https://photobuildings.com/projects/2188/>). 3- and 4-room flats facing four sides, cross-shaped floor (forum post). 4 flats per floor is MY ARITHMETIC (36 / 9) and matches the drawing.
- READ OFF DRAWING: 4 flats, each with a kitchen, bathroom and WC. Three look like 3-room flats; the fourth (top-left) looks larger. I could not confirm "three 3-room + one 4-room" with confidence from this redraw.

**(d) Stairs / lift**

- STATED: 1 passenger lift (forum post).
- READ OFF DRAWING: lift shaft in the centre of the plan, one two-flight stair on one side between two of the flats, central hall.

**(e) Balconies**

READ OFF DRAWING: each flat has one long loggia/balcony strip on its own outer face, so one per side of the tower. STATED: "Балконы/лоджии: есть".

**(f) Floor height**

STATED: "Высота этажа: 270 см" (PhotoBuildings project page).

---

## 5a. 111-96 nine-storey (111-96-3: 4 sections, 144 flats)

**(a) Plan images — FOUND (many sections)**

- tipdoma.com, <https://tipdoma.com/2010/02/doma-96-serii/>:
  - <https://tipdoma.com/wp-content/uploads/2010/02/96p.jpg>: working drawing of a row section, axes 1-8 and А-Д, with room areas.
  - <https://tipdoma.com/wp-content/uploads/2010/02/96p2.jpg>: "План типового этажа 2...8 секции Т-1А.2Б.2Б.3Б" (an end section).
- my-realty.kiev.ua, <https://my-realty.kiev.ua/projects-and-plans/96-8>: 16 redrawn typical-floor plans, each captioned with the section. Examples:
  - Row, 9-storey, 36 flats, 1Б.2Б.3А.4Б: <https://images.my-realty.kiev.ua/plans/600/cac11e6c41861e29-poetazhnyj-plan-seriya-96.png>
  - Row, 1А.2Б.3Б.4Б: <https://images.my-realty.kiev.ua/plans/600/2942bb3e0602ea64-poetazhnyj-plan-seriya-96.png>
  - Row-end 96-027/1.2, 2Б.2Б.3Б.3Б: <https://images.my-realty.kiev.ua/plans/600/18fb11756ac84cfc-poetazhnyj-plan-seriya-96.png>
  - Row-end 96-030/1.2, 1Б.2Б.3Б.4Б: <https://images.my-realty.kiev.ua/plans/600/33720fedaf17c34a-poetazhnyj-plan-seriya-96.png>
  - Corner 96-033.75/1.2 and 96-034/1.2, 1Б.2Б.2Б.3Б: `.../8e12542d2c6daee6-...png`, `.../c84882eb4d4d26cf-...png`
  - Row 96-036.2, 2Б.2Б.3Б.3Б: `.../a0063f20bac8d772-...png`
- Which block sections make up the house project 111-96-3 used in Pripyat: not found.

**(b) Dimensions**

STATED on the drawings:

- Row section (96p.jpg and my-realty): **25.20 m long** (3.0 + 3.6 + 3.0 + 3.0 + 3.0 + 3.6 + 3.0 + 3.0); depth **10.20 m** between outer axes (5.1 + 5.1) plus loggia projections of 1.2-1.5 m each side.
- Row section 96-036.2: 26.40 m (3.6 + 3.6 + 3.0 x 4 + 3.6 + 3.6).
- End section Т-1А.2Б.2Б.3Б (96p2.jpg): 23.40 m (3.6 + 3.6 + 3.0 + 3.0 + 3.0 + 3.6 + 3.6), depth 5.1 + 5.1 m, plus a 0.6 m offset.
- Corner sections: wings with 5.7 and 3.6 + 3.0 m spans.

MY ARITHMETIC: 4 sections of about 25 m would give about 100 m; 144 flats / 4 sections / 9 floors = 4 flats per floor.

**(c) Flats per floor**

- STATED (my-realty): **4 flats per floor.** Row sections 1-2-3-4, 2-2-3-3, 1-1-2-4 or 1-2-2-3; end sections 2-2-3-3 or 1-2-3-4; corner 1-2-2-3. Typical areas 1-room 40/19, 2-room 51/30, 3-room 70/42 m2 (total/living); kitchens 7.2-8.5 m2.
- STATED on 96p.jpg: 3А 37.74 / 59.98; 2Б 28.71 / 42.51; 1Б 16.97 / 33.70; 4Б 51.63 / 76.05 (living / total).
- STATED on 96p2.jpg: 1А 15.76 / 30.61; 2Б 29.06 / 48.70; 2Б 28.71 / 47.51; 3Б 40.48 / 64.33.

**(d) Stairs / lift / chute**

- STATED (my-realty): 1 passenger lift (400 kg); refuse chute behind the lift on the half-landing; lift-stair core joined to the floor landings; "special ladders between balconies of different floors".
- READ OFF DRAWING: stair and lift side by side in the middle of the entrance side; the two small flats sit opposite, back to back.

**(e) Balconies / loggias**

- STATED (my-realty): every flat has two balconies or a double one; depth 1 m.
- READ OFF DRAWING: projecting loggia boxes (1.2-1.5 m) at the ends of both long facades, drawn in blue on the my-realty plans.

**(f) Floor height**

- STATED: clear height 2.64 m (my-realty and tipdoma: "264 см"). Floor-to-floor not stated; slabs are 0.16 m (my-realty), so about 2.8 m is MY ARITHMETIC.
- Other STATED facts: designer KyivZNIIEP; 9 storeys (10 from 1986); outer panels 0.35 m, "на 2 окна"; inner bearing walls 0.16 m.

## 5b. БПС-6 sixteen-storey Kyiv tower

**(a) Plan images — FOUND**

- Typical floor: <https://images.my-realty.kiev.ua/plans/600/a3e3ae449bf51544-poetazhnyj-plan-seriya-neseryjnye.png>
- Ground floor: <https://images.my-realty.kiev.ua/plans/600/347f03f872dc5a2c-poetazhnyj-plan-seriya-neseryjnye.png>
- Facades (labelled 12-storey variant): <https://images.my-realty.kiev.ua/plans/600/9a3a63d16478371a-poetazhnyj-plan-seriya-neseryjnye.png>
- Page: <https://my-realty.kiev.ua/projects-and-plans/bps-6-17>. Redrawn plans, not the original sheets.
- tipdoma.com БПС-6 page (<https://tipdoma.com/2010/02/seriya-bps-6/>) has two photos only, no plan.

**(b) Dimensions**

STATED: one-section building **38.82 x 13.14 m** (text and typical-floor drawing). 12 steps of 3.2 m along the length; three spans across, 5.3 m wide (ground-floor drawing: 5.31 + 1.56 + 5.31 m, plus 1.56 m balcony zone; length 3.0 + 10 x 3.2 + 3.0 = 38.0 m between end supports).

**(c) Flats per floor**

- STATED: **8 per floor: four 1-room, two 2-room, two 3-room** (the ground floor may have 6). 128 flats per section: 64 / 32 / 32. Areas total/living: 1-room 34/12, 41/12, 49/18; 2-room 53/30; 3-room 71/43 to 74/44 m2. Kitchens 8.0-8.3 m2. All 3-room flats are at the gable ends.
- The Pripyat figure of 127 flats is consistent with 128 less one (not explained by any source).
- READ OFF DRAWING: central corridor; 3-room flats fill each end across the full depth; the two 2-room flats flank the stair on the entrance side; the four 1-room flats are on the opposite side.
- The forum post gives slightly different areas: 1-room 34 / 16.1, 2-room 43.8 / 26.5, 3-room 68 / 45, kitchens 8.3-8.5.

**(d) Stairs / lifts / chute**

STATED: 2 lifts (passenger and freight-passenger); refuse chute on each floor by the lift; the stair core is separated from the flats by a passage with a large grilled ventilation opening. READ OFF DRAWING: stair and both lifts together in the middle of the entrance side.

**(e) Balconies**

STATED: balconies in every flat, single, double or paired, 2.5 x 1.5 m or 6.0 x 1.1 m; the kitchen balcony is slanted in plan. READ OFF DRAWING: angled (splayed) balconies at four places on each long side.

**(f) Floor height**

Sources disagree on clear height: my-realty 2.65-2.70 m; tipdoma and the forum post 2.50-2.55 m. Slab 0.14 m. Floor-to-floor not stated. Other STATED facts: outer hung panels 0.3-0.5 m, large technical floor, built 1971-1984, Mosproekt-1 then KyivZNIIEP.

---

## 6. Others

### 111-125 five-storey

**(a)** <https://t-j.ru/111-125-plan/>, two images. **Both are credited "© ChatGPT" in their captions, so they are AI-made illustrations, not project drawings. Do not use them for geometry.**

- <https://opis-cdn.tinkoffjournal.ru/mercury/MXIvccLm3w.section-plan-1280x642.png>: caption "Один из вариантов секции ... просторную однушку". Shows a stair with three flats: two mirrored 2-room flats (16.61 + 11.29 m2, kitchen 7.01) and one 1-room flat (24.22 m2, kitchen 7.09). No lift. No section number given.
- <https://opis-cdn.tinkoffjournal.ru/mercury/jq3KCb9avt.section-plan-02-1280x642.png>: caption "Секция с четырехкомнатной квартирой". Shows a stair with two flats: a 3-room (18.45, 15.17, 7.74; kitchen 8.32) and a 4-room (20.47, 14.40, 11.26, 7.74; kitchen 7.85). By the article's own text this corresponds to an end section (125-011 / -012), but the image does not say so.

**(b)** Not found. **(c)** STATED in the article text: 5-storey row section 125-010 has 1-, 2-, 3-room flats; end sections 125-011 / -012 have 1-, 2-, 4-room; base project 111-125-1 has 6 entrances and 79 flats; areas 1-room 28-36, 2-room 46-57, 3-room 58-65, 4-room 78-80 m2. **(d)** No lift in the 5-storey; chutes not in all sections. **(e)** Recessed loggias. **(f)** Clear height about 2.55 m; inner walls 16 cm.

The stroyinf catalogue has series-125 passports (a result for "125-03 ... рядовая на 36 квартир 2Б-2Б-3Б-3Б" appeared); I did not look for 125-010 / -011 / -012 there.

### 1У-438А-38 brick nine-storey, 54 flats (Lenina 9 and 17)

**(a) FOUND.** Typical floor: <https://images.my-realty.kiev.ua/plans/600/b998e2e042840f0e-poetazhnyj-plan-seriya-1-438.png>; facade: <https://images.my-realty.kiev.ua/plans/600/5ae2e79ed39a9231-poetazhnyj-plan-seriya-1-438.png>; page <https://my-realty.kiev.ua/projects-and-plans/1u-438a-38-215>.

**(b)** Not stated (the "Размер здания" field is empty). READ OFF DRAWING: two rectangular blocks offset diagonally and joined by the stair core, a Z-shaped footprint; no dimensions on the drawing.

**(c)** STATED: **6 flats per floor (2-2-2-2-3-3)**; 54 flats = 36 two-room + 18 three-room. Rooms 10.2 / 16.5 (2-room) and 10.2 / 13.4 / 16.5 m2 (3-room); kitchens 5.7-7.4 m2. READ OFF DRAWING: three flats in each block.

**(d)** STATED: 1 passenger lift; refuse chute on the floor; one entrance. READ OFF DRAWING: lift, stair and chute in the link between the two blocks.

**(e)** STATED: double loggias in every flat; versions with extra gable-end loggias exist. READ OFF DRAWING: loggias on the outer gable ends of each block.

**(f)** Not stated. Other STATED facts: outer walls brick 0.51 m, longitudinal bearing walls, Giprograd Kyiv, 1970-1984, 9 storeys (so OSM's 10 is not supported).

### 164-80-4 brick nine-storey dormitory (Lesi Ukrainky 46, 46Б)

**(a) FOUND.** <https://images.my-realty.kiev.ua/plans/600/44b3ab3a695587f9-poetazhnyj-plan-seriya-80.png>, captioned "План типового этажа 9-этажного дома. Проект 164-80-4 (общежитие)"; page <https://my-realty.kiev.ua/projects-and-plans/80-4-(obshhezhytye)-229>.

**(b)** Not stated. READ OFF DRAWING: two corridor blocks offset from each other and joined by a central hall; a stair and lift at the far end of each block.

**(c)** STATED: 2 blocks of 14 rooms per floor; rooms 9.1-17.0 m2; dormitory for 537 or 1074 places; shared kitchen per 14 rooms (17.0 m2); WC per 2 rooms, shower per 4-5 rooms.

**(d)** STATED: one passenger lift and a refuse chute on the half-landing in each block.

**(e)** STATED: shared balconies. **(f)** Not stated. Outer walls brick 0.55 m, tiled.

### 85-045/1 brick small-family block (Naberezhna 9, Stroiteley 10)

Not found. my-realty has a different series-85 project, 85-017 (9-storey brick, one section, 54 flats, 6 per floor 1-2-2-2-3-3, 32.34 x 16.92 m, clear height 2.50 m): <https://my-realty.kiev.ua/projects-and-plans/85-017-301>. That is a normal-flat tower, not the small-family block, so it should not be used for 85-045/1.

### 1-447С-17 five-storey brick dormitory

Not found. my-realty lists 1-447С-54 (dormitory) and other 1-447С projects, but not -17. Not examined.

---

## What is still missing

1. **111-60**: a readable section plan with room sizes and flat labels; the bay (axis) spacing inside a section; total flat areas; floor-to-floor height. The row = 12.0 m / end = 14.4 m (13.2 m in 111-60-12) split is my arithmetic from the three overall lengths, not stated. The depth digit for 111-60-11 and the one-room living area for 111-60-12 are blurred.
2. **Series 84**: plans of the end sections 84-06 / 84-07 (they probably exist in the same stroyinf folder `Data2/2/4294852/`, but I did not find their ids); the plan of 84-017 (title page found, plan not read); the five-storey sections 84-08 / -09 / -010 used at Stroiteley 19.
3. **121-60-25**: outer dimensions, any official plan, and confirmation of "three 3-room + one 4-room". Only an undimensioned hobbyist redraw was seen. How the towers join in the Pripyat chains is still undocumented.
4. **II-60**: floor-to-floor height; whether the Pripyat houses match the book plan (a forum user says the corridor and stair arrangement differ); refuse chute position.
5. **111-96-3**: which block sections make up the 4-section, 144-flat house; floor-to-floor height (only clear height 2.64 m is stated).
6. **БПС-6**: floor-to-floor height (clear height sources disagree: 2.50-2.55 vs 2.65-2.70 m); why Pripyat has 127 flats, not 128.
7. **111-125**: no real drawing. The two t-j.ru images are AI-generated. Section sizes not found.
8. **1У-438А-38** and **164-80-4**: plans found but no dimensions and no floor height.
9. **85-045/1** and **1-447С-17**: nothing found.

## Not opened (left alone as instructed, or blocked)

- zdanija.ru forum, cyclowiki.org, yastalker.site, pripyat.fandom.com: not tried.
- kvmeter.ru pages: not opened (failed in the earlier round). Only its image files were viewed, as embedded in the stalker-tour forum page.
- reddit.com (r/chernobyl thread with a plan of Lenina 2, and a thread on 111-60-12 flat layout): blocked.
- ru.wikipedia "121-60-25": 404. dic.academic.ru mirror: 502. ru.ruwiki.ru: 401.
- radikal.ru images in the forum topic (photos of project documents found at the Jupiter plant): the host now serves an advert instead.
- duckduckgo.com: bot check. Not pursued.
- The PDF versions of the stroyinf passports were not fetched; only the page-image scans were viewed.

## 111-60 follow-up search (2026-12-12)

Looked again for a flat-level plan of 111-60-9/-11/-12. Nothing better than the small catalogue sheets was reachable.

- zdanija.ru forum thread "Общесоюзная серия 111-60" (<https://www.zdanija.ru/forum/topic-755-seriya-111-60.html>): search results say it holds a five-storey section plan and a Pripyat resident's plan drawn from memory. Still refuses access (403).
- tipdoc.ru pages for 111-60-9 and 111-60-11: only the facade cover image is shown. They sell a project "passport" PDF (812 roubles) and the full drawing album; not bought. They date the projects to 1967, TsNIIEP zhilishcha.
- prawdom.ru series 60 page: two small images (<https://prawdom.ru/progjekt_docs/60.jpg>, `60-2.jpg`), not confirmed to be plans; its certificate fails, so not downloaded.
- VK album: 149 photos, but beyond the four sheets already saved they are photographs of buildings; a sign-up prompt now covers the album.
- No measured flat plans from sister towns turned up in search.
