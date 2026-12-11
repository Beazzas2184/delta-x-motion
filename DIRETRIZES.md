# Delta X · Diretrizes de Motion

Documento-base para produzir os vídeos de motion da Delta X (Reels 9:16). Reúne o que foi decidido e corrigido na produção de nov/2026. Serve tanto para pessoas quanto para a tarefa diária automática.

---

## 1. Regras que não se negociam

1. **A fórmula do delta não aparece.** Nunca dizer nem mostrar como o delta é calculado. O conteúdo fala em "calcule os desvios do ativo e opere nas regiões"; o cálculo é só no curso.
2. **Linguagem quantitativa.** Todo roteiro tem número: esperado, real, diferença, variação em %, pontos, minutos. Roteiro "vago" é reprovado.
3. **Número inventado é avisado.** Se o exemplo é ilustrativo, o vídeo e a legenda dizem "valores ilustrativos" ou "gráfico ilustrativo". Estudo citado leva autor, ano e fonte na tela.
4. **Nada de imitar site ou marca de terceiros.** Tela de "site" é sempre design próprio, sem logo nem nome de outra empresa.
5. **Nome simples do ativo** nos títulos de gráfico ("Dólar", "EUR/USD", "Juros 10 anos"), sem código de contrato.
6. **A voz manda no tempo.** Lettering, legendas e movimentos entram no instante da fala correspondente, nunca depois.
7. **Voz sempre na frente.** Voz cerca de 13 dB acima da música; a trilha abaixa quando há fala.
8. **Sem música comercial embutida.** Trilha autoral no arquivo, ou versão "sem música" para pôr a faixa pelo Instagram.
10. **Quatro idiomas, exemplos universais.** Todo vídeo sai em português, inglês, espanhol e árabe. Os exemplos não dependem do Brasil: títulos do governo, banco central, inflação, índices e pares de moedas globais. Nada de DI, Copom, IPCA, Ptax ou B3 como exemplo central.
9. **Atribuição honesta.** O que é do estudo é dito como do estudo; o que é leitura do Gustavo é dito como leitura dele.

---

## 2. Identidade visual

### Padrão escuro (principal)
| Uso | Cor |
|---|---|
| Fundo | `#090B0C` |
| Painel | `#0F1214` com borda `#303632` e filete dourado de 2 px no topo |
| Texto | `#FCFCF1` (creme) |
| Destaque | `#C2AF7A` (dourado) |
| Apoio | `#ABB2AB` |

Grão sutil sobre o fundo, brilho radial dourado muito leve, selo Delta X no canto superior esquerdo durante as cenas, assinatura animada da marca com o som da marca no final.

### Padrão claro (série "figura perfeita" e conceitos)
| Uso | Cor |
|---|---|
| Fundo | `#FFFFFF` |
| Texto | `#0A0B0C` |
| Destaque | `#C2AF7A` (preenchimentos) e `#8C7642` (texto e linhas sobre branco) |
| Apoio | `#6B7177` |
| Linhas | `#E2E0DA` |
| Stop / erro | `#D0453A` |

### Tipografia
- **Inter Tight** (títulos, legendas, lettering): peso 700–800, entrelinha apertada, letras bem juntas.
- **JetBrains Mono** (rótulos, etiquetas, números de apoio): caixa alta, espaçada.
- Destaque de palavra: **texto em dourado**, sem caixa, sem fundo e sem sublinhado atrás das palavras (nem nos títulos, nem nas telas cheias, nem na capa).

### Formato e margens
- 1080 × 1920, 30 fps.
- Conteúdo em **80% da largura** (108 px de respiro de cada lado). Gráfico pode ser em tela cheia quando for o protagonista.
- Zona segura: nada importante acima de 220 px nem abaixo de 1700 px. O essencial da capa cabe no recorte 4:5 central.
- Sem "migalhas" de navegação, **sem eyebrow** (nada de "MERCADO PELOS FUNDAMENTOS · PARTE N", "REGRA DE BOLSO", "EXEMPLO" ou qualquer rótulo pequeno acima do conteúdo), sem rodapé decorativo. O número da parte vai só na legenda do post.

---

## 3. Legendas e lettering

