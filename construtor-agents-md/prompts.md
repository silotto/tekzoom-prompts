# Construtor de AGENTS.md

Esta pasta tem o prompt que construiu uma ferramenta para escrever `AGENTS.md`. Um arquivo `index.html` só, que abre com dois cliques, sem servidor, sem internet e sem nenhuma biblioteca.

Foi feita com **um prompt só**, do começo ao fim. É ele que está aqui embaixo, inteiro, do jeito que foi usado.

---

## Por que uma ferramenta para isso

`AGENTS.md` é o arquivo que o agente de código lê antes de cada tarefa. É nele que você diz qual é a arquitetura, quais tecnologias ele pode usar, como rodar, como testar e, principalmente, o que ele nunca deve fazer.

O problema é que quase todo mundo escreve esse arquivo na pressa. E na pressa saem frases como "escreva código limpo" ou "siga boas práticas". Compare:

- Ruim: "escreva um código bom"
- Boa: "HTML e CSS puros, sem framework e sem build"

A primeira não muda nada, porque ninguém escreve código ruim de propósito. A segunda muda o arquivo que sai do outro lado.

A parte que mais fica de fora é a das **proibições**, e é justamente a que mais rende. É por falta dela que tanta gente acaba subindo chave de API e `.env` para o repositório sem perceber: o agente não sabe que aquilo é segredo, porque ninguém disse.

A ferramenta resolve isso fazendo as perguntas certas, na ordem certa, e montando o arquivo pronto para você colar.

---

## O prompt

Abra o OpenCode numa **pasta vazia**. Sem `/init` e sem `AGENTS.md`, de propósito: a ideia é ver o que sai de um prompt só.

```
Crie uma ferramenta chamada Gerador de AGENTS.md, em um único arquivo index.html que eu abra com dois cliques, sem servidor, sem internet e sem nenhuma biblioteca.

Nao me faca perguntas. Tome todas as decisoes e construa.

O PROBLEMA QUE ELA RESOLVE
AGENTS.md e o arquivo que um agente de codigo le antes de cada tarefa. Quem escreve na pressa coloca frases vagas tipo "escreva codigo limpo", que nao mudam nada. A ferramenta faz as perguntas certas e monta um arquivo com regras especificas e verificaveis.

COMO FUNCIONA
Uma coluna de perguntas a esquerda e, a direita, o AGENTS.md sendo montado ao vivo conforme eu respondo. Botao de copiar e botao de baixar como AGENTS.md.

AS PERGUNTAS, nesta ordem
1. Nome do projeto e uma frase do que ele e.
2. Linguagem e versao minima.
3. Framework, com a opcao "nenhum, sem build" bem visivel.
4. Estrutura de pastas: campo de texto livre, uma pasta por linha, com o que cada uma faz.
5. Idioma do codigo e dos comentarios.
6. Como rodar o projeto: o comando exato.
7. Como testar: o comando exato, e o que significa estar passando.
8. Dependencias permitidas: lista. Com uma caixa "nao instalar nada novo sem eu aprovar".
9. Segredos: onde ficam e o que nunca pode ir para o repositorio.
10. Proibicoes: campo de texto livre, uma por linha.
11. Caixas de regras prontas, que eu marco:
   - Nao dizer que algo funciona sem ter rodado
   - Mudanca grande: usar o modo plan antes
   - Funcoes curtas, com comentarios
   - Toda etapa termina com um jeito de testar
   - Nao copiar codigo, nome ou arte de outro produto
   - Se nao tiver certeza, dizer que nao tem certeza em vez de afirmar

OS MODELOS PRONTOS
No topo, botoes que preenchem tudo de uma vez para tipos comuns de projeto:
- Site estatico (HTML, CSS e JS puros, sem build)
- API em Python (Flask ou FastAPI, com SQLite)
- Extensao do Chrome (Manifest V3, sem framework)
- Script de linha de comando em Node
- Projeto que consome API de terceiro com limite de cota

Cada modelo preenche as perguntas com valores sensatos e com proibicoes que fazem sentido para aquele tipo. No modelo da extensao, por exemplo, ja entra a proibicao de fazer chamada de rede. No modelo que consome API, ja entra a regra de dizer quanto custa de cota antes de cada chamada nova.

A SAIDA
Markdown limpo, em secoes: titulo e uma frase, Arquitetura, Como rodar, Como testar, Dependencias, Seguranca, Proibicoes, Como trabalhar.
So escreve a secao se eu respondi algo nela. Nada de secao vazia e nada de texto de exemplo sobrando.
No rodape do arquivo gerado, uma linha dizendo que ele foi montado com o Gerador de AGENTS.md.

O VISUAL
Tema escuro, duas colunas, confortavel de ler. A coluna da direita com fonte de codigo e rolagem propria.
No celular, as colunas viram uma embaixo da outra.
Quando eu clico em copiar, o botao confirma por dois segundos.

O QUE NAO ESQUECER
- Guarde minhas respostas no navegador, para eu nao perder se recarregar.
- Um botao de limpar tudo, que pede confirmacao na propria pagina.
- Contador de caracteres do arquivo gerado, com um aviso quando passar de 4000, porque AGENTS.md gigante vira ruido e o agente passa a ignorar partes dele.

O TECNICO
- HTML, CSS e JavaScript puro num arquivo so. Nenhuma biblioteca, nenhum arquivo externo, nenhuma chamada de rede.
- Funcoes curtas, comentarios em portugues.
- Envolva a leitura e a escrita no navegador em try/catch, porque em janela anonima isso falha.

Quando terminar, me diga em uma linha como abrir e o que testar primeiro.
```

