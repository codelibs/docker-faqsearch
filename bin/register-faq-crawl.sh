#!/usr/bin/env bash
# Register the web crawl config for the local demo content service and run it.
#
# There is no precedent for this in the other docker-* repos: docker-codesearch
# registers a *data* config (fess-ds-git) and docker-docsearch punts to the admin
# UI. A demo that needs a human to click through /admin/webconfig/ before it shows
# anything is not a demo.
#
# Contract mirrors docker-codesearch/bin/register_github.sh: connection/auth use
# fessctl's own environment variables (FESS_ENDPOINT, FESS_ACCESS_TOKEN).
set -euo pipefail

usage() {
  cat <<'EOF'
register-faq-crawl.sh — register the demo WebConfig (http://content/) and crawl it (via fessctl).
An existing WebConfig of that name is updated to the settings below.

Usage:
  FESS_ACCESS_TOKEN=<token> ./bin/register-faq-crawl.sh [options]

Options:
  --depth N            Crawl depth (default: 4; hub index.html -> category index
                       /<lang>/<category>/ (numbered pages index-N.html, each
                       linking all its siblings) -> page; the hub links every
                       index page, so 2 would reach them all and 4 leaves a margin)
  --max-access-count N Maximum access count (default: 5000; the site has ~2,800
                       pages plus ~35 category index pages and the hub)
  --no-crawl           Register the WebConfig only; do not start the crawler
  --no-wait            Start the crawler but do not poll for completion
  -h, --help           Show this help and exit

Environment:
  VECTOR_JOB_CRON    Schedule for the Content Chunk Vector Indexer (default: "0 * * * *")
  MAX_WAIT           Seconds to wait for each of the two jobs, the crawl and the
                     vector job (default: 3600). Measured on 2,768 pages on a laptop
                     with 3 crawler threads: the crawl took 12-15 minutes and the
                     vector job about 6 minutes with either embedding model.
                     Raise it on a slower host if the job log shows a run that is
                     still going.
  CRAWL_THREADS      Crawler threads of the WebConfig (default: 3)
  CRAWL_INTERVAL_MS  Wait between two requests of a thread, in ms (default: 500;
                     fessctl's own default of 10000 would take hours for
                     2,800 pages)
  CONTENT_PUBLIC_URL Where the pages of the demo site are published (default:
                     the expanded copy next to CONTENT_ZIP_URL of .env.example).
                     The crawler fetches http://content/ inside Docker, which a
                     browser cannot open, so a path mapping makes the result
                     links point here.
Environment (consumed by fessctl):
  FESS_ENDPOINT      Fess base URL (default: http://localhost:8080)
  FESS_ACCESS_TOKEN  Admin-api access token (required)

Requirements: fessctl (https://github.com/codelibs/fessctl), python3.
EOF
}

die() { echo "Error: $*" >&2; exit 1; }

# --- parse arguments ---
depth=4
max_access_count=5000
crawl=1
wait_for_crawl=1
while [ $# -gt 0 ]; do
  case "$1" in
    --depth)              depth="${2:?--depth needs a value}"; shift 2;;
    --max-access-count)   max_access_count="${2:?--max-access-count needs a value}"; shift 2;;
    --no-crawl)           crawl=0; shift;;
    --no-wait)            wait_for_crawl=0; shift;;
    -h|--help)             usage; exit 0;;
    *)                     usage >&2; die "unknown argument: $1";;
  esac
done

# --- preflight checks ---
command -v fessctl >/dev/null 2>&1 || die "fessctl not found. Install with: pipx install fessctl (or: uv tool install fessctl). See https://github.com/codelibs/fessctl"
command -v python3 >/dev/null 2>&1 || die "python3 not found."
[ -n "${FESS_ACCESS_TOKEN:-}" ] || die "FESS_ACCESS_TOKEN is not set (an admin-api access token, see /admin/accesstoken/)."
: "${FESS_ENDPOINT:=http://localhost:8080}"; export FESS_ENDPOINT

name="faq-content"
target_url="http://content/"

