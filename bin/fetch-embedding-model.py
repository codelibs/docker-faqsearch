#!/usr/bin/env python3
"""Fetch intfloat/multilingual-e5-small from Hugging Face and package it for OpenSearch ML Commons.

The model is used unmodified (MIT licence). ML Commons registers a custom ONNX model from a zip
that holds the .onnx graph and tokenizer.json at its root, and no such zip is published, so this
script builds one from the files of the original repository:

  1. download onnx/model.onnx and onnx/tokenizer.json at the pinned revision below (resumable,
     retried on HTTP 429/5xx), into <out_dir>/hf/<revision>/;
  2. check the sha256 of each file against the values pinned below; a mismatch deletes the file
     and aborts;
  3. set truncation.max_length in tokenizer.json (ML Commons builds its tokenizer from that file
     alone; the original has no truncation setting, and a text is then cut at 512 tokens, not at
     the 256 this demo was measured and indexed with);
  4. write <out_dir>/zip/<name>.zip (stored, fixed timestamps, so the same inputs give the same
     bytes) and <name>.zip.sha256.

The graph of the original export already returns the token embeddings (last_hidden_state) with the
inputs input_ids, attention_mask and token_type_ids that ML Commons feeds a model_type "bert";
pooling and normalisation are done by ML Commons (model_config.pooling_mode / normalize_result).
Nothing else of the original is changed. Python 3 standard library only.

usage: fetch-embedding-model.py OUT_DIR [--max-length 256]
Prints one JSON line on stdout: zip path, file name, sha256 (model_content_hash_value), bytes.
Progress and errors go to stderr; the exit status is 0 only when the zip is ready.

If Hugging Face cannot be reached (rate limit, offline), download the two files yourself from
https://huggingface.co/intfloat/multilingual-e5-small/tree/<REVISION>/onnx into
<out_dir>/hf/<REVISION>/ (model.onnx and tokenizer.json): they are verified in the same way.
"""
import argparse
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
import zipfile

REPO = "intfloat/multilingual-e5-small"
REVISION = "614241f622f53c4eeff9890bdc4f31cfecc418b3"
# repository path -> (local name, bytes, sha256); the sha256 values are the LFS object ids of the repository.
FILES = {
    "onnx/model.onnx": ("model.onnx", 470268510, "ca456c06b3a9505ddfd9131408916dd79290368331e7d76bb621f1cba6bc8665"),
    "onnx/tokenizer.json": ("tokenizer.json", 17082730, "0b44a9d7b51c3c62626640cda0e2c2f70fdacdc25bbbd68038369d14ebdf4c39"),
}
ATTEMPTS = 6
ZIP_DATE = (2020, 1, 1, 0, 0, 0)


def log(msg):
    print("[fetch-embedding-model] " + msg, file=sys.stderr, flush=True)


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def download(url, dest, size):
    """Download url to dest + '.part' (resuming it), then rename; retry 429/5xx and network errors."""
    part = dest + ".part"
    for attempt in range(1, ATTEMPTS + 1):
        have = os.path.getsize(part) if os.path.exists(part) else 0
        if have > size:
            os.remove(part)
            have = 0
        wait = min(120, 5 * 2 ** attempt)
        try:
            if have < size:
                req = urllib.request.Request(url, headers={"User-Agent": "municipal-demo-model-fetch"})
                if have:
                    req.add_header("Range", "bytes=%d-" % have)
                with urllib.request.urlopen(req, timeout=60) as r:
                    if have and r.status != 206:
                        have = 0  # the server ignored the range: start over
                    with open(part, "ab" if have else "wb") as f:
                        done = have
                        while True:
                            block = r.read(1 << 20)
                            if not block:
                                break
                            f.write(block)
                            done += len(block)
                    log("downloaded %s (%d of %d bytes)" % (os.path.basename(dest), done, size))
            os.replace(part, dest)
            return
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504):
                raise SystemExit("ERROR: %s answered HTTP %d %s" % (url, e.code, e.reason))
            retry_after = e.headers.get("Retry-After") or ""
            if retry_after.isdigit():
                wait = min(300, int(retry_after))
            why = "HTTP %d" % e.code
        except (urllib.error.URLError, OSError) as e:
            why = str(e)
        if attempt == ATTEMPTS:
            raise SystemExit("ERROR: could not download %s after %d attempts (%s). Hugging Face may be rate-limiting "
                             "or unreachable; try again later or place the file there by hand (see the end of the header of this script)." % (url, ATTEMPTS, why))
        log("download failed (%s); retry %d/%d in %ds" % (why, attempt, ATTEMPTS - 1, wait))
        time.sleep(wait)


