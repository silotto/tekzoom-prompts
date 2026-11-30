# Matinê — prompts na ordem de uso

Catálogo com cara de serviço de streaming para filmes e séries que estão **de graça e legalmente** no YouTube, em canais oficiais.

O `AGENTS.md` do projeto está [neste diretório](./AGENTS.md).

---

## As 3 regras que não se quebram

Este projeto só é legal porque respeita três coisas, e elas estão escritas no `AGENTS.md` de propósito:

1. **Reproduzir sempre pelo player oficial do YouTube.** Nada de baixar, guardar ou extrair o vídeo.
2. **Nada por cima do player.** Sem moldura, sem botão sobre os controles, sem bloquear anúncio. O criador do filme precisa receber.
3. **Só canais oficiais, numa whitelist.** O `canais.json` é escrito à mão. Nada de sair buscando canal na hora.

Sem isso, o projeto deixa de ser um catálogo e vira pirataria.

---

## 1. Criar o AGENTS.md

Rode `/init` e depois peça:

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

> O truque do `UC` virando `UU`: toda conta do YouTube tem uma playlist automática com todos os uploads, e o id dela é o id do canal com o prefixo trocado. Isso evita o `search.list`, que tem cota própria e bem mais apertada.

---

## 4. A prova real

```text
Rode o script e me mostre quantos filmes entraram no catalogo.json por canal.
```

É aqui que o vídeo prova que funciona, com o `catalogo.json` abrindo na tela.

---

## 5. A interface

```text
Agora crie index.html, estilo.css e app.js. Leia o catalogo.json e mostre fileiras horizontais por categoria, filtro por ano, busca por título e página de reprodução com o player oficial em 16:9. Siga as regras legais do AGENTS.md, incluindo o rodapé.
```

Sirva a pasta com `python3 -m http.server` ou `npx serve` e abra no navegador.

---

## 6. Comando personalizado `/novocanal`

```text
Crie um comando customizado chamado novocanal em .opencode/command/novocanal.md. Ele recebe nome, id do canal e categoria, adiciona o canal ao canais.json e roda o script atualizar-catalogo.js.
```

Depois é só `/novocanal <nome> <id> <categoria>`.

---

## 7. Quando algo sai errado: `/undo`

Peça uma mudança qualquer, veja o OpenCode fazer errado e use `/undo` para desfazer. Vale mostrar isso no vídeo: desfazer é o que deixa a pessoa confortável para experimentar.

---

## Sobre a cota da API do YouTube

O `search.list` tem um balde próprio de **100 buscas por dia**, separado das 10.000 unidades diárias de cota. Por isso o projeto não usa `search.list` em lugar nenhum — só `playlistItems.list`, `videos.list` e `channels.list`.

A chave da API fica no `.env` e nunca vai para o site nem para o repositório.
