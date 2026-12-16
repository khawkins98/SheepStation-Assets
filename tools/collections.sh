set -eu
cd "$(dirname "$0")/.."
magick masters/discover/collections.png -filter Lanczos -resize "82x185!" -depth 8 rgb:previews/collections.rgb
