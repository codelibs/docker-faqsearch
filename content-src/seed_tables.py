#!/usr/bin/env python3
"""One-shot author tool: write the entity tables of the Mirai City demo to content-src/data/*.csv.

The CSV files are the source of truth (BIBLE.md section 11 describes them). This script only
produced the first version of them, deterministically (fixed seed, per-entity random streams).
Once the tables are edited by hand, do NOT re-run it, or the edits are lost. It is kept so that the
tables can be rebuilt from scratch and so that the choices (town names, school districts, ...)
are reviewable as code.

    python3 content-src/seed_tables.py [--force]     # refuses to overwrite existing tables without --force

Standard library only.
"""
import csv
import random
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent
DATA = SRC / "data"
SEED = "mirai-2026"


def rng(*key):
    return random.Random(SEED + ":" + ":".join(str(k) for k in key))


def write(name, header, rows):
    DATA.mkdir(exist_ok=True)
    with (DATA / name).open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows")


def alloc(total, weights):
    """Largest-remainder split of total by the ward weights (7 values)."""
    s = sum(weights)
    raw = [total * w / s for w in weights]
    out = [int(x) for x in raw]
    order = sorted(range(len(raw)), key=lambda i: (raw[i] - out[i], -i), reverse=True)
    for i in order[: total - sum(out)]:
        out[i] += 1
    return out


# ward no -> (ja, reading, en, population in units of 1000 for the splits)
WARDS = [
    (1, "中央区", "ちゅうおうく", "Chuo Ward", 175),
    (2, "汐見区", "しおみく", "Shiomi Ward", 124),
    (3, "緑ヶ丘区", "みどりがおかく", "Midorigaoka Ward", 138),
    (4, "東雲区", "しののめく", "Shinonome Ward", 106),
    (5, "白鷺区", "しらさぎく", "Shirasagi Ward", 98),
    (6, "若草区", "わかくさく", "Wakakusa Ward", 146),
    (7, "星ヶ原区", "ほしがはらく", "Hoshigahara Ward", 33),
]
POP = [w[4] for w in WARDS]
WARD_NAME = {w[0]: w[1] for w in WARDS}

# the wide-area evacuation places of BIBLE 7.11 (one per ward)
WIDE_AREA = {1: "未来中央公園", 2: "汐見埠頭公園", 3: "緑ヶ丘総合公園", 4: "東雲運動公園", 5: "白鷺河川敷公園", 6: "若草中央公園", 7: "星ヶ原スポーツ広場"}

