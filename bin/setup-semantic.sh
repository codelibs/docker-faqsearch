#!/bin/sh
# Idempotent OpenSearch ML Commons embedding-model setup for the FAQ hybrid search.
# Runs in the init-semantic container (needs curl + jq). Writes the deployed model id
# to ${MODEL_ID_FILE} for the Fess entrypoint wrapper to inject as a JVM -D.
#
# Fess (15.8+) generates embeddings itself by calling
# _plugins/_ml/models/<id>/_predict -- from the Content Chunk Vector Indexer job for
# the FAQ chunks and at search time for the query -- so a deployed model is all
# OpenSearch has to provide. There is no ingest pipeline and no stored search
# pipeline: Fess 15.9 sends the hybrid query with an inline pipeline per request.
#
# Re-running is safe: an existing model group / deployed model is reused rather than
# recreated, so restarts are fast and never register duplicate models.
set -eu

OPENSEARCH_URL="${OPENSEARCH_URL:-http://search01:9200}"
MODEL_NAME="${MODEL_NAME:-intfloat/multilingual-e5-small}"
MODEL_VERSION="${MODEL_VERSION:-1.0.0}"
MODEL_FORMAT="${MODEL_FORMAT:-ONNX}"
MODEL_DIMENSION="${MODEL_DIMENSION:-384}"
MODEL_ID_FILE="${MODEL_ID_FILE:-/semantic/model_id}"
MAX_WAIT="${MAX_WAIT:-900}"
# Where the model comes from, by MODEL_FORMAT / MODEL_URL:
#   TORCH_SCRIPT        a pretrained model of the OpenSearch list, fetched by MODEL_NAME;
#   ONNX, MODEL_URL empty   the default: intfloat/multilingual-e5-small, downloaded from Hugging Face
#                       at a pinned revision and packaged into a zip by fetch-embedding-model.py;
#   ONNX, MODEL_URL set     your own zip (<name>.onnx + tokenizer.json) and its MODEL_URL_SHA256.
# Query/passage prefixes are NOT set on the model: Fess adds them itself
# (content_chunker.embedding.opensearch.{query,document}.prefix) and calls _predict
# without content_type, which ML Commons rejects for a model registered with query_prefix/passage_prefix.
MODEL_URL="${MODEL_URL:-}"
MODEL_URL_SHA256="${MODEL_URL_SHA256:-}"
MODEL_TYPE="${MODEL_TYPE:-bert}"
MODEL_POOLING="${MODEL_POOLING:-mean}"
MODEL_MAX_LENGTH="${MODEL_MAX_LENGTH:-256}"
# Packaging from Hugging Face: the script, the directory it writes to (the zip is in its zip/
# subdirectory) and the same zip directory as OpenSearch sees it (read-only mount of search01).
FETCH_SCRIPT="${FETCH_SCRIPT:-/fetch-embedding-model.py}"
MODEL_DIR="${MODEL_DIR:-/model}"
MODEL_ZIP_DIR_IN_OPENSEARCH="${MODEL_ZIP_DIR_IN_OPENSEARCH:-/usr/share/opensearch/model-zip}"
HF_MODEL_NAME="intfloat/multilingual-e5-small"

# Log to stderr so messages survive command substitution and stay visible in
# `docker compose logs init-semantic` (stdout is captured by callers like wait_task).
log() { echo "[setup-semantic] $*" >&2; }

# os METHOD PATH [BODY] -> echoes response body
os() {
  if [ -n "${3:-}" ]; then
    curl -fsS -X "$1" -H 'Content-Type: application/json' "${OPENSEARCH_URL}$2" -d "$3"
  else
    curl -fsS -X "$1" "${OPENSEARCH_URL}$2"
  fi
}

# wait_task TASK_ID [JQ_FIELD] -> waits for COMPLETED, optionally echoes a field
wait_task() {
  _waited=0
  while :; do
    # `|| true` so a transient non-2xx (the cluster is busy downloading/deploying the
    # model in this window) does not abort the script under `set -e`; we just retry.
    _resp="$(os GET "/_plugins/_ml/tasks/$1" || true)"
    _state="$(echo "${_resp}" | jq -r '.state // empty')"
    case "${_state}" in
      COMPLETED) [ -n "${2:-}" ] && echo "${_resp}" | jq -r ".$2 // empty"; return 0 ;;
      FAILED|COMPLETED_WITH_ERROR|CANCELLED)
        log "ERROR: task $1 ${_state}: $(echo "${_resp}" | jq -rc '.error // empty')"; return 1 ;;
    esac
    _waited=$((_waited + 3))
    [ "${_waited}" -ge "${MAX_WAIT}" ] && { log "ERROR: task $1 timed out after ${MAX_WAIT}s"; return 1; }
    sleep 3
  done
}

