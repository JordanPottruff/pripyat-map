# Pripyat residential buildings: what non-photobuildings sources state

Compiled 2026-12-12. Nothing here is guessed: every series/year is a statement by the named source.
photobuildings.com was deliberately not used (covered separately).

## 0. Sources and how they were read

| Key | Source | How read |
|---|---|---|
| WM | Wikimapia object pages for Pripyat (Russian descriptions). URL pattern `https://wikimapia.org/<id>/ru/<slug>`; the bare-ID URL returns an empty page to fetchers, so open via the street index pages listed below and click through. | Page itself, in a real browser (WebFetch gets an empty body). 261 objects on 12 street index pages were read; residential ones matched to `buildings_base.csv` by coordinates (nearest Wikimapia object centre to CSV lat/lon; distance given where it matters). |
| ST | Stalker-Tour forum thread "Серии жилых домов в г.Припяти" (user evilfactor, Jul 2016; user Vaporeon's list of typical-project documents) https://stalker-tour.com.ua/viewtopic.php?t=2887 | Page itself, but through WebFetch's summariser (addresses and codes were returned as lists; wording is not verbatim). |
| ST5 | Stalker-Tour thread "V Микрорайон" (user Nelson, 2013) https://stalker-tour.com.ua/viewtopic.php?t=1874 | Page via WebFetch summariser. |
| UKW-121-84-4 | https://uk.wikipedia.org/wiki/121-84-4 | Page via WebFetch. |
| UKW-84 | https://uk.wikipedia.org/wiki/84_(серія_будинків) | Page via WebFetch. |
| UKW-96 | https://uk.wikipedia.org/wiki/111-96 | Page via WebFetch. |
| UKW-II60 | https://uk.wikipedia.org/wiki/II-60 | Page via WebFetch. |
| UKW-121 | https://uk.wikipedia.org/wiki/121_(серія_будинків) | Page via WebFetch. |
| UKW-11487 | https://uk.wikipedia.org/wiki/114-87_(серія_будинків) | Page via WebFetch. |
| UKW-164 | https://uk.wikipedia.org/wiki/164-80-4 | Page via WebFetch. |
| UKW-BPS | https://uk.wikipedia.org/wiki/БПС-6 | Page via WebFetch. |
| UKW-P | https://uk.wikipedia.org/wiki/Прип'ять_(місто) | Page via WebFetch. |
| RUW-96 | https://ru.wikipedia.org/wiki/111-96 | Page via WebFetch. |
| RUW-II60 | https://ru.wikipedia.org/wiki/II-60 | Page via WebFetch. |
| RUW-121 | https://ru.wikipedia.org/wiki/111-121 | Page via WebFetch. |
| RUW-P | https://ru.wikipedia.org/wiki/Припять_(город) | Page via WebFetch (first 100k chars). |
| ACAD | Old copy of the ru-wiki / Cyclopedia article "121-60-25 (серия домов)" https://dic.academic.ru/dic.nsf/ruwiki/1692008 | Page via WebFetch. (cyclowiki.org itself refused the connection; search snippets of it say the same "около 78".) |
| SSP | SkyscraperPage, 56 Lesia Ukrainka St. https://skyscraperpage.com/b24648 | Page via WebFetch. City list page gave 403 (snippet only). |
| LJ | maxim-nm, "Квартиры брошенной Припяти" https://maxim-nm.livejournal.com/697184.html | Page via WebFetch. |
| FC | https://www.forgottenchernobyl.net/winter-in-pripyat-from-a-rooftop | Page via WebFetch. |

Wikimapia street index pages (each lists every tagged object on the street):
- ул. Леси Украинки https://wikimapia.org/street/2895/ru/ул-Леси-Украинки
- ул. Лазарева https://wikimapia.org/street/311819/ru/ул-Лазарева-Киевская
- ул. Героев Сталинграда https://wikimapia.org/street/311821/ru/ул-Героев-Сталинграда-Защитников-Украины
- ул. Курчатова https://wikimapia.org/street/311824/ru/ул-Курчатова-Яновская
- просп. Ленина (Wikimapia: "Центральный просп.") https://wikimapia.org/street/311828/ru/Центральный-просп
- Гидропроектовская ул. https://wikimapia.org/street/311834/ru/Гидропроектовская-ул
- Набережная ул. https://wikimapia.org/street/311837/ru/Набережная-ул
- ул. Дружбы Народов https://wikimapia.org/street/311847/ru/ул-Дружбы-Народов-Соборности-Украины
- ул. Огнева https://wikimapia.org/street/311856/ru/ул-Огнева
- ул. Энтузиастов https://wikimapia.org/street/311859/ru/ул-Энтузиастов
- просп. Строителей https://wikimapia.org/street/311865/ru/просп-Строителей
- Спортивная ул. https://wikimapia.org/street/311872/ru/Спортивная-ул

Wikimapia is user-written; descriptions follow one template ("N-этажный M-подъездный панельный жилой дом серии X. Построен ...") and look like one editor's work, so its entries are not independent of each other. ST (2016) and WM overlap in content but disagree in places (see section 3), so they are at least partly independent.

## 1. Per-building table

"CSV addr" is the address in `buildings_base.csv` (OSM). "Source addr" is the address the source itself uses; where the two differ it is flagged, because the OSM numbering is wrong or different in many places. WM number in brackets is the Wikimapia object ID. "подъезд" = entrance/section.

### Budivelnykiv (Строителей) Ave and the unnamed-street rows that are really on it

| ID | CSV addr | Source addr | What the source states | Source |
|---|---|---|---|---|
| B001 | Budivelnykiv 1 | Строителей 1 | Construction started winter 1984. No series. | WM [10043311] |
| B002 | Budivelnykiv 7 | Строителей 7 | No year/series on WM (note about the "№" on the plate). ST: series 84 (111-84). | WM [13500876]; ST |
| B003 | Budivelnykiv 12 | Строителей 14а (24 m) and Строителей 14 (56 m) | WM 14а: built 1984-1986. WM 14: built by early 1984. Neither gives a series. ST: Строителей 14 = series 84. The 154 m OSM footprint may cover both WM objects. | WM [13500759], [41225237]; ST |
| B004 | Budivelnykiv 13 | **Строителей 21** | 5-storey, 6-entrance, series 111-125, faced with small bluish tile; "4 such houses in the city"; construction began late 1983. | WM [13500852] |
| B005 | Budivelnykiv 15 | **Героев Сталинграда 15** | 9-storey panel house, series 111-96-3; construction began late 1983. ST: 111-96-3. RUW-96/UKW-96: one of two 9-storey 111-96 houses in microdistrict 5, early 1980s. | WM [13500841]; ST; RUW-96; UKW-96 |
| B006 | Budivelnykiv 17 | **Героев Сталинграда 17** | Series 111-96-3; construction began late 1983. ST: 111-96-3. | WM [13500831]; ST |
| B007 | Budivelnykiv 19 | Строителей 19 | Category "строение 1986 года"; no description, no series. | WM [13500868] |
| B008 | Budivelnykiv 22 | Строителей 22 | "Construction started after 1984" (category says 1984). ST: series 84. | WM [13570434]; ST |
| B009 | Budivelnykiv 24 | Строителей 24 | Built by 1984. No series. ST5: Строителей 30 and 24 are near-identical to each other. | WM [13570407]; ST5 |
| B010 | Budivelnykiv 26 | Строителей 26 | Construction started 1983. No series. | WM [13570399] |
| B011 | Budivelnykiv 28 | Строителей 28 | Construction started after 1984. ST: series 84. UKW-96 photo caption: "просп. Будівельників, 28 84-ї серії". | WM [13570461]; ST; UKW-96 |
| B012 | Budivelnykiv 34 | Строителей 34 | Construction started after 1984; "Типовая серия 111-84". | WM [13570363] |
| B151 | (no street) 4 | Строителей 4 | Construction started winter 1984. ST: series 84. | WM [12926448]; ST |
| B152 | (no street) 6 | Строителей 6 | Construction started winter 1984. ST: series 84. | WM [12926462]; ST |
| B153 | (no street) 14 | **Строителей 16** | Built 1983-1984. ST: Строителей 16 = series 84. | WM [13500770]; ST |
| B154 | (no street) 30 | Строителей 30 | 9-storey 2-entrance; "built to typical project 111-84"; construction started 1983-84. ST: series 84. | WM [13570421]; ST |
| B155 | (no street) 32 | **Строителей 32** | 9-storey, 108 flats; "built to typical project 96к-036/1"; started 1983, built by 1984-85; houses ЖЭК-5. UKW-96 photo caption: "Прип'ять, просп. Будівельників, 32, 1983-1985 р. - 96к-036/1". RUW-96/UKW-96 text: one of the two 9-storey 111-96 houses in microdistrict 5. ST5: "interesting, attractive house". | WM [13570445]; UKW-96; RUW-96; ST5 |
| B156 | (no street) 36 | Строителей 36 | Construction started after 1984. ST: series 84. | WM [13570382]; ST |
| B157 | (no street) 38 | Строителей 38 | Construction started after 1984. No series. | WM [13570356] |
| B158 | (no street) 40 | Строителей 40 | Built by 1985-86. No series. | WM [13570349] |

### Druzhby Narodiv St / Entuziastiv St

| ID | CSV addr | Source addr | What the source states | Source |
|---|---|---|---|---|
| B013 | Druzhby Narodiv 1 | Дружбы Народов 1 | 9-storey 1-entrance panel, series 121-60-25; "Слава Труду" on roof; built Q2 1978. | WM [11396325] |
| B014 | Druzhby Narodiv 2 (Гуртожиток 4) | **Дружбы Народов 4**, Общежитие № 4 | 5-storey 3-entrance brick, series I-447С-17; dormitory for 656; built 1972-73. | WM [554] |
| B015 | Druzhby Narodiv 3 (Гуртожиток 3) | Дружбы Народов 3, Общежитие № 3 | 5-storey 3-entrance brick, series I-447С-17; 656 places; 1972-73. | WM [555] |
| B016 | Druzhby Narodiv 4 (Гуртожиток 2) | **Дружбы Народов 8**, Общежитие № 2 | 5-storey 3-entrance brick, series I-447С-17; 656 places; built by 1971. | WM [548] |
| B017 | Druzhby Narodiv 5 | Дружбы Народов 5 | Built by 1971. No series. | WM [13571289] |
| B018 | Druzhby Narodiv 7 | Дружбы Народов 7 | Built by 1971. No series. | WM [13571306] |
| B019 | Druzhby Narodiv 9 | Дружбы Народов 9 | Built by 1971. No series. | WM [13571318] |
| B020 | Druzhby Narodiv 10 (Гуртожиток 1) | Дружбы Народов 10, Общежитие № 1 | 5-storey 3-entrance brick, series I-447С-17; 656 places; foundation laid December 1970, "the building Pripyat started with"; built by 1971. | WM [549] |
| B021 | Druzhby Narodiv 11 | Дружбы Народов 11 | Built by 1971. No series. | WM [13571326] |
| B022 | Druzhby Narodiv 12 (Гуртожиток 5) | Дружбы Народов 12, Общежитие № 5 | Built 1972-73; post office and youth library inside. No series. | WM [543] |
| B023 | Druzhby Narodiv 13 | Дружбы Народов 13 | Built 1972-73. No series. | WM [13571337] |
| B024 | Druzhby Narodiv 15 | Дружбы Народов 15 | 9-storey 1-entrance panel, series 121-60-25; 1977-79. UKW-121-84-4 photo caption: "вул. Дружби Народів, 15, 1977-1979". | WM [13571803]; UKW-121-84-4 |
| B025 | Entuziastiv 1 (Гуртожиток 6) | Энтузиастов 1, Общежитие № 6 | Built 1974-76; very poor condition. No series. | WM [551] |
| B026 | Entuziastiv 3 (Гуртожиток 7) | Энтузиастов 3, Общежитие № 7 | Built 1974-76; belonged to ChNPP construction directorate; housed the militia before its own building. No series. | WM [552] |
| B027 | Entuziastiv 6 (Гуртожиток 17) | **Энтузиастов 5**, Общежитие № 17 | Built 1974-76; passport office inside. No series. | WM [11396347] |
| B028 | Entuziastiv 15 (Гуртожиток 18) | Энтузиастов 15, Общежитие № 18 | Built by 1982. No series. | WM [10054542] |

### Heroiv Stalinhradu St / Hidroproektivska St and nearby unnamed rows

| ID | CSV addr | Source addr | What the source states | Source |
|---|---|---|---|---|
| B029 | Heroiv Stalinhradu 1 | Героев Сталинграда 1 | WM: 9-storey 3-entrance panel, series 121-60-25; built by 1982. ST: series 84 "most likely one of the entrances, the rest are 121-60-25". | WM [13570551]; ST |
| B030 | Heroiv Stalinhradu 2 | Героев Сталинграда 2 | 9-storey 2-entrance panel, series 121-60-25; by 1982. | WM [13570516] |
| B031 | Heroiv Stalinhradu 4 | Героев Сталинграда 4 | WM: built by 1982, no series. ST: series 111-121. | WM [13570495]; ST |
| B032 | Heroiv Stalinhradu 6 | Героев Сталинграда 6 (8 m); WM "ГС 8" [13570480] is only 17 m away | WM ГС 6: 9-storey 1-entrance panel, series 121-60-25; by 1982. WM ГС 8: built by 1982, no series. ST: ГС 8 = 111-121. WM has four objects (2, 4, 6, 8) where the CSV has three footprints (B030-B032). | WM [13570491], [13570480]; ST |
| B033 | Heroiv Stalinhradu 7 | Героев Сталинграда 7 | Started 1982, built by 1984. ST: series 84. | WM [13500779]; ST |
| B034 | Heroiv Stalinhradu 8 | **Героев Сталинграда 8/10** | Started 1982, built by 1984; payphone in entrance 1. No series. (ST's "ГС 8 = 111-121" may refer to this or to WM's other "ГС 8"; unresolved.) | WM [1889472] |
| B035 | Heroiv Stalinhradu 10 | Героев Сталинграда 10 | 2-entrance 9-storey, series 121-Т; started 1982, built by 1984. ST: 111-121. | WM [12926648]; ST |
| B036 | Heroiv Stalinhradu 12 | Героев Сталинграда 12 | 16-storey 1-entrance panel, series II-60; started 1983, built by 1985. ST5: "Heroes of Stalingrad 12/20: a 16-storey building". | WM [9943036]; ST5 |
| B037 | Heroiv Stalinhradu 13-А | Героев Сталинграда 13 | Series 111-96-3; construction began late 1983. ST: 111-96-3. | WM [10043229]; ST |
| B038 | Heroiv Stalinhradu 16 | **Героев Сталинграда 9/18** | 16-storey 1-entrance panel, series II-60; started 1982, built by 1984. | WM [7834404] |
| B039 | Hidroproektivska 1 | Гидропроектовская 1 | Built by 1984. ST: series 84. | WM [5793513]; ST |
| B040 | Hidroproektivska 3 | Гидропроектовская 3 | Built by 1984. ST: series 84. UKW-84 photo caption: "Прип'ять, вул. Гідропроектівська, 3, 1984 р." (as an example of series 84). | WM [10043200]; ST; UKW-84 |
| B131 | Semikhodska 7 | **Гидропроектовская 7** (18 m) | Construction started after 1984. No series. ST5: "Gidroproektovskaya 7 stands alone at the edge". | WM [10043162]; ST5 |
| B160 | (none) | Героев Сталинграда 3 (20 m) | "There is a suggestion that this house's number is 13, not 3"; built by 1984. ST: ГС 3 = series 84. | WM [13500816]; ST |
| B161 | (none) | no object within 30 m (ГС 3 is 38 m away) | Nothing matched. ST lists a "ГС 10а" as series 84 that has no Wikimapia object; whether that is this footprint is not stated anywhere. | - |

### Kurchatova St / Lazareva St

| ID | CSV addr | Source addr | What the source states | Source |
|---|---|---|---|---|
| B041 | Kurchatova 1 | Курчатова 1 | WM page exists but shows "Информация недоступна (ошибка RK n.22)". UKW-121-84-4 photo caption: "вул. Курчатова, 1 (1978) і 3 (1977-1979)" as examples of project 121-84-4 (= 121-60-25). | WM [12922822] (error); UKW-121-84-4 |
| B042 | Kurchatova 3 | Курчатова 3 | 9-storey 1-entrance panel, series 121-60-25; 1977-79. UKW caption as above. | WM [13571796]; UKW-121-84-4 |
| B043 | Kurchatova 5 | Курчатова 5 | 9-storey 1-entrance panel, series 121-60-25; 1977-78. | WM [13571770] |
| B044 | Kurchatova 7-А | Курчатова 7а | 9-storey 3-entrance panel, series 111-94б; built by 1982. | WM [13571136] |
| B045 | Kurchatova 9 | Курчатова 9 | Nicknamed "Колхозный дом"; 1974-76. No series. | WM [13571116] |
| B046 | Kurchatova 11 | Курчатова 11 | "Continuation of the Колхозный дом"; 1974-76. No series. | WM [13571130] |
| B047 | Kurchatova 18 | Курчатова 16 and Курчатова 18 (each 28 m from the CSV centre) | Both: built 1977-79, no series. The 112 m OSM footprint appears to cover both WM objects. | WM [13570749], [13214942] |
| B048 | Kurchatova 20 | Курчатова 20 | "Тольяттинский" 9-storey 2-entrance; 72 flats; built Q2 1978. ST: 111-121. | WM [12922099]; ST |
| B049-B051 | Kurchatova 22 (3 parts) | Курчатова 22 | 5-storey; top flats of the end entrances were two-level (a 6th floor); 1977-79. No series. | WM [12922049] |
| B052 | Kurchatova 27 | Курчатова 27 | 1974-76. No series. | WM [13570774] |
| B053 | Kurchatova 31 | Курчатова 31 | 1974-76. No series. | WM [13570764] |
| B054 | Kurchatova 33 | Курчатова 33 | 1974-76; contains a "two-level flat" sub-object. No series. | WM [3780110] |
| B055 | Kurchatova 35 | Курчатова 35 | 9-storey 1-entrance panel, series 121-60-25; Q2 1978. | WM [13571718] |
| B056 | Lazareva 1/14 | Лазарева 1/14 | 16-storey 1-entrance panel, series II-60; USSR coat of arms on roof; built 1980; library inside. UKW-II60 photo caption: "вул. Лазарєва, 1/14, 1980 р." FC: hammer-and-sickle tower with ground-floor library. | WM [202305]; UKW-II60; FC |
| B057 | Lazareva 3 | Лазарева 3 | 5-entrance L-shaped "тольяттинский дом", slogan "ХАЙ БУДЕ АТОМ РОБIТНИКОМ А НЕ СОЛДАТОМ"; 180 flats; Q3 1978. ST: 111-121. UKW-121: photo caption "Прип'ять, вул. Лазарєва, 3, 1978 р." in the 121 series article (121Т section). | WM [12922272]; ST; UKW-121 |
| B058 | Lazareva 7 | Лазарева 7 | 16-storey 1-entrance panel, series II-60; Ukrainian SSR coat of arms on roof; built Q4 1978. FC: building 7 carries the Soviet Ukraine arms, housed party officials. | WM [9942999]; FC |
| B059 | Lazareva 8 (Гуртожиток ГПТУ) | Лазарева 8, dormitory of ГПТУ № 8 | Built 1974-76. No series. | WM [1826376] |
| B060 | Lazareva 9 | Лазарева 9 | 5-entrance L-shaped "тольяттинский" house, series 121-Т; 1979-80. ST: 111-121. | WM [13570256]; ST |

### Lenina Ave (Wikimapia: Центральный просп.)

| ID | CSV addr | Source addr | What the source states | Source |
|---|---|---|---|---|
| B061 | Lenina 1 | 1 | 1976-78; parades started opposite it. No series. | WM [13570950] |
| B062 | Lenina 1-А | 1а | 1976-78. No series. | WM [13571063] |
| B063 | Lenina 1Б | 1б | 9-storey 1-entrance "Тольяттинский" house with slogan "ПАРТИЯ ЛЕНИНА - СИЛА НАРОДНАЯ..."; 1977-78. | WM [13570996] |
| B064 | Lenina 2 | 2 | 9-storey 1-entrance panel, series 121-60-25; "Слава КПСС" on roof; 1977-78. UKW-121-84-4 caption: "просп. Леніна, 2, 1977-1978". | WM [11396294]; UKW-121-84-4 |
| B065 | Lenina 3 | **ул. Леси Украинки 3** (14 m) | 1974-76. No series. (WM's "Центральный просп. 3" is kindergarten № 6.) | WM [13571024] |
| B066 | Lenina 4 | 4 | 9-storey 1-entrance panel, series 121-60-25; "one of the first 9-storey houses of this series in Pripyat", first lift in town; "Миру Мир" on roof; built by 1976-77. | WM [11396312] |
| B067 | Lenina 5 | 5 | 1972-73. No series. | WM [13571008] |
| B068 | Lenina 6 | 6 | "One of the first five-storey houses in Pripyat"; by 1971. No series. | WM [13571274] |
| B069 | Lenina 7 | 7 | 1972-73; Dyatlov lived in flat 39. No series. LJ: Dyatlov's was a small 3-room flat in a 5-storey of microdistricts I/II. | WM [13570938]; LJ |
| B070 | Lenina 7-А | 7а | 1977-79. No series. | WM [13570909] |
| B071 | Lenina 8 | 8 | "The first five-storey house in Pripyat (5-storey, 8-section, 90-flat, т.пр. 111-60-12)"; 1972-73. | WM [10847284] |
| B072 | Lenina 9 | 9 | 1979-80; city court and prosecutor's office were here. No series. | WM [12922522] |
| B073 | Lenina 10 | 10 | 1972-73. No series. | WM [13571257] |
| B074 | Lenina 11 | 11 | 1974-76. No series. | WM [13570913] |
| B075 | Lenina 12 | 12 | By 1971. No series. | WM [13571252] |
| B076 | Lenina 13 | 13 | 1974-76. No series. | WM [448762] |
| B077 | Lenina 14 | 14 | By 1971. No series. | WM [13571238] |
| B078 | Lenina 15 | 15 | 1972-73. No series. | WM [13570902] |
| B079 | Lenina 15-А | 15а | 1977-79. No series. | WM [13570890] |
| B080 | Lenina 16 | 16 | By 1971. No series. | WM [13571225] |
| B081 | Lenina 17 | 17 | Built after 1982; volunteer militia HQ at the end; contains "public order point of microdistrict II". No series. | WM [12922466] |
| B082 | Lenina 18 | 18 | 1972-73. No series. | WM [13571083] |
| B083 | Lenina 19 | 19 | 1974-76. No series. | WM [13570865] |
| B084 | Lenina 20 | 20 | 1972-73; pharmacy № 182. No series. | WM [12922660] |
| B085 | Lenina 21 | 21 | 1974-76. No series. | WM [13570884] |
| B086 | Lenina 22 | 22 | 1972-73. No series. | WM [13571194] |
| B087 | Lenina 23 | 23 | 1972-73. No series. | WM [13570878] |
| B088 | Lenina 24 | 24 | 1972-73. No series. | WM [13571171] |
| B089 | Lenina 26 | 26 | 1972-73. No series. | WM [13571162] |
| B090 | Lenina 28 | 28 | 1972-73. No series. | WM [13571089] |
| B091 | Lenina 30 | 30 | 1972-73. No series. | WM [13571147] |
| B092 | Lenina 32/13 | 32/13 | Corner 9-storey house, nicknamed "Белый дом"; roof sign "СЛАВА ЛЕНIНУ СЛАВА ПАРТIЇ"; 1978-79; shop № 1 "Радуга" and young technicians' station inside. No series on WM. UKW-11487: shown in the 114-87 series article gallery as "Прип'ять, просп. Леніна, 32/13 вул. Курчатова, 1979 р." UKW-P calls it "Білий дім, проспект Леніна 13/34", home of city and plant leadership. | WM [10996111]; UKW-11487; UKW-P |

### Lesi Ukrainky St

| ID | CSV addr | Source addr | What the source states | Source |
|---|---|---|---|---|
| B093 | 1 | 1 | 1977-79. No series. | WM [13571053] |
| B094 | 1-А | 1а | 9-storey 1-entrance panel, 121-60-25; 1977-79. | WM [8357262] |
| B095 | 2 | 2 | 1974-76. No series. | WM [13571039] |
| B096 | 2-А | 2а | 9-storey 1-entrance panel, 121-60-25; Q1 1978. | WM [13571597] |
| B097 | 4-А | 4а | Built Q3 1978. No series. | WM [13571045] |
| B098 | 8 | 8 | "Проект 111-60-12"; 1974-75; Valery Khodemchuk lived here from August 1975. | WM [13570920] |
| B099 | 12 | 12 | 1974-76. No series. | WM [13570839] |
| B100 | 12А | 12а | 1974-76. No series. | WM [13570847] |
| B101 | 14 | 14 | 1974-76. No series. | WM [13570853] |
| B102 | 14-А | 14а | 9-storey 1-entrance panel, 121-60-25; by 1981. | WM [13571693] |
| B103 | 16 | 16 | 1974-76. No series. | WM [13570835] |
| B104 | 18 | 18 | 1974-76. No series. | WM [4897477] |
| B105 | 18-А | 18а | 9-storey 1-entrance panel, 121-60-25; by 1981. | WM [13571673] |
| B106 | 20 | 20 | 1974-76. No series. | WM [13570821] |
| B107 | 22 | 22 | 1974-76. No series. | WM [13570824] |
| B108 | 24 | 24 | 9-storey 1-entrance panel, 121-60-25; Q2 1978. | WM [13571712] |
| B109 | 26 (5-storey) | **ул. Курчатова 26** | 5-storey; top flats of end entrances two-level (6th floor); 1977-79. No series. | WM [12922034] |
| B110 | 26 (9-storey) | Леси Украинки 26 | 9-storey 2-entrance panel, 121-60-25; 72 flats; Q3 1978. | WM [13571863] |
| B111 | 28 (large) | 28 | 9-storey 5-entrance panel, 121-60-25; 180 flats; 1978 (resident list for entrance 2, flats 37-72). | WM [13571906] |
| B112 | 28 (tower) | no separate object (WM "28" centre is 41 m away) | Nothing stated for this footprint on its own. | - |
| B113 | 28А | 28а | 9-storey 3-entrance panel, 121-60-25; 108 flats; Q3 1978. | WM [13571994] |
| B114 | 30 | 30 | 9-storey 1-entrance panel, 121-60-25; 1977-79. | WM [13571725] |
| B115 | 34 | 34 | 9-storey 4-entrance panel, 121-60-25; 1980-81. | WM [13571893] |
| B116 | 34-А | 34а | 9-storey 3-entrance panel, 121-60-25; by 1979. | WM [13571974] |
| B117 | 36 | 36 | 9-storey 1-entrance panel, 121-60-25; by 1979. | WM [13571746] |
| B118 | 36-А | 36а | 9-storey 1-entrance panel, 121-60-25; 1980-81. | WM [15598752] |
| B119 | 38/2 | 38/2 | 16-storey, series II-60; by 1982. | WM [9340014] |
| B120 | 42 | 42 | 9-storey 4-entrance panel, 121-60-25; 1980-81. | WM [320476] |
| B121 | 44 | 44 | 9-storey 1-entrance panel, 121-60-25; by 1982. | WM [13570645] |
| B122 | 50/2 | **Леси Украинки 48** | "Типовой проект 111-84"; built by early 1984. ST: ЛУ 48 = series 84. | WM [12926440]; ST |
| B123 | 52 ("Фудзіяма") | 52/1 | 16-storey at the Леси Украинки / Строителей corner, nicknamed "Фудзияма" for differing from Pripyat's usual 16-storeys and for the ravine beside it; "Kyiv series БПС-6"; built by early 1984. | WM [7845963] |
| B124 | 56 | 56 | WM: 16-storey 127-flat house of Kyiv series БПС-6, same architecture as "Фудзияма"; built 1984. SSP: BPS-6, designer KievZNIIEP, finished 1984, 16 floors, 127 units, floor height 2.7 m. FC calls the pair "Fujiyama" and "Fujiyama-Bis". | WM [9942932]; SSP; FC |
| B125 | 58 | 58 | 5-storey 6-entrance, series 111-125, small bluish tile; "4 such houses in the city"; built 1984. | WM [10054367] |
| B159 | (none) | Леси Украинки 10 (9 m) and Леси Украинки 6 (18 m) | Both: 9-storey 1-entrance panel, 121-60-25; ЛУ 10 built Q1 1978, ЛУ 6 built Q2 1978. The CSV footprint (47 x 31 m, 20 corners) sits between the two WM centres. | WM [13571629], [13571638] |

### Naberezhna St

| ID | CSV addr | Source addr | What the source states | Source |
|---|---|---|---|---|
| B126 | Naberezhna 1 (dormitory) | Набережная 1, Общежитие № 21 | 1980-81. No series. | WM [13570324] |
| B127, B128 | Naberezhna 2 / 2-А (Сімейні гуртожитки 15, 16) | Набережная 2а, "Семейные общежития № 15 и № 16" (one WM object between the two footprints) | 1974-76. No series. | WM [12922192] |
| B129 | Naberezhna 3 («Смолоскип») | Набережная 3, Общежитие № 20 «Факел» | 1979-80. No series. | WM [13570303] |
| B130 | Naberezhna 5 | **Набережная 9** | "Типовой проект 85-045/1"; started 1982, built by 1984. (ST list has "9-этажная блок-секция для малосемейных на 143 квартиры т.пр. 85-045/1", no address.) | WM [13570277]; ST |

### Sportyvna St

| ID | CSV addr | Source addr | What the source states | Source |
|---|---|---|---|---|
| B132 | 1/40 | 1/40 | 9-storey 3-entrance panel, 121-60-25; by 1982. | WM [13571985] |
| B133 | 3 | 3 | 6-section 5-storey, series 111-125, bluish tile; "4 such in the city"; by 1982. | WM [12889473] |
| B134 | 4 | 4 | 9-storey 2-entrance panel, 121-60-25; by 1982. | WM [13571820] |
| B135 | 5 | 5 | 9-storey 3-entrance panel, 121-60-25; 1980-81. | WM [13571875] |
| B136 | 6 | 6 | 9-storey 2-entrance panel, 121-60-25; by 1982. | WM [13571842] |
| B137 | 7 | 7 | 9-storey 1-entrance panel, 121-60-25; 1980-81. | WM [13571758] |
| B138 | 8 | 8 | 9-storey 2-entrance panel, 121-60-25; by 1982. | WM [13571845] |
| B139 | 9 | 9 | 9-storey 2-entrance panel, 121-60-25; savings bank on ground floor; 1980-81. | WM [12922946] |
| B140 | 10 | 10 | WM: built 1981-82, no series. ST: Спортивная 10 = series 111-121. | WM [13571932]; ST |
| B141 | 12 | 12 | 9-storey 4-entrance panel, 121-60-25; by 1979/80. | WM [13572012] |
| B142 | 12-А | second WM object also labelled "Спортивная 12" | 9-storey panel, 121-60-25; by 1979. (entrances not stated) | WM [15595841] |
| B143 | 13 | 13 | 6-section 5-storey, series 111-125, bluish tile; by 1982. | WM [13500920] |
| B144 | 17 | 17 | 9-storey 2-entrance panel, 121-60-25; 1980-81. | WM [202295] |
| B145 | 17-А | 17а | 9-storey house of typical series 94-057 "для малосемейных"; Toptunov lived in flat 88; by 1983. (ST list: "9-этажный 90-квартирный жилой дом для малосемейных т.пр. 94-057", no address.) | WM [13570567]; ST |
| B146 | 19/13 | 19/13, "Общежитие № 10 А, Б, В" | 9-storey 3-entrance panel, 121-60-25, used as a dormitory; buffet in block "Б"; 1980-81. | WM [12923013] |

### No source found

| ID | CSV addr | Note |
|---|---|---|
| B147-B150 | Zavodska (4-storey) | No Wikimapia street page reached; nothing found elsewhere. |
| B162 | (none, 4-storey, far west) | Nothing found. |

### Residential objects in the sources that have no row in the CSV

| Source addr | What the source states | Source |
|---|---|---|
| Леси Украинки 46 and 46а, "Общежитие для семей работников завода «Юпитер»" (about 51.4068,30.0421 and 51.4071,30.0428) | Each: 9-storey 1-entrance brick, series 164-80-4; 46 built 1982-84, 46а built 1980-81. UKW-164: photo caption "гуртожитки заводу «Юпітер», 1980-1981 і 1982-1984" in the 164-80-4 article (9-storey brick dormitory for 537, two blocks). | WM [13570664], [13570672]; UKW-164 |
| Набережная 4, Общежитие № 19 (51.40867,30.05448) | 9-storey dormitory, typical project 4750-11 "based on series 111-60"; 1979-80. RUW-P also mentions "девятиэтажное здание общежития № 19". | WM [13570235]; RUW-P |
| Леси Украинки 54 | "Practically finished but not yet occupied"; started 1984. ST: series 84, unfinished. | WM [9943124]; ST |
| Строителей 8 | "Недостроенный дом" (unfinished). | WM [8175684] |
| Строителей 10 | WM: unfinished house "для малосемейных", series 85-045/1. ST: series 84, part of house unfinished. | WM [10045940]; ST |
| Героев Сталинграда 10а; Строителей 15 | ST lists both as series 84; no Wikimapia object under these numbers. | ST |

## 2. General statements (series by area, counts, definitions)

Microdistricts
- UKW-P: five microdistricts were built. I and II mostly five-storey houses set at varied angles; III mostly 9- and 16-storey, around a pine wood; IV and V built around kindergartens and schools "with 16- and 24-storey buildings" (see conflicts).
- RUW-P / UKW-P: housing stock 658,700 m2, 160 houses, 13,414 flats; 18 dormitories for singles (7,621 places); 8 family dormitories and "hotel-type" houses (1,206 rooms). First houses 1972 (RUW-P).
- LJ (maxim-nm): 9-storey large-panel 121-60-25 are the main housing of microdistricts III, IV and partly V; each floor has three 3-room and one 4-room flat. Microdistricts I and II came first, have many 5-storey panel houses and most of the dormitories, and were gas-supplied; V is the newest, built with 121-60-25 plus "more modern projects, like 'Czech' panels", with larger, electric kitchens. Two-level flats exist as a 6th-floor addition on end sections of some 5-storeys, given to large families, few in number.
- ST5 (Nelson): microdistrict V was only settled in the 1980s; mostly long multi-entrance 9-storeys ("wavy" houses along Строителей) alternating with single-entrance towers; "no 5-storey buildings"; three "вертушки" towards the centre.
- RUW-96 / UKW-96: the 111-96 houses are "в 5 микрорайоне".
- WM: Lenina 17 housed the "public order point of microdistrict II".
- Wikimapia has objects "І микрорайон" [20013655], "ІІІ микрорайон" [20013729], "IV микрорайон" [20013800] but they have no descriptive text.

Series counts and definitions
- 121-60-25: ACAD (and cyclowiki snippet): most houses of the series are in Pripyat, "около 78"; single-entrance units ("свечка", "башня", "вертушка") can stand alone or be joined into stepped multi-entrance blocks ("гармошка"); 4 flats per floor; developed by Minatomstroy. ST (evilfactor): designer Minatomstroy, 1970-1985, 9 storeys, single-section, "stand alone or in rows", the most common series in Pripyat. UKW-121-84-4: 121-60-25 is another name for typical project 121-84-4 (ЦНИИЭП жилища, 1973; revised 1977 as 121-84-4/1): 9-storey single-section, 36 flats (1 one-room, 26 three-room, 9 four-room), plan 20.4 x 22.8 m, storey height 2.8 m, "most were built in Pripyat".
- Wikimapia totals for 121-60-25 (my count of its statements, CSV rows only): 37 footprints, described as 19 one-entrance, 7 two-entrance, 6 three-entrance, 3 four-entrance, 1 five-entrance, 1 unspecified. Flat counts it gives: 2 entrances = 72, 3 = 108, 5 = 180 (i.e. 36 per entrance). Adding up entrances gives roughly 70 tower sections, which is close to the "около 78" figure; no source says the 78 counts sections, that is only an observation.
- II-60: ST: 5 houses in Pripyat (МНИИТЭП with ЦНИИЭП жилища, 16 storeys). RUW-II60: "Всего в Припяти 5 таких домов"; the two towers with coats of arms on Лазарева are "a calling card of Pripyat". UKW-II60: five in Pripyat; single section 39 x 13.8 m, 128 flats, 8 per floor. WM names exactly five: Лазарева 1/14, Лазарева 7, Леси Украинки 38/2, Героев Сталинграда 12, Героев Сталинграда 9/18.
- БПС-6: ST: two houses in Pripyat incl. "Фудзияма" (КиевЗНИИЭП). UKW-BPS: 2 in Pripyat. WM/SSP: Леси Украинки 52/1 and 56, 127 flats, 1984.
- 111-96: RUW-96/UKW-96: two 9-storey houses, Строителей 32 and Героев Сталинграда 15. ST: "111-96-3" at Героев Сталинграда 13, 15, 17. WM: same three as 111-96-3 plus Строителей 32 as "96к-036/1".
- 111-121 / 121-Т: RUW-121: Tolyatti variant 121Т is found in Tolyatti, Samara, Zhigulyovsk, Smolensk, Desnogorsk and Pripyat (photo "Дом серии 121Т в Припяти"). ST: 111-121 at Курчатова 20; Героев Сталинграда 4, 8, 10; Спортивная 10; Лазарева 3, 9. WM uses "тольяттинский"/"121-Т" for Лазарева 3, Лазарева 9, Курчатова 20, Ленина 1б, Героев Сталинграда 10.
- Series 84 (111-84): ST: 18 addresses - Героев Сталинграда 1 (part), 3, 7, 10а; Строителей 4, 6, 7, 10 (part unfinished), 14, 15, 16, 22, 28, 30, 36; Леси Украинки 48, 54 (unfinished); Гидропроектовская 1, 3. WM states 111-84 for Леси Украинки 48, Строителей 30, Строителей 34. UKW-84: series by ЦНИИЭП жилища 1971, "based on series 60", built mainly in NPP satellite towns; section codes 84-05/1 (middle), 84-06/1 (left end), 84-07/1 (right end), each 9 storeys / 36 flats.
- 111-125: WM: four 5-storey 6-entrance houses with bluish tile - Строителей 21, Спортивная 3, Спортивная 13, Леси Украинки 58.
- 5-storey slabs of microdistricts I/II: the only series statements are WM's "т.пр. 111-60-12" for Ленина 8 (8-section, 90 flats) and Леси Украинки 8.
- Dormitories: WM: № 1-4 (Дружбы Народов) are 5-storey 3-entrance brick I-447С-17 for 656 each; № 19 is т.пр. 4750-11; Jupiter family dormitories are 164-80-4.

ST (Vaporeon) list of typical-project documents found for Pripyat (no addresses; codes as returned by the fetch, some look like OCR variants):
- 16-storey: 124-flat "11-60-01/16-16Т", "Д-60-01/16-16Т", "П-60-01/16-16Т"; 127-flat БПС-6/77-2.
- 5-storey: 111-60-9 (100-flat with fire passage, individually modified; 124-flat; 124-flat with attached shop; 4-section 50-flat; 50-flat); 111-60-11 (6-section 70-flat, also with attached shop; 8-section 70-flat); 111-60-12 (8-section 90-flat; 90-flat); 480-059 + 480-057 (75-flat); 111-125-8 (89-flat); 111-80-9 (50-flat).
- 9-storey: 121-60-25 in 36-, 72- (incl. "2-секционный"), 108-, 144- and 180-flat forms; "121-80-25" 36-flat; 121-Т in 36-, 72-, 180- and 288-flat forms; 84-05/1, 84-06/1, 84-07/1 (and "81-05/1", "81-06/1", "14-05/1") in 36-, 72-, 108-, 144-, 288-flat combinations, some "с индивидуальной поворотной вставкой"; "11-60-25, 84-07/1" 144-flat; 94-017Б (36- and 108-flat); 94-057 (90-flat, малосемейные); 94«Б» (малосемейные); 96К-033/I + 96К-036/I (108-flat); 96К-036/I (72-flat); 96-06/75-1 (72-flat); 151-96К (116-flat, малосемейные); 85-045/1 (block-section for малосемейные, 143 flats); 114-87-2 individually modified (36-flat with attached shop); IV-438А-38 individually modified (9-storey brick).

## 3. Conflicts between sources

1. What "121-60-25" is. ACAD/cyclowiki/ST: a Minatomstroy series in its own right. UKW-121-84-4 and UKW-121: an alias of typical project 121-84-4, i.e. the single-section tower of series 84 by ЦНИИЭП жилища. ST treats "121-60-25" (towers) and "84" (multi-section slabs) as two different series; the ST document list mixes them in one building ("11-60-25, 84-07/1").
2. Number of 111-96 houses. RUW-96/UKW-96 text: two (Строителей 32, Героев Сталинграда 15). ST: three on Героев Сталинграда (13, 15, 17), does not list Строителей 32. WM: all four. UKW-96 dates Строителей 32 "1983-1985" in a caption but "early 1980s" in text.
3. Героев Сталинграда 1: WM says all three entrances are 121-60-25; ST says partly series 84.
4. Строителей 10: ST series 84 (partly unfinished); WM unfinished малосемейка of series 85-045/1.
5. Героев Сталинграда 4, 8 and Спортивная 10: ST gives 111-121; WM gives no series. Героев Сталинграда 6: WM 121-60-25 one-entrance; not in ST.
6. "First five-storey house": WM says Ленина 8 (1972-73) is "the first" but dates Ленина 6, 12, 14, 16 and Дружбы Народов 5-11 "by 1971" and calls Ленина 6 "one of the first".
7. White House address: UKW-P "проспект Леніна 13/34"; WM, OSM and UKW-11487 "32/13".
8. II-60 flat count: UKW-II60 128 flats; ST document list 124-flat "…60-01/16-16Т".
9. UKW-P says microdistricts IV and V have "16- and 24-storey buildings"; no other source mentions any 24-storey house, and RUW-P says the tallest are 16.
10. ST5 says microdistrict V has no 5-storey buildings; WM places 5-storey 111-125 houses at Строителей 21 and Леси Украинки 58 (whether those lie in V or IV is not stated by either).
11. Address numbering, OSM (CSV) vs Wikimapia - same footprint, different address:
    - B004 "Budivelnykiv 13" = WM Строителей 21
    - B005/B006 "Budivelnykiv 15/17" = WM Героев Сталинграда 15/17
    - B003 "Budivelnykiv 12" = WM Строителей 14а (+14)
    - B153 "14" = WM Строителей 16
    - B037 "Heroiv Stalinhradu 13-А" = WM ГС 13; B160 = WM ГС 3 ("may really be 13")
    - B034 "HS 8" = WM ГС 8/10; B038 "HS 16" = WM ГС 9/18
    - B014 "Druzhby Narodiv 2" = WM ДН 4 (Общежитие 4); B016 "ДН 4" = WM ДН 8 (Общежитие 2)
    - B027 "Entuziastiv 6" = WM Энтузиастов 5
    - B065 "Lenina 3" = WM Леси Украинки 3
    - B109 "Lesi Ukrainky 26" (5-storey) = WM Курчатова 26
    - B122 "Lesi Ukrainky 50/2" = WM Леси Украинки 48
    - B130 "Naberezhna 5" = WM Набережная 9
    - B131 "Semikhodska 7" = WM Гидропроектовская 7
    - B142 "Sportyvna 12-А" = second WM object labelled Спортивная 12
    The dormitory numbers themselves agree between OSM names and WM.

## 4. Gaps and pages that could not be opened

Answer to the open 111-96 question: Строителей 32 is CSV row B155 (the unnamed-street "32", 93 x 55 m, 58 corners) and Героев Сталинграда 15 is row B005 (OSM "Budivelnykiv 15", 52 x 13 m); WM/ST add B006 (ГС 17) and B037 (ГС 13) as the same series.

Still unknown after these sources
- Series of almost all 5-storey slabs on Ленина, Леси Украинки, Курчатова, Дружбы Народов (WM gives only years; 111-60-12 is stated for just two of them; the ST document list shows 111-60-9/-11/-12, 480-059/057, 111-80-9 exist in town but gives no addresses).
- Ленина 9 and 17 (10-storey): years only (1979-80; after 1982).
- Ленина 32/13: only the indirect UKW-11487 gallery placement (114-87); no source text says "series X" outright.
- 9-storey slabs with no series anywhere: Строителей 1, 19 (5-storey), 24, 26, 38, 40; Гидропроектовская 7; Героев Сталинграда 8/10.
- Dormitories № 5, 6, 7, 17, 18, 20, 21, ГПТУ, family dormitories 15/16: years only.
- B112 (tower by Леси Украинки 28), B161, B147-B150 (Zavodska), B162: no source at all.
- Which exact footprints ST's "ГС 8", "ГС 10а" and "Строителей 15" are.
- Entrance counts for the non-121-60-25 slabs (WM states them only for 121-60-25, 111-125, 121-Т and I-447С-17 houses).

Could not open
- cyclowiki.org/wiki/121-60-25 - connection refused (ECONNREFUSED); only search snippets and the dic.academic.ru copy were read. Whether it lists Pripyat addresses is unverified; the copy does not.
- web.archive.org - blocked for the fetch tool, so no archived copies of cyclowiki, pripyat.fandom.com or pripyat.com.
- pripyat.fandom.com - HTTP 402 to the fetch tool; not read.
- pripyat.com (incl. /news/15-04-15/novosti-ot-pripyat3d.html, which ST says holds the typical-project documents) - DNS failure. pripyat-city.ru - DNS failure.
- skyscraperpage.com city list (cityID=641) - 403; only the page for Леси Украинки 56 was read. A search snippet says the list has 11 Pripyat buildings incl. 52/1 and 38/2 at 16 floors.
- ru.everybodywiki.com/121-60-25 (403), zdanija.ru forum topic 772 (403), ru.ruwiki.ru (401), kvmeter.ru 121-60-25 page (socket hang-up), stalker-tour.com/forum (526; the .com.ua mirror worked).
- Wikimapia: Курчатова 1 object returns an internal error; no street index found for Семиходская or Заводская; microdistrict objects have no text.
- chornobyl.in.ua/pripyat.html opened but has no per-building or series information.
- VK albums cited by uk.wikipedia as its source for project codes (vk.com/album-1618109_...) were not opened.
