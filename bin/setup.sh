#!/bin/bash

base_dir=$(cd $(dirname $0);cd ..;pwd)

# Version pins live in .env (git-ignored). Bootstrap it from the tracked
# .env.example on first run so .env stays the single source of truth for both
# compose.yaml and bin/render-fess-config.sh.
if [ ! -f ${base_dir}/.env ]; then
  echo "No .env found; creating one from .env.example..."
  cp ${base_dir}/.env.example ${base_dir}/.env
fi
# .env may hold an LLM API key.
chmod 600 ${base_dir}/.env
# An existing .env is never overwritten, so it keeps the pins of the checkout it
# was created on. A Fess older than 15.11 ignores rank.fusion.mode, so the
# demo would silently run keyword-only: warn when the pins differ from .env.example.
env_pin() {
  sed -n "s/^$2=//p" "${base_dir}/$1" | tail -n1 \
    | sed -e 's/^"\(.*\)"$/\1/' -e "s/^'\(.*\)'\$/\1/"
}
for pin in FESS_VERSION OPENSEARCH_VERSION; do
  pinned=$(env_pin .env "${pin}")
  expected=$(env_pin .env.example "${pin}")
  if [ -n "${pinned}" ] && [ "${pinned}" != "${expected}" ]; then
    echo "WARNING: .env pins ${pin}=${pinned}, but .env.example has ${expected}." >&2
    differs=1
  fi
done
if [ -n "${differs:-}" ]; then
  echo "         Keep it only if that is intended. Otherwise remove .env and run setup.sh again" >&2
  echo "         (see \"Updating\" in the README)." >&2
fi
# A setting: the environment wins over .env.
setting() {
  local name="$1" value="${!1:-}"
  [ -n "${value}" ] || value=$(env_pin .env "${name}")
  printf '%s' "${value}"
}
# fess-script-groovy is no longer downloaded: the Groovy script engine is
# bundled in Fess core since 15.0.
# No Fess data store plugins are needed for this demo: the FAQ content is
# crawled over plain HTTP via a WebConfig (see bin/register-faq-crawl.sh),
# not through a data store connector like fess-ds-git (codesearch's Git crawl).
fess_plugins=""

# fess-themes branch to fetch the helpdesk theme from (default: main, which is
# the 15.11 line, for the snapshot pinned in .env.example, for Fess 15.11 and
# for a FESS_VERSION ending in -SNAPSHOT; 15.10.x otherwise). When fess-themes
# main moves past 15.11, point 15.11.* at its own branch.
# Override with FESS_THEMES_BRANCH=<branch> to test theme changes from another
# branch.
case "$(setting FESS_VERSION)" in
  "" | snapshot | snapshot-* | *-SNAPSHOT | 15.11.*) default_themes_branch=main ;;
  *) default_themes_branch=15.10.x ;;
esac
fess_themes_branch="${FESS_THEMES_BRANCH:-${default_themes_branch}}"

# fess-themes source repo. Defaults to the public GitHub repo; override with
# FESS_THEMES_REPO=/path/to/local/fess-themes to fetch from a local checkout.
fess_themes_repo="${FESS_THEMES_REPO:-https://github.com/codelibs/fess-themes.git}"

if [ $(uname -s) = "Linux" ] ; then
  echo "Changing an owner for directories..."
  sudo chown -R $(id -u)  ${base_dir}/data
fi

echo "Creating directories..."
mkdir -p ${base_dir}/data/fess/home/fess
mkdir -p ${base_dir}/data/fess/opt/fess
mkdir -p ${base_dir}/data/fess/var/lib/fess
mkdir -p ${base_dir}/data/fess/var/log/fess
mkdir -p ${base_dir}/data/fess/usr/share/fess/app/WEB-INF/plugin
mkdir -p ${base_dir}/data/opensearch/usr/share/opensearch/data
mkdir -p ${base_dir}/data/opensearch/usr/share/opensearch/config/dictionary
mkdir -p ${base_dir}/data/content
mkdir -p ${base_dir}/data/semantic
mkdir -p ${base_dir}/data/model/zip

# --- The demo site (data/content) is not committed: build it from content-src, or unpack the
# prebuilt zip of CONTENT_ZIP_URL (see .env.example and bin/setup-content.sh). Does nothing
# when data/content already comes from the same inputs.
CONTENT_ZIP_URL=$(setting CONTENT_ZIP_URL) CONTENT_ZIP_SHA256=$(setting CONTENT_ZIP_SHA256) \
  bash ${base_dir}/bin/setup-content.sh || exit 1

rm -f ${base_dir}/data/fess/usr/share/fess/app/WEB-INF/plugin/fess-*.jar

