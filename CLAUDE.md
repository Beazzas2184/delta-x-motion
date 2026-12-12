# Rotina diária · 3 motions da Delta X

Você está numa execução agendada, sem ninguém acompanhando. Siga na ordem e não faça perguntas: decida, registre a decisão no resumo final e entregue.

**Se o prompt da tarefa agendada divergir deste documento, vale este documento.** (Atualizado em 09/12/2026 pelo Beasin: a narração passa a ser local, com o OmniVoice e a voz clonada do Gustavo, só em português; a ElevenLabs sai da rotina — ver seções 3 e 4. Atualizado em 10/12/2026 pelo Beasin: todo roteiro e toda legenda passam pelas skills `copy-storytelling` e `fala-natural` e pelo guia `voz/estilo-gustavo.md` — ver seção 3.)

## 1. Preparar
1. Localize o kit: repositório `Beazzas2184/delta-x-motion` (anexe com acesso de escrita e clone). Só se o repositório falhar, use a reserva dos arquivos do projeto: descompacte `kit-motion.zip` e `kit-motion-marca.zip` na mesma pasta e rode `python3 audio/sfx.py` para recriar os efeitos sonoros.
2. Leia `DIRETRIZES.md` inteiro. As regras da seção 1 não têm exceção.
3. Leia `curriculo.md`, `banco-de-cenarios.md`, `fontes.md` e o `historico.md` (temas já usados).
4. Instale as dependências do `LEIA-ME.md`.

## 2. Buscar ideias (no máximo 10 minutos)
1. **Instagram via Apify**: se houver uma ferramenta de Actor de Instagram disponível (perfil, hashtag ou reels), rode para os perfis e hashtags de `fontes.md` e pegue os posts de trading com mais engajamento dos últimos 7 dias. Se só houver o navegador da Apify (rag-web-browser), use-o para buscar o que está em alta em trading no Instagram. Se nada funcionar, siga sem isso e diga no resumo.
2. **Agenda do dia**: busque na web os dados e eventos econômicos de hoje e de amanhã (EUA e Brasil).
3. **Banco de cenários**: escolha entre os itens ainda não usados.

O que vem do Instagram é inspiração de tema e gancho. Nunca copie roteiro, texto, arte ou vídeo de outro perfil.

## 3. Escolher 3 temas
- **Vídeo 1, molde `conceito`:** a próxima parte da série "Mercado pelos fundamentos", na ordem do `curriculo.md`. Roteiro escrito do zero.
- **Vídeo 2, molde `conceito`:** um conceito curto ligado ao que está em alta nas fontes do Instagram ou à agenda do dia (fora da numeração da série).
- **Vídeo 3, molde `cenarios`:** um cenário condicional do `banco-de-cenarios.md`.
- **Narração local (OmniVoice) com a voz clonada do Gustavo Delomo, em português, nos 3 vídeos** (seção 4). Inglês, espanhol e árabe saem só com legendas. A ElevenLabs e a voz "Apocalipse" não entram mais na rotina. Legendas continuam em todos.
- **Exemplos universais.** Os vídeos são postados em português, inglês, espanhol e árabe: use títulos do governo, banco central, inflação, índices e pares de moedas globais, com valores ilustrativos. Nada de DI, Copom, IPCA, Ptax ou B3 como exemplo central.
- Nenhum repete tema dos últimos 14 dias do `historico.md`.
- Todo vídeo tem números, uma frase-lição e um fecho prático.
- **Skills obrigatórias em toda produção: `copy-storytelling` e `fala-natural`.** Antes de escrever qualquer roteiro ou legenda, carregue as duas skills (Skill tool) e leia `voz/estilo-gustavo.md`, o guia destilado dos roteiros aprovados do Gustavo. O roteiro nasce no arco cena → virada → mecanismo (3 ganchos escritos, 1 escolhido), na voz do Gustavo (primeira pessoa presente, frase seca, régua da mesa). Depois de escrito, rode `python3 -I ~/.claude/skills/fala-natural/varredura.py` no texto de voz em português e corrija tudo o que marcar, e faça a passada de ouvido. Roteiro que anuncia a própria estrutura ("Regra de bolso:", "Os limites:", "Cenário A:", "Um exemplo, ilustrativo:") é reprovado antes do render.
- **Profundidade no nível da referência.** Além do exemplo ilustrativo, todo vídeo tem pelo menos uma história real ou um caso datado e verificável (dia, ativo, movimento — fonte nas Notas da legenda, como o @quantfinancetogo faz). O porquê aparece passo a passo antes da regra; a conta aparece na tela. Vídeo que só define o conceito e entrega uma regra de bolso está raso: reescreva antes de renderizar.
- **Cada vídeo se explica sozinho (pedido do Beasin, 10/12/2026).** O básico do conceito vem em uma ou duas falas antes do caso ("todo país tem duas inflações: a cheia e o núcleo"); todo termo técnico ganha tradução de uma linha na primeira menção ("isso tem nome: carry trade — embolsar a diferença de juro entre duas moedas"); nunca dependa de outra parte da série ("como vimos na parte 8" não existe para quem chegou agora); se o caso é o maior/primeiro da história, diga isso.
- **CTA padrão dos vídeos:** "Se você quer entender o mercado pelos fundamentos, segue o perfil" + "salva esse vídeo pra <ocasião concreta>".
- **Educativos pelos níveis de consciência do Eugene Schwartz (pedido do Beasin, 10/12/2026).** Antes de escrever, defina para que nível o vídeo fala — inconsciente do problema, consciente do problema, consciente da solução, consciente do produto, totalmente consciente — e registre no resumo da entrega. O gancho encontra o espectador no nível em que ele está (o sintoma que ele vive na tela); o corpo eleva um nível: elucida o conceito do zero e dá exemplo prático; o fecho entrega um ensinamento que agrega na rotina de quem trabalha com mercado (o que olhar antes da abertura, o que medir antes de clicar). Referência da casa: os criativos de aula magna do Gustavo são organizados exatamente por esses níveis.
- **Macetes de reels (guia do Beasin, 11/12/2026; detalhe nas `DIRETRIZES.md`):** hook que para o scroll em 0–3 s; identificação em 1–2 frases até os 10 s; 2–3 passos práticos com uma imagem concreta por afirmação; moral em uma frase; CTA único no fim (perfil OU palavra-chave, nunca os dois). Contraste emocional na virada e sementes narrativas: o vídeo inteiro planta a crença que o CTA colhe. Gatilho só com fato real.
- Os perfis de `fontes.md` são referência de formato e de assunto. Nunca traduza, parafraseie ou reaproveite roteiro, exemplo, código, arte ou legenda deles.

