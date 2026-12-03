# Lote 3 (português primeiro): retorno por risco, diversificação, Kelly, perdas em sequência, VaR, aporte único × mensal.
# Rodar: python3 specs/trilha/_lote3.py  (confere se a saída mostrada de cada código é a saída real)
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
    spec['falas'].append(dict(acao="cta", texto=spec.pop('cta'), voz=spec['falas'][-1].get('_', '') or None))
    spec['falas'][-1]['voz'] = spec['falas'][-1]['texto'][0].upper() + spec['falas'][-1]['texto'][1:]
    here.joinpath(spec['id'] + '.json').write_text(json.dumps(spec, ensure_ascii=False, indent=1)); print(spec['id'], len(spec['falas']), [f['bloco']['saida'] for f in spec['falas'] if f.get('bloco', {}).get('tipo') == 'codigo'])

grava(dict(id="trilha-09-retorno-por-risco", tema="Retorno por unidade de risco", capa="rende o dobro.|*é melhor?*", capa_bloco=2, cta="salva esse vídeo para fazer essa conta antes de comparar dois ativos.", falas=[
  F("o ativo A rendeu *10%* no ano. o ativo B rendeu *20%*. qual foi o melhor?", "O ativo A rendeu dez por cento no ano. O ativo B rendeu vinte por cento. Qual foi o melhor?", pausa=.3,
    bloco=dict(tipo="titulo", texto="A rendeu 10%.|B rendeu 20%.|*qual é melhor?*", sub="a pergunta que falta: quanto cada um balançou")),
  F("falta um dado: *quanto cada um balançou* para entregar isso.", "Falta um dado: quanto cada um balançou para entregar isso.", pausa=.4,
    bloco=dict(tipo="regra", texto="retorno sozinho não diz nada. falta o *risco*", sub="quanto o ativo oscilou no caminho")),
  F("o A oscilou *10%* no ano.", "O A oscilou dez por cento no ano.", sinal="a",
    bloco=dict(tipo="tabela", linhas=[dict(a="ativo A", b="rende 10%", c="oscila 10%", quando="a"), dict(a="ativo B", b="rende 20%", c="oscila 40%", quando="b")])),
  F("o B oscilou *40%*.", "O B oscilou quarenta por cento.", sinal="b", pausa=.5),
  F("divida o retorno pela oscilação. A: 10 por 10, dá *1*.", "Divida o retorno pela oscilação. A: dez por dez, dá um.", sinal="c",
    bloco=dict(tipo="tabela", linhas=[dict(a="ativo A", b="10 ÷ 10", c="1,0", quando="c"), dict(a="ativo B", b="20 ÷ 40", c="0,5", quando="d")])),
  F("B: 20 por 40, dá *0,5*.", "B: vinte por quarenta, dá zero vírgula cinco.", sinal="d", pausa=.5),
  F("para cada 1% de risco, o A entregou *o dobro* do B.", "Para cada um por cento de risco, o A entregou o dobro do B.", pausa=.4,
    bloco=dict(tipo="barras", titulo="retorno para cada 1% de oscilação", itens=[dict(rotulo="ativo A", valor=1.0, texto="1,0", destaque=True), dict(rotulo="ativo B", valor=0.5, texto="0,5")])),
  F("esse número tem nome: *índice de Sharpe*. na versão completa, desconta-se antes o juro sem risco.", "Esse número tem nome: índice de Sharpe. Na versão completa, desconta-se antes o juro sem risco.", pausa=.4,
    bloco=dict(tipo="regra", texto="retorno ÷ oscilação = *índice de Sharpe*", sub="na versão completa: (retorno − juro sem risco) ÷ oscilação")),
  F("para quem programa, a conta é *uma linha*.", "Para quem programa, a conta é uma linha.",
    bloco=COD("retorno_por_risco.py", ["for nome, ret, vol in (('A', 10, 10), ('B', 20, 40)):", "    print(nome, ret / vol)"], "saída · ativo e retorno por unidade de risco", [2])),
  F("cuidado: oscilação passada não garante a futura. e ela trata alta e queda como o *mesmo risco*.", "Cuidado: oscilação passada não garante a futura. E ela trata alta e queda como o mesmo risco.",
    bloco=dict(tipo="regra", texto="o passado *não garante* o futuro", sub="e a conta trata alta e queda como o mesmo risco")),
  F("não é quanto rendeu. é quanto rendeu pelo risco que correu.", "Não é quanto rendeu. É quanto rendeu pelo risco que correu.", bloco=dict(tipo="tela", texto="não é quanto rendeu.|*é quanto rendeu|pelo risco que correu.*")),
  F("antes de comparar dois ativos, divida o retorno de cada um pela oscilação.", "Antes de comparar dois ativos, divida o retorno de cada um pela oscilação.", bloco=dict(tipo="tela", fecho=True, texto="antes de comparar:|*retorno ÷ oscilação*|de cada um.")),
 ], post="O ativo A rendeu 10% no ano. O ativo B rendeu 20%. Qual foi o melhor?\n\nFalta um dado: quanto cada um balançou.\n→ A: rendeu 10%, oscilou 10% → 10 ÷ 10 = 1,0\n→ B: rendeu 20%, oscilou 40% → 20 ÷ 40 = 0,5\n\nPara cada 1% de risco, o A entregou o dobro do B. Esse número é o índice de Sharpe (na versão completa, desconta-se antes o juro sem risco).\n\nCuidado: oscilação passada não garante a futura, e a conta trata alta e queda como o mesmo risco.\n\nAntes de comparar dois ativos, divida o retorno de cada um pela oscilação.\n\nNotas: valores ilustrativos. Conteúdo educativo, não é recomendação.\n\n#sharpe #gestaoderisco #trader #mercadofinanceiro #deltax"))

