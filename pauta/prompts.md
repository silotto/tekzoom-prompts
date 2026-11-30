# Pauta — prompts na ordem de uso

Curadoria diária: lê manchetes dos grandes jornais por RSS, descobre os assuntos do dia e acha no YouTube os vídeos que explicam cada um.

Este é o projeto em que entram os **subagentes**. O `AGENTS.md` está [aqui](./AGENTS.md) e os três subagentes em [`.opencode/agents/`](./.opencode/agents/).

---

## 1. Antes de abrir o OpenCode

Crie a pasta `pauta`, coloque a chave da API do YouTube no `.env` como `YOUTUBE_API_KEY` e rode `opencode --version`, anotando o número para dizer no vídeo.

---

## 2. `/init` e o AGENTS.md

Rode `/init`, apague o que ele gerou e cole o conteúdo do `AGENTS.md` deste diretório.

---

## 3. Criar o time de subagentes

Essa ordem importa: os subagentes precisam existir antes de você pedir qualquer coisa a eles.

```text
Leia o AGENTS.md. Crie os três subagentes em .opencode/agents/: fontes, curadoria e youtube. Vou colar o conteúdo de cada um. Depois liste os agentes que você enxerga, para eu confirmar que foram reconhecidos.
```

Cole os três arquivos de [`.opencode/agents/`](./.opencode/agents/).

> Como se chama um subagente: **não existe @mention**. Você pede em português normal, citando o nome:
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

Esse é o momento mais vendável do vídeo: dois especialistas trabalhando juntos.

---

## 6. A prova dos feeds

```text
Rode o scripts/testar_fontes.py e me diga quais feeds responderam. Tire do fontes.json os que falharam e me diga quais foram.
```

Feed de jornal muda de endereço sem avisar. Testar antes de gravar evita o vexame ao vivo.

---

## 7. O agrupador

```text
Chame o subagente curadoria para fazer o agrupador.py. Comece sem IA, só palavra-chave, com acento e plural normalizados. Crie um interesses.txt de exemplo com "inteligência artificial, economia do Brasil, Fórmula 1". Mostre na tela os assuntos encontrados com a quantidade de manchetes de cada um.
```

---

## 8. Ligar a API de verdade

Aqui a cota começa a ser gasta.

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

## A conta da cota, que manda em todo o projeto

A API do YouTube dá **10.000 pontos por dia** para a maioria das chamadas, mas o `search.list` tem um balde próprio de **100 buscas por dia**. A busca é o recurso escasso, não os pontos.

Por isso o app faz no máximo 8 buscas por rodada, nunca passa de 60 por dia, guarda cache de 24 horas por assunto e tem o modo `--seco`, que roda tudo sem chamar a API. O `--seco` é o padrão nos testes — é o que deixa você ensaiar o vídeo sem queimar a cota do dia da gravação.
