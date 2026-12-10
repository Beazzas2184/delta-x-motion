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
grava(dict(id="trilha-08-volatilidade", visual="escuro", tema="Volatilidade", capa="mesmo lucro.|histórias *opostas*.", capa_bloco=1,
 cta="salva esse vídeo e olha a estrada antes da chegada.", falas=[
  F("dois traders fecharam o ano com os *mesmos 10%*. um dormiu tranquilo. o outro quase *quebrou* no meio do caminho.",
    "Dois traders fecharam o ano com os mesmos dez por cento. Um dormiu tranquilo. O outro quase quebrou no meio do caminho.", pausa=.3,
    bloco=dict(tipo="titulo", texto="mesmo lucro.|histórias|*opostas*.", sub="o número que separa os dois: a volatilidade")),
  F("olha o caminho de cada um: o primeiro subiu de *escadinha*. o segundo despencou *8%* em março — e só se salvou porque não precisou sacar.",
    "Olha o caminho de cada um: o primeiro subiu de escadinha. O segundo despencou oito por cento em março — e só se salvou porque não precisou sacar.",
    bloco=dict(tipo="curva", titulo="MESMA CHEGADA, DUAS ESTRADAS", x=["jan", "abr", "jul", "out", "dez"], eixo_x="os dois fecham o ano em +10% · gráfico ilustrativo", unidade="",
      series=[dict(nome="TRADER 1", y=[100, 102, 105, 107, 110], cor="creme"), dict(nome="TRADER 2", y=[100, 92, 108, 96, 110], cor="ouro", rotulo_acima=True)])),
  F("a diferença tem nome e número: *volatilidade* — o tamanho do passo diário. um andava *0,5%* por dia. o outro, *2%*: quatro vezes o balanço, pro mesmo lucro.",
    "A diferença tem nome e número: volatilidade — o tamanho do passo diário. Um andava meio por cento por dia. O outro, dois por cento: quatro vezes o balanço, pro mesmo lucro.", sinal="a",
    bloco=dict(tipo="tabela", linhas=[dict(a="trader 1", b="passo diário", c="0,5% /dia", quando="a"), dict(a="trader 2", b="passo diário", c="2% /dia", quando="b")])),
  F("e aqui mora o perigo: quem precisa do dinheiro no mês errado vende *no fundo*. o lucro do ano era igual — o *risco da estrada*, não.",
    "E aqui mora o perigo: quem precisa do dinheiro no mês errado vende no fundo. O lucro do ano era igual — o risco da estrada, não.", sinal="b",
    bloco=dict(tipo="barras", titulo="PIOR MOMENTO DO ANO", itens=[dict(rotulo="TRADER 1", valor=-2, texto="−2%"), dict(rotulo="TRADER 2", valor=-8, texto="−8%", destaque=True)])),
  F("guarda isso: retorno é onde você *chega*. volatilidade é a *estrada*. e é na estrada que a maioria desiste.",
    "Guarda isso: retorno é onde você chega. Volatilidade é a estrada. E é na estrada que a maioria desiste.", pausa=.4,
    bloco=dict(tipo="regra", texto="retorno é a *chegada*. volatilidade é a *estrada*", sub="e é na estrada que a maioria desiste")),
  F("três avisos antes de usar esse número: o balanço do passado não garante o do futuro. alta e queda contam igual na medida. e o *tamanho da posição* decide se você sobrevive à estrada.",
    "Três avisos antes de usar esse número: o balanço do passado não garante o do futuro. Alta e queda contam igual na medida. E o tamanho da posição decide se você sobrevive à estrada.",
    bloco=dict(tipo="passos", rotulo="TRÊS AVISOS", itens=["o balanço do passado não garante o do futuro", "alta e queda contam igual na medida", "o tamanho da posição decide se você sobrevive"])),
  F("mesma chegada. estradas opostas.", "Mesma chegada. Estradas opostas.",
    bloco=dict(tipo="tela", texto="mesma *chegada*.|estradas|*opostas*.")),
  F("antes de entrar, responde na honestidade: você aguenta o *pior mês* desse ativo — sem pular fora?",
    "Antes de entrar, responde na honestidade: você aguenta o pior mês desse ativo — sem pular fora?", pausa=1.0,
    bloco=dict(tipo="tela", fecho=True, texto="você aguenta|o *pior mês*|sem pular fora?")),
 ], post="Dois traders fecharam o ano com os mesmos 10%. Um dormiu tranquilo; o outro quase quebrou em março.\n\nA diferença tem nome: volatilidade — o tamanho do passo diário. Um andava 0,5% por dia; o outro, 2%: quatro vezes o balanço pro mesmo lucro. No pior momento, um visitou −2%; o outro, −8%. Quem precisa do dinheiro no mês errado vende no fundo.\n\nRetorno é a chegada. Volatilidade é a estrada — e é na estrada que a maioria desiste.\n\nAntes de entrar: você aguenta o pior mês desse ativo sem pular fora?\n\nNotas: valores ilustrativos. Conteúdo educativo, não é recomendação.\n\n#volatilidade #gestaoderisco #trader #mercadofinanceiro #deltax"))

