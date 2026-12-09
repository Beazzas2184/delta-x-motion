#!/usr/bin/env python3
"""Do spec ao vídeo pronto.   python3 fazer.py exemplos/noticia-narrado.json [--idiomas pt,en,es,ar] [--saida pasta]
Gera em saida/<id>/: <id>.mp4 (com trilha), <id> (sem musica).mp4, capa.png, roteiro.txt, legenda.txt e folha.png (quadros para conferir).
modo "narrado": voz-guia sintética marca o tempo (o Gustavo regrava por cima do roteiro) · modo "legendas": sem voz, as legendas contam a história."""
import sys, json, re, subprocess, asyncio, importlib
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
KIT = Path(__file__).resolve().parent
for p in ('moldes', 'audio', 'voz'): sys.path.insert(0, str(KIT / p))
from idiomas import L as LOC, resolver, IDIOMAS
SR = 48000
limpo = lambda s: re.sub(r'[*|]', '', s).strip()

def tempos_e_voz(spec, pasta):
    falas = spec['falas']; t = .7; tempos = []
    vz = LOC[spec.get('idioma', 'pt')]['voz']
    arq = Path(spec['voz_arquivo']) if spec.get('voz_arquivo') else None; arq = arq if arq is None or arq.is_absolute() else KIT / arq
    if arq is not None and not arq.exists(): print('AVISO: narração não encontrada, seguindo sem ela:', arq)
    if arq is not None and arq.exists() and spec.get('tempos'):        # narração pronta (ElevenLabs ou gravação): áudio + [início, fim] de cada fala
        off = spec.get('voz_inicio', .5)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(arq), '-ac', '1', '-ar', str(SR), str(pasta / 'voz-bruta.wav')], check=True)
        x, _ = sf.read(pasta / 'voz-bruta.wav', dtype='float32'); (pasta / 'voz-bruta.wav').unlink(); T = [list(t) for t in spec['tempos']]; assert len(T) == len(falas), 'tempos: um par por fala'
        g = spec.get('respiro', 0)                                         # respiro: segundos de silêncio a mais entre uma fala e a seguinte (a fala 'pausa' de cada fala soma)
        if g or any(f.get('pausa') for f in falas):
            cortes = [0] + [int((T[i][1] + T[i + 1][0]) / 2 * SR) for i in range(len(T) - 1)] + [len(x)]; pcs = []; acc = 0.
            for i in range(len(T)):
                seg = x[cortes[i]:cortes[i + 1]].copy(); n = min(len(seg) // 2, int(.012 * SR)); r = np.linspace(0, 1, n, dtype=np.float32); seg[:n] *= r; seg[-n:] *= r[::-1]
                T[i] = [T[i][0] + acc, T[i][1] + acc]; e = (g + falas[i].get('pausa', 0)) if i < len(T) - 1 else 0; pcs += [seg, np.zeros(int(e * SR), np.float32)]; acc += int(e * SR) / SR
            x = np.concatenate(pcs)
        out = np.concatenate([np.zeros(int(off * SR), np.float32), x, np.zeros(int(.5 * SR), np.float32)]); out *= .9 / np.abs(out).max(); sf.write(pasta / 'voz.wav', out, SR)
        return [(round(a + off, 3), round(b + off, 3)) for a, b in T], pasta / 'voz.wav'
    if spec.get('modo') == 'narrado' and vz:
        from tts import falar
        buf = np.zeros(int(150 * SR), np.float32)
        for f in falas:
            if f.get('acao') == 'cta': t += .6
            x, sr = falar(f.get('voz') or limpo(f['texto']), voz=vz[0], lang=vz[1]); x = resample_poly(x, SR, sr).astype(np.float32); buf[int(t * SR):int(t * SR) + len(x)] += x
            d = len(x) / SR; tempos.append((round(t, 3), round(t + d, 3))); t += d + f.get('pausa', .9 if f.get('acao') == 'ato' else .4)
        out = buf[:int((tempos[-1][1] + .5) * SR)]; out *= .9 / np.abs(out).max(); sf.write(pasta / 'voz.wav', out, SR); return tempos, pasta / 'voz.wav'
    for f in falas:                                                    # ritmo de leitura: ~3 palavras por segundo, com piso
        tela = f.get('acao') in ('ato', 'fecho') or (f.get('bloco') or {}).get('tipo') in ('tela', 'titulo')
        d = max(2.4, .42 * len(limpo(f.get('tela') or (f.get('bloco') or {}).get('texto') or f['texto']).split()) + 1.0) if tela else max(1.5, .36 * len(limpo(f['texto']).split()) + .6)
        tempos.append((round(t, 3), round(t + d, 3))); t += d + f.get('pausa', .25)
    return tempos, None

async def capa(pasta, t, titulo):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto(f'file://{pasta}/peca.html?render=1'); await pg.wait_for_timeout(1500)
        await pg.evaluate(f'window.__seek({round(t * 30)})'); await pg.evaluate('t => window.__capa(t)', titulo); await pg.wait_for_timeout(300)
        await (await pg.query_selector('#stage')).screenshot(path=str(pasta / 'capa.png')); await b.close()

def main():
    bruto = json.loads(Path(sys.argv[1]).read_text()); raiz = (Path(sys.argv[sys.argv.index('--saida') + 1]) if '--saida' in sys.argv else KIT / 'saida')
    idiomas = sys.argv[sys.argv.index('--idiomas') + 1].split(',') if '--idiomas' in sys.argv else [bruto.get('idioma', 'pt')]
    for idioma in idiomas:
        assert idioma in IDIOMAS, idioma; spec = resolver(bruto, idioma); spec['idioma'] = idioma
        if len(idiomas) > 1 or '--idiomas' in sys.argv: spec['id'] = f"{bruto['id']}-{idioma}"
        for k in ('voz_arquivo', 'tempos'):                                                 # narração por idioma: {"pt": ..., "en": ...}; idioma sem narração não herda a de outro
            if isinstance(bruto.get(k), dict) and idioma not in bruto[k]: spec.pop(k, None)
        if idioma != 'pt' and not bruto.get('narrar_todos'): spec['modo'] = 'legendas'      # sem narração pronta, só o português tem voz-guia; com voz_arquivo + tempos do idioma, o vídeo sai narrado
        um(spec, (raiz / spec['id']).resolve())

def um(spec, pasta):
    pasta.mkdir(parents=True, exist_ok=True)
    molde = importlib.import_module(spec.get('molde', 'cenarios'))
    falas_tela = [f for f in spec['falas'] if f.get('acao') != 'cta']; tempos, voz = tempos_e_voz(spec, pasta)
    info = molde.montar(dict(spec, falas=falas_tela), tempos[:len(falas_tela)], pasta)
    from musica import trilha; from mix import mixar
    mus = KIT / spec.get('musica', 'audio/trilha-delta-x.mp3')                 # trilha fixa da marca (ElevenLabs Music); sem o arquivo, cai na trilha gerada pelo kit
    if mus.exists(): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-stream_loop', '-1', '-i', str(mus), '-t', str(info['total']), '-af', f"loudnorm=I=-14:TP=-1.5,afade=t=in:d=0.5,afade=t=out:st={max(0, info['t_marca'] - .4):.2f}:d=1.4", '-ar', str(SR), '-ac', '2', str(pasta / 'trilha.wav')], check=True)
    else: trilha(pasta / 'trilha.wav', **info['secoes'])
    mixar(pasta, info['eventos'], info['total'], info['t_marca'], voz)
    nome = spec['id']; mp4 = pasta / f'{nome}.mp4'
    r = subprocess.run([sys.executable, str(KIT / 'motor' / 'render.py'), str(pasta / 'peca.html'), '-o', str(mp4), '--audio', str(pasta / 'mix.wav'), '--no-check', '--sheet', '--sheet-count', '18'], capture_output=True, text=True)
    print(r.stdout[-400:], r.stderr[-400:])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(mp4), '-i', str(pasta / 'mix-sem-musica.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', str(pasta / f'{nome} (sem musica).mp4')], check=True)
    for f in pasta.glob('*_sheet.png'): f.rename(pasta / 'folha.png')
    T = info.get('T', {}); t_capa = info.get('t_capa') or (min(T['lado'] + 3, T['fecho'] - .3) if T['lado'] < 8e3 else T['dispara'] + 2.4)
    ouro_capa = '#8C7642' if spec.get('visual', 'escuro') != 'escuro' else '#C2AF7A'
    asyncio.run(capa(pasta, t_capa, re.sub(r'\*(.+?)\*', rf'<span style="color:{ouro_capa}">\1</span>', spec['capa']).replace('|', '<br>') if spec.get('capa') else re.sub(r'\*(.+?)\*', rf'<span style="color:{ouro_capa}">\1</span>', spec['falas'][0]['texto']).replace('|', '<br>')))
    (pasta / 'roteiro.txt').write_text('\n\n'.join(limpo(f['texto']) for f in spec['falas']) + '\n'); (pasta / 'legenda.txt').write_text(spec.get('post', '') + '\n')
    for lixo in ('trilha.wav', 'voz-proc.wav'): (pasta / lixo).unlink(missing_ok=True)
    print('pronto:', pasta, f"{info['total']} s")
if __name__ == '__main__': main()
