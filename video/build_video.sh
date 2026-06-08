#!/usr/bin/env bash
# Assemble a narrated talk video from rendered slides + per-slide narration wavs.
#
#   video/build_video.sh full   slides.pdf        video/out/slides.mp4
#   video/build_video.sh 5min   slides_5min.pdf   video/out/slides_5min.mp4
#
# Each slide is shown for exactly the length of its narration (silent slides get a
# fixed HOLD). Audio is mastered with the AKC-Neuromancer loudnorm chain so the
# voice is level across slides. Subtitles are produced as a sidecar .srt and also
# muxed as a soft track. Runs anywhere with ffmpeg + ffprobe + pdftoppm (e.g. the Mac).
set -euo pipefail

DECK="${1:?usage: build_video.sh <full|5min> <slides.pdf> <out.mp4>}"
PDF="${2:?need the slide PDF}"
OUT="${3:?need the output mp4 path}"

REPO="$(cd "$(dirname "$0")/.." && pwd)"
VID="$REPO/video"
NARR="$VID/narration/$DECK"
AUD="$VID/audio/$DECK"
WORK="$VID/work/$DECK"
HOLD=3.0
LN="loudnorm=I=-16:TP=-1.5:LRA=11"

command -v ffmpeg  >/dev/null || { echo "need ffmpeg";  exit 1; }
command -v pdftoppm >/dev/null || { echo "need poppler/pdftoppm"; exit 1; }
[ -d "$AUD" ] || { echo "no audio in $AUD — run synth_f5.py on the GPU box first"; exit 1; }

rm -rf "$WORK"; mkdir -p "$WORK" "$(dirname "$OUT")"

# 1) slide PNGs at 1080p (pad to exact 1920x1080)
pdftoppm -png -scale-to-x 1920 -scale-to-y -1 "$PDF" "$WORK/slide" >/dev/null
# pdftoppm zero-pads to the page-count width; normalize names to slide_NN.png
i=1
for f in "$WORK"/slide-*.png; do
  printf -v dst "$WORK/slide_%02d.png" "$i"; mv "$f" "$dst"; i=$((i+1))
done
NSLIDES=$((i-1))
echo "rendered $NSLIDES slide PNGs"

# 2) one clip per slide: image held for its narration duration, audio mastered
CONCAT="$WORK/concat.txt"; : > "$CONCAT"
for n in $(seq 1 "$NSLIDES"); do
  printf -v png "$WORK/slide_%02d.png" "$n"
  printf -v wav "$AUD/slide_%02d.wav" "$n"
  printf -v clip "$WORK/clip_%02d.mp4" "$n"
  if [ -f "$wav" ]; then
    dur=$(ffprobe -v quiet -of csv=p=0 -show_entries format=duration "$wav")
    ffmpeg -y -loglevel error -loop 1 -i "$png" -i "$wav" \
      -af "$LN" -t "$dur" \
      -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,format=yuv420p" \
      -c:v libx264 -preset medium -crf 18 -r 30 \
      -c:a aac -b:a 192k -shortest "$clip"
  else
    # silent hold (title / Q&A)
    ffmpeg -y -loglevel error -loop 1 -i "$png" \
      -f lavfi -i anullsrc=channel_layout=stereo:sample_rate=48000 -t "$HOLD" \
      -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,format=yuv420p" \
      -c:v libx264 -preset medium -crf 18 -r 30 \
      -c:a aac -b:a 192k -shortest "$clip"
  fi
  echo "file '$clip'" >> "$CONCAT"
  echo "  clip $n done"
done

# 3) subtitles (sidecar .srt) from narration + measured durations
SRT="${OUT%.mp4}.srt"
python3 "$VID/make_srt.py" --deck "$DECK" --out "$SRT"

# 4) concat clips, mux soft subtitles
TMP="$WORK/joined.mp4"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$CONCAT" -c copy "$TMP"
ffmpeg -y -loglevel error -i "$TMP" -i "$SRT" \
  -c copy -c:s mov_text -metadata:s:s:0 language=eng "$OUT"

echo "BUILT: $OUT"
echo "       $SRT (sidecar subtitles)"
ffprobe -v quiet -of csv=p=0 -show_entries format=duration "$OUT" \
  | awk '{printf "       duration: %d:%02d\n", $1/60, $1%60}'
