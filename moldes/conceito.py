#!/usr/bin/env python3
"""MOLDE M3 · CONCEITO EM SÉRIE (padrão escuro Delta X) — "Mercado pelos fundamentos, parte N".
Um conceito por vídeo: título → definição → exemplo com números → regra de bolso → limites → fecho → assinatura.
Cada fala pode trocar o bloco visual da tela: titulo, curva, barras, numero, regra, passos ou tela (frase em tela cheia).
montar(spec, tempos, pasta) grava peca.html e devolve dict(total, t_marca, eventos, secoes, t_capa)."""
import json, re, base64
from pathlib import Path
KIT = Path(__file__).resolve().parent.parent
from idiomas import L as LOC, css as css_idioma
DEC = ','
G, C, K, MUTED, LINE, PAN = '#C2AF7A', '#FCFCF1', '#090B0C', '#ABB2AB', '#303632', '#0F1214'
COR = {'ouro': G, 'creme': C, 'cinza': MUTED}
TEMAS = {                                                          # paletas (DIRETRIZES §2): G, C, K, MUTED, LINE, PAN
    'escuro': ('#C2AF7A', '#FCFCF1', '#090B0C', '#ABB2AB', '#303632', '#0F1214'),
    'claro':  ('#8C7642', '#0A0B0C', '#FFFFFF', '#6B7177', '#E2E0DA', '#FAFAF7'),
    'cinza':  ('#8C7642', '#0A0B0C', '#ECECE8', '#6B7177', '#D6D4CC', '#F5F4F0'),
}
def _tema(v):
    global G, C, K, MUTED, LINE, PAN, COR
    G, C, K, MUTED, LINE, PAN = TEMAS.get(v, TEMAS['escuro'])
    COR = {'ouro': G, 'creme': C, 'cinza': MUTED}
hl = lambda t: re.sub(r'\*(.+?)\*', r'<span class="hl">\1</span>', t).replace('|', '<br>')
au = lambda t: re.sub(r'\*(.+?)\*', r'<em>\1</em>', t).replace('|', '<br>')
def _palavras(txt):
    out = []; ouro = False
    for w in txt.split():
        if w.startswith('*'): ouro = True
        out.append((w.replace('*', ''), ouro))
        if w.rstrip('.,?!:;؟،؛').endswith('*'): ouro = False
    return out