# --- AI summary: install the plugin jar of the chosen LLM provider -----------
# Only when the provider's API key is set (in the environment or .env), so that a
# keyless setup stays plain search and needs no plugin. LLM_PROVIDER=ollama needs no
# key (a local Ollama server on the host): choosing it is the opt-in. FESS_PLUGINS of the
# image is not used: its download step cannot be relied on for these plugins.
# LLM_PLUGIN_LOCAL_DIR copies a locally built jar instead of downloading one
# (the 15.11 artifacts are not published yet).
llm_provider=$(setting LLM_PROVIDER); llm_provider="${llm_provider:-ollama}"
case "${llm_provider}" in
  gemini) llm_key=$(setting GEMINI_API_KEY)
          # GEMINI_AUTH=adc: Application Default Credentials against Vertex AI, no key.
          if [ "$(setting GEMINI_AUTH)" = "adc" ]; then llm_key="adc"; fi ;;
  claude) llm_key=$(setting ANTHROPIC_API_KEY) ;;
  ollama) llm_key="none needed" ;;  # a placeholder: only "set or not" matters below
  *) echo "ERROR: LLM_PROVIDER=${llm_provider} is not gemini, claude or ollama." >&2; exit 1 ;;
esac
# Installs the plugin jar of ${llm_provider}; returns 1 (after saying why) when it cannot.
install_llm_plugin() {
  plugin_dir=${base_dir}/data/fess/usr/share/fess/app/WEB-INF/plugin
  artifact="fess-llm-${llm_provider}"
  fess_version=$(setting FESS_VERSION); fess_version="${fess_version:-snapshot}"
  # A snapshot image tag names no plugin version: use that of the development line.
  case "${fess_version}" in snapshot | snapshot-*) fess_version="15.11.0-SNAPSHOT" ;; esac
  local_dir=$(setting LLM_PLUGIN_LOCAL_DIR)
  if [ -n "${local_dir}" ]; then
    jars=()
    for jar in "${local_dir}/${artifact}"-[0-9]*.jar; do
      case "${jar}" in *-sources.jar|*-javadoc.jar|*-tests.jar) continue ;; esac
      [ -f "${jar}" ] && jars+=("${jar}")
    done
    if [ "${#jars[@]}" -ne 1 ]; then
      echo "ERROR: LLM_PLUGIN_LOCAL_DIR=${local_dir} must hold exactly one ${artifact}-<version>.jar (found ${#jars[@]})." >&2
      return 1
    fi
    jar_version=$(basename "${jars[0]}" .jar); jar_version="${jar_version#"${artifact}"-}"
    if [ "$(echo "${jar_version}" | cut -d. -f1,2)" != "$(echo "${fess_version}" | cut -d. -f1,2)" ]; then
      echo "WARNING: ${jars[0]} is version ${jar_version}, but FESS_VERSION is ${fess_version}; build a plugin against the Fess minor version it is installed into." >&2
    fi
    echo "Installing ${artifact} from ${jars[0]}..."
    cp "${jars[0]}" "${plugin_dir}/" || { echo "ERROR: could not copy ${jars[0]}." >&2; return 1; }
  else
    # A release is on maven.codelibs.org or Maven Central. A -SNAPSHOT is on the
    # snapshot repository of maven.codelibs.org only (not every plugin has one).
    case "${fess_version}" in
      *-SNAPSHOT) snapshot=1; repos="https://maven.codelibs.org/snapshot" ;;
      *) snapshot=""; repos="https://maven.codelibs.org/release https://repo1.maven.org/maven2"
         if ! echo "${fess_version}" | grep -Eq '^[0-9]+\.[0-9]+\.[0-9]+$'; then
           echo "ERROR: FESS_VERSION=${fess_version} is not a released version, so ${artifact} cannot be downloaded." >&2
           echo "       Build the plugin and set LLM_PLUGIN_LOCAL_DIR to the directory of its jar." >&2
           return 1
         fi ;;
    esac
    jar_name="${artifact}-${fess_version}.jar"
    tmp_jar=$(mktemp)
    fetched=""
    for repo in ${repos}; do
      remote_version="${fess_version}"
      if [ -n "${snapshot}" ]; then
        # A snapshot is stored under a timestamped file name; the newest one is
        # named in maven-metadata.xml.
        meta=$(curl -fsSL "${repo}/org/codelibs/fess/${artifact}/${fess_version}/maven-metadata.xml" 2>/dev/null) || continue
        stamp=$(printf '%s' "${meta}" | sed -n 's#.*<timestamp>\([^<]*\)</timestamp>.*#\1#p' | head -n1)
        build=$(printf '%s' "${meta}" | sed -n 's#.*<buildNumber>\([^<]*\)</buildNumber>.*#\1#p' | head -n1)
        [ -n "${stamp}" ] && [ -n "${build}" ] || continue
        remote_version="${fess_version%-SNAPSHOT}-${stamp}-${build}"
      fi
      url="${repo}/org/codelibs/fess/${artifact}/${fess_version}/${artifact}-${remote_version}.jar"
      echo "Downloading ${url}..."
      # -f: an HTTP error must not leave an error page behind as a jar.
      curl -fsSL -o "${tmp_jar}" "${url}" 2>/dev/null || continue
      expected=$(curl -fsSL "${url}.sha1" 2>/dev/null | awk '{print $1}') || expected=""
      actual=$( (sha1sum "${tmp_jar}" 2>/dev/null || shasum -a 1 "${tmp_jar}") | awk '{print $1}')
      if [ -z "${expected}" ] || [ "${expected}" != "${actual}" ]; then
        echo "WARNING: the SHA-1 of ${url} could not be verified; ignoring it." >&2
        continue
      fi
      fetched=1
      break
    done
    if [ -z "${fetched}" ]; then
      rm -f "${tmp_jar}"
      echo "ERROR: ${jar_name} could not be downloaded from ${repos}." >&2
      echo "       It may not be published for this version. Build it and set LLM_PLUGIN_LOCAL_DIR to the directory of its jar." >&2
      return 1
    fi
    mv "${tmp_jar}" "${plugin_dir}/${jar_name}"
    chmod 644 "${plugin_dir}/${jar_name}"
    echo "Installed ${jar_name}."
  fi
}
if [ -z "${llm_key}" ]; then
  echo "No API key for LLM_PROVIDER=${llm_provider}; skipping the LLM plugin (plain search, no AI summary)."
