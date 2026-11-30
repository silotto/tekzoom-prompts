# Encarte — site de ofertas com cara de encarte de supermercado

Um site de curadoria de ofertas com visual de panfleto de mercado: papel creme, preço gigante em fonte pesada, estrela atrás do número, selo torto no canto. O oposto do site de promoção padrão.

O `AGENTS.md` está [aqui](./AGENTS.md).

---

## A decisão que define o projeto

As ofertas são conferidas **à mão** e ficam num JSON. Não tem robô varrendo loja.

Isso não é preguiça. As grandes lojas brasileiras bloqueiam robô, e a API do Mercado Livre devolve 403 em `/sites/MLB/search` com frequência. Um site que promete varrer loja automaticamente quebra justamente no dia de maior tráfego.

O diferencial fica em outro lugar: **o site mostra as ofertas que não prestam.** Preço que subiu, desconto de 2%, oferta sem preço antigo conferido. Quase nenhum site de promoção faz isso, porque todos ganham comissão por clique.

---

## Passo 0: `/init` e o AGENTS.md

Crie a pasta, abra o OpenCode, rode `/init` e substitua pelo [`AGENTS.md`](./AGENTS.md) desta pasta.

---

## Passo 1: o encarte

```text
Crie o site estatico do Encarte, so a pagina principal por enquanto.

Crie dados/ofertas.json com 8 ofertas de exemplo, cobrindo os dois grupos: servicos (vps, hospedagem, dominio, ferramenta, ia, curso) e produtos tech (notebook, celular, monitor, perifericos, componentes, setup), com o campo grupo valendo servico ou produto. Use este formato exato para cada oferta: id, titulo, loja, categoria, preco_antes, preco_antes_visto_em, preco_agora, unidade, renovacao (com preco e meses_promocionais, ou null), acaba_em, link, afiliado, destaque, observacao. Inclua de proposito uma oferta com preco igual ao de antes, uma que subiu de preco e uma sem preco_antes, para eu ver os selos.

A index.html le esse JSON e monta o encarte seguindo a direcao visual do AGENTS.md. Cada cartao mostra: o titulo, a loja, o preco de antes riscado, o preco de agora bem grande com a estrela atras, o selo calculado, e o botao de ir para a loja.

Filtro por categoria no topo, como abas de papel.

Nao escreva o selo no JSON. Ele sai da conta entre preco_antes e preco_agora.

Quando terminar, abra no navegador e me diga o que voce viu.
```

Duas coisas valem copiar desse prompt. A primeira: **pedir os casos ruins de propósito** ("uma oferta que subiu de preço, uma sem preço antigo") garante que você vê todos os estados da interface já na primeira rodada, em vez de descobrir meses depois que o caso raro está quebrado.

A segunda: **o selo nunca é escrito no arquivo**, sai sempre da conta. É isso que impede o site de mentir. Se o selo fosse um campo, uma hora alguém escreveria "DESCONTO REAL" num preço que subiu.

| Situação | Selo |
| --- | --- |
| Desconto de 15% ou mais | DESCONTO REAL |
| Desconto de 1% a 15% | DESCONTINHO |
| Preço igual | NEM DESCONTO TEM |
| Preço maior | SUBIU DE PREÇO |
| Sem preço antigo conferido | NÃO CONFERIDO |

---

## Passo 2: a tabela do custo real

```text
Agora a parte que nenhum site de Black Friday tem.

Na index.html, crie uma secao separada para as ofertas de categoria vps, hospedagem e dominio, com visual diferente do resto: fundo escuro, fonte de maquina de escrever, formato de tabela. O contraste com o encarte e proposital.

Cada linha mostra quatro numeros: preco de vitrine, preco de renovacao, custo total em 36 meses e o quanto o preco sobe na renovacao em porcentagem. A coluna do custo total fica em vermelho e e a maior.

A conta do custo total: os meses_promocionais pelo preco_agora, e os meses restantes ate 36 pelo preco de renovacao. Se meses_promocionais for 36 ou mais, mostre o custo dos 36 meses pelo preco promocional e destaque quanto passa a custar por mes depois.

O titulo da secao e a pergunta que o anuncio nao responde: quanto isso custa de verdade.

Se a oferta nao tiver renovacao preenchida, ela nao entra nessa tabela.
```