- Legenda palavra a palavra, em blocos curtos (até 4 palavras / ~22 caracteres), centralizada, 64 px, perto de y = 1500.
- Palavras-chave em dourado.
- A legenda só some em silêncio de verdade; nunca no meio de uma frase.
- Nunca separar número da unidade ("180 mil" fica junto).
- Cada vídeo é renderizado quatro vezes, uma por idioma (pt, en, es, ar), cada uma só com a sua língua. O árabe é da direita para a esquerda, com fonte própria (Cairo).
- Lettering em tela cheia (atos): 120–150 px, uma ideia por tela, entra junto com a fala e dura enquanto ela dura.

---

## 4. Áudio

- **Voz: a voz clonada do Gustavo Delomo, gerada localmente com o OmniVoice** (`voz/clonagem_local.py`, pesos no release `pesos-omnivoice` do repositório, referência em `voz/ref/`). A narração é em português, nos 3 vídeos do dia; inglês, espanhol e árabe saem só com legendas. Uma fala por vez, números por extenso no campo `voz`; o tempo de cada fala sai da própria montagem, sem transcrição. No spec: `voz_arquivo` + `tempos`, em `pt`. A voz clonada do Gustavo é usada somente nos vídeos da Delta X. A ElevenLabs (vozes "Gustavo Delomo" e "Apocalipse") deixou de ser usada na rotina em 09/12/2026. A voz-guia do kit só entra quando o OmniVoice falha, e isso é avisado na entrega.
- **Música: trilha fixa da marca**, gerada na ElevenLabs Music e guardada em `audio/trilha-delta-x.mp3`. Todos os vídeos usam a mesma faixa, cortada no tamanho do vídeo, sempre abaixo da voz.

- Voz tratada (compressão + normalização em −14 LUFS).
- Trilha autoral: piano em ostinato, cordas e batida seca; entra, sai e cresce nos eventos do vídeo.
- Efeitos discretos nos eventos (entrada de candle, etiqueta, virada de cena).
- Final: som da marca junto com a assinatura animada.
- Sempre exportar também a versão **sem música**.

---

## 5. Tipos de motion (moldes)

### M1 · Dois cenários ("Subiu forte. Mas o mercado aceitou?", "Saiu a notícia. Mas o preço se mexeu?")
Gancho em pergunta → um gráfico → cenário A → frase em tela cheia → cenário B → frase em tela cheia → os dois lado a lado → fecho → assinatura.
Elementos: cartão ou pílulas do dado (esperado, real, surpresa), contador de variação, câmera com aproximações e "socos".
Melhor para: notícia × preço, aceitação × rejeição, rompimento com e sem volume.

### M2 · Figura perfeita (série "só muda o gancho")
Fundo branco. Título no topo, painel do gráfico arredondado, anotações douradas, cartão de dado, stop em vermelho, o painel encolhe para uma grade 3×3, **lição fixa no final**:
"A maioria desiste depois das perdas. Trader de verdade se adapta, evolui e volta mais afiado."
Melhor para: figura gráfica que falha por causa de um evento (FED, dado, intervenção).

### Câmera nos moldes (pedido do Beasin, 11/12/2026; gramática da skill edicao-reels-cinematografica)
No molde `conceito`, a câmera é contínua e linear — nunca pára no meio do plano: cada bloco alterna zoom in e zoom out (~1,3%/s, teto 12%), com origem variada por bloco; as telas cheias levam movimento leve no mesmo padrão. No `cenarios`, continuam as aproximações e os "socos" do molde. Variar a estética entre os vídeos do dia; legendas, selo e aviso ficam fora da câmera.

### M3 · Conceito em 40 s (delta, volatilidade)
Define um conceito com dois exemplos numéricos e fecha com a frase da casa:
"O mercado é calculado." / "Não entender os fundamentos por trás do mercado custa caro."

### M4 · Estudos
Gancho → ficha do estudo (título, autores, ano e números reais do trabalho) → demonstração em gráfico → lettering → fecho.
Fonte na tela nas cenas que vêm do estudo.
Já roteirizados: dólar olha pra fora / juro olha pra dentro (com "o dado daqui chega pelo DI"); o rabo abana o cachorro; notícia ruim pesa mais; quando o Banco Central entra.

### M5 · Metáfora em 3D
Objeto 3D que encena a ideia (globo de pontos, cachorro com o rabo dourado). O 3D aparece só quando a fala pede, e leva etiquetas ("FUTURO", "À VISTA").

