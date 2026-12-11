#!/usr/bin/env bash
# Build one Short end to end:  ./build.sh 01-non-engineering-books
# Optional natural voice: set PIPER_BIN (piper executable) and PIPER_MODEL (.onnx voice from rhasspy/piper-voices).
set -euo pipefail
cd "$(dirname "$0")"
KEY="$1"
OUT="../videos"; WORK="${WORK_DIR:-/tmp/shorts-work}/$KEY"
mkdir -p "$OUT" "$WORK"

node -e "global.window={};require('./videos.js');console.log(JSON.stringify(window.VIDEOS['$KEY'].scenes.map(s=>s.speak||s.say)))" > "$WORK/lines.json"

VOICE=""
if [[ -n "${VOICE_LINES_DIR:-}" && -d "${VOICE_LINES_DIR}/$KEY" ]]; then
  # ready-made voice lines (e.g. vidIQ voiceover): line0.mp3 … one per scene
  python3 lines_voice.py "$VOICE_LINES_DIR/$KEY" "$WORK/voice.wav" "$WORK/durations.json"
  VOICE="$WORK/voice.wav"
  node render.js "$KEY" "$WORK/silent.mp4" "$WORK/durations.json"
elif [[ -n "${PIPER_MODEL:-}" && -f "${PIPER_MODEL}" ]]; then
  python3 tts.py "${PIPER_BIN:-piper}" "$PIPER_MODEL" "$WORK/lines.json" "$WORK/voice.wav" "$WORK/durations.json"
  VOICE="$WORK/voice.wav"
  node render.js "$KEY" "$WORK/silent.mp4" "$WORK/durations.json"
else
  node render.js "$KEY" "$WORK/silent.mp4" -
  cp "$WORK/silent.durations.json" "$WORK/durations.json"
fi

python3 audio.py "$WORK/durations.json" "$WORK/track.wav" $VOICE
ffmpeg -y -loglevel error -i "$WORK/silent.mp4" -i "$WORK/track.wav" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT/$KEY-short.mp4"
ffmpeg -y -loglevel error -ss 2.2 -i "$OUT/$KEY-short.mp4" -frames:v 1 "$OUT/$KEY-short-thumbnail.png"
echo "built $OUT/$KEY-short.mp4"
