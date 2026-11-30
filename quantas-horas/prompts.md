# Quantas Horas — prompts na ordem de uso

Extensão do Chrome que mostra todo preço da página também em **horas de trabalho** de quem está olhando. O monitor de 1.800 reais vira "3 dias de trabalho".

O `AGENTS.md` está [aqui](./AGENTS.md). Rode `/init` e substitua o que ele gerar.

---

## A regra que define o projeto

A extensão **nunca faz chamada de rede**. Nenhum `fetch`, nenhum `XMLHttpRequest`, nenhuma imagem ou fonte de fora. O salário fica em `chrome.storage.sync` e não sai do navegador.

Isso importa por dois motivos. O primeiro é óbvio: ninguém instala uma extensão que vê tudo que você compra e ainda sabe quanto você ganha. O segundo é que vira uma prova verificável no vídeo — no fim você busca `fetch` no código inteiro e mostra que não existe nenhum.

---

## Passo 1: o mínimo de ponta a ponta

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

Começar pelo JSON-LD é deliberado: é o dado que a própria loja publica para o Google, então é bem mais estável que raspar HTML.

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

---

## Passo 3: o acabamento

```text
Agora o acabamento.

- Acima de 8 horas, a etiqueta mostra dias de trabalho de 8 horas. Acima de 5 dias, mostra semanas de 5 dias. Sempre arredondado para algo legivel: 14h, 3 dias, 2 semanas.
- Cor pela dor: ate 1 dia verde, ate 1 semana amarelo, acima disso vermelho.
- Botao de ligar e desligar no popup, que vale para o site atual e e lembrado.
- No popup, mostre o total da pagina atual: quantas horas de trabalho somam todos os precos que ela etiquetou. Numa pagina de carrinho isso e o momento do video.
- Animacao curta quando a etiqueta aparece, para dar para ver acontecendo na gravacao.
- README.md em portugues com instalacao em tres passos, a conta explicada e um aviso bem visivel de que a extensao nao faz nenhuma chamada de rede.

No fim, me mostre que nao existe nenhum fetch nem XMLHttpRequest em todo o codigo.
```

O total do carrinho em horas é o momento do vídeo. "Esse carrinho custa duas semanas da sua vida" é uma frase que a pessoa manda para um amigo.

---

## Como carregar e testar

No Chrome, abra `chrome://extensions`, ligue o modo desenvolvedor e use "Carregar sem compactação" apontando para a pasta do projeto. Deixe a página de extensões aberta: a cada mudança você clica em recarregar e atualiza a loja.

Teste nesta ordem:

| Etapa | Onde testar | O que tem que acontecer |
| --- | --- | --- |
| 1 | Página de um produto só | A etiqueta aparece no preço principal |
| 2 | Página de listagem com muitos produtos | Todos etiquetados, sem travar a rolagem |
| 2 | Produto com parcelamento | A etiqueta usa o total, não a parcela |
| 2 | Loja que carrega preço depois | A etiqueta aparece quando o preço aparece |
| 3 | Carrinho cheio | O popup mostra o total da página em horas |

Escolha duas lojas grandes e teste antes de gravar: alguma vai funcionar bem e alguma vai falhar, e mostrar as duas é mais honesto do que escolher só a que deu certo.

---

## Dois cuidados na gravação

Use um valor de salário de exemplo, não o seu. Seu salário na tela é informação que você não precisa dar para a internet.

E o carrinho que você montar vai aparecer na gravação: monte um carrinho de exemplo, não o seu de verdade.