# --- register the WebConfig, or bring an existing one (idempotent re-runs, an
#     install that predates a change of these settings) to the same settings ---
existing=$(fessctl webconfig list -o json 2>/dev/null | python3 -c '
import sys, json
try:
    d = json.load(sys.stdin)
except Exception:
    sys.exit(0)
name = sys.argv[1]
for s in d.get("response", {}).get("settings", []):
    if s.get("name") == name:
        print(s.get("id", ""))
        break
' "$name" || true)

# The hub page (index.html) and the category index pages (/<lang>/<category>/,
# its index.html, and the numbered index-N.html pages of a long category) are
# the crawl route: follow their links but do not index them. They list page
# titles, so as documents they would match almost any question, push real
# answers down and have no category label. The pattern is matched against the
# whole URL, so the pages themselves (http://content/ja/waste/bulky-waste.html,
# http://content/ja/childcare/nursery-n6-004.html) are not excluded.
webconfig_args=(
  --url "$target_url"
  --included-url "http://content/.*"
  --excluded-doc-url "http://content/(.*/)?(index(-[0-9]+)?\.html)?"
  --depth "$depth"
  --max-access-count "$max_access_count"
  --num-of-thread "${CRAWL_THREADS:-3}"
  --interval-time "${CRAWL_INTERVAL_MS:-500}"
  --permission "{role}guest"
)

# --- webconfig_result <verb> [noun]: check a fessctl create/update answer on stdin ---
webconfig_result() {
  python3 -c '
import sys, json
d = json.load(sys.stdin).get("response", {})
if d.get("status") != 0:
    sys.stderr.write("fessctl: " + str(d.get("message", "request failed")) + "\n")
    sys.exit(1)
print(sys.argv[1] + " " + sys.argv[2] + " id=" + str(d.get("id", "")))
' "$1" "${2:-WebConfig}"
}

if [ -n "$existing" ]; then
  echo "WebConfig already registered: ${name} (id=${existing}); updating it to the settings of this script."
  fessctl webconfig update "$existing" "${webconfig_args[@]}" -o json | webconfig_result Updated \
    || die "failed to update the WebConfig."
else
  echo "Registering WebConfig: ${name} -> ${target_url}"
  fessctl webconfig create --name "$name" "${webconfig_args[@]}" -o json | webconfig_result Created \
    || die "failed to create the WebConfig."
fi

# --- the links of the results: a path mapping for displaying (type D) turns the
#     crawled http://content/ into the published copy of the site, so that a click
#     on a result does not end on a host name only Docker knows ---
public_url="${CONTENT_PUBLIC_URL:-https://fess.codelibs.org/datasets/docker-faqsearch/mirai-city-content-20261211/}"
case "$public_url" in */) ;; *) public_url="${public_url}/";; esac
pathmap_regex="^http://content/"
pathmap_id=$(fessctl pathmap list -o json 2>/dev/null | python3 -c '
import sys, json
try:
    d = json.load(sys.stdin)
except Exception:
    sys.exit(0)
for s in d.get("response", {}).get("settings", []):
    if s.get("regex") == sys.argv[1]:
        print(s.get("id", ""))
        break
' "$pathmap_regex" || true)
if [ -n "$pathmap_id" ]; then
  echo "PathMapping already registered (id=${pathmap_id}); updating it to ${public_url}"
  fessctl pathmap update "$pathmap_id" --regex "$pathmap_regex" --replacement "$public_url" --process-type D -o json \
    | webconfig_result Updated PathMapping || die "failed to update the path mapping."
else
  echo "Registering PathMapping: ${pathmap_regex} -> ${public_url} (displaying)"
  fessctl pathmap create --regex "$pathmap_regex" --replacement "$public_url" --process-type D -o json \
    | webconfig_result Created PathMapping || die "failed to create the path mapping."
fi

if [ "$crawl" -ne 1 ]; then
  echo "Registered only (--no-crawl). Start the crawl later with: fessctl scheduler start default_crawler"
  exit 0
fi

# --- resolve the built-in Default Crawler scheduler id ---
scheduler_id=$(fessctl scheduler list -o json 2>/dev/null | python3 -c '
import sys, json
try:
    d = json.load(sys.stdin)
except Exception:
    sys.exit(0)
for s in d.get("response", {}).get("settings", []):
    if s.get("name") == "Default Crawler" or s.get("id") == "default_crawler":
        print(s.get("id", ""))
        break
' || true)
scheduler_id="${scheduler_id:-default_crawler}"

# --- latest_run <job name>: "<id> <status>" of the newest job-log row of that job ---
# Fess writes a run's job-log row from the job thread, after the start API has
# returned, so right after a start the newest row can still be the PREVIOUS run.
latest_run() {
  fessctl joblog list -o json 2>/dev/null | python3 -c '
import sys, json
try:
    d = json.load(sys.stdin)
except Exception:
    sys.exit(0)
# Newest entries are sorted first; report the newest run of this job.
for log in d.get("response", {}).get("logs", []):
    if log.get("job_name") == sys.argv[1]:
        print(log.get("id", ""), log.get("job_status", ""))
        break
' "$1" || true
}

# --- wait_job <job name> <id of the run before the start>: poll the job log until
#     a NEWER run of that job has finished; fails unless it finished ok ---
wait_job() {
  local job_name="$1" before="$2" max_wait="${MAX_WAIT:-3600}" elapsed=0 interval=5 run id status
  while [ "$elapsed" -lt "$max_wait" ]; do
    run=$(latest_run "$job_name")
    id="${run%% *}"; status="${run#* }"
    [ -n "$run" ] && [ "$id" != "$before" ] || status=""
    case "$status" in
      *[Rr]unning*|"") ;;
      ok)
        echo "${job_name} finished (job_status=ok)."
        return 0
        ;;
      *)
        echo "${job_name} did not succeed (job_status=${status}); check ${FESS_ENDPOINT}/admin/joblog/ and the Fess log." >&2
        return 1
        ;;
    esac
    sleep "$interval"
    elapsed=$((elapsed + interval))
    echo "  ...still running (${elapsed}s elapsed)"
  done
  echo "Timed out after ${max_wait}s waiting for ${job_name}; check ${FESS_ENDPOINT}/admin/joblog/" >&2
  return 1
}

