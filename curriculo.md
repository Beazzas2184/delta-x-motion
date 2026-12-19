# Série "Mercado pelos fundamentos" · currículo

Série numerada da Delta X: um conceito por vídeo, no molde `conceito`. A tarefa diária pega **o próximo item não marcado**, na ordem abaixo, e marca `[x]` com o número da parte e a data.

**Como modelar sem copiar.** A referência de formato é a série "Quantitative Finance from Scratch" do @quantfinancetogo (um conceito por vídeo, definição simples → exemplo com números → regra de bolso → limites → notas honestas). Daqui só vêm o formato e a escolha dos assuntos, que são conceitos públicos de finanças. Cada vídeo da Delta X tem roteiro escrito do zero, exemplos próprios e universais, visual próprio e fontes originais (livros, artigos, bancos centrais). Nunca traduzir, parafrasear ou reaproveitar roteiro, exemplo, código, arte ou legenda de outro perfil.

**Público e idiomas.** Os vídeos são publicados em português, inglês, espanhol e árabe. Por isso os exemplos são universais: nada de DI, Copom, IPCA, Ptax, NTN-B ou B3 como exemplo central. Use títulos do governo, banco central, inflação, índice de ações, pares de moedas (EUR/USD, por exemplo) e números ilustrativos que façam sentido em qualquer país.

**Estrutura de cada parte (8 a 12 falas, 45 a 90 s):** título → o que é, em uma frase → como se monta ou se mede → exemplo com números universais → o que muda quando o cenário muda → regra de bolso → o que ela não diz (limites) → frase em tela cheia → fecho prático → assinatura. A legenda do post termina com "Notas": o que é ilustrativo, o que é aproximação e as fontes.

## Bloco 1 · Juros
- [x] Parte 01 · Curva de juros — o que a curva mostra; normal × invertida. *(exemplo do kit, 02/12/2026)*
- [x] Parte 02 · Duration — por que título longo cai mais quando o juro sobe. *(02/12/2026, `specs/2026-12-02/parte-02-duration.json`)*
- [x] Parte 03 · Prêmio de prazo — por que o longo paga mais que a média esperada do curto. *(02/12/2026, `specs/2026-12-02/parte-03-premio-de-prazo.json`)*
- [x] Parte 04 · Juro real × nominal — taxa, inflação esperada e o que sobra. *(03/12/2026, `specs/2026-12-03/parte-04-juro-real.json`)*
- [x] Parte 05 · Spread de crédito — quanto uma empresa paga acima do título do governo e o que isso embute de risco. *(04/12/2026, `specs/2026-12-04/parte-05-spread-de-credito.json`)*
- [x] Parte 06 · Diferencial de juros — a diferença entre dois países e o que ela faz com a moeda. *(05/12/2026, `specs/2026-12-05/parte-06-diferencial-de-juros.json`)*

## Bloco 2 · Câmbio
- [x] Parte 07 · O que move uma moeda — juros, fluxo e risco. *(06/12/2026, `specs/2026-12-06/parte-07-o-que-move-uma-moeda.json`)*
- [x] Parte 08 · Carry trade — ganhar o diferencial de juros e o risco que vem junto. *(07/12/2026, `specs/2026-12-07/parte-08-carry-trade.json`)*
- [x] Parte 09 · Mercado à vista × futuro — onde o preço se forma. *(08/12/2026, `specs/2026-12-08/parte-09-a-vista-x-futuro.json`)*
- [x] Intervenção do banco central — por que funciona quando surpreende. *(Parte 10, 09/12/2026, `specs/2026-12-09/parte-10-intervencao-do-bc.json`)*
- [x] Moeda forte × moeda de risco — o que acontece quando o mercado busca proteção. *(Parte 11, 10/12/2026, `specs/2026-12-10/parte-11-moeda-forte-x-moeda-de-risco.json`)*

## Bloco 3 · Risco e estatística do preço
- [x] Volatilidade — o tamanho normal do movimento; diária × anual (raiz do tempo). *(Parte 12, 11/12/2026, `specs/2026-12-11/parte-12-volatilidade.json`)*
- [x] Passeio aleatório — por que o preço de curto prazo parece ruído. *(Parte 13, 12/12/2026, `specs/2026-12-12/parte-13-passeio-aleatorio.json`)*
- [x] Caudas gordas — por que o dia extremo acontece mais do que a curva normal prevê. *(Parte 14, 13/12/2026, `specs/2026-12-13/parte-14-caudas-gordas.json`)*
- [x] Agrupamento de volatilidade — dia agitado chama dia agitado. *(Parte 15, 14/12/2026, `specs/2026-12-14/parte-15-agrupamento-de-volatilidade.json`)*
- [x] Correlação — o que anda junto, e por que ela muda na crise. *(Parte 16, 15/12/2026, `specs/2026-12-15/parte-16-correlacao.json`)*
- [x] Drawdown — a queda desde o topo e por que recuperar exige mais do que perdeu. *(Parte 17, 16/12/2026, `specs/2026-12-16/parte-17-drawdown.json`)*
- [x] Arrasto da volatilidade — por que +10% e −10% não voltam ao mesmo lugar. *(Parte 18, 17/12/2026, `specs/2026-12-17/parte-18-arrasto-da-volatilidade.json`)*
- [x] Regimes de mercado — fases calmas e agitadas (cadeias de Markov, sem fórmula). *(Parte 19, 18/12/2026, `specs/2026-12-18/parte-19-regimes-de-mercado.json`)*

## Bloco 4 · Expectativa e precificação
- [x] Surpresa × esperado — por que o preço reage à diferença, não ao número. *(Parte 20, 19/12/2026, `specs/2026-12-19/parte-20-surpresa-x-esperado.json`)*
- [ ] Probabilidade implícita — o que os juros futuros "apostam" para a próxima reunião do banco central.
- [ ] Valor presente — por que dinheiro no futuro vale menos hoje.
- [ ] Hedge — o que é proteger uma posição e quanto custa.
- [ ] Opções em uma frase — direito sem obrigação; prêmio como preço do seguro.

## Regras da série
- A fórmula do delta da Delta X nunca aparece. "Volatilidade" e "desvios" podem ser explicados como conceito geral, sem dizer como o delta é calculado.
- Número real de mercado só entra se foi verificado na busca do dia, com fonte na legenda. Sem verificação, usar valores ilustrativos e avisar na tela.
- Quando o tema for moeda × juros, o conteúdo diz que os juros influenciam a moeda.
