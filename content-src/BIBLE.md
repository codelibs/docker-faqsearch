# みらい市 シティ・バイブル（架空の自治体 設定集）

このファイルは、docker-faqsearch のデモサイト「みらい市（架空のデモサイト）」の全ページを書くときの**唯一の事実の出典**です。
ページを書く人（人間でもAIでも）は、ここに書かれた名称・電話番号・金額・日付・期限・窓口だけを使い、書かれていない数字を作らないでください。必要な事実が足りないときは、ページを書かずに「不足している事実」として報告します。

`content-src/build.py` は、このファイルの次の部分を機械的に読みます（表の書式を変えないこと）。

- `build:departments` の表（お問い合わせ先）
- `build:categories` の表（カテゴリ）
- 各カテゴリ見出し `### [ja:slug]` / `### [en:slug]` の下の番号付きスラッグ一覧（ページ計画）

---

## 0. 大前提

- みらい市は**完全に架空**の都市です。実在の市区町村・企業・人物・施設とは無関係です。実在の自治体サイトの文章を写してはいけません（一般的な制度の説明は自分の言葉で書く）。
- 電話番号は `000-0000-NNNN` 形式だけを使い、**この設定集にあるものに限ります**（build.py が設定集にない番号をエラーにします）。国の全国共通の短縮番号 `110` `119` `171` `188` `189` `#7119` `#8000` に限り、そのまま書いてかまいません。
- URL とメールアドレスは予約済みの `.example` ドメインだけを使います。公式サイトは `https://www.city.mirai.example/`、代表メールは `info@city.mirai.example`。ページ内のリンクは原則としてサイト内リンク（`/ja/...`）だけにします。
- 郵便番号は `〒000-00NN` の明らかなダミーだけを使います。
- 個人名・実在の企業名・実在の銀行名は書きません（「市内の金融機関」「コンビニエンスストア」のように一般名で書く）。市長・職員の個人名も書きません。
- 国の制度（児童手当、介護保険、国民年金など）は、実際の制度の仕組みに沿って書いてよいのですが、金額や日付は**この設定集に載っているもの**を使います。市独自の制度（補助金、手数料、窓口）は完全に架空です。
- 「現在」は令和8年度（2026年度）。ページの `updated` は 2026-04-01 から 2026-12-01 の間の日付にします。

---

## 1. みらい市の基本情報

| 項目 | 内容 |
|---|---|
| 正式名称 | みらい県みらい市（みらいし） |
| 位置づけ | 政令指定都市（架空）。県内最大の都市 |
| 人口 | 約82万人（令和8年4月1日現在・推計）、約37万世帯 |
| 面積 | 約612平方キロメートル（海岸、市街地、丘陵地、農地、山間部がある） |
| 市制施行 | 昭和28年（1953年）4月1日 |
| 政令指定都市移行 | 平成19年（2007年）4月1日 |
| 市の木・花 | ケヤキ・コスモス |
| 市役所本庁舎 | 〒000-0001 みらい県みらい市中央区未来町1丁目1番1号 |
| 代表電話 | 000-0000-0000 |
| 代表メール | info@city.mirai.example |
| 公式サイト | https://www.city.mirai.example/ |
| コールセンター | みらい市コールセンター 000-0000-0111（8時から21時、年中無休。12月29日から1月3日を除く） |
| 公式アプリ | 「みらいナビ」（ごみ分別・収集日、防災情報、手続き予約、子育て情報、通報機能） |
| 広報紙 | 「広報みらい」毎月1日発行。市内の全世帯に配布、各区役所・図書館・コンビニで入手可 |

### 1.1 7つの区

| 区 | 読み | 人口 | 面積 | 特色 | 区役所の所在地 | 区役所代表 |
|---|---|---|---|---|---|---|
| 中央区 | ちゅうおうく | 17.5万人 | 38平方キロメートル | 市役所本庁舎、商業・業務の中心 | 〒000-0002 中央区みらい通り3丁目2番5号 | 000-0000-2100 |
| 汐見区 | しおみく | 12.4万人 | 71平方キロメートル | 港と海岸、汐見埠頭、水産市場 | 〒000-0003 汐見区潮見町4丁目3番8号 | 000-0000-2200 |
| 緑ヶ丘区 | みどりがおかく | 13.8万人 | 96平方キロメートル | 丘陵地の住宅地、市営霊園 | 〒000-0004 緑ヶ丘区丘の上町1丁目6番2号 | 000-0000-2300 |
| 東雲区 | しののめく | 10.6万人 | 83平方キロメートル | 工業団地、クリーンセンター、スポーツセンター | 〒000-0005 東雲区曙町2丁目1番10号 | 000-0000-2400 |
| 白鷺区 | しらさぎく | 9.8万人 | 118平方キロメートル | みらい川流域、農地、動物公園 | 〒000-0006 白鷺区川端町5丁目7番3号 | 000-0000-2500 |
| 若草区 | わかくさく | 14.6万人 | 52平方キロメートル | 住宅地（ベッドタウン）、学校が多い | 〒000-0007 若草区若草台3丁目4番6号 | 000-0000-2600 |
| 星ヶ原区 | ほしがはらく | 3.3万人 | 154平方キロメートル | 山間部と高原、キャンプ場、積雪あり | 〒000-0008 星ヶ原区高原町1丁目2番1号 | 000-0000-2700 |

区の番号は 中央=1、汐見=2、緑ヶ丘=3、東雲=4、白鷺=5、若草=6、星ヶ原=7。区役所の課の電話は `000-0000-2N10`（区民課）、`2N20`（保険年金課）、`2N30`（福祉課）、`2N40`（子ども家庭課）、`2N50`（保健福祉センター）の規則です（N は区の番号。例：若草区の区民課は 000-0000-2610）。

### 1.2 開庁時間と窓口の共通ルール

- 本庁舎・区役所の窓口：平日（月曜から金曜）8時30分から17時15分。土曜・日曜・祝日・年末年始（12月29日から1月3日）は閉庁。
- **木曜延長窓口**：毎週木曜日は、全区役所の区民課・保険年金課と、本庁舎の市民税課・資産税課・納税課・国保年金課の窓口を19時まで延長（第3章の表の「木曜日は19時まで」の部署）。住民票・証明書の交付、国民健康保険・国民年金の届出、市税の納付相談ができる。
- **日曜窓口**：毎月第2・第4日曜日の9時から12時、**中央区役所の区民課のみ**。住民票・印鑑登録証明書・戸籍証明書の交付、マイナンバーカードの交付（予約制）、転入・転出・転居の届出ができる。国民健康保険や児童手当など、ほかの手続きはできない。
- **時間外窓口**：本庁舎の守衛室で婚姻届・出生届・死亡届などの戸籍の届出を24時間受け付ける（届書の預かりのみで、受理の確認は翌開庁日以降）。
- 混雑する時期：3月下旬から4月上旬（転入・転出）、年度末。混雑予測は「みらいナビ」と公式サイトで確認できる。
- 手続きの予約：「みらいナビ」または公式サイトの「窓口予約」。予約なしでも手続きできるが、マイナンバーカードの交付、おくやみ手続き、戸籍の広域交付は予約が望ましい（または必須。個別ページに従う）。

### 1.3 本人確認書類（共通）

- 1点で足りるもの：マイナンバーカード、運転免許証、パスポート、在留カード、特別永住者証明書、障害者手帳（顔写真付き）。
- 2点必要なもの（顔写真がない場合）：健康保険証または資格確認書、年金手帳、介護保険証、学生証、社員証など、氏名と住所または生年月日が分かるものを2点。
- 郵送・代理人の場合は、各ページの指示に従う。

### 1.4 主な手数料（共通・窓口）

| 手数料 | 金額 |
|---|---|
| 住民票の写し（1通） | 300円 |
| 住民票記載事項証明書 | 300円 |
| 印鑑登録証明書 | 300円 |
| 印鑑登録（登録手数料） | 無料 |
| 戸籍謄本・抄本 | 450円 |
| 除籍謄本・改製原戸籍謄本 | 750円 |
| 戸籍の附票の写し | 300円 |
| 身分証明書（本籍地の方） | 300円 |
| 独身証明書 | 300円 |
| 所得・課税（非課税）証明書 | 300円 |
| 納税証明書 | 300円 |
| 固定資産評価証明書 | 300円 |
| マイナンバーカードの初回交付 | 無料 |
| マイナンバーカードの再交付 | 800円 |
| 電子証明書の再発行 | 200円 |
| コンビニ交付（住民票・印鑑証明・戸籍の附票・課税証明） | 200円 |
| コンビニ交付（戸籍謄本・抄本） | 350円 |
| 公文書のコピー（白黒A3以下1枚） | 10円 |

コンビニ交付の利用時間は6時30分から23時（12月29日から1月3日を除く）。マイナンバーカードと、利用者証明用電子証明書の暗証番号（数字4桁）が必要。

### 1.5 手続き・届出期限の早見表

| 手続き | 期限・時期 |
|---|---|
| 転入届 | 引っ越した日から14日以内 |
| 転居届・世帯変更届 | 異動した日から14日以内 |
| 転出届 | 転出予定日の14日前から（オンライン可） |
| 出生届 | 生まれた日から14日以内 |
| 死亡届 | 死亡を知った日から7日以内 |
| 国民健康保険の加入・脱退 | 資格を得た・失った日から14日以内 |
| 児童手当の申請 | 出生・転入の翌日から15日以内（遅れると遡って受け取れない） |
| 住民税の申告 | 3月15日まで |
| 償却資産の申告 | 1月31日まで |
| マイナンバーカードの券面変更（住所・氏名） | 14日以内 |

---

## 2. 文体・書式ルール（全ライター共通）

### 2.1 ページの種類と書き方

- ページは **Q&Aページ**（疑問に答える）か **手続きページ**（やり方を説明する）のどちらかです。
- **タイトル（h1）は自然な疑問文か手続き名**にします。例：「粗大ごみはどうやって出しますか」「転入届の手続き」「保育料はいくらですか」。「について」「のご案内」だけのタイトルにしない。
- **最初の段落が答えそのもの**です。AI要約と検索結果の抜粋は最初の段落を使います。結論（できる・できない、いくら、いつまで、どこで）を最初の1〜3文で言い切り、そのあとで条件・手順・注意を足します。
- 数字は具体的に：金額（円）、期限（日・か月・年度）、時間（時分）、年齢、人数、枚数。「お早めに」「別途定める」のような曖昧な書き方をしない。
- 必要書類・持ち物は箇条書きにします。手順は番号付きリストにします。料金や区分は表（パイプ表）にしてよい。
- 長いページは `##` 見出しで区切る（見出しは「必要なもの」「手続きの流れ」「注意すること」など短い名詞句）。`###` は使うとしても控えめに。
- **ほかのページへのリンク**は、本文中に `[リンク文言](slug:ページのスラッグ)` と書きます（同じ言語内のスラッグ。build.py が正しいURLに直し、存在しないとエラーにします）。1ページに0〜3個まで。
- トーン：公的機関の公式サイトらしい、丁寧で平易な「です・ます」体。主語は「市」「窓口」「区役所」。「〜してください」「〜できます」「〜が必要です」。感嘆符、絵文字、くだけた表現は使わない。専門用語は初出で言い換える。
- 公式サイトのコピーをしない。一般的な制度は事実だけを自分の言葉で書く。実在の個人データ（実名、実在の電話番号、実在のURL）を入れない。

### 2.2 長さ

- 1ページは **400〜1500字**（build.py が「h1 + 本文 + お問い合わせ先ブロック」の可視テキスト長で検査する。お問い合わせ先ブロックは約100〜350字ある）。加えて、**本文だけで300字以上**書く。
- 目安は **500〜900字**。1000字を超えるのは、必要書類が多い手続きの長いページだけにします。
- 検索結果の「答え」は最初のチャンク（約1000字）に収まるのが理想です。答えの核心は必ず最初の段落に書く。後半に重要な結論を置かない。
- 1ページ1テーマ。複数の質問に答えるときは別ページに分け、必要なら `slug:` リンクで案内する。

### 2.3 お問い合わせ先

- **お問い合わせ先ブロックは build.py が自動で付けます**。本文に「お問い合わせ先」の見出しや電話番号の一覧を書かないでください（本文中で「000-0000-0111 に電話してください」のように文脈上必要な番号を書くのは可）。
- ブロックの担当課は、**第5章のページ計画の行末の `〔contact: …〕`**（なければ第4章の表のカテゴリ既定）で決まります。**フロントマターに `contact:` を書かないでください**（書くと計画と食い違って警告になります）。担当課を変える必要があれば、設定集の計画の行を直します。

### 2.4 フロントマターと本文の書式

```
---
title: 粗大ごみはどうやって出しますか
category: waste
lang: ja
updated: 2026-04-01
---
本文の最初の段落（答え）。

## 手続きの流れ

1. ...
2. ...
```

- ファイルの場所：`content-src/pages/<lang>/<category>/<slug>.md`（例：`content-src/pages/ja/waste/bulky-waste.md`）。スラッグは半角小文字・数字・ハイフンだけ。ファイル名がそのままURL（`/<lang>/<category>/<slug>.html`）になります。スラッグは言語ごとに全カテゴリで一意（日本語と英語では同じスラッグを使ってよい）。
- 使える書式：段落、`##` `###` 見出し、箇条書き（`- `）、番号付き（`1. `）、パイプ表、`**太字**`、`[文言](slug:...)`。HTMLは書かない。
- プレースホルダー（`TODO` `TBD` `XXX` `○○` `■`）を残さない。
- 電話番号は上記の `000-0000-NNNN` だけ。URLは `.example` ドメインだけ。

### 2.5 してはいけないこと

- 「みらい市の対象外トピック」（第6章）に答える内容を書く、または言及すること。
- 設定集にない金額・日付・施設名・窓口名・電話番号を作ること。
- 他のページと重複するテーマのページを作ること（第5章のスラッグ一覧が各ページの担当範囲）。
- 実在の自治体名、実在の法令の条文番号、実在の会社名を出すこと（「法令」「国の制度」までは可）。

---

## 3. お問い合わせ先（部署・施設）一覧

次の表が**お問い合わせ先の唯一の出典**です（`build.py` がブロックを生成します）。`-` は「なし」。電話欄が `@wards:NN` の行は、7区の区役所の `000-0000-2N` + `NN` の番号（N は区の番号）を並べて表示します。

標準の受付時間（ja）：「平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く）」。窓口の延長：区民課・保険年金課・納税課は「木曜日は19時まで」。

<!-- build:wards -->
| no | ja | en |
|---|---|---|
| 1 | 中央区 | Chuo Ward |
| 2 | 汐見区 | Shiomi Ward |
| 3 | 緑ヶ丘区 | Midorigaoka Ward |
| 4 | 東雲区 | Shinonome Ward |
| 5 | 白鷺区 | Shirasagi Ward |
| 6 | 若草区 | Wakakusa Ward |
| 7 | 星ヶ原区 | Hoshigahara Ward |
<!-- /build:wards -->