crawl_before=$(latest_run "Default Crawler"); crawl_before="${crawl_before%% *}"
echo "Starting the Default Crawler (${scheduler_id})..."
fessctl scheduler start "$scheduler_id" -o json \
| python3 -c '
import sys, json
d = json.load(sys.stdin).get("response", {})
if d.get("status") != 0:
    sys.stderr.write("fessctl: " + str(d.get("message", "start failed")) + "\n")
    sys.exit(1)
' || die "failed to start the crawler."

if [ "$wait_for_crawl" -ne 1 ]; then
  echo "Crawl started (--no-wait). Progress: ${FESS_ENDPOINT}/admin/scheduler/ — results: ${FESS_ENDPOINT}/"
  exit 0
fi

echo "Waiting for the crawl to finish (polling job log)..."
wait_job "Default Crawler" "$crawl_before" || die "the crawl did not succeed. After an upgrade from the keyword-only version, scheduled jobs that still use the groovy script engine fail like this: see \"Updating\" in the README."

# --- generate the chunk vectors (the semantic half of the hybrid search) ---
# Fess embeds documents only from the Content Chunk Vector Indexer job, never at
# crawl time, and ships that job disabled. Enable it hourly so later crawls get
# vectors too, then run it once now. A freshly enabled job becomes startable
# only after the scheduler picks it up (scheduler.monitor.interval, 30s), so
# the start is retried.
vector_job_id="content-chunk-vector-indexer"
vector_job_name="Content Chunk Vector Indexer"
echo "Enabling the ${vector_job_name} (${vector_job_id})..."
# A Fess older than 15.9 has no such job and answers with plain text, not JSON.
fessctl scheduler update "$vector_job_id" --available --cron-expression "${VECTOR_JOB_CRON:-0 * * * *}" -o json \
| python3 -c '
import sys, json
try:
    d = json.load(sys.stdin).get("response", {})
except ValueError:
    d = {}
if d.get("status") != 0:
    sys.stderr.write("fessctl: " + str(d.get("message", "update failed")) + "\n")
    sys.exit(1)
' || die "failed to enable ${vector_job_id}. Likely cause: Fess older than 15.9, which has no such job and no hybrid search; check FESS_VERSION in .env and see \"Updating\" in the README."

vector_before=$(latest_run "$vector_job_name"); vector_before="${vector_before%% *}"
echo "Starting the ${vector_job_name}..."
started=0
for _ in $(seq 1 12); do
  if fessctl scheduler start "$vector_job_id" -o json 2>/dev/null | python3 -c '
import sys, json
sys.exit(0 if json.load(sys.stdin).get("response", {}).get("status") == 0 else 1)
' 2>/dev/null; then
    started=1
    break
  fi
  sleep 10
done
[ "$started" -eq 1 ] || die "could not start ${vector_job_id}; start it from ${FESS_ENDPOINT}/admin/scheduler/."
wait_job "$vector_job_name" "$vector_before" || exit 1

# The job log says ok even when the job skipped its run (for example because the
# embedding model is not deployed, or the document index has no vector mapping, as
# after an upgrade from the keyword-only version; the reason is only in
# fess-chunk.log). Confirm that documents carry their vectors: check
# content_chunk_status of the first page of the search list.
python3 - "$FESS_ENDPOINT" <<'EOF' || die "the ${vector_job_name} reported ok but the documents have no vectors, so it skipped its run. The reason is in fess-chunk.log, for example the embedding model is not deployed, or the document index was created before the vector mapping existed (see \"Updating\" in the README)."
import json, os, sys, urllib.request

def admin_get(path):
    req = urllib.request.Request(sys.argv[1] + path, headers={"Authorization": "Bearer " + os.environ["FESS_ACCESS_TOKEN"]})
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)["response"]

docs = admin_get("/api/admin/searchlist/docs").get("docs", [])
states = [admin_get("/api/admin/searchlist/doc/" + d["doc_id"]).get("doc", {}).get("content_chunk_status", "none") for d in docs]
if not docs or any(state != "done" for state in states):
    sys.stderr.write("content_chunk_status of %d documents: %s\n" % (len(docs), ", ".join(sorted(set(states))) or "no documents"))
    sys.exit(1)
EOF
echo "Results: ${FESS_ENDPOINT}/"
