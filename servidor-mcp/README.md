# Servidor MCP do TekZoom

Neste vídeo eu criei um servidor MCP do zero. Ele entrega para o seu agente de IA os prompts de todos os vídeos do canal, que ficam aqui neste repositório. Em vez de abrir o GitHub, copiar e colar, você pede ao agente: "lista os prompts do TekZoom" ou "me mostra o prompt do Encarte".

O código do servidor é open source e fica num repositório próprio:

**https://github.com/silotto/mcp-tekzoom-prompts**

---

## O que o servidor oferece

Um servidor MCP pode entregar três coisas para a IA, e este usa as três:

| Tipo | Nome | Para que serve |
| --- | --- | --- |
| Ferramenta | `listar_projetos` | Mostra os projetos, um por vídeo |
| Ferramenta | `buscar_prompts` | Procura um termo nos prompts de todos os projetos |
| Ferramenta | `ler_arquivo` | Lê o `prompts.md`, o `AGENTS.md` ou o `README.md` de um projeto |
| Recurso | `tekzoom://{pasta}/{arquivo}` | Os mesmos arquivos, acessados por endereço |
| Prompt | `usar_projeto` | Pede ao agente para executar os prompts de um projeto, um de cada vez |

---

## Como usar

O passo a passo completo, para rodar no seu computador ou na sua VPS, está no README do repositório do servidor. Lá também estão as configurações prontas para o Antigravity e para o OpenCode.

Se você criar o seu próprio servidor a partir deste, troca o repositório de prompts pelo seu e conta nos comentários do vídeo o que saiu.
