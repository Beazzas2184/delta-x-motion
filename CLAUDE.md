# Rotina diária · 3 motions da Delta X

Você está numa execução agendada, sem ninguém acompanhando. Siga na ordem e não faça perguntas: decida, registre a decisão no resumo final e entregue.

**Se o prompt da tarefa agendada divergir deste documento, vale este documento.** (Atualizado em 04/12/2026 pelo Beasin: narração em TODOS os vídeos e idiomas, sempre variando entre as vozes Gustavo Delomo e Apocalipse — ver seções 3 e 4.)

## 1. Preparar
1. Localize o kit: repositório `Beazzas2184/delta-x-motion` (anexe com acesso de escrita e clone) ou, se existir, `kit-motion.zip` nos arquivos do projeto.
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
- **Narração (ElevenLabs) em todos os vídeos e todos os idiomas**, sempre variando entre as duas vozes clonadas da casa (seção 4): "Gustavo Delomo" (`TQXGTre23ggjiqZfbxCb`) e "Apocalipse" (`hMUSn2XlRZlbxrTheTHn`). A voz varia **por vídeo**, nunca por idioma: os 4 idiomas de um mesmo vídeo usam a mesma voz. Dia **par** do mês: vídeo 1 com Gustavo; dia **ímpar**: vídeo 1 com Apocalipse; dentro do dia alterna (vídeo 2 com a outra voz, vídeo 3 com a mesma do vídeo 1). Legendas continuam em todos.
- **Exemplos universais.** Os vídeos são postados em português, inglês, espanhol e árabe: use títulos do governo, banco central, inflação, índices e pares de moedas globais, com valores ilustrativos. Nada de DI, Copom, IPCA, Ptax ou B3 como exemplo central.
- Nenhum repete tema dos últimos 14 dias do `historico.md`.
- Todo vídeo tem números, uma frase-lição e um fecho prático.
- Os perfis de `fontes.md` são referência de formato e de assunto. Nunca traduza, parafraseie ou reaproveite roteiro, exemplo, código, arte ou legenda deles.

## 4. Produzir (cada vídeo em 4 idiomas, todos narrados; a voz alterna por vídeo)
1. Escreva um spec por vídeo em `specs/AAAA-MM-DD/<id>.json`, com todos os textos como dicionário `{"pt","en","es","ar"}` (ver `LEIA-ME.md` e `exemplos/conceito-curva-de-juros.json`). No campo `voz` de cada fala com número ou sigla, escreva como se fala, nos 4 idiomas: `{"pt": "quatro vírgula quatro por cento", "en": "four point four percent", "es": "...", "ar": "..."}`.
1a. **Narração (conector ElevenLabs, ferramentas `mcp__ElevenLabs__*`; carregue com ToolSearch).** São 12 narrações por dia: os 3 vídeos nos 4 idiomas, com a voz de cada vídeo definida pela alternância da seção 3 (Gustavo Delomo `TQXGTre23ggjiqZfbxCb` × Apocalipse `hMUSn2XlRZlbxrTheTHn`):
   - Antes de tudo, veja o saldo com `account_get_usage` (cerca de 1 crédito por caractere). Se não der para as 12, priorize nesta ordem: os 3 vídeos em português, depois o vídeo 1 em inglês e espanhol, depois o resto. O que ficar sem crédito sai como antes (pt com a voz-guia, os outros só com legendas), avisado no resumo.
   - Texto: `python3 voz/narracao.py texto <spec> <idioma>` (uma fala por parágrafo).
   - Gere com `creative_generate_speech`: o `voice_id` do vídeo, `model_id` `eleven_v4`, `generations_count` 1, o roteiro inteiro em uma geração só. Acompanhe com `creative_get_flow_run_status`. **Nunca repita uma geração para tentar de novo: cada chamada é cobrada.**
   - Baixe o `content_url` com curl para `vozes/<id>-<idioma>.mp3` (a pasta `vozes/` não vai para o repositório).
   - Tempos: ponha a geração no fluxo (`creative_add_flow_asset_node` com o `generation_id`), transcreva (`creative_transcribe_audio`, `eleven_scribe_v1`), baixe o `words_download_url` e rode `python3 voz/narracao.py alinhar <spec> <idioma> <words.json> --gravar`. Confira que a transcrição bate com o roteiro, principalmente os números.
   - **Se o conector não estiver na sessão, o saldo acabar ou o download for bloqueado (erro 403 do ambiente): não contorne.** Produza aquele idioma sem a narração (português com a voz-guia do kit, os outros só com legendas) e diga isso no resumo e na notificação, com o nome do domínio bloqueado.
2. Rode `python3 fazer.py <spec> --idiomas pt,en,es,ar`. São 12 vídeos no total; rode um spec de cada vez (cerca de 10 minutos cada).
3. **Abra a `folha.png` e a `capa.png` de cada idioma** e confira: nada cortado, nada sobreposto, legenda legível, números iguais aos do roteiro, aviso de valores ilustrativos presente. No árabe, confira que o texto está da direita para a esquerda e com as letras ligadas.
4. Corrija o spec e refaça o que estiver errado. Se um vídeo falhar duas vezes, entregue os outros e relate a falha.

## 5. Entregar
1. Envie ao usuário, por vídeo e por idioma: o `.mp4` e a `capa.png` (12 vídeos e 12 capas). Envie também o `(sem musica).mp4` da versão em português.
2. Escreva no resumo, por vídeo: gancho, de onde veio a ideia, o roteiro cru em português e a legenda do post nos 4 idiomas. Diga, por vídeo e idioma, se a voz é a do Gustavo ou a do Apocalipse (ElevenLabs), ou se caiu na voz-guia ou só em legendas, e por quê. Informe os créditos gastos e o saldo.
3. No repositório: salve os specs, acrescente os 3 temas em `historico.md` (data, id, gancho, molde, fonte, voz) e marque os itens usados no `curriculo.md` (com o número da parte) e no `banco-de-cenarios.md`. Faça commit e push. **Não suba os vídeos para o repositório.**

## Limites
- Não publique nada em rede social, não envie mensagens a terceiros.
- Não use nome, logo ou arte de outras empresas ou perfis.
- Não cite números reais de mercado como fato sem ter verificado na busca; na dúvida, use valores ilustrativos e avise.
