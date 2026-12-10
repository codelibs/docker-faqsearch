#!/usr/bin/env python3
"""Generate the table-driven pages (facility and area records) of the Mirai City demo.

    content-src/data/*.csv  ->  page dicts (title, markdown body, slug, category, contact keys)

build.py imports this module and renders the pages together with the hand-written ones, so nothing
generated is stored as .md: the tables and this file are the source, data/content/*.html the output.
Output is deterministic (a random stream per entity, seeded with the family and the entity id) and
does not depend on the order of the tables, so editing one row changes only that row's page.

    python3 content-src/gen_pages.py --summary            # page count per family
    python3 content-src/gen_pages.py --show nursery-n6-004  # print one generated page (markdown)
    python3 content-src/gen_pages.py --check              # consistency checks of the tables against BIBLE.md
    python3 content-src/gen_pages.py --bench              # (re)write bench/questions-scale.jsonl

Standard library only. Facts (fees, hours, deadlines) are copied from BIBLE.md sections 7 and 10; the
entity facts (names, numbers, features) come from the tables (BIBLE.md section 11).
"""
import csv
import datetime
import json
import random
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent
DATA = SRC / "data"
SEED = "mirai-pages-2026"
BIBLE = SRC / "BIBLE.md"

TABLES = ["wards", "towns", "schools", "nurseries", "childcare_misc", "parks", "centres", "libraries", "farms", "welfare_shelters",
          "clinics", "hokatsu", "salons", "stations", "bike_parking", "housing"]


# ---------------------------------------------------------------------------
# tables
# ---------------------------------------------------------------------------
class Data:
    def __init__(self, data_dir=DATA):
        for name in TABLES:
            with (data_dir / f"{name}.csv").open(encoding="utf-8", newline="") as f:
                setattr(self, name, list(csv.DictReader(f)))
        self.ward_by_no = {w["no"]: w for w in self.wards}
        self.town_by_id = {t["id"]: t for t in self.towns}
        self.school_by_id = {s["id"]: s for s in self.schools}
        self.nursery_by_id = {n["id"]: n for n in self.nurseries}
        self.centre_by_id = {c["id"]: c for c in self.centres}
        self.library_by_id = {x["id"]: x for x in self.libraries}
        self.hokatsu_by_id = {h["id"]: h for h in self.hokatsu}
        self.station_by_id = {s["id"]: s for s in self.stations}
        self.towns_of_ward = {}
        for t in self.towns:
            self.towns_of_ward.setdefault(t["ward"], []).append(t)
        # the towns of every school district (elem2: the higher chome numbers of a split town)
        self.zone = {s["id"]: [] for s in self.schools}
        for t in self.towns:
            self.zone[t["elem"]].append((t, 0))
            if t["elem2"]:
                self.zone[t["elem2"]].append((t, 1))
        # entities that sit in a town (for the neighbourhood of a station)
        self.in_town = {}
        for kind, rows, label in (("school", self.schools, "name"), ("park", self.parks, "name"), ("centre", self.centres, "name"),
                                  ("nursery", self.nurseries, "name"), ("library", self.libraries, "name")):
            for r in rows:
                self.in_town.setdefault(r["town"], []).append((kind, r))

    def ward(self, row_or_no):
        no = row_or_no["ward"] if isinstance(row_or_no, dict) else str(row_or_no)
        return self.ward_by_no[no]["name"]

    def addr(self, row):
        t = self.town_by_id[row["town"]]
        c = int(row.get("chome") or 0)
        return f"{self.ward(row)}{t['name']}" + (f"{c}丁目" if c else "")


def R(family, key):
    return random.Random(f"{SEED}:{family}:{key}")


def pick(r, seq, k):
    seq = list(seq)
    r.shuffle(seq)
    return seq[:k]


def ja_join(items, last="、"):
    items = [i for i in items if i]
    if len(items) <= 1:
        return "".join(items)
    return "、".join(items[:-1]) + last + items[-1]


def n(x):
    return f"{int(x):,}"


def link(text, slug):
    return f"[{text}](slug:{slug})"


def dow(s):
    """'月・木' -> '月曜日・木曜日', '第1・第3火' -> '第1・第3火曜日'"""
    return re.sub(r"([月火水木金土])(?=$|・)", r"\1曜日", s)


def updated(r):
    d = datetime.date(2026, 4, 1) + datetime.timedelta(days=r.randint(0, 244))
    return d.isoformat()


def bullets(items):
    return "\n".join(f"- {i}" for i in items)


class Reg:
    """Registered family: prefix, category and contact keys (BIBLE.md 11.1)."""

    def __init__(self, registry):
        self.registry = registry

    def page(self, family, eid, ward_no, title, body, r):
        reg = self.registry[family]
        contact = [k.replace("@", f"@{ward_no}") if k.endswith("@") else k for k in reg["contact"]]
        return dict(family=family, id=eid, slug=f"{reg['prefix']}-{eid.lower()}", lang="ja", cat=reg["category"], title=title,
                    body=body.strip() + "\n", updated=updated(r), contact=contact, ward=str(ward_no))

    def slug(self, family, eid):
        return f"{self.registry[family]['prefix']}-{eid.lower()}"


# ---------------------------------------------------------------------------
# families
# ---------------------------------------------------------------------------
def trash_schedule(bible_text):
    """ward name -> {burn, plastic, nonburn, cans, paper} from the BIBLE 7.1 table of collection days."""
    out = {}
    for ln in bible_text.splitlines():
        m = re.match(r"^\| (\S+区) \| ([^|]+) \| ([^|]+) \| (第[^|]+) \| (第[^|]+) \| ([^|]+) \|$", ln)
        if m:
            out[m.group(1)] = dict(zip(("burn", "plastic", "nonburn", "cans", "paper"), (c.strip() for c in m.groups()[1:])))
    return out


def gen_trash_town(d, reg, sched):
    for t in d.towns:
        r = R("trash", t["id"])
        w = d.ward(t)
        s = sched[w]
        first_nb = re.search(r"([月火水木金土])$", s["nonburn"]).group(1)
        title = f"{t['name']}（{w}）の集積所と収集の曜日"
        a, b, c, e, f = (dow(s[k]) for k in ("burn", "plastic", "nonburn", "cans", "paper"))
        chome = int(t["chome"])
        shape = f"1丁目から{chome}丁目まである町で" if chome else "丁目に分かれていない町で"
        intro = r.choice([
            f"{t['name']}（{t['reading']}）は{w}の{shape}、ごみの集積所は約{t['gpoints']}か所あります。収集日は{w}の曜日に従い、燃やせるごみは{a}、プラスチック製容器包装は{b}です。",
            f"{w}の{t['name']}（{t['reading']}）には、約{t['gpoints']}か所の集積所があります。{shape}、収集は{w}の曜日どおりで、燃やせるごみは{a}、プラスチック製容器包装は{b}に出します。",
        ])
        table = ("| 区分 | 収集日 |\n|---|---|\n"
                 f"| 燃やせるごみ（週2回） | {a} |\n| プラスチック製容器包装（週1回） | {b} |\n"
                 f"| 燃やせないごみ（月2回） | {c} |\n| 缶・びん・ペットボトル（月2回） | {e} |\n"
                 f"| 古紙・古布（月2回） | {f} |\n| 有害ごみ（月1回） | 第1{first_nb}曜日（燃やせないごみの第1回目の日に別の透明袋で） |")
        tips = [
            f"{t['name']}の集積所は、お住まいの場所ごとに決まっています。ごみは、ほかの集積所ではなく、割り当てられた集積所に出してください。",
            "収集は午前8時30分までに、指定の集積所へ出します。祝日も通常どおり収集します。",
            (f"{t['name']}は、どの丁目も同じ曜日です。" if chome else f"{t['name']}は、町内のどこでも同じ曜日です。"),
            "集積所の新設・移設・廃止は、町内会長などが資源循環課へ届け出ます。カラス対策のネットは市が貸し出しています。",
            "収集日の前日の夜に、「みらいナビ」で住所を登録しておくと通知が届きます。",
            "分別が違うと、赤い「収集できません」のシールを貼って残します。分別し直して、次の収集日に出してください。",
            "引っ越してきた方は、「みらいナビ」に住所を登録するか、公式サイトの「収集日カレンダー」で町名を検索すると、曜日をいつでも確認できます。",
        ]
        if t["ward"] == "7":
            tips.append("大雪や台風で収集を中止するときは、午前7時までに公式サイトと「みらいナビ」でお知らせします。")
        pts = pick(r, tips, r.choice([3, 4]))
        close = r.choice([
            f"{w}の曜日の一覧は{link('区ごとの収集曜日の一覧', 'collection-days')}、分け方は{link('ごみの分け方・出し方', 'how-to-sort-garbage')}、年末年始は{link('年末年始のごみ収集', 'new-year-collection')}をご覧ください。",
            f"{w}の曜日の一覧は{link('区ごとの収集曜日の一覧', 'collection-days')}、収集に来なかったときは{link('ごみが収集されなかったとき', 'missed-collection')}をご覧ください。",
            f"{w}の曜日の一覧は{link('区ごとの収集曜日の一覧', 'collection-days')}、大きなごみは{link('粗大ごみの申込方法', 'bulky-waste')}をご覧ください。",
        ])
        body = f"{intro}\n\n## {t['name']}のごみ収集日\n\n{table}\n\n## 出し方のポイント\n\n{bullets(pts)}\n\n{close}"
        yield reg.page("trash-town", t["id"], t["ward"], title, body, r)


