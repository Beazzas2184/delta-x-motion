#!/usr/bin/env python3
"""Trilha autoral Delta X (piano em ostinato + cordas + batida seca, Ré menor, 84 bpm), montada sobre os tempos do vídeo.
trilha(saida, fim, batida, cheio, pausas, fecho): tempos em segundos —
  batida = entra a batida leve · cheio = batida cheia · pausas = [(ini, fim)] só piano e cordas · fecho = subida + nível máximo · fim = acorde final."""
import numpy as np, soundfile as sf
from scipy import signal
SR = 48000; BPM = 84; B = 60 / BPM; BAR = 4 * B
def trilha(saida, fim, batida, cheio, pausas, fecho, semente=5):
    rng = np.random.default_rng(semente); DUR = fim + 3.0; N = int(DUR * SR)
    q = lambda t: round(t / B) * B
    mid = lambda m: 440 * 2 ** ((m - 69) / 12)
    lp = lambda x, f, o=2: signal.sosfilt(signal.butter(o, f, 'low', fs=SR, output='sos'), x)
    hp = lambda x, f, o=2: signal.sosfilt(signal.butter(o, f, 'high', fs=SR, output='sos'), x)
    def add(buf, x, t):
        a = int(t * SR)
        if 0 <= a < N: k = min(len(x), N - a); buf[a:a + k] += x[:k]
    def piano(m, dur=2.2, vel=1.0):
        f = mid(m); n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n)
        for k in range(1, 9):
            fk = f * k * (1 + .0004 * k * k)
            if fk > 9000: break
            x += np.sin(2 * np.pi * fk * t + rng.uniform(0, 6.28)) * (1 / k ** (1.25 - .25 * vel)) * np.exp(-t * (1.1 + .55 * k) * (1 + (m - 50) / 60))
        x += lp(rng.standard_normal(n), 2500) * np.exp(-t / .012) * .25
        return x * np.minimum(1, t / .004) * np.minimum(1, (dur - t) / .08) * vel * .22
    def cordas(notas, dur, g=1.0):
        n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n)
        for m in notas:
            for d in (-.006, -.002, .003, .007): x += signal.sawtooth(2 * np.pi * mid(m) * (1 + d) * t + rng.uniform(0, 6.28)) * (1 + .15 * np.sin(2 * np.pi * 5.2 * t + rng.uniform(0, 6)))
        return hp(lp(x, 1700) * np.sin(np.pi * np.clip(t / dur, 0, 1)) ** .7, 120) * g * .018
    def kick():
        n = int(.42 * SR); t = np.arange(n) / SR; return np.tanh(np.sin(2 * np.pi * np.cumsum(48 + 95 * np.exp(-t / .028)) / SR) * np.exp(-t / .16) * 2.2) * .5 + lp(rng.standard_normal(n), 3000) * np.exp(-t / .004) * .15
    def caixa():
        n = int(.26 * SR); t = np.arange(n) / SR; return hp(rng.standard_normal(n), 1400) * np.exp(-t / .07) * .32 + np.sin(2 * np.pi * 190 * t) * np.exp(-t / .05) * .3
    def chimbal(g=1.0):
        n = int(.06 * SR); t = np.arange(n) / SR; return hp(rng.standard_normal(n), 7500) * np.exp(-t / .016) * .1 * g
    PROG = [(38, [62, 65, 69, 74], 77), (34, [62, 65, 70, 74], 74), (31, [62, 67, 70, 74], 70), (33, [61, 64, 69, 73], 73)]
    PAD = [[50, 57, 62, 65], [46, 53, 58, 62], [43, 50, 55, 58], [45, 52, 57, 61]]; OST = [0, 2, 1, 2, 3, 2, 1, 2]
    S = dict(batida=q(batida), cheio=q(cheio), fecho=q(fecho), fim=q(fim)); P = [(q(a), q(b)) for a, b in pausas]
    em_pausa = lambda t: any(a <= t < b for a, b in P)
    def nivel(t):
        if t < S['batida'] or em_pausa(t): return 0
        if t >= S['fecho']: return 3
        return 2 if t >= S['cheio'] else 1
    pn, st, dr = np.zeros(N), np.zeros(N), np.zeros(N)
    for b in range(int(S['fim'] / BAR) + 1):
        t0 = b * BAR; baixo, tr, tema = PROG[b % 4]
        if t0 >= S['fim']: break
        for i, o in enumerate(OST):
            t = t0 + i * B / 2
            if t < S['fim']: add(pn, piano(tr[o], 1.6, (.62 if i % 2 else .8) + .06 * nivel(t)), t + rng.uniform(-.004, .004))
        for k in (0, 2):
            t = t0 + k * B
            if t < S['fim']: add(pn, piano(baixo, 2.8, .95), t); add(pn, piano(baixo + 12, 2.4, .6), t)
        if (b >= 2 and nivel(t0) >= 1) or b % 8 >= 4: add(pn, piano(tema + (12 if b % 8 >= 4 and nivel(t0) >= 2 else 0), 3.0, .9), t0 + (B if b % 2 else 0))
        if nivel(t0) >= 1 or em_pausa(t0): add(st, cordas(PAD[b % 4] + ([PAD[b % 4][2] + 12] if nivel(t0) >= 2 else []), BAR * 1.15, .8 + .25 * nivel(t0)), max(0, t0 - .1))
        for i in range(16):
            t = t0 + i * B / 4; lv = nivel(t)
            if lv == 0 or t >= S['fim']: continue
            if i in (0, 10) or (lv >= 2 and i == 7): add(dr, kick(), t)
            if i in (4, 12): add(dr, caixa() * (1 if lv >= 2 else .7), t)
            if i % 2 == 0 or (lv >= 2 and i in (3, 11, 15)): add(dr, chimbal(1 if i % 4 == 0 else .6), t)
    n = int(3.4 * SR); u = np.linspace(0, 1, n); add(st, hp(lp(rng.standard_normal(n), 6000), 800) * u ** 2.4 * .05, max(0, S['fecho'] - 3.4))
    for m in (26, 38, 50, 57, 62, 65, 69): add(pn, piano(m, 5.5, .9), S['fim'])
    add(st, cordas([38, 50, 57, 62, 65], 5.0, 1.0), S['fim'] - .1); add(dr, kick(), S['fim'])
    ir = rng.standard_normal(int(1.6 * SR)) * np.exp(-np.arange(int(1.6 * SR)) / (.38 * SR)); ir = lp(ir, 5000) / 60
    seco = pn + st; mol = signal.fftconvolve(seco, ir)[:N]
    mix = np.stack([seco + mol * .9 + dr + np.roll(mol, 331) * .25, seco + np.roll(mol, 613) * .9 + dr], 1); fo = int(.6 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
    mix = np.tanh(mix * .8); mix *= .7 / np.abs(mix).max(); sf.write(saida, mix.astype(np.float32), SR)