# ── 10 · Correlação (cinza) ────────────────────────────────────────────────
grava(dict(id="trilha-10-correlacao", visual="cinza", tema="Correlação", capa="5 ativos.|*1 risco só*.", capa_bloco=1,
 cta="salva esse vídeo pro próximo \"ativo da vez\".", falas=[
  F("você montou *5 ativos* pra se proteger. veio o dia ruim — e os 5 caíram *juntos*. cadê a proteção?",
    "Você montou cinco ativos pra se proteger. Veio o dia ruim — e os cinco caíram juntos. Cadê a proteção?", pausa=.3,
    bloco=dict(tipo="titulo", texto="5 ativos.|*1 risco só*.", sub="correlação: o número que mede o \"cair junto\"")),
  F("existe um número pra isso, de *−1 a +1*. desenha um ponto por dia: ativo A numa direção, ativo B na outra. subiram e caíram juntos? a nuvem vira uma *rampa* — correlação perto de *+1*.",
    "Existe um número pra isso, de menos um a mais um. Desenha um ponto por dia: ativo A numa direção, ativo B na outra. Subiram e caíram juntos? A nuvem vira uma rampa — correlação perto de mais um.",
    bloco=dict(tipo="dispersao", titulo="UM PONTO POR DIA · A × B", eixo_x="dia a dia dos dois ativos · valores ilustrativos",
      series=[dict(nome="CORRELAÇÃO +0,9", pts=CORR_ALTA, cor="ouro")])),
  F("agora dois ativos que *não se conhecem*: a nuvem fica *redonda*. correlação perto de *zero* — a queda de um não arrasta o outro.",
    "Agora dois ativos que não se conhecem: a nuvem fica redonda. Correlação perto de zero — a queda de um não arrasta o outro.",
    bloco=dict(tipo="dispersao", titulo="UM PONTO POR DIA · A × C", eixo_x="sem padrão entre os dois · valores ilustrativos",
      series=[dict(nome="CORRELAÇÃO 0", pts=CORR_ZERO, cor="creme", rotulo_dy=-26)])),
  F("e isso não é opinião: é conta de *três linhas*.",
    "E isso não é opinião: é conta de três linhas.",
    bloco=COD("correlacao.py", ["import numpy as np", "a = [-3, -1.8, -.6, .3, 1.2, 2.2, 3.2]", "b = [-2.6, -1.2, -.2, .6, 1.5, 2.4, 3.5]", "print(round(float(np.corrcoef(a, b)[0, 1]), 2))"], "saída · correlação entre A e B", [4])),
  F("no dia ruim a diferença aparece: com correlação *+0,9*, o A cai 4% e o B vai *junto*. com correlação *zero*, o B nem fica sabendo.",
    "No dia ruim a diferença aparece: com correlação mais zero vírgula nove, o A cai quatro por cento e o B vai junto. Com correlação zero, o B nem fica sabendo.", sinal="a",
    bloco=dict(tipo="tabela", linhas=[dict(a="correlação +0,9", b="A cai 4%", c="B cai ~3,6%", quando="a"), dict(a="correlação 0", b="A cai 4%", c="B tanto faz", quando="b")])),
  F("então diversificar não é *contar* ativos. é somar o que *não cai junto*.",
    "Então diversificar não é contar ativos. É somar o que não cai junto.", sinal="b", pausa=.4,
    bloco=dict(tipo="regra", texto="diversificar é somar o que *não cai junto*", sub="dez ativos de correlação +0,9 são quase um ativo só")),
  F("só três cuidados: correlação *muda* com o tempo. andar junto não é causa. e na crise ela *sobe* — o abrigo some bem na hora do incêndio.",
    "Só três cuidados: correlação muda com o tempo. Andar junto não é causa. E na crise ela sobe — o abrigo some bem na hora do incêndio.",
    bloco=dict(tipo="passos", rotulo="TRÊS CUIDADOS", itens=["correlação muda com o tempo", "andar junto não é causa", "na crise, as correlações sobem"])),
  F("na crise, tudo cai junto.", "Na crise, tudo cai junto.",
    bloco=dict(tipo="tela", texto="na crise,|tudo cai|*junto*.")),
  F("antes de somar o próximo ativo, pergunta: ele cai junto com o que você já tem?",
    "Antes de somar o próximo ativo, pergunta: ele cai junto com o que você já tem?", pausa=1.0,
    bloco=dict(tipo="tela", fecho=True, texto="ele cai *junto*|com o que você|já tem?")),
 ], post="Você montou 5 ativos pra se proteger. Veio o dia ruim — e os 5 caíram juntos.\n\nCorrelação é o número que mede o \"cair junto\", de −1 a +1. Um ponto por dia: nuvem em rampa = +0,9 (andam juntos); nuvem redonda = 0 (um não arrasta o outro). Em três linhas de código a conta sai: 0,99.\n\nNo dia ruim: com +0,9, o A cai 4% e o B vai junto; com 0, o B nem fica sabendo. Diversificar não é contar ativos — é somar o que não cai junto. E cuidado: na crise, as correlações sobem.\n\nAntes de somar o próximo ativo: ele cai junto com o que você já tem?\n\nNotas: valores ilustrativos. Conteúdo educativo, não é recomendação.\n\n#correlacao #diversificacao #trader #mercadofinanceiro #deltax"))