Essa é a seção mais útil do site. Hospedagem anunciada a 9 reais que renova a 40 custa, em três anos, bem mais do que a anunciada a 19 que renova a 25. O anúncio nunca mostra essa conta.

---

## Passo 3: as outras páginas e a contagem regressiva

```text
Agora as duas paginas que faltam e a contagem regressiva.

subiu.html: so as ofertas com selo SUBIU DE PRECO ou NEM DESCONTO TEM, com um titulo grande e direto. E a pagina feita para ser compartilhada, entao coloque um botao de compartilhar no WhatsApp usando link wa.me com o texto pronto.

lojas.html: a lista de dados/lojas.json com todas as lojas e provedores que entram na curadoria, com nome e link. Um texto curto explicando que isso e curadoria e nao busca, e que quem nao esta na lista nao e acompanhado.

Na index.html, todo cartao com acaba_em ganha uma contagem regressiva ao vivo. Faltando menos de 2 horas, ela fica vermelha e pisca. Oferta vencida ganha uma tarja ACABOU por cima e vai para o fim da lista.

No rodape das tres paginas, o aviso de link de afiliado e a data de atualizacao vinda do campo atualizado_em.
```

---

## Passo 4: o alerta no Telegram

```text
Agora o alerta no Telegram.

Crie bot/enviar.js em Node.js, sem nenhuma dependencia, usando o fetch que ja vem no Node. Ele le dados/ofertas.json e posta num canal do Telegram pela API de bot.

Duas funcoes:
- oferta nova: posta as ofertas que ainda nao foram postadas, com titulo, loja, preco de antes, preco de agora, o selo e o link. Guarda em bot/postadas.json o que ja foi, para nao repetir.
- oferta acabando: posta de novo as ofertas que terminam nas proximas 2 horas e ainda nao tiveram aviso de fim, marcando isso no mesmo arquivo.

A mensagem usa formatacao do Telegram, com o preco em negrito e o selo em destaque. Oferta que subiu de preco tambem e postada, com o aviso.

O token do bot e o id do canal vem de variaveis de ambiente, TELEGRAM_TOKEN e TELEGRAM_CANAL. Nunca no codigo e nunca no git. Crie um .env.exemplo e coloque .env no .gitignore.

Crie tambem .github/workflows/ofertas.yml, uma tarefa agendada do GitHub que roda o bot a cada 30 minutos e tambem permite rodar na mao. Os segredos vem dos segredos do repositorio.

Me diga como testar localmente antes de ligar o agendamento.
```

---

## Montando o bot do Telegram

1. **Criar o bot.** No Telegram, fale com o **BotFather**, mande `/newbot`, escolha nome e usuário. Ele devolve o token.
2. **Criar o canal** e adicionar o bot como administrador, com permissão de publicar.
3. **Descobrir o id.** Para canal público, o próprio `@usuario` já serve.
4. **Testar:**

```bash
curl -X POST "https://api.telegram.org/bot<TOKEN>/sendMessage" \
  -d "chat_id=@seucanal" \
  -d "text=teste do Encarte"
```

5. **Os segredos** vão em Settings → Secrets do repositório, como `TELEGRAM_TOKEN` e `TELEGRAM_CANAL`.

> **Sobre o WhatsApp:** a API oficial de negócios exige conta verificada e aprovação de template, o que não é viável para um projeto pessoal. Por isso o alerta automático vai pelo Telegram, e o WhatsApp entra só como botão de compartilhar com link `wa.me`, que funciona para qualquer um sem cadastro nenhum.

---

## Juntando as ofertas

Antes de qualquer código, você precisa dos dados. Para cada oferta anote: nome, loja, preço de antes, **a data em que você viu esse preço**, preço de agora, preço de renovação quando houver, quando acaba e o link.

E tire print. O print é a prova de que o preço antigo existiu, e é o que sustenta o selo "SUBIU DE PREÇO" se alguém reclamar.

Oferta sem preço antigo conferido entra como NÃO CONFERIDO. Nunca invente um preço de antes para fabricar desconto: é exatamente isso que o projeto existe para denunciar.
