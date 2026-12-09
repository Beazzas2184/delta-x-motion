# Lote 4 (português primeiro): volatilidade, correlação, fronteira eficiente, beta, CAPM, caudas gordas.
# Novidades do lote: campo "visual" (escuro/cinza/claro) alternando o fundo, bloco "dispersao" e push-in do preset Camera Zoom In no molde.
# Rodar: python3 specs/trilha/_lote4.py
import json, io, contextlib
from pathlib import Path
here = Path(__file__).parent
AV = "valores ilustrativos · conteúdo educativo, não é recomendação"
def F(texto, voz, **k): return dict(texto=texto, voz=voz, **k)
def COD(arquivo, linhas, rotulo, destaque):
    b = io.StringIO()
    with contextlib.redirect_stdout(b): exec('\n'.join(linhas), {})
    return dict(tipo="codigo", arquivo=arquivo, destaque=destaque, rotulo_saida=rotulo, linhas=linhas, saida=b.getvalue().rstrip('\n').split('\n'))
def grava(spec):
    spec.update(molde="conceito", modo="narrado", serie="", respiro=.4, aviso=AV)
    spec['falas'].append(dict(acao="cta", texto=spec.pop('cta'), voz=None))
    spec['falas'][-1]['voz'] = spec['falas'][-1]['texto'][0].upper() + spec['falas'][-1]['texto'][1:]
    here.joinpath(spec['id'] + '.json').write_text(json.dumps(spec, ensure_ascii=False, indent=1)); print(spec['id'], spec['visual'], len(spec['falas']))

# nuvens de pontos (ilustrativas, fixas para reproduzir)
CORR_ALTA = [[-3, -2.6], [-2.4, -2.5], [-1.8, -1.2], [-1.2, -1.5], [-0.6, -0.2], [-0.2, -0.6], [0.3, 0.6], [0.8, 0.4], [1.2, 1.5], [1.7, 1.2], [2.2, 2.4], [2.8, 2.3], [3.2, 3.5]]
CORR_ZERO = [[-3, 0.8], [-2.3, -1.9], [-1.7, 2.2], [-1.1, -0.4], [-0.5, 1.6], [0, -2.4], [0.4, 0.3], [0.9, 2.6], [1.4, -1.2], [1.9, 1.1], [2.4, -2.1], [2.9, 0.5], [3.3, -0.9]]
BETA_PTS = [[-2, -3.4], [-1.6, -2.1], [-1.2, -2.2], [-0.8, -0.9], [-0.4, -0.8], [0, 0.3], [0.3, 0.2], [0.7, 1.3], [1.1, 1.4], [1.5, 2.5], [1.9, 2.6], [2.2, 3.5]]
CART_NUVEM = [[11, 8.6], [12.5, 8.9], [14, 9.1], [15.5, 9.2], [17, 9.5], [13, 9.6], [12, 9.2], [16, 8.6], [18, 9.9], [19, 10.4], [15, 8.4], [17.5, 8.9], [19.5, 9.4], [18.5, 11], [14.5, 8.2]]
CART_FRONT = [[10.2, 9.3], [10.6, 10.1], [11.4, 10.8], [12.6, 11.3], [14.2, 11.7], [16.2, 12], [18.4, 12.2], [20, 12.3]]
SML_PTS = [[0.5, 4.5], [1.0, 7.0], [2.0, 12.0]]

