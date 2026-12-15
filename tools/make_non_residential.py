"""Build non_residential_base.csv and seed non_residential.csv with stable N001..Nxxx IDs.

IDs are persisted in osm/non_residential_registry.csv so they never change once assigned.
Existing rows in non_residential.csv are preserved when re-running; only newly discovered
non-residential footprints are appended.
"""
import csv, json, math, os, re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def path(*p): return os.path.join(HERE, *p)

LAT0, LON0 = 51.4065, 30.0500
KX, KY = 111320 * math.cos(math.radians(LAT0)), 110540
def xy(lon, lat): return [round((lon - LON0) * KX, 1), round(-(lat - LAT0) * KY, 1)]

STREET_EN = {
    "вулиця Лесі Українки": "Lesi Ukrainky St",
    "проспект Леніна": "Lenina Ave",
    "вулиця Курчатова": "Kurchatova St",
    "Спортивна вулиця": "Sportyvna St",
    "вулиця Дружби Народів": "Druzhby Narodiv St",
    "проспект Будівельників": "Budivelnykiv Ave",
    "вулиця Героїв Сталінграду": "Heroiv Stalinhradu St",
    "Набережна вулиця": "Naberezhna St",
    "вулиця Сержанта Лазарева": "Lazareva St",
    "Заводська вулиця": "Zavodska St",
    "вулиця Ентузіастів": "Entuziastiv St",
    "Гідропроектовська вулиця": "Hidroproektivska St",
    "Семіходська вулиця": "Semikhodska St",
    "вулиця Огнєва": "Ohnieva St",
}

CATEGORIES = [
    ("education", "Education (schools & kindergartens)", "#4d89b8", "Schools, kindergartens, vocational college (GPTU-8), music school and training centres."),
    ("culture", "Culture, sport & leisure", "#b8763e", "Palace of Culture Energetik, Prometey cinema, Azure pool, Avanhard stadium, amusement park, cafes."),
    ("healthcare", "Healthcare (MSCh-126 & clinics)", "#c45b6f", "Hospital MSCh-126 complex, maternity ward, polyclinics, sanitary station, sanatorium."),
    ("retail", "Retail, hotel & services", "#8c74b8", "Department stores, grocery shops, canteens, Polissya Hotel, Yuvileinyi services house, post/comms."),
    ("civic", "Civic, admin & emergency", "#5c9e8f", "City Executive Committee, militia (RUVS), fire station, KGB office, bus station, checkpoint."),
    ("industrial", "Industrial, Jupiter & utilities", "#7b8494", "Jupiter Factory buildings, water/sewage pumping, greenhouses, warehouses, transformer substations."),
    ("minor", "Minor / unidentified non-residential", "#c7c5bd", "Unlabelled sheds, garages, small shelters and other non-residential footprints."),
]