# ── 13 · Fronteira eficiente (claro) ───────────────────────────────────────
grava(dict(id="trilha-13-fronteira-eficiente", visual="claro", tema="Fronteira eficiente", capa="mesmo risco.|*mais* retorno.", capa_bloco=3,
 cta="salva esse vídeo pra próxima vez que te venderem \"o melhor ativo\".", falas=[
  F("existe uma carteira que rende *mais* que a sua correndo o *mesmo* risco. e ela usa os *mesmos* ativos — só muda a dose.",
    "Existe uma carteira que rende mais que a sua correndo o mesmo risco. E ela usa os mesmos ativos — só muda a dose.", pausa=.3,
    bloco=dict(tipo="titulo", texto="mesmo risco.|*mais*|retorno.", sub="a fronteira eficiente em uma conta")),
  F("a prova cabe numa conta. A rende *8%* oscilando 10. B rende *12%* oscilando 20. a mistura meio a meio rende *10%*… oscilando só *12* — não 15.",
    "A prova cabe numa conta. A rende oito por cento oscilando dez. B rende doze oscilando vinte. A mistura meio a meio rende dez por cento… oscilando só doze — não quinze.", sinal="a",
    bloco=dict(tipo="tabela", linhas=[dict(a="ativo A", b="oscila 10%", c="rende 8%", quando="a"), dict(a="ativo B", b="oscila 20%", c="rende 12%", quando="b"), dict(a="50% + 50%", b="oscila 12%", c="rende 10%", quando="c")])),
  F("a mágica: os dois não caem *juntos* — um segura o tombo do outro. essa sobra é a única coisa *de graça* que o mercado dá.",
    "A mágica: os dois não caem juntos — um segura o tombo do outro. Essa sobra é a única coisa de graça que o mercado dá.", sinal="c", pausa=.4),
  F("agora desenha *todas* as doses possíveis: cada ponto é uma carteira — risco pra direita, retorno pra cima. a *borda de cima* é a fronteira eficiente.",
    "Agora desenha todas as doses possíveis: cada ponto é uma carteira — risco pra direita, retorno pra cima. A borda de cima é a fronteira eficiente.",
    bloco=dict(tipo="dispersao", titulo="CADA PONTO, UMA CARTEIRA", eixo_x="risco → · retorno ↑ · valores ilustrativos",
      series=[dict(nome="", pts=CART_NUVEM, cor="cinza", raio=8, alfa=.55), dict(nome="FRONTEIRA EFICIENTE", pts=CART_FRONT, cor="ouro", rotulo_dx=-430, rotulo_dy=-30)])),
  F("mesmo balanço de 14%: tem carteira pagando *9%*… e tem carteira pagando *11,7%*. a de baixo joga risco no *lixo*.",
    "Mesmo balanço de quatorze por cento: tem carteira pagando nove… e tem carteira pagando onze vírgula sete. A de baixo joga risco no lixo.",
    bloco=dict(tipo="barras", titulo="MESMO RISCO DE 14%, DUAS CARTEIRAS", itens=[dict(rotulo="FORA DA BORDA", valor=9, texto="9%"), dict(rotulo="NA FRONTEIRA", valor=11.7, texto="11,7%", destaque=True)])),
  F("então a pergunta certa nunca foi \"qual ativo é o melhor\". é: qual *mistura* paga mais pelo risco que eu topo correr?",
    "Então a pergunta certa nunca foi qual ativo é o melhor. É: qual mistura paga mais pelo risco que eu topo correr?", pausa=.4,
    bloco=dict(tipo="regra", texto="não se escolhe ativo. escolhe-se a *mistura*", sub="para cada risco, uma carteira paga mais que as outras")),
  F("três cuidados: a fronteira é desenhada com *estimativas* do passado. mudou a correlação, mudou a fronteira. e custo e imposto comem parte da sobra.",
    "Três cuidados: a fronteira é desenhada com estimativas do passado. Mudou a correlação, mudou a fronteira. E custo e imposto comem parte da sobra.",
    bloco=dict(tipo="passos", rotulo="TRÊS CUIDADOS", itens=["é desenhada com estimativas do passado", "mudou a correlação, mudou a fronteira", "custo e imposto comem parte da sobra"])),
  F("mesmo risco, retorno maior — só mudando a dose.", "Mesmo risco, retorno maior — só mudando a dose.",
    bloco=dict(tipo="tela", texto="mesmo risco,|retorno *maior* —|só mudando a *dose*.")),
  F("sua carteira está na borda de cima — ou jogando risco fora?",
    "Sua carteira está na borda de cima — ou jogando risco fora?", pausa=1.0,
    bloco=dict(tipo="tela", fecho=True, texto="você está na *borda* —|ou jogando|risco *fora*?")),
 ], post="Existe uma carteira que rende mais que a sua correndo o mesmo risco — e usa os mesmos ativos, só muda a dose.\n\nA prova: A rende 8% oscilando 10; B rende 12% oscilando 20. A mistura 50-50 rende 10% oscilando só 12 (não 15): como os dois não caem juntos, um segura o tombo do outro. Desenhe todas as doses (risco × retorno): a borda de cima da nuvem é a fronteira eficiente. No mesmo risco de 14%, há carteira pagando 9% e carteira pagando 11,7%.\n\nNão se escolhe ativo; escolhe-se a mistura. Cuidados: a fronteira é feita de estimativas do passado, e custo come parte da sobra.\n\nSua carteira está na borda — ou jogando risco fora?\n\nNotas: valores ilustrativos. Conteúdo educativo, não é recomendação.\n\n#markowitz #carteira #trader #mercadofinanceiro #deltax"))