<!-- build:departments -->
| key | name_ja | name_en | tel | fax | email | address_ja | address_en | hours_ja | hours_en |
|---|---|---|---|---|---|---|---|---|---|
| main | みらい市役所（代表） | Mirai City Hall (main number) | 000-0000-0000 | 000-0000-0001 | info@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎 | 1-1-1 Miraicho, Chuo Ward (City Hall main building) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 (closed on weekends, public holidays and Dec 29-Jan 3) |
| callcenter | みらい市コールセンター | Mirai City Call Center | 000-0000-0111 | - | info@city.mirai.example | - | - | 8時から21時（年中無休。12月29日から1月3日を除く） | 8:00-21:00 every day (except Dec 29-Jan 3) |
| ward-kumin | 区役所 区民課（住民登録・戸籍・証明） | Ward Office, Resident Services Division | @wards:10 | - | - | お住まいの区の区役所（各区の所在地は区役所の所在地・電話番号一覧を参照） | Your ward office (see the ward office list for addresses) | 平日 8時30分から17時15分（木曜日は19時まで。土曜・日曜・祝日・年末年始を除く）。中央区役所のみ第2・第4日曜日の9時から12時も受付 | Weekdays 8:30-17:15 (until 19:00 on Thursdays). Chuo Ward Office also opens 9:00-12:00 on the 2nd and 4th Sundays |
| ward-hoken | 区役所 保険年金課（国民健康保険・国民年金・後期高齢者医療） | Ward Office, Insurance and Pension Division | @wards:20 | - | - | お住まいの区の区役所 | Your ward office | 平日 8時30分から17時15分（木曜日は19時まで。土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 (until 19:00 on Thursdays) |
| ward-fukushi | 区役所 福祉課（福祉・高齢者・介護・生活支援） | Ward Office, Welfare Division | @wards:30 | - | - | お住まいの区の区役所 | Your ward office | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| ward-kodomo | 区役所 子ども家庭課（子育て・児童手当・保育の申込） | Ward Office, Children and Family Division | @wards:40 | - | - | お住まいの区の区役所 | Your ward office | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| ward-center | 区 保健福祉センター（健診・相談・母子保健） | Ward Health and Welfare Center | @wards:50 | - | - | お住まいの区の保健福祉センター（区役所に併設） | Your ward Health and Welfare Center (in the ward office building) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| mynumber | マイナンバーカード予約センター | My Number Card Reservation Center | 000-0000-1130 | - | - | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎 | 1-1-1 Miraicho, Chuo Ward (City Hall) | 平日 9時から17時 | Weekdays 9:00-17:00 |
| okuyami | おくやみコーナー（本庁舎1階） | Bereavement Procedures Corner (City Hall, 1st floor) | 000-0000-1190 | - | - | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎1階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 1st floor) | 平日 9時から16時（要予約） | Weekdays 9:00-16:00 (reservation required) |
| koho | 広報広聴課 | Public Relations and Hearing Division | 000-0000-1010 | 000-0000-1011 | koho@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎3階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 3rd floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| somu | 総務課（情報公開・個人情報・議会事務） | General Affairs Division | 000-0000-1020 | 000-0000-1021 | somu@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎4階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 4th floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| shigen | 資源循環課（ごみ・リサイクル） | Resource Recycling Division | 000-0000-1101 | 000-0000-1102 | shigen@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎5階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 5th floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| sodai | 粗大ごみ受付センター | Bulky Waste Reception Center | 000-0000-1151 | - | - | - | - | 平日 8時30分から17時、土曜 9時から12時（インターネットは24時間）。日曜・祝日・年末年始は電話休止 | Weekdays 8:30-17:00, Saturdays 9:00-12:00 by phone (online 24 hours). Phone closed on Sundays, holidays and Dec 29-Jan 3 |
| cleancenter | みらいクリーンセンター | Mirai Clean Center | 000-0000-3001 | - | - | 〒000-0009 みらい市東雲区臨海町7番地1 | 7-1 Rinkaicho, Shinonome Ward | 直接搬入の受付：平日 8時30分から16時30分、第1・第3土曜日 8時30分から11時30分 | Drop-off: weekdays 8:30-16:30, 1st and 3rd Saturdays 8:30-11:30 |
| kankyo | 環境保全課（騒音・悪臭・環境補助金） | Environmental Conservation Division | 000-0000-1105 | - | kankyo@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎5階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 5th floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| shiminzei | 市民税課（個人市民税・法人市民税） | Municipal Tax Division (resident and corporate tax) | 000-0000-1201 | - | zei@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎2階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 2nd floor) | 平日 8時30分から17時15分（木曜日は19時まで。土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 (until 19:00 on Thursdays) |
| shisanzei | 資産税課（固定資産税・都市計画税・軽自動車税） | Property Tax Division | 000-0000-1202 | - | zei@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎2階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 2nd floor) | 平日 8時30分から17時15分（木曜日は19時まで。土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 (until 19:00 on Thursdays) |
| noze | 納税課（納付・納税相談・滞納） | Tax Collection Division | 000-0000-1203 | - | zei@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎2階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 2nd floor) | 平日 8時30分から17時15分（木曜日は19時まで。土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 (until 19:00 on Thursdays) |
| kokuho | 国保年金課（本庁） | National Health Insurance and Pension Division | 000-0000-1301 | - | kokuho@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎1階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 1st floor) | 平日 8時30分から17時15分（木曜日は19時まで。土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 (until 19:00 on Thursdays) |
| hokenjo | みらい市保健所 保健予防課 | Mirai City Public Health Center, Health Promotion Division | 000-0000-1801 | - | hokenjo@city.mirai.example | 〒000-0010 みらい市中央区健康町2丁目2番2号 | 2-2-2 Kenkocho, Chuo Ward | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| shokuhin | みらい市保健所 食品衛生課（飲食店・食品営業） | Public Health Center, Food Sanitation Division | 000-0000-1802 | - | hokenjo@city.mirai.example | 〒000-0010 みらい市中央区健康町2丁目2番2号 | 2-2-2 Kenkocho, Chuo Ward | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| kyukyu | みらい市休日夜間急病診療所 | Mirai City Holiday and Night Emergency Clinic | 000-0000-3011 | - | - | 〒000-0010 みらい市中央区健康町2丁目2番3号（保健所の隣） | 2-2-3 Kenkocho, Chuo Ward (next to the Public Health Center) | 夜間：毎日 20時から23時30分。日曜・祝日・年末年始：9時から17時（内科・小児科。歯科は日曜・祝日・年末年始の9時から17時） | Nights: every day 20:00-23:30. Sundays, holidays and Dec 29-Jan 3: 9:00-17:00 (internal medicine and pediatrics; dental on Sundays, holidays and Dec 29-Jan 3 9:00-17:00) |
| kosodate | 子育て支援課（本庁） | Child-rearing Support Division | 000-0000-1401 | - | kosodate@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎6階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 6th floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| hoiku | 保育課（保育所・認定こども園・学童保育） | Childcare Division | 000-0000-1402 | - | hoiku@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎6階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 6th floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| jisou | みらい市児童相談所 | Mirai City Child Guidance Center | 000-0000-1470 | - | - | 〒000-0011 みらい市中央区若葉町3丁目1番4号 | 3-1-4 Wakabacho, Chuo Ward | 平日 8時30分から17時15分。夜間・休日は緊急電話（189 に電話すると転送されます） | Weekdays 8:30-17:15. Outside these hours call 189 |
| gakumu | 学務課（就学・学校給食・就学援助） | School Affairs Division | 000-0000-1501 | - | gakumu@city.mirai.example | 〒000-0012 みらい市中央区学園町1丁目5番1号 教育委員会庁舎 | 1-5-1 Gakuencho, Chuo Ward (Board of Education building) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| kyoikusoudan | 教育相談センター | Education Counseling Center | 000-0000-1510 | - | - | 〒000-0012 みらい市中央区学園町1丁目5番1号 教育委員会庁舎2階 | 1-5-1 Gakuencho, Chuo Ward (Board of Education building, 2nd floor) | 平日 9時から17時 | Weekdays 9:00-17:00 |
| shogaigakushu | 生涯学習課 | Lifelong Learning Division | 000-0000-1520 | - | - | 〒000-0012 みらい市中央区学園町1丁目5番1号 教育委員会庁舎 | 1-5-1 Gakuencho, Chuo Ward (Board of Education building) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| sports | スポーツ振興課 | Sports Promotion Division | 000-0000-1530 | - | - | 〒000-0012 みらい市中央区学園町1丁目5番1号 教育委員会庁舎 | 1-5-1 Gakuencho, Chuo Ward (Board of Education building) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| shogai | 障がい福祉課（本庁） | Disability Welfare Division | 000-0000-1601 | - | shogai@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎7階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 7th floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| seikatsu | 生活支援課（生活保護・生活困窮者自立支援） | Livelihood Support Division | 000-0000-1602 | - | seikatsu@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎7階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 7th floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| koreifukushi | 高齢福祉課（本庁） | Senior Welfare Division | 000-0000-1701 | - | korei@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎7階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 7th floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| kaigo | 介護保険課（本庁） | Long-term Care Insurance Division | 000-0000-1702 | - | kaigo@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎7階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 7th floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| hokatsu | 地域包括支援センター（総合案内） | Community General Support Centers (general information) | 000-0000-1710 | - | - | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎7階（担当地域のセンターを案内します） | 1-1-1 Miraicho, Chuo Ward (City Hall, 7th floor); we will direct you to the center for your area | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| bosai | 防災課（危機管理室） | Disaster Prevention Division | 000-0000-1901 | 000-0000-1902 | bosai@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎8階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 8th floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| anzen | 市民安全課（防犯・交通安全） | Citizen Safety Division | 000-0000-1920 | - | anzen@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎8階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 8th floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| shobo | 消防局 総務課（火災予防・救命講習） | Fire Department, General Affairs | 000-0000-1910 | - | - | 〒000-0013 みらい市中央区防災町1丁目1番1号 | 1-1-1 Bosaicho, Chuo Ward | 平日 8時30分から17時15分（緊急時は 119） | Weekdays 8:30-17:15 (in an emergency call 119) |
| shohi | みらい市消費生活センター | Mirai City Consumer Affairs Center | 000-0000-1410 | - | shohi@city.mirai.example | 〒000-0002 みらい市中央区みらい通り3丁目1番2号 | 3-1-2 Mirai-dori, Chuo Ward | 平日 9時から16時30分（土曜・日曜・祝日・年末年始を除く） | Weekdays 9:00-16:30 |
| juutaku | 住宅政策課（市営住宅・住宅補助） | Housing Policy Division | 000-0000-2101 | - | juutaku@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎9階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 9th floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| doro | 道路管理課（道路・公園） | Road Management Division | 000-0000-2102 | - | doro@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎9階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 9th floor) | 平日 8時30分から17時15分。道路の緊急通報（陥没・倒木・冠水）は 000-0000-1620（24時間） | Weekdays 8:30-17:15. Road emergencies (potholes, fallen trees, flooding): 000-0000-1620, 24 hours |
| keikaku | 都市計画課・建築指導課 | Urban Planning and Building Guidance Division | 000-0000-2103 | - | toshi@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎9階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 9th floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| kotsu | 交通政策課 | Transport Policy Division | 000-0000-2105 | - | kotsu@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎9階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 9th floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| kotsukyoku | みらい市交通局（市営バス・市営地下鉄お客様案内） | Mirai City Transportation Bureau | 000-0000-3600 | - | - | 〒000-0014 みらい市中央区駅前町1丁目1番1号 | 1-1-1 Ekimaecho, Chuo Ward | 毎日 7時から21時 | Every day 7:00-21:00 |
| suido | 上下水道局 お客さまセンター | Waterworks and Sewerage Bureau Customer Center | 000-0000-3800 | - | suido@city.mirai.example | 〒000-0015 みらい市中央区水道町4丁目4番4号 | 4-4-4 Suidocho, Chuo Ward | 平日 8時30分から19時、土曜 9時から17時（日曜・祝日・年末年始を除く）。断水・漏水の緊急は24時間 | Weekdays 8:30-19:00, Saturdays 9:00-17:00 (closed Sundays, holidays and Dec 29-Jan 3). Water emergencies: 24 hours |
| sangyo | 産業振興課（中小企業支援・補助金・農業） | Industry Promotion Division | 000-0000-2201 | - | sangyo@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎10階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 10th floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| keiyaku | 契約課（入札・契約） | Contracts Division | 000-0000-2202 | - | keiyaku@city.mirai.example | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎10階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 10th floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| nogyo | 農業委員会事務局 | Agricultural Committee Office | 000-0000-2203 | - | - | 〒000-0006 みらい市白鷺区川端町5丁目7番3号 白鷺区役所内 | 5-7-3 Kawabatacho, Shirasagi Ward (in the Shirasagi Ward Office) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| kanko | 観光振興課 | Tourism Promotion Division | 000-0000-2204 | - | - | 〒000-0001 みらい市中央区未来町1丁目1番1号 本庁舎10階 | 1-1-1 Miraicho, Chuo Ward (City Hall, 10th floor) | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
| startup | みらいスタートアップ窓口（産業振興センター） | Mirai Startup Desk (Industry Promotion Center) | 000-0000-2210 | - | startup@city.mirai.example | 〒000-0003 みらい市汐見区潮見町1丁目2番1号 産業振興センター | 1-2-1 Shiomicho, Shiomi Ward (Industry Promotion Center) | 平日 9時から17時（要予約） | Weekdays 9:00-17:00 (reservation required) |
| library | みらい市立中央図書館 | Mirai City Central Library | 000-0000-3201 | - | - | 〒000-0016 みらい市中央区未来町3丁目4番1号 | 3-4-1 Miraicho, Chuo Ward | 火曜から金曜 9時30分から20時、土曜・日曜・祝日 9時30分から18時。月曜（祝日の場合は翌平日）・第4木曜日・年末年始は休館 | Tue-Fri 9:30-20:00; Sat, Sun and holidays 9:30-18:00. Closed Mondays (next weekday if a holiday), 4th Thursdays and Dec 29-Jan 3 |
| hall | みらい市民文化ホール | Mirai Civic Cultural Hall | 000-0000-3401 | - | - | 〒000-0017 みらい市中央区未来町2丁目6番1号 | 2-6-1 Miraicho, Chuo Ward | 毎日 9時から21時30分（第3月曜日・年末年始は休館） | Every day 9:00-21:30 (closed on the 3rd Monday and Dec 29-Jan 3) |
| sportscenter | みらい総合スポーツセンター | Mirai Sports Center | 000-0000-3301 | - | - | 〒000-0018 みらい市東雲区緑町1丁目1番1号 | 1-1-1 Midoricho, Shinonome Ward | 毎日 9時から21時30分（日曜・祝日は17時まで。第2月曜日・年末年始は休館） | Every day 9:00-21:30 (until 17:00 on Sundays and holidays; closed on the 2nd Monday and Dec 29-Jan 3) |
| zoo | みらい市動物公園 | Mirai City Zoo | 000-0000-3501 | - | - | 〒000-0019 みらい市白鷺区動物園通り1番地 | 1 Dobutsuen-dori, Shirasagi Ward | 9時30分から16時30分（入園は16時まで。月曜（祝日の場合は翌平日）・年末年始は休園） | 9:30-16:30 (last entry 16:00; closed Mondays (next weekday if a holiday) and Dec 29-Jan 3) |
| kagaku | みらい未来科学館 | Mirai Science Museum | 000-0000-3502 | - | - | 〒000-0020 みらい市汐見区科学町2丁目1番1号 | 2-1-1 Kagakucho, Shiomi Ward | 9時30分から17時（月曜（祝日の場合は翌平日）・年末年始は休館） | 9:30-17:00 (closed Mondays (next weekday if a holiday) and Dec 29-Jan 3) |
| museum | みらい市美術館 | Mirai City Art Museum | 000-0000-3503 | - | - | 〒000-0021 みらい市中央区文化町1丁目3番1号 | 1-3-1 Bunkacho, Chuo Ward | 9時30分から17時（月曜（祝日の場合は翌平日）・年末年始は休館） | 9:30-17:00 (closed Mondays (next weekday if a holiday) and Dec 29-Jan 3) |
| camp | 星ヶ原高原キャンプ場 | Hoshigahara Highland Campground | 000-0000-3601 | - | - | 〒000-0022 みらい市星ヶ原区高原町1990番地 | 1990 Kogencho, Hoshigahara Ward | 4月第2土曜日から11月30日まで営業。受付 9時から17時 | Open from the 2nd Saturday of April to November 30; reception 9:00-17:00 |
| saijo | みらい斎場 | Mirai Funeral Hall (crematorium) | 000-0000-3701 | - | - | 〒000-0023 みらい市緑ヶ丘区丘の上町8丁目1番1号 | 8-1-1 Okanoue-cho, Midorigaoka Ward | 9時から17時（友引の日と年末年始を除く） | 9:00-17:00 (closed on tomobiki days and Dec 29-Jan 3) |
| reien | みらい公園墓地管理事務所 | Mirai Park Cemetery Office | 000-0000-3702 | - | - | 〒000-0024 みらい市緑ヶ丘区丘の上町9丁目1番1号 | 9-1-1 Okanoue-cho, Midorigaoka Ward | 平日 9時から16時 | Weekdays 9:00-16:00 |
| kokusai | みらい国際交流センター（外国人相談窓口） | Mirai International Exchange Center (consultation desk for foreign residents) | 000-0000-3901 | - | kokusai@city.mirai.example | 〒000-0002 みらい市中央区みらい通り2丁目2番2号 | 2-2-2 Mirai-dori, Chuo Ward | 火曜から日曜 9時から17時（月曜・祝日・年末年始を除く）。やさしい日本語・英語・中国語・韓国語・ベトナム語・ポルトガル語で相談できます | Tue-Sun 9:00-17:00 (closed Mondays, holidays and Dec 29-Jan 3). Consultation in plain Japanese, English, Chinese, Korean, Vietnamese and Portuguese |
| shakyo | みらい市社会福祉協議会 | Mirai City Council of Social Welfare | 000-0000-3951 | - | - | 〒000-0025 みらい市中央区福祉町1丁目1番1号 | 1-1-1 Fukushicho, Chuo Ward | 平日 8時30分から17時15分（土曜・日曜・祝日・年末年始を除く） | Weekdays 8:30-17:15 |
<!-- /build:departments -->

### 3.1 市営バス・地下鉄などの案内先
乗車料金・路線のご案内は「みらい市交通局」（kotsukyoku）。路線計画・補助は「交通政策課」（kotsu）。

---

## 4. カテゴリ（ラベル）

URLは `/ja/<category>/<slug>.html`、`/en/<category>/<slug>.html`。カテゴリのスラッグが検索画面のラベル値（`fields.label=<slug>`）になります。「既定の担当課」は、フロントマターに `contact:` がないページのお問い合わせ先です。

<!-- build:categories -->
| key | name_ja | name_en | contact | desc_ja | desc_en |
|---|---|---|---|---|---|
| waste | ごみ・リサイクル | Garbage and Recycling | shigen | ごみの分け方、収集日、粗大ごみ、リサイクル | How to sort garbage, collection days, bulky waste and recycling |
| resident | 住民登録・証明・市役所案内 | Residency, Certificates and City Hall | ward-kumin | 住民票、印鑑登録、マイナンバーカード、窓口案内、市政情報 | Resident registration, certificates, My Number Card, office guide |
| lifeevent | 結婚・出産・引越し・おくやみ | Life Events | ward-kumin | 届出、引越しの手続き、お亡くなりになったときの手続き | Marriage, births, moving and bereavement procedures |
| tax | 税金・納付 | Taxes and Payments | noze | 市民税、固定資産税、軽自動車税、納付方法、証明書 | Municipal taxes, how to pay, and tax certificates |
| insurance | 国民健康保険・年金 | Health Insurance and Pension | ward-hoken | 国民健康保険、後期高齢者医療、国民年金、医療費の助成 | National health insurance, pension and medical expense subsidies |
| childcare | 子育て・保育 | Childcare and Child Support | ward-kodomo | 妊娠・出産、児童手当、保育所、学童保育、ひとり親支援 | Pregnancy, child allowance, daycare, after-school care |
| education | 教育・学校 | Education and Schools | gakumu | 入学、転校、就学援助、給食、教育相談、奨学金 | School enrollment, transfers, school lunch and counseling |
| welfare | 福祉・障がい・生活支援 | Welfare and Livelihood Support | ward-fukushi | 障害者手帳、障害福祉サービス、生活保護、生活困窮者支援 | Disability welfare, public assistance and livelihood support |
| elderly | 高齢者・介護 | Seniors and Long-term Care | koreifukushi | 介護保険、要介護認定、高齢者サービス、認知症 | Long-term care insurance, senior services and dementia support |
| health | 健康・医療 | Health and Medical Care | hokenjo | 予防接種、健診、がん検診、休日夜間診療、保健所 | Vaccinations, checkups, emergency clinics and public health |
| safety | 防災・防犯・消費生活 | Disaster Prevention, Safety and Consumer Affairs | bosai | 避難所、ハザードマップ、防犯、消費生活相談、交通安全 | Shelters, hazard maps, crime prevention and consumer consultation |
| facility | 施設・文化・スポーツ | Facilities, Culture and Sports | callcenter | 図書館、スポーツセンター、市民ホール、公園施設、イベント | Libraries, sports facilities, halls, parks and events |
| town | 住まい・環境・上下水道・交通 | Housing, Environment, Water and Transport | callcenter | 市営住宅、空き家、水道、道路、バス・地下鉄 | Housing, water supply, roads, buses and subways |
| business | 事業者・産業・入札 | Business and Procurement | sangyo | 創業、補助金、入札参加資格、営業許可、農業 | Starting a business, subsidies, bidding and licenses |
<!-- /build:categories -->

---

## 5. ページ計画（日本語）