### M6 · Cortes de podcast e de aula
Vídeo original em tela larga, sem QR code nem marca-d'água, frase final sempre completa, frase de fecho centralizada.

### M7 · Evento
Tomadas reais com tratamento de cor de cinema, legendas por palavra, assinatura completa no final.

---

## 6. Estrutura de roteiro

### Regra nº 0 do roteiro: a voz é a do Gustavo, e o texto passa pelas skills
Todo roteiro e toda legenda nascem com as skills `copy-storytelling` (arco cena → virada → mecanismo, 3 ganchos antes de escolher 1) e `fala-natural` (varredura `python3 -I ~/.claude/skills/fala-natural/varredura.py` + passada de ouvido), seguindo o guia `voz/estilo-gustavo.md` — destilado dos roteiros aprovados do Gustavo Delomo. Roteiro que anuncia a própria estrutura ("Regra de bolso:", "Os limites:", "Cenário A:") ou que não tem nenhum "eu" do Gustavo e nenhuma imagem de mesa é reprovado antes do render. Profundidade no nível da referência: pelo menos uma história real ou um caso datado e verificável por vídeo, com fonte nas Notas da legenda. Cada vídeo se explica sozinho: o básico do conceito antes do caso, termo técnico traduzido em uma linha na primeira menção, nenhuma referência a outra parte da série sem reexplicar. CTA padrão: "Se você quer entender o mercado pelos fundamentos, segue o perfil" + "salva esse vídeo pra <ocasião concreta>". Todo vídeo é educativo pelos níveis de consciência do Eugene Schwartz: defina o nível do espectador antes de escrever, encontre-o no sintoma que ele vive, eleve um nível elucidando o conceito com exemplo prático, e feche com um ensinamento que agrega na rotina de quem trabalha com mercado.

### Macetes de reels (guia de copy do Beasin, 11/12/2026)
Mecânica de tempo por cima do arco cena → virada → mecanismo:
- **0–3 s · hook** que para o scroll: contraintuitivo, provocador ou promessa honesta de capacidade ("você vai entender X sem Y") — nunca de lucro.
- **3–10 s · identificação:** 1–2 frases de cena ou história que digam "eu conheço esse problema".
- **10–45 s · conteúdo:** 2–3 passos ou insights práticos, uma imagem concreta por afirmação na tela; linguagem direta ("vai", não "pode").
- **Moral em uma frase** antes do CTA; **45–60 s · CTA** único.
- **Contraste emocional na virada:** confiança abre na insegurança; benefício abre na dor de não tê-lo. Conflito → "foi aí que…" → transformação mostrada.
- **Sementes narrativas:** o CTA não pode ser a primeira vez que a ideia aparece; o vídeo inteiro planta as crenças que o sustentam.
- **CTA de palavra-chave** ("Comenta X que eu te mando Y", padrão "Manda MÉTODO no direct" do Gustavo) convive com o CTA de seguir o perfil: um por vídeo, nunca os dois empilhados.
- **Gatilhos só na versão honesta:** urgência com data real, prova social com número e fonte reais, autoridade com credencial verdadeira. Gatilho inventado é proibido.

### Checklist de reprovação do roteiro (obrigatório, fala a fala, antes de narrar)
Os erros abaixo passaram em 10–11/12/2026 mesmo com as regras escritas — por isso a conferência é um portão, não uma sugestão. Rode item por item, em cada fala de cada roteiro, antes da narração; reprovou, reescreve e roda de novo. Registre no resumo da entrega que o checklist rodou, vídeo por vídeo.
1. **Sigla ou termo sem tradução na mesma fala** (foi o "LTCM" solto): quem nunca ouviu falar do assunto entende esta fala sozinha? Vale também para instituições (FGV) e jargão (carry, spread) — e lembre que o vídeo sai em 4 idiomas.
2. **Frase que só prepara a próxima** (foi "A lógica existe."): "Tem lógica.", "Olha isso na vida real.", "No nosso exemplo:", "O que explica isso:". Corta; a transição é o próprio assunto novo ou um conectivo real ("só que", "aí", "e").
3. **Palavra fora do corpus do Gustavo** (foi "marola"): confira cada imagem, gíria e metáfora contra o `voz/estilo-gustavo.md`; na dúvida, a palavra seca.
4. **Gancho fora do público** (foi "Treze por cento." seco): ele para o scroll do trader de varejo no nível de consciência declarado — ou só de quem já é do nicho?
5. **Teste do Gustavo:** leia a fala em voz alta como se fosse ele. Se não dá pra imaginar ele dizendo, mude a estrutura da frase, não o sinônimo. Vale em especial para fragmento sem verbo que ninguém fala (foi o "Rotina pura."): na dúvida, frase inteira com verbo.
6. **Varredura mecânica E caça manual:** o `varredura.py` não pega tudo (não pegou "A lógica existe."); depois do script, cace à mão as famílias dos itens 1–3.

