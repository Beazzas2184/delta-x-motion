"""Partitura de efeitos sonoros: lê os beats de um corte e posiciona os efeitos no mesmo frame em que
cada coisa acontece na tela (mesmas contas de tempo do reel.js). Gera a faixa de efeitos (WAV)."""
import re
import numpy as np
import soundfile as sf
from pathlib import Path

SR = 48000
KIT_DIR = Path(__file__).resolve().parent / 'sfx'
_kit = {}
def kit(nome):
    if nome not in _kit: _kit[nome] = sf.read(KIT_DIR / f'{nome}.wav', dtype='float32')[0]
    return _kit[nome]

def fr(t): return round(t * 30)
def taxa(x, r):                                # r > 1: mais agudo e curto
    if abs(r - 1) < 1e-3: return x
    n = int(len(x) / r); src = np.arange(n) * r
    return np.stack([np.interp(src, np.arange(len(x)), x[:, c]) for c in range(2)], 1).astype(np.float32)

def eventos(cut):
    ev = []                                    # (tempo em s, nome, ganho, taxa)
    beats, words = cut['beats'], cut['words']
    for i, bt in enumerate(beats):
        t0, t1 = bt['t']; F = max(0, fr(t0) - 4); tipo = bt['tipo']
        if tipo == 'fim': continue             # a assinatura já tem o som original da marca
        if i == 0:
            ev += [(0.04, 'snap', .32, 1), (0.10, 'impacto_leve', .42, 1)]
            if bt.get('titulo') and bt.get('tituloAte') and bt['tituloAte'] < t1 - .6:
                ev.append((bt['tituloAte'] - .12, 'whoosh_curto', .3, 1.1))
        else:
            ev.append((t0 - .28, 'whoosh' if i % 2 else 'whoosh_curto', .42, 1))
        if tipo == 'video' and i > 0:
            ev.append((t0 + .06, 'snap', .28, 1))
        elif tipo in ('cadeia', 'lista', 'mapa'):
            for k, it in enumerate(bt.get('itens', [])):
                tt = it.get('t') if isinstance(it, dict) else None
                s = max(0, fr(tt) - F - 6) if tt is not None else k * (14 if tipo == 'cadeia' else 12)
                ev.append(((F + s + 6) / 30, 'pop', .42, 1 + .07 * k))          # escada de pops que sobe de tom
        elif tipo == 'versus':
            ev.append(((F + 6) / 30, 'pop', .4, 1))
            sb = max(8, fr(bt['bEm']) - F - 6) if bt.get('bEm') is not None else 12
            ev.append(((F + sb + 6) / 30, 'pop', .44, 1.12))
        elif tipo == 'numero':
            de, ate, dur = bt.get('de', 0), bt['valor'], bt.get('conta', 40)
            if ate != de:
                last, lastf = None, -9
                for f in range(dur + 1):
                    u = f / dur; v = round(de + (ate - de) * (1 - (1 - u) ** 3))
                    if v != last and f - lastf >= 2:
                        ev.append(((F + 4 + f) / 30, 'tick', .26, 1 + .4 * u)); last, lastf = v, f
                ev.append(((F + 4 + dur) / 30 + .03, 'ding', .3, 1))
            else:
                ev.append(((F + 6) / 30, 'impacto_leve', .32, 1.2))
        elif tipo == 'frase':
            texto = bt.get('texto', ''); k = len(re.sub(r'\[\[.*', '', texto.replace('\n', ' ')).split())
            st = bt.get('stagger', 3)
            ev.append(((F + 2 + k * st + 6) / 30 if '[[' in texto else (F + 10) / 30, 'impacto_leve', .4, 1))
        elif tipo == 'grafico':
            draw = bt.get('desenho', 46)
            ev.append(((F + 12) / 30, 'sweep', .28, float(np.clip(1.0 / (draw / 30), .45, 1.5))))
            if bt.get('nivel'):
                nt = bt['nivel'].get('em')
                s = fr(nt) - F if nt is not None else 12 + draw * .55
                ev.append(((F + s + 4) / 30, 'tick', .36, .8))
        elif tipo == 'vendas':
            hits = [w['s'] for w in words if t0 - .1 <= w['s'] < t1 and re.match(r'^vend[ei]u', w['w'], re.I)][:8]
            for k, h in enumerate(hits):
                ev += [(h - .02, 'impacto', .36 + .06 * k, 1 - .045 * k), (h, 'tick', .22, 1.2 + .1 * k)]
    return sorted(ev)

def faixa(cut, total, destino):
    n = int((total + 3) * SR); mix = np.zeros((n, 2), np.float32)
    for t, nome, g, r in eventos(cut):
        x = taxa(kit(nome), r) * g; a = int(max(0, t) * SR); b = min(n, a + len(x))
        mix[a:b] += x[:b - a]
    pk = np.abs(mix).max()
    if pk > .85: mix *= .85 / pk
    sf.write(destino, mix, SR)
    return len(eventos(cut))
