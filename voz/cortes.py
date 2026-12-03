#!/usr/bin/env python3
"""Tempos de cada fala SEM transcrição: acha as pausas do áudio e escolhe, por programação dinâmica, as que melhor dividem a narração
na proporção do tamanho de cada fala. Uso: python3 voz/cortes.py <spec.json> <idioma> <audio.mp3> [--gravar]
Funciona quando o roteiro foi gerado com uma fala por parágrafo. Confira o resultado (a duração de cada fala é impressa)."""
import sys, json, re, subprocess, unicodedata
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from narracao import falas_texto
def silencios(arq, db=-34, d=.09):
    o = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(arq), '-af', f'silencedetect=noise={db}dB:d={d}', '-f', 'null', '-'], capture_output=True, text=True).stderr
    ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', o)]; fim = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', o)]
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(arq)], capture_output=True, text=True).stdout)
    return [(a, b) for a, b in zip(ini, fim)], dur
def peso(t):                                   # tempo de fala esperado: letras + pausas da pontuação
    s = unicodedata.normalize('NFKD', t); return sum(c.isalnum() for c in s) + 6 * len(re.findall(r'[.?!:]', t)) + 3 * t.count(',')
def cortar(falas, arq):
    S, dur = silencios(arq); S = [(a, b) for a, b in S if a > .2 and b < dur - .2]; n = len(falas); w = [peso(t) for t in falas]; W = sum(w)
    ini = S[0][1] if S and S[0][0] < .05 else 0.; total = dur - ini; e = [total * x / W for x in w]; M = len(S); INF = 1e18
    # dp[i][j]: melhor custo com a fala i terminando no silêncio j
    dp = [[INF] * M for _ in range(n - 1)]; ant = [[-1] * M for _ in range(n - 1)]
    custo = lambda d, i: (d - e[i]) ** 2 / e[i]
    for j in range(M): dp[0][j] = custo(S[j][0] - ini, 0) - 1.6 * min(.5, S[j][1] - S[j][0])
    for i in range(1, n - 1):
        for j in range(i, M):
            for k in range(i - 1, j):
                if dp[i - 1][k] >= INF: continue
                c = dp[i - 1][k] + custo(S[j][0] - S[k][1], i) - 1.6 * min(.5, S[j][1] - S[j][0])
                if c < dp[i][j]: dp[i][j] = c; ant[i][j] = k
    best = min(range(M), key=lambda j: dp[n - 2][j] + custo(dur - S[j][1], n - 1)); idx = [best]
    for i in range(n - 2, 0, -1): idx.append(ant[i][idx[-1]])
    idx = idx[::-1]; T = []; a = ini
    for j in idx: T.append([round(a, 2), round(S[j][0], 2)]); a = S[j][1]
    T.append([round(a, 2), round(dur, 2)]); return T
if __name__ == '__main__':
    spec_p, idioma, arq = sys.argv[1:4]; spec = json.loads(Path(spec_p).read_text()); falas = falas_texto(spec, idioma); T = cortar(falas, arq)
    for (a, b), t in zip(T, falas): print(f'{a:7.2f} {b:7.2f}  {b - a:5.2f}s  {t[:70]}')
    if '--gravar' in sys.argv:
        kit = Path(__file__).resolve().parent.parent; rel = Path(arq).resolve().relative_to(kit)
        va = spec.get('voz_arquivo'); va = va if isinstance(va, dict) else {}; va[idioma] = str(rel); tp = spec.get('tempos'); tp = tp if isinstance(tp, dict) else {}; tp[idioma] = T
        spec['voz_arquivo'] = va; spec['tempos'] = tp; Path(spec_p).write_text(json.dumps(spec, ensure_ascii=False, indent=1)); print('gravado')