# Known Ukrainian/Russian OSM names -> clean English names & category override
NAME_MAP = {
    'Палац Культури "Енергетик"': ("Palace of Culture Energetik", "culture"),
    'Полісся': ("Polissya Hotel", "retail"),
    'Прометей': ("Prometey Cinema", "culture"),
    'Басейн «Лазуровий»': ("Azure Swimming Pool", "culture"),
    'Спорткомплекс «Авангард»': ("Avanhard Sports Complex", "culture"),
    'Колесо огляду': ("Pripyat Ferris Wheel", "culture"),
    'Карусель': ("Amusement Park Carousel", "culture"),
    'Вхід на стадіон': ("Avanhard Stadium Entrance", "culture"),
    'Кафе "Прип\'ять"': ("Cafe Pripyat (River Port)", "culture"),
    'Музична школа': ("Pripyat Music School", "education"),
    'ГПТУ № 8': ("Vocational School GPTU-8", "education"),
    'Навчальний центр': ("Training Centre", "education"),
    'Шкільна майстерня': ("School Workshop", "education"),
    'Комплекс садів-ясел «Малюк»': ("Kindergarten Complex Malyuk", "education"),
    'Недобудований Палац піонерів': ("Unfinished Palace of Pioneers", "culture"),
    'Торговий центр': ("Pripyat Shopping Centre", "retail"),
    'Універмаг': ("Department Store (Univermah)", "retail"),
    'Магазин "Радуга"': ("Raduga Shop", "retail"),
    'Дитячий світ': ("Dytiachyi Svit (Children's World)", "retail"),
    'Магазин «Культтовари»': ("Kulttovary Shop", "retail"),
    'Новий гастроном': ("New Gastronom Shop", "retail"),
    'Магазин «Гастроном» (Прип\'ять)': ("Gastronom Shop", "retail"),
    'Гастрономічний магазин': ("Gastronom Grocery Shop", "retail"),
    'Продовольчий магазин': ("Grocery Shop", "retail"),
    'Молочний магазин «Струмок»': ("Strumok Dairy Shop", "retail"),
    'Магазин "Овочі"': ("Vegetable Shop", "retail"),
    'Магазин «М\'ясо Риба Овочі»': ("Meat, Fish & Vegetables Shop", "retail"),
    'Меблевий магазин': ("Furniture Shop", "retail"),
    'Винно-горілчаний магазин': ("Wine & Spirits Shop", "retail"),
    'Господарські товари': ("Household Goods Shop", "retail"),
    'Спортивний магазин «Старт»': ("Start Sporting Goods Shop", "retail"),
    'Рекорд': ("Rekord Shop", "retail"),
    'Схід': ("Voskhod (Skhid) Shop", "retail"),
    'Берізка': ("Berizka Shop", "retail"),
    'Колосок': ("Kolosok Bakery Shop", "retail"),
    'Молодість': ("Molodist Shop", "retail"),
    'Олімпія': ("Olimpiya Shop", "retail"),
    '«Світлячок»': ("Svitliachok Shop", "retail"),
    'Колонада': ("Colonnade (Commercial Arcade)", "retail"),
    'Дім Побуту «Ювілейний» (КПО)': ("Yuvileinyi Services House", "retail"),
    'Комбінат побутового обслуговування': ("Personal Services Combine", "retail"),
    'Фабрика-кухня': ("Factory-Kitchen (Fabryka-Kukhnia)", "retail"),
    'Їдальня № 5 «Дружба»': ("Canteen No. 5 Druzhba", "retail"),
    'Їдальня № 4 «Зустріч»': ("Canteen No. 4 Zustrich", "retail"),
    'Їдальня': ("Canteen", "retail"),
    'Кафе-пиріжкова': ("Pie Cafe (Pyrizhkova)", "culture"),
    'Мікроринок біля магазину': ("Micro-market by Shop", "retail"),
    'Лазня 6': ("Bathhouse No. 6", "retail"),
    'Ластівка': ("Lastivka Hotel", "retail"),
    'Міський вузол зв\'язку': ("City Communications & Post Hub", "civic"),
    'Міськвиконком': ("City Executive Committee (Miskvykonkom)", "civic"),
    'Управління ЖКГ Прип\'ятського міськвиконкому': ("City Housing & Utilities Directorate", "civic"),
    'РУВС м. Прип\'ять': ("Pripyat Militia / Police Station (RUVS)", "civic"),
    'Комітет Державної Безпеки': ("KGB Office", "civic"),
    'Покинута пожежна частина № 38': ("Fire Station No. 38", "civic"),
    'Пожежна бригада': ("Fire Brigade Garage", "civic"),
    'Автовокзал "Прип\'ять"': ("Pripyat Bus Station", "civic"),
    'КПП "Прип\'ять"': ("Pripyat Checkpoint (KPP)", "civic"),
    'Будинок допризовників': ("Pre-Conscription Youth House", "civic"),
    'Тир': ("Shooting Range (Tyr)", "culture"),
    'Поліклініка;Дитяче відділення МСЧ-126;МСЧ-126': ("MSCh-126 Hospital & Polyclinic", "healthcare"),
    'Хірургічний корпус': ("MSCh-126 Surgical Block", "healthcare"),
    'Пологовий будинок': ("MSCh-126 Maternity Ward", "healthcare"),
    'Дитяча поліклініка': ("Children's Polyclinic", "healthcare"),
    'Неврологічне відділення МСЧ-126': ("MSCh-126 Neurology Ward", "healthcare"),
    'Інфекційне відділення МСЧ-126': ("MSCh-126 Infectious Diseases Ward", "healthcare"),
    'Молочна кухня МСЧ-126': ("MSCh-126 Dairy Kitchen", "healthcare"),
    'Водні процедури лікарні': ("MSCh-126 Hydrotherapy Block", "healthcare"),
    'Вхід до лікарні': ("MSCh-126 Hospital Entrance", "healthcare"),
    'Морг': ("MSCh-126 Morgue", "healthcare"),
    'Пральня МСЧ-126': ("MSCh-126 Laundry", "healthcare"),
    'Харчоблок МСЧ-126': ("MSCh-126 Food Block", "healthcare"),
    'Гараж МСЧ-126': ("MSCh-126 Garage", "healthcare"),
    'МСЧ': ("MSCh-126 Outbuilding", "healthcare"),
    'Санепідемстанція': ("Sanitary-Epidemiological Station", "healthcare"),
    'Профілакторій «Сонячний»': ("Soniachnyi Sanatorium", "healthcare"),
    'Дослідний завод спеціального машинобудування': ("Jupiter Factory: Special Machinery Plant", "industrial"),
    'Майстерня гальванізації': ("Jupiter Factory: Electroplating Workshop", "industrial"),
    'Спеціальна електроніка': ("Jupiter Factory: Special Electronics", "industrial"),
    'Розробка автоматизованих систем': ("Jupiter Factory: Automated Systems Lab", "industrial"),
    'Адміністрація та спеціальні інженерні роботи': ("Jupiter Factory: Administration & Engineering", "industrial"),
    'Адміністративний штаб': ("Jupiter Factory: Admin HQ (8-storey)", "industrial"),
    'Лабораторія зовнішньої дозиметрії': ("External Dosimetry Laboratory", "industrial"),
    'Відділ лабораторних досліджень': ("Laboratory Research Department", "industrial"),
    'Пральня ДСП «ЦППРВ»': ("Special Laundry (TsPPRV)", "industrial"),
    'Ремонтні майстерні': ("Repair Workshops", "industrial"),
    'Експериментальна теплиця': ("Experimental Greenhouse Complex", "industrial"),
    'Будівля експериментального тепличного господарства': ("Experimental Greenhouse Building", "industrial"),
    'Теплиця': ("Greenhouse", "industrial"),
    'Очистка води': ("Water Treatment Plant", "industrial"),
    'Хлорування': ("Water Chlorination Building", "industrial"),
    'Насосна станція': ("Pumping Station", "industrial"),
    'Водопровідна насосна станція': ("Water Pumping Station", "industrial"),
    'Каналізаційно-Насосна Станція': ("Sewage Pumping Station", "industrial"),
    'Склад': ("Warehouse", "industrial"),
    'Бойлери': ("Boiler Building", "industrial"),
    'Господарський блок': ("Utility Block", "industrial"),
    'Господарський корпус': ("Utility Building", "industrial"),
    'Адміністративно-господарський корпус': ("Admin & Utility Building", "industrial"),
    'Автобусна зупинка РМК': ("RMK Bus Stop (Zavodska)", "civic"),
    'Закинута ТП': ("Abandoned Transformer Substation", "industrial"),
    'ТП-10/0,4 кВ №140': ("Transformer Substation No. 140", "industrial"),
    'Стенд автоматизованої системи радіаційного контролю': ("Radiation Monitoring Stand", "industrial"),
    'Стенд автоматизованих систем радіаційного контролю': ("Radiation Monitoring Stand", "industrial"),
    'Союз': ("Soyuz Kiosk", "retail"),
}