# ── 08 · Volatilidade (escuro) ─────────────────────────────────────────────
grava(dict(id="trilha-08-volatilidade", visual="escuro", tema="Volatilidade", capa="mesma chegada.|viagens *muito* diferentes.", capa_bloco=1,
 cta="salva esse vídeo para olhar o balanço antes do retorno.", falas=[
  F("dois ativos subiram os mesmos *10%* no ano. um te deixou dormir. o outro, não. qual é a diferença?",
    "Dois ativos subiram os mesmos dez por cento no ano. Um te deixou dormir. O outro, não. Qual é a diferença?", pausa=.3,
    bloco=dict(tipo="titulo", texto="volatilidade:|o tamanho|do *balanço*.", sub="mesma média, dois caminhos muito diferentes")),
  F("os dois saíram de 100 e chegaram a 110. mas repare no *caminho* de cada um.",
    "Os dois saíram de cem e chegaram a cento e dez. Mas repare no caminho de cada um.",
    bloco=dict(tipo="curva", titulo="MESMA CHEGADA, DOIS CAMINHOS", x=["jan", "abr", "jul", "out", "dez"], eixo_x="os dois rendem 10% no ano · gráfico ilustrativo", unidade="",
      series=[dict(nome="CALMO", y=[100, 102, 105, 107, 110], cor="creme"), dict(nome="AGITADO", y=[100, 92, 108, 96, 110], cor="ouro", rotulo_acima=True)])),
  F("isso tem nome: *volatilidade* — o tamanho do movimento típico do ativo num período. o calmo anda cerca de *0,5%* por dia. o agitado, *2%*.",
    "Isso tem nome: volatilidade — o tamanho do movimento típico do ativo num período. O calmo anda cerca de meio por cento por dia. O agitado, dois por cento.", sinal="a",
    bloco=dict(tipo="tabela", linhas=[dict(a="calmo", b="movimento típico", c="0,5% /dia", quando="a"), dict(a="agitado", b="movimento típico", c="2% /dia", quando="b")])),
  F("quatro vezes o balanço — para entregar o *mesmo* retorno.", "Quatro vezes o balanço — para entregar o mesmo retorno.", sinal="b", pausa=.5),
  F("e o caminho cobra: no pior momento do ano, o calmo esteve *2%* abaixo de onde começou. o agitado, *8%*.",
    "E o caminho cobra: no pior momento do ano, o calmo esteve dois por cento abaixo de onde começou. O agitado, oito por cento.",
    bloco=dict(tipo="barras", titulo="PIOR MOMENTO DO ANO", itens=[dict(rotulo="CALMO", valor=-2, texto="−2%"), dict(rotulo="AGITADO", valor=-8, texto="−8%", destaque=True)])),
  F("quem precisou sacar no dia errado vendeu *no fundo*. o retorno do ano era igual — o risco do caminho, não.",
    "Quem precisou sacar no dia errado vendeu no fundo. O retorno do ano era igual — o risco do caminho, não.", pausa=.4,
    bloco=dict(tipo="regra", texto="retorno diz onde *chegou*. volatilidade diz como foi a *viagem*", sub="e é na viagem que se desiste")),
  F("o que ela não diz: a volatilidade do passado não garante a do futuro — e balanço para *cima* também conta como volatilidade.",
    "O que ela não diz: a volatilidade do passado não garante a do futuro — e balanço para cima também conta como volatilidade.",
    bloco=dict(tipo="passos", rotulo="O QUE ELA NÃO DIZ", itens=["a do passado não garante a do futuro", "alta e queda contam igual na medida", "o tamanho da posição decide se você aguenta a viagem"])),
  F("mesma chegada, viagens muito diferentes. escolha a viagem que você aguenta.",
    "Mesma chegada, viagens muito diferentes. Escolha a viagem que você aguenta.",
    bloco=dict(tipo="tela", texto="mesma chegada.|viagens *muito*|diferentes.")),
  F("antes de entrar, pergunte: qual é o movimento normal desse ativo — e você aguenta o pior mês dele?",
    "Antes de entrar, pergunte: qual é o movimento normal desse ativo — e você aguenta o pior mês dele?", pausa=1.0,
    bloco=dict(tipo="tela", fecho=True, texto="você aguenta|o *pior mês*|desse ativo?")),
 ], post="Dois ativos subiram os mesmos 10% no ano. Um deixou você dormir. O outro, não.\n\nIsso é volatilidade: o tamanho do movimento típico. O calmo anda ~0,5% por dia; o agitado, ~2% — quatro vezes o balanço para o mesmo retorno. E o caminho cobra: no pior momento, o calmo esteve −2%; o agitado, −8%. Quem precisou sacar no dia errado vendeu no fundo.\n\nRetorno diz onde chegou. Volatilidade diz como foi a viagem — e é na viagem que se desiste.\n\nO que ela não diz: a do passado não garante a do futuro, e balanço para cima também conta.\n\nAntes de entrar, pergunte: qual é o movimento normal desse ativo — e você aguenta o pior mês dele?\n\nNotas: valores ilustrativos. Conteúdo educativo, não é recomendação.\n\n#volatilidade #gestaoderisco #trader #mercadofinanceiro #deltax"))