各カテゴリの番号付きリストが**そのカテゴリのページの全部**です（スラッグ ― 仮タイトル。行末の `〔contact: 課のキー〕` は、そのページのお問い合わせ先で、build.py が自動で使います。書かれていないページはカテゴリの既定の担当課です）。仮タイトルは話題の指定であり、実際のタイトルは自然な疑問文・手続き名に整えてよい（スラッグは変えない）。リストにない話題のページは作らない。リストにあるのに他のカテゴリの話題と重なる場合は、このリストの担当カテゴリで書き、ほかからは `slug:` リンクで案内する。

### [ja:waste] ごみ・リサイクル

1. `how-to-sort-garbage` ― ごみの分別方法の基本
2. `collection-days` ― 自分の地区のごみ収集日の調べ方
3. `burnable-garbage` ― 燃やせるごみに出せるもの
4. `non-burnable-garbage` ― 燃やせないごみの出し方
5. `plastic-packaging` ― プラスチック製容器包装の出し方
6. `cans-bottles-pet` ― 缶・びん・ペットボトルの出し方
7. `paper-cloth` ― 古紙・古布の出し方
8. `hazardous-garbage` ― 乾電池・蛍光管など有害ごみの出し方
9. `lithium-batteries` ― モバイルバッテリー・充電式電池の捨て方
10. `designated-bags` ― ごみ指定袋の種類と値段
11. `bag-sales-shops` ― ごみ指定袋の買える場所
12. `free-bags-diapers` ― 紙おむつ用のごみ袋の無料交付
13. `bulky-waste` ― 粗大ごみの申し込みと出し方 〔contact: sodai〕
14. `bulky-waste-fees` ― 粗大ごみの品目別手数料 〔contact: sodai〕
15. `home-appliance-recycling` ― 家電4品目の処分方法
16. `small-appliance-box` ― 小型家電の回収ボックス
17. `spray-cans-lighters` ― スプレー缶・ライターの捨て方
18. `garden-waste` ― 剪定枝・草・落ち葉の出し方
19. `moving-garbage` ― 引っ越しで出る大量のごみ
20. `direct-delivery` ― クリーンセンターへの直接搬入 〔contact: cleancenter〕
21. `new-year-collection` ― 年末年始のごみ収集
22. `illegal-dumping` ― 不法投棄を見つけたとき
23. `garbage-app` ― ごみ分別アプリ「みらいナビ」
24. `compost-subsidy` ― 生ごみ処理機の購入補助
25. `business-waste` ― 事業所のごみの出し方・搬入・産業廃棄物（business には同じ話題のページを置かない） 〔contact: shigen,cleancenter〕
26. `missed-collection` ― ごみが収集されなかったとき 〔contact: callcenter〕

### [ja:resident] 住民登録・証明・市役所案内

1. `ward-offices` ― 区役所の所在地・電話番号一覧 〔contact: main〕
2. `office-hours` ― 市役所・区役所の開庁時間（木曜延長・日曜窓口） 〔contact: callcenter〕
3. `online-reservation` ― 窓口予約と混雑予測 〔contact: callcenter〕
4. `city-hall-access` ― 市役所本庁舎へのアクセス・駐車場 〔contact: main〕
5. `resident-record` ― 住民票の写しの取り方
6. `resident-record-proxy` ― 代理人・郵送で住民票を請求する方法
7. `convenience-certificate` ― コンビニで証明書を取る方法
8. `seal-registration` ― 印鑑登録の手続き
9. `seal-certificate` ― 印鑑登録証明書の取り方
10. `seal-lost` ― 印鑑登録証を紛失したとき・廃止するとき
11. `family-register` ― 戸籍謄本・抄本の取り方
12. `family-register-wide` ― 本籍地以外で戸籍を取る（広域交付）
13. `family-register-attachment` ― 戸籍の附票の写し
14. `identity-certificate` ― 身分証明書・独身証明書
15. `mynumber-apply` ― マイナンバーカードの申請方法
16. `mynumber-receive` ― マイナンバーカードの受け取り方 〔contact: mynumber,ward-kumin〕
17. `mynumber-reissue` ― マイナンバーカードの紛失・再交付
18. `mynumber-pin` ― 暗証番号を忘れたとき・ロックされたとき
19. `mynumber-renewal` ― カード・電子証明書の更新時期
20. `mynumber-name-address-change` ― マイナンバーカードの券面（住所・氏名）の更新の手続きだけ（そのほかの氏名変更の手続きは lifeevent の `name-change`）
21. `health-insurance-card-mynumber` ― マイナンバーカードを保険証として使うための利用登録のしかたと使い方（資格確認書・再交付は insurance の `health-card-replacement`） 〔contact: ward-hoken〕
22. `domestic-violence-measures` ― DV等被害者の住民票の閲覧制限（支援措置）
23. `info-disclosure` ― 公文書の公開請求 〔contact: somu〕
24. `personal-info-disclosure` ― 自分の個人情報の開示請求 〔contact: somu〕
25. `public-comment` ― パブリックコメント（意見募集） 〔contact: koho〕
26. `citizen-voice` ― 市への意見・提案の送り方 〔contact: koho〕

### [ja:lifeevent] 結婚・出産・引越し・おくやみ

1. `moving-in` ― 転入届の手続き
2. `moving-out` ― 転出届の手続き
3. `moving-within-city` ― 市内で引っ越したとき（転居届）
4. `household-change` ― 世帯主変更・世帯変更届
5. `online-moving` ― 引越しワンストップ（オンライン手続き）
6. `moving-checklist` ― 引越しで必要な市役所の手続き一覧
7. `marriage-registration` ― 婚姻届の出し方
8. `marriage-commemorative` ― みらい市オリジナル婚姻届
9. `marriage-support` ― 結婚新生活支援補助金 〔contact: juutaku〕
10. `divorce-registration` ― 離婚届の出し方
11. `birth-registration` ― 出生届の出し方
12. `name-change` ― 氏名が変わったときに必要な市役所の手続きの全体像（マイナンバーカードの券面更新の詳細は resident の `mynumber-name-address-change`）
13. `death-registration` ― 死亡届の出し方
14. `funeral-hall` ― みらい斎場の利用料金と申込 〔contact: saijo〕
15. `bereavement-procedures` ― おくやみ手続き（おくやみコーナー） 〔contact: okuyami〕
16. `bereavement-checklist` ― 家族が亡くなったあとの市への届出一覧 〔contact: okuyami〕
17. `cemetery-application` ― 市営霊園（公園墓地）の使用申込 〔contact: reien〕
18. `coming-of-age` ― 成人式の日時と会場 〔contact: shogaigakushu〕

### [ja:tax] 税金・納付

1. `tax-types` ― 市税の種類と納期（令和8年度）
2. `resident-tax-overview` ― 個人の市民税・県民税とは 〔contact: shiminzei〕
3. `resident-tax-rate` ― 市民税・県民税の税額のしくみ 〔contact: shiminzei〕
4. `resident-tax-exempt` ― 住民税が非課税になる収入の目安 〔contact: shiminzei〕
5. `resident-tax-declaration` ― 住民税の申告（3月15日まで） 〔contact: shiminzei〕
6. `resident-tax-payment-methods` ― 住民税の納め方（特別徴収・普通徴収） 〔contact: shiminzei〕
7. `income-certificate` ― 所得・課税証明書の取り方 〔contact: shiminzei,ward-kumin〕
8. `property-tax-overview` ― 固定資産税・都市計画税とは 〔contact: shisanzei〕
9. `property-tax-reduction` ― 住宅用地・新築住宅の軽減 〔contact: shisanzei〕
10. `property-tax-certificate` ― 固定資産評価証明書・名寄帳 〔contact: shisanzei〕
11. `property-tax-demolition` ― 家屋を取り壊したときの届出 〔contact: shisanzei〕
12. `property-tax-inheritance` ― 相続した土地・建物の固定資産税の納税者 〔contact: shisanzei〕
13. `vehicle-tax` ― 軽自動車税（種別割）の税額と納期 〔contact: shisanzei〕
14. `vehicle-tax-scrap` ― 原付・小型特殊自動車の廃車・名義変更 〔contact: shisanzei〕
15. `corporate-tax` ― 法人市民税の申告と納付 〔contact: shiminzei〕
16. `depreciable-assets` ― 償却資産の申告 〔contact: shisanzei〕
17. `how-to-pay` ― 市税の納付方法の一覧
18. `bank-transfer` ― 口座振替の申込
19. `smartphone-credit-payment` ― スマートフォン決済・クレジットカード納付
20. `payment-certificate` ― 納税証明書の取り方
21. `overdue-notice` ― 納期限を過ぎたとき（督促・延滞金）
22. `payment-consultation` ― 納税相談・分割納付
23. `tax-reduction` ― 市税の減免・納税の猶予（失業・疾病・生活困窮など。災害は safety の `disaster-reduction`）
24. `furusato-donation` ― ふるさと納税（みらい市への寄附） 〔contact: shiminzei〕

### [ja:insurance] 国民健康保険・年金

1. `nhi-enrollment` ― 国民健康保険の加入手続き
2. `nhi-withdrawal` ― 国民健康保険をやめるとき（脱退）
3. `nhi-premium` ― 国民健康保険料の計算のしくみ
4. `nhi-reduction` ― 国民健康保険料の軽減（7割・5割・2割）
5. `nhi-payment` ― 国民健康保険料の納期と納め方
6. `nhi-unemployed` ― 退職・失業したときの保険料の減額
7. `health-card-replacement` ― 国保の資格確認書・紛失や破損の再交付・保険証の種類（カードの利用登録は resident の `health-insurance-card-mynumber`）
8. `high-cost-medical` ― 高額療養費の自己負担限度額
9. `limit-certificate` ― 限度額適用認定証
10. `childbirth-lump-sum` ― 出産育児一時金
11. `funeral-benefit` ― 葬祭費
12. `treatment-reimbursement` ― 療養費（コルセット・はり・きゅうなど）
13. `late-elderly-medical` ― 後期高齢者医療制度
14. `late-elderly-burden` ― 後期高齢者の窓口負担（1割・2割・3割）
15. `pension-enrollment` ― 国民年金の加入手続き
16. `pension-premium` ― 国民年金保険料（令和8年度）
17. `pension-exemption` ― 国民年金保険料の免除・納付猶予
18. `pension-student` ― 学生納付特例
19. `pension-maternity` ― 産前産後期間の保険料免除
20. `medical-subsidy-list` ― 医療費助成制度の一覧
21. `checkup-nhi` ― 国保の特定健診・人間ドック助成

### [ja:childcare] 子育て・保育

1. `pregnancy-notification` ― 妊娠届と母子健康手帳 〔contact: ward-center〕
2. `pregnancy-checkup-subsidy` ― 妊婦健診・産婦健診の助成 〔contact: ward-center〕
3. `pregnancy-benefit` ― 妊婦のための支援給付金 〔contact: ward-center〕
4. `postpartum-care` ― 産後ケア事業（宿泊・通所・訪問） 〔contact: ward-center〕
5. `newborn-visit` ― 赤ちゃん訪問（乳児家庭全戸訪問） 〔contact: ward-center〕
6. `infant-checkups` ― 乳幼児健診の時期と場所 〔contact: ward-center〕
7. `child-allowance` ― 児童手当の金額と申請
8. `child-medical-subsidy` ― 子ども医療費助成
9. `daycare-types` ― 保育所・認定こども園・小規模保育の違い 〔contact: hoiku〕
10. `daycare-application` ― 保育所の利用申込と必要書類 〔contact: ward-kodomo,hoiku〕
11. `daycare-selection` ― 保育所の入所選考（利用調整）のしくみ 〔contact: hoiku〕
12. `daycare-fees` ― 保育料の階層と金額 〔contact: hoiku〕
13. `daycare-free-education` ― 幼児教育・保育の無償化 〔contact: hoiku〕
14. `daycare-extended` ― 延長保育・一時預かり 〔contact: hoiku〕
15. `sick-child-care` ― 病児保育の利用方法 〔contact: hoiku〕
16. `unlicensed-daycare` ― 認可外保育施設の利用料補助 〔contact: hoiku〕
17. `after-school-club` ― 学童保育（放課後児童クラブ）の申込 〔contact: hoiku〕
18. `after-school-fees` ― 学童保育の利用料と減免 〔contact: hoiku〕
19. `family-support` ― ファミリー・サポート・センター
20. `short-stay` ― 子育て短期支援（ショートステイ）
21. `single-parent-allowance` ― 児童扶養手当
22. `single-parent-support` ― ひとり親家庭への支援
23. `single-parent-medical` ― ひとり親家庭の医療費助成
24. `child-consultation` ― 子育て・虐待の相談窓口 〔contact: ward-kodomo,jisou〕

### [ja:education] 教育・学校

1. `school-districts` ― 小中学校の通学区域の調べ方
2. `school-health-check-new` ― 就学時健康診断
3. `elementary-enrollment` ― 小学校入学の手続きと時期
4. `junior-high-enrollment` ― 中学校入学の手続き
5. `school-transfer` ― 転校の手続き
6. `out-of-district` ― 区域外就学・学校選択の申請
7. `school-aid` ― 就学援助制度の対象と申請
8. `school-aid-items` ― 就学援助で受けられる費目と金額
9. `school-lunch-fees` ― 学校給食費
10. `school-lunch-allergy` ― 給食のアレルギー対応
11. `school-tablet` ― 学校の1人1台端末
12. `school-absence-infection` ― 感染症による出席停止
13. `truancy-support` ― 不登校のときの相談・支援 〔contact: kyoikusoudan〕
14. `free-school-subsidy` ― フリースクール等の利用料補助 〔contact: kyoikusoudan〕
15. `special-needs-consultation` ― 就学相談・特別支援教育
16. `scholarship` ― みらい市奨学金（貸与型）
17. `lifelong-college` ― みらい市民カレッジ（生涯学習講座） 〔contact: shogaigakushu〕

### [ja:welfare] 福祉・障がい・生活支援

1. `disability-certificate-physical` ― 身体障害者手帳の申請 〔contact: ward-fukushi,shogai〕
2. `disability-certificate-intellectual` ― 療育手帳の申請 〔contact: ward-fukushi,shogai〕
3. `disability-certificate-mental` ― 精神障害者保健福祉手帳の申請 〔contact: ward-fukushi,shogai〕
4. `disability-benefits` ― 障害福祉サービスを使うまでの流れ 〔contact: ward-fukushi,shogai〕
5. `disability-user-fee` ― 障害福祉サービスの利用者負担 〔contact: ward-fukushi,shogai〕
6. `disability-support-classification` ― 障害支援区分の認定 〔contact: ward-fukushi,shogai〕
7. `heavy-disability-medical` ― 重度心身障がい者の医療費助成 〔contact: ward-fukushi,shogai〕
8. `independent-medical` ― 自立支援医療（精神通院・更生・育成） 〔contact: ward-fukushi,shogai〕
9. `disability-allowance` ― 特別障害者手当・障害児福祉手当 〔contact: ward-fukushi,shogai〕
10. `special-child-allowance` ― 特別児童扶養手当 〔contact: ward-fukushi,shogai〕
11. `welfare-taxi` ― 福祉タクシー券 〔contact: ward-fukushi,shogai〕
12. `assistive-devices` ― 補装具・日常生活用具の給付 〔contact: ward-fukushi,shogai〕
13. `sign-interpreter` ― 手話通訳・要約筆記の派遣 〔contact: ward-fukushi,shogai〕
14. `disability-employment` ― 障がい者の就労支援 〔contact: ward-fukushi,shogai〕
15. `livelihood-consultation` ― くらしサポート相談窓口（生活困窮者自立支援） 〔contact: ward-fukushi,seikatsu〕
16. `housing-security-benefit` ― 住居確保給付金 〔contact: ward-fukushi,seikatsu〕
17. `emergency-loan` ― 緊急小口資金・総合支援資金（社協） 〔contact: shakyo〕
18. `learning-support` ― 子どもの学習・生活支援事業 〔contact: ward-fukushi,seikatsu〕
19. `public-assistance-apply` ― 生活保護の申請 〔contact: ward-fukushi,seikatsu〕
20. `public-assistance-conditions` ― 生活保護を受けられる条件 〔contact: ward-fukushi,seikatsu〕
21. `adult-guardianship` ― 成年後見制度と成年後見支援センター 〔contact: shakyo〕

### [ja:elderly] 高齢者・介護

1. `long-term-care-apply` ― 要介護認定の申請 〔contact: ward-fukushi,kaigo〕
2. `long-term-care-flow` ― 認定の結果が出るまでの流れ 〔contact: kaigo〕
3. `long-term-care-levels` ― 要支援・要介護の区分と支給限度額 〔contact: kaigo〕
4. `long-term-care-fee` ― 介護サービスの利用者負担（1〜3割） 〔contact: kaigo〕
5. `long-term-care-premium` ― 介護保険料（令和6〜8年度） 〔contact: kaigo〕
6. `high-cost-care` ― 高額介護サービス費 〔contact: kaigo〕
7. `facility-meal-fee` ― 施設の食費・居住費の負担軽減 〔contact: kaigo〕
8. `home-modification` ― 住宅改修費の支給 〔contact: kaigo〕
9. `welfare-equipment` ― 福祉用具の購入・貸与 〔contact: kaigo〕
10. `comprehensive-center` ― 地域包括支援センターとは・一覧 〔contact: hokatsu〕
11. `prevention-class` ― 介護予防教室・いきいきサロン 〔contact: hokatsu〕
12. `meal-delivery` ― 高齢者の配食サービス
13. `emergency-alert` ― 緊急通報システムの貸与
14. `nursing-home-apply` ― 特別養護老人ホームの入所申込
15. `dementia-support` ― 認知症の相談窓口と支援 〔contact: hokatsu〕
16. `dementia-watch` ― 認知症の見守り（SOSネットワーク・QRシール） 〔contact: hokatsu〕
17. `silver-pass` ― みらいシルバーパス
18. `senior-celebration` ― 敬老祝い・長寿祝金
19. `family-caregiver` ― 家族介護者の支援・相談 〔contact: hokatsu〕
20. `elderly-abuse` ― 高齢者虐待の通報 〔contact: hokatsu,koreifukushi〕

### [ja:health] 健康・医療

