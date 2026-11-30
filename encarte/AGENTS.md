# Encarte

Site de curadoria de ofertas de Black Friday, feito para quem programa. Nao e buscador: as ofertas sao conferidas a mao e vivem em dados/ofertas.json.

## Estrutura
- index.html, subiu.html, lojas.html: as tres paginas.
- css/encarte.css: todo o visual, escrito a mao.
- js/encarte.js: le o JSON e desenha. JavaScript puro.
- dados/ofertas.json e dados/lojas.json: os dados.
- bot/: o bot do Telegram.
Site estatico. Sem framework de JavaScript, sem build e sem servidor.

## Regras do produto
- O site nunca inventa preco. Tudo sai do JSON.
- O selo de desconto e sempre calculado, nunca escrito a mao no arquivo.
- Oferta sem preco_antes aparece como NAO CONFERIDO, nunca como desconto.
- Oferta que subiu de preco continua no site, com o selo dizendo isso. Nao escondemos oferta ruim.
- Toda loja da curadoria aparece em dados/lojas.json e na pagina lojas.html.
- Oferta com link de afiliado mostra aviso no cartao, e o rodape explica.

## Como calcular o selo
- desconto de 15% ou mais: DESCONTO REAL
- desconto de 1% a 15%: DESCONTINHO
- preco igual: NEM DESCONTO TEM
- preco maior: SUBIU DE PRECO
- sem preco_antes: NAO CONFERIDO

## Direcao visual: encarte de supermercado
- Fundo de papel creme com textura sutil. Nunca branco puro nem cinza de painel.
- Tres cores mandam: amarelo forte, vermelho de promocao e preto.
- O preco e o maior elemento do cartao, em fonte condensada muito pesada, com o R$ menor e os centavos menores e elevados.
- Preco de antes acima, pequeno, riscado em vermelho na diagonal.
- Estrela de pontas irregulares atras do preco, em CSS ou SVG, nunca imagem.
- Selo como adesivo torto, girado uns 6 graus, no canto do cartao.
- Borda serrilhada nos cartoes, feita com gradiente repetido.
- Sombra dura e deslocada, estilo impressao. Nada de sombra difusa.
- Grade irregular: um destaque grande ocupando duas colunas e os outros menores em volta.
- Fontes do Google Fonts: Anton ou Archivo Black nos precos, Bricolage Grotesque nos titulos, Inter so no texto corrido.
- Use Open Props para tokens de cor, espaco e sombra. Nao use Tailwind nem Bootstrap.

## Como trabalhar
- Funcoes curtas, comentarios em portugues.
- Funciona no celular, com o cartao legivel e o preco grande.
- Nao dizer que algo funciona sem ter aberto no navegador.
