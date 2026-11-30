# Pauta — curadoria diária com subagentes

Lê as manchetes dos grandes jornais por RSS, descobre quais são os assuntos do dia e acha no YouTube os vídeos que explicam cada um. Roda na sua máquina, de graça.

É também o projeto onde entram os **subagentes**. O `AGENTS.md` está [aqui](./AGENTS.md) e os três subagentes em [`.opencode/agents/`](./.opencode/agents/).

---

## O que é um subagente, e quando vale a pena

Um subagente é um agente especializado, com instruções próprias, que o agente principal aciona para uma parte do trabalho.

Vale a pena quando o projeto tem áreas com regras diferentes e que não se misturam. Aqui são três:

| Subagente | Cuida de | A regra que manda nele |
| --- | --- | --- |
| `fontes` | Ler os feeds RSS dos jornais | Nunca raspar página, só feed declarado |
| `curadoria` | Agrupar manchetes em assuntos | Tem que funcionar sem nenhuma chave de IA |
| `youtube` | Falar com a API do YouTube | Nunca estourar a cota de buscas |

A vantagem concreta é que cada um carrega as próprias regras sempre, sem você repetir. O subagente do YouTube não precisa ser lembrado da cota em todo pedido: aquilo é o mundo dele.

Para projeto pequeno, subagente é peso morto. Aqui faz sentido porque as três áreas realmente não se tocam.

---

## 1. Antes de abrir o OpenCode

Crie a pasta, coloque a chave da API do YouTube no `.env` como `YOUTUBE_API_KEY`.

---

## 2. `/init` e o AGENTS.md

Rode `/init`, apague o que ele gerou e cole o conteúdo do [`AGENTS.md`](./AGENTS.md) desta pasta.

---

## 3. Criar o time de subagentes

Essa ordem importa: eles precisam existir antes de você pedir qualquer coisa a eles.

```text
Leia o AGENTS.md. Crie os três subagentes em .opencode/agents/: fontes, curadoria e youtube. Vou colar o conteúdo de cada um. Depois liste os agentes que você enxerga, para eu confirmar que foram reconhecidos.
```

Cole os três arquivos de [`.opencode/agents/`](./.opencode/agents/).

Aquele "liste os agentes que você enxerga" no final economiza tempo: se o arquivo estiver na pasta errada ou o frontmatter estiver quebrado, você descobre agora e não daqui a meia hora.

> **Como chamar um subagente:** não existe @mention. Você pede em português normal, citando o nome.
>
> ```text
> Use o subagente youtube para implementar o buscador.py com o controle de cota.
> ```
>
> E dá para rodar dois ao mesmo tempo, desde que não disputem os mesmos arquivos:
>
> ```text
> Chame o subagente fontes para fazer o coletor.py e o subagente youtube para fazer o buscador.py e o cota.py. Os dois podem trabalhar ao mesmo tempo, porque não tocam nos mesmos arquivos.
> ```
>
> Essa última condição é sua responsabilidade. Se dois subagentes mexerem no mesmo arquivo em paralelo, um sobrescreve o outro.

---

## 4. Modo plan

Tab para entrar no plan.

```text
Monte um plano em etapas para a primeira versão do Pauta, nesta ordem: 1) coletor e banco, 2) agrupador por palavra-chave, 3) buscador do YouTube com controle de cota, 4) página web, 5) o modo --seco. Diga em cada etapa qual subagente deveria fazer. Não escreva código ainda. Aponte onde a cota pode estourar.
```

Shift+Tab para voltar ao build.

---

## 5. Etapa 1, com dois subagentes em paralelo

```text
Chame o subagente fontes para fazer o coletor.py, o fontes.json com 6 feeds e o scripts/testar_fontes.py. Ao mesmo tempo, chame o subagente youtube para fazer o cota.py e o buscador.py no modo --seco, sem chamar a API ainda. Os dois não tocam nos mesmos arquivos.
```

---

## 6. A prova dos feeds

```text
Rode o scripts/testar_fontes.py e me diga quais feeds responderam. Tire do fontes.json os que falharam e me diga quais foram.
```

Feed de jornal muda de endereço sem avisar. Vale rodar isso de vez em quando, não só na primeira vez.

---

## 7. O agrupador

```text
Chame o subagente curadoria para fazer o agrupador.py. Comece sem IA, só palavra-chave, com acento e plural normalizados. Crie um interesses.txt de exemplo com "inteligência artificial, economia do Brasil, Fórmula 1". Mostre na tela os assuntos encontrados com a quantidade de manchetes de cada um.
```

Começar sem IA é deliberado: o app precisa funcionar para quem não tem chave de IA nenhuma. A IA melhora o agrupamento, mas nunca pode ser obrigatória.

---

## 8. Ligar a API de verdade

```text
Agora tire o --seco de uma rodada e busque de verdade os 3 assuntos mais fortes. Antes de chamar, me mostre quantas buscas vão ser gastas e quantas sobram no dia.
```

---

## 9. A página

```text
Faça a página web: cada assunto como um cartão, com as manchetes que o formaram, o nome de cada veículo com link para a matéria, e até 3 vídeos com canal, data e duração. Vídeo abre no YouTube. Sem framework.
```

---

## 10. Comando personalizado e README

Crie `.opencode/command/pauta.md`:

```markdown
---
description: Roda a pauta do dia e mostra o gasto de cota
---
Rode a rodada do dia, mostre os assuntos encontrados, quantas buscas foram gastas e quantas sobraram.
```

E para fechar:

```text
Escreva o README.md em português com instalação em 3 passos, a licença MIT e uma seção explicando os limites de cota. Liste o que ainda não foi testado.
```

---

## A cota, que é o que manda no projeto inteiro

A API do YouTube dá **10.000 pontos por dia** para a maioria das chamadas, mas o `search.list` tem um balde próprio de **100 buscas por dia**. A busca é o recurso escasso, não os pontos.

Por isso o app faz no máximo 8 buscas por rodada, nunca passa de 60 por dia, guarda cache de 24 horas por assunto e tem o **modo `--seco`**, que roda tudo pelo cache sem chamar a API.

O `--seco` é o padrão nos testes, e é o que permite você mexer no código o dia inteiro sem queimar a cota. Quando o projeto tem um recurso limitado assim, criar um modo que funciona sem ele é quase sempre um bom investimento.

---

## Sobre as fontes de notícia

O app só lê feeds RSS declarados no `fontes.json`, e guarda apenas manchete, resumo do feed, data, link e veículo. Nunca o texto da matéria.

Isso não é só educação: é o que mantém o projeto do lado certo do uso de conteúdo de terceiros. Toda notícia exibida mostra o veículo e linka para a matéria original, que é o que o jornal quer em troca.
