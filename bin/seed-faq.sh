#!/usr/bin/env bash
# Seed labels, related content, related queries and enough search-log history
# for popular words, for the fictional Mirai City demo site.
#
# popular_words reads the SUGGEST index, not the documents. It needs
# suggest.searchlog=true (default), accumulated search logs, AND a suggest
# updater run. A fresh instance always returns [] until all three happen.
#
# Run this AFTER bin/register-faq-crawl.sh has finished at least one crawl
# (labels are backfilled onto already-indexed documents via the
# label_updater scheduled job, so a prior crawl is not strictly required,
# but search-log seeding below is only meaningful once documents exist).
set -euo pipefail

usage() {
  cat <<'EOF'
seed-faq.sh — seed labels, related content, related queries, and search-log
history for the helpdesk theme demo (via fessctl). Searching for the popular
words does not call the LLM: the AI summary is a separate request.

Usage:
  FESS_ACCESS_TOKEN=<token> ./bin/seed-faq.sh [options]

Options:
  --no-labels           Skip label registration
  --no-related          Skip related-content / related-query registration
  --no-searchlog        Skip search-log seeding + suggest update
  -h, --help            Show this help and exit

Environment:
  SEED_ROUNDS        Search-log seeding rounds, one minute apart (default: 2;
                     must reach suggest.popular.word.query.freq)
  FESS_ENDPOINT      Fess base URL (default: http://localhost:8080)
  FESS_ACCESS_TOKEN  Admin-api access token (required; consumed by fessctl)

Requirements: fessctl (https://github.com/codelibs/fessctl), curl, python3.
EOF
}

die() { echo "Error: $*" >&2; exit 1; }

do_labels=1
do_related=1
do_searchlog=1
while [ $# -gt 0 ]; do
  case "$1" in
    --no-labels)     do_labels=0; shift;;
    --no-related)    do_related=0; shift;;
    --no-searchlog)  do_searchlog=0; shift;;
    -h|--help)       usage; exit 0;;
    *)               usage >&2; die "unknown argument: $1";;
  esac
done

command -v fessctl >/dev/null 2>&1 || die "fessctl not found. Install with: pipx install fessctl (or: uv tool install fessctl). See https://github.com/codelibs/fessctl"
command -v curl    >/dev/null 2>&1 || die "curl not found."
command -v python3 >/dev/null 2>&1 || die "python3 not found."
[ -n "${FESS_ACCESS_TOKEN:-}" ] || die "FESS_ACCESS_TOKEN is not set (an admin-api access token, see /admin/accesstoken/)."
: "${FESS_ENDPOINT:=http://localhost:8080}"; export FESS_ENDPOINT

now_ms() { python3 -c 'import time; print(int(time.time()*1000))'; }

check_status() {
  # Reads a fessctl JSON response on stdin; exits non-zero (with the fessctl
  # message on stderr) unless response.status == 0. Prints nothing on success.
  python3 -c '
import sys, json
d = json.load(sys.stdin).get("response", {})
if d.get("status") != 0:
    sys.stderr.write("fessctl: " + str(d.get("message", "request failed")) + "\n")
    sys.exit(1)
'
}

# registered <fessctl command> <field>: the <field> of every item that command
# lists, one per line. Fails when the list cannot be read, so that a failed
# lookup is never mistaken for "nothing registered yet" (which would duplicate
# every item).
registered() {
  fessctl "$1" list -o json | python3 -c '
import sys, json
d = json.load(sys.stdin).get("response", {})
if d.get("status") != 0:
    sys.stderr.write("fessctl: " + str(d.get("message", "list failed")) + "\n")
    sys.exit(1)
for s in d.get("settings", []):
    print(s.get(sys.argv[1], ""))
' "$2"
}

# already <registered output> <key>: succeeds when <key> is one of its lines.
already() { grep -qxF -- "$2" <<<"$1"; }