# ---------------------------------------------------------------------------
# towns: fixed names that the BIBLE already uses, then prefix x suffix combinations
# ---------------------------------------------------------------------------
FIXED_TOWNS = {
    1: [("未来町", "みらいちょう", 3), ("みらい通り", "みらいどおり", 4), ("健康町", "けんこうちょう", 2), ("若葉町", "わかばちょう", 3), ("学園町", "がくえんちょう", 1),
        ("防災町", "ぼうさいちょう", 1), ("駅前町", "えきまえちょう", 1), ("水道町", "すいどうちょう", 4), ("福祉町", "ふくしちょう", 1), ("文化町", "ぶんかちょう", 1)],
    2: [("潮見町", "しおみちょう", 4), ("科学町", "かがくちょう", 2)],
    3: [("丘の上町", "おかのうえちょう", 9), ("みどりが丘町", "みどりがおかちょう", 3)],
    4: [("曙町", "あけぼのちょう", 2), ("臨海町", "りんかいちょう", 0), ("緑町", "みどりちょう", 1)],
    5: [("川端町", "かわばたちょう", 5), ("動物園通り", "どうぶつえんどおり", 0)],
    6: [("若草台", "わかくさだい", 3)],
    7: [("高原町", "こうげんちょう", 2)],
}
TOWN_COUNT = {1: 55, 2: 45, 3: 55, 4: 40, 5: 45, 6: 60, 7: 20}
SUFFIX = {"町": "ちょう", "台": "だい", "丘": "おか", "ヶ丘": "がおか", "野": "の", "原": "はら", "浜": "はま", "崎": "ざき", "通": "どおり", "橋": "ばし", "本町": "ほんちょう", "新町": "しんまち", "新田": "しんでん", "峠": "とうげ"}
PREFIX = {
    1: ("桜:さくら 欅:けやき 常盤:ときわ 千歳:ちとせ 松:まつ 梅:うめ 柳:やなぎ 栄:さかえ 宮:みや 城:しろ 錦:にしき 平和:へいわ 幸:さいわい 寿:ことぶき 朝日:あさひ 日吉:ひよし 若松:わかまつ 弥生:やよい 大手:おおて 神明:しんめい 泉:いずみ 楠:くすのき 桂:かつら 橘:たちばな 楓:かえで 花園:はなぞの 新川:しんかわ 鶴:つる 亀:かめ 中:なか", "町 通 本町 新町 橋 台"),
    2: ("汐:しお 浜:はま 港:みなと 岬:みさき 波:なみ 磯:いそ 帆:ほ 貝:かい 鴎:かもめ 白浜:しらはま 沖:おき 渚:なぎさ 灯台:とうだい 船:ふな 錨:いかり 入江:いりえ 浦:うら 瀬:せ 松原:まつばら 夕凪:ゆうなぎ", "町 崎 通 台 橋 本町 新町"),
    3: ("緑:みどり 高:たか 見晴:みはらし 青葉:あおば 向陽:こうよう 朝霧:あさぎり 夕陽:ゆうひ 陽光:ようこう 松風:まつかぜ 萩:はぎ 栗:くり 椿:つばき 梢:こずえ 雲雀:ひばり 藤:ふじ 山吹:やまぶき 竹:たけ 杉:すぎ 栃:とち 樫:かし 檜:ひのき 銀杏:いちょう 若竹:わかたけ", "台 丘 町 ヶ丘 野 原"),
    4: ("臨港:りんこう 産業:さんぎょう 流通:りゅうつう 運河:うんが 明和:めいわ 大和:やまと 昭和:しょうわ 新生:しんせい 暁:あかつき 日の出:ひので 茜:あかね 光:ひかり 紫:むらさき", "町 通 台 本町 新町"),
    5: ("河原:かわら 堤:つつみ 葦:あし 稲:いな 穂:ほ 水:みず 清流:せいりゅう 舟:ふね 堰:せき 蛍:ほたる 鷺:さぎ 白:しろ 菜の花:なのはな 桑:くわ 梨:なし 瑞穂:みずほ 鴨:かも 蓮:はす 菖蒲:しょうぶ 柿:かき", "町 野 原 橋 本町 新田 通"),
    6: ("若葉:わかば 文教:ぶんきょう ひまわり:ひまわり あおぞら:あおぞら すずらん:すずらん たんぽぽ:たんぽぽ つばめ:つばめ ひばり:ひばり 若菜:わかな 陽だまり:ひだまり 水木:みずき 木漏れ日:こもれび 花水木:はなみずき さくら:さくら 朝陽:あさひ 若宮:わかみや", "台 町 ヶ丘 野 通 原"),
    7: ("星:ほし 高原:たかはら 白樺:しらかば 落葉松:からまつ 雪:ゆき 峰:みね 清水:しみず 牧:まき 霧:きり 星見:ほしみ 湖畔:こはん 尾根:おね 森:もり 草原:そうげん 岩:いわ 沢:さわ", "町 原 台 野 峠"),
}
CHOME_WEIGHTS = {"町": [0, 1, 2, 3, 4, 5], "台": [0, 1, 2, 3, 4, 5], "丘": [1, 2, 3, 4], "ヶ丘": [1, 2, 3, 4, 5], "通": [1, 2, 3, 4], "本町": [1, 2, 3], "新町": [1, 2, 3], "野": [1, 2, 3], "原": [1, 2, 3], "浜": [1, 2], "崎": [1, 2], "橋": [0, 1, 2], "新田": [0, 1], "峠": [0, 1]}
HAZARD_P = {  # BIBLE 7.11: flood (みらい川・汐見川), inland, storm surge (汐見・東雲), tsunami (汐見), landslide (星ヶ原・緑ヶ丘の一部)
    1: {"inland": 0.18},
    2: {"tsunami": 0.6, "surge": 0.65, "flood": 0.35, "inland": 0.2},
    3: {"landslide": 0.3, "inland": 0.15},
    4: {"surge": 0.4, "inland": 0.3},
    5: {"flood": 0.7, "inland": 0.3},
    6: {"inland": 0.2},
    7: {"landslide": 0.5},
}
HAZARD_ORDER = ["tsunami", "surge", "flood", "inland", "landslide"]


def make_towns():
    towns = []
    used_names = {n for v in FIXED_TOWNS.values() for n, _, _ in v}
    used_readings = {r_ for v in FIXED_TOWNS.values() for _, r_, _ in v}
    for no, ja, _, _, _ in WARDS:
        ward_rows = []
        for name, reading, chome in FIXED_TOWNS[no]:
            ward_rows.append((name, reading, chome))
            used_names.add(name)
            used_readings.add(reading)
        pre, suf = PREFIX[no]
        prefixes = [tuple(p.split(":")) for p in pre.split()]
        combos = []
        for p, pr in prefixes:
            for s in suf.split():
                if p[-1] == s[0] or (s == "崎" and p in ("岬", "浦", "瀬")):
                    continue
                combos.append((p + s, pr + SUFFIX[s], s))
        r = rng("towns", no)
        r.shuffle(combos)
        for name, reading, s in combos:
            if len(ward_rows) >= TOWN_COUNT[no]:
                break
            if name in used_names or reading in used_readings:
                continue
            used_names.add(name)
            used_readings.add(reading)
            ward_rows.append((name, reading, r.choice(CHOME_WEIGHTS[s])))
        assert len(ward_rows) == TOWN_COUNT[no], (no, len(ward_rows))
        # fixed towns first (stable ids), the others in a seeded order
        for i, (name, reading, chome) in enumerate(ward_rows, 1):
            rr = rng("hazard", no, name)
            haz = [h for h in HAZARD_ORDER if rr.random() < HAZARD_P[no].get(h, 0)]
            if name == "潮見町" and "tsunami" not in haz:
                haz.insert(0, "tsunami")  # the Shiomi ward office, a tsunami evacuation building, is in this town
            towns.append({"id": f"t{no}-{i:03d}", "ward": no, "name": name, "reading": reading, "chome": chome,
                          "hazards": ";".join(haz), "gpoints": rr.randint(8, 60)})
    return towns


# ---------------------------------------------------------------------------
# schools (BIBLE 7.7: 118 elementary, 54 junior high) and the school districts of every town
# ---------------------------------------------------------------------------
FIXED_SCHOOLS = {  # BIBLE 7.11: the representative shelters
    "E": {1: ("みらい中央小学校", "みらい通り", 4), 2: ("汐見小学校", "潮見町", 3), 4: ("東雲小学校", "曙町", 1), 6: ("若草台小学校", "若草台", 2), 7: ("星ヶ原小学校", "高原町", 2)},
    "J": {3: ("緑ヶ丘中学校", "丘の上町", 2), 5: ("白鷺中学校", "川端町", 3)},
}


