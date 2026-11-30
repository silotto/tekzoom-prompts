# Matinê — catálogo de filmes gratuitos do YouTube

Um catálogo com cara de serviço de streaming, montado só com filmes e séries que estão **de graça e legalmente** no YouTube, em canais oficiais.

O `AGENTS.md` está [aqui](./AGENTS.md).

---

## As 3 regras que não se quebram

Este projeto só é legal porque respeita três coisas. Elas estão no `AGENTS.md` de propósito, porque é ali que o agente lê antes de cada tarefa.

1. **Reproduzir sempre pelo player oficial do YouTube.** Nada de baixar, guardar ou extrair o vídeo.
2. **Nada por cima do player.** Sem moldura, sem botão sobre os controles, sem bloquear anúncio. Quem fez o filme precisa receber.
3. **Só canais oficiais, numa lista escrita à mão.** O `canais.json` é curadoria sua. Nada de sair buscando canal automaticamente.

Sem isso, o projeto deixa de ser um catálogo e vira pirataria. Vale a pena entender o porquê antes de sair mudando: as três regras juntas são o que mantém o uso dentro dos Termos do YouTube.

---

## 1. Criar o AGENTS.md

Crie a pasta, abra o OpenCode nela e rode `/init`. Depois peça:

```text
Substitua o conteúdo do AGENTS.md pelo texto abaixo.
[cole o bloco do AGENTS.md deste diretório]
```

---

## 2. Modo plan — estrutura antes do código

Aperte Tab para entrar no modo plan.

```text
Quero criar o Matinê, um catálogo de filmes e séries gratuitos e legais do YouTube, seguindo o AGENTS.md. Planeje a estrutura de pastas, o formato do canais.json e do catalogo.json, como o script atualizar-catalogo.js vai ler as playlists de uploads e como a interface vai ter fileiras por categoria, filtro por ano e busca. Não escreva código ainda.
```

---

## 3. Modo build — primeiro só os dados

Aperte Tab de novo para voltar ao build.

```text
Execute o plano. Primeiro crie só o canais.json com 3 canais de exemplo e o script scripts/atualizar-catalogo.js. Use o id da playlist de uploads (troque o prefixo UC do id do canal por UU). Leia a chave do .env. Filtre vídeos com mais de 60 minutos. Não crie a interface ainda.
```

Repare na ordem: os dados primeiro, a interface depois. Interface bonita em cima de dado que não existe é tempo perdido.

> **O truque do `UC` virando `UU`:** todo canal do YouTube tem uma playlist automática com todos os uploads, e o id dela é o id do canal com o prefixo trocado. Isso permite listar o canal inteiro sem usar o `search.list`, que tem uma cota bem mais apertada.

---

## 4. A prova real

```text
Rode o script e me mostre quantos filmes entraram no catalogo.json por canal.
```

Se vier zero em algum canal, o problema costuma ser o filtro de duração ou o id do canal errado.

---

## 5. A interface

```text
Agora crie index.html, estilo.css e app.js. Leia o catalogo.json e mostre fileiras horizontais por categoria, filtro por ano, busca por título e página de reprodução com o player oficial em 16:9. Siga as regras legais do AGENTS.md, incluindo o rodapé.
```

Para abrir, sirva a pasta com `python3 -m http.server` ou `npx serve`. Abrir o `index.html` direto com dois cliques não funciona: o navegador bloqueia a leitura do JSON por segurança.

---

## 6. Comando personalizado `/novocanal`

```text
Crie um comando customizado chamado novocanal em .opencode/command/novocanal.md. Ele recebe nome, id do canal e categoria, adiciona o canal ao canais.json e roda o script atualizar-catalogo.js.
```

Depois é só `/novocanal <nome> <id> <categoria>` toda vez que você quiser incluir um canal novo.

---

## A cota da API do YouTube, que é onde a maioria trava

A API dá **10.000 pontos por dia**, mas o `search.list` tem um balde separado de **100 buscas por dia**. A maioria das pessoas descobre isso quando o projeto para de funcionar no meio da tarde.

Por isso este projeto não usa `search.list` em lugar nenhum. Só `playlistItems.list`, `videos.list` e `channels.list`, que consomem dos 10.000 pontos e são suficientes para montar o catálogo inteiro.

A chave da API fica no `.env` e nunca vai para o site nem para o repositório. Se ela vazar, qualquer um gasta a sua cota.

---

## O que costuma dar errado

| Sintoma | Causa provável |
| --- | --- |
| Catálogo vazio | Id do canal errado, ou nenhum vídeo com mais de 60 minutos |
| Erro 403 na API | Chave inválida, ou a API do YouTube não está habilitada no projeto do Google Cloud |
| Página em branco | Você abriu o `index.html` com dois cliques em vez de servir a pasta |
| Vídeo não toca | Aquele vídeo não permite embed. O botão "Assistir no YouTube" existe para isso |
