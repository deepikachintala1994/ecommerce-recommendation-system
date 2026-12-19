#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

CATEGORY="Video_Games"
DEST="data/raw"
MAIN="${MAIN:-https://mcauleylab.ucsd.edu/public_datasets/data/amazon_2023/raw}"
MIRROR="${MIRROR:-https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023/resolve/main/raw}"

fetch() {
  local folder="$1" name="$2"
  local out="$DEST/$name.jsonl.gz"
  if [[ -f "$out" ]]; then
    echo "Already downloaded: $out"
    return
  fi
  echo "Downloading $name ..."
  if ! curl -fL --retry 3 -o "$out.part" "$MAIN/$folder/$name.jsonl.gz"; then
    echo "Main server failed, using Hugging Face ..."
    curl -fL --retry 3 "$MIRROR/$folder/$name.jsonl" | gzip > "$out.part"
  fi
  mv "$out.part" "$out"
}

mkdir -p "$DEST"
fetch review_categories "$CATEGORY"
fetch meta_categories "meta_$CATEGORY"
ls -lh "$DEST"