# ---------------------------------------------------------------------------
# 1. Labels — power both the home view category tiles and the facet sidebar
#    Category group (query.facet.fields=label). included_paths match both
#    the /ja/ and /en/ copy of each category, so one label covers both
#    languages. Value is the identifier used in fields.label=<value>; name
#    is only the display text.
# ---------------------------------------------------------------------------
if [ "$do_labels" -eq 1 ]; then
  echo "== Registering labels =="

  # A re-run creates only the labels whose value is not registered yet.
  existing_labels=$(registered labeltype value)

  create_label() {
    local name="$1" value="$2" sort_order="$3"; shift 3
    local paths=("$@")
    if already "$existing_labels" "$value"; then
      echo "  ${name} (value=${value}): already registered; skipping"
      return 0
    fi
    local args=(--name "$name" --value "$value" --version-no 0 --sort-order "$sort_order" --permission "{role}guest" --created-time "$(now_ms)")
    for p in "${paths[@]}"; do
      args+=(--included-path "$p")
    done
    echo "  ${name} (value=${value})"
    fessctl labeltype create "${args[@]}" -o json | check_status
  }

  # slug|name: the slug is the category of the page URL (/<lang>/<slug>/...) and
  # the label value; the name is the display text (content-src/BIBLE.md, section
  # 4). No locale is set (fessctl has no option for it): a label with a locale
  # would show only for the browsers that ask for that language, and one label
  # per category covers the ja and en pages.
  categories=(
    "waste|ごみ・リサイクル"
    "resident|住民登録・証明・市役所案内"
    "lifeevent|結婚・出産・引越し・おくやみ"
    "tax|税金・納付"
    "insurance|国民健康保険・年金"
    "childcare|子育て・保育"
    "education|教育・学校"
    "welfare|福祉・障がい・生活支援"
    "elderly|高齢者・介護"
    "health|健康・医療"
    "safety|防災・防犯・消費生活"
    "facility|施設・文化・スポーツ"
    "town|住まい・環境・上下水道・交通"
    "business|事業者・産業・入札"
  )
  order=0
  for category in "${categories[@]}"; do
    order=$((order + 1))
    create_label "${category#*|}" "${category%%|*}" "$order" "http://content/(ja|en)/${category%%|*}/.*"
  done

  # Labels are matched by URL at crawl time. Documents crawled BEFORE these
  # labels existed have no `label` field yet; the Label Updater job
  # (scheduled_job id: label_updater) re-evaluates label assignment for
  # already-indexed documents via an updateByQuery, without a re-crawl.
  echo "  Backfilling labels onto already-indexed documents (label_updater)..."
  fessctl scheduler start label_updater -o json | check_status || \
    echo "  WARNING: could not start label_updater (crawl may not have run yet); labels will still apply on the next crawl." >&2
fi

# ---------------------------------------------------------------------------
# 2. Related content ("best bets") — admin-written cards above the results.
#    RelatedContentHelper compares "regex:"-prefixed terms with a
#    case-sensitive Pattern.matches() (full string match) against the query,
#    so the English terms start with (?i).
#    The ja and en cards have their own terms, so each language gets its own
#    text. Plain text only: a link to /ja/... would resolve against Fess, not
#    the content site. The facts follow content-src/BIBLE.md.
# ---------------------------------------------------------------------------
if [ "$do_related" -eq 1 ]; then
  echo "== Registering related content =="

  # A re-run creates only the terms that are not registered yet.
  existing_content_terms=$(registered relatedcontent term)

  create_related_content() {
    local term="$1" content="$2" sort_order="$3"
    if already "$existing_content_terms" "$term"; then
      echo "  ${term}: already registered; skipping"
      return 0
    fi
    echo "  ${term}"
    fessctl relatedcontent create \
      --term "$term" \
      --content "$content" \
      --sort-order "$sort_order" \
      --created-time "$(now_ms)" \
      -o json | check_status
  }

  create_related_content 'regex:.*(ごみ.*(収集日|曜日|カレンダー)|収集日).*' \
    '<p><strong>ごみの収集日</strong>は区ごとに異なります。「みらいナビ」で住所を登録するか、公式サイトの「収集日カレンダー」で町名から調べられます。ごみは収集日の午前8時30分までに指定の集積所へ出してください。12月31日から1月3日は収集がお休みです（1月4日から再開）。わからないときはみらい市コールセンター（000-0000-0111、8時から21時）へ。</p>' 1

  create_related_content 'regex:.*(粗大|大型ごみ).*' \
    '<p><strong>粗大ごみ</strong>は申込制・有料です。粗大ごみ受付センター（000-0000-1151、平日8時30分から17時、土曜9時から12時。インターネットは24時間）に申し込み、コンビニエンスストアなどで買った「粗大ごみ処理券」（400円から3,000円）を品物に貼って、収集日の朝8時30分までに指定した場所へ出します。申込から収集まで約2週間（3月・4月は約3週間）です。</p>' 2

  create_related_content 'regex:.*住民票.*' \
    '<p><strong>住民票の写し</strong>は1通300円です。区役所の区民課の窓口（平日8時30分から17時15分、木曜日は19時まで）で、本人確認書類を持って請求してください。マイナンバーカードがあれば、コンビニ交付（1通200円、6時30分から23時）も使えます。毎月第2・第4日曜日の9時から12時は、中央区役所の区民課でも交付します。</p>' 3

  create_related_content 'regex:.*(転入|引越|引っ越し).*' \
    '<p><strong>転入届</strong>は、引っ越した日から14日以内に、新しい住所の区役所区民課へ届け出てください。転出証明書（マイナンバーカードで転出届をした人は不要）、本人確認書類、マイナンバーカード（お持ちの場合）が必要です。マイナポータルで転出届と転入予約を同時にすると、窓口の待ち時間が短くなります。</p>' 4

  create_related_content 'regex:(?i).*((garbage|trash|rubbish).*(day|schedule|collection)|collection (day|schedule)).*' \
    '<p><strong>Collection days</strong> differ by ward. Register your address in the Mirai Navi app, or look up your town in the "collection calendar" on the official site. Put garbage out at the designated collection point by 8:30 a.m. on the collection day. There is no collection from December 31 to January 3 (it resumes on January 4). For help, call the Mirai City Call Center (000-0000-0111, 8:00-21:00).</p>' 5

  create_related_content 'regex:(?i).*(bulky|oversized|large item).*' \
    '<p><strong>Bulky waste</strong> is collected by reservation and for a fee. Book with the Bulky Waste Reception Center (000-0000-1151; weekdays 8:30-17:00, Saturdays 9:00-12:00 by phone, online 24 hours), buy a bulky-waste ticket (400 to 3,000 yen) at a convenience store, stick it on the item and put it out by 8:30 a.m. on the collection day. Collection takes about 2 weeks from the booking (about 3 weeks in March and April).</p>' 6

  create_related_content 'regex:(?i).*(resident certificate|certificate of residence|residence certificate).*' \
    '<p>A <strong>copy of the resident record</strong> (jumin-hyo) costs 300 yen at the Resident Services Division of your ward office (weekdays 8:30-17:15, until 19:00 on Thursdays); bring identification. With a My Number Card you can also get it at a convenience store (200 yen, 6:30-23:00). On the 2nd and 4th Sundays of each month, 9:00-12:00, the Chuo Ward office also issues it.</p>' 7

  create_related_content 'regex:(?i).*(moving in|move in|moving to|change of address).*' \
    '<p>Report a <strong>move into Mirai City</strong> within 14 days of moving, at the Resident Services Division of the ward office for your new address. Bring your moving-out certificate (not needed if you reported the move out with a My Number Card), identification and your My Number Card if you have one.</p>' 8

  # -------------------------------------------------------------------------
  # 3. Related queries — each is OR-expanded into the actual search query
  #    (QueryStringBuilder.buildBaseQuery()) when a visitor's query equals the
  #    term (case-insensitive, whole query), so it changes which documents
  #    match and therefore which pages the AI summary is built from. They are
  #    synonym -> official-term pairs for that reason, not "see also" lists.
  #    See the README before adding more.
  # -------------------------------------------------------------------------
  echo "== Registering related queries (synonym -> official term; see README for the side effect) =="
  existing_queries=$(registered relatedquery term)
  create_related_query() {
    local term="$1" queries="$2"
    if already "$existing_queries" "$term"; then
      echo "  ${term}: already registered; skipping"
      return 0
    fi
    echo "  ${term} -> ${queries}"
    fessctl relatedquery create \
      --term "$term" \
      --queries "$queries" \
      --version-no 0 \
      --created-time "$(now_ms)" \
      -o json | check_status
  }
  create_related_query "大型ごみ" "粗大ごみ"
  create_related_query "引越し" "転入届"
  create_related_query "bulky trash" "bulky waste"
