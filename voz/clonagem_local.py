#!/usr/bin/env python3
"""Narração local com a voz clonada do Gustavo — OmniVoice (VoiceStudio), sem ElevenLabs.

Clonagem zero-shot a partir de um clipe de referência + transcrição. A voz clonada do
Gustavo é usada SOMENTE nos vídeos da Delta X (mesma regra da voz ElevenLabs da casa).
Motor: pacote `omnivoice` (modelo Apache-2.0). Roda com o pacote do pip
(`pip install omnivoice`) e também com a variante empacotada no VoiceStudio.

Pesos (Hugging Face é bloqueado na nuvem; ficam no release `pesos-omnivoice` deste repo):
    gh release download pesos-omnivoice -R Beazzas2184/delta-x-motion   # ou curl nos 2 links
    cat omnivoice.tar.gz.part-* | tar -xzf - && rm omnivoice.tar.gz.part-*   # cria ./OmniVoice (3,1 GB)
Referência da voz: voz/ref/gustavo-pt.wav + .txt (10 s, tirados de um vídeo narrado, trilha subtraída).
Na CPU de 2 núcleos, 32 passos levam ~35 s por segundo de áudio; 16 passos, cerca da metade.

Uso:
    python3 voz/clonagem_local.py <spec.json> <idioma> --modelo <pasta do checkpoint> \
        [--ref voz/ref/gustavo-pt.wav] [--ref-texto voz/ref/gustavo-pt.txt] \
        [--passos 32] [--gravar]

Gera UMA fala por vez (campo `voz` do spec), concatena com o respiro do spec
(+ `pausa` da fala) e salva `vozes/<id>-<idioma>.mp3`. Com --gravar, escreve
`voz_arquivo` e `tempos` direto no spec — sem transcrição: os tempos saem da montagem.
"""
import argparse, json, sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KIT / 'voz'))
from narracao import falas_texto  # noqa: E402  (mesma extração de texto da ElevenLabs)

LINGUA = {'pt': 'Portuguese', 'en': 'English', 'es': 'Spanish', 'ar': 'Arabic'}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('spec'); ap.add_argument('idioma', choices=list(LINGUA))
    ap.add_argument('--modelo', required=True, help='pasta local do checkpoint OmniVoice (ou repo id)')
    ap.add_argument('--ref', default=str(KIT / 'voz/ref/gustavo-pt.wav'))
    ap.add_argument('--ref-texto', default=str(KIT / 'voz/ref/gustavo-pt.txt'))
    ap.add_argument('--passos', type=int, default=32)
    ap.add_argument('--guidance', type=float, default=2.0)
    ap.add_argument('--gravar', action='store_true')
    a = ap.parse_args()

    import os
    if Path(a.modelo).is_dir():                       # checkpoint local: nada de consultar o Hugging Face
        os.environ.setdefault('HF_HUB_OFFLINE', '1'); os.environ.setdefault('TRANSFORMERS_OFFLINE', '1')
    import numpy as np, torch, soundfile as sf
    from omnivoice.models.omnivoice import OmniVoice
    try:                                              # variante do VoiceStudio
        from omnivoice.utils.dtype import tts_dtype_name
        dtype, extra = getattr(torch, tts_dtype_name('cpu')), {'allow_tokenizer_fallback': True}
    except ImportError:                               # pacote do pip
        dtype, extra = torch.float32, {}

    spec_path = Path(a.spec); spec = json.loads(spec_path.read_text())
    falas = falas_texto(spec, a.idioma)
    ref_texto = Path(a.ref_texto).read_text().strip()
    respiro = float(spec.get('respiro', .4) or .4)

    print(f'carregando modelo de {a.modelo} (cpu)…', flush=True)
    model = OmniVoice.from_pretrained(a.modelo, device_map='cpu', dtype=dtype, **extra)
    sr = model.sampling_rate

    import hashlib
    cache = KIT / 'vozes' / 'cache'; cache.mkdir(parents=True, exist_ok=True)
    partes, tempos, t = [], [], 0.0
    for i, (texto, fala) in enumerate(zip(falas, spec['falas'])):
        print(f'[{i + 1}/{len(falas)}] {texto[:60]}…', flush=True)
        ch = hashlib.sha1(f'{texto}|{a.passos}|{a.guidance}|{Path(a.ref).name}'.encode()).hexdigest()[:12]
        cfala = cache / f"{spec['id']}-{a.idioma}-{i:02d}-{ch}.wav"
        if cfala.exists():                            # retoma após queda sem regerar
            audio, _ = sf.read(cfala, dtype='float32')
        else:
            audio = model.generate(text=texto, language=LINGUA[a.idioma],
                                   ref_audio=a.ref, ref_text=ref_texto,
                                   num_step=a.passos, guidance_scale=a.guidance)[0]
            audio = np.asarray(audio, dtype=np.float32).reshape(-1)
            sf.write(cfala, audio, sr)
        audio = np.asarray(audio, dtype=np.float32).reshape(-1)
        dur = len(audio) / sr
        tempos.append([round(t, 2), round(t + dur, 2)])
        partes.append(audio); t += dur
        if i < len(falas) - 1:
            gap = respiro + float(fala.get('pausa', 0) or 0)
            partes.append(np.zeros(int(gap * sr), dtype=np.float32)); t += gap

    tudo = np.concatenate(partes)
    (KIT / 'vozes').mkdir(exist_ok=True)
    wav = KIT / 'vozes' / f"{spec['id']}-{a.idioma}.wav"
    mp3 = KIT / 'vozes' / f"{spec['id']}-{a.idioma}.mp3"
    sf.write(wav, tudo, sr)
    import subprocess
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(wav), '-ac', '1',
                    '-ar', '44100', '-b:a', '128k', str(mp3)], check=True)
    wav.unlink()
    print(f'áudio: {mp3} ({t:.1f} s)')

    for ti, f_ in zip(tempos, falas):
        print(f'{ti[0]:7.2f} {ti[1]:7.2f}  {f_[:60]}')
    if a.gravar:
        for k, v in (('voz_arquivo', f"vozes/{spec['id']}-{a.idioma}.mp3"), ('tempos', tempos)):
            if not isinstance(spec.get(k), dict): spec[k] = {}
            spec[k][a.idioma] = v
        spec_path.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + '\n')
        print('gravado em', spec_path)

if __name__ == '__main__':
    main()
