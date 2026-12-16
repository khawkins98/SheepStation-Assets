#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
master=masters/discover/collections.png
if [ ! -f "$master" ] || head -c 42 "$master" | grep -q '^version https://git-lfs.github.com/spec/v1'; then
    echo "Fetch the master with git lfs pull --include='$master' --exclude=''" >&2
    exit 1
fi
tmp=$(mktemp previews/.collections.XXXXXX)
trap 'rm -f "$tmp"' EXIT
magick "$master" -filter Lanczos -resize "82x185!" -depth 8 "rgb:$tmp"
test "$(wc -c < "$tmp")" -eq 45510
mv "$tmp" previews/collections.rgb
