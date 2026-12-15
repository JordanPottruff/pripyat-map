# photobuildings.com — Pripyat residential buildings

Read on 2026-12-12. Nothing here is from search snippets; every row comes from the site's own pages.

## How it was read

- City page: https://photobuildings.com/cities/2474/ (Припять; 12 streets listed)
- Full object list: https://photobuildings.com/list.php?cid=2474 — 225 records, 8 pages (`&st=0,30,...,210`). All 8 pages were read; row count received = 225.
- Series statistics: https://photobuildings.com/show.php?cid=2474 — the per-series counts there agree exactly with the rows below (121-60-25 = 42, 111-60-11 = 17, 111-60-12 = 11, 111-60-9 = 11, 84-05.. = 21, etc.), so the list is believed complete and correctly transcribed.
- Object URL pattern: `https://photobuildings.com/object/NNN/`. Project page pattern: `https://photobuildings.com/projects/NNN/`. List of a series within Pripyat: `https://photobuildings.com/list.php?cid=2474&mid=NNN` (same NNN as the project page).
- Pages were read through a fetch tool that converts and summarises the page, not as raw HTML. Series text is as the list page shows it. Two object pages were opened individually (235659, 298462) and agreed with the list.

Year column: the site has "start" and "end of construction" fields. Written here as the site gives it; "≤ 1986" = "1986 or earlier", "≈" = approximate. Where two values are given they are start / end. On list pages 5–7 the fetch tool rendered the two fields inconsistently, so for those rows treat which value is start and which is end as slightly uncertain (flagged with *).

Of the 225 records, 147 are residential (Жилой дом / Общежитие): 126 are matched to a CSV row in section 1 and 21 are listed in section 2. The other 78 (shops, kindergartens, schools, etc.) are not listed here. On the CSV side, 129 of 162 rows get a site object (8 of them "probable", 4 by dormitory name, 3 in the two ambiguous cases) and 33 get none.

## 1. Table matched to buildings_base.csv

Match column: `exact` = same street and number; `name` = matched by dormitory name because the house number differs; `probable` = CSV row has no street, matched by number + position; `ambiguous` = see note. Rows with "—" have no object on the site.

