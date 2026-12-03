#!/usr/bin/env python3
"""Narração pronta (ElevenLabs, voz clonada "Gustavo Delomo") em qualquer idioma do spec.

1) Texto para gerar a fala (uma fala por parágrafo, na ordem do spec):
     python3 voz/narracao.py texto <spec.json> <idioma>
   Usa o campo "voz" da fala quando existe (texto ou dicionário por idioma: números por extenso, pronúncia); senão o "texto" limpo.
   Gere o roteiro inteiro em UMA geração (eleven_v4, voice_id TQXGTre23ggjiqZfbxCb, 1 tomada) e salve o mp3 em vozes/<id>-<idioma>.mp3.

2) Tempos de cada fala a partir da transcrição com marcação por palavra (Scribe, arquivo words.json):
     python3 voz/narracao.py alinhar <spec.json> <idioma> <words.json> [--gravar]
   Com --gravar, escreve no spec: "voz_arquivo": {"<idioma>": "vozes/<id>-<idioma>.mp3"} e "tempos": {"<idioma>": [[início, fim], ...]}.
   fazer.py usa a narração do idioma quando o arquivo e os tempos existem; sem eles, o idioma sai como antes (voz-guia em pt, legendas nos outros)."""
import sys, json, re, difflib, unicodedata
from pathlib import Path
limpo = lambda s: re.sub(r'[*|\u200e\u200f\u202a-\u202e]', '', s).strip()
def falas_texto(spec, idioma):
    out = []
    for f in spec['falas']:
        v = f.get('voz'); v = v.get(idioma) if isinstance(v, dict) else (v if idioma == 'pt' else None)
        t = f['texto']; t = t.get(idioma, t.get('pt')) if isinstance(t, dict) else t
        t = (v or limpo(t)).strip(); out.append(t[0].upper() + t[1:])
    return out
def norm(w):
    w = unicodedata.normalize('NFKD', w.lower()); return ''.join(c for c in w if c.isalnum())
def alinhar(falas, palavras):
    P = [p for p in palavras if p.get('type', 'word') == 'word' and norm(p['text'])]; a = []; dono = []
    for i, t in enumerate(falas):
        for w in t.split():
            if norm(w): a.append(norm(w)); dono.append(i)
    b = [norm(p['text']) for p in P]; mapa = {}
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size): mapa[blk.a + k] = blk.b + k
    assert len(mapa) >= .7 * len(a), f'transcrição muito diferente do roteiro ({len(mapa)}/{len(a)} palavras casadas)'
    tempos = []
    for i in range(len(falas)):
        idx = [mapa[k] for k in range(len(a)) if dono[k] == i and k in mapa]
        assert idx, f'fala {i + 1} não encontrada na transcrição: {falas[i]!r}'
        tempos.append([round(P[min(idx)]['start'], 2), round(P[max(idx)]['end'], 2)])
    for i in range(1, len(tempos)):                                   # falas não se sobrepõem
        if tempos[i][0] < tempos[i - 1][1]: tempos[i][0] = tempos[i - 1][1]
    return tempos
if __name__ == '__main__':
    cmd, arq, idioma = sys.argv[1], Path(sys.argv[2]), sys.argv[3]; spec = json.loads(arq.read_text()); falas = falas_texto(spec, idioma)
    if cmd == 'texto': print('\n\n'.join(falas))
    elif cmd == 'alinhar':
        d = json.loads(Path(sys.argv[4]).read_text()); d = d.get('words', d) if isinstance(d, dict) else d; tempos = alinhar(falas, d)
        for t, f in zip(tempos, falas): print(f'{t[0]:7.2f} {t[1]:7.2f}  {f[:60]}')
        if '--gravar' in sys.argv:
            for k, v in (('voz_arquivo', f"vozes/{spec['id']}-{idioma}.mp3"), ('tempos', tempos)):
                if not isinstance(spec.get(k), dict) or (k == 'tempos' and isinstance(spec.get(k), list)): spec[k] = {}
                spec[k][idioma] = v
            arq.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + '\n'); print('gravado em', arq)
