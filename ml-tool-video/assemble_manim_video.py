"""Assemble the Manim-designed reel: Manim intro/cards/headers/outro + site recordings
+ vidIQ voice lines + synthesized sound effects and music.

Usage: python3 assemble_manim_video.py <voice_audio.wav> <out.mp4>
Paths below point at the session scratchpad where the recordings and renders live.
"""
import json, subprocess, sys, wave
import numpy as np

S = '/tmp/claude-0/s/402485810102/scratchpad'
H = f'{S}/manim/videos/manim_scenes/1920p30'
CL = f'{S}/clips'
W = f'{S}/manimbuild'
subprocess.run(['mkdir', '-p', W], check=True)
voice_src, OUT = sys.argv[1], sys.argv[2]

# voice line timings in the vidIQ voiceover (start, duration)
LINES = [(0, 3.552653), (3.552653, 9.952653), (13.505306, 8.594286), (22.099592, 8.124082),
         (30.223673, 7.88898), (38.112653, 7.88898), (46.001633, 6.765714), (52.767347, 5.564082)]
SITES = ['dts', 'proto', 'elec', 'ard', 'rover', 'algo']
SS = {'dts': 0.0, 'proto': 0.6, 'elec': 3.0, 'ard': 6.0, 'rover': 9.5, 'algo': 0.5}
CARD = 1.5333
INTRO, OUTRO = 4.0, 6.1
enc = ['-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '30', '-an']

def run(c):
    subprocess.run(c, check=True)

# ---- video segments ----
parts = [f'{H}/Intro.mp4']
timeline = []  # (site, seg_start, rec_start, rec_len)
t = INTRO
for i, k in enumerate(SITES, 1):
    seg = LINES[i][1] + 1.4
    rec = seg - CARD
    o = f'{W}/rec{i}.mp4'
    run(['ffmpeg', '-y', '-v', 'error', '-ss', str(SS[k]), '-t', f'{rec:.3f}', '-i', f'{CL}/{k}.mp4', '-i', f'{H}/Header{i}.mov',
         '-filter_complex', '[0:v][1:v]overlay=0:0:eof_action=repeat[v]', '-map', '[v]', '-t', f'{rec:.3f}', *enc, o])
    parts += [f'{H}/Card{i}.mp4', o]
    timeline.append((k, t, t + CARD, rec))
    t += seg
outro_start = t
parts.append(f'{H}/Outro.mp4')
total = outro_start + OUTRO
lst = f'{W}/list.txt'
open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, *enc, f'{W}/video.mp4'])

# ---- audio ----
SR = 44100
N = int(SR * (total + 0.2))
L = np.zeros(N); R = np.zeros(N); rng = np.random.default_rng(3)

def add(sig, at, vol=1.0, pan=0.0, l=L, r=R):
    i = int(at * SR); j = min(N, i + len(sig))
    if i >= N: return
    s = sig[:j - i] * vol
    l[i:j] += s * (1 - max(0, pan)); r[i:j] += s * (1 + min(0, pan))

def env(n, a, d):
    tt = np.arange(n) / SR; return np.minimum(1, tt / max(a, 1e-4)) * np.exp(-tt / d)

def lp(x, k):
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x):
        acc += k * (v - acc); y[i] = acc
    return y

n = int(.06 * SR); tt = np.arange(n) / SR
click = np.sin(2 * np.pi * 2400 * tt) * env(n, .0005, .012) * 0.6 + rng.standard_normal(n) * env(n, .0002, .004) * 0.5
n = int(.12 * SR); tt = np.arange(n) / SR
pop = np.sin(2 * np.pi * np.cumsum(500 + 600 * tt / tt[-1]) / SR) * env(n, .002, .04)
n = int(.6 * SR); tt = np.arange(n) / SR; nz = rng.standard_normal(n)
whoosh = (lp(nz, 0.05) + (nz - lp(nz, 0.3)) * 0.25) * np.sin(np.pi * tt / tt[-1]) ** 2; whoosh /= np.abs(whoosh).max()
n = int(1.4 * SR); tt = np.arange(n) / SR
boom = np.sin(2 * np.pi * (45 + 60 * np.exp(-tt * 8)) * tt) * np.exp(-tt / 0.45) + lp(rng.standard_normal(n), 0.02) * np.exp(-tt / 0.2) * 2
boom /= np.abs(boom).max()
n = int(2.0 * SR); tt = np.arange(n) / SR
chime = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt / d) * a for f, d, a in [(880, .9, 1), (1320, .6, .5), (1760, .4, .3), (2640, .25, .15)])
chime /= np.abs(chime).max()