def make_schools(towns):
    by_ward = {no: [t for t in towns if t["ward"] == no] for no in range(1, 8)}
    elem_n = alloc(118, POP)
    jun_n = alloc(54, POP)
    schools, used = [], {"E": set(), "J": set()}
    for no, name, *_ in WARDS:
        ts = by_ward[no]
        E, J = elem_n[no - 1], jun_n[no - 1]
        order = ts[:]
        rng("zones", no).shuffle(order)
        # elementary zones: round robin over the shuffled towns; a fixed school keeps its own town
        groups = [[] for _ in range(E)]
        fixed = FIXED_SCHOOLS["E"].get(no)
        fixed_town = next(t for t in ts if fixed and t["name"] == fixed[1]) if fixed else None
        if fixed_town:
            groups[0].append(fixed_town)
            order = [t for t in order if t is not fixed_town]
        for i, t in enumerate(order):
            groups[(i + (1 if fixed_town else 0)) % E].append(t)
        for g in groups:
            g.sort(key=lambda t: t["id"])
        elem_ids = [f"E{no:02d}-{i + 1:02d}" for i in range(E)]
        elems = []
        for i, g in enumerate(groups):
            sid = elem_ids[i]
            r = rng("school", sid)
            if i == 0 and fixed:
                name_, town_name, chome = fixed
                loc = next(t for t in ts if t["name"] == town_name)
            else:
                cands = [t for t in g if t["name"] + "小学校" not in used["E"]] or g
                loc = r.choice(cands)
                name_ = loc["name"] + "小学校"
                if name_ in used["E"]:
                    name_ = loc["name"] + "第二小学校"
                chome = r.randint(1, loc["chome"]) if loc["chome"] else 0
            used["E"].add(name_)
            students = r.randint(150, 760)
            elems.append(dict(id=sid, level="elementary", ward=no, name=name_, town=loc["id"], chome=chome, opened=r.randint(1955, 2018),
                              students=students, classes=max(6, round(students / 30)), junior="", group=g))
        # junior zones: consecutive elementary schools share a junior high school
        jun_ids = [f"J{no:02d}-{i + 1:02d}" for i in range(J)]
        jfixed = FIXED_SCHOOLS["J"].get(no)
        jfixed_idx = None
        if jfixed:
            ft = next(t for t in ts if t["name"] == jfixed[1])
            ei = next(i for i, e in enumerate(elems) if ft in e["group"])
            jfixed_idx = ei * J // E
        juns = []
        for j in range(J):
            members = [e for i, e in enumerate(elems) if i * J // E == j]
            for e in members:
                e["junior"] = jun_ids[j]
            r = rng("school", jun_ids[j])
            pool = [t for e in members for t in e["group"]]
            if j == jfixed_idx:
                name_, town_name, chome = jfixed
                loc = next(t for t in ts if t["name"] == town_name)
            else:
                cands = [t for t in pool if t["name"] + "中学校" not in used["J"]] or pool
                loc = r.choice(cands)
                name_ = loc["name"] + "中学校"
                if name_ in used["J"]:
                    name_ = loc["name"] + "第二中学校"
                chome = r.randint(1, loc["chome"]) if loc["chome"] else 0
            used["J"].add(name_)
            students = r.randint(260, 900)
            juns.append(dict(id=jun_ids[j], level="junior", ward=no, name=name_, town=loc["id"], chome=chome, opened=r.randint(1950, 2015),
                             students=students, classes=max(3, round(students / 33)), junior=""))
        schools += elems + juns
        # school district of every town: the elementary school of its group (and, for a few towns with
        # several chome, a second school for the higher chome numbers)
        for i, e in enumerate(elems):
            for t in e["group"]:
                t["elem"] = e["id"]
        for t in ts:
            t["elem2"], t["split"] = "", 0
            rr = rng("split", t["id"])
            if t["chome"] >= 3 and E > 1 and rr.random() < 0.22:
                others = [e["id"] for e in elems if e["id"] != t["elem"]]
                t["elem2"] = rr.choice(others)
                t["split"] = rr.randint(1, t["chome"] - 1)
    return schools


# ---------------------------------------------------------------------------
# word lists
# ---------------------------------------------------------------------------
KANA_WORDS = "ひまわり あおぞら さくら すみれ たんぽぽ どんぐり ことり にじ つくし わかば ひかり みらい そよかぜ こもれび かもめ あかね ほし はな たいよう そら もも りす くじら ぞう ちゅうりっぷ すずらん あおば きらきら ぽかぽか のびのび わくわく にこにこ めぐみ なかよし ひだまり".split()
NURSERY_FEATURES = ["園庭があり、外遊びの時間を毎日とっています", "給食は園内の調理室で作っています", "年齢の違う子どもが一緒に過ごす異年齢保育を取り入れています", "季節の行事に地域の高齢者を招いています",
                    "絵本の読み聞かせを毎日行っています", "リズム遊びや体操の時間があります", "園庭の菜園で野菜を育て、食育に生かしています", "障がいのあるお子さんの受入れの実績があります",
                    "保護者向けの子育て相談の時間を設けています", "ホールがあり、雨の日も体を動かせます", "近くの公園への散歩を日課にしています", "アレルギーのあるお子さんには、医師の指示書にもとづき除去食で対応します",
                    "沐浴・シャワー設備があり、夏は水遊びができます", "園児の作品を園内に展示し、保護者が見られます", "月に一度、身体測定と歯みがき指導を行っています"]
PARK_FEATURES = ["ブランコとすべり台があります", "砂場があります", "広い芝生の広場があります", "桜の木が多く、春は花見ができます", "池があります", "水飲み場があります", "日陰のベンチが多くあります", "健康遊具が置かれています",
                 "ジョギングできる周回路があります", "幼児向けの小さな遊具が中心です", "高台にあり、見晴らしがよい公園です", "夏に水遊びができる浅い流れがあります", "ケヤキの大木があります", "常夜灯があり、夜も比較的明るい公園です"]
LIB_FEATURES = ["児童室におはなし会の部屋があります", "学習席が多く、試験前は混み合います", "郷土資料のコーナーがあります", "大活字本と点字図書のコーナーがあります", "外国語の絵本・小説をそろえています",
                "新聞・雑誌を閲覧できます", "インターネットで検索できるパソコンがあります", "ヤングアダルト向けの本棚があります", "調べ物の相談を受け付けています"]
HOUSING_FEATURES = ["敷地内に集会所があります", "敷地内に小さな公園があります", "バス停が近くにあります", "買い物に便利な商店街が近くにあります", "日当たりのよい南向きの住戸が多くあります", "ごみ置き場は棟ごとにあります",
                    "敷地内に駐輪場があります", "高齢の入居者の見守り活動があります", "夏祭りなど自治会の行事が盛んです", "緑が多く、落ち着いた環境です"]
SALON_CONTENT = ["いきいき百歳体操", "脳トレゲーム", "茶話会", "歌とリズム体操", "手芸・折り紙", "健康講話", "口腔体操", "認知症予防の学習", "ラジオ体操と散歩", "季節の行事づくり", "書道と俳句", "スマートフォンの使い方相談"]
SALON_PLACE = ["町内会館", "町内の集会所", "公園の集会所", "お寺の集会室", "自治会の集会室"]
CENTER_FEATURES = ["ロビーに掲示板と市政情報の棚があります", "和室の会議室があります", "調理実習室があります", "音楽の練習ができる防音の部屋があります", "ホールにはステージがあります", "ベビーカーのまま入れる多目的トイレがあります",
                   "エレベーターがあり、車いすで全館を利用できます", "館内に自動販売機コーナーがあります", "駐輪場が広くとってあります"]
CLINIC_HOURS = ["9時から12時、15時から18時", "9時から12時、16時から19時", "9時30分から12時30分、15時から18時30分", "8時30分から12時、14時30分から18時"]
CLINIC_CLOSED = ["木曜日・日曜日・祝日", "水曜日・日曜日・祝日", "木曜日の午後・土曜日の午後・日曜日・祝日", "水曜日の午後・日曜日・祝日", "木曜日・土曜日の午後・日曜日・祝日", "日曜日・祝日"]
WELFARE_NAMES = "和楽 長寿 やすらぎ 陽だまり 光明 桜寿 緑寿 若竹 松風 ひだまり 福寿 いこい 清風 ふれあい 青空 あすなろ 白鷺 みどり 若草 ほほえみ 暖 千寿 瑞穂 まどか 憩 さざなみ 白樺 つつじ".split()
WELFARE_KINDS = [("特別養護老人ホーム", "苑"), ("特別養護老人ホーム", "の里"), ("介護老人保健施設", ""), ("障がい者支援施設", "園"), ("ケアハウス", "")]
STATION_FEATURES = ["改札は1か所です", "エレベーターが各出入口にあります", "駅前にバスのりばがあります", "コンビニエンスストアが出入口の近くにあります", "ホームドアが設置されています", "駅構内に案内所があります", "階段のほかにエスカレーターがあります"]
FARM_FEATURES = ["水場を共用で使えます", "農具置き場があります", "休憩用のあずまやがあります", "堆肥置き場があります", "駐輪場があります", "日当たりのよい平地にあります"]
BYOJI_FEATURES = ["看護師が常駐しています", "感染症の種類ごとに部屋を分けて受け入れています", "給食を用意しています", "おもちゃや絵本をそろえた保育室があります", "隔離用の個室があります"]
HIROBA_FEATURES = ["ベビーカー置き場があります", "授乳室があります", "絵本のコーナーがあります", "週に1回、保健師による育児相談があります", "雨の日に遊べるプレイルームがあります", "ミニ運動会など季節の行事があります"]


def pick(r, seq, k):
    seq = list(seq)
    r.shuffle(seq)
    return seq[:k]


def town_loc(r, town):
    return r.randint(1, town["chome"]) if town["chome"] else 0


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------
def main():
    if (DATA / "towns.csv").exists() and "--force" not in sys.argv:
        sys.exit("content-src/data/*.csv already exist and are the source of truth. Use --force to regenerate (this discards hand edits).")
    bible = (SRC / "BIBLE.md").read_text(encoding="utf-8")
    offices = {}
    for ln in bible.splitlines():
        m = re.match(r"^\| (\S+区) \| \S+ \| [\d.]+万人 \| \d+平方キロメートル \| .*? \| (〒[\d-]+ \S+) \| (000-0000-\d+) \|$", ln)
        if m:
            offices[m.group(1)] = (m.group(2), m.group(3))
    assert len(offices) == 7, offices
    write("wards.csv", ["no", "name", "reading", "name_en", "office", "tel", "wide_area"],
          [[no, ja, rd, en, offices[ja][0], offices[ja][1], WIDE_AREA[no]] for no, ja, rd, en, _ in WARDS])

    towns = make_towns()
    schools = make_schools(towns)
    tid = {t["id"]: t for t in towns}
    by_ward_towns = {no: [t for t in towns if t["ward"] == no] for no in range(1, 8)}
    write("towns.csv", ["id", "ward", "name", "reading", "chome", "hazards", "gpoints", "elem", "elem2", "split"],
          [[t["id"], t["ward"], t["name"], t["reading"], t["chome"], t["hazards"], t["gpoints"], t["elem"], t["elem2"], t["split"]] for t in towns])
    write("schools.csv", ["id", "level", "ward", "name", "town", "chome", "opened", "students", "classes", "junior"],
          [[s["id"], s["level"], s["ward"], s["name"], s["town"], s["chome"], s["opened"], s["students"], s["classes"], s["junior"]] for s in schools])

    def spread(total, no, tag):
        """n entities of a family in ward `no`: distinct towns, seeded order."""
        ts = by_ward_towns[no][:]
        rng(tag, "towns", no).shuffle(ts)
        return ts

    # nurseries: 260, by population; 保育所 / 認定こども園 / 小規模保育事業
    rows, names = [], set()
    n_by_ward = alloc(260, POP)
    for no, ja, *_ in WARDS:
        ts = spread(0, no, "nursery")
        r = rng("nursery-ward", no)
        number = 0
        total = n_by_ward[no - 1]
        types = (["認可保育所"] * 6 + ["認定こども園"] * 2 + ["小規模保育事業"] * 2)
        kinds = [r.choice(types) for _ in range(total)]
        base = ja[:-1].replace("ヶ丘", "ヶ丘")
        for i in range(total):
            nid = f"N{no}-{i + 1:03d}"
            rr = rng("nursery", nid)
            kind = kinds[i]
            t = ts[i % len(ts)]
            word = rr.choice(KANA_WORDS)
            if kind == "認可保育所" and number < 3 and rr.random() < 0.55:
                number += 1
                name = f"{base}第{'一二三四五'[number - 1]}保育所"
            elif kind == "認可保育所":
                name = f"{t['name']}{word}保育所"
            elif kind == "認定こども園":
                name = f"{t['name']}{word}こども園"
            else:
                name = f"{t['name']}{word}小規模保育園"
            k = 2
            orig = name
            while name in names:
                name = orig.replace("保育所", f"第{k}保育所").replace("こども園", f"第{k}こども園").replace("小規模保育園", f"第{k}小規模保育園")
                k += 1
            names.add(name)
            cap = rr.randint(12, 19) if kind == "小規模保育事業" else (rr.randrange(60, 181, 10) if kind == "認可保育所" else rr.randrange(80, 201, 10))
            minage = rr.choice(["生後57日目", "生後57日目", "生後6か月", "1歳"]) if kind != "小規模保育事業" else rr.choice(["生後57日目", "生後6か月"])
            feats = ";".join(pick(rr, NURSERY_FEATURES, rr.randint(2, 4)))
            ext = "1"
            temp = "1" if rr.random() < 0.6 else "0"
            rows.append([nid, no, kind, name, t["id"], town_loc(rr, t), cap, rr.randint(1965, 2025) if kind != "小規模保育事業" else rr.randint(2015, 2025), minage, ext, temp, "", feats])
    # a small-scale nursery points at a partner nursery of the same ward that takes children from age 3
    for row in rows:
        if row[2] == "小規模保育事業":
            partners = [x for x in rows if x[1] == row[1] and x[2] != "小規模保育事業"]
            row[11] = rng("partner", row[0]).choice(partners)[0]
    # wards where the extended care flag is 0: keep the BIBLE promise "19:00" for every nursery that offers it
    write("nurseries.csv", ["id", "ward", "type", "name", "town", "chome", "capacity", "opened", "min_age", "extended", "temporary", "partner", "features"], rows)

    # parks: 160 (the seven wide-area places are fixed); 10 of the larger ones have tennis courts
    rows, names = [], set()
    p_by_ward = alloc(160, [33, 24, 27, 21, 20, 29, 6])
    for no, ja, *_ in WARDS:
        ts = spread(0, no, "park")
        total = p_by_ward[no - 1]
        for i in range(total):
            pid = f"P{no}-{i + 1:03d}"
            rr = rng("park", pid)
            t = ts[i % len(ts)]
            if i == 0:
                name = WIDE_AREA[no]
                kind = {1: "地区公園", 2: "地区公園", 3: "総合公園", 4: "運動公園", 5: "河川敷公園", 6: "近隣公園", 7: "広場"}[no]
                t = next(x for x in by_ward_towns[no] if x["name"] == {1: "未来町", 2: "潮見町", 3: "丘の上町", 4: "臨海町", 5: "川端町", 6: "若草台", 7: "高原町"}[no])
                area = {"地区公園": rr.randint(30, 60) * 1000, "総合公園": rr.randint(150, 300) * 1000, "運動公園": rr.randint(120, 250) * 1000, "河川敷公園": rr.randint(80, 150) * 1000, "近隣公園": rr.randint(20, 40) * 1000, "広場": rr.randint(40, 90) * 1000}[kind]
            else:
                kind = rr.choices(["街区公園", "近隣公園", "地区公園"], [75, 20, 5])[0]
                stem = t["name"]
                cands = {"街区公園": [f"{stem}公園", f"{stem}ふれあい公園", f"{stem}ひろば公園", f"{stem}第二公園", f"{stem}児童公園"],
                         "近隣公園": [f"{stem}中央公園", f"{stem}緑地公園", f"{stem}みどり公園", f"{stem}記念公園"],
                         "地区公園": [f"{stem}総合運動広場", f"{stem}森林公園", f"{stem}水辺公園", f"{stem}自然公園"]}[kind]
                name = next((c for c in cands if c not in names), None) or f"{stem}第三公園"
                area = {"街区公園": rr.randint(2, 6) * 100 * 10, "近隣公園": rr.randint(12, 35) * 1000, "地区公園": rr.randint(35, 70) * 1000}[kind]
            while name in names:
                name += "（北）"
            names.add(name)
            feats = pick(rr, PARK_FEATURES, rr.randint(2, 4))
            rows.append([pid, no, kind, name, t["id"], town_loc(rr, t), area, rr.randint(1960, 2024), "1" if (kind in ("総合公園", "運動公園", "地区公園", "近隣公園") and rr.random() < 0.7) else "0",
                         "1" if kind not in ("街区公園",) else "0", 0, ";".join(feats)])
    # exactly ten parks with tennis courts (BIBLE 7.12): the large ones, spread over the wards
    big = [r_ for r_ in rows if r_[2] in ("総合公園", "運動公園", "地区公園", "近隣公園", "河川敷公園") or r_[3] in WIDE_AREA.values()]
    chosen = []
    for no in range(1, 8):
        cands = [r_ for r_ in big if r_[1] == no]
        chosen.append(cands[0])
    extra = [r_ for r_ in big if r_ not in chosen and r_[1] in (1, 3, 6)]
    chosen += extra[:3]
    assert len(chosen) == 10, len(chosen)
    for r_ in chosen:
        r_[10] = rng("courts", r_[0]).randint(2, 8)
    write("parks.csv", ["id", "ward", "type", "name", "town", "chome", "area_m2", "opened", "toilet", "parking", "tennis_courts", "features"], rows)

    # community centres: 38 (every one is a designated shelter, see BIBLE 11)
    rows, names = [], set()
    c_by_ward = [9, 6, 6, 5, 5, 6, 1]
    for no, ja, *_ in WARDS:
        ts = spread(0, no, "centre")
        for i in range(c_by_ward[no - 1]):
            cid = f"C{no}-{i + 1:02d}"
            rr = rng("centre", cid)
            t = ts[i]
            if i == 0:
                name = f"{ja[:-1]}区民センター"
                t = next(x for x in by_ward_towns[no] if x["name"] == {1: "みらい通り", 2: "潮見町", 3: "丘の上町", 4: "曙町", 5: "川端町", 6: "若草台", 7: "高原町"}[no])
            else:
                name = f"{t['name']}市民センター"
            small, mid = rr.randint(2, 6), rr.randint(1, 4)
            hall = 1 if (i == 0 or rr.random() < 0.25) else 0
            feats = ";".join(pick(rr, CENTER_FEATURES, rr.randint(2, 3)))
            rows.append([cid, no, name, t["id"], town_loc(rr, t), small, mid, hall, rr.randint(1972, 2022), rr.randrange(150, 401, 10), feats])
    write("centres.csv", ["id", "ward", "name", "town", "chome", "rooms_small", "rooms_mid", "hall200", "opened", "shelter_capacity", "features"], rows)

    # libraries: 7 ward libraries and 5 branches (the central library has its own hand-written pages)
    rows = []
    lib_names = {1: "みらい通り図書館", 2: "汐見図書館", 3: "緑ヶ丘図書館", 4: "東雲図書館", 5: "白鷺図書館", 6: "若草図書館", 7: "星ヶ原図書館"}
    lib_town = {1: "みらい通り", 2: "潮見町", 3: "丘の上町", 4: "曙町", 5: "川端町", 6: "若草台", 7: "高原町"}
    for no, ja, *_ in WARDS:
        rr = rng("lib", no)
        t = next(x for x in by_ward_towns[no] if x["name"] == lib_town[no])
        rows.append([f"L{no}-00", no, "区の図書館", lib_names[no], t["id"], town_loc(rr, t), rr.randint(14, 28) * 10000, rr.randint(1975, 2015), ";".join(pick(rr, LIB_FEATURES, 3)), ""])
    for k, no in enumerate([1, 6, 3, 2, 4], 1):
        rr = rng("branch", k)
        parent = f"L{no}-00"
        ts = [x for x in spread(0, no, "branch") if x["name"] != lib_town[no]]
        t = ts[0]
        rows.append([f"L{no}-{k:02d}", no, "分館", f"{t['name']}分館", t["id"], town_loc(rr, t), rr.randint(2, 5) * 10000, rr.randint(1980, 2020), ";".join(pick(rr, LIB_FEATURES, 2)), parent])
    write("libraries.csv", ["id", "ward", "type", "name", "town", "chome", "books", "opened", "features", "parent"], rows)

    # citizen farms: 10
    rows = []
    for no, k in zip([5, 5, 5, 3, 3, 6, 4, 7, 1, 2], range(10)):
        ts = spread(0, no, "farm")
        t = ts[k % len(ts)]
        fid = f"F{no}-{k + 1:02d}"
        rr = rng("farm", fid)
        rows.append([fid, no, f"{t['name']}市民農園", t["id"], town_loc(rr, t), rr.randrange(30, 121, 10), ";".join(pick(rr, FARM_FEATURES, 2))])
    names_f = [r_[2] for r_ in rows]
    assert len(set(names_f)) == len(names_f)
    write("farms.csv", ["id", "ward", "name", "town", "chome", "plots", "features"], rows)

    # welfare shelters: 40
    rows, names = [], set()
    w_by_ward = alloc(40, POP)
    for no, ja, *_ in WARDS:
        ts = spread(0, no, "welfare")
        for i in range(w_by_ward[no - 1]):
            wid = f"W{no}-{i + 1:02d}"
            rr = rng("welfare", wid)
            t = ts[i % len(ts)]
            kind, tail = rr.choice(WELFARE_KINDS)
            word = rr.choice(WELFARE_NAMES)
            name = f"{kind} {t['name']}{word}{tail}".replace("ケアハウス ", "ケアハウス")
            while name in names:
                name += "（第二）"
            names.add(name)
            rows.append([wid, no, name, kind, t["id"], town_loc(rr, t), rr.randrange(20, 81, 5), rr.randint(1995, 2024)])
    write("welfare_shelters.csv", ["id", "ward", "name", "kind", "town", "chome", "capacity", "opened"], rows)

    # clinics: 160 (cooperating medical institutions for vaccinations and screenings)
    rows, names = [], set()
    cl_by_ward = alloc(160, [34, 24, 27, 21, 19, 29, 6])
    spec_services = {
        "内科": (["高齢者インフルエンザ", "高齢者の肺炎球菌", "帯状疱疹", "新型コロナ（65歳以上）"], ["みらい健康診査", "大腸がん検診", "肺がん検診", "胃がん検診（X線）"]),
        "小児科": (["B型肝炎", "ロタ", "5種混合", "小児用肺炎球菌", "BCG", "MR（麻しん風しん）", "水痘", "日本脳炎", "おたふくかぜ", "HPV"], []),
        "内科・小児科": (["5種混合", "小児用肺炎球菌", "MR（麻しん風しん）", "水痘", "日本脳炎", "おたふくかぜ", "高齢者インフルエンザ", "帯状疱疹", "新型コロナ（65歳以上）"], ["みらい健康診査", "大腸がん検診"]),
        "産婦人科": (["HPV"], ["子宮頸がん検診", "乳がん検診（マンモグラフィ）", "妊婦健診"]),
        "歯科": ([], ["歯周病検診", "妊婦歯科健診"]),
    }
    spec_names = {"内科": ["内科クリニック", "内科医院"], "小児科": ["小児科クリニック", "こどもクリニック"], "内科・小児科": ["ファミリークリニック", "内科小児科医院"], "産婦人科": ["レディースクリニック", "女性クリニック"], "歯科": ["歯科医院", "歯科クリニック"]}
    for no, ja, *_ in WARDS:
        ts = spread(0, no, "clinic")
        for i in range(cl_by_ward[no - 1]):
            cid = f"M{no}-{i + 1:03d}"
            rr = rng("clinic", cid)
            t = ts[i % len(ts)]
            spec = rr.choices(list(spec_services), [34, 24, 16, 8, 18])[0]
            vac, chk = spec_services[spec]
            vac = pick(rr, vac, rr.randint(max(1, len(vac) // 2), len(vac))) if vac else []
            chk = pick(rr, chk, rr.randint(1, len(chk))) if chk else []
            word = rr.choice(KANA_WORDS)
            tail = rr.choice(spec_names[spec])
            name = f"{word}{tail}" if rr.random() < 0.5 else f"{t['name']}{tail}"
            k = 2
            orig = name
            while name in names:
                name = f"{t['name']}{word}{tail}" if k == 2 else f"{orig}（第{k}）"
                k += 1
            names.add(name)
            hours = rr.choice(CLINIC_HOURS) if spec != "歯科" else rr.choice(["9時から13時、14時30分から18時30分", "9時から12時30分、14時から18時"])
            rows.append([cid, no, spec, name, t["id"], town_loc(rr, t), ";".join(vac), ";".join(chk), hours, rr.choice(CLINIC_CLOSED), "1" if rr.random() < 0.75 else "0"])
    write("clinics.csv", ["id", "ward", "specialty", "name", "town", "chome", "vaccines", "screenings", "hours", "closed", "by_appointment"], rows)

    # community general support centres: 42, each covering a block of the ward's towns
    rows = []
    h_by_ward = [8, 6, 7, 5, 5, 8, 3]
    for no, ja, *_ in WARDS:
        ts = by_ward_towns[no][:]
        rng("hokatsu", no).shuffle(ts)
        n = h_by_ward[no - 1]
        groups = [sorted(ts[i::n], key=lambda t: t["id"]) for i in range(n)]
        for i, g in enumerate(groups):
            hid = f"H{no}-{i + 1:02d}"
            rr = rng("hokatsu-one", hid)
            loc = g[0]
            rows.append([hid, no, f"{loc['name']}地域包括支援センター", loc["id"], town_loc(rr, loc), ";".join(t["id"] for t in g), rr.randint(2005, 2024)])
    hokatsu = rows
    write("hokatsu.csv", ["id", "ward", "name", "town", "chome", "covers", "opened"], rows)
    town_hokatsu = {tid_: r_[0] for r_ in hokatsu for tid_ in r_[5].split(";")}

    # ikiiki salons: 120, one per town of a seeded selection
    rows = []
    s_by_ward = alloc(120, [26, 18, 20, 16, 15, 22, 3])
    for no, ja, *_ in WARDS:
        ts = spread(0, no, "salon")[: s_by_ward[no - 1]]
        for i, t in enumerate(sorted(ts, key=lambda t: t["id"])):
            sid = f"S{no}-{i + 1:02d}"
            rr = rng("salon", sid)
            place = rr.choice(SALON_PLACE)
            rows.append([sid, no, f"みらいいきいきサロン{t['name']}", t["id"], rr.choice("月火水木金土"), rr.choice(["9時30分から11時30分", "10時から12時", "13時30分から15時30分", "14時から16時"]),
                         place, rr.randrange(15, 41, 5), ";".join(pick(rr, SALON_CONTENT, rr.randint(2, 3))), town_hokatsu[t["id"]]])
    write("salons.csv", ["id", "ward", "name", "town", "weekday", "time", "place", "capacity", "contents", "hokatsu"], rows)

    # subway: 3 lines x 15 stations (45); 15 bicycle parks at stations of 中央 / 汐見 / 若草
    lines = [("1", "M", "みらい線", {6: 8, 1: 7}), ("2", "S", "汐見線", {1: 7, 2: 8}), ("3", "G", "みどり線", {3: 6, 4: 5, 5: 4})]
    rows, used_st = [], set()
    not_station = {"駅前町", "防災町", "福祉町", "健康町", "水道町", "学園町", "文化町", "科学町", "臨海町", "動物園通り", "未来町", "若葉町"}
    ward_towns_for_station = {no: [t for t in spread(0, no, "station") if t["name"] not in not_station] for no in range(1, 7)}
    taken = {no: 0 for no in range(1, 7)}
    for lno, code, lname, wards_ in lines:
        seq = 0
        for no, n in wards_.items():
            for _ in range(n):
                seq += 1
                t = ward_towns_for_station[no][taken[no]]
                taken[no] += 1
                nm = t["name"][:-1] if t["name"].endswith("町") and not t["name"].endswith(("本町", "新町")) and len(t["name"]) > 2 else t["name"]
                rr = rng("station", lname, seq)
                rows.append([f"{code}{seq:02d}", lname, no, f"{nm}駅", t["id"], rr.randint(2, 5), ";".join(pick(rr, STATION_FEATURES, 2))])
    assert len(rows) == 45
    names_s = [r_[3] for r_ in rows]
    assert len(set(names_s)) == 45, [n for n in names_s if names_s.count(n) > 1]
    write("stations.csv", ["id", "line", "ward", "name", "town", "exits", "features"], rows)
    stations = rows
    bikes = []
    for no, n in ((1, 7), (2, 4), (6, 4)):
        sts = [r_ for r_ in stations if r_[2] == no]
        rng("bike", no).shuffle(sts)
        for k, st in enumerate(sorted(sts[:n], key=lambda r_: r_[0]), 1):
            rr = rng("bike-one", st[0])
            bikes.append([f"B{no}-{k:02d}", no, f"{st[3][:-1]}駅前市営駐輪場", st[0], rr.randrange(200, 1201, 50), rr.choice(["屋根付き", "一部屋根付き", "平置き"]), rr.choice(["5時から24時", "5時から翌1時", "4時30分から24時"])])
    assert len(bikes) == 15
    write("bike_parking.csv", ["id", "ward", "name", "station", "capacity", "roof", "hours"], bikes)

    # public housing: 60 complexes
    rows, names = [], set()
    h_by_ward = alloc(60, [10, 8, 10, 8, 7, 14, 3])
    for no, ja, *_ in WARDS:
        ts = spread(0, no, "housing")
        for i in range(h_by_ward[no - 1]):
            hid = f"U{no}-{i + 1:02d}"
            rr = rng("housing", hid)
            t = ts[i % len(ts)]
            name = f"{t['name']}{rr.choice(['団地', 'ハイツ', '住宅'])}"
            while name in names:
                name += "第二"
            names.add(name)
            built = rr.randint(1971, 2020)
            floors = rr.choice([3, 4, 5, 5, 8, 11, 14]) if built > 1980 else rr.choice([3, 4, 5])
            units = rr.randrange(24, 301, 6)
            lo = 21000 + 1000 * rr.randint(0, 6) + (3000 if built > 2000 else 0)
            hi = min(60000, lo + rr.randrange(8000, 31000, 1000))
            rows.append([hid, no, name, t["id"], town_loc(rr, t), built, floors, units, rr.choice(["1DK・2DK", "2DK・3DK", "2DK・2LDK", "2LDK・3LDK", "1DK・2DK・3DK"]), lo, hi,
                         "1" if floors >= 6 or built >= 2005 else "0", "1" if rr.random() < 0.4 else "0", ";".join(pick(rr, HOUSING_FEATURES, rr.randint(2, 3)))])
    write("housing.csv", ["id", "ward", "name", "town", "chome", "built", "floors", "units", "layouts", "rent_min", "rent_max", "elevator", "barrier_free", "features"], rows)

    # sick-child care rooms (6) and the Kids hiroba (one per ward)
    rows = []
    for k, no in enumerate([1, 2, 3, 4, 5, 6], 1):
        ts = spread(0, no, "byoji")
        t = ts[0]
        rr = rng("byoji", no)
        rows.append([f"V{no}-01", "byoji", no, f"{t['name']}{rr.choice(KANA_WORDS)}病児保育室", t["id"], town_loc(rr, t), rr.randint(4, 12), ";".join(pick(rr, BYOJI_FEATURES, 2))])
    for no, ja, *_ in WARDS:
        ts = spread(0, no, "hiroba")
        rr = rng("hiroba", no)
        t = next(x for x in by_ward_towns[no] if x["name"] == lib_town[no])
        rows.append([f"V{no}-02", "hiroba", no, f"みらいキッズひろば{ja[:-1]}", t["id"], town_loc(rr, t), rr.randrange(20, 61, 5), ";".join(pick(rr, HIROBA_FEATURES, 3))])
    write("childcare_misc.csv", ["id", "kind", "ward", "name", "town", "chome", "capacity", "features"], rows)


if __name__ == "__main__":
    main()