grava(dict(id="trilha-11-diversificacao", tema="Diversificação", capa="4 ativos em vez de 1.|*o risco cai|quanto?*", capa_bloco=2, cta="salva esse vídeo para lembrar disso quando montar uma carteira.", falas=[
  F("um ativo oscila *20%* ao ano. se eu dividir o dinheiro em 4 ativos parecidos, quanto a carteira oscila?", "Um ativo oscila vinte por cento ao ano. Se eu dividir o dinheiro em quatro ativos parecidos, quanto a carteira oscila?", pausa=.3,
    bloco=dict(tipo="titulo", texto="1 ativo oscila 20%.|e 4 ativos|*juntos?*", sub="até onde espalhar o dinheiro reduz o risco")),
  F("se eles andarem de forma *independente*, a carteira oscila *10%*. metade.", "Se eles andarem de forma independente, a carteira oscila dez por cento. Metade.", pausa=.5,
    bloco=dict(tipo="numero", valor="10%", sub="com 4 ativos *independentes*, cada um oscilando 20%")),
  F("por quê? quando um cai, outro sobe, e parte do movimento se *cancela*. a conta é 20 dividido pela raiz de 4.", "Por quê? Quando um cai, outro sobe, e parte do movimento se cancela. A conta é vinte dividido pela raiz de quatro.", pausa=.4,
    bloco=dict(tipo="regra", texto="20% ÷ √4 = *10%*", sub="os movimentos de um cancelam parte dos movimentos do outro")),
  F("com 16 ativos, *5%*. com 100, *2%*.", "Com dezesseis ativos, cinco por cento. Com cem, dois por cento.", pausa=.5,
    bloco=dict(tipo="barras", titulo="oscilação da carteira · ativos independentes", itens=[dict(rotulo="1 ativo", valor=20, texto="20%"), dict(rotulo="4", valor=10, texto="10%"), dict(rotulo="16", valor=5, texto="5%"), dict(rotulo="100", valor=2, texto="2%", destaque=True)])),
  F("só que no mercado real os ativos *não são independentes*. em dia ruim, quase tudo cai junto.", "Só que no mercado real os ativos não são independentes. Em dia ruim, quase tudo cai junto.", pausa=.4,
    bloco=dict(tipo="regra", texto="no mercado real, os ativos *andam juntos*", sub="em dia ruim, quase tudo cai ao mesmo tempo")),
  F("com um pouco de movimento em comum, o risco para de cair: 4 ativos, *14%*. 16 ativos, *12%*. 100 ativos, *11%*.", "Com um pouco de movimento em comum, o risco para de cair. Quatro ativos, catorze por cento. Dezesseis ativos, doze por cento. Cem ativos, onze por cento.", pausa=.5,
    bloco=dict(tipo="barras", titulo="oscilação da carteira · ativos que andam um pouco juntos", itens=[dict(rotulo="1 ativo", valor=20, texto="20%"), dict(rotulo="4", valor=13.8, texto="13,8%"), dict(rotulo="16", valor=11.7, texto="11,7%"), dict(rotulo="100", valor=11.1, texto="11,1%", destaque=True)])),
  F("existe um *piso*. a parte do risco que é do mercado inteiro não some, por mais ativos que você tenha.", "Existe um piso. A parte do risco que é do mercado inteiro não some, por mais ativos que você tenha.", pausa=.4,
    bloco=dict(tipo="regra", texto="diversificar tira o risco *de cada ativo*, não o do mercado", sub="depois de algumas dezenas de ativos, o ganho é quase zero")),
  F("para quem programa, a conta cabe em *3 linhas*.", "Para quem programa, a conta cabe em três linhas.",
    bloco=COD("diversificacao.py", ["vol, junto = 20, 0.3   # 0.3 = quanto andam juntos", "for n in (1, 4, 16, 100):", "    print(n, round(vol * (junto + (1 - junto) / n) ** 0.5, 1))"], "saída · nº de ativos e oscilação da carteira, em %", [3])),
  F("cuidado: na crise, os ativos passam a andar *mais* juntos. a proteção diminui justo quando você mais precisa.", "Cuidado: na crise, os ativos passam a andar mais juntos. A proteção diminui justo quando você mais precisa.",
    bloco=dict(tipo="regra", texto="na crise, tudo anda *mais junto*", sub="a proteção diminui quando você mais precisa dela")),
  F("espalhar o dinheiro reduz o risco. mas só até o piso.", "Espalhar o dinheiro reduz o risco. Mas só até o piso.", bloco=dict(tipo="tela", texto="espalhar o dinheiro|reduz o risco.|*mas só até o piso.*")),
  F("antes de somar mais um ativo, pergunte: ele anda diferente dos que eu já tenho?", "Antes de somar mais um ativo, pergunte: ele anda diferente dos que eu já tenho?", bloco=dict(tipo="tela", fecho=True, texto="antes de somar|mais um ativo:|*ele anda diferente|dos que eu já tenho?*")),
 ], post="Um ativo oscila 20% ao ano. Dividindo o dinheiro em 4 ativos parecidos, quanto a carteira oscila?\n\nSe eles forem independentes: 10%. A conta é 20% ÷ √4. Com 16 ativos, 5%; com 100, 2%.\n\nSó que no mercado real os ativos andam juntos. Com um pouco de movimento em comum, o risco para de cair:\n→ 4 ativos: 13,8%\n→ 16 ativos: 11,7%\n→ 100 ativos: 11,1%\n\nExiste um piso: diversificar tira o risco de cada ativo, não o do mercado inteiro. E na crise tudo passa a andar mais junto.\n\nAntes de somar mais um ativo, pergunte: ele anda diferente dos que eu já tenho?\n\nNotas: valores ilustrativos; ativos com a mesma oscilação e o mesmo grau de movimento em comum. Conteúdo educativo, não é recomendação.\n\n#diversificacao #carteira #gestaoderisco #mercadofinanceiro #deltax"))