# music bed (100 bpm, Am F C G)
bpm = 100; beat = 60 / bpm
def note(f, d, v):
    m = int(d * SR); x = np.arange(m) / SR
    return (np.sin(2 * np.pi * f * x) + .3 * np.sin(4 * np.pi * f * x) + .12 * np.sin(6 * np.pi * f * x)) * np.minimum(1, x / .03) * np.exp(-x / (d * .8)) * v
m = int(.35 * SR); x = np.arange(m) / SR; K = np.sin(2 * np.pi * (50 + 80 * np.exp(-x * 25)) * x) * np.exp(-x / .12)
m = int(.25 * SR); x = np.arange(m) / SR; z = rng.standard_normal(m); SN = ((z - lp(z, .2)) * .7 + np.sin(2 * np.pi * 190 * x) * .4) * np.exp(-x / .07)
m = int(.06 * SR); x = np.arange(m) / SR; z = rng.standard_normal(m); HH = (z - lp(z, .5)) * np.exp(-x / .015)
ML = np.zeros(N); MR = np.zeros(N)
chords = [[220, 261.6, 329.6], [174.6, 220, 261.6], [261.6, 329.6, 392], [196, 246.9, 293.7]]
bass = [110, 87.3, 130.8, 98]
b = 0; bar = 4 * beat
while b * bar < total:
    t0 = b * bar; ch = chords[b % 4]
    for k in range(4):
        tb = t0 + k * beat
        add(K if k in (0, 2) else SN, tb, .9 if k in (0, 2) else .35, 0, ML, MR)
        add(HH, tb + beat / 2, .18, .3, ML, MR); add(HH, tb, .12, -.3, ML, MR)
    for j, f in enumerate(ch): add(note(f, bar * .95, .22), t0 + j * .02, 1, (j - 1) * .3, ML, MR)
    for k, f in enumerate([ch[0] * 2, ch[1] * 2, ch[2] * 2, ch[1] * 2]): add(note(f, beat * .9, .1), t0 + k * beat + beat / 2, 1, .4, ML, MR)
    add(note(bass[b % 4], bar * .9, .5), t0, 1, 0, ML, MR)
    b += 1
mx = max(np.abs(ML).max(), np.abs(MR).max())
fade = np.ones(N); fo = int(2.5 * SR); fade[-fo:] = np.linspace(1, 0, fo)
L += ML / mx * fade * 0.2; R += MR / mx * fade * 0.2

# sfx timeline
add(boom, 0.02, .9)
for k2 in range(6): add(pop, 2.1 + k2 * 0.12, .25)
for i, (k, seg0, rec0, rlen) in enumerate(timeline, 1):
    add(whoosh, max(0, seg0 - 0.2), .55)
    add(pop, seg0 + 0.5, .35)            # number drops in
    add(pop, rec0 + 0.1, .3)             # header slides down
    for c in json.load(open(f'{CL}/{k}/clicks.json')):
        tc = c - SS[k]
        if 0 <= tc < rlen - 0.1: add(click, rec0 + tc + 0.03, .55)
add(whoosh, outro_start - 0.2, .55)
for k2 in range(6): add(pop, outro_start + 0.6 + k2 * 0.2, .2)
add(chime, outro_start + 1.9, .5)
fx = np.stack([L, R], 1)

# voice track
vw = subprocess.run(['ffmpeg', '-v', 'error', '-i', voice_src, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
v = np.frombuffer(vw, '<i2').astype(float) / 32768
VO = np.zeros(N)
starts = [0.25] + [seg0 + 0.25 for (_, seg0, _, _) in timeline] + [outro_start + 0.3]
for (s0, d), at in zip(LINES, starts):
    seg = v[int(s0 * SR): int((s0 + d) * SR)]
    i = int(at * SR); j = min(N, i + len(seg)); VO[i:j] += seg[:j - i]

def wav(path, arr):
    a = np.clip(arr, -1, 1); w = wave.open(path, 'wb'); w.setnchannels(arr.shape[1] if arr.ndim > 1 else 1)
    w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype('<i2').tobytes()); w.close()
fx /= max(1, np.abs(fx).max() / .9)
wav(f'{W}/fx.wav', fx); wav(f'{W}/vo.wav', VO)
fc = ('[1:a]aformat=channel_layouts=stereo,volume=1.5,asplit=2[vk][vm];'
      '[0:a][vk]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[duck];'
      '[duck][vm]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]')
run(['ffmpeg', '-y', '-v', 'error', '-i', f'{W}/fx.wav', '-i', f'{W}/vo.wav', '-filter_complex', fc, '-map', '[a]', '-ar', '44100', f'{W}/mix.wav'])
run(['ffmpeg', '-y', '-v', 'error', '-i', f'{W}/video.mp4', '-i', f'{W}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
     '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT])
print('total', round(total, 2), 'outro_start', round(outro_start, 2))
