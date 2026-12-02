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
