# Pauta

Curadoria diária: lê as manchetes dos grandes jornais por RSS, descobre os assuntos do dia e acha no YouTube os vídeos que explicam cada assunto. Grátis, open source (MIT), roda na máquina do usuário.

## Arquitetura
- Python 3.11 ou superior. Sem framework web pesado: aiohttp para servir e para buscar.
- coletor.py: lê os feeds de fontes.json e grava no banco.
- agrupador.py: junta manchetes do mesmo assunto e pontua pelo interesse do usuário.
- buscador.py: chama a API do YouTube e guarda os vídeos de cada assunto.
- cota.py: contador de buscas do dia, em disco. Tudo que chama a API passa por aqui.
- web/: uma página só, HTML, CSS e JavaScript puro, sem build.
- pauta.db: SQLite. Um arquivo, sem servidor de banco.
- fontes.json: a lista branca de feeds. interesses.txt: o que o usuário quer saber, em texto livre.

## Regras das fontes de notícia
- Só feeds RSS declarados em fontes.json. Nunca raspar página de jornal, nunca baixar o texto da matéria.
- Guardar só manchete, o resumo que vem no feed, a data, o link e o nome do veículo.
- Toda notícia exibida mostra o veículo e linka para a matéria original.
- No máximo uma leitura por feed por hora, usando If-Modified-Since e ETag.
- User-Agent identificando o app e o repositório.
- Feed que falhar três vezes seguidas entra em quarentena por um dia, e o app avisa no log.

## Regras da cota do YouTube
- A API dá 100 buscas (search.list) por dia, num balde separado dos 10.000 pontos. O gargalo é a busca.
- O app faz no máximo 8 buscas por rodada e nunca passa de 60 buscas por dia, deixando folga.
- cota.py guarda o contador em disco e zera à meia-noite do Pacífico. Estourou o teto, o app para e explica.
- Resultado de busca fica em cache por 24 horas por assunto.
- Existe o modo --seco, que roda a rodada inteira sem chamar a API, só com o cache. É o modo padrão para testar.
- Detalhe de vídeo e de canal vem em lote, até 50 ids por chamada.
- A chave fica no .env como YOUTUBE_API_KEY. Nunca no código, nunca no git, nunca enviada para a página.

## Como escolher o assunto
- Um assunto é um grupo de manchetes parecidas, de preferencia de veículos diferentes. Assunto que aparece em vários veículos vale mais.
- O usuário escreve em interesses.txt o que quer saber, em português normal. Exemplo: "inteligência artificial, economia do Brasil, Fórmula 1".
- Sem chave de IA, o casamento é por palavra-chave, com acentos e plurais normalizados. Com chave de IA, o agrupamento e o resumo ficam melhores.
- O app precisa funcionar sem nenhuma chave de IA. Isso não é opcional.
- Assunto já entregue nos últimos 3 dias não repete, a não ser que tenha manchete nova.

## Como escolher o vídeo
- Buscar com o título do assunto, limitando aos últimos 7 dias e ao idioma do assunto.
- Descartar vídeo com menos de 2 minutos e live que ainda não acabou.
- No máximo 3 vídeos por assunto, de canais diferentes quando der.
- Mostrar sempre o canal, a data e a duração. O usuário decide, o app não esconde.
- O vídeo abre no YouTube ou no player oficial embutido. Nunca baixar, nunca separar o áudio.

## Como trabalhar
- Código simples, funções curtas, comentários em português.
- Dependências só: aiohttp e feedparser. Mais nada sem eu aprovar.
- Mudança grande: modo plan antes.
- Toda etapa termina com um jeito de testar sem gastar cota.
- Não dizer que algo funciona sem ter rodado.
