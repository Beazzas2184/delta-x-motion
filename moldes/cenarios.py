#!/usr/bin/env python3
"""MOLDE M1 · DOIS CENÁRIOS (padrão escuro Delta X) — o molde do "Subiu forte. Mas o mercado aceitou?" e do "Saiu a notícia".
Um gráfico, um cartão de dado, cenário A, cenário B, frases em tela cheia, fecho e assinatura. Tudo dirigido por um spec (ver exemplos/).
montar(spec, tempos, pasta) grava peca.html e devolve dict(total, t_marca, eventos, secoes) para o áudio."""
import json, re, base64, random
from pathlib import Path
KIT = Path(__file__).resolve().parent.parent
from idiomas import L as LOC, css as css_idioma
G, C, K, MUTED, LINE, PAN = '#C2AF7A', '#FCFCF1', '#090B0C', '#ABB2AB', '#303632', '#0F1214'
NPRE, NPOS = 22, 12; N = NPRE + NPOS
X0, X1, Y0, Y1 = 90, 990, 640, 1340; PXL, PXR, PYT, PYB = 60, 1020, 540, 1430

def _series(spec):
    r = random.Random(spec.get('semente', 11)); mv = lambda nome: {'sobe': 1, 'cai': -1, 'lado': 0}[nome]
    def vela(o, c, m): return (o, max(o, c) + r.uniform(.0008, m), min(o, c) - r.uniform(.0008, m), c)
    sp = mv(spec.get('antes', {}).get('movimento', 'lado')); base = spec['grafico'].get('preco', 5.40); pre = []; o = base
    for k in range(NPRE):
        if k < 12: c = o + (sp * [.006, .004, -.002, .007, .005, -.003, .006, .004, .005, -.002, .007, .006][k] if sp else r.uniform(-.0026, .0026))
        else: c = o + r.uniform(-.0022, .0022) * (1 - (k - 12) / 14)
        pre.append(vela(o, c, .004 if k < 12 else .0025)); o = c
    p0 = o
    def pos(cen):
        s = mv(cen.get('movimento', 'lado')); alvo = p0 * (1 + cen.get('variacao', 0) / 100); out = []; o = p0
        pesos = [.019, .015, .009, -.004, .005, .004, -.003, .004, .002, -.002, .003, .002] if s else [.002, -.0025, .0015, -.001, .0018, -.002, .001, .0012, -.0015, .0008, -.001, .0012]
        esc = (abs(alvo - p0) / sum(pesos)) if s else 1
        for k in range(NPOS): c = o + (s if s else 1) * pesos[k] * esc; out.append(vela(o, c, .004 if s else .003)); o = c
        return out
    return pre, pos(spec['cenarioA']), pos(spec['cenarioB']), p0

def _palavras(txt):                       # "saiu a *notícia*." → [(palavra, dourada)]
    out = []; ouro = False
    for w in txt.split():
        if w.startswith('*'): ouro = True
        out.append((w.replace('*', ''), ouro))
        if w.rstrip('.,?!:;').endswith('*'): ouro = False
    return out
def _tipo(txt): return re.sub(r'\*(.+?)\*', r'<span class="hl">\1</span>', txt).replace('|', '<br>')

