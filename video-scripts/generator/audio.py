"""Build a soundtrack for a Short: original synthesized music bed + transition whooshes (+ voiceover if present).

Usage: python3 audio.py <durations.json> <out.wav> [voice.wav]
The music is generated from scratch here (no samples), so it is free of copyright claims.
"""
import json, sys, wave
import numpy as np

SR = 44100
durs = json.load(open(sys.argv[1]))
out = sys.argv[2]
voice = sys.argv[3] if len(sys.argv) > 3 else None
total = sum(durs) + 0.5
N = int(total * SR)
t = np.arange(N) / SR
rng = np.random.default_rng(7)

def note(m):  # MIDI -> Hz
    return 440 * 2 ** ((m - 69) / 12)

# Am7 - Fmaj7 - Cmaj7 - G6, 3 s per chord (80 bpm, 4 beats)
chords = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 55, 59, 64], [55, 59, 62, 64]]
bass = [45, 41, 48, 43]
CH = 3.0
music = np.zeros(N)

# warm pad: detuned sines with slow crossfaded envelope
for k in range(int(total / CH) + 2):
    st = k * CH - 0.4
    i0, i1 = max(0, int(st * SR)), min(N, int((st + CH + 0.8) * SR))
    if i1 <= i0: continue
    tt = t[i0:i1] - st
    env = np.clip(tt / 0.8, 0, 1) * np.clip((CH + 0.8 - tt) / 0.8, 0, 1)
    seg = np.zeros(i1 - i0)
    for m in chords[k % 4]:
        f = note(m + 12)
        for det in (-0.12, 0.12):
            seg += np.sin(2 * np.pi * f * (1 + det / 100) * tt) * 0.05
    seg += np.sin(2 * np.pi * note(bass[k % 4]) * tt) * 0.10
    music[i0:i1] += seg * env

# soft plucked arpeggio on eighth notes
step = CH / 8
for j in range(int(total / step)):
    st = j * step
    ch = chords[int(st / CH) % 4]
    m = ch[[0, 2, 1, 3, 2, 1, 3, 2][j % 8]] + 24
    i0, i1 = int(st * SR), min(N, int((st + 1.2) * SR))
    tt = t[i0:i1] - st
    music[i0:i1] += np.sin(2 * np.pi * note(m) * tt) * np.exp(-tt * 5.5) * 0.045 * (0.8 + 0.2 * rng.random())

# gentle "kick" pulse on beats 1 and 3 for movement
beat = CH / 4
for j in range(int(total / beat)):
    if j % 2: continue
    st = j * beat
    i0, i1 = int(st * SR), min(N, int((st + 0.25) * SR))
    tt = t[i0:i1] - st
    music[i0:i1] += np.sin(2 * np.pi * (55 + 60 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14) * 0.12

# whoosh at each scene change: band-limited noise with a swell
fx = np.zeros(N)
acc = 0
for d in durs[:-1]:
    acc += d
    st = acc - 0.35
    i0, i1 = max(0, int(st * SR)), min(N, int((st + 0.7) * SR))
    n = rng.standard_normal(i1 - i0)
    k = 40
    n = np.convolve(n, np.ones(k) / k, mode="same")  # crude low-pass
    tt = (np.arange(i1 - i0) / SR) / 0.7
    fx[i0:i1] += n * np.sin(np.pi * tt) ** 2 * 0.9

mix = music * 0.9 + fx * 0.5
mix[: int(0.5 * SR)] *= np.linspace(0, 1, int(0.5 * SR))  # fade in
fo = int(1.5 * SR); mix[-fo:] *= np.linspace(1, 0, fo)    # fade out

if voice:
    with wave.open(voice) as w:
        v = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768
        vsr, vch = w.getframerate(), w.getnchannels()
    if vch == 2: v = v.reshape(-1, 2).mean(1)
    if vsr != SR: v = np.interp(np.arange(int(len(v) * SR / vsr)) * vsr / SR, np.arange(len(v)), v)
    v = v[:N]; v = np.pad(v, (0, N - len(v)))
    # duck the music under speech
    envv = np.convolve(np.abs(v), np.ones(4410) / 4410, mode="same")
    duck = 1 - 0.6 * np.clip(envv / (envv.max() * 0.25 + 1e-9), 0, 1)
    mix = mix * duck * 0.55 + v * 0.95

mix = mix / (np.abs(mix).max() + 1e-9) * (0.89 if voice else 0.5)
pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
with wave.open(out, "w") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("wrote", out, f"{total:.1f}s", "with voice" if voice else "music only")