# ── 10 · Correlação (cinza) ────────────────────────────────────────────────
grava(dict(id="trilha-10-correlacao", visual="cinza", tema="Correlação", capa="andam *juntos*?|existe um número.", capa_bloco=1,
 cta="salva esse vídeo para o próximo ativo que você for somar à carteira.", falas=[
  F("os seus dois ativos caíram *juntos* ontem. coincidência — ou costume? existe um número para isso.",
    "Os seus dois ativos caíram juntos ontem. Coincidência — ou costume? Existe um número para isso.", pausa=.3,
    bloco=dict(tipo="titulo", texto="correlação:|um número para|*andam juntos*.", sub="de −1 a +1")),
  F("cada ponto é um dia: na horizontal, o ativo A; na vertical, o B. quando a nuvem vira uma *subida*, eles andam juntos — correlação perto de *+1*.",
    "Cada ponto é um dia: na horizontal, o ativo A; na vertical, o B. Quando a nuvem vira uma subida, eles andam juntos — correlação perto de mais um.",
    bloco=dict(tipo="dispersao", titulo="UM PONTO POR DIA · A × B", eixo_x="dia a dia dos dois ativos · valores ilustrativos",
      series=[dict(nome="CORRELAÇÃO +0,9", pts=CORR_ALTA, cor="ouro")])),
  F("quando a nuvem é *redonda*, um não diz nada sobre o outro: correlação perto de *zero*.",
    "Quando a nuvem é redonda, um não diz nada sobre o outro: correlação perto de zero.",
    bloco=dict(tipo="dispersao", titulo="UM PONTO POR DIA · A × C", eixo_x="sem padrão entre os dois · valores ilustrativos",
      series=[dict(nome="CORRELAÇÃO 0", pts=CORR_ZERO, cor="creme", rotulo_dy=-26)])),
  F("a conta cabe em *três linhas* — alguns dias da nuvem bastam para o número aparecer.",
    "A conta cabe em três linhas — alguns dias da nuvem bastam para o número aparecer.",
    bloco=COD("correlacao.py", ["import numpy as np", "a = [-3, -1.8, -.6, .3, 1.2, 2.2, 3.2]", "b = [-2.6, -1.2, -.2, .6, 1.5, 2.4, 3.5]", "print(round(float(np.corrcoef(a, b)[0, 1]), 2))"], "saída · correlação entre A e B", [4])),
  F("por que isso importa? porque correlação *+0,9* significa que, no dia em que um cair *4%*, o outro tende a cair junto. a dupla não te protege de nada.",
    "Por que isso importa? Porque correlação mais zero vírgula nove significa que, no dia em que um cair quatro por cento, o outro tende a cair junto. A dupla não te protege de nada.", sinal="a",
    bloco=dict(tipo="tabela", linhas=[dict(a="correlação +0,9", b="A cai 4%", c="B cai ~3,6%", quando="a"), dict(a="correlação 0", b="A cai 4%", c="B tanto faz", quando="b")])),
  F("com correlação *zero*, a queda de um não arrasta o outro — e a carteira balança *menos* que cada ativo sozinho.",
    "Com correlação zero, a queda de um não arrasta o outro — e a carteira balança menos que cada ativo sozinho.", sinal="b", pausa=.5),
  F("guarda essa regra: diversificar não é ter *muitos* ativos. é somar o que *não anda junto*.",
    "Guarda essa regra: diversificar não é ter muitos ativos. É somar o que não anda junto.", pausa=.4,
    bloco=dict(tipo="regra", texto="diversificar é somar o que *não anda junto*", sub="dez ativos de correlação +0,9 são quase um ativo só")),
  F("o que ela não diz: correlação *muda* — e na crise ela costuma subir. o abrigo que você montou pode sumir bem no dia do incêndio.",
    "O que ela não diz: correlação muda — e na crise ela costuma subir. O abrigo que você montou pode sumir bem no dia do incêndio.",
    bloco=dict(tipo="passos", rotulo="O QUE ELA NÃO DIZ", itens=["correlação não é fixa: muda com o tempo", "na crise, as correlações sobem", "correlação não é causa: é só andar junto"])),
  F("na crise, as correlações sobem — e tudo cai junto.", "Na crise, as correlações sobem — e tudo cai junto.",
    bloco=dict(tipo="tela", texto="na crise,|as correlações|*sobem*.")),
  F("antes de somar um ativo, pergunte: ele cai junto com o que eu já tenho?",
    "Antes de somar um ativo, pergunte: ele cai junto com o que eu já tenho?", pausa=1.0,
    bloco=dict(tipo="tela", fecho=True, texto="ele cai *junto*|com o que você|já tem?")),
 ], post="Seus dois ativos caíram juntos ontem. Coincidência — ou costume?\n\nCorrelação é o número disso, de −1 a +1. Nuvem de pontos subindo = andam juntos (+0,9); nuvem redonda = um não diz nada sobre o outro (0). Em três linhas de código a conta sai: 0,97 na primeira nuvem.\n\nPor que importa: com correlação +0,9, no dia em que um cai 4% o outro cai junto — a dupla não protege. Com correlação 0, a carteira balança menos que cada ativo sozinho.\n\nDiversificar não é ter muitos ativos. É somar o que não anda junto. E cuidado: na crise, as correlações sobem.\n\nAntes de somar um ativo, pergunte: ele cai junto com o que eu já tenho?\n\nNotas: valores ilustrativos. Conteúdo educativo, não é recomendação.\n\n#correlacao #diversificacao #trader #mercadofinanceiro #deltax"))

