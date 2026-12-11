"""Join ready-made voice lines (one audio file per scene, e.g. from vidIQ) into one voice track and time the scenes.

Usage: python3 lines_voice.py <dir with line0.mp3 … lineN.mp3> <voice.wav> <durations.json>
Each scene lasts as long as its line plus a short pause, so slides change when the speaker moves on.
"""
import json, os, subprocess, sys, wave

src, out_wav, dur_f = sys.argv[1:4]
SR, LEAD, TAIL = 44100, 0.15, 0.45
files = sorted((f for f in os.listdir(src) if f.startswith("line")), key=lambda f: int(f[4:].split(".")[0]))
pad = lambda s: b"\x00\x00" * int(s * SR)
chunks, durs = [], []
for f in files:
    pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", os.path.join(src, f), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         check=True, capture_output=True).stdout
    chunks.append(pad(LEAD) + pcm + pad(TAIL))
    durs.append(round(LEAD + len(pcm) / (2 * SR) + TAIL, 3))
with wave.open(out_wav, "w") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(b"".join(chunks))
json.dump(durs, open(dur_f, "w"))
print("voice:", out_wav, "scenes:", durs)