def gen_district_town(d, reg):
    for t in d.towns:
        r = R("district", t["id"])
        w = d.ward(t)
        e1 = d.school_by_id[t["elem"]]
        j1 = d.school_by_id[e1["junior"]]
        chome = int(t["chome"])
        title = f"{t['name']}（{w}）の小学校・中学校はどこですか（通学区域）"
        sl = lambda s: link(s["name"], reg.slug("school", s["id"]))
        size = ""
        if t["elem2"]:
            e2 = d.school_by_id[t["elem2"]]
            j2 = d.school_by_id[e2["junior"]]
            k = int(t["split"])
            a = f"1丁目から{k}丁目" if k > 1 else "1丁目"
            b = f"{k + 1}丁目から{chome}丁目" if chome > k + 1 else f"{chome}丁目"
            jtxt = f"中学校は、どちらも{j1['name']}です" if j1["id"] == j2["id"] else f"中学校は、{e1['name']}に通う丁目が{j1['name']}、{e2['name']}に通う丁目が{j2['name']}です"
            intro = r.choice([
                f"{t['name']}（{t['reading']}、{w}）は、丁目によって通う小学校が分かれる町です。{a}は{e1['name']}、{b}は{e2['name']}に通います。{jtxt}。",
                f"{w}{t['name']}の通学区域は丁目で分かれています。{a}の小学校は{e1['name']}、{b}の小学校は{e2['name']}で、{jtxt}。",
            ])
            lst = [f"{a}：{sl(e1)}（{d.addr(e1)}）、中学校は{sl(j1)}", f"{b}：{sl(e2)}（{d.addr(e2)}）、中学校は{sl(j2)}"]
            note = r.choice([
                f"{t['name']}のように丁目で学区が分かれる町は、住所の丁目まで確認が必要です。番地まで入力して{link('通学区域の調べ方', 'school-districts')}で確かめてください。",
                f"学区が丁目で分かれているため、住所によって通う学校が変わります。引っ越しや新築の前に、{link('通学区域の調べ方', 'school-districts')}で番地まで確認してください。",
            ])
            size = f"児童数は、{e1['name']}が約{n(e1['students'])}人、{e2['name']}が約{n(e2['students'])}人です（令和8年度）。"
        else:
            intro = r.choice([
                f"{t['name']}（{t['reading']}、{w}）にお住まいの方が通う市立小学校は{e1['name']}、中学校は{j1['name']}です。町内全域が同じ学区です。",
                f"{w}{t['name']}の通学区域は、小学校が{e1['name']}、中学校が{j1['name']}です。",
                f"{t['name']}（{w}）の小学校は{e1['name']}、中学校は{j1['name']}で、町内のどこに住んでいても同じ学校に通います。",
            ])
            lst = [f"小学校：{sl(e1)}（{d.addr(e1)}）", f"中学校：{sl(j1)}（{d.addr(j1)}）"]
            note = r.choice([
                f"同じ町内でも番地によって学区が変わる場所が、市内には一部あります。念のため、{link('通学区域の調べ方', 'school-districts')}で番地まで確認してください。",
                f"家の購入や賃貸の前に、{link('通学区域の調べ方', 'school-districts')}で番地まで確認しておくと安心です。",
            ])
            size = f"令和8年度の児童数は{e1['name']}が約{n(e1['students'])}人、生徒数は{j1['name']}が約{n(j1['students'])}人です。"
        tail = r.choice([
            f"指定された学校以外に通いたい場合は、{link('区域外就学・学校選択の申請', 'out-of-district')}ができます。",
            f"小学校への入学の流れは{link('小学校入学の手続きと時期', 'elementary-enrollment')}をご覧ください。",
            "兄や姉が在学している、通学路に不安があるなどの理由があるときは、学務課に相談できます。",
        ])
        lunch = r.choice(["給食費は、市立小学校は令和8年度から無償、市立中学校は月額5,300円（年間11か月）です。", "市立小学校の給食は令和8年度から無償です。市立中学校の給食費は月額5,300円で、就学援助を受けている世帯は免除されます。"])
        extra = r.choice([f"{e1['name']}には学童保育（放課後児童クラブ）があります。", f"{e1['name']}は、災害のときの指定避難所にもなっています。", ""])
        about = (f"{t['name']}は{w}の町で、1丁目から{chome}丁目まであります。" if chome else f"{t['name']}は{w}の町で、丁目はなく、番地で住所を表します。")
        about += r.choice(["この町の収集の曜日は", "この町で分別して出すごみの曜日は"]) + f"{link(t['name'] + 'の集積所と収集の曜日', reg.slug('trash-town', t['id']))}、災害への備えは{link(t['name'] + 'の災害リスクと避難先', reg.slug('hazard-town', t['id']))}で案内しています。"
        body = f"{intro}\n\n## 通学する学校\n\n{bullets(lst)}\n\n{size}{extra}\n\n## 手続きと注意\n\n{note}{tail}{lunch}\n\n## {t['name']}について\n\n{about}"
        yield reg.page("district-town", t["id"], t["ward"], title, body, r)


E_FEATURES = ["校庭に芝生の広場があります", "学校図書館を放課後に開放しています", "地域のボランティアが登下校を見守っています", "特別支援学級が設置されています", "通級指導教室を利用できます", "体育館にエアコンがあります",
              "屋上に太陽光発電の設備があります", "児童が育てる花壇と学校農園があります", "屋内プールで1年中水泳の授業ができます", "地域の方を招いた昔遊びの授業を行っています", "英語に親しむ活動に力を入れています", "給食は校内の調理室で作っています",
              "ビオトープ（小さな池）があります", "縦割り班の活動が盛んです", "吹奏楽やリコーダーの合奏に取り組んでいます"]
J_FEATURES = ["部活動は運動系・文化系を合わせて十数種類あります", "吹奏楽部が地域の行事で演奏しています", "体育館と武道場があります", "特別支援学級が設置されています", "通級指導教室を利用できます", "図書室で自習ができます",
              "校庭に夜間照明があり、地域の団体にも開放しています", "職場体験学習で地域の事業所と連携しています", "生徒会が中心になって地域の清掃活動に参加しています", "全教室に電子黒板が入っています", "進路相談の時間を学年ごとに設けています"]


def gen_school(d, reg):
    for s in d.schools:
        r = R("school", s["id"])
        w = d.ward(s)
        el = s["level"] == "elementary"
        title = f"{s['name']}（{w}）の通学区域・学校の概要"
        feats = bullets(f"{x}。" for x in pick(r, E_FEATURES if el else J_FEATURES, r.randint(2, 4)))
        if el:
            ts = []
            for t, part in d.zone[s["id"]]:
                c = int(t["chome"])
                if t["elem2"]:
                    k = int(t["split"])
                    rng_ = (f"{k + 1}丁目から{c}丁目" if c > k + 1 else f"{c}丁目") if part else (f"1丁目から{k}丁目" if k > 1 else "1丁目")
                    ts.append(f"{t['name']}（{rng_}）")
                else:
                    ts.append(t["name"])
            intro = r.choice([
                f"{s['name']}は、{d.addr(s)}にある市立小学校です。通学区域は{ja_join(ts)}で、令和8年度の児童数は約{n(s['students'])}人、{s['classes']}学級です。",
                f"{s['name']}（{d.addr(s)}）は、{s['opened']}年に開校した市立小学校です。通学区域は{ja_join(ts)}で、児童数は約{n(s['students'])}人です。",
                f"{s['name']}の通学区域は{ja_join(ts)}です。学校は{d.addr(s)}にあり、令和8年度は約{n(s['students'])}人の児童が{s['classes']}学級で学んでいます。",
            ])
            procs = [f"学童保育は、{link(s['name'] + 'の学童保育', reg.slug('club', s['id']))}を利用できます。",
                     f"{s['name']}は、災害のときの{link('指定避難所', reg.slug('shelter', s['id']))}にもなっています。",
                     f"給食費は、市立小学校は令和8年度から無償です。くわしくは{link('学校給食費', 'school-lunch-fees')}をご覧ください。",
                     f"入学の手続きは{link('小学校入学の手続きと時期', 'elementary-enrollment')}、転校は{link('転校の手続き', 'school-transfer')}をご覧ください。"]
            area = f"## 通学区域の町\n\n{bullets(ts)}\n\n同じ町内でも番地で学区が分かれる場合があります。{link('通学区域の調べ方', 'school-districts')}で番地まで確認してください。"
        else:
            elems = [e for e in d.schools if e["junior"] == s["id"]]
            nt = len({t["id"] for e in elems for t, _ in d.zone[e["id"]]})
            intro = r.choice([
                f"{s['name']}は、{d.addr(s)}にある市立中学校です。{ja_join([e['name'] for e in elems])}の通学区域にお住まいの生徒が通い、令和8年度の生徒数は約{n(s['students'])}人、{s['classes']}学級です。",
                f"{s['name']}（{d.addr(s)}）は、{s['opened']}年に開校した市立中学校です。{len(elems)}校の小学校区をまとめた通学区域で、生徒数は約{n(s['students'])}人です。",
            ])
            procs = [f"{s['name']}は、災害のときの{link('指定避難所', reg.slug('shelter', s['id']))}にもなっています。",
                     f"給食費は月額5,300円（年間11か月）で、就学援助を受けている世帯は免除されます。くわしくは{link('学校給食費', 'school-lunch-fees')}をご覧ください。",
                     f"中学校の入学手続きは{link('中学校入学の手続き', 'junior-high-enrollment')}、転校は{link('転校の手続き', 'school-transfer')}をご覧ください。"]
            area = "## 通学区域の小学校\n\n" + bullets(link(e["name"], reg.slug("school", e["id"])) + f"（{d.addr(e)}）" for e in elems) + f"\n\n通学区域は、これらの小学校区をあわせた{nt}の町です。"
        pr = pick(r, procs, 2)
        more = pick(r, [f"校庭と体育館は、登録した団体が夜間と休日に使えます。{link('学校体育館・校庭の開放', 'school-ground-open')}をご覧ください。", f"経済的な理由で就学が難しいときは、{link('就学援助制度', 'school-aid')}があります。",
                        f"全児童・生徒に1人1台の端末を貸与しています。{link('学校の1人1台端末', 'school-tablet')}をご覧ください。", f"給食のアレルギー対応は、学校ごとに栄養士が面談して決めます。{link('給食のアレルギー対応', 'school-lunch-allergy')}をご覧ください。",
                        f"学校に通いにくいと感じたときは、{link('不登校のときの相談・支援', 'truancy-support')}があります。"], 3)
        body = f"{intro}\n\n## 学校の特色\n\n{feats}\n\n{area}\n\n## 手続きと関連する案内\n\n{pr[0]}{pr[1]}{more[0]}{more[1]}{more[2]}"
        yield reg.page("school", s["id"], s["ward"], title, body, r)


CLUB_FEATURES = ["宿題に取り組む時間を設けています。", "おやつは15時30分ごろに出します。", "校庭や体育館で体を動かして遊べます。", "高学年が楽しめる工作やスポーツの時間があります。", "障がいのあるお子さんも受け入れています（事前に相談してください）。",
                 "学校の休みの日は、お弁当を持参します。", "地域の方を招いた昔遊びや工作の行事があります。", "異なる学年の子どもが一緒に遊べるよう、遊びの内容を工夫しています。", "夏休みには、プール遊びや季節の工作を取り入れています。"]