log "Waiting for OpenSearch at ${OPENSEARCH_URL}..."
i=0
until curl -fsS "${OPENSEARCH_URL}/_cluster/health" >/dev/null 2>&1; do
  i=$((i + 1))
  [ "${i}" -ge 150 ] && { log "ERROR: OpenSearch is not reachable"; exit 1; }
  sleep 2
done

# Allow models to run on non-dedicated ML nodes too (defensive; node already has ml role).
os PUT /_cluster/settings '{"persistent":{"plugins.ml_commons.only_run_on_ml_node":false}}' >/dev/null || true
# Registering a custom model needs plugins.ml_commons.allow_registering_model_via_url (off by
# default; it also covers file:// URLs). It is switched on only around the registration below
# and reset on every exit, so a running stack does not keep it on.
url_registration=off
url_registration_off() {
  [ "${url_registration}" = on ] || return 0
  os PUT /_cluster/settings '{"persistent":{"plugins.ml_commons.allow_registering_model_via_url":null}}' >/dev/null \
    || log "WARNING: could not reset plugins.ml_commons.allow_registering_model_via_url; reset it by hand"
  url_registration=off
}
trap url_registration_off EXIT
custom_model=""
if [ "${MODEL_FORMAT}" = ONNX ] || [ -n "${MODEL_URL}" ]; then custom_model=1; fi

# Model group: reuse by exact name, else register.
# Capture search response separately so `|| true` applies only to the os call, not jq.
_grp_resp="$(os POST /_plugins/_ml/model_groups/_search \
  "{\"size\":20,\"query\":{\"match\":{\"name\":\"${MODEL_NAME}\"}}}" || true)"
group_id="$(echo "${_grp_resp}" | jq -r --arg n "${MODEL_NAME}" '[.hits.hits[] | select(._source.name==$n)][0]._id // empty')"
if [ -z "${group_id}" ]; then
  log "Registering model group..."
  group_id="$(os POST /_plugins/_ml/model_groups/_register \
    "{\"name\":\"${MODEL_NAME}\",\"description\":\"Embedding model for Fess semantic search.\"}" \
    | jq -r '.model_group_id // empty')"
fi
[ -n "${group_id}" ] || { log "ERROR: could not determine model_group_id"; exit 1; }
log "model_group_id=${group_id}"

# Model: reuse an existing registered model in the group, else register a new one.
# Capture search response separately so `|| true` applies only to the os call, not jq.
_mdl_resp="$(os POST /_plugins/_ml/models/_search \
  "{\"size\":20,\"query\":{\"bool\":{\"must\":[{\"match\":{\"name\":\"${MODEL_NAME}\"}},{\"term\":{\"model_group_id\":\"${group_id}\"}}]}}}" || true)"
# Only reuse models in a healthy/reusable state; ignore REGISTERING/DEPLOYING/DEPLOY_FAILED
# so a broken leftover model does not permanently wedge the stack.
# A custom model is reused only with the same model_max_length (the truncation baked into its zip);
# for another length remove the model or use another MODEL_NAME.
model_id="$(echo "${_mdl_resp}" | jq -r --arg n "${MODEL_NAME}" --arg c "${custom_model}" --argjson l "${MODEL_MAX_LENGTH}" \
  '[.hits.hits[] | select(._source.name==$n and ($c=="" or ._source.model_config.model_max_length==$l))] as $m | ([$m[] | select(._source.model_state=="DEPLOYED")] + [$m[] | select(._source.model_state=="REGISTERED")] + [$m[] | select(._source.model_state=="PARTIALLY_DEPLOYED")])[0]._id // empty')"
