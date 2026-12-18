#!/bin/sh
# Fess entrypoint wrapper for docker-faqsearch.
#
# Fess reads content_chunker.* from the system.properties channel, which also
# accepts a -Dfess.system.<key> boot option. The OpenSearch ML Commons model id is
# generated at model-registration time by the init-semantic service, which writes it
# to /semantic/model_id (a shared volume), so it can only be known at container start.
# This wrapper injects it as -Dfess.system.content_chunker.embedding.opensearch.model.id
# and then launches the stock Fess entrypoint.
#
# If the id is not available, Fess still starts and serves keyword-only search; the id is
# read only once here, so vector indexing and semantic queries activate only after
# fess01 is (re)started with the id present (no live reload).
#
# Note: a value for the same key inside /opt/fess/system.properties would take
# precedence over this -D, so the key is intentionally kept out of that file
# (see data/fess/opt/fess/system.properties.template).
#
# AI summary (opt-in). When the API key of LLM_PROVIDER (gemini | claude) is set, or
# LLM_PROVIDER=ollama (a local Ollama server needs no key; choosing it is the opt-in),
# this wrapper enables the summary above the search results:
#   rag.llm.name=<provider>   system.properties channel -> -Dfess.system.*
#   rag.summary.enabled=true  fess_config.properties channel -> -Dfess.config.*
#   rag.llm.<provider>.model  fess_config.properties channel -> -Dfess.config.*
#                             (only when GEMINI_MODEL / CLAUDE_MODEL / OLLAMA_MODEL is set)
#   rag.llm.gemini.retry.max  fess_config.properties channel -> -Dfess.config.*
#                             (3 attempts: the plugin's 10 wait about 17 minutes on a 429,
#                             long after the theme has given up on the summary)
#   GEMINI_AUTH=adc          with LLM_PROVIDER=gemini: no key; the plugin authenticates with
#                             Application Default Credentials against Vertex AI:
#                             rag.llm.gemini.auth.type=adc, .vertex.project (GEMINI_VERTEX_PROJECT),
#                             .vertex.location (GEMINI_VERTEX_LOCATION, default global) and
#                             .adc.credentials.file=/run/secrets/google-adc.json (compose.yaml
#                             mounts GOOGLE_ADC_FILE there)
#   rag.llm.claude.api.url    fess_config.properties channel -> -Dfess.config.*
#                             (only when CLAUDE_API_URL is set, e.g. a mock server or
#                             a proxy of the Anthropic API; empty = api.anthropic.com)
#   rag.llm.ollama.api.url    fess_config.properties channel -> -Dfess.config.*
#                             (OLLAMA_API_URL, default http://host.docker.internal:11434:
#                             Ollama runs on the Docker host, not in a container)
#   rag.llm.ollama.timeout    fess_config.properties channel -> -Dfess.config.*
#                             (OLLAMA_TIMEOUT_MS, default 120000: a local model may need
#                             seconds to load before the first token)
#   rag.llm.<provider>.api.key  fess_config.properties channel, passed as the
#                             environment variable FESS_CONFIG_RAG_LLM_<P>_API_KEY
#                             (Fess 15.10+). A -D option would show the key in ps,
#                             docker top and the command line of every crawler job.
# rag.chat.enabled is deliberately not set: the summary needs only
# rag.summary.enabled, rag.llm.name, the key (not for ollama) and the plugin jar. None of these keys
# may be written into /opt/fess/system.properties (it would win over the -D).
# Without a key nothing LLM-related is set and search stays plain.
#
# Dry run: `sh fess-entrypoint.sh --print-options` prints the resulting
# FESS_JAVA_OPTS and the names (never the values) of the exported key variables,
# then exits without starting Fess.
set -eu

MODEL_ID_FILE="${SEMANTIC_MODEL_ID_FILE:-/semantic/model_id}"
if [ -r "${MODEL_ID_FILE}" ]; then
  model_id="$(cat "${MODEL_ID_FILE}" 2>/dev/null || true)"
  if [ -n "${model_id}" ]; then
    echo "[fess-entrypoint] Injecting embedding model_id=${model_id}"
    export FESS_JAVA_OPTS="${FESS_JAVA_OPTS:-} -Dfess.system.content_chunker.embedding.opensearch.model.id=${model_id}"
  else
    echo "[fess-entrypoint] WARN: ${MODEL_ID_FILE} is empty; semantic search disabled until set."
  fi
else
  echo "[fess-entrypoint] WARN: ${MODEL_ID_FILE} not found; semantic search disabled until set."
fi

