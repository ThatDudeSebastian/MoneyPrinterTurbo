#!/bin/sh
# Bed the narration under a render and write the finished video.
#
#   sh mux.sh <render.mp4> <narration.mp3> <out.mp4> [bgm.mp3|none]
#
# BGM defaults to `none`, and that is what both videos ship with: silencedetect
# finds no gap of 0.5 s anywhere in either narration, so a bed fills nothing. The
# tracks bundled with MoneyPrinterTurbo (resource/songs/) are NOT a safe default -
# no metadata, no license file anywhere in resource/, provenance uncheckable, and
# an unverifiable bed is a Content ID claim waiting to take 100% of the revenue.
# If a future video does have room for music, pass a YouTube Audio Library track
# (free, claim-free by definition, needs a sign-in but no subscription).
#
# No burned-in captions on either video: the scenes draw their own terse labels
# and a second text track under them was just noise. Upload the .srt instead.
set -e

abspath() {
  case "$1" in
    /*|[A-Za-z]:*|none) printf '%s' "$1" ;;
    *) printf '%s/%s' "$(pwd)" "$1" ;;
  esac
}
[ $# -ge 3 ] || { echo "usage: mux.sh <render.mp4> <narration.mp3> <out.mp4> [bgm|none]" >&2; exit 2; }
VID=$(abspath "$1")
NARRATION=$(abspath "$2")
OUT=$(abspath "$3")
BGM=$(abspath "${4:-none}")
for f in "$VID" "$NARRATION"; do
  [ -f "$f" ] || { echo "mux: no such file: $f" >&2; exit 1; }
done

NORM="aresample=44100,loudnorm=I=-14:TP=-1.5:LRA=11"   # -14 LUFS is the YouTube target
set -- -y -i "$VID" -i "$NARRATION"
if [ "$BGM" = none ]; then
  FILTER="[1:a]apad=pad_dur=1,$NORM[a]"
  echo "mux: narration only, no BGM"
else
  [ -f "$BGM" ] || { echo "mux: no such BGM file: $BGM" >&2; exit 1; }
  # fade the bed out 3 s before the narration ends, whatever its length
  DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$NARRATION")
  FADE=$(awk "BEGIN{d=$DUR-3; print (d>0)?d:0}")
  set -- "$@" -i "$BGM"
  # 0.09 sits under the narration without fighting it
  FILTER="[1:a]apad=pad_dur=1[na];\
[2:a]volume=0.09,afade=t=out:st=$FADE:d=2.5[bg];\
[na][bg]amix=inputs=2:duration=first:dropout_transition=0,$NORM[a]"
  echo "mux: BGM = $BGM (fade from ${FADE}s)"
fi

ffmpeg "$@" -filter_complex "$FILTER" \
  -map 0:v -map "[a]" \
  -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -ar 44100 -ac 2 -shortest "$OUT"

echo "wrote $OUT"
ffprobe -v error -show_entries format=duration,size -show_entries stream=width,height,codec_name -of default=nw=1 "$OUT"
# Verify rather than assume - the playbook's rule, so it cannot be forgotten.
echo "$(ffmpeg -v info -i "$OUT" -af ebur128 -f null - 2>&1 | grep -A1 'Integrated loudness' | tail -1)"
