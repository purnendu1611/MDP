"""Voice every scene with Piper (open-source TTS, github.com/OHF-Voice/piper1-gpl) and time the scenes to the speech.

Usage: python3 tts.py <piper-binary> <voice.onnx> <lines.json> <voice.wav> <durations.json>
Each scene lasts as long as its narration plus a short pause, so slides change exactly when the speaker moves on.
"""
import json, subprocess, sys, tempfile, wave, os

piper, model, lines_f, out_wav, dur_f = sys.argv[1:6]
lines = json.load(open(lines_f))
LEAD, TAIL = 0.15, 0.55  # silence before / after each line (seconds)

frames, durs, params = [], [], None
with tempfile.TemporaryDirectory() as tmp:
    for i, text in enumerate(lines):
        p = os.path.join(tmp, f"{i}.wav")
        subprocess.run([piper, "-m", model, "-f", p, "--length-scale", "1.0", "--sentence-silence", "0.25"],
                       input=text.encode(), check=True, capture_output=True)
        with wave.open(p) as w:
            params = w.getparams(); sr = w.getframerate()
            data = w.readframes(w.getnframes())
        speech = len(data) / (2 * sr)
        pad = lambda s: b"\x00\x00" * int(s * sr)
        frames.append(pad(LEAD) + data + pad(TAIL))
        durs.append(round(LEAD + speech + TAIL, 3))

with wave.open(out_wav, "w") as w:
    w.setparams(params); w.writeframes(b"".join(frames))
json.dump(durs, open(dur_f, "w"))
print("voice:", out_wav, "scenes:", durs)
