#!/usr/bin/env python3
"""Kit de efeitos sonoros sintetizados (autorais, sem licença de terceiros) para os reels Delta X.
Gera WAV 48 kHz estéreo em sfx/:  whoosh, whoosh_curto, pop, tick, impacto, impacto_leve, sweep, snap, ding.
Uso: python3 sfx.py"""
import numpy as np
from pathlib import Path
from scipy import signal
import soundfile as sf

SR = 48000
OUT = Path(__file__).resolve().parent / 'sfx'; OUT.mkdir(exist_ok=True)
rng = np.random.default_rng(7)

def t_(d): return np.arange(int(d * SR)) / SR
def norm(x, peak=.5): return x / (np.abs(x).max() + 1e-9) * peak
def lp(x, f, o=4): return signal.sosfilt(signal.butter(o, f, 'low', fs=SR, output='sos'), x, axis=0)
def hp(x, f, o=4): return signal.sosfilt(signal.butter(o, f, 'high', fs=SR, output='sos'), x, axis=0)
def bp(x, a, b, o=3): return signal.sosfilt(signal.butter(o, [a, b], 'band', fs=SR, output='sos'), x, axis=0)

def reverb(x, dur=.8, decay=.25, mix=.22, cut=5000):
    n = int(dur * SR); t = np.arange(n) / SR
    out = []
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-t / decay); ir = lp(ir, cut, 2); ir /= np.abs(ir).sum() / 6
        out.append(signal.fftconvolve(x[:, ch] if x.ndim == 2 else x, ir)[:len(x) + n])
    wet = np.stack(out, 1)
    dry = np.zeros_like(wet); dry[:len(x)] = x if x.ndim == 2 else np.stack([x, x], 1)
    return dry * (1 - mix) + wet * mix

def stereo(x, pan=0.):                      # pan -1 (esq) … 1 (dir); aceita pan variando no tempo
    pan = np.broadcast_to(pan, x.shape)
    return np.stack([x * np.cos((pan + 1) * np.pi / 4), x * np.sin((pan + 1) * np.pi / 4)], 1) * np.sqrt(2)

def sweep_noise(d, f0, f1, bw=.9, peak_at=.62):
    """Ruído com banda que varre de f0 a f1 (log), no domínio STFT: o 'vento' de um whoosh."""
    n = int(d * SR); x = rng.standard_normal(n + 2048)
    f, tt, Z = signal.stft(x, SR, nperseg=1024, noverlap=768)
    fc = f0 * (f1 / f0) ** np.clip(tt / d, 0, 1)
    lf = np.log2(np.maximum(f, 1))[:, None]; mask = np.exp(-.5 * ((lf - np.log2(fc)[None, :]) / (bw / 2)) ** 2)
    _, y = signal.istft(Z * mask, SR, nperseg=1024, noverlap=768); y = y[:n]
    u = np.linspace(0, 1, n); env = np.where(u < peak_at, (u / peak_at) ** 2.2, np.exp(-(u - peak_at) / (1 - peak_at) * 4.5))
    return y * env

def whoosh(d=.46, f0=260, f1=2600, peak=.5):
    y = sweep_noise(d, f0, f1); u = np.linspace(-.7, .7, len(y))
    body = np.sin(2 * np.pi * np.cumsum(np.geomspace(90, 160, len(y))) / SR) * np.exp(-((np.linspace(0, 1, len(y)) - .62) / .18) ** 2) * .35
    return norm(reverb(stereo(y + body * np.abs(y).max(), u), .5, .12, .15), peak)

def pop(f0=1150, f1=430, d=.16, peak=.5):
    t = t_(d); f = f1 + (f0 - f1) * np.exp(-t / .018)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .045) * (1 - np.exp(-t / .0015))
    s += .25 * np.sin(4 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .025)
    click = hp(rng.standard_normal(len(t)), 3000) * np.exp(-t / .0018) * .25
    return norm(reverb(stereo(s + click), .35, .08, .12), peak)

def tick(f=2900, d=.05, peak=.5):
    t = t_(d); s = np.sin(2 * np.pi * f * t) * np.exp(-t / .007) + hp(rng.standard_normal(len(t)), 5000) * np.exp(-t / .0012) * .3
    return norm(stereo(s), peak)

def impacto(d=1.4, peak=.62, leve=False):
    t = t_(d)
    f = 44 + 70 * np.exp(-t / .05)
    sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (.22 if leve else .38))
    body = np.sin(2 * np.pi * 170 * t) * np.exp(-t / .08) * .45
    burst = lp(rng.standard_normal(len(t)), 2400) * np.exp(-t / .035) * (.5 if leve else .9)
    snap_ = hp(rng.standard_normal(len(t)), 2500) * np.exp(-t / .004) * .3
    x = np.tanh((sub + body + burst + snap_) * 1.8)
    return norm(reverb(stereo(x), 1.1, .35 if not leve else .22, .25, 3500), peak * (.75 if leve else 1))

def sweep(d=1.0, peak=.32):
    y = sweep_noise(d, 500, 4200, bw=1.4, peak_at=.85)
    t = t_(d)[:len(y)]; tone = np.sin(2 * np.pi * np.cumsum(np.geomspace(420, 1250, len(y))) / SR) * np.minimum(1, t / d * 1.2) * .25
    return norm(reverb(stereo(y + tone * np.abs(y).max(), np.linspace(-.3, .3, len(y))), .6, .2, .2), peak)

def snap(peak=.45):
    t = t_(.12); s = np.zeros_like(t)
    for at, a in ((0, 1), (.038, .7)):
        m = t >= at; tt = t[m] - at; s[m] += bp(rng.standard_normal(m.sum()), 1800, 7000) * np.exp(-tt / .006) * a
    return norm(reverb(stereo(s), .25, .05, .1), peak)

def ding(f=1318.5, d=1.1, peak=.3):
    t = t_(d); s = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t / (.45 / k ** .7)) for k, a in ((1, 1), (2.01, .35), (3.03, .15), (4.2, .06)))
    s *= 1 - np.exp(-t / .002)
    return norm(reverb(stereo(s), .9, .3, .25), peak)

KIT = {'whoosh': whoosh(), 'whoosh_curto': whoosh(.3, 600, 4200, .42), 'pop': pop(), 'tick': tick(), 'impacto': impacto(),
       'impacto_leve': impacto(leve=True), 'sweep': sweep(), 'snap': snap(), 'ding': ding()}
for k, v in KIT.items():
    sf.write(OUT / f'{k}.wav', v.astype(np.float32), SR)
    print(k, f'{len(v) / SR:.2f}s')