grava(dict(id="trilha-16-quanto-arriscar", tema="Quanto arriscar (critério de Kelly)", capa="60% a seu favor.|*quanto apostar?*", capa_bloco=4, cta="salva esse vídeo para rever antes de definir o tamanho da posição.", falas=[
  F("uma aposta com *60% de chance* a seu favor, pagando 1 para 1. quanto do seu dinheiro você coloca em cada rodada?", "Uma aposta com sessenta por cento de chance a seu favor, pagando um para um. Quanto do seu dinheiro você coloca em cada rodada?", pausa=.3,
    bloco=dict(tipo="titulo", texto="60% a seu favor.|*quanto apostar|em cada rodada?*", sub="ter vantagem não basta: o tamanho da aposta decide")),
  F("tudo? na primeira derrota, e ela vem em 4 de cada 10 rodadas, *acabou*.", "Tudo? Na primeira derrota, e ela vem em quatro de cada dez rodadas, acabou.", pausa=.5,
    bloco=dict(tipo="regra", texto="apostar tudo: a primeira derrota *zera a conta*", sub="e ela acontece em 4 de cada 10 rodadas")),
  F("então quanto? existe uma conta. chance de ganhar menos chance de perder: 60 menos 40. *20%*.", "Então quanto? Existe uma conta. Chance de ganhar, menos chance de perder: sessenta menos quarenta. Vinte por cento.", pausa=.5,
    bloco=dict(tipo="numero", valor="20%", sub="60% − 40% · a fração que faz o dinheiro *crescer mais rápido*")),
  F("veja o que acontece com cada tamanho depois de *100 rodadas*, no caso típico.", "Veja o que acontece com cada tamanho depois de cem rodadas, no caso típico.", sinal="t0",
    bloco=dict(tipo="tabela", linhas=[dict(a="aposta 10%", b="100 rodadas", c="4,5×", quando="t1"), dict(a="aposta 20%", b="100 rodadas", c="7,5×", quando="t2"), dict(a="aposta 40%", b="100 rodadas", c="0,8×", quando="t3"), dict(a="aposta 60%", b="100 rodadas", c="≈ 0", quando="t4")])),
  F("apostando 10% por rodada, o dinheiro multiplica por *4,5*.", "Apostando dez por cento por rodada, o dinheiro multiplica por quatro e meio.", sinal="t1"),
  F("com 20%, por *7,5*. é o máximo.", "Com vinte por cento, por sete e meio. É o máximo.", sinal="t2"),
  F("com 40%, você termina com *menos* do que começou. mesmo com a vantagem a seu favor.", "Com quarenta por cento, você termina com menos do que começou. Mesmo com a vantagem a seu favor.", sinal="t3", pausa=.4),
  F("com 60%, sobra *quase nada*.", "Com sessenta por cento, sobra quase nada.", sinal="t4", pausa=.5),
  F("passar do ponto é pior do que ficar abaixo dele. a perda grande custa mais do que o ganho grande devolve.", "Passar do ponto é pior do que ficar abaixo dele. A perda grande custa mais do que o ganho grande devolve.", pausa=.4,
    bloco=dict(tipo="regra", texto="arriscar demais *destrói* uma vantagem real", sub="abaixo do ponto você cresce devagar; acima, você encolhe")),
  F("para quem programa, a conta cabe em *4 linhas*.", "Para quem programa, a conta cabe em quatro linhas.",
    bloco=COD("quanto_arriscar.py", ["from math import log, exp", "for f in (0.1, 0.2, 0.4, 0.6):", "    g = 0.6*log(1 + f) + 0.4*log(1 - f)", "    print(f, round(exp(100 * g), 1))"], "saída · fração apostada e multiplicação típica em 100 rodadas", [3])),
  F("cuidado: a conta supõe que você *conhece* a sua chance. na prática ela é estimada, e quem opera costuma usar só uma parte da fração.", "Cuidado: a conta supõe que você conhece a sua chance. Na prática ela é estimada, e quem opera costuma usar só uma parte da fração.",
    bloco=dict(tipo="regra", texto="a sua chance real é *estimada*, não conhecida", sub="por isso se usa só uma parte da fração calculada")),
  F("ter vantagem não basta. o tamanho da aposta decide quem sobrevive.", "Ter vantagem não basta. O tamanho da aposta decide quem sobrevive.", bloco=dict(tipo="tela", texto="ter vantagem|não basta.|*o tamanho da aposta|decide quem sobrevive.*")),
  F("antes de entrar, defina quanto da conta está em risco. e não passe do ponto.", "Antes de entrar, defina quanto da conta está em risco. E não passe do ponto.", bloco=dict(tipo="tela", fecho=True, texto="antes de entrar:|*quanto da conta|está em risco?*")),
 ], post="Uma aposta com 60% de chance a seu favor, pagando 1 para 1. Quanto do seu dinheiro você coloca em cada rodada?\n\nTudo? A primeira derrota zera a conta.\n\nExiste uma conta (critério de Kelly): chance de ganhar − chance de perder = 60% − 40% = 20%.\n\nResultado típico depois de 100 rodadas:\n→ apostando 10%: 4,5×\n→ apostando 20%: 7,5× (o máximo)\n→ apostando 40%: 0,8× (menos do que começou)\n→ apostando 60%: quase zero\n\nArriscar demais destrói uma vantagem real. E como a chance verdadeira é só estimada, quem opera costuma usar apenas uma parte da fração.\n\nNotas: valores ilustrativos; resultado típico (mediana) de apostas independentes. Conteúdo educativo, não é recomendação.\n\n#gestaoderisco #kelly #trader #mercadofinanceiro #deltax"))