1. `vaccination-infant` ― 乳幼児の定期予防接種 〔contact: ward-center〕
2. `vaccination-hpv` ― 子宮頸がん予防（HPV）ワクチン 〔contact: ward-center〕
3. `vaccination-flu-elderly` ― 高齢者のインフルエンザ予防接種 〔contact: ward-center〕
4. `vaccination-pneumococcal` ― 高齢者の肺炎球菌ワクチン 〔contact: ward-center〕
5. `vaccination-shingles` ― 帯状疱疹ワクチンの助成 〔contact: ward-center〕
6. `vaccination-covid` ― 新型コロナワクチン（高齢者） 〔contact: ward-center〕
7. `cancer-screening-list` ― がん検診の種類と自己負担額
8. `cancer-screening-apply` ― がん検診の申込と受診方法
9. `health-checkup-young` ― 18〜39歳の健康診査 〔contact: ward-center〕
10. `emergency-clinic` ― 休日夜間急病診療所 〔contact: kyukyu〕
11. `emergency-consultation` ― 救急車を呼ぶ前の相談（#7119・#8000）
12. `health-consultation` ― 保健師による健康相談 〔contact: ward-center〕
13. `mental-health` ― こころの健康相談
14. `dog-registration` ― 犬の登録と狂犬病予防注射
15. `heatstroke-shelter` ― 熱中症予防とクーリングシェルター
16. `incurable-disease-subsidy` ― 指定難病の医療費助成 〔contact: ward-center〕

### [ja:safety] 防災・防犯・消費生活

1. `shelter-list` ― 避難所の場所と種類
2. `shelter-how-to` ― 避難所での過ごし方・持ち物
3. `evacuation-levels` ― 警戒レベルと避難情報
4. `hazard-map` ― ハザードマップの入手方法
5. `disaster-mail` ― みらい防災メールの登録
6. `emergency-supplies` ― 家庭で備えておく防災用品
7. `furniture-fixing-subsidy` ― 家具転倒防止器具の取付助成 〔contact: keikaku〕
8. `earthquake-diagnosis` ― 耐震診断・耐震改修の補助 〔contact: keikaku〕
9. `block-wall-removal` ― ブロック塀の撤去補助 〔contact: keikaku〕
10. `vulnerable-evacuation` ― 避難行動要支援者名簿・個別避難計画 〔contact: ward-fukushi,bosai〕
11. `welfare-shelter` ― 福祉避難所 〔contact: ward-fukushi,bosai〕
12. `disaster-certificate` ― 罹災証明書の申請 〔contact: ward-kumin,bosai〕
13. `disaster-reduction` ― 災害にあったときの市税・保険料等の減免と罹災証明書の使い方（そのほかの理由は tax の `tax-reduction`） 〔contact: shiminzei,bosai〕
14. `self-defense-org` ― 自主防災組織の結成・活動補助
15. `fire-alarm` ― 住宅用火災警報器の設置義務 〔contact: shobo〕
16. `first-aid-course` ― 救命講習の受け方 〔contact: shobo〕
17. `crime-camera-subsidy` ― 防犯カメラ設置の補助 〔contact: anzen〕
18. `fraud-prevention` ― 特殊詐欺対策（通話録音機の無料貸出） 〔contact: anzen〕
19. `consumer-consultation` ― 消費生活相談の窓口 〔contact: shohi〕
20. `cooling-off` ― クーリング・オフのしくみ 〔contact: shohi〕
21. `bicycle-rules` ― 自転車のルールと保険加入・ヘルメット補助 〔contact: anzen〕
22. `abandoned-bicycles` ― 放置自転車に撤去された 〔contact: anzen〕

### [ja:facility] 施設・文化・スポーツ

1. `library-card` ― 図書館の利用カードを作る 〔contact: library〕
2. `library-loan` ― 図書館の貸出冊数と期間 〔contact: library〕
3. `library-hours` ― 図書館の開館時間・休館日 〔contact: library〕
4. `e-library` ― 電子図書館の使い方 〔contact: library〕
5. `facility-reservation` ― 公共施設予約システムの使い方 〔contact: shogaigakushu〕
6. `reservation-cancel` ― 施設予約の取消・変更と使用料の還付 〔contact: shogaigakushu〕
7. `fee-reduction-facility` ― 施設使用料の減免 〔contact: shogaigakushu〕
8. `sports-center-fees` ― 総合スポーツセンターの利用料金 〔contact: sportscenter〕
9. `swimming-pool` ― 市営プールの利用方法 〔contact: sportscenter〕
10. `school-ground-open` ― 学校体育館・校庭の開放 〔contact: sports〕
11. `civic-hall` ― みらい市民文化ホールの使用料と予約 〔contact: hall〕
12. `community-room` ― 区民センター・市民センターの貸室 〔contact: shogaigakushu〕
13. `zoo-admission` ― 動物公園の入園料と開園時間 〔contact: zoo〕
14. `science-museum` ― 未来科学館の入館料とプラネタリウム 〔contact: kagaku〕
15. `art-museum` ― 美術館の観覧料 〔contact: museum〕
16. `camp-ground` ― 星ヶ原高原キャンプ場の予約 〔contact: camp〕
17. `citizen-farm` ― 市民農園の申込 〔contact: sangyo〕
18. `summer-festival` ― みらい夏祭りと花火大会 〔contact: kanko〕
19. `city-marathon` ― みらい市民マラソンの申込 〔contact: sports〕
20. `events-calendar` ― 市のイベント情報の探し方 〔contact: koho〕

### [ja:town] 住まい・環境・上下水道・交通

1. `water-start-stop` ― 水道の使用開始・中止の手続き 〔contact: suido〕
2. `water-rates` ― 水道料金・下水道使用料のしくみ 〔contact: suido〕
3. `water-payment` ― 水道料金の支払方法 〔contact: suido〕
4. `water-leak` ― 水漏れ・漏水したときの減免 〔contact: suido〕
5. `water-outage` ― 断水・水が濁るとき 〔contact: suido〕
6. `sewer-connection` ― 下水道への接続・水洗化の補助 〔contact: suido〕
7. `septic-tank-subsidy` ― 浄化槽設置の補助 〔contact: kankyo〕
8. `road-damage-report` ― 道路の穴・街灯の故障の通報 〔contact: doro〕
9. `road-occupation` ― 道路の使用・占用許可 〔contact: doro〕
10. `snow-removal` ― 除雪と凍結防止剤（星ヶ原区ほか） 〔contact: doro〕
11. `park-use` ― 公園の利用ルール 〔contact: doro〕
12. `public-housing` ― 市営住宅の入居申込 〔contact: juutaku〕
13. `public-housing-rent` ― 市営住宅の家賃 〔contact: juutaku〕
14. `vacant-house-bank` ― 空き家バンク 〔contact: juutaku〕
15. `vacant-house-demolition` ― 空き家の解体補助 〔contact: juutaku〕
16. `housing-renovation` ― 住宅リフォーム補助 〔contact: juutaku〕
17. `solar-subsidy` ― 太陽光発電・蓄電池の設置補助 〔contact: kankyo〕
18. `noise-odor` ― 騒音・悪臭の相談 〔contact: kankyo〕
19. `bus-subway-fares` ― 市営バス・市営地下鉄の運賃 〔contact: kotsukyoku〕
20. `community-bus` ― みらい巡回バス 〔contact: kotsu〕
21. `bicycle-parking` ― 市営駐輪場の利用 〔contact: kotsu〕
22. `building-permit` ― 建築の相談窓口・用途地域の確認 〔contact: keikaku〕

### [ja:business] 事業者・産業・入札

1. `startup-support` ― 創業の相談と補助金
2. `startup-desk` ― みらいスタートアップ窓口 〔contact: startup〕
3. `sme-loan` ― 中小企業の制度融資
4. `trade-show-subsidy` ― 展示会出展・販路開拓の補助
5. `bidding-qualification` ― 入札参加資格の申請 〔contact: keiyaku〕
6. `bidding-qualification-renewal` ― 入札参加資格の有効期間と変更届 〔contact: keiyaku〕
7. `electronic-bidding` ― 電子入札システムの利用登録 〔contact: keiyaku〕
8. `bidding-results` ― 入札結果・予定価格の公表 〔contact: keiyaku〕
9. `small-contracts` ― 少額の契約（随意契約）の基準 〔contact: keiyaku〕
10. `restaurant-license` ― 飲食店営業許可の申請 〔contact: shokuhin〕
11. `food-business-notification` ― 食品営業の届出 〔contact: shokuhin〕
12. `farmland-transfer` ― 農地の売買・貸借の許可 〔contact: nogyo〕
13. `new-farmer-support` ― 新規就農者への支援 〔contact: nogyo〕
14. `tourism-support` ― 観光事業者向けの支援・観光協会 〔contact: kanko〕
15. `employment-consultation` ― 市の仕事相談コーナー

---

## 6. 対象外のトピック（NO_ANSWER のデモ用・書かない）

次の話題は、**市の窓口では扱わない／サイトに載せない**ことにして、**一切ページにしません**。ほかのページの本文でも、これらに答える内容、手続き方法、金額、窓口を**書かない**でください（「〜は警察署へ」のような案内も書かない）。本人確認書類としての「運転免許証」「パスポート」、国保の軽減の書類名としての「雇用保険受給資格者証」のように、書類名として出てくるのは差し支えありません。質問されたら「サイトに答えがない」状態にするのが目的です。

| 区分 | 対象外の話題 |
|---|---|
| 近い話題（取り違えやすい） | 運転免許の更新・住所変更・返納の手続き |
| 近い話題 | パスポートの申請・受取・手数料 |
| 近い話題 | 所得税の確定申告・e-Tax・税務署での手続き（住民税の申告は対象） |
| 近い話題 | 年金の受給額の試算・老齢年金の請求・年金記録の確認（国民年金の加入・保険料・免除は対象） |
| 近い話題 | 普通自動車・軽四輪の車検・登録・廃車（原付等の軽自動車税の廃車申告は対象） |
| 近い話題 | 他の市区町村のごみ収集日・手続き |
| 近い話題 | ハローワークの求人紹介・失業給付の手続きと金額 |
| 近い話題 | 県立高校の入試・県営住宅の入居 |
| 近い話題 | 民間賃貸住宅の家賃・敷金トラブルの個別の判断 |
| 近い話題 | 相続登記・遺言書の書き方・相続の法的な結論 |
| 無関係 | 病気の診断・薬の選び方・個別の治療方針 |
| 無関係 | 民間のバス・電車・飛行機の時刻表・予約 |
| 無関係 | 天気予報・料理のレシピ・スポーツの試合結果・ホテルの予約 |
| 無関係 | 市長・職員の私的な情報 |

---

## 7. カテゴリ別の設定事実（金額・日付・窓口）

ここにない数字は作らないこと。国の制度は実際の仕組みに沿っていますが、数字はすべてこの設定集の値が正です。

### 7.1 ごみ・リサイクル（waste）

担当：資源循環課（shigen）、粗大ごみは粗大ごみ受付センター（sodai）、搬入はみらいクリーンセンター（cleancenter）。

**分別と収集頻度**（収集は午前8時30分までに指定の集積所へ。祝日も通常どおり収集）

| 区分 | 主なもの | 出し方 | 頻度 |
|---|---|---|---|
| 燃やせるごみ | 生ごみ、紙くず、汚れた紙、木くず、草・落ち葉、紙おむつ（汚物は取り除く） | 黄緑色の指定袋 | 週2回 |
| プラスチック製容器包装 | プラマークのあるトレー・袋・ボトル・カップ類（軽くすすぐ） | 中身の見える透明・半透明の袋（指定袋ではない・無料） | 週1回 |
| 燃やせないごみ | 金属類、ガラス、陶磁器、小型の電化製品以外の割れ物、ゴム・革製品 | 青色の指定袋（刃物は紙で包み「キケン」と書く） | 月2回 |
| 缶・びん・ペットボトル | 飲料・食品の空き缶、びん、ペットボトル（キャップとラベルは外す） | 透明・半透明の袋（色別に分けなくてよい） | 月2回 |
| 古紙・古布 | 新聞、雑誌、段ボール、紙パック、雑がみ、古着・古布（ひもで十字にしばる） | ひも・紙袋。古布は透明袋、雨の日は出さない | 月2回 |
| 有害ごみ | 乾電池、蛍光管、水銀体温計、ライター（使い切る） | 燃やせないごみの第1回目の収集日に、透明袋で別に出す | 月1回 |
| 粗大ごみ | 一辺が50センチメートルを超える家具・寝具など | 申込制・有料 | 随時 |

**収集曜日**（区ごと）

| 区 | 燃やせるごみ | プラスチック製容器包装 | 燃やせないごみ | 缶・びん・ペットボトル | 古紙・古布 |
|---|---|---|---|---|---|
| 中央区 | 月・木 | 水 | 第1・第3火 | 第2・第4火 | 第1・第3金 |
| 汐見区 | 火・金 | 木 | 第1・第3水 | 第2・第4水 | 第2・第4月 |
| 緑ヶ丘区 | 月・木 | 火 | 第1・第3水 | 第2・第4水 | 第1・第3金 |
| 東雲区 | 火・金 | 水 | 第1・第3木 | 第2・第4木 | 第2・第4月 |
| 白鷺区 | 水・土 | 月 | 第1・第3火 | 第2・第4火 | 第1・第3木 |
| 若草区 | 月・木 | 金 | 第1・第3水 | 第2・第4水 | 第2・第4火 |
| 星ヶ原区 | 火・金 | 水 | 第1・第3月 | 第2・第4月 | 第1・第3水 |

- 調べ方：「みらいナビ」で住所を登録、または公式サイトの「収集日カレンダー」（町名で検索）。紙のカレンダーは「広報みらい」の3月号に挟み込み、各区役所・クリーンセンターで配布。
- 年末年始：12月30日まで通常収集。12月31日から1月3日は休み。収集再開は1月4日から。
- 台風・大雪などで収集を中止するときは、午前7時までに公式サイトと「みらいナビ」で知らせる。

**指定袋**（燃やせるごみ用が黄緑、燃やせないごみ用が青。10枚入り1組の値段）

| 容量 | 10枚1組の価格 |
|---|---|
| 5リットル | 90円 |
| 10リットル | 180円 |
| 20リットル | 360円 |
| 30リットル | 540円 |
| 45リットル | 810円 |

- 取扱店：市内のスーパー、ドラッグストア、コンビニエンスストアなど約1,300店（「指定袋取扱店」のステッカーが目印）。
- 無料交付：満3歳になるまでの乳幼児がいる世帯は年度ごとに燃やせるごみ用の20リットル袋を50枚、在宅で要介護3以上の方がいる世帯（紙おむつ使用）も年度ごとに50枚。申請先は区役所の子ども家庭課（乳幼児）・福祉課（要介護）。
- 取り残し：分別が違うと赤い「収集できません」シールを貼って残す。分別し直して次の収集日に出す。収集漏れの連絡は収集日の17時までにコールセンター（000-0000-0111）。当日または翌日に再収集する。

**粗大ごみ**：申込は粗大ごみ受付センター（000-0000-1151）または公式サイト・みらいナビ（24時間）。申込から収集まで約2週間（3月・4月は約3週間）。手数料は「粗大ごみ処理券」をコンビニエンスストアなどで買い、品物に貼って収集日の朝8時30分までに、申込時に指定した自宅前などの場所へ。1回の申込は10点まで。

| 手数料 | 品目の例 |
|---|---|
| 400円 | 掃除機、扇風機、折りたたみ椅子、スーツケース（小）、ゴルフバッグ |
| 800円 | 自転車、電気ストーブ、敷布団、カーペット（2畳まで）、机（幅100センチメートル未満） |
| 1,200円 | 本棚、たんす（幅90センチメートル未満）、1人掛けソファ、机（幅150センチメートル未満） |
| 2,000円 | 2人掛けソファ、大型のたんす、食器棚、ベッドフレーム（シングル） |
| 3,000円 | 3人掛けソファ、大型の机、ベッドフレーム（ダブル） |

**そのほか**

- 家電4品目（エアコン、テレビ、冷蔵庫・冷凍庫、洗濯機・衣類乾燥機）：市は収集しない。購入した店または買い替える店に引き取りを依頼（リサイクル料金と運搬料金が必要）。買った店が分からない場合は、市が案内する指定引取場所へ自分で持ち込む。
- 小型家電（縦30センチメートル、横15センチメートル以下で投入口に入るもの）：区役所・図書館・スポーツセンター・主な家電量販店に置いた回収ボックスへ。パソコンはメーカー回収（回収ボックス不可）。
- スプレー缶・カセットボンベ：使い切って、穴は開けずに燃やせないごみの日に別袋で出す。
- モバイルバッテリー・リチウムイオン電池・充電式電池：ごみ収集には**出さない**（発火事故防止）。区役所と市内の電器店の回収ボックスへ。
- 剪定枝：長さ50センチメートル以下、太さ10センチメートル未満、1束30センチメートル以下に束ね、1回5束まで燃やせるごみの日に出す。草・落ち葉は指定袋に入れる。
- 引っ越しなど一度に出る大量のごみ（臨時多量ごみ）：クリーンセンターへ直接搬入、または市の許可を受けた収集業者に依頼。
- 直接搬入（家庭ごみ）：10キログラムまで120円（10キログラムを超える分は10キログラムごとに120円）。事業系は10キログラムごとに240円。受付は平日8時30分から16時30分、第1・第3土曜日8時30分から11時30分。事前予約は不要。身分証明書（運転免許証など）を持参。
- 生ごみ処理機の購入補助：購入費の2分の1、上限20,000円（コンポスト容器は上限3,000円）。1世帯につき5年に1回。購入後3か月以内に資源循環課（本庁5階）の窓口または郵送で申請（領収書・保証書の写し・写真）。
- 資源集団回収の奨励金：登録した町内会・PTAなどの団体に、回収量1キログラムあたり6円。年度末に実績報告。
- 集積所：新設・移設・廃止は町内会長などが資源循環課へ届出。管理は利用者（町内会）。カラス対策のネットは市が貸し出し。
- 事業系ごみ：事業所のごみは家庭ごみの指定袋では出せない。許可を受けた収集業者に委託するか、クリーンセンターに自分で搬入（10キログラムごとに240円）。産業廃棄物は市では扱わず、許可業者へ。
- 不法投棄の通報：環境パトロール（資源循環課、000-0000-1160、平日8時30分から17時15分）。夜間・休日は公式サイトの通報フォームまたは「みらいナビ」の通報機能。
- ごみ分別アプリ：「みらいナビ」で、品名から出し方を検索、収集日の前日夜に通知、収集日カレンダーを表示。日本語・英語・中国語・韓国語・ベトナム語・ポルトガル語。