# ── 13 · Fronteira eficiente (claro) ───────────────────────────────────────
grava(dict(id="trilha-13-fronteira-eficiente", visual="claro", tema="Fronteira eficiente", capa="mesmo risco,|retorno *maior*.", capa_bloco=2,
 cta="salva esse vídeo para a próxima vez que alguém disser \"esse ativo é o melhor\".", falas=[
  F("entre *dois* ativos existem *infinitas* carteiras: 10% num e 90% no outro, 50 e 50, 80 e 20… quais valem a pena?",
    "Entre dois ativos existem infinitas carteiras: dez por cento num e noventa no outro, cinquenta e cinquenta, oitenta e vinte… Quais valem a pena?", pausa=.3,
    bloco=dict(tipo="titulo", texto="fronteira eficiente:|o melhor retorno|para cada *risco*.", sub="as outras carteiras jogam risco fora")),
  F("o ativo A rende *8%* e oscila *10%*. o B rende *12%* e oscila *20%*. misture os dois: a carteira 50-50 rende *10%* — mas oscila só *12%*, não 15.",
    "O ativo A rende oito por cento e oscila dez. O B rende doze e oscila vinte. Misture os dois: a carteira cinquenta-cinquenta rende dez por cento — mas oscila só doze, não quinze.", sinal="a",
    bloco=dict(tipo="tabela", linhas=[dict(a="ativo A", b="oscila 10%", c="rende 8%", quando="a"), dict(a="ativo B", b="oscila 20%", c="rende 12%", quando="b"), dict(a="50% + 50%", b="oscila 12%", c="rende 10%", quando="c")])),
  F("a oscilação da mistura é *menor* que a média das oscilações — porque os dois não andam perfeitamente juntos. é a parte que a diversificação devolve de graça.",
    "A oscilação da mistura é menor que a média das oscilações — porque os dois não andam perfeitamente juntos. É a parte que a diversificação devolve de graça.", sinal="c", pausa=.4),
  F("agora desenhe *todas* as misturas possíveis: cada ponto é uma carteira — risco na horizontal, retorno na vertical. a *borda de cima* é a fronteira eficiente.",
    "Agora desenhe todas as misturas possíveis: cada ponto é uma carteira — risco na horizontal, retorno na vertical. A borda de cima é a fronteira eficiente.",
    bloco=dict(tipo="dispersao", titulo="CADA PONTO, UMA CARTEIRA", eixo_x="risco (oscilação) → · retorno ↑ · valores ilustrativos",
      series=[dict(nome="", pts=CART_NUVEM, cor="cinza", raio=8, alfa=.55), dict(nome="FRONTEIRA EFICIENTE", pts=CART_FRONT, cor="ouro", rotulo_dx=-430, rotulo_dy=-30)])),
  F("duas carteiras podem ter o *mesmo risco* — e retornos diferentes. a de cima domina: mesmo balanço, mais retorno. as de baixo jogam risco *fora*.",
    "Duas carteiras podem ter o mesmo risco — e retornos diferentes. A de cima domina: mesmo balanço, mais retorno. As de baixo jogam risco fora.",
    bloco=dict(tipo="barras", titulo="MESMO RISCO DE 14%, DUAS CARTEIRAS", itens=[dict(rotulo="QUALQUER UMA", valor=9, texto="9%"), dict(rotulo="NA FRONTEIRA", valor=11.7, texto="11,7%", destaque=True)])),
  F("guarda essa regra: a pergunta não é \"qual ativo é o melhor\". é \"qual *mistura* paga mais para o risco que eu aceito correr\".",
    "Guarda essa regra: a pergunta não é qual ativo é o melhor. É qual mistura paga mais para o risco que eu aceito correr.", pausa=.4,
    bloco=dict(tipo="regra", texto="não se escolhe ativo. escolhe-se a *mistura*", sub="para cada risco, existe uma carteira que paga mais")),
  F("o que ela não diz: a fronteira é desenhada com *estimativas* — retornos, oscilações e correlações do passado. mudou a correlação, mudou a fronteira.",
    "O que ela não diz: a fronteira é desenhada com estimativas — retornos, oscilações e correlações do passado. Mudou a correlação, mudou a fronteira.",
    bloco=dict(tipo="passos", rotulo="O QUE ELA NÃO DIZ", itens=["é desenhada com estimativas do passado", "mudou a correlação, mudou a fronteira", "custos e impostos comem parte do ganho"])),
  F("mesmo risco, retorno maior — só mudando a mistura.", "Mesmo risco, retorno maior — só mudando a mistura.",
    bloco=dict(tipo="tela", texto="mesmo risco,|retorno *maior* —|só mudando a mistura.")),
  F("antes de trocar de ativo, pergunte: eu estou na borda de cima — ou jogando risco fora?",
    "Antes de trocar de ativo, pergunte: eu estou na borda de cima — ou jogando risco fora?", pausa=1.0,
    bloco=dict(tipo="tela", fecho=True, texto="você está na *borda*|ou jogando|risco *fora*?")),
 ], post="Entre dois ativos existem infinitas carteiras. Quais valem a pena?\n\nA rende 8% e oscila 10%; B rende 12% e oscila 20%. A mistura 50-50 rende 10% — mas oscila 12%, não 15: a diversificação devolve uma parte do risco de graça. Desenhe todas as misturas (risco × retorno): a borda de cima da nuvem é a fronteira eficiente. Com o mesmo risco de 14%, dá para ganhar 9% — ou 11,7% na fronteira.\n\nNão se escolhe ativo; escolhe-se a mistura. Para cada risco, existe uma carteira que paga mais — as outras jogam risco fora.\n\nO que isso não diz: a fronteira é feita de estimativas do passado; mudou a correlação, mudou a fronteira.\n\nPergunte: você está na borda de cima — ou jogando risco fora?\n\nNotas: valores ilustrativos. Conteúdo educativo, não é recomendação.\n\n#markowitz #carteira #trader #mercadofinanceiro #deltax"))