# ── 14 · Beta (escuro) ─────────────────────────────────────────────────────
grava(dict(id="trilha-14-beta", visual="escuro", tema="Beta", capa="mesmo pregão.|prejuízos *diferentes*.", capa_bloco=1,
 cta="salva esse vídeo e olha o beta antes do próximo aporte.", falas=[
  F("o mercado caiu *2%*. seu amigo perdeu 1. você perdeu *3*. mesmo pregão, contas diferentes — e o culpado tem nome.",
    "O mercado caiu dois por cento. Seu amigo perdeu um. Você perdeu três. Mesmo pregão, contas diferentes — e o culpado tem nome.", pausa=.3,
    bloco=dict(tipo="titulo", texto="mesmo pregão.|prejuízos|*diferentes*.", sub="beta: o amplificador da sua carteira")),
  F("desenha um ponto por dia: mercado embaixo, seu ativo do lado. a *inclinação* da reta que nasce é o *beta*. aqui, 1,5: seu ativo anda *uma vez e meia* o mercado.",
    "Desenha um ponto por dia: mercado embaixo, seu ativo do lado. A inclinação da reta que nasce é o beta. Aqui, um e meio: seu ativo anda uma vez e meia o mercado.",
    bloco=dict(tipo="dispersao", titulo="UM PONTO POR DIA · ATIVO × MERCADO", eixo_x="mercado → · ativo ↑ · valores ilustrativos",
      series=[dict(nome="", pts=BETA_PTS, cor="creme", raio=9)], reta=dict(x1=-2.2, y1=-3.3, x2=2.4, y2=3.6, nome="BETA 1,5"))),
  F("e o beta cobra nos *dois* sentidos: mercado sobe 1%, você tende a subir *1,5*. mercado cai 2%, você cai *3*.",
    "E o beta cobra nos dois sentidos: mercado sobe um por cento, você tende a subir um e meio. Mercado cai dois, você cai três.", sinal="a",
    bloco=dict(tipo="tabela", linhas=[dict(a="mercado +1%", b="beta 1,5", c="+1,5%", quando="a"), dict(a="mercado −2%", b="beta 1,5", c="−3%", quando="b")])),
  F("volta pro pregão do começo: ninguém errou o mercado. vocês só carregavam *volumes* diferentes da mesma música.",
    "Volta pro pregão do começo: ninguém errou o mercado. Vocês só carregavam volumes diferentes da mesma música.", sinal="b",
    bloco=dict(tipo="barras", titulo="MERCADO CAI 2% · O QUE O BETA FAZ", itens=[dict(rotulo="BETA 0,5", valor=-1, texto="−1%"), dict(rotulo="BETA 1", valor=-2, texto="−2%"), dict(rotulo="BETA 1,5", valor=-3, texto="−3%", destaque=True)])),
  F("beta é o botão de *volume* da caixa de som: não escolhe a música — *amplifica* o que o mercado tocar.",
    "Beta é o botão de volume da caixa de som: não escolhe a música — amplifica o que o mercado tocar.", pausa=.4,
    bloco=dict(tipo="regra", texto="beta é o *volume*, não a música", sub="amplifica o mercado — pra cima e pra baixo")),
  F("três cuidados: beta é uma *média do passado*. num pânico, o ativo descola da reta. e o risco que é *só* daquele ativo fica fora da conta.",
    "Três cuidados: beta é uma média do passado. Num pânico, o ativo descola da reta. E o risco que é só daquele ativo fica fora da conta.",
    bloco=dict(tipo="passos", rotulo="TRÊS CUIDADOS", itens=["é média do passado, não promessa", "no pânico, o ponto sai da reta", "o risco só do ativo fica fora da conta"])),
  F("beta alto não é qualidade. é volume.", "Beta alto não é qualidade. É volume.",
    bloco=dict(tipo="tela", texto="beta alto|não é *qualidade*.|é *volume*.")),
  F("antes de comprar, decide: você quer *amplificar* o mercado — ou se *defender* dele?",
    "Antes de comprar, decide: você quer amplificar o mercado — ou se defender dele?", pausa=1.0,
    bloco=dict(tipo="tela", fecho=True, texto="*amplificar* o mercado|ou se *defender*|dele?")),
 ], post="O mercado caiu 2%. Seu amigo perdeu 1%; você perdeu 3%. Mesmo pregão — e o culpado tem nome: beta.\n\nUm ponto por dia (mercado × ativo): a inclinação da reta é o beta. Beta 1,5 = você anda uma vez e meia o mercado, nos dois sentidos. No dia de −2%: beta 0,5 perde 1%; beta 1 perde 2%; beta 1,5 perde 3%. Ninguém errou o mercado — só carregavam volumes diferentes da mesma música.\n\nBeta é o botão de volume: não escolhe a música, amplifica o que o mercado tocar. Cuidados: é média do passado, no pânico o ponto sai da reta, e o risco só do ativo fica fora.\n\nAntes de comprar: amplificar o mercado — ou se defender dele?\n\nNotas: valores ilustrativos. Conteúdo educativo, não é recomendação.\n\n#beta #gestaoderisco #trader #mercadofinanceiro #deltax"))

