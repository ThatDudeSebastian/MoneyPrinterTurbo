#!/bin/sh
# Render both thumbnails as stills into reports/figures/.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)          # videos/fanvideo
PROJ=$(cd "$HERE/.." && pwd)                 # videos
# manim has its own venv; `make thumbs` passes MPY, otherwise find it here.
# Windows venvs keep the interpreter in Scripts/, everything else in bin/.
ROOT=$(cd "$PROJ/.." && pwd)
if [ -n "$MPY" ]; then PY=$MPY
elif [ -x "$ROOT/.mvenv/bin/python" ]; then PY="$ROOT/.mvenv/bin/python"
else PY="$ROOT/.mvenv/Scripts/python.exe"
fi
OUT="$PROJ/reports/figures"
mkdir -p "$OUT"
cd "$HERE"                                   # manim writes media/ beside the scene
# -r sets the pixel canvas; each scene derives its frame from that aspect. -s
# renders a single still instead of a movie.
"$PY" -m manim render -r 1080,1920 -s --disable_caching -o thumbnail_9x16 thumbnail.py ThumbShort
"$PY" -m manim render -r 1280,720  -s --disable_caching -o thumbnail_16x9 thumbnail.py ThumbWide
find media/images -name "thumbnail_*.png" -exec cp {} "$OUT/" \;
rm -rf media
echo "wrote $OUT/thumbnail_9x16.png and thumbnail_16x9.png"
