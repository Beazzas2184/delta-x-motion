# Rotina diária · 3 motions da Delta X

Você está numa execução agendada, sem ninguém acompanhando. Siga na ordem e não faça perguntas: decida, registre a decisão no resumo final e entregue.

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
- **Vídeo 1, narrado, molde `conceito`:** a próxima parte da série "Mercado pelos fundamentos", na ordem do `curriculo.md`. Roteiro escrito do zero, com exemplo do mercado brasileiro.
- **Vídeo 2, só legendas, molde `conceito`:** um conceito curto ligado ao que está em alta nas fontes do Instagram ou à agenda do dia (fora da numeração da série; use `serie: "MERCADO PELOS FUNDAMENTOS"`).
- **Vídeo 3, só legendas, molde `cenarios`:** um cenário condicional do `banco-de-cenarios.md`, de preferência ligado à agenda do dia.
- Nenhum repete tema dos últimos 14 dias do `historico.md`.
- Todo vídeo tem números, uma frase-lição e um fecho prático.
- Os perfis de `fontes.md` são referência de formato e de assunto. Nunca traduza, parafraseie ou reaproveite roteiro, exemplo, código, arte ou legenda deles.

## 4. Produzir
Para cada tema: escreva o spec em `specs/AAAA-MM-DD/<id>.json` (copie a estrutura de `exemplos/`) e rode `python3 fazer.py <spec>`.
Depois **abra `folha.png` e `capa.png`** de cada um e confira: nada cortado, nada sobreposto, legenda legível, números iguais aos do roteiro, aviso de "valores ilustrativos" presente. Corrija o spec e refaça se algo estiver errado. Se um vídeo falhar duas vezes, entregue os outros e relate a falha.

## 5. Entregar
1. Envie ao usuário, por vídeo: o `.mp4`, o `(sem musica).mp4` e a `capa.png`.
2. Escreva no resumo, por vídeo: gancho, de onde veio a ideia, o roteiro cru e a legenda do post. No narrado, deixe claro que a voz é guia e que o Gustavo precisa gravar.
3. No repositório: salve os specs, acrescente os 3 temas em `historico.md` (data, id, gancho, molde, fonte) e marque os itens usados no `curriculo.md` (com o número da parte) e no `banco-de-cenarios.md`. Faça commit e push. **Não suba os vídeos para o repositório.**

## Limites
- Não publique nada em rede social, não envie mensagens a terceiros.
- Não use nome, logo ou arte de outras empresas ou perfis.
- Não cite números reais de mercado como fato sem ter verificado na busca; na dúvida, use valores ilustrativos e avise.
