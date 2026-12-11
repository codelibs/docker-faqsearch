#!/usr/bin/env bash
# Measure search relevance: run the questions of bench/questions.jsonl against
# /api/v2/search (as a guest) and print recall and MRR per group.
#
# Each question names the page(s) that answer it (`expect`: "<lang>/<category>/<slug>",
# the URL without http://content/ and .html). `alt` lists pages that also answer
# it (the English twin of a Japanese page); they count only in the "ja (alt)" row.
# Questions of type "oos" are out of scope (BIBLE.md section 6): there is no right
# page, so only the number of hits is reported (fewer is better).
#
# Usage: bin/bench-search.sh [-u BASE_URL] [-f QUESTIONS_FILE] [-v]
#   -u  Fess URL (default http://localhost:8080)
#   -f  JSON Lines file, one question per line (default bench/questions.jsonl)
#   -v  also list the questions whose page is not in the top 5
#
# Every run is logged as search traffic. To keep the questions out of "Popular
# searches", set search.log=false in data/fess/opt/fess/system.properties while
# you measure, and set it back afterwards.
set -euo pipefail

base_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
url="http://localhost:8080"
file="${base_dir}/bench/questions.jsonl"
verbose=""
while getopts "u:f:vh" opt; do
  case "${opt}" in
    u) url="${OPTARG}" ;;
    f) file="${OPTARG}" ;;
    v) verbose=1 ;;
    *) sed -n '2,/^set -e/p' "$0" | sed '$d; s/^# \{0,1\}//'; exit 0 ;;
  esac
done
command -v jq >/dev/null || { echo "ERROR: jq is required." >&2; exit 1; }

results="$(mktemp)"
trap 'rm -f "${results}"' EXIT
while IFS= read -r line; do
  [ -n "${line}" ] || continue
  q="$(jq -r '.q' <<<"${line}")"
  resp="$(curl -fsSG "${url}/api/v2/search" --data-urlencode "q=${q}" -d num=100)" \
    || { echo "ERROR: search failed for: ${q}" >&2; exit 1; }
  jq -c --argjson hit "$(jq -c '{total: .response.record_count,
        urls: [.response.data[].url | sub("^http://content/"; "") | sub("\\.html$"; "")]}' <<<"${resp}")" '
    . as $q | ($hit.urls | to_entries) as $r
    | {id, q, lang, type, total: $hit.total,
       rank:  ([$r[] | select(.value as $u | $q.expect | index($u)) | .key + 1] | first),
       lrank: ([$r[] | select(.value as $u | ($q.expect + ($q.alt // [])) | index($u)) | .key + 1] | first)}
  ' <<<"${line}" >>"${results}"
done <"${file}"

jq -s -r --arg verbose "${verbose}" '
  def stats(f; k): [.[] | select(.type != "oos" and f)] as $s | ($s | length) as $n
    | if $n == 0 then empty else
      [ $n,
        ($s | map(select(.[k] == 1)) | length) / $n,
        ($s | map(select(.[k] != null and .[k] <= 5)) | length) / $n,
        ($s | map(if .[k] then 1 / .[k] else 0 end) | add) / $n ] end;
  def r3: . * 1000 | round / 1000;
  def row(name; s): s | "\(name)\t\(.[0])\t\(.[1] | r3)\t\(.[2] | r3)\t\(.[3] | r3)";
  "group\tn\ttop1\trecall@5\tMRR",
  row("all";            stats(true; "rank")),
  row("ja";             stats(.lang == "ja"; "rank")),
  row("en";             stats(.lang == "en"; "rank")),
  row("keyword";        stats(.type == "keyword"; "rank")),
  row("sentence";       stats(.type == "sentence"; "rank")),
  row("ja sentence";    stats(.lang == "ja" and .type == "sentence"; "rank")),
  row("en sentence";    stats(.lang == "en" and .type == "sentence"; "rank")),
  row("ja (with alt)";  stats(.lang == "ja"; "lrank"))
' "${results}" | column -t -s "$(printf '\t')"

jq -s -r --arg verbose "${verbose}" '
  ([.[] | select(.type == "oos")] as $o
    | "out of scope: \($o | map(select(.total == 0)) | length) of \($o | length) questions return nothing; hits per question: \($o | map(.total) | join(" "))"),
  (if $verbose != "" then
    (.[] | select(.type != "oos" and (.rank == null or .rank > 5)) | "not in top 5: \(.id) \(.q) (rank \(.rank // "-"))") else empty end)
' "${results}"