### 7.2 住民登録・証明・市役所案内（resident）

- 本人確認書類・手数料・窓口時間は第1章のとおり。区役所 区民課が窓口。
- **住民票の写し**：本人・同一世帯の人は本人確認書類があればよい。代理人は委任状と代理人の本人確認書類（同一世帯以外）。郵送請求：請求書、本人確認書類の写し、手数料分の定額小為替、返信用封筒（切手貼付）を区役所の区民課へ。返送まで約1週間。住民票はマイナンバー・本籍・続柄の記載を選べる。
- **印鑑登録**：15歳以上。1人1個。登録できる印鑑は、8ミリメートルを超え25ミリメートル以内の正方形に収まるもの（ゴム印・欠けたもの・氏名以外の彫刻・シャチハタ式は不可）。顔写真付き身分証（マイナンバーカード・運転免許証など）で本人が窓口に来れば当日登録。ない場合は照会書を郵送し、回答書を持って再度来庁（約1週間）。代理人は不可。登録は無料。証明書は印鑑登録証（またはマイナンバーカード）で請求。紛失は直ちに区民課へ届出（廃止届・再登録）。
- **戸籍**：本籍地の区役所区民課で取得。本籍地が市外の方は戸籍の広域交付（全国どこの窓口でも本人、配偶者、父母・祖父母、子・孫のみ、窓口に出向くことが必要。代理人は不可、郵送請求は本籍地へ）。本籍地がみらい市の方はコンビニ交付で戸籍謄本・抄本（350円）。附票は300円。
- **マイナンバーカード**：申請は、スマートフォン、郵送、まちかど写真機から。交付は「交付通知書（ハガキ）」が届いてから、予約（マイナンバーカード予約センター 000-0000-1130、公式サイト、みらいナビ）のうえ、区役所区民課で本人が受け取る。持ち物：交付通知書、本人確認書類（顔写真付き1点または2点）、通知カードや古いカードがあれば返納、暗証番号の設定（4種類）。交付は無料。カードの有効期間10年（18歳未満は5年）。電子証明書の有効期間は5年。更新は有効期間満了の3か月前から。券面の住所・氏名の変更は14日以内に区民課へ。暗証番号の初期化は本人が区民課で。紛失したときは、国の24時間受付窓口へ連絡して利用を一時停止し、警察に届け出たうえで区民課で再交付（800円）。
- **保険証利用**：マイナンバーカードを医療機関で保険証として使うには利用登録が必要（マイナポータル、コンビニエンスストアなどのATM、医療機関の受付）。国保の「資格確認書」は希望者に交付（insurance参照）。
- **支援措置**：DV・ストーカー・児童虐待の被害者は、住民票の閲覧・写しの交付を制限する支援措置を申し出ることができる。相談先は区役所区民課または警察・配偶者暴力相談支援センター（相談は区役所の福祉課でも受ける）。
- **市政**
  - 公文書の公開請求：請求書を総務課（本庁4階）または各区役所の情報公開コーナーへ。決定は請求から14日以内（延長する場合は最長45日以内）。閲覧は無料、写しは白黒A3以下1枚10円。
  - 個人情報の開示請求：本人が本人確認書類を持って総務課へ。手数料無料。決定は15日以内（最長30日以内）。
  - パブリックコメント：重要な計画・条例案は、意見の募集期間を30日以上取る。公式サイトと区役所で資料を公開。意見は郵送、FAX（000-0000-1011）、メール（koho@city.mirai.example）、窓口で提出。意見と市の考え方は公表。
  - 市議会：定例会は年4回（2月、6月、9月、12月）。傍聴は議会棟の傍聴受付で、開会の30分前から受付、定員80人（先着）。傍聴券は無料、手荷物の持ち込みは制限あり。インターネットで録画中継。
  - 市への意見：「市長へのメール」（koho@city.mirai.example）、手紙、窓口（広報広聴課）。回答が必要な場合は住所・氏名・連絡先を書く。返信は原則として2週間以内。
- **混雑・予約**：公式サイトとみらいナビの「窓口混雑予測」（1時間単位）。窓口予約は前日の17時まで。
- **本庁舎へのアクセス**：市営地下鉄みらい線「未来町駅」から徒歩3分、市営バス「市役所前」停留所すぐ。駐車場は来庁者用に約120台（30分無料、以後30分ごとに100円、手続きの証明で最大2時間無料）。障がいのある方用の駐車スペースあり。

### 7.3 結婚・出産・引越し・おくやみ（lifeevent）

- **転入**（市外から転入）：転入した日から14日以内に、新しい住所の区役所区民課へ。必要：転出証明書（マイナンバーカードで転出届をした人は不要）、本人確認書類、マイナンバーカード（持っていれば）。代理人は委任状。**転出**：転出予定日の14日前から。窓口、郵送、マイナポータルのオンライン。転出証明書が出る（カードで届け出た場合は不要）。**転居**（市内）：14日以内。
- **引越しワンストップ**：マイナポータルで転出届と転入予約を同時にできる。引越し日の14日前から。転入当日はマイナンバーカードを持参し、窓口の待ち時間が短くなる。
- **引越しチェックリスト**：区民課（住民異動、国保・年金・印鑑登録・マイナンバーカードの住所変更）、子ども家庭課（児童手当・子ども医療費）、学務課（転校）、資源循環課（ごみの収集日・袋）、上下水道局（水道）。
- **婚姻届**：本籍地または住所地の区役所区民課。24時間受付（本庁舎の守衛室、時間外窓口は預かりのみ）。必要：婚姻届（2人の署名、証人2人の署名）、本人確認書類、戸籍謄本（本籍がみらい市以外の場合）。事前相談（記入内容の確認）は予約制。婚姻の効力は届出が受理された日。みらい市オリジナル婚姻届（コスモスのデザイン、公式サイトでダウンロード・窓口で無料配布）は記念用で、届出用紙としても使える。離婚届（協議離婚）：必要事項と証人2人。
- **結婚新生活支援補助金**：夫婦ともに39歳以下で、夫婦の所得合計が500万円未満の新婚世帯に、住居費・引越費用を合計30万円まで（令和8年4月1日から令和9年3月31日までに婚姻届を受理された世帯）。申請は引越し・契約後に、区役所区民課ではなく住宅政策課の窓口、令和9年3月31日まで。
- **出生届**：生まれた日から14日以内に、出生地・本籍地・住所地のいずれかの区役所区民課へ。出生証明書（病院が記入）、母子健康手帳、届出人の印鑑（署名でも可）。出生後は、児童手当・子ども医療費助成を15日以内に区役所子ども家庭課で申請。
- **氏名変更**（結婚など）：国保・年金・マイナンバーカード・印鑑登録・児童手当・子ども医療費助成の氏名変更。
- **死亡届**：亡くなったことを知った日から7日以内に、死亡地・本籍地・届出人の住所地のいずれかの区役所区民課へ。届出人（親族、同居人など）、死亡診断書（死体検案書）。届出により火葬許可証が交付される（市の斎場の予約はこのあと）。
- **みらい斎場**：火葬料（市民）：12歳以上10,000円、12歳未満6,000円、死産児3,000円。市民以外は一律50,000円。予約は葬儀社または遺族が電話（000-0000-3701）。休場日：友引の日、年末年始。待合室の使用料は1室4,000円（3時間）。
- **おくやみコーナー**（本庁舎1階）：手続きの一括案内（必要な手続きを一覧にした「おくやみハンドブック」を作成）。予約制（000-0000-1190）、平日9時から16時、1組60分。国保の資格喪失（14日以内）、後期高齢者医療、介護保険、世帯主変更（14日以内）、マイナンバーカードの返納、印鑑登録の廃止、児童手当の受給者変更、市税の納税義務者の変更などを案内。国保加入者の葬祭費は5万円（insuranceで定義）。
- **みらい公園墓地**：緑ヶ丘区。申込資格：市内に1年以上住所があり、遺骨を持っている（またはこれから埋葬する）人。1区画4平方メートル、永代使用料は1区画400,000円、年間管理料3,000円。申込は年1回、9月1日から9月30日。10月に抽選。区画が余れば随時受付。
- **成人式（二十歳のつどい）**：成人の日の前日の日曜日、午前10時、みらい市民文化ホール大ホール。対象は4月2日から翌年4月1日までに生まれた20歳。案内状は12月に住民票の住所へ送付。

### 7.4 税金・納付（tax）

担当：市民税課（shiminzei）、資産税課（shisanzei）、納税課（noze）。

**納期（令和8年度、各月の末日。末日が休日なら翌開庁日）**

| 税目 | 納期 | 通知書の発送 |
|---|---|---|
| 個人市民税・県民税（普通徴収） | 6月・8月・10月・翌年1月（全4期） | 6月上旬 |
| 個人市民税・県民税（給与天引き：特別徴収） | 6月から翌年5月（12回） | 5月下旬（勤務先へ） |
| 個人市民税・県民税（年金天引き） | 4月・6月・8月・10月・12月・2月（偶数月のうち6回） | 6月上旬 |
| 固定資産税・都市計画税 | 4月・7月・12月・翌年2月（全4期） | 4月上旬 |
| 軽自動車税（種別割） | 5月31日（1期） | 5月上旬 |
| 国民健康保険料 | 7月から翌年2月（全8期） | 7月上旬 |
| 介護保険料（普通徴収） | 7月から翌年3月（全9期） | 7月上旬 |

- 賦課期日：固定資産税は1月1日、軽自動車税は4月1日、個人市民税は1月1日現在の住所。
- 住民税の税額：均等割は市民税3,000円・県民税1,500円（合計4,500円）に、国の森林環境税1,000円を加えた5,500円。所得割は前年所得に市民税6%・県民税4%（合計10%）。
- 非課税の目安：前年の合計所得金額が、単身（扶養なし）は45万円以下。扶養親族等がいる場合は「35万円 × （本人 + 扶養人数）+ 31万円」以下。
- 住民税の申告：3月15日まで（区役所区民課・各区の申告会場）。給与所得のみで勤務先が年末調整している方や、所得税の確定申告をした方は、原則不要。
- 所得・課税証明書：前年の所得の証明は6月1日以降に最新の年度分を発行（令和8年度分は令和7年中の所得）。区役所区民課、日曜窓口、コンビニ交付（200円）で取得、手数料は窓口300円。
- 固定資産税：標準税率1.4%、都市計画税は最大0.3%（みらい市は0.3%、市街化区域内のみ）。免税点：土地30万円、家屋20万円、償却資産150万円。住宅用地の特例：200平方メートル以下の小規模住宅用地は課税標準が6分の1、200平方メートルを超える部分は3分の1。新築住宅は、床面積120平方メートルまでの部分の税額を3年間2分の1（3階建て以上の耐火・準耐火は5年間）。評価証明書・名寄帳は資産税課または区役所（300円）。縦覧：4月1日から最初の納期限まで。家屋を取り壊したら、資産税課に滅失届（登記の手続きとは別）。相続人が決まらないまま登記が済んでいない土地・家屋の納税者は、1月1日現在の所有者（死亡している場合は現に所有している人＝相続人代表者を届け出る「相続人代表者指定届」）。
- 軽自動車税（種別割）：原動機付自転車（50cc以下）2,000円、（50cc超90cc以下）2,000円、（90cc超125cc以下）2,400円、二輪の軽自動車（125cc超250cc以下）3,600円、四輪乗用（自家用）10,800円。原付・小型特殊自動車の廃車（廃車申告）、名義変更は資産税課または区役所区民課（印鑑、ナンバープレート、標識交付証明書、本人確認書類）。
- 法人市民税：均等割は資本金等と従業者数で区分（最低年額60,000円）、法人税割は法人税額に税率8.4%。申告・納付は事業年度終了後2か月以内、電子申告（eLTAX）が可能。みらい市内に事務所や事業所がある法人が対象。
- 償却資産：事業用の機械・設備などを毎年1月1日現在で、1月31日までに資産税課へ申告（eLTAX可）。
- **納付方法**：金融機関・ゆうちょ銀行・コンビニエンスストア（1枚30万円以下、バーコードのある納付書に限る）、口座振替、スマートフォン決済（30万円以下）、クレジットカード（納付額10,000円ごとに110円の決済手数料。地方税お支払サイト）、区役所・本庁舎の窓口（納付書・現金）。口座振替の申込：市内の金融機関、区役所、電子申請（一部）。通帳の届出印を持参、利用開始まで1〜2か月。
- **納期限を過ぎたとき**：督促状（納期限後20日以内に発送、督促手数料は無料）、延滞金は納期限の翌日から1か月は年2.5%、1か月を過ぎると年8.7%（令和8年の割合）。それでも納めないと財産調査・差押えもある。納付が難しいときは納期限前に納税課へ相談（分割納付、換価の猶予）。
- **減免**：災害、失業、疾病、生活困窮などで納付が困難な場合の減免・猶予は、納期限の7日前まで（災害は被害を受けたあと3か月以内）に申請。
- **納税証明書**：納税課、区役所、コンビニ交付ではなく窓口で300円。
- **ふるさと納税**：みらい市への寄附は、公式サイトまたは寄附サイトから。寄附金は子育て、環境、防災、文化・スポーツから使い道を選べる。返礼品あり（寄附額の3割以内）。確定申告をしない給与所得者は「ワンストップ特例制度」の申請書を、寄附の翌年1月10日までに（必着）。

### 7.5 国民健康保険・年金（insurance）

- 国民健康保険（国保）：職場の健康保険や後期高齢者医療に入っていない74歳までの人が加入。加入・脱退は事由が発生した日から14日以内に区役所保険年金課へ。必要：社会保険の資格喪失証明書（退職）、本人確認書類、マイナンバーのわかる書類、転入の場合は転出証明書など。
- 保険料（令和8年度、年額・世帯ごとに合計）：

| 区分 | 所得割（前年の総所得金額等から基礎控除43万円を引いた額に対して） | 均等割（1人あたり） | 平等割（1世帯あたり） | 賦課限度額 |
|---|---|---|---|---|
| 医療分 | 7.8% | 28,000円 | 20,000円 | 65万円 |
| 後期高齢者支援金分 | 2.6% | 9,500円 | 6,500円 | 24万円 |
| 介護分（40歳から64歳） | 2.3% | 11,000円 | 6,000円 | 17万円 |

- 軽減：世帯の所得が基準以下の場合、均等割・平等割を7割・5割・2割軽減（7割：基準額43万円+10万円×（給与・年金所得者数−1）以下、5割：43万円+29.5万円×被保険者数 以下、2割：43万円+54.5万円×被保険者数 以下）。未就学児の均等割は5割軽減（上記の軽減に加えて）。
- 納期：7月から翌年2月（全8期、各月末日）。口座振替、コンビニ、窓口、スマートフォン決済。
- 退職・失業：会社都合の離職（雇用保険の特定受給資格者・特定理由離職者）で、離職の翌日から翌年度末まで、前年の給与所得を30/100とみなして保険料を軽減。申請は区役所保険年金課、雇用保険受給資格者証を持参。
- 保険証：令和7年12月から新規発行はなく、**マイナ保険証**（健康保険証利用の登録をしたマイナンバーカード）が基本。持っていない・利用が難しい人には、申請しなくても**資格確認書**（有効期間は最長5年。みらい市は1年ごとに更新）を区役所から送付。紛失・破損は保険年金課で再交付（無料）。
- 高額療養費：1か月の自己負担限度額（70歳未満）：年収約1,160万円以上 252,600円+（医療費−842,000円）×1%、約770万〜1,160万円 167,400円+（医療費−558,000円）×1%、約370万〜770万円 80,100円+（医療費−267,000円）×1%、約370万円以下 57,600円、住民税非課税 35,400円。**多数回該当**（直近12か月で4回目以降）は下げる。申請は診療月の翌月1日から2年以内。マイナ保険証なら窓口での支払いが自動で限度額まで。マイナ保険証がない場合は限度額適用認定証（保険年金課で交付）が必要。
- 出産育児一時金：1児につき50万円（産科医療補償制度の対象外の場合は48.8万円）。病院に支払う「直接支払制度」が一般的。
- 葬祭費：国保加入者が亡くなったとき、葬祭を行った人に5万円。死亡日から2年以内に区役所保険年金課へ（葬儀の領収書または会葬礼状、通帳）。
- 療養費：コルセットなど治療用装具、はり・きゅう・マッサージ（医師の同意）、柔道整復、海外療養費。いったん全額を払い、申請（領収書・診療内容の明細・医師の意見書）。申請は支払い日から2年以内。
- 後期高齢者医療制度：75歳以上（65歳以上で一定の障がいがある人は申請により）が加入。運営は県の広域連合、窓口は区役所保険年金課。窓口負担は1割（現役並み所得者は3割、一定以上の所得者は2割）。保険料は広域連合が決めるが、納付書は市から。
- 国民年金：20歳以上60歳未満の全員が加入。第1号被保険者（自営業・学生・無職など）の保険料は月額17,920円（令和8年度）。加入・種別変更・免除申請の窓口は区役所保険年金課。免除：全額免除、4分の3免除、半額免除、4分の1免除、納付猶予（50歳未満）、学生納付特例（大学生・専門学校生など）。申請は毎年7月（前年度分は過去2年1か月までさかのぼれる）。産前産後期間（出産予定日の前月から4か月間）は届出により保険料が免除（免除された期間も納付済みとして扱われる）。
- 医療費助成の一覧：子ども医療費（childcare）、ひとり親家庭医療（childcare）、重度心身障がい者医療（welfare）、指定難病（health）、自立支援医療（welfare）。
- 特定健診：40歳から74歳の国保加入者。自己負担1,000円（市民税非課税世帯は無料）。人間ドック助成：35歳以上の国保加入者に上限30,000円（年度内に1回）。

### 7.6 子育て・保育（childcare）