def fetch_verified(cache):
    paths = {}
    for repo_path, (name, size, sha) in FILES.items():
        dest = os.path.join(cache, name)
        if os.path.exists(dest) and sha256_of(dest) == sha:
            log("using cached %s" % dest)
        else:
            if os.path.exists(dest):
                log("cached %s does not match the pinned sha256; fetching it again" % dest)
                os.remove(dest)
            url = "https://huggingface.co/%s/resolve/%s/%s" % (REPO, REVISION, repo_path)
            log("downloading %s" % url)
            download(url, dest, size)
            got = sha256_of(dest)
            if got != sha:
                os.remove(dest)
                raise SystemExit("ERROR: sha256 of %s is %s, expected %s (revision %s). The file was removed; "
                                 "nothing was registered." % (repo_path, got, sha, REVISION))
        paths[name] = dest
    return paths


def build_zip(paths, zip_path, max_length):
    with open(paths["tokenizer.json"], encoding="utf-8") as f:
        tok = json.load(f)
    if tok.get("truncation") is not None:
        raise SystemExit("ERROR: tokenizer.json already has a truncation setting; the pinned revision should not")
    tok["truncation"] = {"direction": "Right", "max_length": max_length, "strategy": "LongestFirst", "stride": 0}
    tok_bytes = json.dumps(tok, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    tmp = zip_path + ".tmp"
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_STORED) as z:
        info = zipfile.ZipInfo("model.onnx", ZIP_DATE)
        info.external_attr = 0o644 << 16
        with open(paths["model.onnx"], "rb") as src, z.open(info, "w", force_zip64=True) as dst:
            for block in iter(lambda: src.read(1 << 20), b""):
                dst.write(block)
        info = zipfile.ZipInfo("tokenizer.json", ZIP_DATE)
        info.external_attr = 0o644 << 16
        z.writestr(info, tok_bytes)
    os.chmod(tmp, 0o644)
    os.replace(tmp, zip_path)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out_dir")
    ap.add_argument("--max-length", type=int, default=256, help="tokens kept per text (default 256)")
    a = ap.parse_args()

    name = "intfloat_multilingual-e5-small-%s-%d.zip" % (REVISION[:8], a.max_length)
    zip_dir = os.path.join(a.out_dir, "zip")
    os.makedirs(zip_dir, exist_ok=True)
    zip_path = os.path.join(zip_dir, name)
    sidecar = zip_path + ".sha256"

    sha = None
    if os.path.exists(zip_path) and os.path.exists(sidecar):
        with open(sidecar) as f:
            recorded = f.read().split()[0]
        if sha256_of(zip_path) == recorded:
            sha = recorded
            log("using the zip built earlier: %s" % zip_path)
    if sha is None:
        cache = os.path.join(a.out_dir, "hf", REVISION)
        os.makedirs(cache, exist_ok=True)
        paths = fetch_verified(cache)
        log("building %s (truncation max_length %d)" % (zip_path, a.max_length))
        build_zip(paths, zip_path, a.max_length)
        sha = sha256_of(zip_path)
        with open(sidecar, "w") as f:
            f.write("%s  %s\n" % (sha, name))
    print(json.dumps({"zip": zip_path, "name": name, "sha256": sha, "bytes": os.path.getsize(zip_path)}))


if __name__ == "__main__":
    main()