grava(dict(id="trilha-17-perdas-em-sequencia", tema="Perdas em sequência", capa="7 perdas seguidas.|*isso é azar|ou é normal?*", capa_bloco=3, cta="salva esse vídeo para rever antes de aumentar o risco por operação.", falas=[
  F("uma estratégia acerta *metade* das operações. em 100 operações, qual a chance de vir uma sequência de 7 perdas seguidas?", "Uma estratégia acerta metade das operações. Em cem operações, qual a chance de vir uma sequência de sete perdas seguidas?", pausa=.3,
    bloco=dict(tipo="titulo", texto="7 perdas seguidas|em 100 operações.|*qual a chance?*", sub="a sequência ruim que todo mundo acha que não vai acontecer")),
  F("quase *1 em 3*.", "Quase uma em três.", pausa=.5, bloco=dict(tipo="numero", valor="32%", sub="chance de pelo menos *7 perdas seguidas* em 100 operações")),
  F("sequência ruim não é sinal de que a estratégia quebrou. ela faz parte da *conta*.", "Sequência ruim não é sinal de que a estratégia quebrou. Ela faz parte da conta.", pausa=.4,
    bloco=dict(tipo="barras", titulo="chance de ver a sequência em 100 operações · acerto de 50%", itens=[dict(rotulo="5 seguidas", valor=81, texto="81%"), dict(rotulo="6", valor=55, texto="55%"), dict(rotulo="7", valor=32, texto="32%", destaque=True), dict(rotulo="8", valor=17, texto="17%"), dict(rotulo="10", valor=4, texto="4%")])),
  F("5 perdas seguidas: *81%*. 6: *55%*. 8: *17%*. até 10 seguidas acontece em 4 de cada 100 vezes.", "Cinco perdas seguidas: oitenta e um por cento. Seis: cinquenta e cinco. Oito: dezessete. Até dez seguidas acontece em quatro de cada cem vezes.", pausa=.5),
  F("agora a pergunta que importa: quanto da conta você arrisca em *cada operação*?", "Agora a pergunta que importa: quanto da conta você arrisca em cada operação?", pausa=.4,
    bloco=dict(tipo="regra", texto="a sequência vem. a pergunta é *quanto ela leva*", sub="depende de quanto da conta está em risco em cada operação")),
  F("arriscando *10%* por operação, 7 perdas seguidas levam *metade* da conta.", "Arriscando dez por cento por operação, sete perdas seguidas levam metade da conta.", sinal="r1",
    bloco=dict(tipo="tabela", linhas=[dict(a="risco 10%", b="7 perdas", c="−52%", quando="r1"), dict(a="risco 2%", b="7 perdas", c="−13%", quando="r2"), dict(a="risco 1%", b="7 perdas", c="−7%", quando="r3")])),
  F("arriscando *2%*, levam 13%.", "Arriscando dois por cento, levam treze por cento.", sinal="r2"),
  F("arriscando *1%*, levam 7%.", "Arriscando um por cento, levam sete por cento.", sinal="r3", pausa=.5),
  F("a mesma sequência, a mesma estratégia. o que muda é se você *continua no jogo* depois dela.", "A mesma sequência, a mesma estratégia. O que muda é se você continua no jogo depois dela.", pausa=.4,
    bloco=dict(tipo="regra", texto="o tamanho do risco decide se você *continua no jogo*", sub="para perder metade arriscando 1%, são 69 perdas seguidas")),
  F("para quem programa, a conta é *uma linha*.", "Para quem programa, a conta é uma linha.",
    bloco=COD("sete_perdas.py", ["for risco in (0.10, 0.02, 0.01):", "    print(risco, round(100 * ((1 - risco)**7 - 1)))"], "saída · risco por operação e resultado de 7 perdas, em %", [2])),
  F("cuidado: a conta supõe operações independentes. depois de perder, muita gente *aumenta a mão* para recuperar, e aí a sequência pesa mais.", "Cuidado: a conta supõe operações independentes. Depois de perder, muita gente aumenta a mão para recuperar, e aí a sequência pesa mais.",
    bloco=dict(tipo="regra", texto="aumentar a mão para recuperar *piora* a sequência", sub="a conta só vale com o mesmo risco em todas as operações")),
  F("a sequência ruim vai chegar. decida antes quanto ela pode levar.", "A sequência ruim vai chegar. Decida antes quanto ela pode levar.", bloco=dict(tipo="tela", texto="a sequência ruim|vai chegar.|*decida antes|quanto ela pode levar.*")),
  F("antes de operar, faça a conta: se eu perder 7 seguidas, quanto sobra?", "Antes de operar, faça a conta: se eu perder sete seguidas, quanto sobra?", bloco=dict(tipo="tela", fecho=True, texto="antes de operar:|*se eu perder|7 seguidas,|quanto sobra?*")),
 ], post="Uma estratégia acerta metade das operações. Em 100 operações, qual a chance de vir uma sequência de 7 perdas seguidas?\n\nQuase 1 em 3 (32%).\n\nChance de ver a sequência em 100 operações, com acerto de 50%:\n→ 5 seguidas: 81%\n→ 6 seguidas: 55%\n→ 7 seguidas: 32%\n→ 8 seguidas: 17%\n→ 10 seguidas: 4%\n\nA sequência vem. A pergunta é quanto ela leva:\n→ arriscando 10% por operação, 7 perdas levam 52% da conta\n→ arriscando 2%, levam 13%\n→ arriscando 1%, levam 7%\n\nAntes de operar: se eu perder 7 seguidas, quanto sobra?\n\nNotas: probabilidades estimadas por simulação (200 mil séries de 100 operações independentes); valores ilustrativos. Conteúdo educativo, não é recomendação.\n\n#gestaoderisco #trader #drawdown #mercadofinanceiro #deltax"))

