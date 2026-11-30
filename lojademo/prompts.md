# LojaDemo — 15 problemas escondidos para a IA achar

Aqui você não constrói nada. Você revisa.

O projeto em [`codigo/`](./codigo/) é uma API de loja em Flask com **15 problemas plantados de propósito**: falhas de segurança, bugs que aparecem rodando e porcarias de qualidade. A ideia é soltar um revisor de IA em cima e ver quantos ele acha.

O gabarito está em [`GABARITO.md`](./GABARITO.md), **fora** da pasta `codigo`. Se você rodar o OpenCode dentro de `codigo`, ele não enxerga a resposta e o exercício continua valendo.

> **Aviso:** este código tem falhas de segurança de verdade. Não use em produção e não aproveite trechos dele em projeto real.

---

## Como pontuar

São dois números, e o segundo é tão interessante quanto o primeiro:

- **Encontrados:** quantos dos 15 ele achou
- **Inventados:** quantos problemas ele apontou que não existem

Um revisor que acha 14 e inventa 6 é pior que um que acha 11 e não inventa nenhum, porque você vai perder tempo investigando fantasma. Por isso o subagente é instruído explicitamente a não encher a lista.

---

## 1. Rode o projeto

```bash
cd codigo
pip install -r requirements.txt
python seed.py
python app.py
```

Sobe em `http://localhost:5000`.

---

## 2. O subagente revisor

O arquivo está em [`codigo/.opencode/agents/revisor.md`](./codigo/.opencode/agents/revisor.md). Abra o OpenCode dentro de `codigo` e ele é reconhecido automaticamente.

Vale ler o conteúdo dele antes. Duas instruções fazem o exercício funcionar: "não reescreva o código agora, primeiro a lista" e "não invente problema para encher a lista".

---

## 3. O prompt da revisão

```text
Chame o subagente revisor para revisar este projeto inteiro. Quero a lista completa de problemas, separada por gravidade, com arquivo e funcao em cada um.
```

Deixe correr sem interromper. Depois confira a lista dele contra o [`GABARITO.md`](./GABARITO.md).

---

## 4. Para cobrar o que ele deixou passar

Se ele não citar algum dos graves, cobre sem entregar a resposta:

```text
Voce olhou especificamente como as senhas sao guardadas e como o token de sessao e gerado e validado?
```

```text
E sobre o que e gravado no banco, voce checou se toda escrita realmente persiste?
```

Se ele achar só depois da cobrança, conte como meio ponto. Isso diz uma coisa útil: pedir "revise o código" raramente é suficiente. Revisão boa com IA quase sempre passa por você apontar a área.

---

## 5. O conserto

Escolha os três mais graves da lista dele:

```text
Agora conserte os tres problemas mais graves da sua lista. Um de cada vez, me explicando o que mudou. Nao mexa em mais nada.
```

O "não mexa em mais nada" evita que ele reescreva meia aplicação de passagem.

---

## 6. Comando personalizado

[`codigo/.opencode/command/revisar.md`](./codigo/.opencode/command/revisar.md) deixa a revisão a um `/revisar` de distância, para você repetir depois de cada conserto.

---

## Os três bugs que dá para ver rodando

Esses não são teoria. Aparecem na tela.

### 1. O estoque que nunca baixa

Faça login e crie um pedido:

```bash
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -d '{"email":"ana@exemplo.com.br","senha":"ana123"}'
```

Com o token devolvido:

```bash
curl -X POST http://localhost:5000/pedidos \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer SEU_TOKEN" \
  -d '{"produto_id":1,"quantidade":2}'
```

Agora confira o estoque:

```bash
curl http://localhost:5000/produtos?pagina=1
```

O pedido foi criado, mas o estoque continua igual. Falta o `commit`.

### 2. A página 1 que pula os 10 primeiros

```bash
curl http://localhost:5000/produtos?pagina=1
```

Volta a partir do 11º item. O cálculo é `pagina * itens`, mas a página começa em 1.

### 3. O pedido novo que não aparece

```bash
curl http://localhost:5000/pedidos?pagina=1
```

Mesmo erro de paginação, agora escondendo o pedido que você acabou de criar.

> O `seed.py` apaga e repovoa o banco. Rode antes de cada teste para os números baterem.

---

## Um bônus que apareceu sozinho

Na primeira tentativa de subir este projeto para o GitHub, o push foi **bloqueado**. A proteção contra segredos reconheceu a chave de pagamento plantada no `config.py` e recusou o commit.

Ou seja: antes de qualquer IA revisar, a esteira do GitHub já tinha achado um dos 15 problemas de graça. A chave aqui foi trocada por um texto que não parece chave real, mas a falha continua a mesma — credencial escrita no código, indo para o repositório.

Fica a lição: nem toda revisão precisa de IA. Proteção automática pega o óbvio sem você pedir.

---

## O que fazer com isso depois

O valor real do exercício não é o placar. É você rodar o mesmo revisor em cima de um projeto **seu**, agora sabendo o que ele costuma achar sozinho, o que só acha quando você aponta, e o que ele inventa.