def gen_club(d, reg):
    for s in d.schools:
        if s["level"] != "elementary":
            continue
        r = R("club", s["id"])
        w = d.ward(s)
        title = f"{s['name']}の学童保育（放課後児童クラブ・{w}）の利用案内"
        place = r.choice(["校舎内の専用室", "学校敷地内の専用棟", "学校の余裕教室", "学校に隣接する児童館"])
        cap = r.randrange(40, 121, 5)
        staff = max(2, cap // 40 + 1)
        intro = r.choice([
            f"{s['name']}の学童保育（放課後児童クラブ）は、{place}で、小学1年生から6年生までを受け入れています。開所は放課後から18時30分（延長は19時まで）、学校が休みの日は8時からです。",
            f"{w}の{s['name']}にある放課後児童クラブは、{place}で運営しています。対象は小学1年生から6年生で、放課後から18時30分まで（延長は19時まで）、学校の休業日は8時から利用できます。",
            f"{s['name']}の放課後児童クラブ（学童保育）は、授業が終わってから18時30分まで、延長すると19時まで利用できます。学校が休みの日は8時から開き、対象は小学1年生から6年生です。",
        ])
        body = (f"{intro}\n\n## 定員と体制\n\n{bullets([f'定員：{cap}人', f'支援員：{staff}人以上が配置されています。', f'場所：{place}（{d.addr(s)}）'])}\n\n## このクラブの特色\n\n"
                f"{bullets(pick(r, CLUB_FEATURES, r.randint(2, 3)))}\n\n## 申込と費用\n\n"
                f"申込は前年の12月に、学校を通じて配られる書類で行います。持ち物は、宿題の道具、水筒、上履きなどです。申込の流れは{link('学童保育の申込', 'after-school-club')}、利用料と減免は{link('学童保育の利用料と減免', 'after-school-fees')}をご覧ください。{s['name']}に通う町は{link('町ごとの通学区域', reg.slug('district-town', d.zone[s['id']][0][0]['id']))}で確認できます。")
        yield reg.page("club", s["id"], s["ward"], title, body, r)


def gen_nursery(d, reg):
    for x in d.nurseries:
        r = R("nursery", x["id"])
        w = d.ward(x)
        small = x["type"] == "小規模保育事業"
        title = f"{x['name']}（{w}）の保育時間と利用案内"
        age = "0歳から2歳" if small else {"生後57日目": "生後57日目から就学前", "生後6か月": "生後6か月から就学前", "1歳": "1歳児クラスから就学前"}[x["min_age"]]
        intro = r.choice([
            f"{x['name']}は、{d.addr(x)}にある{x['type']}で、{age}の子どもを預かっています。保育時間は7時から18時、延長保育は19時までで、定員は{x['capacity']}人です。",
            f"{x['name']}（{d.addr(x)}）は、{x['opened']}年に開所した{x['type']}です。対象は{age}の子どもで、定員は{x['capacity']}人、保育時間は7時から18時（延長保育は19時まで）です。",
            f"{x['name']}（{x['type']}・{w}）は、7時から18時まで子どもを預かり、希望すると19時まで延長保育を利用できます。対象は{age}の子どもで、定員は{x['capacity']}人です。",
            f"{w}で{age}の子どもを預かる{x['type']}です。{x['name']}は{d.addr(x)}にあり、定員は{x['capacity']}人、7時から18時が標準の保育時間で、延長保育は19時までです。",
        ])
        extra = []
        if x["type"] == "認定こども園":
            extra.append("1号認定（3歳以上・教育）の子どもも利用できる認定こども園です。")
        if small:
            p = d.nursery_by_id.get(x["partner"])
            if p:
                extra.append(f"3歳になったあとの受け入れ先として、同じ区の{link(p['name'], reg.slug('nursery', p['id']))}が連携施設になっています。")
        if x["temporary"] == "1" and not small:
            extra.append("一時預かりを実施しています。利用の前日までに予約してください。")
        elif not small:
            extra.append("一時預かりは実施していません。一時預かりをしている保育所は、区役所の子ども家庭課で案内しています。")
        sec1 = bullets([f"{f}。" for f in x["features"].split(";")] + extra)
        apply = r.choice([
            f"入所の申込は、区役所の子ども家庭課で受け付けています。4月入所は前年の10月1日から11月15日、年度の途中の入所は希望月の前月5日までです。申込の方法は{link('保育所の利用申込と必要書類', 'daycare-application')}をご覧ください。",
            f"利用するには、区役所の子ども家庭課に申し込みます。4月入所の受付は前年の10月1日から11月15日、年度の途中は希望月の前月5日までです。{link('保育所の利用申込と必要書類', 'daycare-application')}で書類を確認できます。",
        ])
        fees = r.choice([f"利用料金は{link('階層ごとの利用料金', 'daycare-fees')}、延長保育は{link('延長保育と一時預かり', 'daycare-extended')}をご覧ください。", f"料金は{link('階層ごとの利用料金', 'daycare-fees')}で確認できます。", f"入所の選考のしくみは{link('保育所の入所選考', 'daycare-selection')}で案内しています。"])
        visit = r.choice(["見学を希望するときは、区役所の子ども家庭課に問い合わせると、見学の受け入れ状況を案内します。", "申込の前に園の様子を見たいときは、区役所の子ども家庭課に相談してください。見学の受け入れは園ごとに異なります。"])
        body = f"{intro}\n\n## 園の特色\n\n{sec1}\n\n## 利用の申込\n\n{apply}{fees}{visit}"
        yield reg.page("nursery", x["id"], x["ward"], title, body, r)


def gen_childcare_misc(d, reg):
    for x in d.childcare_misc:
        r = R("misc", x["id"])
        w = d.ward(x)
        feats = bullets(f"{f}。" for f in x["features"].split(";"))
        cap = x["capacity"]
        if x["kind"] == "byoji":
            title = f"{x['name']}（{w}）の病児保育の利用方法"
            intro = r.choice([
                f"{x['name']}は、{d.addr(x)}にある病児保育室で、市内6か所のうちの1つです。利用料は1日2,000円で、医師の連絡票が必要です。予約は朝8時から受け付けます。",
                f"病児保育室「{x['name']}」（{d.addr(x)}）は、病気の回復期にあって保育所などに通えない子どもを預かります。利用料は1日2,000円、医師の連絡票が必要で、予約は朝8時からです。",
            ])
            body = (f"{intro}\n\n## 室の概要\n\n{bullets([f'定員：1日あたり{cap}人まで'])}\n{feats}\n\n"
                    f"## 利用の前に\n\n医療機関で、利用してよいことを書いた連絡票をもらってから申し込みます。朝8時から予約を受け付けるため、利用したい日の朝に早めに申し込んでください。利用中に子どもの様子が急に変わったときは、保護者に連絡し、必要に応じて医療機関を受診します。"
                    f"病児保育は、市内に6か所あります。{w}にお住まいの方は、勤務先や通院先に近い病児保育室も選べます。くわしい手順は{link('病児保育の利用方法', 'sick-child-care')}をご覧ください。")
            yield reg.page("sickcare", x["id"], x["ward"], title, body, r)
        else:
            title = f"{x['name']}（{w}）の開館時間と利用方法"
            intro = r.choice([
                f"みらいキッズひろばは、0歳から3歳の親子が無料で利用できる交流の場で、各区に1か所あります。{w}のひろば「{x['name']}」は{d.addr(x)}にあり、月曜日から金曜日の9時30分から15時30分に開いています。",
                f"{x['name']}（{d.addr(x)}）は、0歳から3歳の子どもと保護者が、無料で遊びと交流を楽しめる場所です。開いているのは月曜日から金曜日の9時30分から15時30分で、祝日と年末年始は休みです。",
            ])
            body = (f"{intro}\n\n## ひろばの様子\n\n{bullets([f'一度に利用できる親子の目安：約{cap}組'])}\n{feats}\n\n"
                    f"## 利用するときに\n\n予約はいりません。お子さんの体調がよいときに、保護者といっしょに来てください。親子で遊びに来るだけでなく、子育ての悩みを、ほかの保護者や職員に話すこともできます。"
                    f"ほかの子育て支援は{link('ファミリー・サポート・センター', 'family-support')}や{link('子育て・虐待の相談窓口', 'child-consultation')}をご覧ください。")
            yield reg.page("kidsplaza", x["id"], x["ward"], title, body, r)


PARK_KIND_DESC = {"街区公園": "身近な街区公園", "近隣公園": "近隣の方が日常的に利用する近隣公園", "地区公園": "地区の方が利用する比較的広い地区公園", "総合公園": "市民が広く利用する総合公園",
                  "運動公園": "スポーツ施設を備えた運動公園", "河川敷公園": "川沿いの河川敷公園", "広場": "運動や憩いに使える広場"}


def area_text(m2):
    m2 = int(m2)
    return f"{m2 / 10000:.1f}ヘクタール" if m2 >= 20000 else f"{n(m2)}平方メートル"


def gen_park(d, reg):
    wide = {w["wide_area"]: w for w in d.wards}
    for p in d.parks:
        r = R("park", p["id"])
        w = d.ward(p)
        title = f"{p['name']}（{w}）の施設と利用のきまり"
        feats = [f + "。" for f in p["features"].split(";")]
        intro = r.choice([
            f"{p['name']}は、{d.addr(p)}にある{PARK_KIND_DESC[p['type']]}で、面積は約{area_text(p['area_m2'])}です。{feats[0]}",
            f"{p['name']}（{d.addr(p)}）は、{p['opened']}年に整備された{p['type']}です。面積は約{area_text(p['area_m2'])}で、{feats[0]}",
            f"{d.addr(p)}にある{p['name']}は、面積約{area_text(p['area_m2'])}の{p['type']}です。{feats[0]}",
        ])
        items = list(feats[1:]) + ["公衆トイレがあります。" if p["toilet"] == "1" else "公衆トイレはありません。近くの施設のトイレを利用してください。", "駐車場があります。" if p["parking"] == "1" else "専用の駐車場はありません。公共交通機関か自転車で来園してください。"]
        if int(p["tennis_courts"]):
            items.append(f"テニスコートが{p['tennis_courts']}面あります。1面1時間600円（夜間は800円）で、「みらいスポット予約」で予約します。")
        if p["name"] in wide:
            items.append(f"{w}の広域避難場所に指定されています。" + ("洪水のときは使用できません。" if p["type"] == "河川敷公園" else "津波のときは高台へ避難してください。" if w == "汐見区" else ""))
        if p["type"] in ("運動公園", "広場") and not int(p["tennis_courts"]):
            items.append("グラウンドや運動広場は、予約して使います。")
        rule = r.choice([
            f"公園内では、ボール遊び、花火、犬の放し飼い、たき火は禁止です。ほかの利用ルールは{link('公園の利用ルール', 'park-use')}をご覧ください。",
            f"次のことは禁止されています：ボール遊び、花火、犬の放し飼い、たき火。地域の公園愛護会への参加は{link('公園の利用ルール', 'park-use')}で案内しています。",
        ])
        tail = r.choice(["公園の施設の破損や、道路の穴・街灯の故障は、道路管理課かみらいナビの通報機能で知らせてください。", "遊具が壊れている、木が倒れているなどに気づいたときは、道路管理課に連絡するか、みらいナビの「通報」から知らせてください。"])
        manners = "".join(pick(r, ["犬を連れて来るときは、リードをつけ、ふんは持ち帰ってください。", "ごみは持ち帰りをお願いします。", "夜間は静かに利用し、近隣の迷惑にならないようにしてください。", "遊具は、対象の年齢の子どもが、保護者の目の届くところで使ってください。",
                                         "熱中症に注意し、夏は水分を持って利用してください。"], 3))
        body = f"{intro}\n\n## 施設の様子\n\n{bullets(items)}\n\n## 利用のきまり\n\n{rule}{tail}\n\n## 利用するときのお願い\n\n{manners}"
        yield reg.page("park", p["id"], p["ward"], title, body, r)


def gen_center(d, reg):
    for c in d.centres:
        r = R("center", c["id"])
        w = d.ward(c)
        title = f"{c['name']}（{w}）の貸室と開館時間"
        kind = "区民センター" if c["name"].endswith("区民センター") else "市民センター"
        intro = r.choice([
            f"{c['name']}は、{d.addr(c)}にある{kind}で、会議や教室、サークル活動の貸室として利用できます。開館は毎日9時から21時30分で、第1月曜日（祝日の場合は翌平日）と年末年始は休館です。",
            f"{c['name']}（{d.addr(c)}）は、{c['opened']}年に開館した{kind}です。9時から21時30分まで開いていて、休館日は第1月曜日（祝日の場合は翌平日）と年末年始です。",
            f"{d.addr(c)}にある{c['name']}は、会議室を時間単位で借りられる{kind}です。毎日9時から21時30分まで利用でき、第1月曜日（祝日の場合は翌平日）と年末年始は休館します。",
        ])
        rooms = [f"会議室（小）：{c['rooms_small']}室（1時間300円）", f"会議室（中）：{c['rooms_mid']}室（1時間500円）"]
        rooms.append("ホール（200人）：1室（1時間1,500円）" if c["hall200"] == "1" else "ホール：なし")
        feats = [f + "。" for f in c["features"].split(";")]
        body = (f"{intro}\n\n## 貸室と使用料\n\n{bullets(rooms)}\n\n予約は「みらいスポット予約」で受け付けます。申込の方法は{link('区民センター・市民センターの貸室', 'community-room')}、予約システムの使い方は{link('公共施設予約システムの使い方', 'facility-reservation')}をご覧ください。\n\n"
                f"## 館内のようす\n\n{bullets(feats)}\n\n5月から9月は、開館時間内に「クーリングシェルター」として、どなたでも無料で涼めます。{c['name']}は、災害のときの{link('指定避難所', reg.slug('shelter', c['id']))}（収容人数は約{c['shelter_capacity']}人）にもなっています。")
        yield reg.page("center", c["id"], c["ward"], title, body, r)


def gen_library(d, reg):
    for x in d.libraries:
        r = R("library", x["id"])
        w = d.ward(x)
        branch = x["type"] == "分館"
        title = f"{x['name']}（{w}）の開館時間と利用案内"
        hours = "9時30分から17時" if branch else "9時30分から19時"
        parent = d.library_by_id.get(x["parent"])
        what = f"{parent['name']}の分館" if parent else f"{w}の図書館（区の図書館）"
        intro = r.choice([
            f"{x['name']}は、{d.addr(x)}にある{what}です。開館時間は{hours}で、月曜日と年末年始（12月29日から1月3日）は休館です。蔵書は約{n(x['books'])}冊です。",
            f"{x['name']}（{d.addr(x)}）は、{what}で、{x['opened']}年に開館しました。{hours}まで開いていて、月曜日と年末年始は休館です。蔵書は約{n(x['books'])}冊です。",
        ])
        feats = bullets(f"{f}。" for f in x["features"].split(";"))
        body = (f"{intro}\n\n## この図書館の特色\n\n{feats}\n\n## 利用のしかた\n\n利用カードは、市内在住・在勤・在学の方が、本人確認書類を持って窓口で申し込むとその日に作れます。{link('図書館の利用カードを作る', 'library-card')}、{link('図書館の貸出冊数と期間', 'library-loan')}をご覧ください。"
                f"閉館後の返却は、返却ポストを24時間利用できます。5月から9月は、開館時間内に「クーリングシェルター」としても開放します。中央図書館の開館時間は{link('図書館の開館時間・休館日', 'library-hours')}で案内しています。")
        yield reg.page("library", x["id"], x["ward"], title, body, r)


def gen_farm(d, reg):
    for x in d.farms:
        r = R("farm", x["id"])
        w = d.ward(x)
        title = f"{x['name']}（{w}）の市民農園の申込"
        intro = r.choice([
            f"{x['name']}は、{d.addr(x)}にある市民農園で、{x['plots']}区画あります。1区画は約10平方メートル、利用料は年額6,000円です。申込は毎年10月1日から10月31日で、申込が多いときは抽選です。",
            f"{x['name']}（{d.addr(x)}）は、全{x['plots']}区画の市民農園です。利用料は1区画（約10平方メートル）で年額6,000円、申込は10月1日から10月31日の受付で、抽選になることがあります。",
        ])
        body = (f"{intro}\n\n## 農園の設備\n\n{bullets(f + '。' for f in x['features'].split(';'))}\n\n## 利用の期間と申込\n\n利用できる期間は、11月から翌年10月までの1年間です。申込は産業振興課で受け付けています。申込の方法は{link('市民農園の申込', 'citizen-farm')}をご覧ください。\n\n"
                f"野菜づくりの道具は各自で用意します。農園は市内に10か所あり、{w}以外の区の農園にも申し込めます。農薬や肥料の使い方など、農園のルールは利用が決まったときに説明があります。区画は、ほかの利用者の迷惑にならないよう、草を刈るなどして手入れしてください。")
        yield reg.page("farm", x["id"], x["ward"], title, body, r)


HAZ = {"tsunami": "津波", "surge": "高潮", "flood": "洪水", "inland": "内水（大雨で道路や低い土地があふれる浸水）", "landslide": "土砂災害"}


def hazards_of(d, town):
    return [h for h in town["hazards"].split(";") if h]


def shelter_usage(d, town):
    """(safe from, cautions): what the shelter's town is exposed to (BIBLE 11.3)."""
    h = hazards_of(d, town)
    cautions = []
    if "flood" in h:
        cautions.append("洪水の想定区域にあるため、洪水のときは2階以上を使います。")
    if "surge" in h:
        cautions.append("高潮の想定区域にあるため、高潮のときは2階以上を使います。")
    if "tsunami" in h:
        cautions.append("津波の想定区域にあるため、津波のときは使えません。高台か津波避難ビルへ避難してください。")
    if "landslide" in h:
        cautions.append("土砂災害の想定区域にあるため、土砂災害のおそれがあるときは使いません。別の避難所へ移ってください。")
    return cautions


def gen_shelter(d, reg):
    items = [(s["id"], s) for s in d.schools] + [(c["id"], c) for c in d.centres]
    for eid, row in items:
        r = R("shelter", eid)
        w = d.ward(row)
        t = d.town_by_id[row["town"]]
        is_centre = "shelter_capacity" in row
        cap = int(row["shelter_capacity"]) if is_centre else int(row["students"]) // 2 + r.randrange(100, 400, 10)
        cautions = shelter_usage(d, t)
        title = f"{row['name']}（指定避難所・{w}）の場所と使える災害"
        kind = "センター" if is_centre else ("小学校" if row["level"] == "elementary" else "中学校")
        intro = r.choice([
            f"{row['name']}（{d.addr(row)}）は、みらい市の指定避難所です。収容人数は約{n(cap)}人で、地震や火災で家に戻れないときの避難先になります。",
            f"{row['name']}は、{d.addr(row)}にある指定避難所で、収容人数は約{n(cap)}人です。地震や火災のあと、家で過ごせない人が一定期間生活します。",
            f"{d.addr(row)}の{row['name']}は、みらい市が定めた指定避難所です。約{n(cap)}人を収容でき、{'区民・市民センター' if is_centre else '市立' + kind}を避難スペースとして使います。",
        ])
        status = ("この場所は、洪水・津波・土砂災害の想定区域には入っていないため、どの災害でも使えます。" if not cautions else "ただし、この場所には次の注意があります。")
        eq = pick(r, ["体育館が避難スペースになります。" if not is_centre else "ホールや会議室が避難スペースになります。", "防災倉庫に毛布・飲料水・食料を備蓄しています。", "非常用の発電機を備えています。", "マンホールトイレを備えています。", "防災井戸があります。", "停電のときのために、投光器と蓄電池を用意しています。"], 3)
        eq.append("ペットと一緒に避難できます。専用のスペースで、ケージと食料は持参してください。")
        wide = d.ward_by_no[row["ward"]]["wide_area"]
        extra = f"{w}の広域避難場所は{wide}です。" + ("津波のときは、高台か津波避難ビル（汐見区役所）へ避難してください。" if w == "汐見区" else "洪水のときは、広域避難場所の白鷺河川敷公園は使用できません。" if w == "白鷺区" else "")
        town_link = link(f"{t['name']}の災害リスクと避難先", reg.slug("hazard-town", t["id"]))
        body = (f"{intro}\n\n## 使える災害と注意\n\n{status}" + (f"\n\n{bullets(cautions)}" if cautions else "") + f"\n\n## 避難所の設備\n\n{bullets(eq)}\n\n## 開設と持ち物\n\n"
                f"避難所を開くかどうかは市が判断し、「みらい防災メール」と「みらいナビ」でお知らせします。{extra}持ち物は{link('避難所での過ごし方・持ち物', 'shelter-how-to')}、この町のリスクは{town_link}をご覧ください。")
        yield reg.page("shelter", eid, row["ward"], title, body, r)


WELFARE_KIND_NOTE = {"特別養護老人ホーム": "介護が必要な高齢者の生活を支える施設で、", "介護老人保健施設": "リハビリテーションと介護を行う施設で、", "障がい者支援施設": "障がいのある人の生活を支える施設で、", "ケアハウス": "高齢者が暮らす施設で、"}


def gen_welfare_shelter(d, reg):
    for x in d.welfare_shelters:
        r = R("welfare", x["id"])
        w = d.ward(x)
        title = f"{x['name']}（福祉避難所・{w}）の受入れ案内"
        note = WELFARE_KIND_NOTE[x["kind"]]
        intro = (f"{x['name']}（{d.addr(x)}）は、{w}の福祉避難所に指定されている{x['kind']}で、受け入れの目安は約{x['capacity']}人です。"
                 "一般の避難所での生活が難しい人を受け入れますが、最初から直接向かうことはできません。まず、お住まいの地域の指定避難所へ避難してください。")
        how = r.choice([
            "指定避難所の受付で、配慮が必要なことを伝えると、市の職員が状況を確認して受け入れ先を調整します。受け入れが決まったら、案内に従って移動します。",
            "避難所の受付で必要な支援を伝えてください。市の職員が受け入れの可否を調整し、決まったら移動の方法を案内します。",
        ])
        about = r.choice([f"{x['name']}は{x['opened']}年に開設した、{note}災害のときは、その設備と職員を生かして避難してきた人を受け入れます。", f"{note}{x['opened']}年に開設しました。災害が起きたときは、市の依頼を受けて、必要な人の受け入れを始めます。"])
        who = bullets(["介護が必要な高齢者", "障がいのある人", "妊産婦、乳幼児とその家族", "ほかに、一般の避難所での生活に支障があり特別な配慮が必要な人（家族の付き添いも可能です）"])
        body = (f"{intro}\n\n## 施設について\n\n{about}\n\n## 受け入れの流れ\n\n{how}\n\n## 対象となる人\n\n{who}\n\n## 事前の備え\n\n福祉避難所の仕組みは{link('福祉避難所', 'welfare-shelter')}で、名簿への登録と個別避難計画づくりは{link('避難行動要支援者名簿・個別避難計画', 'vulnerable-evacuation')}で案内しています。お薬、介護用品、必要な医療機器は、ご自身でも持参できるよう準備してください。")
        yield reg.page("welfare-shelter", x["id"], x["ward"], title, body, r)


def gen_hazard_town(d, reg):
    river = {"2": "汐見川", "5": "みらい川"}
    for t in d.towns:
        r = R("hazard", t["id"])
        w = d.ward(t)
        h = hazards_of(d, t)
        title = f"{t['name']}（{w}）の災害リスクと避難先"
        names = [HAZ[x].split("（")[0] for x in h]
        if h:
            intro = r.choice([
                f"{t['name']}（{t['reading']}、{w}）は、{ja_join(names)}の想定区域に入っています。避難の準備は、この町のリスクに合わせてしてください。",
                f"{w}{t['name']}で想定されている災害は、{ja_join(names)}です。避難先の学校・センターと、使えない災害の種類を下にまとめました。",
                f"{t['name']}は{w}の町で、{ja_join(names)}のおそれがあります。まず自宅のリスクを知り、避難先を決めておきましょう。",
            ])
        else:
            intro = r.choice([
                f"{t['name']}（{t['reading']}、{w}）は、洪水・津波・土砂災害の想定区域には入っていません。ただし、地震や火災、大雨による道路の冠水には備えが必要です。",
                f"{w}{t['name']}は、洪水・津波・高潮・土砂災害の想定区域外です。それでも地震と火災のおそれはあるため、避難先を確かめておきましょう。",
            ])
        g = {"tsunami": "津波：海に近い町です。強い揺れや津波警報のときは、すぐに高台か津波避難ビル（汐見区役所など）へ避難します。",
             "surge": "高潮：台風が近づいたときは、避難指示を待たずに、高齢者等避難の段階で早めに動きます。",
             "flood": f"洪水：{river.get(t['ward'], '川')}があふれるおそれがあります。レベル3（高齢者等避難）で、浸水しない高い場所へ向かいます。",
             "inland": "内水：大雨で下水道や水路があふれ、道路や低い土地が浸水することがあります。地下や半地下には近づかないでください。",
             "landslide": "土砂災害：崖や斜面の近くにお住まいの方は、レベル4までに安全な避難所へ避難します。"}
        lines = [g[x] for x in h]
        if t["ward"] == "7":
            lines.append("積雪：大雪のときは、早めに避難の準備をします。凍結防止剤は各区役所や町内会で配っています。")
        e = d.school_by_id[t["elem"]]
        j = d.school_by_id[e["junior"]]
        shelters = []
        for s in [e, j]:
            cautions = shelter_usage(d, d.town_by_id[s["town"]])
            note = "洪水・津波・土砂災害の区域外" if not cautions else cautions[0].replace("。", "")
            shelters.append(f"{link(s['name'], reg.slug('shelter', s['id']))}（{d.addr(s)}）：{note}")
        for c in d.centres:
            if c["town"] == t["id"]:
                shelters.append(f"{link(c['name'], reg.slug('shelter', c['id']))}（{d.addr(c)}）")
        wide = d.ward_by_no[t["ward"]]["wide_area"]
        extra = "津波のときの広域避難場所は高台です。" if "tsunami" in h else ("洪水のときは、広域避難場所の白鷺河川敷公園は使えません。" if t["ward"] == "5" and "flood" in h else "")
        prep = "".join(pick(r, ["家庭の備蓄は、最低3日分、できれば7日分を用意します。", "非常持ち出し袋に、飲料水、食料、常備薬、携帯ラジオ、懐中電灯、携帯トイレ、マスク、現金、保険証の写しを入れておきます。",
                                 "「みらい防災メール」に登録すると、避難情報が届きます。", "避難所は、ペットと一緒に避難できます。専用のスペースで、ケージと食料は持参してください。", "家族で、集合する場所と連絡の方法を決めておきます。",
                                 "高齢の方や障がいのある方は、避難のときに助けが必要な場合に備え、あらかじめ名簿に登録できます。"], 3))
        body = (f"{intro}\n\n## この町の災害リスク\n\n{bullets(lines) if lines else '地震と火災のときは、あわてず、まず身の安全を確保して避難所へ向かってください。'}\n\n## 近くの指定避難所\n\n{bullets(shelters)}\n\n"
                f"広域避難場所は{wide}です。{extra}警戒レベルと避難のタイミングは{link('警戒レベルと避難情報', 'evacuation-levels')}、危険区域を示した地図の入手方法は{link('地図の入手方法', 'hazard-map')}をご覧ください。\n\n## 日ごろの備え\n\n{prep}")
        yield reg.page("hazard-town", t["id"], t["ward"], title, body, r)


SERVICE_FACT = {
    "高齢者インフルエンザ": "高齢者のインフルエンザ（65歳以上、10月1日から翌年1月31日、自己負担1,500円。住民税非課税世帯は無料）",
    "高齢者の肺炎球菌": "高齢者の肺炎球菌（年度内に65歳になる方、1回、自己負担3,000円。住民税非課税世帯は無料）",
    "帯状疱疹": "帯状疱疹（65歳以上の対象の方、生ワクチン4,000円、不活化ワクチン1回10,000円で2回）",
    "新型コロナ（65歳以上）": "新型コロナ（65歳以上、10月から翌年3月、自己負担7,000円。住民税非課税世帯は無料）",
    "HPV": "HPV（小学校6年生から高校1年生相当の女子、無料・3回）",
    "B型肝炎": "B型肝炎（乳幼児の定期接種）", "ロタ": "ロタ（乳幼児の定期接種）", "5種混合": "5種混合（乳幼児の定期接種）", "小児用肺炎球菌": "小児用肺炎球菌（乳幼児の定期接種）",
    "BCG": "BCG（乳幼児の定期接種）", "MR（麻しん風しん）": "MR（麻しん風しん）（乳幼児の定期接種）", "水痘": "水痘（乳幼児の定期接種）", "日本脳炎": "日本脳炎（定期接種）", "おたふくかぜ": "おたふくかぜ（市独自の助成、1回3,000円の自己負担）",
    "みらい健康診査": "みらい健康診査（18歳から39歳、年1回、無料）", "大腸がん検診": "大腸がん検診（40歳以上、毎年、500円）", "肺がん検診": "肺がん検診（40歳以上、毎年、500円）",
    "胃がん検診（X線）": "胃がん検診（50歳以上、2年に1回、X線1,500円）", "子宮頸がん検診": "子宮頸がん検診（20歳以上、2年に1回、1,000円）", "乳がん検診（マンモグラフィ）": "乳がん検診（40歳以上、2年に1回、マンモグラフィ1,500円）",
    "妊婦健診": "妊婦健診（14回分の受診票で、検査項目に応じて助成）", "歯周病検診": "歯周病検診（40・50・60・70歳、500円）", "妊婦歯科健診": "妊婦歯科健診（無料・1回）",
}
VAC_LINK = {"高齢者インフルエンザ": ("高齢者のインフルエンザ予防接種", "vaccination-flu-elderly"), "高齢者の肺炎球菌": ("高齢者の肺炎球菌ワクチン", "vaccination-pneumococcal"),
            "帯状疱疹": ("帯状疱疹ワクチン", "vaccination-shingles"), "新型コロナ（65歳以上）": ("新型コロナワクチン", "vaccination-covid"), "HPV": ("HPVワクチン", "vaccination-hpv")}


def gen_clinic(d, reg):
    for c in d.clinics:
        r = R("clinic", c["id"])
        w = d.ward(c)
        vac = [v for v in c["vaccines"].split(";") if v]
        chk = [v for v in c["screenings"].split(";") if v]
        title = f"{c['name']}（{w}）の予防接種・健診の実施内容"
        what = "予防接種と健診" if vac and chk else ("予防接種" if vac else "健診")
        shown = ja_join([v.split("（")[0] for v in (vac + chk)[:3]])
        intro = r.choice([
            f"{c['name']}は、{d.addr(c)}にある{c['specialty']}の医療機関で、みらい市の予防接種・健診の協力医療機関です。{shown}などを実施しています。",
            f"{c['name']}（{d.addr(c)}）は、{c['specialty']}の協力医療機関です。市の{what}を実施しており、{shown}などを受けられます。",
            f"{d.addr(c)}の{c['name']}（{c['specialty']}）では、市の{what}を受けられます。実施している主なものは{shown}です。",
        ])
        parts = []
        if vac:
            parts.append("## 実施する予防接種\n\n" + bullets(SERVICE_FACT[v] for v in vac))
        if chk:
            parts.append("## 実施する健診・検診\n\n" + bullets(SERVICE_FACT[v] for v in chk))
        appt = r.choice(["予防接種・健診は、事前の予約が必要です。", "予約の方法は、医療機関の窓口で確認してください。"]) if c["by_appointment"] == "1" else "予防接種・健診は、予約がなくても受け付けますが、混み合う時間があります。"
        bring = ("予診票（母子健康手帳の交付時にまとめて配布されます）と母子健康手帳を持参してください。" if any(x in vac for x in ("5種混合", "MR（麻しん風しん）", "水痘")) else "保険証（またはマイナ保険証）と、市から届いた案内または予診票を持参してください。")
        links = [link(VAC_LINK[v][0], VAC_LINK[v][1]) for v in vac if v in VAC_LINK][:1] or ([link("乳幼児の予防接種", "vaccination-infant")] if any(x in vac for x in ("5種混合", "MR（麻しん風しん）")) else [])
        links += [link("がん検診の種類と自己負担額", "cancer-screening-list")] if any("がん" in x for x in chk) else []
        see = f"制度の説明は{ja_join(links[:2])}をご覧ください。" if links else ""
        out_of_hours = r.choice([f"診療時間外に急に具合が悪くなったときは、{link('休日夜間急病診療所', 'emergency-clinic')}を利用できます。", f"休診日や夜間の急な病気は、{link('休日夜間急病診療所', 'emergency-clinic')}が受け付けています。"])
        body = (f"{intro}\n\n" + "\n\n".join(parts) + f"\n\n## 診療時間と受診のしかた\n\n診療時間は{c['hours']}、休診日は{c['closed']}です。{appt}{bring}{see}{out_of_hours}\n\n## 受診の前に\n\n" + " ".join(pick(r, ["マイナ保険証（または保険証）とお薬手帳を持参すると、受付がスムーズです。", "体調がすぐれない日は、無理をせず、日を改めて受けてください。", "自己負担額は、市が決めた金額のとおりです。医療機関ごとに違う金額はありません。", "市の協力医療機関は、市内に160か所あります。", "予防接種や健診の対象になるかどうかは、案内の通知か、区の保健福祉センターで確認できます。"], 3)))
        yield reg.page("clinic", c["id"], c["ward"], title, body, r)


def gen_hokatsu(d, reg):
    by_h = {}
    for s in d.salons:
        by_h.setdefault(s["hokatsu"], []).append(s)
    for h in d.hokatsu:
        r = R("hokatsu", h["id"])
        w = d.ward(h)
        covers = [d.town_by_id[i]["name"] for i in h["covers"].split(";")]
        title = f"{h['name']}（{w}）の担当地域と相談できること"
        shown = ja_join(covers[:10]) + (f"など{len(covers)}の町" if len(covers) > 10 else "")
        intro = r.choice([
            f"{h['name']}は、{d.addr(h)}にある地域包括支援センターで、{shown}にお住まいの高齢者とその家族の相談を受け付けています。受付は平日の8時30分から17時15分です。",
            f"{h['name']}（{d.addr(h)}）の担当地域は、{shown}です。介護や暮らしの困りごとを、保健師・社会福祉士・主任ケアマネジャーが一緒に考えます。受付は平日8時30分から17時15分です。",
        ])
        topics = pick(r, ["介護保険の申請や、サービスの使い方の相談", "介護予防教室（運動・口腔・栄養）の申込", "認知症が心配なときの相談", "高齢者虐待が疑われるときの通報（通報者の秘密は守られます）", "ひとり暮らしの方の見守りや、暮らしの相談", "ご家族の介護の負担についての相談"], 4)
        sal = by_h.get(h["id"], [])
        near = "" if not sal else "このセンターの担当地域では、" + ja_join([link(s["name"], reg.slug("salon", s["id"])) for s in sal[:3]]) + "が開かれています。"
        body = (f"{intro}\n\n## 相談できること\n\n{bullets(topics)}\n\n## 担当地域のサロンと案内\n\n{near}地域包括支援センターは市内に42か所あります。引っ越しなどで担当地域が分からないときは、総合案内に問い合わせると、担当のセンターを案内します。"
                f"制度の説明は{link('地域包括支援センターとは', 'comprehensive-center')}、介護予防教室は{link('介護予防教室', 'prevention-class')}をご覧ください。")
        yield reg.page("hokatsu", h["id"], h["ward"], title, body, r)


def gen_salon(d, reg):
    for s in d.salons:
        r = R("salon", s["id"])
        w = d.ward(s)
        t = d.town_by_id[s["town"]]
        h = d.hokatsu_by_id[s["hokatsu"]]
        cont = s["contents"].split(";")
        title = f"{s['name']}（{w}・{t['name']}）の開催日と会場"
        intro = r.choice([
            f"{s['name']}は、{t['name']}で毎週{s['weekday']}曜日の{s['time']}に開かれる、高齢者の集いの場です。参加費は1回100円で、{ja_join(cont)}などを行います。",
            f"{s['name']}は、毎週{s['weekday']}曜日の{s['time']}に、{t['name']}の{s['place']}で開いています。参加費は1回100円で、内容は{ja_join(cont)}です。",
            f"{w}{t['name']}の{s['place']}で、毎週{s['weekday']}曜日の{s['time']}に開かれる「{s['name']}」です。1回100円で参加でき、{ja_join(cont)}を楽しめます。",
        ])
        facts = [f"開催日：毎週{s['weekday']}曜日（年末年始を除く）", f"時間：{s['time']}", f"会場：{t['name']}の{s['place']}", "参加費：1回100円", f"定員の目安：{s['capacity']}人"]
        body = (f"{intro}\n\n## 開催の概要\n\n{bullets(facts)}\n\n"
                f"## 参加するには\n\n市内にお住まいの高齢者であれば、申込なしで参加できます。はじめての方は、担当の{link(h['name'], reg.slug('hokatsu', h['id']))}に相談すると、様子を事前に聞けます。"
                f"台風や大雪のときは、安全のため休みになることがあります。介護予防の教室は{link('介護予防教室', 'prevention-class')}をご覧ください。\n\n"
                f"## 持ち物と服装\n\n" + r.choice(["動きやすい服装で、飲み物を持ってお越しください。体操がある日は、運動しやすい靴が向いています。", "飲み物とタオルを持参してください。会場の上履きは必要ありません。体調のすぐれない日は、無理をせず休んでください。", "特別な持ち物はありません。飲み物と、必要な方は常備薬をお持ちください。"])
                + "みらいいきいきサロンは、市内に120か所あります。")
        yield reg.page("salon", s["id"], s["ward"], title, body, r)


def gen_station(d, reg):
    by_line = {}
    for s in d.stations:
        by_line.setdefault(s["line"], []).append(s)
    bike = {b["station"]: b for b in d.bike_parking}
    for s in d.stations:
        r = R("station", s["id"])
        w = d.ward(s)
        t = d.town_by_id[s["town"]]
        seq = by_line[s["line"]]
        i = seq.index(s)
        prev = seq[i - 1] if i > 0 else None
        nxt = seq[i + 1] if i + 1 < len(seq) else None
        adj = ja_join([x["name"] for x in (prev, nxt) if x])
        title = f"{s['name']}（市営地下鉄{s['line']}・{w}）の周辺施設と駅前駐輪場"
        terminal = "（路線の終点です）" if (prev is None or nxt is None) else ""
        intro = r.choice([
            f"{s['name']}は、市営地下鉄{s['line']}の駅（駅番号{s['id']}）で、{d.addr(s)}にあります。隣の駅は{adj}です{terminal}。",
            f"{s['name']}（{d.addr(s)}）は、市営地下鉄{s['line']}の駅で、駅番号は{s['id']}です。隣は{adj}です{terminal}。",
        ])
        near = []
        for kind, row in d.in_town.get(s["town"], [])[:5]:
            slug = {"school": "school", "park": "park", "centre": "center", "nursery": "nursery", "library": "library"}[kind]
            near.append(link(row["name"], reg.slug(slug, row["id"])))
        facts = [f"出入口：{s['exits']}か所"] + [f + "。" for f in s["features"].split(";")]
        parking = f"駅前には{link(bike[s['id']]['name'], reg.slug('bikepark', bike[s['id']]['id']))}があります。" if s["id"] in bike else "この駅の近くに市営駐輪場がある場合は、交通政策課か公式サイトで確認できます。"
        fare = r.choice([
            "市営地下鉄の運賃は、初乗りが大人190円（2区間）からで、小児は半額です。ICカード「みらいパス」で、バスと地下鉄の乗り継ぎは60円引きになります。",
            "運賃は初乗り大人190円（2区間）から、小児は半額です。「みらいパス」を使うと、バスとの乗り継ぎで60円引きになります。障害者手帳をお持ちの方は、本人と介護者が半額です。",
        ])
        body = (f"{intro}\n\n## 駅の設備\n\n{bullets(facts)}\n\n## 駅の周辺\n\n"
                + (f"同じ{t['name']}にある主な施設は、{ja_join(near[:4])}です。" if near else f"駅は{w}の{t['name']}にあります。駅の周辺の公共施設は、各区役所の窓口や公式サイトで確認できます。")
                + f"{parking}\n\n## 運賃\n\n{fare}くわしくは{link('市営バス・市営地下鉄の運賃', 'bus-subway-fares')}をご覧ください。時刻表は、公式サイトと「みらいナビ」に掲載しています。乗車料金や路線の案内は、みらい市交通局のお客様案内でも受け付けています。")
        yield reg.page("station", s["id"], s["ward"], title, body, r)


def gen_bikepark(d, reg):
    for b in d.bike_parking:
        r = R("bike", b["id"])
        w = d.ward(b)
        st = d.station_by_id[b["station"]]
        title = f"{b['name']}（{w}）の利用案内"
        intro = r.choice([
            f"{b['name']}は、市営地下鉄{st['line']}の{st['name']}の駅前にある市営駐輪場です。収容台数は約{n(b['capacity'])}台で、{b['roof']}、利用できる時間は{b['hours']}です。",
            f"{w}の{b['name']}は、{st['name']}（市営地下鉄{st['line']}）のそばにあります。約{n(b['capacity'])}台が止められ、{b['roof']}で、{b['hours']}まで利用できます。",
        ])
        body = (f"{intro}\n\n## 料金\n\n- 定期利用：月額1,500円（学生は1,000円）\n- 一時利用：1日100円\n\n## 利用のしかた\n\n"
                f"定期利用は、申込書に住所、氏名、自転車の登録番号を書いて申し込み、利用料金を払うと許可証が交付されます。学生料金には学生証が必要です。一時利用は、空きがあれば許可証がなくても止められます。"
                f"くわしくは{link('市営駐輪場の利用', 'bicycle-parking')}をご覧ください。駅の案内は{link(st['name'] + 'の周辺施設', reg.slug('station', st['id']))}にあります。\n\n"
                f"空きがなく、順番待ちになることもあります。駐輪場の場所と空き状況は、交通政策課と公式サイトで確認できます。")
        yield reg.page("bikepark", b["id"], b["ward"], title, body, r)


def gen_housing(d, reg):
    for x in d.housing:
        r = R("housing", x["id"])
        w = d.ward(x)
        title = f"{x['name']}（{w}）の市営住宅の概要"
        intro = r.choice([
            f"{x['name']}は、{d.addr(x)}にある市営住宅で、{x['built']}年に建てられた{x['floors']}階建て、全{x['units']}戸の団地です。間取りは{x['layouts']}、家賃は月額{n(x['rent_min'])}円から{n(x['rent_max'])}円です。",
            f"{x['name']}（{d.addr(x)}）は、{x['built']}年築の市営住宅です。{x['floors']}階建てで全{x['units']}戸、間取りは{x['layouts']}、家賃は収入と広さにより月額{n(x['rent_min'])}円から{n(x['rent_max'])}円の範囲で決まります。",
            f"{w}にある{x['name']}は、{x['built']}年築、{x['floors']}階建て・全{x['units']}戸の市営住宅です。{x['layouts']}の住戸があり、家賃は月額{n(x['rent_min'])}円から{n(x['rent_max'])}円です。",
        ])
        facts = ["エレベーターがあります。" if x["elevator"] == "1" else "エレベーターはありません。階段で上り下りする住戸です。"]
        if x["barrier_free"] == "1":
            facts.append("高齢の方や車いすの方向けに、段差をなくした住戸があります。")
        facts += [f + "。" for f in x["features"].split(";")]
        body = (f"{intro}\n\n## 団地の様子\n\n{bullets(facts)}\n\n## 入居の申込\n\n募集は年4回（5月、8月、11月、2月）で、申込は募集月の1日から15日です。申込先は住宅政策課または区役所で、申込が多いときは抽選になります。保証人は不要です。"
                f"\n\n入居資格の目安は、収入が月額158,000円以下（60歳以上・障がい者世帯などは214,000円以下）で、市税の滞納がないことです。"
                f"くわしくは{link('市営住宅の入居申込', 'public-housing')}、家賃のしくみは{link('市営住宅の家賃', 'public-housing-rent')}をご覧ください。")
        yield reg.page("housing", x["id"], x["ward"], title, body, r)


# ---------------------------------------------------------------------------
# entry points
# ---------------------------------------------------------------------------
def generate(registry, bible_text=None):
    """Return the generated pages (a list of dicts) for the registered families."""
    bible_text = bible_text if bible_text is not None else BIBLE.read_text(encoding="utf-8")
    d = Data()
    reg = Reg(registry)
    sched = trash_schedule(bible_text)
    gens = [("trash-town", lambda: gen_trash_town(d, reg, sched)), ("district-town", lambda: gen_district_town(d, reg)), ("school", lambda: gen_school(d, reg)), ("club", lambda: gen_club(d, reg)),
            ("nursery", lambda: gen_nursery(d, reg)), ("childcare-misc", lambda: gen_childcare_misc(d, reg)), ("park", lambda: gen_park(d, reg)), ("center", lambda: gen_center(d, reg)),
            ("library", lambda: gen_library(d, reg)), ("farm", lambda: gen_farm(d, reg)), ("shelter", lambda: gen_shelter(d, reg)), ("welfare-shelter", lambda: gen_welfare_shelter(d, reg)),
            ("hazard-town", lambda: gen_hazard_town(d, reg)), ("clinic", lambda: gen_clinic(d, reg)), ("hokatsu", lambda: gen_hokatsu(d, reg)), ("salon", lambda: gen_salon(d, reg)),
            ("station", lambda: gen_station(d, reg)), ("bikepark", lambda: gen_bikepark(d, reg)), ("housing", lambda: gen_housing(d, reg))]
    pages = []
    for _, fn in gens:
        pages += list(fn())
    return pages, d


def load_registry(bible_text=None):
    """family key -> {prefix, category, contact: [keys], pages: int} from the BIBLE.md build:families table."""
    import build

    bible_text = bible_text if bible_text is not None else BIBLE.read_text(encoding="utf-8")
    return {r["key"]: dict(prefix=r["prefix"], category=r["category"], contact=[k for k in r["contact"].split(",") if k], pages=int(r["pages"]))
            for r in build._table_between(bible_text, "families")}


# ---------------------------------------------------------------------------
# consistency checks of the tables against BIBLE.md
# ---------------------------------------------------------------------------
WARD_NAMES = "中央区|汐見区|緑ヶ丘区|東雲区|白鷺区|若草区|星ヶ原区"


def check(d, bible_text, tables_rows):
    """Return a list of error strings. tables_rows: rows of the BIBLE.md build:tables table."""
    errs = []
    file_attr = {f"{name}.csv": getattr(d, name) for name in TABLES}
    for row in tables_rows:
        have = file_attr.get(row["file"])
        if have is None:
            errs.append(f"BIBLE.md build:tables lists {row['file']}, which gen_pages.py does not load")
        elif len(have) != int(row["rows"]):
            errs.append(f"data/{row['file']} has {len(have)} rows, BIBLE.md build:tables says {row['rows']}")
    # counts stated in BIBLE.md chapter 7 (each statement must exist exactly once)
    def stated(pattern, *, label):
        m = re.findall(pattern, bible_text)
        if len(m) != 1:
            errs.append(f"BIBLE.md: expected exactly one statement of {label} (pattern {pattern!r}), found {len(m)}")
            return None
        return tuple(int(x) for x in (m[0] if isinstance(m[0], tuple) else (m[0],)))

    es = [s for s in d.schools if s["level"] == "elementary"]
    js = [s for s in d.schools if s["level"] == "junior"]
    for pattern, label, have in (
        (r"市立小学校(\d+)校、中学校(\d+)校、高等学校", "elementary and junior high schools", (len(es), len(js))),
        (r"指定避難所（学校・公民館など）約(\d+)か所", "designated shelters (schools + centres)", (len(d.schools) + len(d.centres),)),
        (r"福祉避難所（高齢者施設等）(\d+)か所", "welfare shelters", (len(d.welfare_shelters),)),
        (r"地域包括支援センター\*\*（市内(\d+)か所", "community general support centres", (len(d.hokatsu),)),
        (r"「みらいいきいきサロン」（市内(\d+)か所", "ikiiki salons", (len(d.salons),)),
        (r"区の図書館(\d+)館 \+ 分館(\d+)館", "ward libraries and branches", (sum(1 for x in d.libraries if x["type"] == "区の図書館"), sum(1 for x in d.libraries if x["type"] == "分館"))),
        (r"駅周辺に(\d+)か所", "bicycle parks", (len(d.bike_parking),)),
        (r"市民農園\*\*：1区画約10平方メートル、年額6,000円。市内(\d+)か所", "citizen farms", (len(d.farms),)),
        (r"病児保育\*\*：市内(\d+)か所", "sick-child care rooms", (sum(1 for x in d.childcare_misc if x["kind"] == "byoji"),)),
        (r"市内(\d+)か所のテニスコート", "tennis court sites", (sum(1 for p in d.parks if int(p["tennis_courts"])),)),
    ):
        got = stated(pattern, label=label)
        if got is not None and got != have:
            errs.append(f"BIBLE.md states {label} = {got}, the tables have {have}")
    # references, wards and unique names
    wards = set(d.ward_by_no)
    for name in TABLES[1:]:
        rows = getattr(d, name)
        for r in rows:
            if "ward" in r and r["ward"] not in wards:
                errs.append(f"{name}.csv {r.get('id', r)}: unknown ward {r['ward']!r}")
            if "town" in r and r["town"] not in d.town_by_id:
                errs.append(f"{name}.csv {r['id']}: unknown town {r['town']!r}")
            if "town" in r and r["town"] in d.town_by_id and "ward" in r and d.town_by_id[r["town"]]["ward"] != r["ward"]:
                errs.append(f"{name}.csv {r['id']}: town {r['town']} is not in ward {r['ward']}")
            if "chome" in r and "town" in r and int(r["chome"]) > int(d.town_by_id[r["town"]]["chome"]):
                errs.append(f"{name}.csv {r['id']}: chome {r['chome']} exceeds the town's {d.town_by_id[r['town']]['chome']}")
        if rows and "name" in rows[0]:
            names = [r["name"] for r in rows]
            dup = sorted({x for x in names if names.count(x) > 1})
            if dup:
                errs.append(f"{name}.csv: duplicate names {dup}")
        ids = [r["id"] for r in rows if "id" in r]
        if len(ids) != len(set(ids)):
            errs.append(f"{name}.csv: duplicate ids")
    towns = d.towns
    if len({t["reading"] for t in towns}) != len(towns):
        errs.append("towns.csv: duplicate readings")
    shelter_names = [s["name"] for s in d.schools] + [c["name"] for c in d.centres]
    if len(shelter_names) != len(set(shelter_names)):
        errs.append("a school and a centre share a name (shelter names must be unique)")
    for t in towns:
        e = d.school_by_id.get(t["elem"])
        if not e or e["level"] != "elementary" or e["ward"] != t["ward"]:
            errs.append(f"towns.csv {t['id']}: elem {t['elem']!r} is not an elementary school of the ward")
        if t["elem2"]:
            e2 = d.school_by_id.get(t["elem2"])
            if not e2 or e2["level"] != "elementary" or e2["ward"] != t["ward"] or t["elem2"] == t["elem"] or not (1 <= int(t["split"]) < int(t["chome"])):
                errs.append(f"towns.csv {t['id']}: bad elem2/split")
        hs = [h for h in t["hazards"].split(";") if h]
        allowed = {"tsunami": {"2"}, "surge": {"2", "4"}, "flood": {"2", "5"}, "landslide": {"3", "7"}, "inland": set(wards)}
        for h in hs:
            if t["ward"] not in allowed.get(h, set()):
                errs.append(f"towns.csv {t['id']}: hazard {h} is not allowed in ward {t['ward']} (BIBLE.md 7.11)")
    for s in es:
        j = d.school_by_id.get(s["junior"])
        if not j or j["level"] != "junior" or j["ward"] != s["ward"]:
            errs.append(f"schools.csv {s['id']}: junior {s['junior']!r} is not a junior high school of the ward")
        if not d.zone[s["id"]]:
            errs.append(f"schools.csv {s['id']}: no town in the school district")
    for s in js:
        if not any(e["junior"] == s["id"] for e in es):
            errs.append(f"schools.csv {s['id']}: no elementary school feeds this junior high school")
    covered = [i for h in d.hokatsu for i in h["covers"].split(";")]
    if sorted(covered) != sorted(t["id"] for t in towns):
        errs.append("hokatsu.csv: the covered towns are not a partition of towns.csv")
    for h in d.hokatsu:
        if any(d.town_by_id[i]["ward"] != h["ward"] for i in h["covers"].split(";")):
            errs.append(f"hokatsu.csv {h['id']}: covers a town of another ward")
    if len({s["town"] for s in d.salons}) != len(d.salons):
        errs.append("salons.csv: two salons in one town")
    for s in d.salons:
        if s["hokatsu"] not in d.hokatsu_by_id:
            errs.append(f"salons.csv {s['id']}: unknown hokatsu")
    for x in d.nurseries:
        if x["partner"]:
            p = d.nursery_by_id.get(x["partner"])
            if x["type"] != "小規模保育事業" or not p or p["ward"] != x["ward"] or p["type"] == "小規模保育事業":
                errs.append(f"nurseries.csv {x['id']}: bad partner")
        if x["type"] == "小規模保育事業" and not 6 <= int(x["capacity"]) <= 19:
            errs.append(f"nurseries.csv {x['id']}: a small-scale nursery has 6-19 children")
    byoji = [x["ward"] for x in d.childcare_misc if x["kind"] == "byoji"]
    if len(byoji) != len(set(byoji)) or "7" in byoji:
        errs.append("childcare_misc.csv: sick-child care rooms must be one per ward, none in ward 7")
    if sorted(x["ward"] for x in d.childcare_misc if x["kind"] == "hiroba") != sorted(wards):
        errs.append("childcare_misc.csv: one Kids hiroba per ward")
    for no in wards:
        if not any(c["ward"] == no for c in d.centres):
            errs.append(f"centres.csv: ward {no} has no centre (BIBLE.md 7.12: at least one per ward)")
        if sum(1 for x in d.libraries if x["ward"] == no and x["type"] == "区の図書館") != 1:
            errs.append(f"libraries.csv: ward {no} needs exactly one ward library")
    # stations and bicycle parks (BIBLE.md 11.3, 7.13)
    lines = {}
    for s in d.stations:
        lines.setdefault(s["line"], []).append(s)
        if s["ward"] == "7":
            errs.append("stations.csv: no subway in ward 7")
    if sorted(len(v) for v in lines.values()) != [15, 15, 15]:
        errs.append("stations.csv: 3 lines x 15 stations")
    for b in d.bike_parking:
        st = d.station_by_id.get(b["station"])
        if not st or st["ward"] != b["ward"] or b["ward"] not in ("1", "2", "6"):
            errs.append(f"bike_parking.csv {b['id']}: must be at a station of ward 1, 2 or 6")
    # the places that BIBLE.md names: wards, offices, wide-area places, representative shelters
    for w in d.wards:
        if w["office"] not in bible_text:
            errs.append(f"wards.csv: office address of {w['name']} is not in BIBLE.md: {w['office']}")
        pk = [p for p in d.parks if p["name"] == w["wide_area"] and p["ward"] == w["no"]]
        if not pk:
            errs.append(f"parks.csv: wide-area place {w['wide_area']} of {w['name']} is missing")
    town_keys = {(t["ward"], t["name"]) for t in towns}
    ward_no = {w["name"]: w["no"] for w in d.wards}
    for ln in bible_text.splitlines():
        if "〒" not in ln:
            continue
        for wname, tname in re.findall(rf"({WARD_NAMES})([^\d\s（）、。|]+?)\d+(?:丁目|番)", ln):
            if (ward_no[wname], tname) not in town_keys:
                errs.append(f"towns.csv lacks {wname} {tname}, an address of BIBLE.md")
    rows711 = [ln for ln in bible_text.splitlines() if re.match(rf"^\| ({WARD_NAMES}) \| ", ln) and "（" in ln and "広域避難場所" not in ln and "丁目" in ln]
    seen = 0
    by_name = {s["name"]: s for s in d.schools}
    for ln in rows711:
        m = re.search(rf"\| ([^|（]+)（(({WARD_NAMES})\S+?\d+丁目)）", ln)
        if m:
            seen += 1
            s = by_name.get(m.group(1).strip())
            if not s or d.addr(s) != m.group(2):
                errs.append(f"schools.csv: representative shelter {m.group(1)} should be at {m.group(2)}, got {d.addr(s) if s else 'nothing'}")
    if seen != 7:
        errs.append(f"BIBLE.md 7.11: expected 7 representative shelters with an address, found {seen}")
    if not any(t["name"] == "潮見町" and "tsunami" in t["hazards"] for t in towns):
        errs.append("towns.csv: 潮見町 (the Shiomi ward office) must be in a tsunami area")
    return errs


# ---------------------------------------------------------------------------
# benchmark questions (entity / area disambiguating), expected pages derived from the tables
# ---------------------------------------------------------------------------
def bench_questions(d, pages):
    cat_of = {p["slug"]: p["cat"] for p in pages}
    by_family = {}
    for p in pages:
        by_family.setdefault(p["family"], {})[p["id"]] = p
    path = lambda p: f"ja/{p['cat']}/{p['slug']}"
    town = lambda name: next(t for t in d.towns if t["name"] == name)
    ward_no = lambda name: next(w["no"] for w in d.wards if w["name"] == name)
    sch = lambda name: next(s for s in d.schools if s["name"] == name)
    one = lambda fam, eid: [path(by_family[fam][eid])]
    qs = []

    def add(q, typ, expect, alt=()):
        qs.append({"id": f"sc-{typ[0]}{len(qs) + 1:02d}", "q": q, "lang": "ja", "type": typ, "expect": expect, "alt": list(alt)})

    # garbage collection days of one town (the answer depends on the ward)
    for name, typ, q in (("みどりが丘町", "keyword", "みどりが丘町のごみ収集日"), ("若草台", "keyword", "若草台 燃やせるごみ 収集日"), ("潮見町", "sentence", "潮見町では燃やせないごみは何曜日に出しますか"),
                         ("川端町", "sentence", "川端町のごみ収集日を教えてください"), ("曙町", "keyword", "曙町 ごみ 何曜日")):
        t = town(name)
        add(q, typ, one("trash-town", t["id"]), ["ja/waste/collection-days"])
    # school districts
    t = town("潮見町")
    e = d.school_by_id[t["elem"]]
    add("潮見町 小学校 学区", "keyword", one("district-town", t["id"]), ["ja/education/school-districts"])
    t = town("丘の上町")
    add("丘の上町の中学校はどこですか", "sentence", one("district-town", t["id"]), ["ja/education/school-districts"])
    add("若草台小学校の通学区域", "keyword", one("school", sch("若草台小学校")["id"]), ["ja/education/school-districts"] + [path(by_family["district-town"][x["id"]]) for x, _ in d.zone[sch("若草台小学校")["id"]]])
    add("みらい中央小学校 学童保育", "keyword", one("club", sch("みらい中央小学校")["id"]))
    # hazards and shelters
    t = town("丘の上町")
    add("丘の上町 災害リスク 避難先", "keyword", one("hazard-town", t["id"]), ["ja/safety/hazard-map", "ja/safety/shelter-list"])
    tsu = [path(by_family["hazard-town"][x["id"]]) for x in d.towns if x["ward"] == "2" and "tsunami" in x["hazards"]]
    add("汐見区 避難所 津波", "keyword", tsu, ["ja/safety/shelter-list"])
    flood = [path(by_family["hazard-town"][x["id"]]) for x in d.towns if x["ward"] == "5" and "flood" in x["hazards"]]
    add("白鷺区 洪水 どこに避難すればいい", "sentence", flood, ["ja/safety/shelter-list", "ja/safety/evacuation-levels"])
    slide = [path(by_family["hazard-town"][x["id"]]) for x in d.towns if x["ward"] == "7" and "landslide" in x["hazards"]]
    add("星ヶ原区 土砂災害 避難", "keyword", slide, ["ja/safety/evacuation-levels"])
    add("汐見小学校 指定避難所", "keyword", one("shelter", sch("汐見小学校")["id"]), ["ja/safety/shelter-list"])
    wel = [path(p) for p in by_family["welfare-shelter"].values() if p["ward"] == "6"]
    add("若草区の福祉避難所", "keyword", wel, ["ja/safety/welfare-shelter"])
    # nurseries and childcare
    nur6 = [path(p) for p in by_family["nursery"].values() if p["ward"] == "6"]
    add("若草区の保育所の延長保育は何時まで", "sentence", nur6, ["ja/childcare/daycare-extended"])
    f1 = next(x for x in d.nurseries if x["name"] == "若草第一保育所")
    add("若草第一保育所の定員", "keyword", one("nursery", f1["id"]))
    small = next(x for x in d.nurseries if x["type"] == "小規模保育事業" and x["ward"] == "3")
    add(f"{small['name']}は何歳まで預かってもらえますか", "sentence", one("nursery", small["id"]))
    byo = [path(p) for p in by_family["sickcare"].values() if p["ward"] == "6"]
    add("若草区 病児保育室", "keyword", byo, ["ja/childcare/sick-child-care"])
    # facilities
    add("白鷺河川敷公園 テニスコート 洪水", "keyword", one("park", next(x for x in d.parks if x["name"] == "白鷺河川敷公園")["id"]), ["ja/town/park-use"])
    c6 = next(x for x in d.centres if x["ward"] == "6" and x["hall200"] == "1")
    add(f"{c6['name']} ホール 貸室", "keyword", one("center", c6["id"]), ["ja/facility/community-room"])
    br = next(x for x in d.libraries if x["type"] == "分館" and x["ward"] == "6")
    add(f"{br['name']} 開館時間", "keyword", one("library", br["id"]), ["ja/facility/library-hours"])
    farm = [path(p) for p in by_family["farm"].values() if p["ward"] == "5"]
    add("白鷺区の市民農園", "keyword", farm, ["ja/facility/citizen-farm"])
    # health, elderly, town
    dental = [path(by_family["clinic"][x["id"]]) for x in d.clinics if x["ward"] == "6" and "歯周病検診" in x["screenings"]]
    add("若草区 歯周病検診 歯科", "keyword", dental)
    hpv = [path(by_family["clinic"][x["id"]]) for x in d.clinics if x["ward"] == "3" and "子宮頸がん検診" in x["screenings"]]
    add("緑ヶ丘区で子宮頸がん検診が受けられる病院", "sentence", hpv, ["ja/health/cancer-screening-list"])
    h3 = [path(p) for p in by_family["hokatsu"].values() if p["ward"] == "3"]
    add("緑ヶ丘区 地域包括支援センター", "keyword", h3, ["ja/elderly/comprehensive-center"])
    tw = town("若草台")
    hk = next(x for x in d.hokatsu if tw["id"] in x["covers"].split(";"))
    add("若草台に住む母の介護の相談はどこにすればいいですか", "sentence", one("hokatsu", hk["id"]), ["ja/elderly/comprehensive-center"])
    sal = next(x for x in d.salons if x["ward"] == "6")
    add(f"{sal['name']}", "keyword", one("salon", sal["id"]), ["ja/elderly/prevention-class"])
    st = next(x for x in d.stations if x["id"] in {b["station"] for b in d.bike_parking})
    bk = next(b for b in d.bike_parking if b["station"] == st["id"])
    add(f"{st['name']} 駐輪場", "keyword", one("station", st["id"]) + one("bikepark", bk["id"]), ["ja/town/bicycle-parking"])
    hs = next(x for x in d.housing if x["ward"] == "6")
    add(f"{hs['name']} 市営住宅 家賃", "keyword", one("housing", hs["id"]), ["ja/town/public-housing-rent"])
    add("みらいキッズひろば 若草", "keyword", one("kidsplaza", next(x for x in d.childcare_misc if x["kind"] == "hiroba" and x["ward"] == "6")["id"]))
    return qs


def write_bench():
    bible_text = BIBLE.read_text(encoding="utf-8")
    pages, d = generate(load_registry(bible_text), bible_text)
    out = SRC.parent / "bench" / "questions-scale.jsonl"
    qs = bench_questions(d, pages)
    for q in qs:
        assert q["expect"], q
    out.write_text("".join(json.dumps(q, ensure_ascii=False, separators=(",", ":")) + "\n" for q in qs), encoding="utf-8")
    print(f"wrote {len(qs)} questions to {out.relative_to(SRC.parent)}")


def summary(pages, registry):
    import collections

    c = collections.Counter(p["family"] for p in pages)
    lens = collections.defaultdict(list)
    for p in pages:
        lens[p["family"]].append(len(p["body"]))
    rows = [(k, v["category"], c.get(k, 0), v["pages"]) for k, v in registry.items()]
    return rows


def main():
    sys.dont_write_bytecode = True
    args = sys.argv[1:]
    bible_text = BIBLE.read_text(encoding="utf-8")
    registry = load_registry(bible_text)
    pages, d = generate(registry, bible_text)
    if "--summary" in args:
        for k, cat, got, want in summary(pages, registry):
            print(f"{k:16} {cat:10} {got:5} (registered {want})")
        print(f"{'TOTAL':16} {'':10} {len(pages):5}")
    elif "--show" in args:
        slug = args[args.index("--show") + 1]
        p = next((x for x in pages if x["slug"] == slug), None)
        if not p:
            sys.exit(f"no generated page {slug!r}")
        print(f"# {p['title']}\n(category {p['cat']}, contact {','.join(p['contact'])}, updated {p['updated']})\n\n{p['body']}")
    elif "--bench" in args:
        write_bench()
    elif "--check" in args:
        import build

        errs = check(d, bible_text, build._table_between(bible_text, "tables"))
        for e in errs:
            print("ERROR", e)
        print("OK" if not errs else f"{len(errs)} error(s)")
        sys.exit(1 if errs else 0)
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