else
  if ! ( install_llm_plugin ); then
    # An explicit LLM_PROVIDER that cannot be installed is an error. The default
    # (ollama) must not stop a setup that never asked for the AI summary: plain search.
    if [ -n "$(setting LLM_PROVIDER)" ]; then
      exit 1
    fi
    echo "WARNING: the default LLM_PROVIDER=${llm_provider} could not be installed; continuing without the AI summary (plain search)." >&2
  fi
fi

for fess_plugin in ${fess_plugins} ; do
  plugin_name=$(echo $fess_plugin | sed -e "s/:.*//")
  plugin_version=$(echo $fess_plugin | sed -e "s/.*://")
  plugin_file=${base_dir}/data/fess/usr/share/fess/app/WEB-INF/plugin/${plugin_name}-${plugin_version}.jar
  echo "Downloading ${plugin_name} version ${plugin_version}..."
  curl -s -o ${plugin_file} \
    https://repo1.maven.org/maven2/org/codelibs/fess/${plugin_name}/${plugin_version}/${plugin_name}-${plugin_version}.jar
done

# Fetch helpdesk theme from fess-themes repo (clones ${fess_themes_branch}).
if [ ! -d ${base_dir}/data/fess/themes/helpdesk ]; then
  echo "Fetching helpdesk theme from fess-themes (branch: ${fess_themes_branch})..."
  mkdir -p ${base_dir}/data/fess/themes/helpdesk
  tmp_themes=$(mktemp -d)
  git clone --depth 1 --branch "${fess_themes_branch}" "${fess_themes_repo}" ${tmp_themes}
  bash ${tmp_themes}/scripts/package.sh helpdesk
  unzip ${tmp_themes}/dist/helpdesk-*.zip -d ${base_dir}/data/fess/themes/helpdesk
  rm -rf ${tmp_themes}
  # The theme shows the site name from its displayName (/api/v2/ui/config site_name) and a generic
  # "Site search" label while that is still "HelpDesk". The demo is the site of Mirai City.
  sed -i.bak 's/^displayName: .*/displayName: "みらい市"/' ${base_dir}/data/fess/themes/helpdesk/theme.yml
  rm -f ${base_dir}/data/fess/themes/helpdesk/theme.yml.bak
fi

if [ ! -f ${base_dir}/data/fess/opt/fess/system.properties ]; then
  cp ${base_dir}/data/fess/opt/fess/system.properties.template ${base_dir}/data/fess/opt/fess/system.properties
fi

echo "Generating fess_config.properties (base + faqsearch overlay)..."
bash ${base_dir}/bin/render-fess-config.sh

if [ $(uname -s) = "Linux" ] ; then
  echo "Changing an owner for directories..."
  sudo chown -R 1001 ${base_dir}/data/fess/home/fess
  sudo chown -R 1001 ${base_dir}/data/fess/opt/fess
  sudo chown -R 1001 ${base_dir}/data/fess/var/lib/fess
  sudo chown -R 1001 ${base_dir}/data/fess/var/log/fess
  sudo chown -R 1001 ${base_dir}/data/fess/usr/share/fess/app/WEB-INF/plugin
  sudo chown -R 1001 ${base_dir}/data/fess/themes
  sudo chown -R 1000 ${base_dir}/data/opensearch/usr/share/opensearch/data
  sudo chown -R 1000 ${base_dir}/data/opensearch/usr/share/opensearch/config/dictionary
fi
