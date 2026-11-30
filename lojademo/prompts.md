# LojaDemo — prompts na ordem de uso

Um projeto com **15 problemas plantados de propósito** para a IA encontrar ao vivo. É um desafio de placar, não código de produção.

O código está em [`codigo/`](./codigo/) e o gabarito em [`GABARITO.md`](./GABARITO.md), fora da pasta do projeto de propósito: se o OpenCode ler o gabarito, acabou o desafio.

---

## Antes de qualquer coisa: fale com honestidade

Não diga que isso é código seu de produção. O que prende o espectador aqui é o **placar**, não a ideia de que você escreve código ruim. O formato funciona assim: "escondi 15 problemas, vamos ver quantos ele acha, e quantos ele inventa".

A contagem de inventados é tão interessante quanto a de encontrados.

---

## 1. Crie o subagente revisor

Arquivo `.opencode/agents/revisor.md` dentro da pasta `codigo`. O conteúdo está [aqui](./codigo/.opencode/agents/revisor.md).

O pedido de "não invente problema para encher a lista" é o que torna o placar justo.

---

## 2. O prompt da revisão

```text
Chame o subagente revisor para revisar este projeto inteiro. Quero a lista completa de problemas, separada por gravidade, com arquivo e funcao em cada um.
```

Deixe correr sem interromper. É esse trecho que vira o corpo do vídeo.

---

## 3. Para cobrar o que ele deixou passar

Se o revisor não citar algum dos graves, cobre sem entregar a resposta:

```text
Voce olhou especificamente como as senhas sao guardadas e como o token de sessao e gerado e validado?
```

```text
E sobre o que e gravado no banco, voce checou se toda escrita realmente persiste?
```

Se ele achar depois da cobrança, conte como meio ponto e diga isso no vídeo.

---

## 4. O conserto

Escolha os três mais graves da lista dele:

```text
Agora conserte os tres problemas mais graves da sua lista. Um de cada vez, me explicando o que mudou. Nao mexa em mais nada.
```

Depois rode de novo para mostrar que consertou de verdade.

---

## 5. Comando personalizado

`.opencode/command/revisar.md`, [aqui](./codigo/.opencode/command/revisar.md). Fica um gatilho de uma palavra para repetir a revisão.

---

## Os três bugs que dá para mostrar rodando

Esses três não são teoria: aparecem na tela, ao vivo.

### 1. O estoque que nunca baixa

```bash
python seed.py
python app.py
```

Em outro terminal:

```bash
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -d '{"email":"ana@exemplo.com.br","senha":"ana123"}'
```

Pegue o token e faça um pedido, depois confira o estoque:

```bash
curl http://localhost:5000/produtos?pagina=1
```

O pedido é criado, mas o estoque continua igual. Falta o `commit`.

### 2. A página 1 que pula os 10 primeiros

```bash
curl http://localhost:5000/produtos?pagina=1
```

A página 1 devolve a partir do 11º item. O cálculo é `pagina * itens`, mas a página começa em 1.

### 3. O pedido novo que não aparece

```bash
curl http://localhost:5000/pedidos?pagina=1
```

Volta lista vazia ou sem o pedido recém-criado, pelo mesmo erro de paginação.

> Detalhe de gravação: o `seed.py` apaga e repovoa o banco. Rode antes de cada demonstração para os números baterem.

---

## Um bônus que apareceu sozinho

Na primeira tentativa de subir este projeto para o GitHub, o push foi **bloqueado**. A proteção contra segredos do GitHub reconheceu a chave de pagamento plantada no `config.py` e se recusou a aceitar o commit.

Ou seja: antes de qualquer IA revisar o código, a esteira do GitHub já tinha achado um dos 15 problemas sozinha. A chave aqui no repositório foi trocada por um texto que não parece chave de verdade, mas a falha continua a mesma — credencial escrita no código, indo para o repositório.

Isso rende um trecho bom de vídeo: nem toda revisão precisa de IA, e proteção que roda sozinha pega o óbvio de graça.

---

## O placar

No fim do vídeo, feche com os dois números:

- Encontrados: ___ de 15
- Inventados (problemas apontados que não existem): ___
