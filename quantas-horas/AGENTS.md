# Quantas Horas

Extensao do Chrome que mostra todo preco da pagina tambem em horas de trabalho da pessoa.

## Arquivos
- manifest.json: Manifest V3.
- content.js: roda na pagina, acha os precos e desenha a etiqueta.
- popup.html e popup.js: onde a pessoa configura o salario e liga ou desliga.
JavaScript puro. Sem framework, sem build, sem npm.

## Regra de privacidade, acima de tudo
- A extensao NUNCA faz chamada de rede. Nenhum fetch, nenhum XMLHttpRequest, nenhuma imagem de fora, nenhuma fonte de fora.
- O salario fica em chrome.storage.sync e nunca sai do navegador.
- Nao coletar nada, nao registrar nada, nao mandar nada para lugar nenhum.
- Essa regra vale mais que qualquer recurso. Se um recurso exigir rede, o recurso nao entra.

## A conta
- A pessoa informa quanto cai na conta dela por mes e quantas horas trabalha por semana. Padrao 44.
- Horas por mes = horas por semana vezes 4,33.
- Valor da hora = salario mensal dividido pelas horas por mes.
- Preco em horas = preco dividido pelo valor da hora.
- Acima de 8 horas, mostrar em dias de trabalho de 8 horas. Acima de 5 dias, mostrar em semanas de 5 dias.
- Arredondar para algo legivel: 14h, 3 dias, 2 semanas. Nunca 13,7429 horas.

## Como achar os precos, em duas camadas
1. Primeiro o bloco de dados estruturados que a loja publica para o Google: script de tipo application/ld+json, procurando Product e offers.price. Esse e o preco principal do produto e e o mais confiavel.
2. Depois o texto visivel da pagina, procurando o formato brasileiro de dinheiro.

## Armadilhas que voce precisa tratar
- Formato brasileiro: em R$ 1.799,90 o ponto separa milhar e a virgula separa centavo. Converter errado da um numero mil vezes maior.
- Parcelamento: quando o texto for do tipo 12x de R$ 99,90, o valor que importa e o total, 12 vezes 99,90, e nao a parcela. Trate esse caso antes de tratar preco solto.
- Loja carrega preco depois: muita loja desenha o preco por JavaScript depois que a pagina abre. Use um MutationObserver para etiquetar o que aparecer depois, com debounce de uns 300 ms.
- Nao reprocessar: marque cada no de texto ja tratado com um atributo, senao o observer entra em laco ao ver a propria etiqueta.
- Nao mexer onde nao deve: ignorar script, style, noscript, textarea, input e qualquer elemento com contenteditable.
- Nao quebrar o site: a etiqueta entra como um span irmao do texto, nunca trocando o conteudo do no original. Se a pagina remover a etiqueta, tudo bem, o observer coloca de novo.
- CSS da loja: a etiqueta usa shadow DOM, para o CSS da loja nao deformar ela e para a etiqueta nao vazar estilo na loja.
- Pagina de listagem tem centenas de precos: limite a 300 etiquetas por pagina e processe em lotes com requestIdleCallback, para nao travar a rolagem.
- Nao etiquetar numero que nao e preco: exigir o R$ junto. Nada de etiquetar qualquer numero solto.

## A etiqueta
- Texto curto, do tipo 14h de trabalho.
- Visual discreto mas legivel: fundo escuro, texto claro, cantos arredondados, fonte menor que a do preco.
- Quanto maior o custo em tempo, mais quente a cor: ate 1 dia verde, ate 1 semana amarelo, acima disso vermelho.

## Como trabalhar
- Funcoes curtas, comentarios em portugues.
- Depois de cada etapa, diga como recarregar a extensao e em qual tipo de pagina testar.
- Nao dizer que funciona sem ter aberto numa loja de verdade.
