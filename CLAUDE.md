# Rotina diária · 3 motions da Delta X

Você está numa execução agendada, sem ninguém acompanhando. Siga na ordem e não faça perguntas: decida, registre a decisão no resumo final e entregue.

## 1. Preparar
1. Localize o kit: repositório `Beazzas2184/delta-x-motion` (anexe com acesso de escrita e clone) ou, se existir, `kit-motion.zip` nos arquivos do projeto.
2. Leia `DIRETRIZES.md` inteiro. As regras da seção 1 não têm exceção.
3. Leia `banco-de-cenarios.md` e o `historico.md` (temas já usados).
4. Instale as dependências do `LEIA-ME.md`.

## 2. Buscar ideias (no máximo 10 minutos)
1. **Instagram via Apify**: se houver uma ferramenta de Actor de Instagram disponível (perfil, hashtag ou reels), rode para os perfis e hashtags de `fontes.md` e pegue os posts de trading com mais engajamento dos últimos 7 dias. Se só houver o navegador da Apify (rag-web-browser), use-o para buscar o que está em alta em trading no Instagram. Se nada funcionar, siga sem isso e diga no resumo.
2. **Agenda do dia**: busque na web os dados e eventos econômicos de hoje e de amanhã (EUA e Brasil).
3. **Banco de cenários**: escolha entre os itens ainda não usados.

O que vem do Instagram é inspiração de tema e gancho. Nunca copie roteiro, texto, arte ou vídeo de outro perfil.

## 3. Escolher 3 temas
- 1 para o vídeo **narrado** (o mais forte, de preferência ligado à agenda do dia).
- 2 para os vídeos **só com legendas**.
- Nenhum repete tema dos últimos 14 dias do `historico.md`.
- Cada um tem dois cenários com números, uma frase-lição e um fecho prático.

## 4. Produzir
Para cada tema: escreva o spec em `specs/AAAA-MM-DD/<id>.json` (copie a estrutura de `exemplos/`) e rode `python3 fazer.py <spec>`.
Depois **abra `folha.png` e `capa.png`** de cada um e confira: nada cortado, nada sobreposto, legenda legível, números iguais aos do roteiro, aviso de "valores ilustrativos" presente. Corrija o spec e refaça se algo estiver errado. Se um vídeo falhar duas vezes, entregue os outros e relate a falha.

## 5. Entregar
1. Envie ao usuário, por vídeo: o `.mp4`, o `(sem musica).mp4` e a `capa.png`.
2. Escreva no resumo, por vídeo: gancho, de onde veio a ideia, o roteiro cru e a legenda do post. No narrado, deixe claro que a voz é guia e que o Gustavo precisa gravar.
3. No repositório: salve os specs, acrescente os 3 temas em `historico.md` (data, id, gancho, molde, fonte) e marque os itens usados no `banco-de-cenarios.md`. Faça commit e push. **Não suba os vídeos para o repositório.**

## Limites
- Não publique nada em rede social, não envie mensagens a terceiros.
- Não use nome, logo ou arte de outras empresas ou perfis.
- Não cite números reais de mercado como fato sem ter verificado na busca; na dúvida, use valores ilustrativos e avise.