# Known Pripyat school numbers by OSM ID / address
SCHOOL_NAMES = {
    "way/291269234": ("Secondary School No. 1", "education"),       # Druzhby Narodiv 15-A
    "relation/7618286": ("Secondary School No. 2", "education"),    # Kurchatova 29
    "relation/2815667": ("Secondary School No. 4", "education"),    # Sportyvna 5-A
    "relation/2815251": ("Secondary School No. 3", "education"),    # Sportyvna 14
    "relation/3864267": ("Secondary School No. 5", "education"),    # Microdistrict V (addr 5)
    "way/84141566": ("Avanhard Stadium Grandstand", "culture"),     # Hidroproektivska 2
}

def metres(ring):
    lat0 = math.radians(ring[0][1])
    return [(x * 111320 * math.cos(lat0), y * 110540) for x, y in ring]

def box(ring):
    pts = metres(ring)
    best = None
    for a, b in zip(pts, pts[1:]):
        ang = math.atan2(b[1] - a[1], b[0] - a[0])
        c, s = math.cos(-ang), math.sin(-ang)
        xs = [p[0] * c - p[1] * s for p in pts]
        ys = [p[0] * s + p[1] * c for p in pts]
        w, h = max(xs) - min(xs), max(ys) - min(ys)
        if best is None or w * h < best[0] * best[1]:
            best = (w, h)
    return max(best), min(best)

