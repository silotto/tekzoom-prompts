# Primeiros passos no OpenCode

Se você vai usar o OpenCode para valer, são quatro recursos que mudam tudo: `/init`, `AGENTS.md`, o modo **plan** e o modo **build**. Esta pasta é o menor projeto possível para você praticar os quatro sem se perder no que está construindo.

O projeto é uma página de links, daquelas de "link na bio". Simples de propósito: a graça aqui é o processo, não o resultado.

---

## O problema que esses recursos resolvem

A IA não conhece o seu projeto. Ela vê os arquivos, mas não sabe as suas escolhas: se você usa framework ou não, em que idioma quer o código, o que é proibido mexer.

E tem o outro lado: você cansa de repetir. Explica o padrão numa mensagem, três mensagens depois ela esqueceu, e você explica tudo de novo.

A solução é escrever isso **uma vez**, num arquivo que ela lê antes de cada tarefa.

---

## O AGENTS.md

É esse arquivo. Pense nele como o documento que você entregaria para alguém no primeiro dia: o que é o projeto, como se trabalha aqui, o que não se faz.

Uma regra boa é específica e verificável. Compare:

- Ruim: "escreva um código bom"
- Boa: "HTML e CSS puros, sem framework e sem build"

A primeira não muda nada, porque ninguém escreve código ruim de propósito. A segunda muda o arquivo que sai do outro lado.

Mantenha curto. `AGENTS.md` gigante vira ruído e a IA passa a ignorar partes dele.

---

## O `/init`

Você não precisa escrever o `AGENTS.md` da estaca zero. O `/init` lê o projeto e escreve um primeiro rascunho sozinho.

```
/init
```

Ele gera um arquivo razoável, mas genérico. Em projeto vazio, então, ele tem pouco com que trabalhar. O certo é usar como ponto de partida e substituir pelo que você realmente quer — para este exercício, o [`AGENTS.md`](./AGENTS.md) desta pasta.

---

## Modo plan e modo build

São os dois modos de trabalho. A tecla **Tab** alterna entre eles.

| Modo | O que ele faz |
| --- | --- |
| **plan** | Só analisa e propõe. Não escreve arquivo, não roda comando |
| **build** | Lê, escreve e executa |

O plan existe para você aprovar a direção antes de qualquer arquivo ser criado. Ler um plano de dez linhas é muito mais rápido que revisar quinze arquivos depois de prontos.

O fluxo que funciona é sempre o mesmo: **plan para decidir, build para executar.**

Para mudança grande, vale sempre passar pelo plan. Para trocar a cor de um botão, é perda de tempo.

---

## O exercício completo

**1. Prepare a pasta**

Crie uma pasta vazia e abra o OpenCode dentro dela.

**2. Rode o `/init` e troque o conteúdo**

```
/init
```

Apague o que ele gerou e cole o [`AGENTS.md`](./AGENTS.md) desta pasta.

**3. Modo plan**

Aperte Tab para entrar no plan e cole:

```text
Quero uma página de links estilo "link na bio" com foto, nome e 4 botões de link. Não escreva código ainda. Me entregue um plano com a lista de arquivos e a ordem de criação.
```

Leia o plano antes de seguir. Se ele estiver propondo algo que você não quer, é agora que custa barato mudar.

**4. Modo build**

Aperte Tab de novo para voltar ao build e cole:

```text
Execute o plano e me diga como abrir a página no navegador.
```

---

## Se o build fizer algo que você não queria

```
/undo
```

Desfaz a última alteração. Saber que dá para voltar é o que deixa você experimentar sem medo, e experimentar sem medo é metade do valor da ferramenta.

---

## Depois daqui

Quando esses quatro recursos estiverem no automático, as outras pastas deste repositório fazem sentido. Uma boa sequência: [contador-de-tokens](../contador-de-tokens/) para pegar comando personalizado, depois [matine](../matine/) para um projeto de verdade, e [pauta](../pauta/) quando quiser entender subagentes.