def _curva(b):
    W, H, L, R, T_, Bm = 960, 760, 96, 40, 96, 96; ss = b['series']; xs_ = b.get('x') or [str(i + 1) for i in range(len(ss[0]['y']))]; n = len(xs_)
    ys = [v for s in ss for v in s['y']]; lo, hi = min(ys), max(ys); pad = (hi - lo) * .18 or 1; lo -= pad; hi += pad
    X = lambda i: L + (W - L - R) * i / max(1, n - 1); Y = lambda v: H - Bm - (v - lo) / (hi - lo) * (H - T_ - Bm); un = b.get('unidade', '')
    fmt = lambda v: (f'{v:.1f}'.replace('.', DEC) if abs(v) < 100 else f'{v:.0f}') + un
    g = ''.join(f'<line x1="{L}" y1="{Y(lo + (hi - lo) * i / 4):.0f}" x2="{W - R}" y2="{Y(lo + (hi - lo) * i / 4):.0f}" class="gr"/><text x="{L - 14}" y="{Y(lo + (hi - lo) * i / 4) + 7:.0f}" class="ax" text-anchor="end">{fmt(lo + (hi - lo) * i / 4)}</text>' for i in range(5))
    g += ''.join(f'<text x="{X(i):.0f}" y="{H - Bm + 44}" class="ax" text-anchor="middle">{x}</text>' for i, x in enumerate(xs_))
    for k, s in enumerate(ss):
        c = COR.get(s.get('cor', 'ouro' if k == len(ss) - 1 else 'creme'), G); d = 'M' + ' L'.join(f'{X(i):.1f} {Y(v):.1f}' for i, v in enumerate(s['y']))
        g += f'<path d="{d}" class="dr" data-k="{k}" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
        g += ''.join(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="8" fill="{c}" class="ap" data-k="{k * 3 + i * .6:.1f}"/>' for i, v in enumerate(s['y']))
        acima = s.get('rotulo_acima', k == len(ss) - 1 or s['y'][-1] >= max(x['y'][-1] for x in ss)); 
        g += f'<text x="{W - R}" y="{Y(s["y"][-1]) + (-24 if acima else 46):.0f}" class="lb ap" data-k="{k * 3 + 4}" text-anchor="end" fill="{c}">{s.get("nome", "")}</text>'
    if b.get('eixo_x'): g += f'<text x="{(L + W - R) / 2:.0f}" y="{H - 12}" class="ax" text-anchor="middle">{b["eixo_x"]}</text>'
    return f'<div class="painel"><div class="pt">{b.get("titulo", "")}</div><svg viewBox="0 0 {W} {H}" width="{W}" height="{H}">{g}</svg></div>'
def _barras(b):
    it = b['itens']; mx = max(abs(x['valor']) for x in it) or 1; neg = any(x['valor'] < 0 for x in it); alt = 270 if neg else 520
    def col(i, x):
        h = max(6, alt * abs(x['valor']) / mx); d = ' dest' if x.get('destaque') else ''; v = f'<div class="bv ap" data-k="{i * 2 + 3}">{x.get("texto", x["valor"])}</div>'
        if not neg: return f'<div class="col">{v}<div class="bar gw{d}" data-k="{i}" style="height:{h:.0f}px"></div><div class="bl">{x["rotulo"]}</div></div>'
        cima = f'{v}<div class="bar gw{d}" data-k="{i}" style="height:{h:.0f}px"></div>' if x['valor'] >= 0 else ''
        baixo = f'<div class="bar gw{d} neg" data-k="{i}" style="height:{h:.0f}px"></div>{v.replace("bv ap", "bv bvn ap")}' if x['valor'] < 0 else ''
        return f'<div class="col2"><div class="bl">{x["rotulo"]}</div><div class="cima">{cima}</div><div class="zero"></div><div class="baixo">{baixo}</div></div>'
    return f'<div class="painel"><div class="pt">{b.get("titulo", "")}</div><div class="barras{" comneg" if neg else ""}">{"".join(col(i, x) for i, x in enumerate(it))}</div></div>'

PY_KW = r'\b(import|from|as|for|in|def|return|print|if|else|range|lambda)\b'
def _cor_py(l):
    import html as H
    cod, sep, com = l.partition('#'); cod = H.escape(cod)
    cod = re.sub(r'(?<![\w.])(\d+(?:\.\d+)?)', r'<u>\1</u>', cod); cod = re.sub(PY_KW, r'<b>\1</b>', cod)
    return cod + (f'<s>#{H.escape(com)}</s>' if sep else '')
def _codigo(b):
    dest = set(b.get('destaque', [])); ls = ''.join(f'<span class="ln{" d" if k + 1 in dest else ""}"><i>{k + 1}</i>{_cor_py(l)}</span>' for k, l in enumerate(b['linhas']))
    out = ''.join(f'<span class="ol">{x}</span>' for x in b.get('saida', []))
    return f'<div class="code"><div class="cbar"><em></em><em></em><em></em>{b.get("arquivo", "simula.py")}</div><pre>{ls}</pre>' + (f'<div class="out"><b>{b.get("rotulo_saida", "saída")}</b>{out}</div>' if out else '') + '</div>'
def _dispersao(b):
    """Nuvem de pontos (x, y em unidades livres) com reta opcional. series: [{nome, pts:[[x,y],...], cor, rotulo_dx?, rotulo_dy?}]; reta: {x1,y1,x2,y2} em dados."""
    W, H, L, R, T_, Bm = 960, 760, 96, 40, 96, 96; ss = b['series']; rt = b.get('reta')
    xs = [p[0] for s in ss for p in s['pts']] + ([rt['x1'], rt['x2']] if rt else [])
    ys = [p[1] for s in ss for p in s['pts']] + ([rt['y1'], rt['y2']] if rt else [])
    lx, hx = min(xs), max(xs); ly, hy = min(ys), max(ys)
    px = (hx - lx) * .12 or 1; py = (hy - ly) * .14 or 1; lx -= px; hx += px; ly -= py; hy += py
    X = lambda v: L + (W - L - R) * (v - lx) / (hx - lx); Y = lambda v: H - Bm - (v - ly) / (hy - ly) * (H - T_ - Bm)
    g = ''.join(f'<line x1="{L}" y1="{Y(ly + (hy - ly) * i / 4):.0f}" x2="{W - R}" y2="{Y(ly + (hy - ly) * i / 4):.0f}" class="gr"/>' for i in range(5))
    k = 0
    for s in ss:
        c = COR.get(s.get('cor', 'ouro'), G)
        for p in s['pts']:
            g += f'<circle cx="{X(p[0]):.1f}" cy="{Y(p[1]):.1f}" r="{s.get("raio", 10)}" fill="{c}" fill-opacity="{s.get("alfa", .95)}" class="ap" data-k="{k * .5:.1f}"/>'; k += 1
        if s.get('nome'):
            ux, uy = s['pts'][-1]; dir_ = X(ux) > (L + W - R) / 2
            dx = s.get('rotulo_dx', -18 if dir_ else 18); anc = ' text-anchor="end"' if (dir_ if 'rotulo_dx' not in s else dx < 0) else ''
            g += f'<text x="{X(ux) + dx:.0f}" y="{Y(uy) + s.get("rotulo_dy", -18):.0f}"{anc} class="lb ap" data-k="{k * .5 + 2:.1f}" fill="{c}">{s["nome"]}</text>'
    if rt:
        g += f'<path d="M{X(rt["x1"]):.1f} {Y(rt["y1"]):.1f} L{X(rt["x2"]):.1f} {Y(rt["y2"]):.1f}" class="dr" data-k="1" fill="none" stroke="{G}" stroke-width="7" stroke-linecap="round"/>'
        if rt.get('nome'): g += f'<text x="{X(rt["x2"]) - 8:.0f}" y="{Y(rt["y2"]) - 22:.0f}" class="lb ap" data-k="6" text-anchor="end" fill="{G}">{rt["nome"]}</text>'
    if b.get('eixo_y'): g += f'<text x="{L}" y="{T_ - 34}" class="ax">{b["eixo_y"]}</text>'
    if b.get('eixo_x'): g += f'<text x="{(L + W - R) / 2:.0f}" y="{H - 12}" class="ax" text-anchor="middle">{b["eixo_x"]}</text>'
    return f'<div class="painel"><div class="pt">{b.get("titulo", "")}</div><svg viewBox="0 0 {W} {H}" width="{W}" height="{H}">{g}</svg></div>'
def _canvas(b):
    P = {k: v for k, v in b.items() if k not in ('titulo',)}; P['dec'] = DEC
    return f'<div class="painel"><div class="pt">{b.get("titulo", "")}</div><canvas class="cv" width="960" height="760" data-p="{json.dumps(P, ensure_ascii=False).replace(chr(34), "&quot;")}"></canvas></div>'
def _bloco(b, i):
    t = b['tipo']
    if t == 'titulo': h = f'<div class="b-titulo"><h1 class="ap" data-k="1">{hl(b["texto"])}</h1><p class="ap" data-k="3">{b.get("sub", "")}</p></div>'
    elif t == 'curva': h = _curva(b)
    elif t == 'barras': h = _barras(b)
    elif t == 'numero': h = f'<div class="b-num"><strong class="ap" data-k="1">{b["valor"]}</strong><p class="ap" data-k="3">{au(b.get("sub", ""))}</p></div>'
    elif t == 'regra': h = f'<div class="b-regra"><div class="rg ap" data-k="1">{au(b["texto"])}</div><p class="ap" data-k="4">{au(b.get("sub", ""))}</p></div>'
    elif t == 'passos': h = '<div class="b-passos">' + ''.join(f'<div class="ps ap" data-k="{1 + k * 3}"><i>{k + 1}</i><span>{au(x)}</span></div>' for k, x in enumerate(b['itens'])) + '</div>'
    elif t == 'dispersao': h = _dispersao(b)
    elif t in ('caminhos', 'dist'): h = _canvas(b)
    elif t == 'codigo': h = _codigo(b)
    elif t == 'tabela': h = '<div class="tb">' + ''.join(f'<div class="tr" data-q="{r.get("quando", "")}"><span class="c1">{r["a"]}</span><span class="c2">{r["b"]}</span><span class="c3">{r["c"]}</span></div>' for r in b['linhas']) + '</div>'
    elif t == 'tela': h = f'<div class="b-tela{" fecho" if b.get("fecho") else ""}"><h1>{hl(b["texto"])}</h1></div>'
    else: raise ValueError(t)
    return f'<section class="bloco t-{t}" id="b{i}">{h}</section>'

def montar(spec, tempos, pasta):
    global DEC; loc = LOC[spec.get('idioma', 'pt')]; DEC = loc['dec']
    _tema(spec.get('visual', 'escuro')); claro = spec.get('visual', 'escuro') != 'escuro'
    falas = spec['falas']; fim = tempos[-1][1]; cta = round(fim + .6, 2); TOTAL = round(cta + 8.2, 2)
    blocos = []                                                   # cada fala com "bloco" troca a tela; dura até a próxima troca
    for f, (s, e) in zip(falas, tempos):
        if f.get('bloco'): blocos.append(dict(b=f['bloco'], t0=round(max(0, s - .12), 2), S={}))
        if f.get('sinal') and blocos: blocos[-1]['S'][f['sinal']] = round(s, 2)
    for i, b in enumerate(blocos): b['t1'] = blocos[i + 1]['t0'] if i + 1 < len(blocos) else cta
    CAPS = []
    for f, (s, e) in zip(falas, tempos):
        if f.get('sem_legenda') or (f.get('bloco') or {}).get('tipo') == 'tela':
            CAPS.append([('', False, s - .1)]); continue
        ws = _palavras(f['texto']); pes = [len(w) + 2 + (3 if re.search(r'[.?,:!]$', w) else 0) + (5 if re.search(r'\d', w) else 0) for w, _ in ws]; ac = 0; tw = []
        for (w, o), p in zip(ws, pes): tw.append((w, o, s + (e - s) * ac / sum(pes))); ac += p
        cur = []
        for w, o, t in tw:
            if cur and not re.match(r'(mil|milhões|bi|pontos|%|anos?|meses)', w) and (re.search(r'[.?!,:]$', cur[-1][0]) or len(cur) >= 4 or len(' '.join(x[0] for x in cur)) + len(w) > 22): CAPS.append(cur); cur = []
            cur.append((w, o, t))
        CAPS.append(cur); prox = min([x[0] for x in tempos if x[0] > s] or [9e3])
        if prox > e + .9: CAPS.append([('', False, e + .7)])
    CAPS = [{'t': round(b[0][2], 3), 'h': ''.join(f'<span class="w{" au" if o else ""}">{w}</span>' for w, o, _ in b) if b[0][0] else None} for b in CAPS]
    marca = json.dumps(['data:image/jpeg;base64,' + base64.b64encode(p.read_bytes()).decode() for p in sorted((KIT / 'marca' / 'escuro').glob('m*.jpg'))])
    telas = [i for i, b in enumerate(blocos) if b['b']['tipo'] in ('tela', 'titulo')]
    graf = [i for i, b in enumerate(blocos) if b['b']['tipo'] in ('curva', 'barras', 'numero', 'dispersao', 'tabela', 'caminhos', 'dist')]; icapa = spec.get('capa_bloco', graf[-1] if graf else 0)
    DADOS = dict(TOTAL=TOTAL, CTA=cta, CAPS=CAPS, BL=[dict(t0=b['t0'], t1=b['t1'], tipo=b['b']['tipo'], S=b['S']) for b in blocos], CAPA=icapa, LIGHT=claro)
    SOMBRA = '' if claro else ';text-shadow:0 2px 3px rgba(0,0,0,.4),0 6px 26px rgba(0,0,0,.6)'
    CSS = f"""
:root{{--bg:{K};--ink:{C};--gold:{G};--display:'Inter Tight Variable',sans-serif;--mono:'JetBrains Mono Variable',monospace}}
#selo{{position:absolute;left:60px;top:176px;width:228px;height:48px;mix-blend-mode:lighten}}
#serie{{position:absolute;right:60px;top:190px;font-family:var(--mono);font-size:21px;font-weight:600;letter-spacing:.1em;color:{G}}}
#tema{{position:absolute;left:60px;top:262px;width:960px;font-size:46px;font-weight:650;letter-spacing:-.02em;color:{C}}}
.bloco{{position:absolute;left:108px;top:380px;width:864px;height:980px;display:flex;flex-direction:column;justify-content:center}}
.kick{{font-family:var(--mono);font-size:26px;font-weight:600;letter-spacing:.12em;color:{G}}}
.b-titulo h1{{margin:0;font-size:138px;font-weight:800;letter-spacing:-.05em;line-height:.98;color:{C}}} .b-titulo p{{margin:34px 0 0;font-size:44px;line-height:1.2;color:{MUTED}}}
.painel{{background:{PAN};border:1px solid {LINE};border-top:2px solid {G};border-radius:2px;padding:26px 0 10px}} .pt{{padding:0 30px 6px;font-weight:600;font-size:32px;letter-spacing:.02em;color:{C}}}
.painel svg{{display:block;width:100%;height:auto}} .painel .gr{{stroke:{LINE};stroke-width:1.5}} .painel .ax{{font-family:var(--mono);font-size:24px;fill:{MUTED}}} .painel .lb{{font-family:var(--mono);font-size:27px;font-weight:700;letter-spacing:.06em;paint-order:stroke;stroke:{PAN};stroke-width:9px;stroke-linejoin:round}}
.barras{{display:flex;justify-content:space-around;align-items:flex-end;height:720px;padding:20px 40px 26px}} .col{{display:flex;flex-direction:column;align-items:center;justify-content:flex-end;flex:1}}
.bar{{width:150px;background:{C};transform-origin:bottom}} .bar.neg{{transform-origin:top}} .barras.comneg{{align-items:stretch}} .col2{{flex:1;display:flex;flex-direction:column;align-items:center}} .col2 .bl{{margin:0 0 10px}} .cima{{height:330px;flex:none;display:flex;flex-direction:column;justify-content:flex-end;align-items:center}} .baixo{{height:330px;flex:none;display:flex;flex-direction:column;align-items:center}} .zero{{width:86%;height:2px;background:{MUTED}}} .bvn{{margin:16px 0 0!important}} .bar.dest{{background:{G}}} .bv{{font-size:60px;font-weight:750;letter-spacing:-.04em;color:{C};margin-bottom:16px;white-space:nowrap}} .bl{{margin-top:18px;font-family:var(--mono);font-size:24px;font-weight:600;letter-spacing:.08em;color:{MUTED};text-align:center;white-space:nowrap}}
.b-num strong{{display:block;margin-top:0;font-size:250px;font-weight:800;letter-spacing:-.06em;line-height:.95;color:{G}}} .b-num p,.b-regra p{{margin:30px 0 0;font-size:46px;line-height:1.2;color:{C}}} .b-num em,.b-regra p em,.ps em{{font-style:normal;color:{G}}}
.rg{{margin-top:0;background:{PAN};border:1px solid {LINE};border-left:6px solid {G};padding:44px 40px;font-size:74px;font-weight:750;letter-spacing:-.035em;line-height:1.08;color:{C}}} .rg em{{font-style:normal;color:{G}}}
.ps{{display:flex;gap:28px;align-items:flex-start;margin-top:40px;font-size:54px;font-weight:600;letter-spacing:-.025em;line-height:1.14;color:{C}}} .ps i{{font-style:normal;flex:none;width:76px;height:76px;border:2px solid {G};color:{G};font-family:var(--mono);font-size:34px;display:flex;align-items:center;justify-content:center}}
.t-tela{{left:0;top:0;width:1080px;height:1920px;background:{K};align-items:center;text-align:center;padding:0 108px;box-sizing:border-box}} .b-tela h1{{margin:0;font-size:128px;font-weight:800;letter-spacing:-.05em;line-height:1.0;color:{C}}} .b-tela.fecho h1{{font-size:110px;line-height:1.03}} .b-tela h1 .w{{display:inline-block}}
.hl{{display:inline;color:{G}}}
.cv{{display:block;width:100%;height:auto}}
.b-num strong,.bv,.c2,.c3{{direction:ltr;unicode-bidi:isolate}} .c1{{unicode-bidi:plaintext}}
.tb{{display:flex;flex-direction:column;gap:24px;direction:ltr}} .tr{{display:grid;grid-template-columns:1.05fr 1fr .9fr;column-gap:26px;align-items:center;background:{PAN};border:1px solid {LINE};border-left:5px solid {G};padding:38px 30px}} .c1{{font-size:50px;font-weight:750;letter-spacing:-.03em;color:{C}}} .c2{{font-family:var(--mono);font-size:38px;font-weight:500;color:{MUTED};text-align:center;white-space:nowrap}} .c3{{font-size:70px;font-weight:800;letter-spacing:-.04em;color:{G};text-align:right;white-space:nowrap}}
.code{{background:#0B0E0F;border:1px solid #303632;border-top:2px solid #C2AF7A;direction:ltr;text-align:left;font-family:'JetBrains Mono Variable',monospace}}
.cbar{{display:flex;align-items:center;gap:10px;padding:18px 26px;font-size:22px;letter-spacing:.08em;color:#ABB2AB;border-bottom:1px solid #303632}} .cbar em{{width:12px;height:12px;border-radius:50%;background:#303632}} .cbar em:nth-child(3){{margin-right:14px;background:#C2AF7A}}
.code pre{{margin:0;padding:20px 0;font-family:inherit}} .ln{{display:block;padding:9px 20px 9px 18px;font-size:30px;line-height:1.4;color:#FCFCF1;white-space:pre;border-left:6px solid transparent;letter-spacing:0}}
.ln i{{font-style:normal;color:#5E655F;display:inline-block;width:42px}} .ln b{{font-weight:600;color:#C2AF7A}} .ln u{{text-decoration:none;color:#E9D9A6}} .ln s{{text-decoration:none;color:#6E756F}}
.ln.d.on{{background:rgba(194,175,122,.14);border-left-color:#C2AF7A}}
.out{{border-top:1px solid #303632;padding:20px 26px 24px;font-size:30px;line-height:1.4;color:#C2AF7A;white-space:pre}} .out b{{display:block;font-weight:500;font-size:20px;letter-spacing:.12em;color:#ABB2AB;margin-bottom:8px;text-transform:uppercase}} .ol{{display:block}}
#aviso{{position:absolute;left:60px;top:1420px;width:960px;margin:0;font-family:var(--mono);font-size:19px;letter-spacing:.04em;color:#6E756F}}
#caps{{position:absolute;left:70px;top:1480px;width:940px;height:160px}}
#caps p{{position:absolute;inset:0;margin:0;display:flex;flex-wrap:wrap;align-content:flex-end;justify-content:center;column-gap:.26em;font-size:64px;font-weight:700;letter-spacing:-.03em;line-height:1.12;text-align:center;color:{C}{SOMBRA}}}
#caps .w{{display:inline-block}} #caps .w.au{{color:{G}}}
#black{{position:absolute;inset:0;background:#090B0C}}
#marca{{position:absolute;left:90px;top:720px;width:900px;height:190px;display:none;mix-blend-mode:lighten}}#marca img{{width:100%;height:100%;display:block}}
#tag{{position:absolute;left:90px;top:950px;width:900px;margin:0;text-align:center;font-size:44px;font-weight:500;letter-spacing:-.02em;line-height:1.2;color:#C5CAC4}}#tag em{{font-style:normal;color:#C2AF7A}}
#cta{{position:absolute;left:290px;top:1110px;width:500px;height:88px;border:2px solid #C2AF7A;border-radius:2px;display:flex;align-items:center;justify-content:center;font-family:var(--mono);font-size:30px;letter-spacing:.14em;color:#C2AF7A}}
"""
    if claro: CSS += "\n#selo{mix-blend-mode:multiply;filter:invert(1) grayscale(1);opacity:.85}\n#bg-glow{opacity:.5}\n"
    JS = (KIT / 'moldes' / 'conceito.js').read_text().replace('__DADOS__', json.dumps(DADOS, ensure_ascii=False)).replace('__MARCA__', marca)
    stage = f'''
  <div class="bg-layer" id="bg-base" style="background:{K}"></div>
  <div class="bg-layer" id="bg-glow" style="background:radial-gradient(ellipse at 50% 40%, rgba(194,175,122,.07) 0%, transparent 60%)"></div>
  <div class="bg-layer noise" id="bg-noise"></div>
  <img id="selo" alt=""><div id="serie"></div><div id="tema">{spec.get('tema', '')}</div>
  <div id="blocos">{''.join(_bloco(b['b'], i) for i, b in enumerate(blocos))}</div>
  <p id="aviso">{spec.get('aviso') or loc['aviso']}</p><div id="caps"><p></p></div>
  <div id="black" style="opacity:0"></div><div id="marca"><img alt=""></div>
  <p id="tag">{loc['tag']}</p><div id="cta">{spec.get('cta_tela') or loc['cta']}</div>
'''
    base = (KIT / 'motor' / 'base.html').read_text(); html = base.replace('<title>base</title>', f'<title>Delta X · {spec["id"]}</title>')
    html = re.sub(r'(/\* ╔══ 2\..*?\*/)', lambda m: m.group(1) + CSS + css_idioma(spec.get('idioma', 'pt')), html, count=1, flags=re.S)
    html = re.sub(r'<div id="stage">.*?</div></div>\n<div id="hud">', lambda m: '<div id="stage">' + stage + '</div></div>\n<div id="hud">', html, count=1, flags=re.S)
    html = re.sub(r'/\* ROTEIRO.*?Motion\.mount\(\{[^\n]*\n', lambda m: JS, html, count=1, flags=re.S)
    (Path(pasta) / 'peca.html').write_text(html)
    ev = [(0.04, 'snap', .3, 1), (0.10, 'impacto_leve', .38, 1)]
    for i, b in enumerate(blocos):
        t0, tp = b['t0'], b['b']['tipo']
        if i: ev.append((t0 - .15, 'whoosh' if tp == 'tela' else 'whoosh_curto', .36 if tp == 'tela' else .28, 1))
        if tp == 'tela': ev.append((t0 + .05, 'impacto', .46, 1))
        elif tp == 'curva': ev += [(t0 + .4 + k * .5, 'sweep', .26, 1 + .12 * k) for k in range(len(b['b']['series']))]
        elif tp == 'barras': ev += [(t0 + .35 + k * .13, 'pop', .28, .9 + .08 * k) for k in range(len(b['b']['itens']))]
        elif tp == 'passos': ev += [(t0 + .3 + k * .4, 'pop', .26, 1 + .06 * k) for k in range(len(b['b']['itens']))]
        elif tp == 'caminhos': ev += [(t0 + .3, 'sweep', .3, .8)] + [(t, 'ding', .22, 1 + .1 * k) for k, t in enumerate(sorted(b['S'].values()))]
        elif tp == 'tabela': ev += [(t, 'ding', .24, 1 + .08 * k) for k, t in enumerate(sorted(b['S'].values()))]
        elif tp == 'dist': ev += [(t0 + .3 + k * .12, 'pop', .2, .8 + .05 * k) for k in range(8)]
        elif tp == 'codigo': ev += [(t0 + .25 + k * .22, 'tick', .14, 1) for k in range(len(b['b']['linhas']))] + [(t, 'ding', .24, 1.1) for t in b['S'].values()]
        elif tp in ('numero', 'regra'): ev += [(t0 + .3, 'impacto_leve', .4, 1), (t0 + .5, 'ding', .24, 1.1)]
    ev += [(c_['t'] - .06, 'tick', .08, .8) for c_ in CAPS if c_['h'] and all(abs(c_['t'] - t) > .22 for t, n, *_ in ev)]
    fecho = next((b['t0'] for b in blocos if b['b'].get('fecho')), blocos[-1]['t0'])
    pausas = [(b['t0'], b['t1']) for b in blocos[1:] if b['b']['tipo'] == 'tela' and not b['b'].get('fecho')]
    return dict(total=TOTAL, t_marca=cta, eventos=ev, secoes=dict(batida=blocos[1]['t0'] if len(blocos) > 1 else 1, cheio=blocos[len(blocos) // 2]['t0'], pausas=pausas, fecho=fecho, fim=cta),
                t_capa=(blocos[icapa]['t1'] - .4 if blocos[icapa]['b']['tipo'] in ('caminhos', 'dist') else min(blocos[icapa]['t0'] + 3.2, blocos[icapa]['t1'] - .5)))
