"""Score, foley and voice mix for 'How your phone hears you'."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = '/home/v6/lemo-opuscar'
sys.path.insert(0, os.path.join(LIB, 'core', 'audio'))
import numpy as np, soundfile as sf, soxr
import sfx
from sfx import SR, bp, lp, hp, noise, norm, env_exp, t_, add

OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
EV = json.load(open(os.path.join(HERE, 'events.json')))
DUR = float(EV['dur']); EV = EV['ev']
N = int(round(DUR * SR)) + SR

music = np.zeros((N, 2))
fx = np.zeros((N, 2))

def tone(freq, v=1.0, dur=0.3):
    t = t_(dur)
    x = np.sin(2*np.pi*freq*t)*env_exp(dur, 0.14)
    return norm(x, v)

# calm low pulse, sparse
t0 = 0.3
while t0 < DUR - 0.3:
    add(music, tone(98, 0.10, 0.6), t0, 0.14, 0.0)
    add(music, tone(147, 0.05, 0.6), t0 + 0.05, 0.14, 0.0)
    t0 += 1.0

for e in EV:
    if e['type'] == 'vo':
        add(fx, sfx.click(1.0, 0.5), e['t'] - 0.08, 0.2, 0.0)
    if e['type'] == 'cap':
        add(fx, sfx.click(1.0, 0.4), e['t'], 0.2, 0.0)

voice = np.zeros(N); vo_times = {}
for e in EV:
    if e['type'] != 'vo': continue
    y, sr = sf.read(os.path.join(HERE, 'voice', e['id'] + '.wav'))
    if y.ndim > 1: y = y.mean(1)
    y = soxr.resample(y, sr, SR, quality='HQ')
    y = sfx.compress(y, thr=0.22, ratio=3.2, att=0.004, rel=0.09)
    y = sfx.limit(y, 0.9)
    s = int(e['t'] * SR); e2 = min(N, s + len(y))
    voice[s:e2] += y[:e2 - s]
    vo_times[e['id']] = (e['t'], e['t'] + len(y) / SR)

duck = np.ones(N)
for (a, b) in vo_times.values():
    i0, i1 = int(max(0, a - 0.12) * SR), int(min(DUR, b + 0.10) * SR)
    duck[i0:i1] = 0.35
k = int(0.08 * SR); kern = np.hanning(k); kern /= kern.sum()
duck = np.convolve(duck, kern, mode='same')

mix = np.zeros((N, 2))
mix[:, 0] += voice; mix[:, 1] += voice
mix += music * 0.35 * duck[:, None]
mix += fx * 0.7 * (0.5 + 0.5 * duck[:, None])

n_end = int(round(DUR * SR))
mix = sfx.limit(mix[:n_end], 0.94)
sf.write(os.path.join(OUT, 'mix.wav'), mix, SR, subtype='FLOAT')
print('mix.wav written', round(len(mix) / SR, 3), 's')