# ── 14 · Beta (escuro) ─────────────────────────────────────────────────────
grava(dict(id="trilha-14-beta", visual="escuro", tema="Beta", capa="o mercado sobe *1%*.|você sobe quanto?", capa_bloco=1,
 cta="salva esse vídeo para checar o beta antes da próxima compra.", falas=[
  F("o mercado sobe *1%*. o seu ativo sobe quanto? tem ativo que responde *0,5%*. tem ativo que responde *1,5%*.",
    "O mercado sobe um por cento. O seu ativo sobe quanto? Tem ativo que responde meio por cento. Tem ativo que responde um e meio.", pausa=.3,
    bloco=dict(tipo="titulo", texto="beta:|quanto você anda|quando o *mercado* anda.", sub="a inclinação da reta ativo × mercado")),
  F("cada ponto é um dia: na horizontal, o mercado; na vertical, o ativo. a *inclinação* da reta que passa pelos pontos é o *beta* — aqui, 1,5.",
    "Cada ponto é um dia: na horizontal, o mercado; na vertical, o ativo. A inclinação da reta que passa pelos pontos é o beta — aqui, um e meio.",
    bloco=dict(tipo="dispersao", titulo="UM PONTO POR DIA · ATIVO × MERCADO", eixo_x="mercado → · ativo ↑ · valores ilustrativos",
      series=[dict(nome="", pts=BETA_PTS, cor="creme", raio=9)], reta=dict(x1=-2.2, y1=-3.3, x2=2.4, y2=3.6, nome="BETA 1,5"))),
  F("beta *1,5* quer dizer: mercado sobe 1%, o ativo tende a subir *1,5%*. mercado cai *2%*, o ativo tende a cair *3%*.",
    "Beta um e meio quer dizer: mercado sobe um por cento, o ativo tende a subir um e meio. Mercado cai dois por cento, o ativo tende a cair três.", sinal="a",
    bloco=dict(tipo="tabela", linhas=[dict(a="mercado +1%", b="beta 1,5", c="+1,5%", quando="a"), dict(a="mercado −2%", b="beta 1,5", c="−3%", quando="b")])),
  F("num dia de queda de *2%* do mercado, olhe a diferença que o beta faz na sua posição.",
    "Num dia de queda de dois por cento do mercado, olhe a diferença que o beta faz na sua posição.",
    bloco=dict(tipo="barras", titulo="MERCADO CAI 2% · O QUE O BETA FAZ", itens=[dict(rotulo="BETA 0,5", valor=-1, texto="−1%"), dict(rotulo="BETA 1", valor=-2, texto="−2%"), dict(rotulo="BETA 1,5", valor=-3, texto="−3%", destaque=True)])),
  F("guarda essa regra: beta é o *volume* da caixa de som. ele não escolhe a música — só amplifica o que o mercado tocar.",
    "Guarda essa regra: beta é o volume da caixa de som. Ele não escolhe a música — só amplifica o que o mercado tocar.", pausa=.4,
    bloco=dict(tipo="regra", texto="beta é o *volume*, não a música", sub="amplifica o mercado — para cima e para baixo")),
  F("o que ele não diz: beta é uma *média do passado* — num dia de pânico o ativo pode descolar da reta. e beta não mede o risco que é *só* daquele ativo.",
    "O que ele não diz: beta é uma média do passado — num dia de pânico o ativo pode descolar da reta. E beta não mede o risco que é só daquele ativo.",
    bloco=dict(tipo="passos", rotulo="O QUE ELE NÃO DIZ", itens=["é uma média do passado, não uma promessa", "no pânico, o ponto sai da reta", "o risco só do ativo fica de fora da conta"])),
  F("beta alto não é qualidade. é amplificação.", "Beta alto não é qualidade. É amplificação.",
    bloco=dict(tipo="tela", texto="beta alto|não é *qualidade*.|é *amplificação*.")),
  F("antes de comprar, pergunte: eu quero amplificar o mercado — ou me proteger dele?",
    "Antes de comprar, pergunte: eu quero amplificar o mercado — ou me proteger dele?", pausa=1.0,
    bloco=dict(tipo="tela", fecho=True, texto="*amplificar* o mercado|ou se *proteger*|dele?")),
 ], post="O mercado sobe 1%. Seu ativo sobe quanto?\n\nDesenhe um ponto por dia (mercado × ativo): a inclinação da reta é o beta. Beta 1,5 = mercado +1% → ativo +1,5%; mercado −2% → ativo −3%. Num dia de queda de 2%, a posição de beta 0,5 perde 1%; a de beta 1,5 perde 3%.\n\nBeta é o volume da caixa de som: não escolhe a música, amplifica o que o mercado tocar — para cima e para baixo.\n\nO que ele não diz: é média do passado (no pânico o ponto sai da reta) e não mede o risco que é só daquele ativo.\n\nAntes de comprar, pergunte: quero amplificar o mercado — ou me proteger dele?\n\nNotas: valores ilustrativos. Conteúdo educativo, não é recomendação.\n\n#beta #gestaoderisco #trader #mercadofinanceiro #deltax"))