def infer_info(p):
    osm = p["osm"]
    name_uk = (p.get("name") or "").strip()
    bldg = (p.get("osm_kind") or p.get("building") or "").strip()
    area = int(p.get("footprint_m2") or p.get("area") or 0)
    if osm in SCHOOL_NAMES:
        return SCHOOL_NAMES[osm][0], SCHOOL_NAMES[osm][1], "high"
    if name_uk in NAME_MAP:
        en, cat = NAME_MAP[name_uk]
        # Polissya has main 7-storey hotel (way/357266685) and 1-storey restaurant wing (way/205936235)
        if osm == "way/205936235":
            en = "Polissya Hotel (Restaurant Wing)"
        return en, cat, "high"
    if bldg == "kindergarten":
        return "Kindergarten", "education", "medium"
    if bldg == "school":
        return ("School" if area >= 500 else "School outbuilding"), "education", "medium"
    if bldg == "college":
        return "College / Vocational school", "education", "medium"
    if bldg == "hospital":
        return "MSCh-126 Hospital building", "healthcare", "medium"
    if bldg == "hotel":
        return "Hotel", "retail", "medium"
    if bldg in ("retail", "commercial"):
        return "Commercial / Shop", "retail", "medium"
    if bldg == "grandstand":
        return "Stadium Grandstand", "culture", "medium"
    if bldg in ("industrial", "warehouse", "greenhouse"):
        return bldg.capitalize(), "industrial", "medium"
    if bldg == "construction":
        return "Unfinished building", "industrial", "low"
    if bldg in ("service",):
        return "Utility / Substation", "industrial", "low"
    if name_uk:
        return name_uk, "civic", "low"
    return "", "minor", ""

