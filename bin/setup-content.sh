#!/bin/bash
# Make data/content, the static demo site that the `content` service serves.
#
# data/content is not committed. It is produced in one of two ways, both giving the same files:
#   - CONTENT_ZIP_URL set (with CONTENT_ZIP_SHA256): download that zip, check its sha256 and
#     unpack it. Nothing is built, so it needs only curl and python3.
#   - otherwise: build it from content-src (python3 content-src/build.py, standard library only).
# A stamp file (data/content.stamp) records what data/content was made from, so a second run
# with the same inputs does nothing. A failed download or an sha256 mismatch stops here and
# leaves data/content as it was; it never falls back to building.
#
# bin/setup.sh calls this with the two settings read from the environment or .env. To run it
# on its own: CONTENT_ZIP_URL=... CONTENT_ZIP_SHA256=... bash bin/setup-content.sh
# The zip is made by bin/package-content.sh.
set -euo pipefail

base_dir=$(cd "$(dirname "$0")/.." && pwd)
content_dir="${base_dir}/data/content"
stamp_file="${base_dir}/data/content.stamp"
zip_url="${CONTENT_ZIP_URL:-}"
zip_sha256="${CONTENT_ZIP_SHA256:-}"

die() { echo "ERROR: $*" >&2; exit 1; }

command -v python3 >/dev/null 2>&1 || die "python3 is required (the registration scripts need it too) to build or unpack data/content."

if [ -n "${zip_url}" ]; then
  [ -n "${zip_sha256}" ] || die "CONTENT_ZIP_URL is set but CONTENT_ZIP_SHA256 is not; refusing to use a download that cannot be checked."
  zip_sha256=$(printf '%s' "${zip_sha256}" | tr 'A-F' 'a-f')
  printf '%s' "${zip_sha256}" | grep -Eq '^[0-9a-f]{64}$' || die "CONTENT_ZIP_SHA256 must be 64 hexadecimal digits."
  want="zip:${zip_sha256}"
else
  want="src:$(python3 "${base_dir}/content-src/build.py" --digest)"
fi

if [ -f "${stamp_file}" ] && [ "$(cat "${stamp_file}")" = "${want}" ] && [ -f "${content_dir}/index.html" ]; then
  echo "data/content is up to date; nothing to do."
  exit 0
fi
mkdir -p "${content_dir}"

work_dir=$(mktemp -d)
trap 'rm -rf "${work_dir}"' EXIT

if [ -n "${zip_url}" ]; then
  echo "Downloading the demo site from ${zip_url} ..."
  # -f: an HTTP error must not leave an error page behind as a zip. Redirects may not leave http(s).
  curl -fsSL --proto '=https,http,file' --proto-redir '=https,http' --retry 3 -o "${work_dir}/content.zip" "${zip_url}" \
    || die "could not download ${zip_url}. data/content was not changed. Unset CONTENT_ZIP_URL to build it from content-src instead."
  actual=$(python3 -I "${base_dir}/bin/content-zip.py" sha256 "${work_dir}/content.zip")
  if [ "${actual}" != "${zip_sha256}" ]; then
    die "the sha256 of ${zip_url} is ${actual}, not the ${zip_sha256} of CONTENT_ZIP_SHA256. data/content was not changed."
  fi
  rm -f "${stamp_file}"  # a run that stops half way must not be taken for a finished one
  python3 -I "${base_dir}/bin/content-zip.py" unpack "${work_dir}/content.zip" "${content_dir}"
else
  echo "Building the demo site from content-src (python3 content-src/build.py) ..."
  rm -f "${stamp_file}"
  if ! python3 "${base_dir}/content-src/build.py" > "${work_dir}/build.log" 2>&1; then
    cat "${work_dir}/build.log" >&2
    die "content-src/build.py failed (see above)."
  fi
  tail -n 2 "${work_dir}/build.log"
fi

printf '%s\n' "${want}" > "${stamp_file}"
echo "data/content is ready ($(find "${content_dir}" -type f -name '*.html' | wc -l | tr -d ' ') HTML files)."
