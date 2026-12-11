#!/bin/bash
# Build the demo site from content-src and pack it into a reproducible zip, the file that
# CONTENT_ZIP_URL points at (see bin/setup-content.sh). Prints the size and the sha256 to
# publish as CONTENT_ZIP_SHA256. data/content is not touched: the site is built in a
# temporary directory.
#
# Usage: bin/package-content.sh [OUTPUT_ZIP | OUTPUT_DIR]
#   default: dist/mirai-city-content-YYYYMMDD.zip, where YYYYMMDD is the UTC date of the
#   packaging, or CONTENT_ZIP_DATE (YYYYMMDD) when that is set. An existing directory as the
#   argument receives mirai-city-content-YYYYMMDD.zip; any other argument is the zip itself.
#   The date is part of the file NAME only: the zip does not contain it, so it stays reproducible.
#   Host the zip as https://fess.codelibs.org/datasets/docker-faqsearch/<that name> and set
#   CONTENT_ZIP_URL / CONTENT_ZIP_SHA256 (the sha256 this script prints).
#
# The same sources give the same zip when made twice on one machine. Another machine may
# deflate differently (another zlib), so publish one zip and pin its hash.
set -euo pipefail

base_dir=$(cd "$(dirname "$0")/.." && pwd)
date_stamp="${CONTENT_ZIP_DATE:-$(date -u +%Y%m%d)}"
case "${date_stamp}" in
  [0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]) ;;
  *) echo "ERROR: CONTENT_ZIP_DATE=${date_stamp} is not YYYYMMDD." >&2; exit 1 ;;
esac
output="${1:-${base_dir}/dist}"
if [ -d "${output}" ]; then
  output="${output%/}/mirai-city-content-${date_stamp}.zip"
fi
command -v python3 >/dev/null 2>&1 || { echo "ERROR: python3 is required." >&2; exit 1; }

work_dir=$(mktemp -d)
trap 'rm -rf "${work_dir}"' EXIT

if ! python3 "${base_dir}/content-src/build.py" --out "${work_dir}/site" > "${work_dir}/build.log" 2>&1; then
  cat "${work_dir}/build.log" >&2
  echo "ERROR: content-src/build.py failed (see above)." >&2
  exit 1
fi
tail -n 1 "${work_dir}/build.log"
python3 -I "${base_dir}/bin/content-zip.py" pack "${work_dir}/site" "${output}"