fi

# ---------------------------------------------------------------------------
# 4/5. Search-log seeding + suggest update — popular_words needs actual
#    search-log history AND a suggest_indexer run; neither alone is enough.
#
#    THE NON-OBVIOUS PART: a query only counts as "popular" once its
#    queryFreq clears suggest.popular.word.query.freq (the overlay sets 2;
#    PopularWordsRequest.buildQuery() in fess-suggest adds
#    range(query_freq).gte(threshold)). queryFreq is not "times searched":
#    SuggestHelper.indexFromSearchLog() counts an API search again only when
#    the same client IP sent the same word more than one minute
#    (searchStoreInterval) after the last counted one. Repeating a query in a
#    tight loop therefore always yields queryFreq=1 — so each round below
#    issues every query once, and the rounds are one minute apart.
# ---------------------------------------------------------------------------
if [ "$do_searchlog" -eq 1 ]; then
  rounds="${SEED_ROUNDS:-2}"
  echo "== Seeding search-log history (${rounds} rounds, one minute apart; takes about $(( (rounds - 1) * 61 ))s) =="
  queries=(
    "ごみ収集日" "粗大ごみ" "住民票" "転入届" "マイナンバーカード" "児童手当"
    "保育所" "国民健康保険"
    "garbage collection day" "bulky waste" "resident certificate" "child allowance"
  )
  total=0
  for round in $(seq 1 "$rounds"); do
    [ "$round" -gt 1 ] && sleep 61
    for q in "${queries[@]}"; do
      curl -s -o /dev/null -G "${FESS_ENDPOINT}/api/v2/search" --data-urlencode "q=${q}"
      total=$((total + 1))
    done
    echo "  round ${round}/${rounds}: issued ${#queries[@]} searches"
  done
  echo "  issued ${total} search requests (${#queries[@]} queries x ${rounds} rounds)"

  echo "  Rebuilding the suggest index from search logs (suggest_indexer)..."
  fessctl scheduler start suggest_indexer -o json | check_status
fi

echo "Done. Popular searches / category tiles / featured answers may take a"
echo "few seconds to appear while the scheduled jobs above finish running."
echo "Progress: ${FESS_ENDPOINT}/admin/scheduler/ — results: ${FESS_ENDPOINT}/"