def main():
    base_rows = list(csv.DictReader(open(path("buildings_base.csv"), encoding="utf-8")))
    by_osm_area = {(r["osm"], str(r["footprint_m2"])) for r in base_rows}
    by_osm_only = {r["osm"] for r in base_rows}

    xs = [xy(float(r["lon"]), float(r["lat"])) for r in base_rows]
    x0, x1 = min(p[0] for p in xs) - 200, max(p[0] for p in xs) + 200
    y0, y1 = min(p[1] for p in xs) - 200, max(p[1] for p in xs) + 200
    def inside(p): return x0 <= p[0] <= x1 and y0 <= p[1] <= y1

    feats = json.load(open(path("osm", "buildings.geojson"), encoding="utf-8"))["features"]
    raw_items = []
    # Count osm duplicates to form unique registry keys when multipolygons split
    osm_counts = {}
    for f in feats:
        ring = [xy(*c) for c in f["geometry"]["coordinates"][0]]
        if not any(inside(p) for p in ring):
            continue
        p = f["properties"]
        if p["osm"] in by_osm_only:
            continue
        osm_counts[p["osm"]] = osm_counts.get(p["osm"], 0) + 1
        raw_items.append((f, p))

    items = []
    for f, p in raw_items:
        ring_ll = f["geometry"]["coordinates"][0]
        long_, short = box(ring_ll)
        street_uk = p.get("addr:street", "")
        street_en = STREET_EN.get(street_uk, street_uk)
        key = p["osm"] if osm_counts[p["osm"]] == 1 else f'{p["osm"]}#{p["area"]}'
        items.append({
            "key": key,
            "osm": p["osm"],
            "osm_kind": p.get("building", ""),
            "name": p.get("name", ""),
            "street": street_en,
            "street_uk": street_uk,
            "number": p.get("addr:housenumber", ""),
            "storeys": p.get("building:levels", ""),
            "footprint_m2": p["area"],
            "long_m": round(long_),
            "short_m": round(short),
            "lat": p["lat"],
            "lon": p["lon"],
        })

    # Deterministic order: named/major first by area desc, then unnamed by area desc
    items.sort(key=lambda r: (not bool(r["name"]) and r["osm_kind"] not in ("school", "kindergarten", "hospital", "grandstand", "hotel", "retail"), -int(r["footprint_m2"]), r["key"]))

    reg_path = path("osm", "non_residential_registry.csv")
    registry = {}
    if os.path.exists(reg_path):
        registry = {r["key"]: r["id"] for r in csv.DictReader(open(reg_path, encoding="utf-8"))}
    next_free = max((int(v[1:]) for v in registry.values()), default=0) + 1
    for r in items:
        if r["key"] not in registry:
            registry[r["key"]] = f"N{next_free:03d}"
            next_free += 1
        r["id"] = registry[r["key"]]

    with open(reg_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["key", "id"])
        w.writerows(sorted(registry.items(), key=lambda kv: kv[1]))

    items.sort(key=lambda r: r["id"])
    base_cols = ["id", "key", "street", "number", "osm_kind", "storeys", "footprint_m2",
                 "long_m", "short_m", "name", "street_uk", "lat", "lon", "osm"]
    with open(path("non_residential_base.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, base_cols)
        w.writeheader()
        w.writerows(items)

    cat_path = path("non_residential_categories.csv")
    if not os.path.exists(cat_path):
        with open(cat_path, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["category", "label", "colour", "summary"])
            w.writerows(CATEGORIES)

    nr_path = path("non_residential.csv")
    existing = {}
    if os.path.exists(nr_path):
        existing = {r["id"]: r for r in csv.DictReader(open(nr_path, encoding="utf-8"))}

    nr_cols = ["id", "name_en", "name_local", "category", "address", "confidence", "year", "photos", "sources", "notes"]
    nr_rows = []
    for r in items:
        if r["id"] in existing:
            nr_rows.append(existing[r["id"]])
        else:
            en, cat, conf = infer_info(r)
            addr = f'{r["street"]} {r["number"]}'.strip()
            nr_rows.append({
                "id": r["id"],
                "name_en": en,
                "name_local": r["name"],
                "category": cat,
                "address": addr,
                "confidence": conf,
                "year": "",
                "photos": "",
                "sources": f'https://www.openstreetmap.org/{r["osm"]}' if en else "",
                "notes": "",
            })

    with open(nr_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, nr_cols)
        w.writeheader()
        w.writerows(nr_rows)

    from collections import Counter
    cats = Counter(r["category"] for r in nr_rows)
    print(f"Wrote {len(items)} non-residential buildings (N001..N{len(items):03d}).")
    for k, v in cats.most_common():
        print(f"  {k:12s}: {v}")

if __name__ == "__main__":
    main()