# ── 15 · CAPM (cinza) ──────────────────────────────────────────────────────
grava(dict(id="trilha-15-capm", visual="cinza", tema="CAPM", capa="12% pode ser|o *mínimo*.", capa_bloco=3,
 cta="salva esse vídeo pro próximo print de rentabilidade.", falas=[
  F("te ofereceram *12% ao ano* como se fosse presente. só que às vezes 12% é o *mínimo* que aquele risco devia pagar.",
    "Te ofereceram doze por cento ao ano como se fosse presente. Só que às vezes doze por cento é o mínimo que aquele risco devia pagar.", pausa=.3,
    bloco=dict(tipo="titulo", texto="12% pode ser|o *mínimo*.", sub="a conta que diz quanto o risco deveria render")),
  F("a conta usa três peças: o juro *sem risco* — digamos 2%. o *prêmio* que o mercado paga acima dele — digamos 5%. e o *beta* do ativo.",
    "A conta usa três peças: o juro sem risco — digamos dois por cento. O prêmio que o mercado paga acima dele — digamos cinco. E o beta do ativo.",
    bloco=dict(tipo="passos", rotulo="AS TRÊS PEÇAS", itens=["juro sem risco: 2%", "prêmio do mercado: 5% acima do juro", "o beta do ativo multiplica o prêmio"])),
  F("monta: justo = 2% + beta × 5%. beta meio: *4,5%*. beta um: *7%*. beta dois: *12%*. viu? os 12% do começo eram só o *piso* de um risco dobrado.",
    "Monta: justo é igual a dois por cento mais beta vezes cinco. Beta meio: quatro e meio. Beta um: sete. Beta dois: doze. Viu? Os doze por cento do começo eram só o piso de um risco dobrado.", sinal="a",
    bloco=dict(tipo="tabela", linhas=[dict(a="beta 0,5", b="2% + 0,5 × 5%", c="4,5%", quando="a"), dict(a="beta 1", b="2% + 1 × 5%", c="7%", quando="b"), dict(a="beta 2", b="2% + 2 × 5%", c="12%", quando="c")])),
  F("no desenho vira uma *linha*: cada beta tem um preço justo. acima da linha, entregou de verdade. abaixo — número bonito *destruindo* valor.",
    "No desenho vira uma linha: cada beta tem um preço justo. Acima da linha, entregou de verdade. Abaixo — número bonito destruindo valor.", sinal="c",
    bloco=dict(tipo="dispersao", titulo="A LINHA DO RETORNO JUSTO", eixo_x="beta → · retorno justo ↑ · valores ilustrativos",
      series=[dict(nome="", pts=SML_PTS, cor="ouro", raio=12)], reta=dict(x1=0, y1=2, x2=2.3, y2=13.5, nome="RETORNO JUSTO"))),
  F("então retorno bom é o que vence a linha *do seu beta* — não o que parece grande no print.",
    "Então retorno bom é o que vence a linha do seu beta — não o que parece grande no print.", pausa=.4,
    bloco=dict(tipo="regra", texto="retorno bom vence a linha *do seu beta*", sub="12% com beta 2 é o piso — não é mérito")),
  F("por trás da conta, uma ideia: o mercado só paga o risco que você *não consegue* diversificar. o resto a carteira elimina de graça — então ninguém paga por ele.",
    "Por trás da conta, uma ideia: o mercado só paga o risco que você não consegue diversificar. O resto a carteira elimina de graça — então ninguém paga por ele.",
    bloco=dict(tipo="tela", texto="o mercado só paga|o risco que não dá|pra *diversificar*.")),
  F("três cuidados: a conta usa um fator só — o mercado. tamanho e valor também pagam prêmio. e beta estimado no passado carrega erro.",
    "Três cuidados: a conta usa um fator só — o mercado. Tamanho e valor também pagam prêmio. E beta estimado no passado carrega erro.",
    bloco=dict(tipo="passos", rotulo="TRÊS CUIDADOS", itens=["um fator só: o mercado", "tamanho e valor também pagam prêmio", "beta estimado no passado carrega erro"])),
  F("antes de celebrar um retorno, pergunta: ele veio de *habilidade* — ou só de beta?",
    "Antes de celebrar um retorno, pergunta: ele veio de habilidade — ou só de beta?", pausa=1.0,
    bloco=dict(tipo="tela", fecho=True, texto="veio de *habilidade* —|ou só de *beta*?")),
 ], post="Te ofereceram 12% ao ano como se fosse presente. Às vezes 12% é o mínimo que aquele risco devia pagar.\n\nA conta (CAPM) usa três peças: juro sem risco (2%), prêmio do mercado (5%) e o beta. Justo = 2% + beta × 5%: beta 0,5 → 4,5%; beta 1 → 7%; beta 2 → 12%. No desenho vira uma linha: acima dela, entregou de verdade; abaixo, número bonito destruindo valor. A ideia por trás: o mercado só paga o risco que não dá pra diversificar.\n\nCuidados: um fator só; tamanho e valor também pagam prêmio; beta estimado carrega erro.\n\nAntes de celebrar um retorno: veio de habilidade — ou só de beta?\n\nNotas: valores ilustrativos. Conteúdo educativo, não é recomendação.\n\n#capm #trader #investimentos #mercadofinanceiro #deltax"))