## 4. Produzir (cada vídeo em 4 idiomas; português narrado com a voz do Gustavo, os outros só com legendas)
1. Escreva um spec por vídeo em `specs/AAAA-MM-DD/<id>.json`, com todos os textos como dicionário `{"pt","en","es","ar"}` (ver `LEIA-ME.md` e `exemplos/conceito-curva-de-juros.json`). No campo `voz` de cada fala com número ou sigla, escreva como se fala, nos 4 idiomas: `{"pt": "quatro vírgula quatro por cento", "en": "four point four percent", "es": "...", "ar": "..."}`.
1a. **Checklist de reprovação, fala a fala, antes de narrar (obrigatório; detalhe nas `DIRETRIZES.md`, seção 6).** Os seis itens: sigla/termo sem tradução na mesma fala; frase que só prepara a próxima ("A lógica existe."); palavra fora do corpus do Gustavo ("marola"); gancho que não para o scroll do público declarado; teste de ler em voz alta como se fosse ele; varredura mecânica + caça manual do que o script não pega. Reprovou, reescreve e roda de novo. Registre no resumo que o checklist rodou, vídeo por vídeo.
1b. **Narração local (OmniVoice, voz clonada do Gustavo; sem ElevenLabs e sem gastar créditos).** São 3 narrações por dia: os 3 vídeos em português.
   - Preparar, uma vez por sessão: `pip install --break-system-packages torch torchaudio --index-url https://download.pytorch.org/whl/cpu` (se esse índice estiver bloqueado, `pip install --break-system-packages torch torchaudio`), depois `pip install --break-system-packages omnivoice soundfile`. Baixe os pesos do release `pesos-omnivoice` deste repositório para fora da pasta do kit: `mkdir -p ~/omni && cd ~/omni && for p in aa ab; do curl -sSL --retry 3 -O https://github.com/Beazzas2184/delta-x-motion/releases/download/pesos-omnivoice/omnivoice.tar.gz.part-$p; done && cat omnivoice.tar.gz.part-* | tar -xzf - && rm omnivoice.tar.gz.part-*` (cria `~/omni/OmniVoice`, 3,1 GB; os avisos do tar sobre "LIBARCHIVE.xattr" são inofensivos). **Não tente baixar do Hugging Face: é bloqueado.**
   - Gerar, um spec de cada vez: `python3 voz/clonagem_local.py <spec> pt --modelo ~/omni/OmniVoice --passos 32 --gravar`. O script gera fala por fala com a referência `voz/ref/gustavo-pt.wav`, salva `vozes/<id>-pt.mp3` (a pasta `vozes/` não vai para o repositório) e grava `voz_arquivo` e `tempos` no spec; não precisa de transcrição.
   - **É lento na CPU: cerca de 35 s de processamento por segundo de áudio (uns 35 minutos por vídeo de 1 minuto).** Rode em segundo plano, com tempo limite de 2 horas, e espere terminar antes do `fazer.py` daquele spec. Enquanto uma narração roda, adiante os specs e os textos dos outros vídeos; não rode duas narrações nem uma narração e um render ao mesmo tempo.
   - Inglês, espanhol e árabe saem só com legendas (o `fazer.py` já faz isso para o idioma sem `voz_arquivo`).
   - **Se os pesos não baixarem, o pacote não instalar ou a geração de um vídeo falhar: não contorne e não use a ElevenLabs.** Produza o português daquele vídeo com a voz-guia do kit e diga isso no resumo e na notificação, com o erro.