### Regra nº 1 do roteiro: quem nunca ouviu falar do assunto tem que entender
Os vídeos estavam corretos, mas pouco explicativos. Todo roteiro passa por este teste antes de produzir:
1. **Comece por uma pergunta concreta com número pequeno** ("um ativo anda 1% por dia; em 16 dias, quanto ele anda?"), não pela definição.
2. **Mostre o porquê antes da regra.** Primeiro um caso só, passo a passo, na tela (um caminho, um título, uma operação). Depois vários. Só então a regra.
3. **Uma ideia por vídeo.** Se precisar de um segundo conceito para explicar o primeiro, ele vira outro vídeo.
4. **Nenhum termo sem tradução.** Toda palavra técnica é dita em português comum na mesma frase em que aparece, ou não entra.
5. **De onde vem cada número.** Se a tela mostra "4%", a fala diz de onde saiu o 4 e a tela mostra a conta.
6. **O que aparece na tela é o que está sendo dito**, no mesmo instante. Nada de gráfico pronto enquanto a fala ainda está explicando a ideia.
7. **Respiro.** Pausa curta entre as falas e pausa maior depois das falas-chave (`respiro` e `pausa` no spec). Duração de 60 a 110 s é aceitável quando a explicação pede.
8. **Feche com a conta ou a pergunta que a pessoa leva para a operação**, em uma linha.
9. Código, quando houver, entra no fim, apresentado como "para quem programa", e nunca é necessário para entender o vídeo.

- 35 a 60 s. Frases curtas, tom de mesa de operação.
- **Gancho** em pergunta ou contradição nos 2 primeiros segundos.
- **Dois lados** do mesmo cenário (o que acontece se… / e se…).
- **Uma frase-lição** que cabe em tela cheia.
- **Fecho prático**: o que perguntar ou olhar antes de operar.
- **CTA**: "Salva esse vídeo para…".
- Entregar sempre o **roteiro cru** (só as falas, uma por linha).

---

## 7. Capas e legendas de post

- Capa 1080 × 1920: gancho como título, palavra-chave em dourado, um elemento do vídeo (gráfico ou números) e logo. Nada de foto esmaecida em dourado.
- Legenda: gancho, explicação em 3–5 linhas com os números, frase-lição, CTA, aviso de valores ilustrativos quando for o caso, hashtags (#dolar #mercadofinanceiro #trader #deltax…).

---

## 8. Rotina diária (08h)

**Entrega de cada dia: 3 vídeos.**
Os 3 vídeos saem narrados em português com a voz clonada do Gustavo (OmniVoice, local); inglês, espanhol e árabe saem só com legendas. Todos com legendas, trilha e efeitos. O roteiro cru em português continua indo junto.

**De onde vêm as ideias**
- Posts e vídeos de trading em alta no Instagram (coleta via Apify, em perfis e hashtags definidos). Servem de **inspiração de tema e gancho**; nunca copiar roteiro, arte ou vídeo de terceiros.
- Agenda econômica do dia (payroll, FOMC, Copom, IPCA, Ptax).
- Banco de cenários condicionais: "se o dado vier acima / abaixo", "se romper com / sem volume", "se o DI abrir / fechar", "se o BC entrar".

**Cada vídeo sai com**: arquivo com trilha, arquivo sem música, capa, legenda do post e roteiro cru.

**Conferência antes de entregar**
- Nenhuma das regras da seção 1 foi quebrada.
- Legenda não some no meio de frase; nada cortado nas bordas; nada sobreposto.
- Números do roteiro batem com os da tela.
- Tema não repete os últimos 14 dias.

**Semana de teste**: nos primeiros 7 dias os vídeos saem prontos direto; depois se ajustam os moldes com base no que foi aprovado e no que foi descartado.
