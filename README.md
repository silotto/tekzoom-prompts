# Prompts do TekZoom

Aqui estão os prompts que aparecem nos vídeos do canal, inteiros e do jeito que foram usados. Nada de prompt genérico de "aja como um especialista": são os textos reais que foram para o OpenCode e viraram projeto funcionando.

Se você assistiu a um vídeo e quer fazer o mesmo na sua máquina, é só abrir a pasta dele, copiar e colar na ordem.

Canal: [youtube.com/@tekzoom](https://www.youtube.com/@tekzoom) · [tekzoom.com.br](https://tekzoom.com.br)

---

## Por onde começar

Se você nunca usou o OpenCode, comece por [primeiros-passos](./primeiros-passos/). São os quatro recursos que mudam tudo: `/init`, `AGENTS.md`, modo plan e modo build. Os outros projetos partem do princípio de que você já conhece esses quatro.

---

## Os projetos

| Pasta | O que você vai construir | O que aprende no caminho |
| --- | --- | --- |
| [primeiros-passos](./primeiros-passos/) | Uma página de links, simples de propósito | `/init`, AGENTS.md, plan e build |
| [contador-de-tokens](./contador-de-tokens/) | Extensão do Chrome que estima tokens e custo de um texto | Comando personalizado e `/undo` |
| [matine](./matine/) | Catálogo de filmes gratuitos e legais do YouTube | Trabalhar dentro de regras que não podem ser quebradas |
| [mesalivre](./mesalivre/) | Seu tablet Android virando mesa digitalizadora no Windows | Testar primeiro a parte que pode não funcionar |
| [pauta](./pauta/) | Curadoria diária: RSS dos jornais vira vídeo do YouTube | **Subagentes**: vários especialistas em paralelo |
| [enxame](./enxame/) | Um jogo de arena completo, com um prompt só | O que escrever para o resultado não sair sem graça |
| [lojademo](./lojademo/) | Nada: aqui você revisa um projeto com 15 falhas plantadas | Revisão de código com IA, e o que ela inventa |
| [encarte](./encarte/) | Site de ofertas com cara de encarte de supermercado | Direção visual forte e bot do Telegram |
| [quantas-horas](./quantas-horas/) | Extensão do Chrome que mostra preço em horas de trabalho | Extensão MV3, shadow DOM e privacidade de verdade |
| [opencode-no-github](./opencode-no-github/) | Um agente morando no seu repositório, acionado por comentário | GitHub Actions, e quem pode acionar o agente |
| [construtor-agents-md](./construtor-agents-md/) | Uma ferramenta que escreve o seu `AGENTS.md`, num arquivo HTML só | Como escrever um prompt que entrega de uma vez |
| [skills-open-source](./skills-open-source/) | Nada: aqui você instala 5 skills prontas no seu agente | Superpowers, UI UX Pro Max, Impeccable, Planning with Files e Caveman |
| [termos-de-ia](./termos-de-ia/) | Nada: aqui você abre uma página e entende 9 termos de IA | Token, contexto, embedding, RAG, tool calling, MCP, agente, skill, alucinação |
| [novembro-em-resumo](./novembro-em-resumo/) | Nada: é o índice dos 13 vídeos de novembro, com o tempo de cada um no resumo | Achar o vídeo que você perdeu e a pasta de prompts dele |

---

## Como usar qualquer uma das pastas

O caminho é sempre o mesmo:

1. Crie uma pasta vazia para o projeto e abra o OpenCode dentro dela.
2. Rode `/init`, apague o que ele gerar e cole o `AGENTS.md` da pasta aqui.
3. Abra o `prompts.md` e vá colando um prompt por vez, na ordem.

Dois avisos honestos. O primeiro: o resultado **não vai sair idêntico ao do vídeo**. O modelo muda, a versão do OpenCode muda, e cada rodada é diferente. O prompt leva você para o mesmo lugar, não para o mesmo arquivo. O segundo: quando algo sair errado, isso é parte do processo. Cada pasta tem uma seção do que costuma dar errado e como contornar.

---

## O que é o AGENTS.md e por que ele importa tanto

O `AGENTS.md` não é documentação para humano ler. É o texto que o agente lê **antes de cada tarefa**, em toda tarefa.

Isso resolve dois problemas. Ele esquece o que você falou três mensagens atrás, e você cansa de repetir as mesmas instruções. O que está no `AGENTS.md` não precisa ser repetido nunca mais.

É também onde ficam os limites que não podem ser quebrados. No [matine](./matine/), por exemplo, a regra de sempre reproduzir pelo player oficial do YouTube está lá porque é ela que separa um catálogo legal de pirataria. No [quantas-horas](./quantas-horas/), a regra de nunca fazer chamada de rede está lá porque é ela que faz a extensão ser confiável.

Se escrever esse arquivo na mão te travar, a pasta [construtor-agents-md](./construtor-agents-md/) tem o prompt de uma ferramenta que faz as perguntas certas e monta o arquivo para você.

---

## Três coisas que dá para levar para os seus próprios prompts

**Peça a sensação, não só a regra.** No [enxame](./enxame/) existe uma seção inteira só sobre o que faz o jogo ser gostoso de jogar: partícula no impacto, tela tremendo na explosão, inimigo piscando branco ao levar tiro. Sem pedir isso, sai um jogo que funciona e é completamente sem graça. Vale para qualquer coisa, não só jogo.

**Faça primeiro a parte que pode não funcionar.** No [mesalivre](./mesalivre/), a primeira etapa é só injetar a caneta no Windows, com um script de teste isolado. Se aquilo não funcionasse, nada do resto adiantaria. É mais fácil descobrir isso no começo do que depois de três horas de código.

**Diga o que não fazer.** Quase todo `AGENTS.md` aqui tem uma seção de proibições, e ela costuma render mais que a de requisitos. "Nunca copie código de outro app", "nunca faça chamada de rede", "não diga que funciona sem ter rodado".

---

## Licença

[MIT](./LICENSE). Use, modifique e publique à vontade, inclusive comercialmente. Se construir algo a partir daqui, manda para a gente, dá gosto de ver.

Uma ressalva sobre a pasta [lojademo](./lojademo/): aquele projeto tem falhas de segurança plantadas de propósito, para servir de exercício. Não use em produção e não aproveite trechos dele em projeto real.