- 窓口：区役所子ども家庭課（申請の窓口）、子育て支援課・保育課（本庁・制度の問い合わせ）、区の保健福祉センター（母子保健）。
- **妊娠**：妊娠届と母子健康手帳の交付は、区の保健福祉センターで。妊娠届の際に保健師の面談。**妊婦のための支援給付金**：妊娠届後の面談で5万円、妊娠8か月ごろの面談後に胎児の数×5万円（合計10万円〜）。妊婦健診：14回分の受診票（検査項目に応じ全額助成。里帰りは償還払い）、産婦健診：2回分、新生児聴覚検査：1回上限3,000円。**産後ケア**：宿泊型（1泊 1日5,000円、住民税非課税世帯は1,000円）、通所型（1日2,500円、非課税は500円）、訪問型（1回1,000円）。1回の出産につき合計7日まで。産後1年未満。
- **赤ちゃん訪問**：生後4か月までに保健師・助産師が訪問（無料）。**乳幼児健診**：4か月児、10か月児、1歳6か月児、3歳児（区の保健福祉センター、無料。通知は対象月の前月に郵送）。
- **児童手当**（令和6年10月から新制度）：0歳から18歳になった最初の3月31日まで。所得制限なし。月額：3歳未満（第1子・第2子）15,000円、3歳から高校生年代（第1子・第2子）10,000円、第3子以降は年齢に関係なく30,000円（第3子の数え方は、22歳になった最初の3月31日までの上の子から数える）。支払い：偶数月（2月・4月・6月・8月・10月・12月）の10日に、前2か月分。申請は出生・転入の翌日から15日以内に、区役所子ども家庭課（公務員は勤務先）。15日を過ぎると、申請の翌月分からとなり、さかのぼって受け取れない。申請後は、現況届は不要。申請に必要なもの：申請者（子どもを養育している保護者）の本人確認書類、申請者名義の振込先口座がわかるもの、申請者のマイナンバーがわかるもの。転出・住所変更・口座変更・氏名変更は届出が必要。
- **子ども医療費助成**：0歳から18歳になった最初の3月31日まで。所得制限なし。通院1回200円（同一医療機関ごとに月4回まで。5回目以降は無料）、入院1日200円（月8日まで）。「子ども医療費受給者証」を医療機関で提示。県外の医療機関や受給者証がなかったときは償還払い（領収書と受給者証を区役所子ども家庭課へ。診療月の翌月から5年以内）。
- **保育**：認可保育所、認定こども園、小規模保育（0〜2歳）、家庭的保育。**支給認定**：1号（3歳以上・教育）、2号（3歳以上・保育が必要）、3号（0〜2歳・保育が必要）。申込は区役所子ども家庭課（郵送・電子申請可、「みらいナビ」または公式サイトから）。必要書類：支給認定申請書兼利用申込書、保護者全員の就労証明書（自営は申告書）、マイナンバーの確認書類・本人確認書類、必要に応じて診断書・母子手帳の写し。**4月入所の申込**は前年の10月1日から11月15日。**年度途中の入所**は希望月の前月5日まで（必ず前月5日。休日の場合は前の開庁日）。入所選考は、保護者の就労・疾病・介護などの状況を点数（利用調整指数）にして、同点の場合は世帯の状況（ひとり親、きょうだいの在園）で決める。結果は2月上旬に通知（4月入所）。
- **保育料（月額）**（3号：0〜2歳、標準時間・保育認定。市民税所得割額（世帯合算）による）

| 階層 | 区分 | 月額 |
|---|---|---|
| 1 | 生活保護世帯 | 0円 |
| 2 | 市民税非課税世帯 | 0円 |
| 3 | 市民税均等割のみ課税 | 9,000円 |
| 4 | 所得割額 48,600円未満 | 18,000円 |
| 5 | 所得割額 97,000円未満 | 28,000円 |
| 6 | 所得割額 169,000円未満 | 40,000円 |
| 7 | 所得割額 301,000円未満 | 54,000円 |
| 8 | 所得割額 397,000円未満 | 64,000円 |
| 9 | 所得割額 397,000円以上 | 72,000円 |

  保育短時間認定の場合は表の金額から2%減額（10円未満切り捨て）。きょうだい（小学校3年生以下の児童も数える）がいる場合：第2子は上の金額の半額、第3子以降は無料。**3歳から5歳**（幼稚園・保育所・認定こども園）は**無償**（所得制限なし）。0歳から2歳は住民税非課税世帯が無償。**副食費**（3歳以上）：月額4,500円（年収360万円未満相当の世帯と第3子以降は免除）。
- **延長保育**：標準時間の保育（7時から18時）のあと、19時まで（月額2,000円、または1日300円）。**一時預かり**：保育所で1日2,500円、半日1,500円（要予約・利用前日までに）。**病児保育**：市内6か所、1日2,000円（医師の連絡票が必要、朝8時から予約）。**認可外保育**：保育の必要性があれば、3歳から5歳は月額37,000円まで、0歳から2歳の住民税非課税世帯は月額42,000円まで利用料を補助。
- **学童保育（放課後児童クラブ）**：小学1年生から6年生。開所：放課後から18時30分（延長19時まで）、学校休業日は8時から。利用料：月額7,000円（延長は月額1,000円、おやつ代は月額1,500円）。ひとり親世帯・住民税非課税世帯は半額、生活保護世帯は免除。申込は前年の12月、学校を通じて配布。
- **ファミリー・サポート・センター**：1時間あたり、平日7時から19時は800円、その他（早朝・夜間・土日祝）は1,000円。登録は区役所子ども家庭課。**子育て短期支援**（ショートステイ）：7日まで、1泊1人2,500円（非課税世帯は500円、生活保護世帯は無料）。**親子ひろば**：各区1か所（「みらいキッズひろば」）、0歳から3歳の親子、無料。
- **児童扶養手当**：ひとり親・養育者に、児童が18歳になった最初の3月31日まで（一定の障がいがあれば20歳未満）。全部支給は児童1人で月額46,690円（第2子以降は加算）。一部支給は所得に応じて。所得制限限度額（児童1人・扶養親族なし）：全部支給は所得69万円未満、一部支給は所得208万円未満。申請は区役所子ども家庭課。**ひとり親家庭医療費助成**：保険診療の自己負担が1回200円（月上限は通院・入院とも2,000円）、所得制限あり。**自立支援**：高等職業訓練促進給付金（月額 住民税非課税世帯 100,000円、課税世帯 70,500円）、自立支援教育訓練給付金（受講費の6割、上限20万円）。
- **相談**：子ども・家庭の相談（各区役所の子ども家庭課。番号は区役所の所在地・電話番号一覧）、みらい市児童相談所（000-0000-1470）、虐待の通報は189（24時間・無料）。

### 7.7 教育・学校（education）

- 市立小学校118校、中学校54校、高等学校3校、特別支援学校4校。小学校・中学校の学区（通学区域）は住所で決まる（公式サイトの「通学区域検索」。または学務課）。
- **就学時健康診断**：翌年度に小学校へ入学する子ども。10月から11月（通知は9月下旬から10月上旬）。**入学通知書**は1月下旬に郵送、入学説明会は2月。入学は4月。転入などで10月以降に住民登録した場合は、区民課で手続き。中学校は小学校6年生の2月に入学通知。
- **転校**：転出（転入）の際に区役所区民課で転出証明書を受け取り、在学校で「在学証明書」と「教科書給与証明書」を受け取る。転入先の区民課で転入届を出し、「転入学通知書」を受け取り、新しい学校へ。みらい市内の転居（転居届）でも、区民課の手続きのあと学校が変わるときは学務課の「転校通知書」が必要。
- **区域外就学・学校選択**：兄姉の在学、通学の安全、いじめ、転居予定、特認校などの理由で指定校以外に通う場合は、学務課に申請（申請期間：入学前の12月1日から12月20日）。
- **就学援助**：経済的な理由で就学が難しい小中学生の保護者に学用品費、給食費、修学旅行費などを援助。対象：生活保護に準ずる程度に困窮していると認められる世帯（生活保護の基準額のおおむね1.3倍以下の所得）。申請は在学する学校または学務課（4月から。年度の途中でも可、認定は申請月から）。必要：申請書、前年の所得を証明する書類、同意書。費目と金額：新入学学用品費（小学校63,100円、中学校79,500円）、学用品費（年額 小学校11,630円、中学校22,730円）、修学旅行費（実費）、通学用品費（年額）、校外活動費、給食費（全額）。
- **給食費**：市立小学校は令和8年度から無償。市立中学校は月額5,300円（年間11か月）。就学援助世帯は免除。アレルギー：学校生活管理指導表（医師が記入）、「アレルギー対応申請書」を学校に提出。毎年更新。除去食・代替食の対応は学校ごとに異なり、栄養士が面談。
- **1人1台端末**：市立小中学校の全児童・生徒に貸与（学校が管理）。紛失・破損は学校に連絡（故意でなければ修理は無料）。持ち帰り学習用に、家庭の通信環境がない世帯へモバイルルーターを無料貸与（申請は学務課）。
- **感染症による出席停止**：インフルエンザは発症後5日を経過し、かつ解熱後2日（幼児は3日）を経過するまで。新型コロナウイルス感染症は発症後5日を経過し、かつ症状が軽快して24時間経過するまで。出席停止は欠席扱いにならない。医師の治癒証明書は求めず、保護者が記入する「登校許可届」を提出。
- **不登校**：教育相談センター（000-0000-1510、平日9時から17時、電話・面談・メール相談は無料）、「みらいスクール」（適応指導教室。3か所）、スクールカウンセラー（各校）。フリースクール等の利用料補助：市の認定を受けた施設に通う小中学生に月額上限10,000円（年度内に在籍が3か月以上）。申請は教育相談センター。
- **就学相談**：翌年度に入学する年長児は5月から10月。特別支援学級・通級指導教室・特別支援学校は、教育支援委員会が判断（保護者の意見を最大限尊重）。申込は学務課。見学・体験あり。
- **奨学金**：みらい市奨学金（貸与型・無利子）。大学・短大・専門学校生に月額30,000円。市内に1年以上住所がある保護者の子。学業成績と家計の基準あり。申請は4月1日から4月30日。卒業後に市内に居住した期間に応じて返還を免除（5年以上で全額免除）。窓口：学務課。
- **みらい市民カレッジ**：生涯学習課。春期（4月から7月）と秋期（10月から12月）の講座。受講料は1講座2,000円〜5,000円。市内在住・在勤・在学の16歳以上。申込は往復はがきまたは公式サイトの申込フォーム（開始の1か月前から）。

### 7.8 福祉・障がい・生活支援（welfare）

- 窓口は区役所福祉課。制度の問い合わせは障がい福祉課（shogai）、生活支援課（seikatsu）。
- **手帳**：身体障害者手帳（県知事が交付、指定医の診断書。申請から交付まで約2か月）、療育手帳（知的障がい。みらい市児童相談所（18歳未満）または知的障害者更生相談所（18歳以上）で判定。申請から約2か月）、精神障害者保健福祉手帳（精神科の診断書または年金証書の写し、有効期間2年・更新申請は期限の3か月前から）。申請は区役所福祉課。顔写真（縦4センチメートル×横3センチメートル）。
- **障害福祉サービス**：申請→障害支援区分の認定（調査、医師意見書、審査会。約1か月）→計画相談支援事業者がサービス等利用計画案を作成→支給決定→サービス利用。利用者負担は原則1割で、月額の上限：生活保護・住民税非課税世帯 0円、市民税課税世帯（所得割16万円未満）9,300円、それ以外 37,200円。
- **重度心身障がい者医療費助成**：身体障害者手帳1・2級、療育手帳A、精神障害者保健福祉手帳1級の方が対象。保険診療の自己負担が通院・入院とも1回500円（月上限 2,500円）。所得制限あり。申請は区役所福祉課。
- **自立支援医療**：精神通院（自己負担1割、月額上限あり）、更生医療、育成医療。有効期間1年、更新は期限の3か月前から。
- **手当**：特別障害者手当（月額29,590円、20歳以上、常時特別の介護が必要）、障害児福祉手当（月額16,100円、20歳未満の重度障がい児）、特別児童扶養手当（20歳未満の障がい児を養育、1級 月額56,800円、2級 月額37,830円）。
- **福祉タクシー券**：身体障害者手帳1・2級、療育手帳A、精神障害者保健福祉手帳1級の方に、年度で48枚（月4枚）、1枚500円（初乗運賃分）。申請は区役所福祉課。
- **補装具・日常生活用具**：補装具（車いす・補聴器など）は1割負担（上限あり）。日常生活用具（ストーマ装具、入浴補助用具など）は品目ごとに基準額。申請は購入・修理の前に区役所福祉課へ。
- **手話通訳・要約筆記**：無料。利用の5日前までに予約（みらい市聴覚障害者情報センター・障がい福祉課）。
- **障がい者就労支援**：みらい市障がい者就労支援センター（相談、職場実習、定着支援。無料）。
- **生活困窮者自立支援**：くらしサポート相談窓口（各区役所福祉課内と本庁 生活支援課）。仕事や家計の相談、就労準備支援、家計改善支援。**住居確保給付金**：離職・廃業などで住居を失うおそれのある人に、家賃を原則3か月（最長9か月）支給。上限額（月額）：単身42,000円、2人世帯50,000円、3人以上世帯55,000円。**緊急小口資金・総合支援資金**（社会福祉協議会、000-0000-3951）：緊急小口資金は10万円以内（無利子・保証人不要、据置2か月、12か月以内に返済）。**子どもの学習・生活支援事業**：中学3年生を中心に、無料の学習会（週2回、市内10か所）。生活保護世帯・就学援助世帯等が対象。
- **生活保護**：生活に困窮する人が、資産・能力・他の制度を活用してもなお最低限度の生活ができないとき、不足分を支給。申請は区役所福祉課（原則本人。申請は同居の親族でも可）。申請から14日以内（最長30日）に決定。必要書類は預貯金通帳、収入の分かるもの、家賃の契約書。扶養照会は原則、申請者の意向を確認して行う。生活扶助・住宅扶助・医療扶助・教育扶助・介護扶助などの8種類。
- **成年後見制度**：みらい市成年後見支援センター（社会福祉協議会内、000-0000-3951）。申立ての支援、市長申立て（身寄りがない場合）、費用の助成（報酬の助成、月額上限28,000円）。

### 7.9 高齢者・介護（elderly）

- 窓口は区役所福祉課。制度は高齢福祉課・介護保険課。身近な相談は**地域包括支援センター**（市内42か所、おおむね生活圏域ごと。総合案内 000-0000-1710）。
- **要介護認定**：65歳以上（第1号被保険者）、または40歳から64歳で特定疾病（16種類）がある人（第2号）が申請できる。申請→認定調査（調査員が自宅を訪問）+主治医意見書→介護認定審査会→結果通知（申請から原則30日以内）。有効期間：新規 6か月（3〜12か月）、更新 12か月（3〜48か月）。区分：要支援1・2、要介護1〜5、非該当。
- **支給限度額（月額）**：要支援1 50,320円、要支援2 105,310円、要介護1 167,650円、要介護2 197,050円、要介護3 270,480円、要介護4 309,380円、要介護5 362,170円。利用者負担は原則1割（所得に応じて2割・3割）。限度額を超えた分は全額自己負担。
- **介護保険料**（第9期 令和6年度〜令和8年度）：基準額（第5段階）は月額6,100円（年額73,200円）。所得に応じて13段階（第1段階は基準額の0.285倍から、第13段階は基準額の2.4倍）。65歳以上は年金天引き（年額18万円以上）または納付書（7月から翌年3月の9期）。
- **高額介護サービス費**：月の利用者負担が上限（一般世帯44,400円、住民税非課税世帯24,600円、生活保護等15,000円）を超えると払い戻し。申請は初回のみ。**施設の食費・居住費の負担軽減**（負担限度額認定）：住民税非課税世帯で預貯金が基準以下（単身で1,000万円以下など）。申請は区役所福祉課。
- **住宅改修**：手すりの取り付け、段差の解消、滑り防止の床材など。上限20万円（9割が支給、1割負担なら18万円）。**事前に**ケアマネジャーに相談し、着工前に申請。**福祉用具**：貸与（車いす、介護ベッドなど）は1〜3割負担、購入（入浴用具、腰掛便座など）は年間10万円まで（9割支給）。
- **介護予防**：「みらいいきいきサロン」（市内120か所、週1回、参加費は1回100円）、介護予防教室（運動・口腔・栄養、無料、地域包括支援センターで申込）。
- **配食サービス**：65歳以上のひとり暮らし等に、夕食1食400円（見守り付き、週5日まで）。**緊急通報システム**：ひとり暮らしの高齢者に貸与（住民税非課税世帯は無料、課税世帯は月額300円）。
- **特別養護老人ホーム**：要介護3以上。申込は入所したい施設（複数可）に直接、市の「入所申込書」。入所の優先度は点数で決まる。
- **認知症**：地域包括支援センター・「認知症初期集中支援チーム」（無料）、認知症カフェ（月1回、100円）、認知症サポーター養成講座（無料、約90分）。**見守り**：「みらい見守りSOSネットワーク」（事前登録）、QRコード付きの見守りシール（無料、1人あたり20枚）。
- **みらいシルバーパス**：満70歳以上。年額3,000円（住民税非課税世帯は1,000円）。市営バス・市営地下鉄の乗り放題（一部路線を除く）。申請は区役所福祉課。有効期間は4月1日から翌年3月31日。
- **敬老祝い**：88歳（米寿）・99歳（白寿）に祝い状、100歳に祝い金100,000円と記念品。77歳（喜寿）には記念品。毎年9月に贈呈。
- **家族介護者の支援**：介護者教室（月1回、無料）、家族介護慰労金（要介護4・5で、過去1年間にサービスを受けなかった住民税非課税世帯に年額100,000円）、介護者の集い。
- **高齢者虐待の通報**：地域包括支援センターまたは高齢福祉課（000-0000-1701）。通報者の秘密は守る。

### 7.10 健康・医療（health）

