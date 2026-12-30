#!/usr/bin/env bash
# M-MHC build environment bootstrap.
# Installs ffmpeg (static binary via npm) and the Python rendering dependencies.
set -euo pipefail
cd "$(dirname "$0")/.."

echo "==> ffmpeg"
if ! command -v ffmpeg >/dev/null 2>&1; then
  TMP="$(mktemp -d)"
  ( cd "$TMP" && npm init -y >/dev/null 2>&1 && npm i --silent @ffmpeg-installer/ffmpeg >/dev/null 2>&1 )
  cp "$TMP/node_modules/@ffmpeg-installer/linux-x64/ffmpeg" /usr/local/bin/ffmpeg
  chmod +x /usr/local/bin/ffmpeg
  rm -rf "$TMP"
fi
ffmpeg -version | head -1

echo "==> python deps"
python3 -m pip install --break-system-packages --quiet Pillow numpy fonttools brotli

echo "==> fonts"
find 01-assets/fonts -name '*.ttf' | wc -l

echo "==> ready"