# ── 18 · Cauda gorda (claro) ───────────────────────────────────────────────
grava(dict(id="trilha-18-caudas-gordas", visual="claro", tema="Cauda gorda", capa="o dia \"impossível\"|*aconteceu*.", capa_bloco=0,
 cta="salva esse vídeo e dimensiona pelo dia que \"não existe\".", falas=[
  F("o pior dia da bolsa americana *não podia existir*. segunda-feira, 19 de outubro de 1987: o S&P 500 derrete *20,5%* antes do sino final.",
    "O pior dia da bolsa americana não podia existir. Segunda-feira, dezenove de outubro de mil novecentos e oitenta e sete: o S&P quinhentos derrete vinte e meio por cento antes do sino final.", pausa=.4,
    bloco=dict(tipo="numero", rotulo="SEGUNDA-FEIRA · 19.10.1987", valor="−20,5%", sub="S&P 500 num único dia — o pior da história")),
  F("na sexta anterior, os modelos de risco juravam: um dia desses não cabia nem na *idade do universo*. na segunda, ele estava na tela.",
    "Na sexta anterior, os modelos de risco juravam: um dia desses não cabia nem na idade do universo. Na segunda, ele estava na tela.", pausa=.4,
    bloco=dict(tipo="regra", texto="pela conta clássica, 19.10.87 *não podia existir*", sub="e mesmo assim aconteceu")),
  F("o erro estava no *desenho*. empilha os dias do mercado: quase tudo cai no *miolo*, entre −1 e +1. as *pontas* — os tombos e as disparadas — são as *caudas*.",
    "O erro estava no desenho. Empilha os dias do mercado: quase tudo cai no miolo, entre menos um e mais um. As pontas — os tombos e as disparadas — são as caudas.",
    bloco=dict(tipo="curva", titulo="ONDE MORAM AS CAUDAS", x=["−8%", "−4%", "0", "+4%", "+8%"], eixo_x="as pontas do desenho são as caudas · desenho ilustrativo", unidade="",
      series=[dict(nome="DIAS DO MERCADO", y=[5, 15, 80, 15, 5], cor="ouro", rotulo_acima=True)])),
  F("a conta clássica desenha essas pontas *finas*: dia extremo, quase nunca. o mercado real tem as pontas *gordas* — o extremo vem com muito mais frequência. é a *cauda gorda*.",
    "A conta clássica desenha essas pontas finas: dia extremo, quase nunca. O mercado real tem as pontas gordas — o extremo vem com muito mais frequência. É a cauda gorda.",
    bloco=dict(tipo="curva", titulo="A CONTA CLÁSSICA × O MERCADO", x=["−8%", "−4%", "0", "+4%", "+8%"], eixo_x="nas pontas, o mercado fica acima da conta · desenho ilustrativo", unidade="",
      series=[dict(nome="CONTA CLÁSSICA", y=[0.2, 18, 88, 18, 0.2], cor="creme"), dict(nome="MERCADO DE VERDADE", y=[5, 15, 80, 15, 5], cor="ouro", rotulo_acima=True)])),
  F("em números: um tombo de *3 desvios* — uns 3% num ativo que anda 1 por dia — era pra vir 1 vez a cada *740* pregões. vem a cada *200*.",
    "Em números: um tombo de três desvios — uns três por cento num ativo que anda um por dia — era pra vir uma vez a cada setecentos e quarenta pregões. Vem a cada duzentos.",
    bloco=dict(tipo="barras", titulo="TOMBOS DE 3 DESVIOS A CADA 10 MIL PREGÕES", itens=[dict(rotulo="PELA CONTA CLÁSSICA", valor=13.5, texto="≈14"), dict(rotulo="NO MERCADO", valor=50, texto="≈50", destaque=True)])),
  F("em 87, quem confiou no desenho fino não teve segunda chance: o stop \"impossível\" estourou *no primeiro dia*. a cauda não negocia.",
    "Em oitenta e sete, quem confiou no desenho fino não teve segunda chance: o stop impossível estourou no primeiro dia. A cauda não negocia.", pausa=.5),
  F("então dimensiona pelo dia que *\"não existe\"*: se um tombo de 5 desvios te tira do jogo, a posição está *grande demais*.",
    "Então dimensiona pelo dia que não existe: se um tombo de cinco desvios te tira do jogo, a posição está grande demais.", pausa=.4,
    bloco=dict(tipo="regra", texto="dimensione pelo dia que *\"não existe\"*", sub="se 5 desvios te quebram, a posição está grande demais")),
  F("e a cauda não marca data — 87 não avisou na véspera. ela só garante: o extremo vem, e vem *mais* do que prometem.",
    "E a cauda não marca data — oitenta e sete não avisou na véspera. Ela só garante: o extremo vem, e vem mais do que prometem.",
    bloco=dict(tipo="passos", rotulo="O QUE ELA NÃO DIZ", itens=["não marca quando o dia extremo vem", "garante que ele vem mais do que a conta promete", "a média esconde o dia que decide o ano"])),
  F("o dia \"impossível\" acontece.", "O dia impossível acontece.",
    bloco=dict(tipo="tela", texto="o dia \"impossível\"|*acontece*.")),
  F("quantos *desvios* o mercado precisa andar pra te tirar do jogo? calcula os desvios do ativo e opera nas *regiões*.",
    "Quantos desvios o mercado precisa andar pra te tirar do jogo? Calcula os desvios do ativo e opera nas regiões.", pausa=1.0,
    bloco=dict(tipo="tela", fecho=True, texto="quantos *desvios*|te tiram|do jogo?")),
 ], post="O pior dia da bolsa americana não podia existir. 19 de outubro de 1987: o S&P 500 derrete 20,5% antes do sino — e na sexta anterior os modelos juravam que um dia assim não cabia nem na idade do universo.\n\nO erro estava no desenho. Os dias do mercado se empilham com quase tudo no miolo (−1% a +1%); as pontas — tombos e disparadas — são as caudas. A conta clássica desenha as pontas finas; o mercado real tem pontas gordas: um tombo de 3 desvios era pra vir 1 vez a cada 740 pregões e vem a cada ~200. Em 87, o stop \"impossível\" estourou no primeiro dia.\n\nDimensione pelo dia que \"não existe\": se 5 desvios te tiram do jogo, a posição está grande demais.\n\nQuantos desvios te tiram do jogo? Calcule os desvios do ativo e opere nas regiões.\n\nNotas: S&P 500 em 19/10/1987: −20,5% (NPR; Corporate Finance Institute). \"Idade do universo\" é aproximação didática da curva normal. Frequências de 3 desvios são ilustrativas. Conteúdo educativo, não é recomendação.\n\n#caudasgordas #gestaoderisco #trader #mercadofinanceiro #deltax"))