# ── 15 · CAPM (cinza) ──────────────────────────────────────────────────────
grava(dict(id="trilha-15-capm", visual="cinza", tema="CAPM", capa="risco em *dobro*.|deveria render quanto?", capa_bloco=2,
 cta="salva esse vídeo para a próxima vez que um retorno parecer bom demais.", falas=[
  F("um ativo balança o *dobro* do mercado. quanto ele *deveria* render para valer a pena? existe uma conta para isso.",
    "Um ativo balança o dobro do mercado. Quanto ele deveria render para valer a pena? Existe uma conta para isso.", pausa=.3,
    bloco=dict(tipo="titulo", texto="CAPM:|o retorno que o risco|*deveria* pagar.", sub="a linha que liga beta a retorno")),
  F("a receita tem três ingredientes: o juro *sem risco*, digamos *2%*; o que o mercado paga *acima* disso, digamos *5%*; e o *beta* do ativo.",
    "A receita tem três ingredientes: o juro sem risco, digamos dois por cento; o que o mercado paga acima disso, digamos cinco; e o beta do ativo.",
    bloco=dict(tipo="passos", rotulo="OS TRÊS INGREDIENTES", itens=["juro sem risco: 2%", "prêmio do mercado: 5% acima do juro", "o beta do ativo multiplica o prêmio"])),
  F("a conta: retorno justo = 2% + beta × 5%. beta *2*: 2 + 2 × 5 = *12%*. beta *0,5*: 2 + 0,5 × 5 = *4,5%*.",
    "A conta: retorno justo é igual a dois por cento mais beta vezes cinco por cento. Beta dois: doze por cento. Beta meio: quatro e meio por cento.", sinal="a",
    bloco=dict(tipo="tabela", linhas=[dict(a="beta 0,5", b="2% + 0,5 × 5%", c="4,5%", quando="a"), dict(a="beta 1", b="2% + 1 × 5%", c="7%", quando="b"), dict(a="beta 2", b="2% + 2 × 5%", c="12%", quando="c")])),
  F("no desenho, isso vira uma *linha*: beta na horizontal, retorno justo na vertical. cada beta tem o seu preço.",
    "No desenho, isso vira uma linha: beta na horizontal, retorno justo na vertical. Cada beta tem o seu preço.", sinal="c",
    bloco=dict(tipo="dispersao", titulo="A LINHA DO CAPM", eixo_x="beta → · retorno justo ↑ · valores ilustrativos",
      series=[dict(nome="", pts=SML_PTS, cor="ouro", raio=12)], reta=dict(x1=0, y1=2, x2=2.3, y2=13.5, nome="RETORNO JUSTO"))),
  F("para que serve? de *base de comparação*: rendeu mais do que a linha pede para o beta dele, entregou valor. rendeu menos, destruiu — mesmo com número bonito.",
    "Para que serve? De base de comparação: rendeu mais do que a linha pede para o beta dele, entregou valor. Rendeu menos, destruiu — mesmo com número bonito.", pausa=.4,
    bloco=dict(tipo="regra", texto="retorno bom é o que vence a linha *do seu beta*", sub="12% com beta 2 é o mínimo — não é mérito")),
  F("por trás da conta há uma ideia: o mercado só paga o risco que você *não consegue* diversificar. o resto, a carteira elimina de graça — então ninguém paga por ele.",
    "Por trás da conta há uma ideia: o mercado só paga o risco que você não consegue diversificar. O resto, a carteira elimina de graça — então ninguém paga por ele.",
    bloco=dict(tipo="tela", texto="o mercado só paga|o risco que não dá|para *diversificar*.")),
  F("o que ele não diz: o CAPM usa um fator só — o mercado. na prática, tamanho e valor também mexem no retorno. é assunto para os próximos vídeos.",
    "O que ele não diz: o CAPM usa um fator só — o mercado. Na prática, tamanho e valor também mexem no retorno. É assunto para os próximos vídeos.",
    bloco=dict(tipo="passos", rotulo="O QUE ELE NÃO DIZ", itens=["um fator só: o mercado", "tamanho e valor também pagam prêmio", "beta estimado no passado carrega erro"])),
  F("antes de celebrar um retorno, pergunte: ele veio de habilidade — ou só de beta?",
    "Antes de celebrar um retorno, pergunte: ele veio de habilidade — ou só de beta?", pausa=1.0,
    bloco=dict(tipo="tela", fecho=True, texto="veio de *habilidade* —|ou só de *beta*?")),
 ], post="Um ativo balança o dobro do mercado. Quanto ele deveria render?\n\nCAPM: retorno justo = juro sem risco + beta × prêmio do mercado. Com juro de 2% e prêmio de 5%: beta 0,5 → 4,5%; beta 1 → 7%; beta 2 → 12%. No desenho, uma linha: cada beta tem o seu preço.\n\nServe de base de comparação: rendeu mais que a linha pede para o beta dele, entregou valor; rendeu menos, destruiu — mesmo com número bonito. A ideia por trás: o mercado só paga o risco que não dá para diversificar.\n\nO que ele não diz: é um fator só (o mercado); tamanho e valor também pagam prêmio — assunto dos próximos vídeos.\n\nAntes de celebrar um retorno, pergunte: veio de habilidade — ou só de beta?\n\nNotas: valores ilustrativos. Conteúdo educativo, não é recomendação.\n\n#capm #trader #investimentos #mercadofinanceiro #deltax"))