grava(dict(id="trilha-19-var", tema="VaR · o número do dia ruim", capa="qual é o seu|*dia ruim?*", capa_bloco=3, cta="salva esse vídeo para fazer essa conta com a sua carteira.", falas=[
  F("você tem *100 mil* investidos. quanto você pode perder em um dia ruim?", "Você tem cem mil investidos. Quanto você pode perder em um dia ruim?", pausa=.3,
    bloco=dict(tipo="titulo", texto="100 mil investidos.|*quanto dá para|perder em um dia?*", sub="o número que bancos e fundos calculam todos os dias")),
  F("\"depende\" não é resposta. o mercado usa um número para isso: o *VaR*, valor em risco.", "Depende não é resposta. O mercado usa um número para isso: o VaR, valor em risco.", pausa=.4,
    bloco=dict(tipo="regra", texto="VaR: a perda que só é superada em *poucos dias*", sub="valor em risco, do inglês value at risk")),
  F("se a carteira oscila *1% por dia*, em 95 de cada 100 dias a perda fica abaixo de *1,65%*.", "Se a carteira oscila um por cento por dia, em noventa e cinco de cada cem dias a perda fica abaixo de um vírgula sessenta e cinco por cento.", sinal="v1", pausa=.4,
    bloco=dict(tipo="tabela", linhas=[dict(a="95 de 100 dias", b="1,645 × 1%", c="1.645", quando="v1"), dict(a="99 de 100 dias", b="2,326 × 1%", c="2.326", quando="v2")])),
  F("em dinheiro: *1.645*. esse é o VaR de 95%.", "Em dinheiro: mil seiscentos e quarenta e cinco. Esse é o VaR de noventa e cinco por cento.", pausa=.5),
  F("quer mais segurança? em 99 de cada 100 dias, a perda fica abaixo de *2.326*.", "Quer mais segurança? Em noventa e nove de cada cem dias, a perda fica abaixo de dois mil trezentos e vinte e seis.", sinal="v2", pausa=.5),
  F("leia ao contrário: em *1 de cada 20 dias*, perto de uma vez por mês, você perde *mais* que 1.645.", "Leia ao contrário: em um de cada vinte dias, perto de uma vez por mês, você perde mais que mil seiscentos e quarenta e cinco.", pausa=.4,
    bloco=dict(tipo="numero", valor="1 em 20", sub="dias em que a perda *passa* do VaR de 95%")),
  F("de onde vêm o 1,65 e o 2,33? da curva normal: são as distâncias que deixam 5% e 1% dos dias de fora.", "De onde vêm o um vírgula sessenta e cinco e o dois vírgula trinta e três? Da curva normal: são as distâncias que deixam cinco por cento e um por cento dos dias de fora.", pausa=.4,
    bloco=dict(tipo="regra", texto="1,65 e 2,33 vêm da *curva normal*", sub="distâncias que deixam 5% e 1% dos dias de fora")),
  F("para quem programa, a conta cabe em *3 linhas*.", "Para quem programa, a conta cabe em três linhas.",
    bloco=COD("var.py", ["from statistics import NormalDist", "for conf in (0.95, 0.99):", "    print(conf, round(100000 * 0.01 * NormalDist().inv_cdf(conf)))"], "saída · confiança e VaR de 1 dia", [3])),
  F("cuidado: o VaR diz onde começa o dia ruim. *não diz o tamanho dele*. e no mercado real o extremo acontece mais do que a curva normal prevê.", "Cuidado: o VaR diz onde começa o dia ruim. Não diz o tamanho dele. E no mercado real o extremo acontece mais do que a curva normal prevê.",
    bloco=dict(tipo="regra", texto="o VaR diz onde o dia ruim começa, *não o tamanho dele*", sub="e o extremo acontece mais do que a curva normal prevê")),
  F("o VaR não é a sua perda máxima. é a porta de entrada do dia ruim.", "O VaR não é a sua perda máxima. É a porta de entrada do dia ruim.", bloco=dict(tipo="tela", texto="o VaR não é a|sua perda máxima.|*é a porta de entrada|do dia ruim.*")),
  F("antes de montar a posição, calcule: quanto eu perco num dia que acontece uma vez por mês?", "Antes de montar a posição, calcule: quanto eu perco num dia que acontece uma vez por mês?", bloco=dict(tipo="tela", fecho=True, texto="antes de montar a posição:|*quanto eu perco no dia|que vem uma vez por mês?*")),
 ], post="Você tem 100 mil investidos. Quanto pode perder em um dia ruim?\n\nO mercado usa um número para isso: o VaR (valor em risco), a perda que só é superada em poucos dias.\n\nSe a carteira oscila 1% por dia:\n→ em 95 de cada 100 dias, a perda fica abaixo de 1,65% = 1.645\n→ em 99 de cada 100 dias, abaixo de 2,33% = 2.326\n\nLendo ao contrário: em 1 de cada 20 dias, perto de uma vez por mês, você perde mais que 1.645.\n\nCuidado: o VaR diz onde o dia ruim começa, não o tamanho dele. E no mercado real o extremo acontece mais do que a curva normal prevê.\n\nNotas: VaR paramétrico de 1 dia, supondo curva normal; valores ilustrativos. Conteúdo educativo, não é recomendação.\n\n#var #gestaoderisco #trader #mercadofinanceiro #deltax"))

