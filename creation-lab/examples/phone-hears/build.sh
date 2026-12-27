#!/bin/sh
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
LIB=/home/v6/lemo-opuscar
cd "$LIB"
node core/render/events.mjs "$HERE" --size 1080x1920
"$LIB/.venv/bin/python" "$HERE/mix.py"
node core/render/video.mjs "$HERE" --size 1080x1920 --fps 24 --workers 3 --out "$HERE/out/video.mp4"
sh core/render/mux.sh "$HERE/out/video.mp4" "$HERE/out/mix.wav" "$HERE/phone-hears.mp4" 24 0
echo "built: $HERE/phone-hears.mp4"