def montar(spec, tempos, pasta):
    """tempos: [(inicio, fim)] de cada fala, na ordem do spec."""
    loc = LOC[spec.get('idioma', 'pt')]
    falas = spec['falas']; pre, A, B, P0 = _series(spec); AC = {}
    for f, (s, e) in zip(falas, tempos):
        if f.get('acao'): AC.setdefault(f['acao'], (s, e))
    ini = lambda k, d=None: AC[k][0] if k in AC else d
    def frac(k, x): s, e = AC[k]; return s + (e - s) * x
    fim_fala = tempos[-1][1]
    T = dict(gancho=0.0, linha=frac('abre', .12) if 'abre' in AC else .8, esp=frac('esperado', .55), real1=frac('real', .25), parado=ini('cenarioA'), antes=ini('antes', 9e3),
             cen2=ini('cenario2'), esp2=frac('cenario2', .6), real2=frac('realB', .25), dispara=frac('cenarioB', .2), surp=frac('surpresa', .45) if 'surpresa' in AC else 9e3,
             lado=ini('lado', 9e3), fecho=ini('fecho'), cta=fim_fala + .6)
    T = {k: round(v, 2) for k, v in T.items()}
    atos = []                                                                        # frases em tela cheia: do início da fala até a próxima
    for i, (f, (s, e)) in enumerate(zip(falas, tempos)):
        if f.get('acao') in ('ato', 'fecho'): atos.append(dict(t0=round(s - .06, 2), t1=round((tempos[i + 1][0] - .1) if i + 1 < len(falas) and f['acao'] == 'ato' else T['cta'], 2), h=_tipo(f.get('tela') or f['texto']), fecho=f['acao'] == 'fecho'))
    TOTAL = round(T['cta'] + 8.2, 2)
    PMIN = min(min(x[2] for x in S) for S in (pre, A, B)) - .012; PMAX = max(max(x[1] for x in S) for S in (pre, A, B)) + .016
    xs = lambda k: X0 + (k + .5) * (X1 - X0) / N; ys = lambda p: Y1 - (p - PMIN) / (PMAX - PMIN) * (Y1 - Y0); cw = (X1 - X0) / N * .56
    def cd(k, v, pid):
        o, hi, lo, c = v
        return (f'<g class="cd" id="{pid}" data-yo="{ys(o):.1f}" data-x="{xs(k):.1f}"><line x1="{xs(k):.1f}" y1="{ys(hi):.1f}" x2="{xs(k):.1f}" y2="{ys(lo):.1f}"/>'
                f'<rect x="{xs(k) - cw / 2:.1f}" y="{ys(max(o, c)):.1f}" width="{cw:.1f}" height="{max(3, ys(min(o, c)) - ys(max(o, c))):.1f}" class="{"up" if c >= o else "dn"}"/></g>')
    XD = X0 + NPRE * (X1 - X0) / N; lin = lambda S: f'M{XD:.1f} {ys(P0):.1f} ' + ' '.join(f'L{xs(NPRE + k):.1f} {ys(v[3]):.1f}' for k, v in enumerate(S))
    VA = (A[-1][3] / P0 - 1) * 100; VB = (B[-1][3] / P0 - 1) * 100; VPRE = (P0 / pre[0][0] - 1) * 100
    a_hi, a_lo = ys(max(x[1] for x in A)) - 26, ys(min(x[2] for x in A)) + 26; p_hi, p_lo = ys(max(x[1] for x in pre[:12])) - 22, ys(min(x[2] for x in pre[:12])) + 22
    g, cA, cB, an = spec['grafico'], spec['cenarioA'], spec['cenarioB'], spec.get('antes', {})
    yB = ys(B[-1][1]) - 26 if VB >= 0 else ys(B[-1][2]) + 44; yA = ys(A[-1][3]) + (52 if VB >= 0 else -30)
    pc = lambda v: f'{v:+.1f}%'.replace('.', loc['dec']).replace('-', '−')
    CHART = f'''<svg id="ch" viewBox="0 0 1080 1920" width="1080" height="1920"><defs><clipPath id="pan"><rect x="{PXL}" y="{PYT + 62}" width="{PXR - PXL}" height="{PYB - PYT - 62 - 76}"/></clipPath></defs>
<rect x="{PXL}" y="{PYT}" width="{PXR - PXL}" height="{PYB - PYT}" rx="2" fill="{PAN}" stroke="{LINE}"/><rect x="{PXL}" y="{PYT}" width="{PXR - PXL}" height="2" fill="{G}"/>
<text x="{PXL + 30}" y="{PYT + 44}" class="ttl">{g['titulo']}</text><text x="{PXR - 30}" y="{PYT + 44}" class="mono" text-anchor="end">{g.get('codigo', '')}</text>
<g clip-path="url(#pan)"><g id="cam"><g class="grid">{''.join(f'<line x1="{PXL - 200}" y1="{ys(PMIN + (PMAX - PMIN) * i / 6):.0f}" x2="{PXR + 200}" y2="{ys(PMIN + (PMAX - PMIN) * i / 6):.0f}"/>' for i in range(-1, 9))}</g>
<rect id="antes" x="{xs(0) - cw:.0f}" y="{p_hi:.0f}" width="{xs(11) - xs(0) + cw * 2:.0f}" height="{p_lo - p_hi:.0f}" fill="{G}" fill-opacity=".07" stroke="{G}" stroke-width="3"/>
<text id="antes-l" x="{xs(0) - cw + 4:.0f}" y="{p_hi - 18:.0f}" class="lbl au">{an.get('rotulo', '')} · {pc(VPRE)}</text>
<rect id="parado" x="{XD + 10:.0f}" y="{a_hi:.0f}" width="{X1 - XD - 4:.0f}" height="{a_lo - a_hi:.0f}" fill="{C}" fill-opacity=".05" stroke="{C}" stroke-width="2" stroke-opacity=".8"/>
<text id="parado-l" x="{X1 + 6:.0f}" y="{a_hi - 16:.0f}" class="lbl" text-anchor="end">{cA.get('rotulo', '')}</text>
<g>{''.join(cd(k, v, f'c{k}') for k, v in enumerate(pre))}</g><g id="candsA">{''.join(cd(NPRE + k, v, f'va{k}') for k, v in enumerate(A))}</g><g id="candsB">{''.join(cd(NPRE + k, v, f'vb{k}') for k, v in enumerate(B))}</g>
<path id="linA" d="{lin(A)}" class="tr" stroke="{C}"/><path id="linB" d="{lin(B)}" class="tr" stroke="{G}"/>
<text id="linA-l" x="{X1 + 6:.0f}" y="{yA:.0f}" class="lbl" text-anchor="end">{cA.get('nome', loc['cen'] + ' 1')} · {pc(VA)}</text><text id="linB-l" x="{X1 + 6:.0f}" y="{yB:.0f}" class="lbl au" text-anchor="end">{cB.get('nome', loc['cen'] + ' 2')} · {pc(VB)}</text>
<line id="dado" x1="{XD:.1f}" y1="{PYT + 62}" x2="{XD:.1f}" y2="{PYB - 76}" stroke="{G}" stroke-width="3" stroke-dasharray="10 9"/>
</g></g>
<text x="{PXL + 30}" y="{PYB - 28}" class="lbl mu">{g.get('contador', '')}</text><text id="var" x="{PXR - 30}" y="{PYB - 24}" class="var" text-anchor="end">—</text></svg>
<div id="chip"><span>{g.get('evento', '')}</span></div>'''
    d = spec['dado']; rot = d.get('rotulos', ['ESPERADO', 'REAL', 'SURPRESA'])
    CARD = f'''<div id="card"><div class="top"><b>{d['nome']}</b><i id="cd-c">{loc['cen']} 1</i></div><div class="cells">{''.join(f'<div class="cell"><span>{rot[i]}</span><strong id="v{i}">—</strong></div>' for i in range(3))}</div></div>'''
    CSS = f"""
:root{{--bg:{K};--ink:{C};--gold:{G};--display:'Inter Tight Variable',sans-serif;--mono:'JetBrains Mono Variable',monospace}}
#ch{{position:absolute;left:0;top:0}} #ch .ttl{{font-family:var(--display);font-weight:600;font-size:30px;fill:{C};letter-spacing:.02em}} #ch .mono{{font-family:var(--mono);font-size:26px;fill:{G}}}
#ch .grid line{{stroke:{LINE};stroke-width:1.5}} #ch .cd line{{stroke:{MUTED};stroke-width:2.5;stroke-linecap:round}} #ch .cd .up{{fill:{G}}} #ch .cd .dn{{fill:{PAN};stroke:{C};stroke-opacity:.7;stroke-width:2}}
#ch .cd.hot line{{stroke:{G}}} #ch .cd.hot rect{{fill:{G};stroke:{G}}}
#ch .lbl{{font-family:var(--mono);font-size:24px;fill:{C};letter-spacing:.08em}} #ch .lbl.au{{fill:{G}}} #ch .lbl.mu{{fill:{MUTED}}} #ch .var{{font-family:var(--mono);font-size:40px;font-weight:700;fill:{C}}}
#ch .tr{{fill:none;stroke-width:6;stroke-linecap:round;stroke-linejoin:round}}
#chip{{position:absolute;left:0;top:{PYT - 22}px;width:1080px;text-align:center}} #chip span{{display:inline-block;background:{G};color:{K};font-family:var(--mono);font-size:23px;font-weight:700;letter-spacing:.06em;padding:9px 18px;margin-left:{2 * XD - 1080:.0f}px}}
#card{{position:absolute;left:60px;top:250px;width:960px;height:254px;box-sizing:border-box;background:{PAN};border:1px solid {LINE};border-top:2px solid {G};border-radius:2px;padding:20px 30px 0}}
#card .top{{display:flex;justify-content:space-between;align-items:center;height:44px}} #card .top b{{font-weight:600;font-size:30px;letter-spacing:.02em;color:{C}}} #card .top i{{font-style:normal;font-family:var(--mono);font-size:24px;letter-spacing:.08em;color:{G};display:inline-block;transform-origin:right center}}
#card .cells{{display:grid;grid-template-columns:1fr 1fr 1.08fr;margin-top:22px}} #card .cell{{padding:10px 0 12px 22px;border-left:1.5px solid {LINE};height:136px;box-sizing:border-box}} #card .cell:first-child{{border-left:0;padding-left:0}}
#card .cell span{{display:block;font-family:var(--mono);font-size:22px;letter-spacing:.1em;color:{MUTED}}}
#card .cell strong{{display:inline-block;margin-top:10px;font-size:68px;font-weight:700;letter-spacing:-.04em;line-height:1;color:{C};white-space:nowrap;transform-origin:left center}} #card .cell strong small{{font-size:32px;font-weight:500;letter-spacing:-.01em;color:{MUTED};margin-left:.18em}}
#card .cell strong.vazio{{color:#4A514C}} #card .cell strong.mu{{color:{MUTED}}} #card .cell strong.dest{{background:{G};color:{K};padding:2px 12px 4px;margin-left:-12px}} #card .cell strong.dest small{{color:{K}}}
#selo{{position:absolute;left:60px;top:176px;width:228px;height:48px;mix-blend-mode:lighten}}
#caps{{position:absolute;left:70px;top:1480px;width:940px;height:160px}}
#caps p{{position:absolute;inset:0;margin:0;display:flex;flex-wrap:wrap;align-content:flex-end;justify-content:center;column-gap:.26em;font-size:64px;font-weight:700;letter-spacing:-.03em;line-height:1.12;text-align:center;color:{C};text-shadow:0 2px 3px rgba(0,0,0,.4),0 6px 26px rgba(0,0,0,.6)}}
#caps .w{{display:inline-block}} #caps .w.au{{color:{G}}}
.ato{{position:absolute;inset:0;background:{K};display:flex;flex-direction:column;justify-content:center;align-items:center;padding:0 60px;text-align:center}}
.ato h1{{margin:0;font-size:132px;font-weight:800;letter-spacing:-.05em;line-height:1.0;color:{C};word-spacing:-.02em}} .ato.fecho h1{{font-size:112px;line-height:1.03}} .ato h1 .w{{display:inline-block}}
.hl{{display:inline-block;background:{G};color:{K};padding:0 .1em;margin:0 .02em;line-height:1.02}}
#black{{position:absolute;inset:0;background:{K}}}
#marca{{position:absolute;left:90px;top:720px;width:900px;height:190px;display:none;mix-blend-mode:lighten}}#marca img{{width:100%;height:100%;display:block}}
#tag{{position:absolute;left:90px;top:950px;width:900px;margin:0;text-align:center;font-size:44px;font-weight:500;letter-spacing:-.02em;line-height:1.2;color:#C5CAC4}}#tag em{{font-style:normal;color:{G}}}
#cta{{position:absolute;left:290px;top:1110px;width:500px;height:88px;border:2px solid {G};border-radius:2px;display:flex;align-items:center;justify-content:center;font-family:var(--mono);font-size:30px;letter-spacing:.14em;color:{G}}}
#aviso{{position:absolute;left:60px;top:1436px;width:960px;margin:0;font-family:var(--mono);font-size:19px;letter-spacing:.04em;color:#6E756F}}
"""
    # legendas: blocos curtos, palavra a palavra; falas de tela cheia não levam legenda
    CAPS = []
    for f, (s, e) in zip(falas, tempos):
        if f.get('acao') in ('ato', 'fecho') or f.get('sem_legenda'): continue
        ws = _palavras(f['texto']); pes = [len(w) + 2 + (3 if re.search(r'[.?,:!]$', w) else 0) + (5 if re.search(r'\d', w) else 0) for w, _ in ws]; ac = 0; tw = []
        for (w, au), p in zip(ws, pes): tw.append((w, au, s + (e - s) * ac / sum(pes))); ac += p
        cur = []
        for w, au, t in tw:
            if cur and not re.match(r'(mil|milhões|bi|pontos|%)', w) and (re.search(r'[.?!,:]$', cur[-1][0]) or len(cur) >= 4 or len(' '.join(x[0] for x in cur)) + len(w) > 22):
                CAPS.append(cur); cur = []
            cur.append((w, au, t))
        CAPS.append(cur)
        prox = min([x[0] for x in tempos if x[0] > s] or [9e3])
        if prox > e + .9: CAPS.append([('', False, e + .7)])
    CAPS = [{'t': round(b[0][2], 3), 'h': ''.join(f'<span class="w{" au" if au else ""}">{w}</span>' for w, au, _ in b) if b[0][0] else None} for b in CAPS]
    xm = (XD + X1) / 2; ymid = (PYT + 62 + PYB - 76) / 2
    FOCOS = dict(all=[(PXL + PXR) / 2, ymid], pre=[xs(7), (p_hi + p_lo) / 2], dado=[XD - 20, ys(P0)], pos=[xm - 20, ys(P0)], alto=[xm - 40, (ys(P0) + ys(B[-1][3])) / 2], dois=[xm - 60, (ys(P0) + ys(B[-1][3])) / 2])
    MOV = sorted([(0, 1.0, 'all'), (T['linha'] - .15, 1.14, 'dado'), (T['esp'] - .9, 1.0, 'all'), (T['parado'] - .1, 1.24, 'pos'), (T['antes'], 1.2, 'pre'), (T['cen2'] - .2, 1.0, 'all'),
                  (T['dispara'] - .3, 1.2, 'alto'), (T['surp'] - .6, 1.0, 'all'), (T['lado'] + .1, 1.16, 'dois')])
    MOV = [m for m in MOV if m[0] < 8e3]; KEYS = [[0, 1.2, 'pre']] + [[MOV[i + 1][0] if i + 1 < len(MOV) else 999, MOV[i][1], MOV[i][2]] for i in range(len(MOV))]
    SOCOS = [[T['linha'], .08], [T['real1'], .05], [T['parado'] + .3, .06], [T['real2'], .1], [T['dispara'], .12], [T['dispara'] + .28, .15], [T['dispara'] + .56, .2]] + [[a['t0'], .12] for a in atos]
    if T['surp'] < 8e3: SOCOS.append([T['surp'], .08])
    marca = json.dumps(['data:image/jpeg;base64,' + base64.b64encode(p.read_bytes()).decode() for p in sorted((KIT / 'marca' / 'escuro').glob('m*.jpg'))])
    val = lambda s_: (lambda p: f'{p[0]}<small>{p[1]}</small>' if len(p) > 1 else p[0])(s_.split(' ', 1))
    DADOS = dict(T=T, TOTAL=TOTAL, CAPS=CAPS, KEYS=KEYS, F=FOCOS, SOCOS=SOCOS, ATOS=atos, VA=VA, VB=VB, NPRE=NPRE, NPOS=NPOS, A=[val(x) for x in d['A']], B=[val(x) for x in d['B']], YB=PYB - 76, YT=PYT + 62,
                 ANTES=bool(an) and T['antes'] < 8e3, CEN=loc['cen'], DEC=loc['dec'], CORES=dict(G=G, C=C, MUTED=MUTED))
    JS = (KIT / 'moldes' / 'cenarios.js').read_text().replace('__DADOS__', json.dumps(DADOS, ensure_ascii=False)).replace('__MARCA__', marca)
    stage = f'''
  <div class="bg-layer" id="bg-base" style="background:{K}"></div>
  <div class="bg-layer" id="bg-glow" style="background:radial-gradient(ellipse at 50% 40%, rgba(194,175,122,.07) 0%, transparent 60%)"></div>
  <div class="bg-layer noise" id="bg-noise"></div>
  {CHART}{CARD}<img id="selo" alt=""><p id="aviso">{spec.get('aviso') or loc['aviso']}</p>
  <div id="caps"><p></p></div>
  {''.join(f'<section class="ato{" fecho" if a["fecho"] else ""}" id="ato{i}" style="opacity:0"><h1>{a["h"]}</h1></section>' for i, a in enumerate(atos))}
  <div id="black" style="opacity:0"></div><div id="marca"><img alt=""></div>
  <p id="tag">{loc['tag']}</p><div id="cta">{spec.get('cta_tela') or loc['cta']}</div>
'''
    base = (KIT / 'motor' / 'base.html').read_text()
    html = base.replace('<title>base</title>', f'<title>Delta X · {spec["id"]}</title>')
    html = re.sub(r'(/\* ╔══ 2\..*?\*/)', lambda m: m.group(1) + CSS + css_idioma(spec.get('idioma', 'pt')), html, count=1, flags=re.S)
    html = re.sub(r'<div id="stage">.*?</div></div>\n<div id="hud">', lambda m: '<div id="stage">' + stage + '</div></div>\n<div id="hud">', html, count=1, flags=re.S)
    html = re.sub(r'/\* ROTEIRO.*?Motion\.mount\(\{[^\n]*\n', lambda m: JS, html, count=1, flags=re.S)
    (Path(pasta) / 'peca.html').write_text(html)
    # eventos de som
    ev = [(0.04, 'snap', .3, 1), (0.10, 'impacto_leve', .38, 1)] + [(k * 1.3 / 30, 'tick', .09, 1 + .01 * k) for k in range(0, 22, 2)]
    ev += [(T['linha'] - .05, 'sweep', .26, 1.1), (T['linha'] + .3, 'ding', .22, 1), (T['esp'], 'pop', .34, 1), (T['real1'], 'pop', .34, 1.1), (T['parado'] + .9, 'snap', .26, .95), (T['cen2'], 'whoosh', .34, 1), (T['esp2'], 'pop', .3, 1), (T['real2'], 'impacto', .5, 1), (T['real2'] + .45, 'ding', .3, 1.2)]
    ev += [(T['parado'] + k * 4 / 30, 'tick', .1, .9) for k in range(0, 12, 2)] + [(T['dispara'] + i * .28 - .02, 'impacto_leve' if i < 2 else 'impacto', .42 + .1 * i, 1 + .08 * i) for i in range(3)] + [(T['dispara'] + 1.0 + k * 4 / 30, 'tick', .14, 1.2 + .03 * k) for k in range(9)]
    if T['antes'] < 8e3: ev += [(T['antes'] + .5, 'snap', .3, .95)]
    if T['surp'] < 8e3: ev += [(T['surp'], 'impacto_leve', .42, 1), (T['surp'] + .4, 'ding', .3, 1.3)]
    if T['lado'] < 8e3: ev += [(T['lado'] + .2, 'sweep', .26, .9), (T['lado'] + .5, 'sweep', .3, 1.15)]
    for a in atos: ev += [(a['t0'] - .2, 'whoosh', .4, .95), (a['t0'] + .02, 'impacto', .46, 1)]
    ev += [(c_['t'] - .06, 'tick', .08, .8) for c_ in CAPS if c_['h'] and all(abs(c_['t'] - t) > .22 for t, n, *_ in ev if n != 'tick')]
    pausas = [(a['t0'], a['t1']) for a in atos if not a['fecho']]
    return dict(total=TOTAL, t_marca=T['cta'], eventos=ev, secoes=dict(batida=T['esp'] - 1.0, cheio=T['dispara'], pausas=pausas, fecho=T['fecho'], fim=T['cta']), T=T)