Uma observação, para você não achar que pegou o prompt errado: no vídeo a ferramenta é chamada de **construtor**, e no prompt ela se chama **Gerador de AGENTS.md**. É a mesma coisa. O prompt foi escrito antes da gravação e o nome mudou na boca, não no arquivo. Se quiser, troque a palavra nas duas linhas em que ela aparece e a ferramenta nasce com o outro nome.

---

## Por que o prompt é desse tamanho

Vale olhar o prompt como exemplo de escrita, não só copiar. Quatro escolhas dentro dele fazem a diferença entre uma ferramenta que serve e uma que fica pela metade:

**"Nao me faca perguntas. Tome todas as decisoes e construa."** Sem essa linha, o agente para na primeira dúvida e devolve uma lista de perguntas para você. Isso é ótimo quando você quer decidir junto, e é péssimo quando você quer o resultado de uma vez.

**As perguntas vêm numeradas, na ordem.** Não foi pedido "faça um formulário sobre o projeto". Foram listadas as onze perguntas, uma por uma. O agente não tem como adivinhar que a pergunta sobre segredos é a mais importante de todas.

**Os modelos prontos vêm com as proibições já definidas.** O prompt não pede só "modelos para tipos de projeto". Ele diz que no modelo da extensão do Chrome já entra a proibição de chamada de rede. Essa é a parte que o agente não inventaria sozinho, porque depende de conhecer o problema.

**O aviso de 4000 caracteres.** Essa regra existe porque `AGENTS.md` gigante vira ruído e o agente passa a ignorar partes dele. É uma ferramenta avisando sobre o limite da própria coisa que ela produz. Nenhum agente colocaria isso por conta.

A lição que dá para levar: o prompt não descreve uma tela, descreve um **problema** e as decisões que você já tomou sobre ele.

---

## Depois que a ferramenta estiver pronta

1. Abra o `index.html` com dois cliques. Não precisa de servidor.
2. Clique num modelo pronto, o de site estático serve bem, e veja a coluna da direita se preencher.
3. Vá até a seção de proibições e leia o que o modelo colocou lá. É a parte que você mais vai querer editar.
4. Baixe como `AGENTS.md` e coloque na raiz do seu projeto.

Funciona para OpenCode, Claude Code, Antigravity ou qualquer agente que leia `AGENTS.md`.

---

## O que costuma dar errado

**A ferramenta sai com biblioteca mesmo você pedindo sem.** Acontece. Peça de novo, apontando o arquivo: "tire a referência ao CDN e reescreva essa parte em JavaScript puro". Se tiver pressa, use `/undo` e refaça o pedido com a proibição mais no começo do prompt.

**As respostas não ficam salvas ao recarregar.** O armazenamento do navegador falha em janela anônima, e por isso o prompt pede `try/catch` nessa parte. Se o agente deixou sem, peça: "envolva a leitura e a escrita no navegador em try/catch e faça a página funcionar normalmente quando isso falhar".

**O resultado não vai sair idêntico ao do vídeo.** O modelo muda, a versão do OpenCode muda, e cada rodada é diferente. O prompt leva você para o mesmo lugar, não para o mesmo arquivo.
