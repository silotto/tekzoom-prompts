# Quantas Horas — o preço em horas de trabalho

Extensão do Chrome que coloca, ao lado de todo preço da página, quanto aquilo custa em **horas do seu trabalho**. O monitor de 1.800 reais vira "3 dias de trabalho".

O `AGENTS.md` está [aqui](./AGENTS.md).

---

## Por que isso funciona

Desconto é uma conta que o lojista escolheu te mostrar. "De 2.400 por 1.800" soa como vitória. "Três dias da sua vida" soa como o que é.

A conta é simples: você informa quanto cai na sua conta por mês e quantas horas trabalha por semana. Horas por mês é horas por semana vezes 4,33. O valor da hora é o salário dividido por isso. O preço em horas é o preço dividido pelo valor da hora.

---

## A regra que define o projeto

A extensão **nunca faz chamada de rede.** Nenhum `fetch`, nenhum `XMLHttpRequest`, nenhuma imagem ou fonte de fora. O salário fica em `chrome.storage.sync` e não sai do navegador.

São dois motivos. O primeiro é óbvio: ninguém instala uma extensão que vê tudo que você olha e ainda sabe quanto você ganha. O segundo é que vira uma promessa **verificável** — qualquer pessoa busca `fetch` no código e confere.

Por isso essa regra está no `AGENTS.md` com a frase "vale mais que qualquer recurso. Se um recurso exigir rede, o recurso não entra". Sem isso, a primeira ideia boa que precisar de uma API derruba a promessa.

---

## Passo 1: o mínimo de ponta a ponta

Rode `/init`, substitua pelo `AGENTS.md`, e cole:

```text
Crie a extensao do Chrome Quantas Horas, seguindo o AGENTS.md.

Nesta etapa quero o minimo funcionando de ponta a ponta:

- manifest.json em Manifest V3, com content script rodando em todos os sites e um popup.
- O popup pede quanto cai na conta por mes e quantas horas por semana, com 44 como padrao, e mostra o valor da hora calculado. Salva em chrome.storage.sync.
- O content.js, por enquanto, le SOMENTE o bloco de dados estruturados da pagina (script application/ld+json com Product e offers.price) e coloca a etiqueta com as horas ao lado do preco principal do produto.
- A etiqueta entra dentro de um shadow DOM, para o CSS da loja nao estragar ela.

Nao faca nenhuma chamada de rede, em nenhum lugar.

Quando terminar, me diga como carregar a extensao sem empacotar e em que tipo de pagina eu testo essa primeira versao.
```

Começar pelo JSON-LD é deliberado: é o bloco de dados que a própria loja publica para o Google aparecer com o preço certo. Muito mais estável que caçar preço no HTML, que muda a cada redesign.

O **shadow DOM** também não é firula. Sem ele, o CSS da loja deforma a etiqueta, e o CSS da etiqueta vaza na loja.

---

## Passo 2: a parte difícil, todo preço da página

```text
Agora a parte dificil: etiquetar todo preco visivel da pagina, nao so o do bloco de dados.

- Varra os nos de texto procurando dinheiro no formato brasileiro, exigindo o R$ junto. Nunca etiquete numero solto.
- Converta certo: em R$ 1.799,90 o ponto e milhar e a virgula e centavo.
- Trate o parcelamento ANTES do preco solto: quando o texto for 12x de R$ 99,90, o que vale e o total, 12 vezes 99,90. Na etiqueta, deixe claro que aquilo e o total parcelado.
- Ignore script, style, noscript, textarea, input e qualquer elemento com contenteditable.
- Marque cada no ja tratado com um atributo, para nao reprocessar.
- A etiqueta entra como um span irmao, nunca trocando o conteudo do no original.
- Muita loja desenha o preco depois que a pagina abre: use um MutationObserver com debounce de 300 ms para pegar o que aparecer depois, inclusive em rolagem infinita.
- Pagina de listagem tem centenas de precos: limite a 300 etiquetas e processe em lotes com requestIdleCallback, para nao travar a rolagem.

Me diga como testar numa pagina de listagem com muitos produtos.
```

Esse prompt é longo porque cada linha dele é uma armadilha real:

- **Formato brasileiro.** Converter `1.799,90` com as regras do inglês dá 1,79990 ou 1.799.090. Erro de mil vezes.
- **Parcelamento.** "12x de R$ 99,90" etiquetado como 99,90 mente feio. O que vale é o total.
- **Não reprocessar.** Sem marcar o que já foi tratado, o MutationObserver vê a própria etiqueta, etiqueta de novo, e entra em laço infinito.
- **Não trocar o conteúdo original.** A etiqueta entra como irmã do texto. Trocar o nó quebra o JavaScript da loja.
- **Limite e lotes.** Página de listagem com centenas de preços trava a rolagem se você processar tudo de uma vez.

---

## Passo 3: o acabamento

```text
Agora o acabamento.

- Acima de 8 horas, a etiqueta mostra dias de trabalho de 8 horas. Acima de 5 dias, mostra semanas de 5 dias. Sempre arredondado para algo legivel: 14h, 3 dias, 2 semanas.
- Cor pela dor: ate 1 dia verde, ate 1 semana amarelo, acima disso vermelho.
- Botao de ligar e desligar no popup, que vale para o site atual e e lembrado.
- No popup, mostre o total da pagina atual: quantas horas de trabalho somam todos os precos que ela etiquetou.
- Animacao curta quando a etiqueta aparece.
- README.md em portugues com instalacao em tres passos, a conta explicada e um aviso bem visivel de que a extensao nao faz nenhuma chamada de rede.

No fim, me mostre que nao existe nenhum fetch nem XMLHttpRequest em todo o codigo.
```

O arredondamento importa mais do que parece. "13,7429 horas" é um número; "14h de trabalho" é uma informação. E o total do carrinho em horas é o recurso que as pessoas mais comentam.

---

## Como carregar e testar

No Chrome: `chrome://extensions`, ligue o **modo desenvolvedor**, clique em **Carregar sem compactação** e aponte para a pasta. Deixe essa aba aberta — a cada mudança você clica em recarregar.

Teste nesta ordem:

| Etapa | Onde | O que tem que acontecer |
| --- | --- | --- |
| 1 | Página de um produto | A etiqueta aparece no preço principal |
| 2 | Listagem com muitos produtos | Todos etiquetados, sem travar a rolagem |
| 2 | Produto com parcelamento | A etiqueta usa o total, não a parcela |
| 2 | Loja que carrega preço depois | A etiqueta aparece quando o preço aparece |
| 3 | Carrinho cheio | O popup mostra o total da página em horas |

Teste em pelo menos duas lojas diferentes. Alguma vai funcionar bem e alguma vai falhar em algum caso — isso é normal e é o tipo de coisa que só aparece testando de verdade.

---

## Um aviso sobre o seu salário

O valor que você digita fica só no seu navegador, mas ele aparece na tela. Se você for mostrar a extensão para alguém, gravar ou tirar print, use um valor de exemplo.