# ── 18 · Caudas gordas (claro) ─────────────────────────────────────────────
grava(dict(id="trilha-18-caudas-gordas", visual="claro", tema="Cauda gorda", capa="o dia \"impossível\"|*aconteceu*.", capa_bloco=0,
 cta="salva esse vídeo para dimensionar a posição pelo dia que \"não existe\".", falas=[
  F("segunda-feira, *19 de outubro de 1987*. o S&P 500 fecha o dia em *−20,5%*. até hoje, o pior pregão da história da bolsa americana.",
    "Segunda-feira, dezenove de outubro de mil novecentos e oitenta e sete. O S&P quinhentos fecha o dia em menos vinte e meio por cento. Até hoje, o pior pregão da história da bolsa americana.", pausa=.4,
    bloco=dict(tipo="numero", rotulo="SEGUNDA-FEIRA · 19.10.1987", valor="−20,5%", sub="S&P 500 num único dia — o pior da história")),
  F("na sexta-feira anterior, os modelos de risco diziam que um dia assim era *impossível*. não raro — impossível: a chance era tão pequena que nem a *idade do universo* bastava para ele aparecer.",
    "Na sexta-feira anterior, os modelos de risco diziam que um dia assim era impossível. Não raro — impossível: a chance era tão pequena que nem a idade do universo bastava para ele aparecer.", pausa=.4,
    bloco=dict(tipo="regra", texto="pela conta clássica, 19.10.87 *não podia existir*", sub="e mesmo assim aconteceu")),
  F("o erro estava no *desenho* que o modelo fazia do mercado. desenhe os dias: a maioria fica no *miolo*, entre −1% e +1%. as *pontas* — os tombos e as disparadas — são as *caudas*.",
    "O erro estava no desenho que o modelo fazia do mercado. Desenhe os dias: a maioria fica no miolo, entre menos um e mais um por cento. As pontas — os tombos e as disparadas — são as caudas.",
    bloco=dict(tipo="curva", titulo="ONDE MORAM AS CAUDAS", x=["−8%", "−4%", "0", "+4%", "+8%"], eixo_x="as pontas do desenho são as caudas · desenho ilustrativo", unidade="",
      series=[dict(nome="DIAS DO MERCADO", y=[5, 15, 80, 15, 5], cor="ouro", rotulo_acima=True)])),
  F("a conta clássica desenha essas pontas *finas*: dia extremo quase nunca. o mercado de verdade tem as pontas *gordas* — a *cauda gorda*: o extremo vem com mais frequência do que o modelo promete.",
    "A conta clássica desenha essas pontas finas: dia extremo quase nunca. O mercado de verdade tem as pontas gordas — a cauda gorda: o extremo vem com mais frequência do que o modelo promete.",
    bloco=dict(tipo="curva", titulo="A CONTA CLÁSSICA × O MERCADO", x=["−8%", "−4%", "0", "+4%", "+8%"], eixo_x="nas pontas, o mercado fica acima da conta · desenho ilustrativo", unidade="",
      series=[dict(nome="CONTA CLÁSSICA", y=[0.2, 18, 88, 18, 0.2], cor="creme"), dict(nome="MERCADO DE VERDADE", y=[5, 15, 80, 15, 5], cor="ouro", rotulo_acima=True)])),
  F("em números: um tombo de *3 desvios* — uns *3%* num ativo que anda *1%* por dia — era pra vir 1 vez a cada *740* pregões. no mercado real, vem a cada *200*.",
    "Em números: um tombo de três desvios — uns três por cento num ativo que anda um por cento por dia — era pra vir uma vez a cada setecentos e quarenta pregões. No mercado real, vem a cada duzentos.",
    bloco=dict(tipo="barras", titulo="TOMBOS DE 3 DESVIOS A CADA 10 MIL PREGÕES", itens=[dict(rotulo="PELA CONTA CLÁSSICA", valor=13.5, texto="≈14"), dict(rotulo="NO MERCADO", valor=50, texto="≈50", destaque=True)])),
  F("em 87, quem dimensionou a posição confiando na conta clássica não teve segunda chance: o stop \"impossível\" foi atingido *no primeiro dia*. a cauda não negocia.",
    "Em oitenta e sete, quem dimensionou a posição confiando na conta clássica não teve segunda chance: o stop impossível foi atingido no primeiro dia. A cauda não negocia.", pausa=.5),
  F("então guarda isso: dimensione a posição pelo dia que \"não existe\". se um tombo de *5 desvios* te quebra, a posição está *grande demais*.",
    "Então guarda isso: dimensione a posição pelo dia que não existe. Se um tombo de cinco desvios te quebra, a posição está grande demais.", pausa=.4,
    bloco=dict(tipo="regra", texto="dimensione pelo dia que *\"não existe\"*", sub="se 5 desvios te quebram, a posição está grande demais")),
  F("e atenção: a cauda gorda não marca *quando*. 1987 não mandou aviso na véspera. ela só garante que o dia extremo vem — e vem *mais* do que a conta promete.",
    "E atenção: a cauda gorda não marca quando. Oitenta e sete não mandou aviso na véspera. Ela só garante que o dia extremo vem — e vem mais do que a conta promete.",
    bloco=dict(tipo="passos", rotulo="O QUE ELA NÃO DIZ", itens=["não marca quando o dia extremo vem", "garante que ele vem mais do que a conta promete", "a média esconde o dia que decide o ano"])),
  F("o dia \"impossível\" acontece.", "O dia impossível acontece.",
    bloco=dict(tipo="tela", texto="o dia \"impossível\"|*acontece*.")),
  F("antes de montar a posição, pergunte: quantos *desvios* o mercado precisa andar para te tirar do jogo? calcule os desvios do ativo e opere nas *regiões*.",
    "Antes de montar a posição, pergunte: quantos desvios o mercado precisa andar para te tirar do jogo? Calcule os desvios do ativo e opere nas regiões.", pausa=1.0,
    bloco=dict(tipo="tela", fecho=True, texto="quantos *desvios*|te tiram|do jogo?")),
 ], post="Segunda-feira, 19 de outubro de 1987: o S&P 500 fecha em −20,5% — até hoje o pior pregão da história da bolsa americana. Na sexta anterior, os modelos diziam que um dia assim era impossível: nem a idade do universo bastava para ele aparecer.\n\nO erro estava no desenho. A maioria dos dias fica no miolo (−1% a +1%); as pontas — tombos e disparadas — são as caudas. Cauda gorda é quando a ponta real é mais alta do que a conta clássica diz: um tombo de 3 desvios (~3% num ativo que anda 1%/dia) era pra vir 1 vez a cada 740 pregões; vem a cada ~200. Em 87, o stop \"impossível\" foi atingido no primeiro dia.\n\nGuarda isso: dimensione a posição pelo dia que \"não existe\". Se 5 desvios te quebram, a posição está grande demais.\n\nAntes de montar a posição: quantos desvios te tiram do jogo? Calcule os desvios do ativo e opere nas regiões.\n\nNotas: S&P 500 em 19/10/1987: −20,5% (NPR; Corporate Finance Institute). \"Idade do universo\" é aproximação didática da probabilidade sob a curva normal. Frequências de 3 desvios são ilustrativas. Conteúdo educativo, não é recomendação.\n\n#caudasgordas #gestaoderisco #trader #mercadofinanceiro #deltax"))