- 窓口：区の保健福祉センター（予防接種・健診・相談）、保健所（hokenjo）。
- **予防接種**：定期接種は市内の協力医療機関で、予診票（母子健康手帳交付時に一括配布）を持参。乳幼児：B型肝炎、ロタ、5種混合、小児用肺炎球菌、BCG、MR（麻しん風しん）、水痘、日本脳炎、おたふくかぜ（市独自助成、1回 3,000円の自己負担）。**HPVワクチン**：小学校6年生から高校1年生相当の女子。無料（3回）。キャッチアップ接種の対象者は令和9年3月31日までに。**インフルエンザ**（65歳以上）：10月1日から翌年1月31日、自己負担1,500円（住民税非課税世帯は無料）。**高齢者の肺炎球菌**：65歳（年度内に65歳になる）の人、自己負担3,000円（非課税世帯は無料）、1回。**帯状疱疹**：65歳以上の人（65歳から5歳刻みと60歳以上の一定の障がい）、生ワクチン 4,000円、不活化ワクチン 1回10,000円（2回）の自己負担。**新型コロナ**（65歳以上）：自己負担7,000円（非課税世帯 無料）、10月から翌年3月。
- **がん検診**（自己負担額）：胃がん（50歳以上、2年に1回、X線 1,500円）、大腸がん（40歳以上、毎年、500円）、肺がん（40歳以上、毎年、500円）、乳がん（40歳以上、2年に1回、マンモグラフィ 1,500円）、子宮頸がん（20歳以上、2年に1回、1,000円）、前立腺がん（50歳以上、毎年、PSA 1,000円）。市民税非課税世帯・生活保護世帯は無料。申込：「みらいナビ」または保健所（000-0000-1801）で、4月から翌年1月。
- **健診**：18歳から39歳の市民は無料の「みらい健康診査」（年1回、市内の協力医療機関）。40歳から74歳の国保は特定健診（insurance）、75歳以上は後期高齢者健診（無料）。**歯科**：歯周病検診（40・50・60・70歳、500円）、妊婦歯科健診（無料・1回）。
- **休日夜間急病診療所**：夜間：毎日20時から23時30分（内科・小児科）。日曜・祝日・年末年始は9時から17時（内科・小児科・歯科）。住所と電話は第3章の表。保険証（またはマイナ保険証）と、お薬手帳を持参。
- **救急**：命にかかわるときは**119**（救急車は無料）。救急車を呼ぶか迷うときは**#7119**（救急安心センター、24時間）、子どもの急な病気は**#8000**（小児救急電話相談、毎日19時から翌朝8時）。
- **相談**：保健師による健康相談（区の保健福祉センター、平日8時30分から17時15分、無料）、**こころの健康相談**（みらい市こころの相談ダイヤル 000-0000-1500、平日9時から17時、秘密厳守）。
- **犬**：生後91日以上の犬は市に登録（登録手数料3,000円、生涯1回）。毎年4月から6月に狂犬病予防注射（注射済票交付手数料550円）。犬が死んだ・転居したときも届出が必要。窓口：保健所または区役所。
- **熱中症**：5月から9月、区役所・図書館・市民センター・スポーツセンターを「クーリングシェルター」として開放（開館時間内、無料、水分補給可）。
- **指定難病**：医療費助成（自己負担は所得に応じて上限あり）。申請は区の保健福祉センター（診断書、住民票、課税証明書）。

### 7.11 防災・防犯・消費生活（safety）

- **警戒レベル**：レベル1（早期注意情報）、2（大雨・洪水注意報、ハザードマップで避難場所を確認）、3（高齢者等避難。高齢者や障がいのある人は避難）、4（避難指示。全員避難）、5（緊急安全確保。命の危険、直ちに安全確保）。レベル4までに避難する。
- **避難所**：指定避難所（学校・公民館など）約210か所、指定緊急避難場所（洪水・崩れ・津波など災害種別ごと）、福祉避難所（高齢者施設等）40か所。代表的な避難所（各区の主なもの）：

| 区 | 指定避難所（代表） | 広域避難場所 |
|---|---|---|
| 中央区 | みらい中央小学校（中央区みらい通り4丁目） | 未来中央公園 |
| 汐見区 | 汐見小学校（汐見区潮見町3丁目）。津波避難ビル：汐見区役所 | 汐見埠頭公園（津波のときは高台へ） |
| 緑ヶ丘区 | 緑ヶ丘中学校（緑ヶ丘区丘の上町2丁目） | 緑ヶ丘総合公園 |
| 東雲区 | 東雲小学校（東雲区曙町1丁目） | 東雲運動公園 |
| 白鷺区 | 白鷺中学校（白鷺区川端町3丁目） | 白鷺河川敷公園（洪水時は使用不可） |
| 若草区 | 若草台小学校（若草区若草台2丁目） | 若草中央公園 |
| 星ヶ原区 | 星ヶ原小学校（星ヶ原区高原町2丁目） | 星ヶ原スポーツ広場 |

- 避難所の持ち物：非常持ち出し袋（飲料水、食料、常備薬、携帯ラジオ、懐中電灯、携帯トイレ、マスク、現金、保険証の写し）。ペット同行避難は可（専用スペース、ケージ・食料は持参）。家庭の備蓄は**最低3日分、できれば7日分**。
- **ハザードマップ**：洪水（みらい川・汐見川）、内水、高潮（汐見区・東雲区）、津波（汐見区）、土砂災害（星ヶ原区・緑ヶ丘区の一部）。公式サイトでダウンロード、各区役所・防災課（000-0000-1901）で配布。
- **情報の入手**：「みらい防災メール」（登録無料、`bosai-mail@city.mirai.example` に空メール）、「みらいナビ」のプッシュ通知、緊急速報メール（携帯電話各社）、防災行政無線（屋外スピーカー）。放送内容の確認ダイヤル 000-0000-1300（24時間、録音）。
- **耐震**：昭和56年5月31日以前に着工した木造住宅の無料耐震診断（上限6万円相当）、耐震改修工事の補助（工事費の2分の1、上限100万円）。**ブロック塀の撤去**補助：道路に面した高さ1メートルを超えるブロック塀。撤去費の2分の1、上限20万円。**家具転倒防止器具の取付**助成：高齢者・障がい者・妊婦・乳幼児のいる世帯。器具の取付費、上限10,000円。
- **避難行動要支援者名簿**：要介護3以上、身体障害者手帳1・2級、療育手帳A、75歳以上のひとり暮らし等で、同意の上で名簿に登録。**個別避難計画**は、ケアマネジャーや民生委員と作る。窓口は区役所福祉課。
- **罹災証明書**：被害を受けた住宅について、市が被害の程度（全壊、大規模半壊、中規模半壊、半壊、準半壊、一部損壊）を証明。申請は災害から3か月以内に区役所区民課（手数料無料）。現地調査をする。被害の写真と本人確認書類を持参。災害に遭った人の市税・保険料・利用料の減免は、罹災証明書をもとに（tax参照）。
- **自主防災組織**：結成補助金100,000円（初年度）、活動補助金（年額 上限50,000円）。防災士資格の取得費助成（上限30,000円）。
- **住宅用火災警報器**：全ての住宅の寝室・階段・台所に設置が義務。10年を目安に交換。**救命講習**：普通救命講習（心肺蘇生・AED、3時間、無料、各消防署で月2回）。
- **防犯カメラ設置補助**：町内会などの団体に、1台あたり設置費の3分の2、上限150,000円。**特殊詐欺**：自動通話録音機の無料貸出（65歳以上の方のいる世帯、先着。区役所または市民安全課）。
- **消費生活センター**（000-0000-1410）：平日9時から16時30分。悪質商法、架空請求、契約トラブル、ネット通販。相談無料。消費者ホットライン188（局番なし）も利用できる。**クーリング・オフ**：訪問販売・電話勧誘販売などは契約書面を受け取った日から8日以内（マルチ商法は20日以内）に、書面（はがき等）で通知。
- **自転車**：自転車損害賠償保険への加入が義務（市の条例）。ヘルメットは努力義務。ヘルメット購入補助：1個あたり購入費の2分の1、上限2,000円。放置自転車の撤去：撤去・保管の手数料は自転車3,000円、原付5,000円（東雲区の保管所で保管、保管期間は2か月）。

### 7.12 施設・文化・スポーツ（facility）

- **図書館**：中央図書館 + 区の図書館7館 + 分館5館。蔵書約250万冊。利用カードは市内在住・在勤・在学の人（近隣3市の人も可）。本人確認書類を持って窓口で申込（無料、即日発行）。貸出：1人10冊（視聴覚資料は3点まで）、2週間。予約は1人10点、延長1回2週間。返却ポストは24時間。**電子図書館**：24時間利用（利用カード番号とパスワード）、1人3冊、14日間。開館時間は第3章の表（中央図書館。区の図書館は9時30分から19時、月曜休館）。
- **公共施設予約システム**「みらいスポット予約」：利用者登録（本人確認が必要。窓口またはオンライン）。受付：使用月の2か月前の1日から10日が抽選申込、11日に抽選結果、12日以降は空き予約。取消・変更：使用日の7日前まで（無料）。それ以降は使用料の全額が必要。災害・施設の都合の場合は全額還付。使用料の減免：市内の障がい者団体、高齢者団体、児童・青少年団体は5割（登録団体）、市主催事業は全額。
- **みらい総合スポーツセンター**（東雲区）：大体育館（アリーナ A・B）、小体育館、トレーニング室（1回 一般400円、65歳以上・高校生200円、中学生以下は無料）、室内温水プール（25メートル 8コース）：1回、大人400円、小中学生200円、65歳以上200円、回数券11枚4,000円。団体で使うとき：大体育館 1時間 全面1,800円。
- **テニスコート・運動場**：市内10か所のテニスコート（1面1時間600円、夜間は800円）、野球場・多目的グラウンド。予約システム。
- **学校体育館・校庭の開放**：市内の登録団体が、夜間と休日に使える。1回2時間まで、料金は1時間300円。登録は年度初め。
- **みらい市民文化ホール**：大ホール1,800席、小ホール400席。使用料（平日・1日）：大ホール 150,000円、小ホール 45,000円。使用の12か月前から申込（営業目的は+50%）。
- **区民センター・市民センター**：各区に1か所以上。会議室（小）1時間300円、（中）500円、ホール（200人）1時間1,500円。
- **みらい市動物公園**（白鷺区）：入園料 大人600円、65歳以上300円、高校生300円、中学生以下は無料。年間パスポート 2,400円。開園9時30分から16時30分（入園は16時まで）、月曜休園（祝日は翌平日）。
- **みらい未来科学館**（汐見区）：入館料 大人400円、小中学生200円。プラネタリウム 大人500円、小中学生250円（1日4回）。開館9時30分から17時、月曜休館。
- **みらい市美術館**：常設展 300円（65歳以上150円、高校生以下 無料）。特別展は別料金。
- **星ヶ原高原キャンプ場**：4月第2土曜日から11月30日。テントサイト 1区画 3,000円、バンガロー 1棟 8,000円。予約は利用日の3か月前の1日から電話（000-0000-3601）またはオンライン。
- **市民農園**：1区画約10平方メートル、年額6,000円。市内10か所。申込は10月1日から10月31日（抽選）。利用は11月から翌年10月まで。
- **イベント**：みらい夏祭り（8月最終土曜日、汐見埠頭、花火5,000発）。みらい市民マラソン（11月第3日曜日、東雲運動公園発着）。参加費：10キロメートル 4,000円、5キロメートル 2,500円、小中学生（5キロメートル）1,000円。申込は7月1日から7月31日、定員を超えたら抽選。みらい産業フェア（10月）。イベント情報は「広報みらい」・公式サイト・「みらいナビ」のカレンダー。
- 年末年始（12月29日から1月3日）はほとんどの公共施設が休館（個別ページに従う）。

### 7.13 住まい・環境・上下水道・交通（town）

- **水道**（上下水道局 お客さまセンター 000-0000-3800）：使用開始・中止の連絡は使用日の3日前まで（公式サイトは24時間、電話は受付時間内）。検針は2か月に1回。**水道料金**（口径13ミリメートル・2か月分・税込）：基本料金1,760円（10立方メートルまで含む）。従量料金（1立方メートルあたり）：11〜20立方メートル 150円、21〜40立方メートル 190円、41〜100立方メートル 230円、101立方メートル以上 270円。**下水道使用料**（2か月分）：基本 1,100円（10立方メートルまで）、11〜20立方メートル 100円、21〜40立方メートル 130円、41〜100立方メートル 160円、101立方メートル以上 190円（1立方メートルあたり）。水道料金と下水道使用料は同じ請求書。
- **支払方法**：口座振替（2か月ごとに110円割引）、コンビニエンスストア、金融機関、クレジットカード、スマートフォン決済。納期限は検針の約1か月後。滞納が続くと給水停止（納期限の翌日から約2か月）。
- **漏水**：宅地内の漏水を修理した場合、申請により下水道使用料の一部を減額（漏水量の2分の1、修理完了から3か月以内に、指定給水装置工事事業者の修理証明書を添えて）。**断水・濁り**：公式サイトと「みらいナビ」に掲載。濁りは蛇口を開けて10分程度水を流す。**緊急**（道路の漏水、断水）は24時間受付。
- **下水道**：下水道の整備地域では、くみ取り式トイレ・浄化槽から下水道への接続（水洗化）工事の補助：工事費の2分の1、上限100,000円（くみ取り便所の場合）。**合併処理浄化槽**の設置補助（下水道の計画区域外）：5人槽 332,000円、7人槽 414,000円、10人槽 548,000円（上限）。
- **道路・公園**：道路の穴や破損の通報は、道路管理課（000-0000-2102）、緊急（陥没・倒木・冠水）は24時間 000-0000-1620、またはみらいナビの「通報」。街灯の球切れ（市の道路照明）も同じ。道路占用許可（工事・看板・足場）：道路管理課に申請（手数料は占用物・期間による）。**除雪**：星ヶ原区ほか、降雪10センチメートル以上で除雪車が出動。凍結防止剤は各区役所・町内会で配布（無料）。公園：ボール遊び・花火・犬の放し飼い・たき火は禁止。公園愛護会（地域団体）に参加できる。
- **市営住宅**：募集は年4回（5月、8月、11月、2月）。入居資格：市内に住所があるか勤務、同居親族がいる、収入が月額158,000円以下（一般世帯。60歳以上・障がい者世帯などは214,000円以下）、住宅に困窮、市税の滞納がない。**家賃**は収入と広さに応じて月額21,000円から60,000円。保証人は不要。申込は住宅政策課または区役所。抽選。
- **空き家**：空き家バンク（売りたい・貸したい物件を登録。利用者は無料、登録は所有者が住宅政策課へ）。**解体補助**：老朽化した空き家の解体費の2分の1、上限50万円。**住宅リフォーム補助**：市内業者による工事費の10%、上限10万円（工事費20万円以上）。**太陽光発電・蓄電池補助**：蓄電池（1キロワット時あたり20,000円、上限100,000円）、太陽光発電（1キロワットあたり20,000円、上限80,000円）。環境保全課。
- **騒音・悪臭**：環境保全課（000-0000-1105）。工場・事業所は規制基準あり。近隣のトラブルは市が間に入ることはできず、当事者同士の話し合いを助言する（市は、民事上の紛争の判断・仲裁はしない）。
- **市営バス・市営地下鉄**（みらい市交通局 000-0000-3600）：市営バス均一運賃 大人220円・小児110円。市営地下鉄は初乗り 大人190円（2区間）から、小児は半額。ICカード「みらいパス」で乗り継ぎ割引（バスと地下鉄の乗り継ぎで60円引き）。障害者手帳の割引：本人（と介護者）は半額。
- **みらい巡回バス**（白鷺区・星ヶ原区の生活路線）：1乗車200円、65歳以上100円、小学生以下は無料。平日・土曜の運行、日曜・祝日は運休。
- **市営駐輪場**：定期利用 月額1,500円（学生1,000円）、一時利用 1日100円。中央区・汐見区・若草区の駅周辺に15か所。
- **建築・都市計画**：用途地域などの確認（公式サイトの都市計画情報、都市計画課の窓口。無料）、建築確認申請は建築指導課または民間の確認検査機関。

### 7.14 事業者・産業・入札（business）

- 窓口：産業振興課（sangyo）、契約課（keiyaku）、保健所食品衛生課（shokuhin）、農業委員会事務局（nogyo）、みらいスタートアップ窓口（startup）。
- **創業支援**：みらいスタートアップ窓口（産業振興センター）で相談（予約制、無料、1回45分）。創業補助金：創業に必要な経費の2分の1、上限50万円（創業から1年以内、市内に事業所、事前に相談が必要）。受付は年2回（4月、10月）。法人設立や開業届は国・県の手続き（税務署、法務局）で、市の窓口では扱わない。市への届出：法人設立の届出（市民税課）、事業所の開設届（産業振興課）。
- **制度融資**（中小企業向け）：運転資金・設備資金（上限は個別）、信用保証料の補助（全額または2分の1）。金融機関、産業振興課に相談。
- **展示会出展補助**：展示会出展費の2分の1、上限20万円（年度1回）。
- **入札参加資格**：工事、測量・建設コンサルタント、物品・役務の3区分。有効期間2年（偶数年度の4月1日から2年）。**定期受付**は偶数年の10月から11月（次回は令和10年）。追加受付は年度の4月と10月。申請は電子申請（契約課）。変更届（商号・住所・代表者の変更）は変更から30日以内。電子入札システム：利用登録（ICカード・電子証明書、申請は契約課）。入札結果・予定価格は事前公表または入札後に公式サイトで公表（入札情報公開システム）。**少額の随意契約**：工事・製造250万円以下、物品の買入れ160万円以下、役務等100万円以下（複数の見積り）。
- **飲食店営業許可**：保健所食品衛生課に申請（事前相談が必要）。施設検査のあと、許可証。新規手数料18,000円、更新手数料（有効期間8年）10,000円。食品衛生責任者（講習修了が必要。講習の実施は県の食品衛生協会）。営業届出（許可不要の食品営業）：保健所に届出、手数料なし。
- **事業系ごみ・産業廃棄物**：事業系一般廃棄物は許可業者への委託またはクリーンセンターへ搬入（10キログラムごとに240円）。産業廃棄物は市では扱わず、許可を受けた処理業者へ（県の窓口で許可）。
- **農業**：農地の売買・貸借（農地法第3条許可）：農業委員会に申請。毎月10日締切、総会で審査。下限面積は50アール。**新規就農者支援**：就農準備資金（年間最大150万円、最長2年）、経営開始資金（年間最大150万円、最長3年）、新規就農者相談（産業振興課）。
- **観光事業者支援**：みらい市観光協会（会員登録、イベント出店）。観光パンフレット・外国語パンフレットの配布。
- **市の仕事相談コーナー**：「みらい仕事相談センター」（産業振興課内）。求職・転職の相談、履歴書の書き方、面接対策セミナー（無料）。

---

## 8. 英語ページ（Living in Mirai City）

外国人住民向けの小さなサブセット（約40ページ）。`/en/<category>/<slug>.html`。カテゴリは日本語と同じスラッグを使うので、`fields.label=waste` のようなラベルが両言語に付く。

