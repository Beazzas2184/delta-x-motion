#!/usr/bin/env python3
"""Voz-guia em português (Kokoro, voz pm_alex). Baixa os modelos do GitHub na primeira vez (~120 MB, ficam em ~/.cache/kokoro).
Uso como módulo: from tts import falar; x, sr = falar("texto")   ·   Requer: pip install kokoro-onnx soundfile"""
import subprocess, numpy as np
from pathlib import Path
CACHE = Path.home() / '.cache' / 'kokoro'; BASE = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
_k = None
def _modelo():
    global _k
    if _k is None:
        CACHE.mkdir(parents=True, exist_ok=True)
        for f in ('kokoro-v1.0.int8.onnx', 'voices-v1.0.bin'):
            if not (CACHE / f).exists() or (CACHE / f).stat().st_size < 1e6: subprocess.run(['curl', '-sSL', '-o', str(CACHE / f), BASE + f], check=True)
        from kokoro_onnx import Kokoro
        _k = Kokoro(str(CACHE / 'kokoro-v1.0.int8.onnx'), str(CACHE / 'voices-v1.0.bin'))
    return _k
def falar(texto, voz='pm_alex', velocidade=1.05, lang='pt-br'):
    x, sr = _modelo().create(texto, voice=voz, speed=velocidade, lang=lang); x = np.asarray(x, np.float32)
    nz = np.where(np.abs(x) > .01)[0]
    return (x[max(0, nz[0] - 400):nz[-1] + 1500] if len(nz) else x), sr
if __name__ == '__main__':
    import sys, soundfile as sf
    x, sr = falar(sys.argv[1]); sf.write(sys.argv[2] if len(sys.argv) > 2 else 'fala.wav', x, sr); print(round(len(x) / sr, 2), 's')
