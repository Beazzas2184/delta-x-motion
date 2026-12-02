# Fontes para a busca diária

## Perfis de Instagram
Escolhidos pelo Beasin em 02/12/2026. Ler os reels e posts dos últimos 7 dias de cada um (até 5 por perfil).
- https://www.instagram.com/aegisengine/
- https://www.instagram.com/quantfinancetogo/
- https://www.instagram.com/quantchics/
- https://www.instagram.com/quantfinance.ai/
- https://www.instagram.com/matfinog/
- https://www.instagram.com/thraxxtrades/
- https://www.instagram.com/sixlots/
- https://www.instagram.com/nishantaqc/
- https://www.instagram.com/rational_edge/

## Perfis principais para modelar (prioridade)
Definidos pelo Beasin em 02/12/2026 como as duas referências principais de formato.
- **@quantfinancetogo** — série diária numerada ("Quantitative Finance from Scratch, part N"): um conceito por vídeo, reels narrados de 2 a 3 minutos, definição simples → exemplo com números → regra de bolso → limites do modelo → "notas honestas" com fontes na legenda. No fim de nov/2026, de 40 mil a 200 mil visualizações por vídeo. Ler até 8 posts por execução.
- **@thraxxtrades** — perfil restrito no Instagram: o Actor devolve "Restricted profile" e não lê os posts. Só dá para modelar com vídeos enviados pelo Beasin.

Modelar = aprender a estrutura (série, ritmo, tipo de exemplo, honestidade com os números). Nunca copiar roteiro, texto, arte ou vídeo.

## Hashtags
- #daytrade
- #trader
- #mercadofinanceiro
- #dolar
- #priceaction

## Agenda econômica
- Buscar "agenda econômica hoje" e "economic calendar today" (payroll, CPI, FOMC, Copom, IPCA, PIB, Ptax de fim de mês).

## Como ler o Instagram
- Conector: "Apify Instagram" (Actors instagram-scraper, instagram-reel-scraper, instagram-hashtag-scraper).
- Perfis: instagram-scraper com `directUrls` = lista acima, `resultsType: "posts"`, `resultsLimit: 5`, `onlyPostsNewerThan: "7 days"`.
- Hashtags: instagram-hashtag-scraper, até 20 posts por hashtag.
- Limite por execução: no máximo ~150 itens somando tudo (a Apify cobra por resultado).
- Ordenar por engajamento (curtidas + comentários; em vídeo, visualizações) e usar só como inspiração de tema e gancho.
