# Kit de Motion · Delta X

Tudo o que é preciso para produzir um Reel de motion da Delta X a partir de um arquivo de especificação (spec).

## Preparar o ambiente (uma vez por sessão)
```
pip install soundfile scipy kokoro-onnx playwright --break-system-packages   # playwright + chromium já vêm instalados no ambiente do Claude
python3 audio/sfx.py          # só se a pasta audio/sfx estiver vazia
```
A voz-guia baixa os modelos do GitHub na primeira vez (~120 MB).

## Fazer um vídeo
```
python3 fazer.py exemplos/noticia-narrado.json     # 1 vídeo narrado (voz-guia + roteiro para o Gustavo)
python3 fazer.py exemplos/rompeu-legendas.json     # 1 vídeo só com legendas
```
Sai em `saida/<id>/`: `<id>.mp4`, `<id> (sem musica).mp4`, `capa.png`, `roteiro.txt`, `legenda.txt`, `folha.png`.
**Sempre abrir `folha.png` e `capa.png` antes de entregar** (nada cortado, nada sobreposto, números iguais aos do roteiro).
Cada vídeo leva cerca de 2 a 3 minutos para renderizar.

## Idiomas (pt, en, es, ar)
```
python3 fazer.py specs/2026-12-02/parte-02-duration.json --idiomas pt,en,es,ar
```
Gera uma pasta por idioma (`<id>-pt`, `<id>-en`, `<id>-es`, `<id>-ar`), cada uma com vídeo, versão sem música, capa, roteiro e legenda.
- No spec, **todo texto que aparece na tela ou na legenda do post é um dicionário por idioma**: `{"pt": "...", "en": "...", "es": "...", "ar": "..."}`. Números, cores e estrutura ficam fora do dicionário. Listas também podem ser por idioma (ex.: rótulos do eixo).
- **Narração pela ElevenLabs (fora da rotina desde 09/12/2026; só se o Beasin pedir):** gere o áudio do roteiro inteiro, salve em `vozes/<id>-<idioma>.mp3` e grave os tempos com `voz/narracao.py` (ver abaixo). No spec ficam `"voz_arquivo": {"pt": "vozes/<id>-pt.mp3", ...}` e `"tempos": {"pt": [[início, fim], ...], ...}`, um par por fala. Idioma sem arquivo ou sem tempos sai como antes: voz-guia do kit em português (modo `narrado`), só legendas nos outros.
- **Narração padrão: local, com a voz do Gustavo (OmniVoice, sem ElevenLabs):** baixe os pesos do release `pesos-omnivoice` deste repositório (`gh release download pesos-omnivoice -R Beazzas2184/delta-x-motion` e `cat omnivoice.tar.gz.part-* | tar -xzf -`), instale `pip install omnivoice` (com o torch de CPU) e rode `python3 voz/clonagem_local.py <spec> pt --modelo <pasta OmniVoice> --gravar`. A referência da voz está em `voz/ref/`. O script já grava `voz_arquivo` e `tempos` no spec. É lento na CPU: 32 passos levam cerca de 35 s por segundo de áudio; use `--passos 16` para a metade do tempo.
- `python3 voz/narracao.py texto <spec> <idioma>` imprime o texto a narrar (usa o campo `voz` da fala, que pode ser um dicionário por idioma, com números por extenso). `python3 voz/narracao.py alinhar <spec> <idioma> <words.json> --gravar` lê a transcrição com marcação por palavra (Scribe) e grava `voz_arquivo` e `tempos` no spec. A pasta `vozes/` não vai para o repositório.
- Árabe: direita para a esquerda, fonte Cairo, dígitos ocidentais. Antes de sinal colado em número, ponha `\u200e` (ex.: `"\u200e+1.4 نقطة"`), senão o sinal vai para o lado errado.
- Decimal: vírgula em pt e es, ponto em en e ar. Escreva cada texto já no formato do idioma.
- Traduza o sentido, não palavra por palavra; termos de mercado no uso corrente de cada língua.
- Cada idioma leva cerca de 2 a 3 minutos de render: 3 vídeos × 4 idiomas ≈ 30 minutos.