grava(dict(id="trilha-23-de-uma-vez-ou-aos-poucos", tema="De uma vez ou aos poucos", capa="12 mil para investir.|*de uma vez|ou aos poucos?*", capa_bloco=2, cta="salva esse vídeo para decidir com a conta na mão.", falas=[
  F("tenho *12 mil* para investir. coloco tudo hoje, ou *mil por mês* durante um ano?", "Tenho doze mil para investir. Coloco tudo hoje, ou mil por mês durante um ano?", pausa=.3,
    bloco=dict(tipo="titulo", texto="12 mil para investir.|*tudo hoje ou|mil por mês?*", sub="o que a conta diz, nos dois cenários")),
  F("depende do que o mercado fizer. então faça a conta nos *dois cenários*.", "Depende do que o mercado fizer. Então faça a conta nos dois cenários.", pausa=.4,
    bloco=dict(tipo="regra", texto="ninguém sabe o cenário. *calcule os dois*", sub="mercado sobe 10% no ano × mercado cai 10% no ano")),
  F("se o mercado *sobe 10%* no ano: tudo de uma vez termina em *13.200*. aos poucos, em *12.641*.", "Se o mercado sobe dez por cento no ano: tudo de uma vez termina em treze mil e duzentos. Aos poucos, em doze mil seiscentos e quarenta e um.", sinal="s1", pausa=.4,
    bloco=dict(tipo="tabela", linhas=[dict(a="de uma vez", b="mercado +10%", c="13.200", quando="s1"), dict(a="aos poucos", b="mercado +10%", c="12.641", quando="s1"), dict(a="de uma vez", b="mercado −10%", c="10.800", quando="s2"), dict(a="aos poucos", b="mercado −10%", c="11.340", quando="s2")])),
  F("se o mercado *cai 10%*: de uma vez termina em *10.800*. aos poucos, em *11.340*.", "Se o mercado cai dez por cento: de uma vez termina em dez mil e oitocentos. Aos poucos, em onze mil trezentos e quarenta.", sinal="s2", pausa=.5),
  F("por quê? aos poucos, parte do dinheiro fica *parada* esperando. se sobe, ela perde a alta. se cai, ela escapa da queda.", "Por quê? Aos poucos, parte do dinheiro fica parada esperando. Se sobe, ela perde a alta. Se cai, ela escapa da queda.", pausa=.4,
    bloco=dict(tipo="regra", texto="aos poucos = parte do dinheiro *parada* esperando", sub="na alta ela perde o ganho; na queda ela escapa da perda")),
  F("então aos poucos você ganha *menos na alta* e perde *menos na queda*. não é mais retorno. é menos oscilação.", "Então aos poucos você ganha menos na alta e perde menos na queda. Não é mais retorno. É menos oscilação.", pausa=.5,
    bloco=dict(tipo="barras", titulo="diferença entre o melhor e o pior cenário", itens=[dict(rotulo="de uma vez", valor=2400, texto="2.400"), dict(rotulo="aos poucos", valor=1301, texto="1.301", destaque=True)])),
  F("para quem programa, a conta cabe em *4 linhas*.", "Para quem programa, a conta cabe em quatro linhas.",
    bloco=COD("de_uma_vez.py", ["for ano in (0.10, -0.10):", "    m = (1 + ano) ** (1/12)", "    aos_poucos = sum(1000 * m**(12 - k) for k in range(12))", "    print(ano, round(12000 * (1 + ano)), round(aos_poucos))"], "saída · mercado no ano, de uma vez, aos poucos", [3])),
  F("cuidado: a conta ignora o juro que o dinheiro parado renderia, e supõe um mercado que anda em linha reta. no caminho real, a ordem das altas e quedas muda o resultado.", "Cuidado: a conta ignora o juro que o dinheiro parado renderia, e supõe um mercado que anda em linha reta. No caminho real, a ordem das altas e quedas muda o resultado.",
    bloco=dict(tipo="regra", texto="a ordem das altas e quedas *muda o resultado*", sub="a conta supõe caminho em linha reta e dinheiro parado sem render")),
  F("entrar aos poucos não aumenta o retorno. diminui o arrependimento.", "Entrar aos poucos não aumenta o retorno. Diminui o arrependimento.", bloco=dict(tipo="tela", texto="entrar aos poucos|não aumenta o retorno.|*diminui o|arrependimento.*")),
  F("antes de decidir, pergunte: o que me custa mais, perder a alta ou pegar a queda inteira?", "Antes de decidir, pergunte: o que me custa mais, perder a alta, ou pegar a queda inteira?", bloco=dict(tipo="tela", fecho=True, texto="o que custa mais?|*perder a alta|ou pegar a queda|inteira?*")),
 ], post="Você tem 12 mil para investir. Tudo hoje ou mil por mês durante um ano?\n\nNinguém sabe o cenário. Calcule os dois:\n\nMercado sobe 10% no ano:\n→ de uma vez: 13.200\n→ aos poucos: 12.641\n\nMercado cai 10% no ano:\n→ de uma vez: 10.800\n→ aos poucos: 11.340\n\nAos poucos, parte do dinheiro fica parada esperando: perde a alta, mas escapa da queda. Não é mais retorno, é menos oscilação.\n\nAntes de decidir: o que me custa mais, perder a alta ou pegar a queda inteira?\n\nNotas: valores ilustrativos; mercado em linha reta e dinheiro parado sem render, por simplicidade. Conteúdo educativo, não é recomendação.\n\n#investimentos #aportes #mercadofinanceiro #trader #deltax"))