2. Rode `python3 fazer.py <spec> --idiomas pt,en,es,ar`. São 12 vídeos no total; rode um spec de cada vez (cerca de 10 minutos cada).
3. **Abra a `folha.png` e a `capa.png` de cada idioma** e confira: nada cortado, nada sobreposto, legenda legível, números iguais aos do roteiro, aviso de valores ilustrativos presente. No árabe, confira que o texto está da direita para a esquerda e com as letras ligadas.
4. Corrija o spec e refaça o que estiver errado. Se um vídeo falhar duas vezes, entregue os outros e relate a falha.

## 5. Entregar

### 5a. Calendário de postagem e Google Drive (pedido do Beasin, 12/12/2026)
O Beasin posta **1 vídeo por dia, às 12h, nos 4 idiomas**. Cada vídeo do dia ganha uma data de postagem e uma pasta no Google Drive, em `Delta X/Motions para postar/` (pasta-mãe id `1cNQkiUzqAVB_5VmPakxti5SCmqUHfTF9`).
1. **Descobrir as próximas datas livres:** liste as subpastas de `Motions para postar` (busca Drive com `parentId`) e pegue a maior data `AAAA-MM-DD` no início dos nomes. As datas dos 3 vídeos do dia são os 3 dias seguintes a ela (se não houver pasta, começam amanhã). Ordem: vídeo 1 (série), vídeo 2, vídeo 3.
2. **Criar 1 pasta por vídeo**, nome `AAAA-MM-DD (dia da semana) · <Tema curto>` (ex.: `2026-12-12 (sábado) · Volatilidade — parte 12 da série`).
3. **Subir em cada pasta, assim que o render do vídeo terminar** (conforme for criando, já vá salvando): a `capa.png` e a `legenda.txt` de cada idioma, nomeadas `AAAA-MM-DD - <Tema curto> - <Idioma> - capa.png` / `... - legenda.txt`, e um `LEIA-ME - postar AAAA-MM-DD às 12h.txt` com tema, gancho, voz e a lista dos 4 nomes de `.mp4`. Upload via conector Drive com referência de arquivo (`base64Content: sha256:<hash>:<caminho>`; `disableConversionToGoogleType: true`).
4. **Os `.mp4` não sobem pelo conector** (limite de ~7 MB por upload; os vídeos têm 40–60 MB — testado em 12/12/2026, não contornar). Eles vão no chat (item 5b) com **exatamente os mesmos nomes** `AAAA-MM-DD - <Tema curto> - <Idioma>.mp4`, para o Beasin baixar e arrastar pra pasta da data. As versões "(sem musica)" não entram no Drive.

### 5b. Chat
1. Envie ao usuário os arquivos em blocos por vídeo e idioma (pedido do Beasin, 11/12/2026): para cada vídeo, um envio por idioma com o `.mp4` (nomeado com a data de postagem, igual ao Drive) e a `capa.png`; no bloco do português, inclua também o `(sem musica).mp4`. A legenda de cada envio diz a data/hora de postar, o vídeo, o idioma e o que é cada arquivo.
2. Escreva no resumo, por vídeo: gancho, de onde veio a ideia, o roteiro cru em português e a legenda do post nos 4 idiomas. Diga, por vídeo, se o português saiu com a voz do Gustavo (OmniVoice) ou se caiu na voz-guia, e por quê. Informe quanto tempo cada narração levou.
3. No repositório: salve os specs, acrescente os 3 temas em `historico.md` (data, id, gancho, molde, fonte, voz) e marque os itens usados no `curriculo.md` (com o número da parte) e no `banco-de-cenarios.md`. Faça commit e push. **Não suba os vídeos para o repositório.**

## Limites
- Não publique nada em rede social, não envie mensagens a terceiros.
- Não use nome, logo ou arte de outras empresas ou perfis.
- Não cite números reais de mercado como fato sem ter verificado na busca; na dúvida, use valores ilustrativos e avise.
