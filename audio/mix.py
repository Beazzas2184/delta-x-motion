#!/usr/bin/env python3
"""Mixagem final: efeitos nos eventos + trilha (abaixa sob a voz) + voz (se houver) + som da marca na assinatura.
mixar(pasta, eventos, total, t_marca, voz=None) → grava mix.wav e mix-sem-musica.wav na pasta. Voz fica ~13 dB acima da música."""
import subprocess, sys, numpy as np, soundfile as sf
from pathlib import Path
from scipy.signal import resample_poly
AQUI = Path(__file__).resolve().parent; sys.path.insert(0, str(AQUI))
from sfx_eventos import kit, taxa, SR
def mixar(pasta, eventos, total, t_marca, voz=None):
    pasta = Path(pasta); N = int(total * SR); buf = np.zeros((N + 3 * SR, 2), np.float32)
    for t, nome, g, r in sorted(eventos):
        x = taxa(kit(nome), r) * g * 1.3; a = int(max(0, t) * SR); b = min(len(buf), a + len(x)); buf[a:b] += x[:b - a]
    sfx = buf[:N]
    def faixa(arq, t0=0):
        x, sr = sf.read(arq, dtype='float32'); x = x if x.ndim > 1 else np.stack([x, x], 1)
        if sr != SR: x = resample_poly(x, SR, sr).astype(np.float32)
        o = np.zeros((N, 2), np.float32); a = int(t0 * SR); k = max(0, min(len(x), N - a)); o[a:a + k] = x[:k]; return o
    mus = faixa(pasta / 'trilha.wav'); marca = faixa(AQUI.parent / 'marca' / 'som.wav', t_marca)
    if voz:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(voz), '-af', 'highpass=f=70,acompressor=threshold=-22dB:ratio=3.5:attack=8:release=160:makeup=4,loudnorm=I=-14:TP=-1.5:LRA=7', '-ar', str(SR), str(pasta / 'voz-proc.wav')], check=True)
        v = faixa(pasta / 'voz-proc.wav'); env = np.abs(v).max(1); w = int(.3 * SR); env = np.clip(np.convolve(env, np.ones(w) / w, 'same') / .06, 0, 1)
        com = mus * .2 * (1 - .4 * env)[:, None] + sfx * .3 * (1 - .3 * env)[:, None] + marca * .4 + v; sem = sfx * .3 * (1 - .3 * env)[:, None] + marca * .4 + v
    else:
        com = mus * .55 + sfx * .5 + marca * .5; sem = sfx * .5 + marca * .5
    for nome, o in (('mix.wav', com), ('mix-sem-musica.wav', sem)):
        o = np.tanh(o); o *= .95 / (np.abs(o).max() + 1e-9); sf.write(pasta / nome, o, SR)