| ID | CSV address (storeys) | Address on site | Floors | Year | Series as stated | Object URL | Match |
|---|---|---|---|---|---|---|---|
| B001 | Budivelnykiv 1 (9) | Проспект Строителей, 1 | 9 | ≤ 1986 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/335159/ | exact |
| B002 | Budivelnykiv 7 (9) | Проспект Строителей, 7 | 9 | ≈ 1984 / ≤ 1986 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/335203/ | exact |
| B003 | Budivelnykiv 12 (9) | — | | | | | no site object "Строителей, 12" |
| B004 | Budivelnykiv 13 (5) | — | | | | | none (site has Строителей 19 and 21 as 5-storey; see section 2) |
| B005 | Budivelnykiv 15 (9) | — | | | | | none under this address (site has Героев Сталинграда 15, see section 2) |
| B006 | Budivelnykiv 17 (9) | — | | | | | none under this address (site has Героев Сталинграда 17, see section 2) |
| B007 | Budivelnykiv 19 (5) | Проспект Строителей, 19 | 5 | ≈ 1984 / ≤ 1986 | 84 (секции 5-этажных домов) | https://photobuildings.com/object/335206/ | exact |
| B008 | Budivelnykiv 22 (9) | Проспект Строителей, 22 | 9 | ≤ 1985 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/317139/ | exact |
| B009 | Budivelnykiv 24 (9) | Проспект Строителей, 24 | 9 | ≥ 1982 / ≤ 1985 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/335215/ | exact |
| B010 | Budivelnykiv 26 (9) | Проспект Строителей, 26 | 9 | ≈ 1984 / ≈ 03.1985 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/317140/ | exact |
| B011 | Budivelnykiv 28 (9) | Проспект Строителей, 28 | 9 | ≈ 1983 / ≈ 12.1985 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/335216/ | exact |
| B012 | Budivelnykiv 34 (9) | Проспект Строителей, 34 | 9 | ≈ 1984 / ≈ 03.1985 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/335219/ | exact |
| B013 | Druzhby Narodiv 1 (9) | Улица Дружбы Народов, 1 | 9 | ≈ 05.1978 | 121-60-25 | https://photobuildings.com/object/190693/ | exact |
| B014 | Druzhby Narodiv 2, Гуртожиток № 4 (5) | Улица Дружбы Народов, 4 — Общежитие №4 | 5 | ≤ 1986 | 1-447С-17 | https://photobuildings.com/object/298473/ | name (site number 4, CSV number 2) |
| B015 | Druzhby Narodiv 3, Гуртожиток № 3 (5) | Улица Дружбы Народов, 3 — Общежитие №3 | 5 | ≤ 1986 | 1-447С-17 | https://photobuildings.com/object/298472/ | exact |
| B016 | Druzhby Narodiv 4, Гуртожиток № 2 (5) | Улица Дружбы Народов, 8 — Общежитие №2 | 5 | ≤ 1986 | 1-447С-17 | https://photobuildings.com/object/298484/ | name (site number 8, CSV number 4) |
| B017 | Druzhby Narodiv 5 (5) | Улица Дружбы Народов, 5 | 5 | ≤ 1986 | 111-60-11 | https://photobuildings.com/object/298475/ | exact |
| B018 | Druzhby Narodiv 7 (5) | Улица Дружбы Народов, 7 | 5 | ≤ 1986 | 111-60-11 | https://photobuildings.com/object/298482/ | exact |
| B019 | Druzhby Narodiv 9 (5) | Улица Дружбы Народов, 9 | 5 | ≤ 1986 | 111-60-9 | https://photobuildings.com/object/298485/ | exact |
| B020 | Druzhby Narodiv 10, Гуртожиток № 1 (5) | Улица Дружбы Народов, 10 — Общежитие №1 | 5 | 12.1970 – 1971 | 1-447С-17 | https://photobuildings.com/object/298487/ | exact |
| B021 | Druzhby Narodiv 11 (5) | Улица Дружбы Народов, 11 | 5 | ≤ 1986 | 111-60-11 | https://photobuildings.com/object/298488/ | exact |
| B022 | Druzhby Narodiv 12, Гуртожиток № 5 (5) | Улица Дружбы Народов, 12 — Общежитие №5 | 5 | ≤ 1986 | no series; filed only under category "Общественные здания и сооружения" | https://photobuildings.com/object/298489/ | exact |
| B023 | Druzhby Narodiv 13 (5) | Улица Дружбы Народов, 13 | 5 | ≤ 1986 | 111-60-11 | https://photobuildings.com/object/298490/ | exact |
| B024 | Druzhby Narodiv 15 (9) | Улица Дружбы Народов, 15 | 9 | ≤ 1986 | 121-60-25 | https://photobuildings.com/object/298491/ | exact |
| B025 | Entuziastiv 1, Гуртожиток № 6 (5) | Улица Энтузиастов, 1 — Общежитие №6 | 5 | ≈ 1976 | no series; category "Типовые и повторно применяемые проекты и серии кирпичных жилых домов" | https://photobuildings.com/object/334937/ | exact |
| B026 | Entuziastiv 3, Гуртожиток № 7 (5) | Улица Энтузиастов, 3 — Общежитие №7, детская комната милиции и штаб ДНД | 5 | ≈ 1975 | no series; same brick-houses category | https://photobuildings.com/object/334938/ | exact |
| B027 | Entuziastiv 6, Гуртожиток № 17 (5) | Улица Энтузиастов, 5 — Общежитие №17 | 5 | ≈ 1975 | no series; same brick-houses category | https://photobuildings.com/object/334939/ | name (site number 5, CSV number 6) |
| B028 | Entuziastiv 15, Гуртожиток № 18 (5) | Улица Энтузиастов, 15 — Общежитие №8 | 4 | 1982 | 161-125-7 | https://photobuildings.com/object/335026/ | exact address; site calls it №8 and 4 floors, CSV №18 and 5 |
| B029 | Heroiv Stalinhradu 1 (9) | Улица Героев Сталинграда, 1 (two objects) | 9 / 9 | ≤ 1986 / ≤ 1986 | 121-60-25 (object 298080) and 84 (object 298081) | https://photobuildings.com/object/298080/ and https://photobuildings.com/object/298081/ | ambiguous: site has two objects at this address with different series; CSV has one footprint |
| B030 | Heroiv Stalinhradu 2 (9) | Улица Героев Сталинграда, 2 | 9 | ≤ 1985 | 121-60-25 | https://photobuildings.com/object/297778/ | exact |
| B031 | Heroiv Stalinhradu 4 (9) | Улица Героев Сталинграда, 4 | 9 | ≤ 1986 | 121 | https://photobuildings.com/object/298407/ | exact |
| B032 | Heroiv Stalinhradu 6 (9) | Улица Героев Сталинграда, 6 | 9 | ≤ 1986 | 121-60-25 | https://photobuildings.com/object/298409/ | exact |
| B033 | Heroiv Stalinhradu 7 (9) | Улица Героев Сталинграда, 7 | 9 | ≤ 1986 | 84 | https://photobuildings.com/object/298412/ | exact |
| B034 | Heroiv Stalinhradu 8 (9) | Улица Героев Сталинграда, 8 | 9 | ≤ 1986 | 84 | https://photobuildings.com/object/298413/ | exact |
| B035 | Heroiv Stalinhradu 10 (9) | Улица Героев Сталинграда, 10 | 9 | ≤ 1986 | 121 | https://photobuildings.com/object/298657/ | exact |
| B036 | Heroiv Stalinhradu 12 (16) | Улица Героев Сталинграда, 12 | 16 | ≤ 1985 | II-60 | https://photobuildings.com/object/235662/ | exact |
| B037 | Heroiv Stalinhradu 13-А (9) | — | | | | | no "13А" on site (site has Героев Сталинграда 13, see section 2) |
| B038 | Heroiv Stalinhradu 16 (16) | — | | | | | no "16" on site (site's other 16-storey here is "Героев Сталинграда, 9 / Строителей, 18", see section 2) |
| B039 | Hidroproektivska 1 (9) | Гидропроектовская улица, 1 | 9 | ≤ 02.1985 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/298410/ | exact |
| B040 | Hidroproektivska 3 (9) | Гидропроектовская улица, 3 | 9 | ≈ 03.1985 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/298411/ | exact |
| B041 | Kurchatova 1 (9) | Улица Курчатова, 1 | 9 | ≤ 1986 | 121-60-25 | https://photobuildings.com/object/298493/ | exact |
| B042 | Kurchatova 3 (9) | Улица Курчатова, 3 | 9 | ≈ 1978 | 121-60-25 | https://photobuildings.com/object/298494/ | exact |
| B043 | Kurchatova 5 (9) | Улица Курчатова, 5 | 9 | ≤ 1986 | 121-60-25 | https://photobuildings.com/object/298495/ | exact |
| B044 | Kurchatova 7-А (9) | Улица Курчатова, 7А | 9 | ≤ 1986 | 111-94-3 | https://photobuildings.com/object/298498/ | exact (note: the site's own project page describes 111-94-3 as a 5-storey 8-section house — conflicts with 9 floors) |
| B045 | Kurchatova 9 (5) | Улица Курчатова, 9 | 5 | ≤ 1986 | 111-60-11 | https://photobuildings.com/object/298501/ | exact |
| B046 | Kurchatova 11 (5) | Улица Курчатова, 11 | 5 | ≤ 1986 | 111-60-11 | https://photobuildings.com/object/298502/ | exact |
| B047 | Kurchatova 18 (5) | Улица Курчатова, 18 | 5 | ≤ 1986 | 111-60-11 | https://photobuildings.com/object/298658/ | exact |
| B048 | Kurchatova 20 (9) | Улица Курчатова, 20 | 9 | ≤ 1986 | 121Т (тольяттинская) | https://photobuildings.com/object/298662/ | exact |
| B049, B050, B051 | Kurchatova 22 (5), three CSV fragments | Улица Курчатова, 22 | 5 | ≤ 1986 | 111-60-9 | https://photobuildings.com/object/298663/ | exact (one site object) |
| B052 | Kurchatova 27 (5) | Улица Курчатова, 27 | 5 | ≤ 1986 | 111-60-11 | https://photobuildings.com/object/298666/ | exact |
| B053 | Kurchatova 31 (5) | Улица Курчатова, 31 | 5 | ≤ 1986 | 111-60-11 | https://photobuildings.com/object/298668/ | exact |
| B054 | Kurchatova 33 (5) | Улица Курчатова, 33 | 5 | ≤ 1986 | 111-60-12 | https://photobuildings.com/object/298669/ | exact |
| B055 | Kurchatova 35 (9) | Улица Курчатова, 35 | 9 | ≤ 1986 | 121-60-25 | https://photobuildings.com/object/298671/ | exact (site also has a second object "Леси Украинки, 24 / Курчатова, 35", used for B108) |
| B056 | Lazareva 1/14 (16) | Улица Сержанта Лазарева, 1 / Улица Курчатова, 14 | 16 | not given | II-60 | https://photobuildings.com/object/235664/ | exact |
| B057 | Lazareva 3 (9) | Улица Сержанта Лазарева, 3 | 9 | ≤ 1980 * | 121 | https://photobuildings.com/object/262455/ | exact |
| B058 | Lazareva 7 (16) | Улица Сержанта Лазарева, 7 | 16 | not given | II-60 | https://photobuildings.com/object/235663/ | exact |
| B059 | Lazareva 8, Гуртожиток №8 ГПТУ (5) | — | | | | | none (site only has "Сержанта Лазарева, 6 — ГПТУ №8", 4 floors, a school building, not a dormitory) |
| B060 | Lazareva 9 (9) | Улица Сержанта Лазарева, 9 | 9 | ≤ 1986 * | 121 | https://photobuildings.com/object/298033/ | exact |
| B061 | Lenina 1 (5) | Проспект Ленина, 1 | 5 | 1976 – 1978 | 111-60-12 | https://photobuildings.com/object/298075/ | exact |
| B062 | Lenina 1-А (5) | Проспект Ленина, 1А | 5-6 | 1976 – 1978 | 111-60-9 | https://photobuildings.com/object/298034/ | exact |
| B063 | Lenina 1Б (9) | Проспект Ленина, 1Б | 9 | 1977 – 1978 | 94 | https://photobuildings.com/object/298672/ | exact |
| B064 | Lenina 2 (9) | Проспект Ленина, 2 | 9 | ≈ 1978 | 121-60-25 | https://photobuildings.com/object/297877/ | exact |
| B065 | Lenina 3 (5) | Проспект Ленина, 3 | 5 | 1974 – 1976 | 111-60-12 | https://photobuildings.com/object/298673/ | exact |
| B066 | Lenina 4 (9) | Проспект Ленина, 4 | 9 | ≈ 1977 | 121-60-25 | https://photobuildings.com/object/297876/ | exact |
| B067 | Lenina 5 (5) | Проспект Ленина, 5 | 5 | 1972 – 1973 | 111-60-9 | https://photobuildings.com/object/298992/ | exact |
| B068 | Lenina 6 (5) | Проспект Ленина, 6 | 5 | ≤ 1986 | 111-60-11 | https://photobuildings.com/object/298076/ | exact |
| B069 | Lenina 7 (5) | Проспект Ленина, 7 | 5 | ≤ 1986 | 111-60-11 | https://photobuildings.com/object/298997/ | exact |
| B070 | Lenina 7-А (5) | Проспект Ленина, 7А | 5 | ≤ 1986 | 111-60-9 | https://photobuildings.com/object/298998/ | exact |
| B071 | Lenina 8 (5) | Проспект Ленина, 8 | 5 | ≤ 1986 | 111-60-12 | https://photobuildings.com/object/307273/ | exact |
| B072 | Lenina 9 (10) | Проспект Ленина, 9 | 9 | ≤ 1986 | 1У-438А-38 | https://photobuildings.com/object/315601/ | exact (site says 9 floors, CSV 10) |
| B073 | Lenina 10 (5) | Проспект Ленина, 10 | 5 | ≈ 1973 | 111-60-11 | https://photobuildings.com/object/334897/ | exact |
| B074 | Lenina 11 (5) | — | | | | | no site object |
| B075 | Lenina 12 (5) | Проспект Ленина, 12 | 5 | ≈ 1971 | 111-60-11 | https://photobuildings.com/object/334899/ | exact |
| B076 | Lenina 13 (5) | Проспект Ленина, 13 | 5 | ≈ 1976 | 111-60-9 | https://photobuildings.com/object/334898/ | exact |
| B077 | Lenina 14 (5) | Проспект Ленина, 14 | 5 | ≈ 1971 | 111-60-12 | https://photobuildings.com/object/334902/ | exact |
| B078 | Lenina 15 (5) | Проспект Ленина, 15 | 5 | ≤ 1986 | 111-60-12 | https://photobuildings.com/object/307274/ | exact |
| B079 | Lenina 15-А (5) | — | | | | | no site object |
| B080 | Lenina 16 (5) | Проспект Ленина, 16 | 5 | ≈ 1971 | 111-60-9 | https://photobuildings.com/object/334903/ | exact |
| B081 | Lenina 17 (10) | Проспект Ленина, 17 | 9 | ≤ 1986 | 1У-438А-38 | https://photobuildings.com/object/315602/ | exact (site says 9 floors, CSV 10) |
| B082 | Lenina 18 (5) | Проспект Ленина, 18 | 5 | ≤ 1986 | 111-60-12 | https://photobuildings.com/object/307275/ | exact |
| B083 | Lenina 19 (5) | Проспект Ленина, 19 | 5 | ≈ 1976 | 111-60-12 | https://photobuildings.com/object/334904/ | exact |
| B084 | Lenina 20 (5) | Проспект Ленина, 20 | 5 | ≈ 1973 | 111-60-11 | https://photobuildings.com/object/334905/ | exact |
| B085 | Lenina 21 (5) | Проспект Ленина, 21 | 5 | ≈ 1976 | 111-60-9 | https://photobuildings.com/object/334906/ | exact |
| B086 | Lenina 22 (5) | Проспект Ленина, 22 | 5 | ≈ 1973 | 111-60-11 | https://photobuildings.com/object/334907/ | exact |
| B087 | Lenina 23 (5) | Проспект Ленина, 23 | 5 | ≤ 1986 | 111-60-12 | https://photobuildings.com/object/307276/ | exact |
| B088 | Lenina 24 (5) | Проспект Ленина, 24 | 5 | ≈ 1973 | 111-60-12 | https://photobuildings.com/object/334908/ | exact |
| B089 | Lenina 26 (5) | Проспект Ленина, 26 | 5 | ≈ 1973 | 111-60-9 | https://photobuildings.com/object/303029/ | exact |
| B090 | Lenina 28 (5) | Проспект Ленина, 28 | 5 | ≤ 1986 | 111-60-12 | https://photobuildings.com/object/307277/ | exact |
| B091 | Lenina 30 (5) | Проспект Ленина, 30 | 5 | ≈ 1973 | 111-60-11 | https://photobuildings.com/object/334936/ | exact |
| B092 | Lenina 32/13, Білий Дім (9) | Проспект Ленина, 32 / Улица Курчатова, 13 | 9 | 1979 | 87 (кирпичные) | https://photobuildings.com/object/49972/ | exact |
| B093 | Lesi Ukrainky 1 (5) | Улица Леси Украинки, 1 | 5 | 1977 – 1979 | 111-60-11 | https://photobuildings.com/object/298074/ | exact |
| B094 | Lesi Ukrainky 1-А (9) | Улица Леси Украинки, 1А | 9 | 1977 – 1979 | 121-60-25 | https://photobuildings.com/object/256989/ | exact |
| B095 | Lesi Ukrainky 2 (5) | Улица Леси Украинки, 2 | 5 | 1974 – 1976 | 111-60-9 | https://photobuildings.com/object/335352/ | exact |
| B096 | Lesi Ukrainky 2-А (9) | Улица Леси Украинки, 2А | 9 | 1978 * | 121-60-25 | https://photobuildings.com/object/256988/ | exact |
| B097 | Lesi Ukrainky 4-А (5) | — | | | | | no site object |
| B098 | Lesi Ukrainky 8 (5) | — | | | | | no site object |
| B099 | Lesi Ukrainky 12 (5) | — | | | | | no site object |
| B100 | Lesi Ukrainky 12А (5) | — | | | | | no site object |
| B101 | Lesi Ukrainky 14 (5) | — | | | | | no site object |
| B102 | Lesi Ukrainky 14-А (9) | Улица Леси Украинки, 14А | 9 | 1986 * | 121-60-25 | https://photobuildings.com/object/298041/ | exact |
| B103 | Lesi Ukrainky 16 (5) | — | | | | | no site object |
| B104 | Lesi Ukrainky 18 (5) | — | | | | | no site object |
| B105 | Lesi Ukrainky 18-А (9) | Улица Леси Украинки, 18А | 9 | ≤ 1986 * | 121-60-25 | https://photobuildings.com/object/298040/ | exact |
| B106 | Lesi Ukrainky 20 (5) | — | | | | | no site object |
| B107 | Lesi Ukrainky 22 (5) | — | | | | | no site object |
| B108 | Lesi Ukrainky 24 (9) | Улица Леси Украинки, 24 / Улица Курчатова, 35 | 9 | ≤ 1986 * | 121-60-25 | https://photobuildings.com/object/298039/ | exact |
| B109 | Lesi Ukrainky 26 (5-storey bar) | — | | | | | no 5-storey object at this address on site |
| B110 | Lesi Ukrainky 26 (9, 47x32 m) | Улица Леси Украинки, 26 | 9 | ≤ 1986 * | 121-60-25 | https://photobuildings.com/object/298082/ | exact address; assigned to B110 not B109 because site says 9 floors |
| B111 / B112 | Lesi Ukrainky 28 (9; 93x50 m and 23x21 m) | Улица Леси Украинки, 28 | 9 | ≤ 1986 * | 121-60-25 | https://photobuildings.com/object/298084/ | ambiguous: one site object, two CSV footprints with this number |
| B113 | Lesi Ukrainky 28А (9) | Улица Леси Украинки, 28А | 9 | not given | 121-60-25 | https://photobuildings.com/object/266281/ | exact |
| B114 | Lesi Ukrainky 30 (9) | Улица Леси Украинки, 30 | 9 | ≤ 1986 * | 121-60-25 | https://photobuildings.com/object/298083/ | exact |
| B115 | Lesi Ukrainky 34 (9) | Улица Леси Украинки, 34 | 9 | ≤ 1986 * | 121-60-25 | https://photobuildings.com/object/298086/ | exact |
| B116 | Lesi Ukrainky 34-А (9) | Улица Леси Украинки, 34А | 9 | ≤ 1986 * | 121-60-25 | https://photobuildings.com/object/298085/ | exact |
| B117 | Lesi Ukrainky 36 (9) | Улица Леси Украинки, 36 | 9 | ≤ 1986 * | 121-60-25 | https://photobuildings.com/object/307279/ | exact |
| B118 | Lesi Ukrainky 36-А (9) | Улица Леси Украинки, 36А | 9 | ≤ 1986 * | 121-60-25 | https://photobuildings.com/object/307278/ | exact |
| B119 | Lesi Ukrainky 38/2 (16) | Улица Леси Украинки, 38/2 | 16 | not given | II-60 | https://photobuildings.com/object/236068/ | exact |
| B120 | Lesi Ukrainky 42 (9) | Улица Леси Украинки, 42 | 9 | ≤ 1986 * | 121-60-25 | https://photobuildings.com/object/307282/ | exact |
| B121 | Lesi Ukrainky 44 (9) | Улица Леси Украинки, 44 | 9 | ≤ 1982 * | 121-60-25 | https://photobuildings.com/object/307283/ | exact |
| B122 | Lesi Ukrainky 50/2 (9) | Улица Леси Украинки, 50 / Проспект Строителей, 2 | 9 | ≥ 1982 / ≤ 1985 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/307285/ | exact |
| B123 | Lesi Ukrainky 52, "Фудзіяма" (16) | Улица Леси Украинки, 52 | 16 | not given | БПС-6 | https://photobuildings.com/object/235659/ | exact |
| B124 | Lesi Ukrainky 56 (16) | Улица Леси Украинки, 56 | 16 | not given | БПС-6 | https://photobuildings.com/object/235660/ | exact |
| B125 | Lesi Ukrainky 58 (5) | — | | | | | no site object |
| B126 | Naberezhna 1, dormitory (9) | Набережная улица, 1 — Общежитие №21 | 9 | ≈ 1981 | 121-60-25 | https://photobuildings.com/object/298077/ | exact |
| B127 | Naberezhna 2, Сімейні гуртожитки № 15 (5) | Набережная улица, 2А — Общежитие №15 и 16 | 5 | ≈ 1975 | 125 | https://photobuildings.com/object/335148/ | name (site has one object for both dorms, at 2А; site's "Набережная, 2" is a 2-floor hotel "Ласточка") |
| B128 | Naberezhna 2-А, Сімейні гуртожитки № 16 (5) | Набережная улица, 2А — Общежитие №15 и 16 | 5 | ≈ 1975 | 125 | https://photobuildings.com/object/335148/ | exact (same object as B127) |
| B129 | Naberezhna 3, Гуртожиток «Смолоскип» (9) | Набережная улица, 3 — Общежитие №20 "Факел" | 9 | ≈ 1980 | 121-60-25 | https://photobuildings.com/object/298078/ | exact |
| B130 | Naberezhna 5 (9) | — | | | | | no site object (site has Набережная 4 and 9, see section 2) |
| B131 | Semikhodska 7 (9) | — | | | | | street not on site (site has "Гидропроектовская, 7", see section 2) |
| B132 | Sportyvna 1/40 (9) | Спортивная улица, 1/40 | 9 | not given | 121-60-25 | https://photobuildings.com/object/256992/ | exact |
| B133 | Sportyvna 3 (5) | — | | | | | no site object |
| B134 | Sportyvna 4 (9) | Спортивная улица, 4 | 9 | not given | 121-60-25 | https://photobuildings.com/object/256995/ | exact |
| B135 | Sportyvna 5 (9) | Спортивная улица, 5 | 9 | ≤ 1986 * | 121-60-25 | https://photobuildings.com/object/298037/ | exact |
| B136 | Sportyvna 6 (9) | Спортивная улица, 6 | 9 | not given | 121-60-25 | https://photobuildings.com/object/256994/ | exact |
| B137 | Sportyvna 7 (9) | Спортивная улица, 7 | 9 | ≤ 1986 * | 121-60-25 | https://photobuildings.com/object/298036/ | exact |
| B138 | Sportyvna 8 (9) | Спортивная улица, 8 | 9 | not given | 121-60-25 | https://photobuildings.com/object/256993/ | exact |
| B139 | Sportyvna 9 (9) | Спортивная улица, 9 | 9 | ≤ 1986 * | 121-60-25 | https://photobuildings.com/object/298035/ | exact |
| B140 | Sportyvna 10 (9) | — | | | | | no site object |
| B141 | Sportyvna 12 (9) | Спортивная улица, 12 | 9 | ≤ 1985 * | 121-60-25 | https://photobuildings.com/object/307280/ | exact |
| B142 | Sportyvna 12-А (9) | Спортивная улица, 12А | 9 | ≤ 1986 * | 121-60-25 | https://photobuildings.com/object/307281/ | exact |
| B143 | Sportyvna 13 (5) | — | | | | | no site object |
| B144 | Sportyvna 17 (9) | Спортивная улица, 17 | 9 | ≤ 1986 * | 121-60-25 | https://photobuildings.com/object/298038/ | exact |
| B145 | Sportyvna 17-А (9) | Спортивная улица, 17А | 9 | 1983 * | 94 | https://photobuildings.com/object/334896/ | exact |
| B146 | Sportyvna 19/13 (9) | Спортивная улица, 19 корп. 13 — Общежитие | 9 | ≤ 1986 * | 121-60-25 | https://photobuildings.com/object/298079/ | exact (site calls it a dormitory) |
| B147–B150 | Zavodska, no numbers (4) | — | | | | | street not on site |
| B151 | (no street) 4 (9) | Проспект Строителей, 4 | 9 | ≥ 1982 / ≤ 1985 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/335163/ | probable |
| B152 | (no street) 6 (9) | Проспект Строителей, 6 | 9 | ≥ 1982 / ≤ 1985 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/335174/ | probable |
| B153 | (no street) 14 (9) | Проспект Строителей, 14 | 9 | ≈ 1983 / 1984 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/307232/ | probable (site also has 14А, same series) |
| B154 | (no street) 30 (9) | Проспект Строителей, 30 | 9 | ≈ 11.1983 / ≈ 03.1985 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/335218/ | probable |
| B155 | (no street) 32 (9) | Проспект Строителей, 32 | 9 | ≈ 1984 | 96 (секции 9-этажных домов) | https://photobuildings.com/object/335220/ | probable |
| B156 | (no street) 36 (9) | Проспект Строителей, 36 | 9 | ≤ 1985 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/335340/ | probable |
| B157 | (no street) 38 (9) | Проспект Строителей, 38 | 9 | ≤ 1986 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/335345/ | probable |
| B158 | (no street) 40 (9) | Проспект Строителей, 40 | 9 | ≈ 1984 / ≈ 05.1985 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/335341/ | probable |
| B159–B162 | no address | — | | | | | cannot be matched by address |

The "probable" rows B151–B158: the CSV gives a house number but no street. Their coordinates continue the Budivelnykiv/Строителей row (B151 and B152 sit right beside B122 "Lesi Ukrainky 50 / Строителей 2"), and the site has a Строителей object with each of those numbers. This is my matching, not something the site states — check on a map before relying on it.

## 2. Residential site objects with no match in the CSV

| Address on site | Name | Floors | Year | Series as stated | Object URL | Note |
|---|---|---|---|---|---|---|
| Улица Героев Сталинграда, 9 / Проспект Строителей, 18 | Жилой дом | 16 | ≈ 05.1982 / 1983 | II-60 | https://photobuildings.com/object/235665/ | CSV has a 16-storey at "Heroiv Stalinhradu 16" (B038) and none at 9 or Budivelnykiv 18 — possibly the same building under another number; not confirmed |
| Улица Героев Сталинграда, 13 | Жилой дом | 9 | ≤ 1986 | 111-96-3 | https://photobuildings.com/object/298462/ | CSV has "Heroiv Stalinhradu 13-А" (B037) and "Budivelnykiv 13" (B004, 5 storeys) — not confirmed which |
| Улица Героев Сталинграда, 15 | Жилой дом | 9 | ≤ 1986 | 111-96-3 | https://photobuildings.com/object/298463/ | CSV has "Budivelnykiv 15" (B005, 9 storeys) — possibly the same building; not confirmed |
| Улица Героев Сталинграда, 17 | Жилой дом | 9 | ≤ 1986 | 111-96-3 | https://photobuildings.com/object/298464/ | CSV has "Budivelnykiv 17" (B006, 9 storeys) — possibly the same building; not confirmed |
| Гидропроектовская улица, 7 | Жилой дом | 9 | ≤ 1985 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/298087/ | CSV has "Semikhodska 7" (B131, 9 storeys) — possibly the same; not confirmed |
| Гидропроектовская улица, 11 | Жилой дом | ? | not given | none; category "Панельные жилые дома" only | https://photobuildings.com/object/335342/ | |
| Гидропроектовская улица, 13 | Жилой дом | ? | not given | none; category "Панельные жилые дома" only | https://photobuildings.com/object/335343/ | |
| Улица Курчатова, 26 | Жилой дом | 5 | ≤ 1986 | 111-60-9 | https://photobuildings.com/object/298664/ | |
| Улица Леси Украинки, 6 | Жилой дом | 9 | not given | 121-60-25 | https://photobuildings.com/object/256987/ | |
| Улица Леси Украинки, 10 | Жилой дом | 9 | not given | 121-60-25 | https://photobuildings.com/object/256986/ | |
| Улица Леси Украинки, 30Б | Жилой дом | 9 | ≤ 1986 * | 121-60-25 | https://photobuildings.com/object/310852/ | |
| Улица Леси Украинки, 46 | Общежитие | 9 | ≈ 1983 * | 164-80-4 | https://photobuildings.com/object/297595/ | |
| Улица Леси Украинки, 46Б | Общежитие | 9 | not given | 164-80-4 | https://photobuildings.com/object/297594/ | |
| Улица Леси Украинки, 54 | Жилой дом | 9 | ≤ 1986 * | 84 | https://photobuildings.com/object/307284/ | |
| Проспект Строителей, 8 | Жилой дом | 9 | ≤ 1986 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/307231/ | |
| Проспект Строителей, 10 | Жилой дом | 9 | ≤ 1986 | 85-045/1, 85-045/1.2 | https://photobuildings.com/object/106762/ | |
| Проспект Строителей, 14А | Жилой дом | 9 | ≈ 1984 / ≤ 1986 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/335213/ | |
| Проспект Строителей, 16 | Жилой дом | 9 | 1982 / ≈ 1984 | 84-05, -06, -07, -017, -018 | https://photobuildings.com/object/307272/ | |
| Проспект Строителей, 21 | Жилой дом | 5 | ≤ 1982 / ≤ 1984 | 111-125-8 | https://photobuildings.com/object/335205/ | CSV has two 5-storey rows here: Budivelnykiv 13 (B004) and 19 (B007) |
| Набережная улица, 4 | Общежитие №19 | 9 | ≈ 1980 | 4750-10, 4750-11, 9253 | https://photobuildings.com/object/315052/ | CSV has "Naberezhna 5" (B130, 9 storeys) with no site match |
| Набережная улица, 9 | Жилой дом | 9 | ≤ 1983 | 85-045/1, 85-045/1.2 | https://photobuildings.com/object/106761/ | |

Also on the site but not a dwelling: Набережная улица, 2 — Гостиница "Ласточка" при профилактории, 2 floors, ≤ 1979, filed under the brick residential category (https://photobuildings.com/object/335030/).

Many of these probably do correspond to the CSV's unnumbered rows (B159–B162) or to rows where OSM and the site use different numbers; the site pages read here carry no coordinates, so that cannot be settled from this source alone. The site has a map view (https://photobuildings.com/map.php?cid=2474) that was not read.

## 3. Per-series notes (from the site's project pages)

Counts in brackets = objects in Pripyat per the site's statistics page.

**Серия 60** [82 in Pripyat] — https://photobuildings.com/projects/2121/ — "Жилые дома", panels, 5 and 9 floors. No designer given on the series page. 266 objects in the database; biggest sets: Курчатов 70, Припять 82, Полярные Зори 24, Тихвин 10, Энергодар 8. Sub-projects listed: 111-60-11, 111-60-12, 111-60-26, 111-60-9, 121-60-25, 4750-10/4750-11/9253, 60-029/60-030.

- **121-60-25** [42] — https://photobuildings.com/projects/2188/ — designer ЦНИИЭП жилища; 9 floors; panels; floor height 270 cm; 36 flats; description "1-секционный дом точечного типа." 131 objects: Полярные Зори 24, Курчатов 15, Буйский район (Костромская обл.) 9, Энергодар 8, Удомля 7, Балашиха 6, Тихвин 5, Новочебоксарск 5, Припять 42, plus a few others. Note the site files 42 Pripyat objects under this one-section point-block project, including long multi-section CSV footprints (e.g. Lesi Ukrainky 28, 34, 42; Sportyvna 1/40, 5, 12) — the site makes no distinction between the single tower and the joined groups.
- **111-60-11** [17] — https://photobuildings.com/projects/1394/ — 5 floors, panels, 70 flats, "6-секционный дом". No designer. 28 objects: Припять 17, Курчатов 5, Кашира 3.
- **111-60-12** [11] — https://photobuildings.com/projects/1393/ — 5 floors, panels, 90 flats, "8-секционный дом". No designer. 32 objects: Курчатов 14, Припять 11.
- **111-60-9** [11] — https://photobuildings.com/projects/2118/ — 5 floors, panels, 50 flats, "4-секционный дом". No designer. 20 objects: Припять 11, Чернобыль 4, Кириши 2.
- **4750-10, 4750-11, 9253** [1: Набережная 4] — https://photobuildings.com/projects/3360/ — designer ВИЭЖИП; panels; "4750-10 и 4750-11 — 9-этажные дома; 9253 — 5-этажный вариант". 6 objects: Волгодонск 2, Воронеж, Десногорск, Борки, Припять.

**Серия 84** [26] — https://photobuildings.com/projects/107/ — "Проект разработан для строительства предприятиями Министерства энергетики СССР." 727 objects; Нижнекамск 287, Энергодар 190, Нетешин 37, Припять 26.

- **84-05, -06, -07, -017, -018** [21] — https://photobuildings.com/projects/1777/ — 9 floors; outer walls "Железобетон"; "Девятиэтажные дома из блок-секций (рядовая (05), торцевые (06, 07), угловые (017, 018))". No designer on this page. 539 objects: Нижнекамск 253, Энергодар 147, Нетешин 37, Припять 21, Дудинка 13, Тихвин 10.
- **84 (секции 5-этажных домов)** [1: Строителей 19] — https://photobuildings.com/projects/1234/ — designer ЦНИИЭП жилища; 5 floors; panels; block-sections 84-08 … 84-023 (ordinary 28 flats, end 24, corner 20, 135° turning 20). 81 objects: Энергодар 41.
- Plain **"84"** with no sub-project [4: Героев Сталинграда 1 (second object), 7, 8; Леси Украинки 54].

**Серия 96 (секции 9-этажных домов)** [4] — https://photobuildings.com/projects/5060/ — "9-этажные секции жилых домов"; no designer, material or description given. 134 objects: Запорожье 59, Бердянск 47, Волгодонск 22, Припять 4, Днепр 1, Каменское 1.

- **111-96-3** [3: Героев Сталинграда 13, 15, 17] — https://photobuildings.com/projects/4458/ — "9-этажный 4-секционный жилой дом на 144 квартиры"; approved 1973; panels. Only 4 objects in the whole database: Припять 3, Днепр 1.
- Plain **"96"** [1: Строителей 32].

**Серия II-60** [5: Героев Сталинграда 9/Строителей 18, Героев Сталинграда 12, Леси Украинки 38/2, Лазарева 1, Лазарева 7] — https://photobuildings.com/projects/757/ — designers МНИИТЭП, ЦНИИЭП жилища; 16 floors; reinforced concrete; floor height 2800. 70 objects: Тольятти 35, Курчатов 7, Волгодонск 6, Припять 5, Десногорск 4, Самара 4.

**Серия БПС-6** [2: Леси Украинки 52 and 56] — https://photobuildings.com/projects/803/ — the page gives no designer, floors or description. 142 objects: Киев 139, Припять 2, Украинка 1.

**Серия 121** [4: Героев Сталинграда 4 and 10, Лазарева 3 and 9] — https://photobuildings.com/projects/10/ — no descriptive fields. 1873 objects, very widespread (Казань 303, Орёл 151, Рязань 89, Кириши 73, Черкассы 70 …; Курчатов 12).

**Серия 121Т (тольяттинская)** [1: Курчатова 20] — https://photobuildings.com/projects/3357/ — designer ЦНИИЭП Жилища; approved 1971; 5–10 floors; panels; maker Левобережный ЗЖБИ (Тольяттинский ДСК). 39 objects: Смоленск 16, Тольятти 9, Самара 8, Десногорск 1, Припять 1.

**Серия 94** [3] — https://photobuildings.com/projects/870/ — designer Укргорстройпроект; architects Коган И., Заграничная И., Морозов Д., Писаренко Л. 724 objects: Одесса 280, Кривой Рог 125, Полтава 112, Белая Церковь 69.

- Plain **"94"** [2: Ленина 1Б, Спортивная 17А].
- **111-94-3** [1: Курчатова 7А] — https://photobuildings.com/projects/2252/ — the project page says 5 floors, panels, 120 flats, "8-секционный дом", and this is its only object in the database. The object itself is listed as 9 floors, and the CSV footprint is a short 47 m bar — so the site's own data disagree here.

**Серия 125** [3] — https://photobuildings.com/projects/5/ — "Панельные дома". 520 objects: Казань 249, Йошкар-Ола 114.

- Plain **"125"** [1: Набережная 2А, общежития №15 и 16].
- **111-125-8** [1: Строителей 21] — https://photobuildings.com/projects/1799/ — "Пятиэтажный шестисекционный дом на 89 квартир". 8 objects.
- **161-125-7** [1: Энтузиастов 15] — https://photobuildings.com/projects/5532/ — "5-этажное общежитие на 400 мест"; designer Конструкторское бюро по железобетону РосглавНИИстройпроекта Госстроя РСФСР; approved 29.11.1974; footprint 1080.91 m². 3 objects. (The object itself is listed as 4 floors.)

**Серия 1У-438А (кирпичные), проект 1У-438А-38** [2: Ленина 9 and 17] — https://photobuildings.com/projects/1725/ — "9-этажный 1-секционный жилой дом на 54 квартиры"; designer Киевский гипроград; architects Волик И., Ковшун Н., Татевосян М.; brick; floor height 2.8. 22 objects: Запорожье 7, Харьков 5, Светлодарск 3.

**Серия 87 (кирпичные)** [1: Ленина 32 / Курчатова 13] — https://photobuildings.com/projects/115/ — designer Институт "Донбассгражданпроект"; brick. 2275 objects, mostly Ukraine.

**Серия 85, проект 85-045/1, 85-045/1.2** [2: Строителей 10, Набережная 9] — https://photobuildings.com/projects/538/ — "9-этажный малосемейный жилой дом"; designer ЦНИИЭП Жилища; approved 1978, revised 1983; brick; 143 flats. 179 objects; Припять is the only Ukrainian town.

**Серия 1-447С, проект 1-447С-17** [4: общежития №1–4 on Дружбы Народов] — https://photobuildings.com/projects/51/ — "5-этажный 3-подъездный жилой дом гостиничного типа"; brick. 162 objects: Казань 38, Великий Новгород 15.

**Серия 80 (кирпичные), проект 164-80-4** [2: Леси Украинки 46 and 46Б] — https://photobuildings.com/projects/100/ — "Девятиэтажные общежития на 537 мест …"; designer ЦНИИЭП учебных зданий; approved 1969; brick. 418 objects: Харьков 52, Самара 31, Казань 24, Киев 21.

**No series, category only:** "Типовые и повторно применяемые проекты и серии кирпичных жилых домов" (https://photobuildings.com/projects/3/) for dormitories №6, №7, №17 on Энтузиастов and the hotel at Набережная 2; "Панельные жилые дома" (https://photobuildings.com/projects/2/) for Гидропроектовская 11 and 13; "Общественные здания и сооружения" for dormitory №5 (Дружбы Народов 12).

### Residential object counts by series (site objects, 147 total)

| Series as stated | Objects |
|---|---|
| 121-60-25 | 42 |
| 84-05, -06, -07, -017, -018 | 21 |
| 111-60-11 | 17 |
| 111-60-12 | 11 |
| 111-60-9 | 11 |
| II-60 | 5 |
| 84 (no sub-project) | 4 |
| 121 | 4 |
| 1-447С-17 | 4 |
| 111-96-3 | 3 |
| no series — brick residential category (dormitories №6, №7, №17) | 3 |
| БПС-6 | 2 |
| 94 (no sub-project) | 2 |
| 1У-438А-38 | 2 |
| 85-045/1, 85-045/1.2 | 2 |
| 164-80-4 | 2 |
| no series — "Панельные жилые дома" only | 2 |
| 96 (no sub-project), 84 5-storey sections, 111-94-3, 121Т, 87, 125, 111-125-8, 161-125-7, 4750-10/-11/9253, no series (dormitory №5) | 1 each (10) |

## 4. Gaps and problems

- **CSV rows with no site object (33 rows):** B003, B004, B005, B006, B037, B038, B059, B074, B079, B097, B098, B099, B100, B101, B103, B104, B106, B107, B109, B125, B130, B131, B133, B140, B143, B147–B150, B159–B162, and one of B111/B112. Some of these may be the 21 unmatched site objects under a different number (see notes in section 2).
- **Streets missing from the site:** Заводская and Семиходская have no street page. The site's street list is: Героев Сталинграда, Гидропроектовская, Дружбы Народов, Курчатова, Ленина, Леси Украинки, Огнева, Сержанта Лазарева, Спортивная, Строителей, Набережная, Энтузиастов.
- **5-storey houses on Леси Украинки (4А, 8, 12, 12А, 14, 16, 18, 20, 22, 58) and Спортивная (3, 13) are not on the site at all.** By contrast the site has Леси Украинки 6, 10 and 30Б as 9-storey 121-60-25, which the CSV lacks.
- **House-number disagreements between OSM/CSV and the site** in the newer districts: Героев Сталинграда 13/15/17 (site) vs Budivelnykiv 13/15/17 and Heroiv Stalinhradu 13-А (CSV); Героев Сталинграда 9 / Строителей 18 (site) vs Heroiv Stalinhradu 16 (CSV); dormitory numbers on Дружбы Народов and Энтузиастов. I did not resolve these — the site pages read had no coordinates.
- **Героев Сталинграда 1** has two site objects with different series (121-60-25 and 84) against one CSV footprint.
- **Coarse series labels.** Several objects carry only the parent series (84, 94, 96, 121, 125) with no specific project. "121-60-25" is applied to all 42 objects regardless of whether the footprint is a single tower or a multi-section group.
- **Internal site inconsistency:** Курчатова 7А is 9 floors but its project 111-94-3 is described as a 5-storey 8-section house.
- **Years** are mostly "≤ 1986" placeholders. Start/end may be swapped on rows flagged *.
- **Not read:** individual object pages (only 2 of 147 opened, so any free-text notes or comments on the others were not seen); the map view; parent series pages for 1-447С, 1У-438А, 80, 85; the sister site domofoto.ru (not needed — photobuildings.com was fully readable); the ?lang=en variants.
- **Reading method caveat:** pages came through a summarising fetch tool. Per-series counts cross-check exactly against the site's statistics page, which makes transcription errors in the series column unlikely, but individual year values were not double-checked.