if [ -z "${model_id}" ]; then
  if [ -n "${custom_model}" ] && [ -z "${MODEL_URL}" ]; then
    # Default custom model: download the original files from Hugging Face, check them against the
    # pinned sha256 values and package them (no conversion). Only here, so a restart with the model
    # already registered makes no Hugging Face request. The files are cached under data/model.
    [ "${MODEL_NAME}" = "${HF_MODEL_NAME}" ] \
      || { log "ERROR: MODEL_FORMAT=ONNX with MODEL_NAME=${MODEL_NAME} needs MODEL_URL and MODEL_URL_SHA256 (this stack packages only ${HF_MODEL_NAME} itself)."; exit 1; }
    command -v python3 >/dev/null 2>&1 || { log "Installing python3 (packaging only, once)..."; apk add --no-cache python3 >/dev/null; }
    log "Packaging ${HF_MODEL_NAME} from Hugging Face (downloads ~490 MB unless it is cached under data/model)..."
    _pkg="$(python3 -I "${FETCH_SCRIPT}" "${MODEL_DIR}" --max-length "${MODEL_MAX_LENGTH}")" \
      || { log "ERROR: could not fetch and package the model (see above). Nothing was registered; run it again, or set MODEL_URL to a zip you host."; exit 1; }
    MODEL_URL="file://${MODEL_ZIP_DIR_IN_OPENSEARCH}/$(echo "${_pkg}" | jq -r '.name')"
    MODEL_URL_SHA256="$(echo "${_pkg}" | jq -r '.sha256')"
  fi
  log "Registering model ${MODEL_NAME} v${MODEL_VERSION} (OpenSearch loads it; may take several minutes)..."
  if [ -n "${custom_model}" ]; then
    [ -n "${MODEL_URL}" ] && [ -n "${MODEL_URL_SHA256}" ] || { log "ERROR: MODEL_FORMAT=ONNX needs MODEL_URL together with MODEL_URL_SHA256"; exit 1; }
    os PUT /_cluster/settings '{"persistent":{"plugins.ml_commons.allow_registering_model_via_url":true}}' >/dev/null \
      || { log "ERROR: could not enable plugins.ml_commons.allow_registering_model_via_url"; exit 1; }
    url_registration=on
    _body="$(jq -nc --arg n "${MODEL_NAME}" --arg v "${MODEL_VERSION}" --arg g "${group_id}" --arg u "${MODEL_URL}" \
      --arg h "${MODEL_URL_SHA256}" --arg t "${MODEL_TYPE}" --arg p "${MODEL_POOLING}" \
      --argjson d "${MODEL_DIMENSION}" --argjson l "${MODEL_MAX_LENGTH}" \
      '{name:$n, version:$v, model_group_id:$g, function_name:"TEXT_EMBEDDING", model_format:"ONNX",
        model_content_hash_value:$h, url:$u,
        model_config:{model_type:$t, embedding_dimension:$d, framework_type:"huggingface_transformers",
                      pooling_mode:$p, normalize_result:true, model_max_length:$l,
                      additional_config:{space_type:"cosinesimil"}}}')"
  else
    _body="{\"name\":\"${MODEL_NAME}\",\"version\":\"${MODEL_VERSION}\",\"model_format\":\"${MODEL_FORMAT}\",\"model_group_id\":\"${group_id}\"}"
  fi
  task_id="$(os POST /_plugins/_ml/models/_register "${_body}" | jq -r '.task_id // empty')"
  [ -n "${task_id}" ] || { log "ERROR: model registration did not return a task_id"; exit 1; }
  model_id="$(wait_task "${task_id}" model_id)"
  url_registration_off
fi
[ -n "${model_id}" ] || { log "ERROR: could not determine model_id"; exit 1; }
log "model_id=${model_id}"

# Deploy if not already DEPLOYED.
state="$(os GET "/_plugins/_ml/models/${model_id}" | jq -r '.model_state // empty')"
if [ "${state}" != "DEPLOYED" ]; then
  log "Deploying model (state=${state:-unknown})..."
  dtask="$(os POST "/_plugins/_ml/models/${model_id}/_deploy" | jq -r '.task_id // empty')"
  [ -n "${dtask}" ] && wait_task "${dtask}" >/dev/null || true
  state="$(os GET "/_plugins/_ml/models/${model_id}" | jq -r '.model_state // empty')"
fi
[ "${state}" = "DEPLOYED" ] || { log "ERROR: model is not DEPLOYED (state=${state:-unknown})"; exit 1; }

# Validate the embedding dimension matches the configured index mapping dimension.
# Fetch the model document once; a real failure aborts here under set -e rather than
# silently leaving actual_dim empty and skipping the validation.
model_doc="$(os GET "/_plugins/_ml/models/${model_id}")"
actual_dim="$(echo "${model_doc}" | jq -r '.model_config.embedding_dimension // empty')"
if [ -n "${actual_dim}" ] && [ "${actual_dim}" != "${MODEL_DIMENSION}" ]; then
  log "ERROR: model embedding_dimension=${actual_dim} != MODEL_DIMENSION=${MODEL_DIMENSION}. Update MODEL_DIMENSION to match."
  exit 1
fi

# Hand off the model id to the Fess entrypoint wrapper.
mkdir -p "$(dirname "${MODEL_ID_FILE}")"
printf '%s' "${model_id}" > "${MODEL_ID_FILE}"
log "Wrote model_id to ${MODEL_ID_FILE}. Semantic setup complete."