PLUGIN_DIR="${FESS_PLUGIN_DIR:-/usr/share/fess/app/WEB-INF/plugin}"
provider="${LLM_PROVIDER:-ollama}"
needs_key=1
case "${provider}" in
  gemini) llm_key="${GEMINI_API_KEY:-}"; llm_model="${GEMINI_MODEL:-}"; key_var=FESS_CONFIG_RAG_LLM_GEMINI_API_KEY ;;
  claude) llm_key="${ANTHROPIC_API_KEY:-}"; llm_model="${CLAUDE_MODEL:-}"; key_var=FESS_CONFIG_RAG_LLM_CLAUDE_API_KEY ;;
  ollama) llm_key=""; llm_model="${OLLAMA_MODEL:-}"; key_var=""; needs_key=0 ;;
  *)      llm_key=""; llm_model=""; key_var="" ;;
esac
gemini_adc=0
if [ "${provider}" = "gemini" ] && [ "${GEMINI_AUTH:-}" = "adc" ]; then gemini_adc=1; needs_key=0; key_var=""; fi
# The raw variables are consumed here, so that no child process inherits them.
unset GEMINI_API_KEY ANTHROPIC_API_KEY

llm_key_var=""
if [ "${provider}" != "gemini" ] && [ "${provider}" != "claude" ] && [ "${provider}" != "ollama" ]; then
  echo "[fess-entrypoint] WARN: LLM_PROVIDER=${provider} is not gemini, claude or ollama; AI summary disabled."
elif [ "${needs_key}" = "1" ] && [ -z "${llm_key}" ]; then
  echo "[fess-entrypoint] No API key for LLM_PROVIDER=${provider}; AI summary disabled (plain search)."
elif ! ls "${PLUGIN_DIR}"/fess-llm-"${provider}"-*.jar >/dev/null 2>&1; then
  echo "[fess-entrypoint] WARN: LLM_PROVIDER=${provider} is set, but no fess-llm-${provider} plugin jar is in ${PLUGIN_DIR}; AI summary disabled. Run bin/setup.sh and recreate the container."
else
  opts="-Dfess.system.rag.llm.name=${provider} -Dfess.config.rag.summary.enabled=true"
  if [ -n "${key_var}" ]; then
    llm_key_var="${key_var}"
    export "${llm_key_var}=${llm_key}"
  fi
  if [ -n "${llm_model}" ]; then
    opts="${opts} -Dfess.config.rag.llm.${provider}.model=${llm_model}"
  fi
  if [ "${provider}" = "gemini" ]; then
    opts="${opts} -Dfess.config.rag.llm.gemini.retry.max=3"
  fi
  if [ "${gemini_adc}" = "1" ]; then
    opts="${opts} -Dfess.config.rag.llm.gemini.auth.type=adc"
    opts="${opts} -Dfess.config.rag.llm.gemini.adc.credentials.file=${GEMINI_ADC_CONTAINER_FILE:-/run/secrets/google-adc.json}"
    opts="${opts} -Dfess.config.rag.llm.gemini.vertex.location=${GEMINI_VERTEX_LOCATION:-global}"
    if [ -n "${GEMINI_VERTEX_PROJECT:-}" ]; then
      opts="${opts} -Dfess.config.rag.llm.gemini.vertex.project=${GEMINI_VERTEX_PROJECT}"
    fi
  fi
  if [ "${provider}" = "claude" ] && [ -n "${CLAUDE_API_URL:-}" ]; then
    opts="${opts} -Dfess.config.rag.llm.claude.api.url=${CLAUDE_API_URL}"
  fi
  if [ "${provider}" = "ollama" ]; then
    opts="${opts} -Dfess.config.rag.llm.ollama.api.url=${OLLAMA_API_URL:-http://host.docker.internal:11434}"
    opts="${opts} -Dfess.config.rag.llm.ollama.timeout=${OLLAMA_TIMEOUT_MS:-120000}"
  fi
  export FESS_JAVA_OPTS="${FESS_JAVA_OPTS:-} ${opts}"
  echo "[fess-entrypoint] AI summary enabled (provider=${provider}, model=${llm_model:-plugin default}$([ "${provider}" = "gemini" ] && printf ', auth=%s' "$([ "${gemini_adc}" = "1" ] && echo adc || echo key)")); key passed as ${llm_key_var:-<none, not needed>}."
fi
unset llm_key

if [ "${1:-}" = "--print-options" ]; then
  echo "FESS_JAVA_OPTS=${FESS_JAVA_OPTS:-}"
  echo "exported key variable: ${llm_key_var:-<none>}"
  exit 0
fi

exec /usr/share/fess/run.sh "$@"