## O spec (molde `cenarios`)
| Campo | O que é |
|---|---|
| `id` | nome dos arquivos (sem espaços) |
| `modo` | `narrado` ou `legendas` |
| `grafico` | `titulo`, `codigo`, `evento` (etiqueta da linha vertical), `contador`, `preco` |
| `dado` | `nome`, 3 `rotulos`, valores do cenário `A` e do `B` (texto; o que vem depois do primeiro espaço vira unidade pequena) |
| `antes` | movimento antes do evento (`sobe`, `cai`, `lado`) e rótulo — opcional |
| `cenarioA` / `cenarioB` | `movimento`, `variacao` em %, `rotulo`, `nome` |
| `falas` | lista ordenada; cada fala tem `texto` (com `*destaque*`), `acao`, e opcionalmente `voz` (como pronunciar), `tela` (texto da tela cheia, `|` quebra linha), `pausa` |
| `capa` | HTML do título da capa (opcional) |
| `post` | legenda do post |

Ações, na ordem em que o molde espera: `abre` → `esperado` → `real` → `cenarioA` → `antes` (opcional) → `ato` → `cenario2` → `realB` → `cenarioB` → `surpresa` → `ato` → `lado` → `fecho` → `cta` (só no narrado).
Números por extenso no campo `voz` (ex.: "cento e oitenta mil"), porque a voz-guia lê mal algarismos e siglas.

## O spec (molde `conceito`) — série "Mercado pelos fundamentos"
Campos: `id`, `molde: "conceito"`, `modo`, `serie` (ex.: "MERCADO PELOS FUNDAMENTOS · PARTE 02"), `tema`, `aviso`, `capa`, `post` e `falas`.
Cada fala tem `texto` e, quando a tela deve mudar, um `bloco`:
| `tipo` | Campos |
|---|---|
| `titulo` | `serie`, `texto` (`|` quebra linha, `*destaque*`), `sub` |
| `passos` | `rotulo`, `itens` (2 a 4 linhas curtas) |
| `curva` | `titulo`, `x` (rótulos), `eixo_x`, `unidade`, `series` [{`nome`, `y`, `cor`: ouro/creme, `rotulo_acima`}] |
| `barras` | `titulo`, `itens` [{`rotulo`, `valor`, `texto`, `destaque`}] — aceita valor negativo |
| `numero` | `rotulo`, `valor` (texto grande), `sub` |
| `regra` | `rotulo`, `texto`, `sub` |
| `tela` | `texto` (frase em tela cheia); `fecho: true` na última |
Uma fala sem `bloco` mantém a tela anterior. `"sem_legenda": true` com `"pausa"` deixa o bloco falar sozinho. Exemplo testado: `exemplos/conceito-curva-de-juros.json`. O próximo assunto vem de `curriculo.md`.

## Pastas
- `motor/` — página-base com as fontes e o renderizador (HTML → MP4).
- `moldes/` — `cenarios.py/.js` (M1, dois cenários) e `conceito.py/.js` (M3, série de conceitos). Novos moldes entram aqui, seguindo o mesmo contrato de `montar(spec, tempos, pasta)`.
- `audio/` — efeitos (`sfx.py`, `sfx_eventos.py`), trilha autoral (`musica.py`) e mixagem (`mix.py`).
- `voz/` — voz-guia em português (`tts.py`).
- `marca/` — assinatura animada da Delta X (202 quadros) e o som da marca.
- `exemplos/` — dois specs testados.
- `DIRETRIZES.md`, `ROTINA-DIARIA.md`, `banco-de-cenarios.md`.

## O que ainda não está no kit
Estão automatizados o molde M1 (`cenarios`, dois cenários) e o M3 (`conceito`, série). Os moldes "figura perfeita" (claro), "estudos" e "3D" foram produzidos à mão na conversa original e ainda precisam ser reconstruídos aqui.