- 書き方：平易な英語（短い文、専門用語は日本語の用語を括弧書きで添える：例 "resident record (jūminhyō)"）。見出しは自然な疑問文か手続き名（"How do I register my address when I move to Mirai City?"）。最初の段落が答え。
- 数字・金額・日付・窓口は日本語ページの設定と**完全に一致**させる（金額は円のまま ¥ ではなく "yen" を使う：例 "300 yen"）。
- お問い合わせ先ブロックは build.py が英語の列（name_en, address_en, hours_en）で生成する。通訳が必要なときは、みらい国際交流センター（kokusai）を `contact:` に追加する。
- フロントマターは `lang: en`、`category` は日本語と同じ。長さは英語では**400〜1500文字**（文字数）。
- 各ページは対応する日本語ページがある場合、同じ事実を言い換えて書く（スラッグは英語ページ側の一覧に従う）。

### [en:resident] Residency, Certificates and City Hall

1. `moving-in` ― Registering your address when you move to Mirai City
2. `moving-out` ― Moving out of Mirai City
3. `moving-within-city` ― Moving to a new address within the city
4. `residence-card` ― Residence card and address registration for foreign residents
5. `my-number-card` ― Getting and using a My Number Card
6. `resident-record` ― Getting a copy of your resident record (jūminhyō)
7. `seal-registration` ― Registering a seal and getting a seal certificate
8. `ward-offices` ― Ward office locations and phone numbers
9. `office-hours` ― City Hall and ward office opening hours
10. `international-center` ― Consultation in your language: Mirai International Exchange Center

### [en:waste] Garbage and Recycling

1. `sorting-guide` ― How to sort your garbage
2. `collection-days` ― Finding your garbage collection days
3. `designated-bags` ― Garbage bags: types and prices
4. `bulky-waste` ― Throwing away furniture and large items
5. `home-appliances` ― Throwing away air conditioners, TVs, refrigerators and washing machines
6. `moving-out-garbage` ― Large amounts of garbage when moving

### [en:insurance] Health Insurance and Pension

1. `national-health-insurance` ― Joining National Health Insurance
2. `national-pension` ― National Pension: enrollment and exemption
3. `health-insurance-card` ― Using your insurance with a My Number Card

### [en:health] Health and Medical Care

1. `clinics-and-emergency` ― What to do when you are sick at night or on a holiday
2. `vaccinations` ― Vaccinations for children and seniors
3. `health-checkups` ― Health checkups and cancer screening

### [en:childcare] Childcare and Child Support

1. `birth-registration` ― Registering a birth
2. `child-allowance` ― Child allowance
3. `daycare-application` ― Applying for daycare

### [en:education] Education and Schools

1. `school-enrollment` ― Enrolling a child in public school
2. `school-lunch` ― School lunch and school fees
3. `japanese-classes` ― Japanese language classes and support

### [en:safety] Disaster Prevention, Safety and Consumer Affairs

1. `emergency-numbers` ― Emergency phone numbers (110, 119, #7119)
2. `disaster-alerts` ― Getting disaster alerts in English
3. `evacuation-shelters` ― Evacuation shelters
4. `earthquake` ― What to do in an earthquake
5. `typhoon-flood` ― What to do in a typhoon or flood
6. `consumer-trouble` ― Consumer problems and scams

### [en:town] Housing, Environment, Water and Transport

1. `water-service` ― Starting and paying for water service
2. `public-transport` ― City buses and subways
3. `municipal-housing` ― Applying for municipal housing

### [en:facility] Facilities, Culture and Sports

1. `library` ― Using the city library
2. `sports-center` ― Using the sports center and pool

### [en:tax] Taxes and Payments

1. `resident-tax` ― Resident tax: who pays and how

### [en:lifeevent] Life Events

1. `marriage-registration` ― Registering a marriage

---

## 9. 品質チェックリスト（提出前）

- [ ] タイトルは疑問文か手続き名。最初の段落で答えが完結している。
- [ ] 数字（金額・期限・時間）はすべてこの設定集と一致。
- [ ] 本文に「お問い合わせ先」ブロックを書いていない（自動で付く）。
- [ ] 電話番号は `000-0000-NNNN`（または 110・119・#7119・#8000・188・189）。URL は `.example`。
- [ ] 対象外トピック（第6章）に触れていない。
- [ ] 長さ（h1 + 本文 + お問い合わせ先）が400〜1500字。
- [ ] `python3 content-src/build.py` がエラーなく通る。


## 10. 執筆時に追加された詳細（正）

ページ執筆時に追加され、複数のページが前提にしている詳細。以降の加筆・修正はこの内容に合わせる（第1章・第7章に書かれた事実が優先）。

**窓口の共通事項**
- 日曜窓口（中央区役所区民課、第2・第4日曜日9時から12時）で扱うのは、住民票・印鑑登録証明書・戸籍証明書の交付、マイナンバーカードの交付（予約制）、転入・転出・転居・世帯変更の届出のみ。所得・課税証明書は日曜窓口では取れない（平日の窓口かコンビニ交付）。
- 木曜日は区民課・保険年金課・納税課などが19時まで開く。

**insurance（保険・年金）**
- 出産育児一時金・療養費・葬祭費の申請期限は、出産日・支払日・死亡日のそれぞれ翌日から2年以内。葬祭費の支給は申請から約1か月。療養費の審査は1〜3か月。
- 限度額適用認定証は、申請した月の初日から有効で、最長で次の7月31日まで。
- 2割負担になる方への配慮措置は、1か月の外来の負担増を3,000円までに抑える（3年間）。
- 国民年金の学生納付特例などの追納は、10年以内。産前産後の免除は、出産予定日の6か月前から届出ができる。

**lifeevent・health（暮らしの手続き・保健）**
- 離婚後も結婚していたときの氏を使い続ける届出は、離婚した日から3か月以内に区民課へ。
- 犬の登録は、飼い始めてから30日以内（手数料3,000円、生涯に1回）。
- 帯状疱疹ワクチンの対象は、65歳になる方とその後の5歳ごとの節目（70歳、75歳など）の方、および60歳以上で一定の障がいのある方。

**tax（税）**
- 固定資産税の免税点は、同じ市内に持つ資産の評価額の合計で判定する（土地30万円、家屋20万円、償却資産150万円）。
- 家屋滅失届は、1月1日の時点で家屋がなくなっていればその年度から課税されない。
- 災害による減免の申請は、被害を受けた日から3か月以内（罹災証明書の交付を待たずに申請できる）。

**elderly（高齢者・介護）**
- 介護保険料の年額は、毎年4月に前年の所得で段階を判定し、7月上旬に通知する。

**education（教育）**
- 就学援助の通学用品費は小学校2,270円・中学校3,370円、校外活動費は小学校1,600円・中学校2,310円（それぞれ年額の上限）。

**childcare（子育て）**
- 学童保育の利用料の減免は半額（月額7,000円の区分で3,500円）。
- 産後ケアの訪問型は1回1,000円（住民税非課税世帯も同額）。

**town（まち・住まい）**
- 市営住宅の申込は、募集月の1日から15日まで。
- 道路の占用許可は、占用を始める日の14日前までに申請。
- 下水道への水洗化補助は、浄化槽から切り替える場合の上限50,000円。
- 住宅リフォーム補助は、工事費20万円以上で費用の10%、上限10万円。空き家の解体補助は、vacant-house-demolition の表のとおり。

**facility（施設）**
- 施設使用料の減免団体の登録は生涯学習課、学校開放の団体登録はスポーツ振興課（年度初め）、市民農園の申込は産業振興課（10月1日から31日）。

---

## 11. 表から生成するページ（施設・地区ページ。第1章〜第10章の次に参照する）

**生成ページ（約2,400ページ・日本語のみ）** は、手書きのQ&Aページとは別に、`content-src/data/*.csv` の表から `content-src/gen_pages.py` が作ります。ここでの数・名称・時間は、第1章〜第10章に書かれていない部分の**新しい正**です。第1章〜第10章と食い違うときは、第1章〜第10章が優先です（表を直します）。生成ページの書き方（本文の型・長さ）は第2章に従い、金額・期限・手続きは再掲せず、手書きページへ `slug:` で案内します。

### 11.1 登録表（build.py が読みます。表の書式を変えないこと）

生成ページの種類（ファミリー）。`prefix` はスラッグの先頭（`<prefix>-<表のid>`）、`contact` は問い合わせ先（第3章のキー。`@区` は掲載の区の区役所だけを表示）、`pages` は生成するページ数です。

<!-- build:families -->
| key | prefix | category | contact | pages |
|---|---|---|---|---|
| trash-town | trash | waste | shigen | 320 |
| district-town | district | education | gakumu | 320 |
| school | school | education | gakumu | 172 |
| club | club | childcare | hoiku,ward-kodomo@ | 118 |
| nursery | nursery | childcare | hoiku,ward-kodomo@ | 260 |
| sickcare | sickcare | childcare | hoiku | 6 |
| kidsplaza | kidsplaza | childcare | ward-kodomo@ | 7 |
| park | park | facility | doro | 160 |
| center | center | facility | shogaigakushu | 38 |
| library | library | facility | library | 12 |
| farm | farm | facility | sangyo | 10 |
| shelter | shelter | safety | bosai | 210 |
| welfare-shelter | welfareshelter | safety | bosai,ward-fukushi@ | 40 |
| hazard-town | hazard | safety | bosai | 320 |
| clinic | clinic | health | hokenjo,ward-center@ | 160 |
| hokatsu | hokatsu | elderly | hokatsu,ward-fukushi@ | 42 |
| salon | salon | elderly | ward-fukushi@ | 120 |
| station | station | town | kotsukyoku | 45 |
| bikepark | bikepark | town | kotsu | 15 |
| housing | housing | town | juutaku | 60 |
<!-- /build:families -->

表（`content-src/data/`）の行数。build.py と gen_pages.py の検査が、この数と実際のCSVの行数、および第7章の数を照合します。

<!-- build:tables -->
| file | rows |
|---|---|
| wards.csv | 7 |
| towns.csv | 320 |
| schools.csv | 172 |
| nurseries.csv | 260 |
| childcare_misc.csv | 13 |
| parks.csv | 160 |
| centres.csv | 38 |
| libraries.csv | 12 |
| farms.csv | 10 |
| welfare_shelters.csv | 40 |
| clinics.csv | 160 |
| hokatsu.csv | 42 |
| salons.csv | 120 |
| stations.csv | 45 |
| bike_parking.csv | 15 |
| housing.csv | 60 |
<!-- /build:tables -->

### 11.2 町名（towns.csv）

- 市内の町名は**320町**（中央区55、汐見区45、緑ヶ丘区55、東雲区40、白鷺区45、若草区60、星ヶ原区20）。町名は市内で重複しません。町ごとに `ward`、読み、丁目の数（0は丁目なし）、想定される災害（`hazards`）、集積所の数、通学区域（小学校。丁目で2校に分かれる町が一部あります）を持ちます。
- 第1章・第3章・第7章に出る所在地の町（未来町、みらい通り、健康町、若葉町、学園町、防災町、駅前町、水道町、福祉町、文化町は中央区。潮見町、科学町は汐見区。丘の上町は緑ヶ丘区。曙町、臨海町、緑町は東雲区。川端町、動物園通りは白鷺区。若草台は若草区。高原町は星ヶ原区）は、その区の町として表に入っています。
- 想定される災害は第7.11の区分に従います：津波は汐見区の一部の町だけ（汐見区役所のある潮見町は津波避難ビルの町なので必ず含む）、高潮は汐見区・東雲区、洪水は汐見区（汐見川）・白鷺区（みらい川）、土砂災害は星ヶ原区・緑ヶ丘区の一部、内水はどの区にもあります。積雪が多いのは星ヶ原区です。

### 11.3 学校・避難所・施設の数と決まり

- **学校**（schools.csv）：市立小学校118校、中学校54校（第7.7）。学区は町ごと（towns.csv）で、中学校は小学校の学区の集まりです。第7.11の代表的な避難所の学校（みらい中央小学校、汐見小学校、緑ヶ丘中学校、東雲小学校、白鷺中学校、若草台小学校、星ヶ原小学校）は所在地の丁目まで第7.11のとおりです。
- **学童保育**：小学校ごとに1クラブ（118クラブ）。時間・利用料・申込は第7.6のとおり。
- **保育所等**（nurseries.csv）：認可保育所、認定こども園、小規模保育事業（0歳から2歳のみ、定員6人から19人、3歳からの受け入れ先として同じ区の連携施設がある）の260施設。保育時間は標準時間7時から18時、延長保育は19時まで（第7.6）。入所の月齢、定員、特色は表の値。
- **病児保育**（第7.6の「市内6か所」）は中央区から若草区までの6区に1か所ずつ、**みらいキッズひろば**は各区1か所（7か所）。ひろばの開館は月曜日から金曜日の9時30分から15時30分（祝日・年末年始は休み）。
- **指定避難所210か所**（第7.11の「約210か所」を210とする）＝市立小学校・中学校172校＋区民センター・市民センター38か所。**福祉避難所40か所**（高齢者施設・障がい者施設など）。福祉避難所へは、まず指定避難所へ避難し、市が受入れを調整します（直接向かわない。`welfare-shelter` のとおり）。津波の想定区域にある避難所は津波のときは使えず、高台か津波避難ビルへ。洪水・高潮の想定区域にある避難所は、浸水のときは2階以上を使います。土砂災害の想定区域にある避難所は、土砂災害のおそれがあるときは使いません。
- **区民センター・市民センター**（第7.12の「各区に1か所以上」）：38か所（中央区9、汐見区6、緑ヶ丘区6、東雲区5、白鷺区5、若草区6、星ヶ原区1）。各区の「◯◯区民センター」と町ごとの「◯◯市民センター」。開館は毎日9時から21時30分、休館は第1月曜日（祝日の場合は翌平日）と年末年始。使用料は第7.12のとおり（会議室（小）300円、（中）500円、ホール（200人）1時間1,500円。ホールがあるセンターだけ）。5月から9月は「クーリングシェルター」。
- **図書館**（第7.12の「区の図書館7館＋分館5館」）：区の図書館は各区1館（開館9時30分から19時、月曜休館、年末年始休館。第7.12のとおり）。分館5館（中央区、若草区、緑ヶ丘区、汐見区、東雲区に1館ずつ）は9時30分から17時、月曜休館、年末年始休館。中央図書館は第3章の表。
- **公園**（parks.csv）：160か所。第7.11の広域避難場所7か所（未来中央公園、汐見埠頭公園、緑ヶ丘総合公園、東雲運動公園、白鷺河川敷公園、若草中央公園、星ヶ原スポーツ広場）を含みます。ボール遊び、花火、犬の放し飼い、たき火は禁止（第7.13）。テニスコートは10公園（第7.12の「10か所」）。
- **市民農園**：10か所（白鷺区3、緑ヶ丘区2、中央区・汐見区・東雲区・若草区・星ヶ原区に各1）。1区画約10平方メートル、年額6,000円、申込は10月1日から31日（第7.12・第10章）。
- **地域包括支援センター**：42か所（第7.9）。町ごとの担当が決まっていて、平日8時30分から17時15分。**みらいいきいきサロン**：120か所（第7.9。週1回、参加費は1回100円）。町ごとに最大1か所。
- **協力医療機関**（clinics.csv）：160か所。予防接種・健診を実施する医療機関（第7.10）。実施する接種・検診、診療時間、休診日は表の値（個別の診療方針は載せない）。
- **市営地下鉄**：3路線45駅（みらい線15駅＝若草区・中央区、汐見線15駅＝中央区・汐見区、みどり線15駅＝緑ヶ丘区・東雲区・白鷺区。星ヶ原区には地下鉄はない）。初乗りは第7.13のとおり。時刻表・乗換案内は載せない（第6章）。**市営駐輪場**：15か所（第7.13）、すべて中央区（7）・汐見区（4）・若草区（4）の地下鉄の駅前。
- **市営住宅**（housing.csv）：60団地（募集・家賃・入居資格は第7.13・第10章のとおり。団地ごとの家賃は月額21,000円から60,000円の範囲）。

### 11.4 表の追加・修正のルール

- 町・施設を増やす・減らすときは、CSV、第11.1の2つの表の数、第7章の数（学校118・54、避難所210・40、包括42、サロン120、図書館7＋5、駐輪場15、農園10、病児保育6）を**同時に**直します。`python3 content-src/build.py --check` がずれを検出します。
- CSVはUTF-8・カンマ区切り。複数の値は `;` で区切ります。電話番号は表に書きません（ページの問い合わせ先は第3章の部署）。
- 表の初版は `content-src/seed_tables.py` が作りましたが、いまの正はCSVです。手で直した表を `--force` で上書きしないこと。

### 11.5 一般の質問に答える手書きページと、生成ページの住み分け（検索のための書き方）

町・施設の生成ページは、同じ型のページが数百ページ並びます。「ごみの収集日は」「保育所の延長保育」のような一般の質問で、それらが手書きの基本ページより上に出ないように、次の決まりに従います（`bench/questions-generic.jsonl` で確かめます）。

- **生成ページのタイトルと書き出しは、町・施設の名前から始める。** 一般の質問の言い回し（「ごみの収集日は何曜日ですか」「小学校の学区」など）を見出しにしない。町ごとの収集の曜日は、区ごとの曜日（第7.1）と同じで、同じ区の町は同じ文になるため、タイトルは「◯◯町（◯◯区）の集積所と収集の曜日」とし、書き出しは町の丁目の数と集積所の数から始める。
- **生成ページは、一般の質問の言い回しを、そのままの形で繰り返さない。** 手書きページへのリンクの文字は、手書きページのタイトルとは別の言い方にする（例：「区ごとの収集曜日の一覧」「粗大ごみの申込方法」「階層ごとの利用料金」「危険区域を示した地図の入手方法」「◯◯小学校に通う町」）。キーワード検索（半分）は、質問の語をそのまま含むページを全部拾うため、数百ページが同じ言い回しを含むと手書きページが埋もれる。町の名前を含む質問（「◯◯町のごみ収集日」）に答えるため、町の名前につけた言い回しは、町のページの見出しに1回だけ置く。
- **一般の質問に答える手書きページは、人が入力する言い回しを、タイトルか最初の文にそのまま入れる。** 例：`collection-days`（ごみの収集日は何曜日ですか）、`daycare-extended`（保育所の延長保育）、`school-districts`（小学校の学区）、`emergency-clinic`（休日診療）、`bicycle-parking`（駅の近くに自転車を置きたい）。事実（金額・日付・窓口）は変えない。
- 区ごとの一覧ページ（町・施設を区でまとめた7ページ×十数種類）も試したが、一般の質問の上位5件は変わらず、手書きページの順位を下げる例（予防接種、地域包括支援センター）があったため、作らない。
