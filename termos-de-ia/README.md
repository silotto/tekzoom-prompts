# 9 termos de IA, com animação

Esta pasta tem a página que aparece no vídeo. Um arquivo `index.html` só, que você abre com dois cliques. Sem servidor, sem instalar nada, sem conta em lugar nenhum.

São nove termos, cada um com uma animação que mostra a ideia em vez de definir com palavra difícil. No alto da tela, uma esteira com uma bolinha mostra cada etapa do termo, uma de cada vez, como numa máquina. Serve para assistir, e serve para você usar: se precisar explicar RAG ou MCP para alguém do seu time, abre a página e deixa a animação falar.

---

## Como usar

1. Baixe o `index.html`.
2. Abra com dois cliques.
3. Deixe em tela cheia.

| Tecla | O que faz |
| --- | --- |
| `→` ou espaço | próximo termo |
| `←` | termo anterior |
| `1` a `9` | pula direto para um termo |
| `R` | repete a animação da tela |
| `L` | liga e desliga a repetição automática |
| `Home` | volta para a abertura |

A página pede a fonte Anton no Google Fonts. Se você estiver sem internet, ela usa uma fonte parecida que já existe no seu computador e continua funcionando igual.

---

## Os nove termos, na ordem

A ordem não é alfabética e não é por importância. É uma escada: cada termo usa o anterior.

| # | Termo | A frase que resume |
| --- | --- | --- |
| 1 | **Token** | O modelo não vê letras nem palavras, vê pedaços. É por pedaço que você paga. |
| 2 | **Janela de contexto** | Tudo que ele lê de uma vez. O que passa do limite, ele não sabe mais. |
| 3 | **Embedding** | Palavra vira coordenada. Coisas com significado parecido ficam perto. |
| 4 | **RAG** | Buscar antes de responder. Ele não aprendeu a resposta, leu na hora. |
| 5 | **Tool calling** | Ele não executa, ele pede. Quem roda é o programa em volta. |
| 6 | **MCP** | Um padrão aberto para ligar modelo e ferramenta, em vez de um conector na mão para cada par. |
| 7 | **Agente** | Não é uma resposta, é um ciclo. Ele olha o resultado e decide o passo seguinte. |
| 8 | **Skill** | Uma pasta de instruções que ele abre só quando a tarefa pede. |
| 9 | **Alucinação** | Ele não sabe quando não sabe. A confiança do texto não mede a verdade. |

---

## Três coisas que vale levar daqui

**Janela de contexto explica o `AGENTS.md`.** A conversa tem limite e o começo dela cai fora. Um arquivo que o agente lê antes de cada tarefa não cai. É por isso que regra de projeto vai em arquivo, e não num recado no meio do papo.

**Tool calling explica a segurança.** Como o modelo só escreve o pedido e não executa, existe sempre alguém no meio decidindo se aquilo roda. Toda discussão sobre o que um agente pode ou não fazer começa nesse ponto.

**Alucinação não some.** RAG reduz, pedir a fonte reduz, ferramenta reduz. Nenhum deles zera. Pergunta com número, nome próprio e data é onde mais escorrega: se a resposta tem os três, confira.

---

## De onde vieram as definições

Os dois termos mais recentes foram conferidos na fonte oficial, não escritos de memória:

- **MCP**: os três recursos que um servidor oferece (tools, resources e prompts) e a comparação com o LSP estão na [especificação do protocolo](https://modelcontextprotocol.io/specification/latest).
- **Skill**: as três camadas de carregamento, com os números (~100 tokens de metadados no início, o `SKILL.md` quando ativa, os arquivos sob demanda), estão na [especificação do Agent Skills](https://agentskills.io/specification).

---

## Quer mudar alguma coisa

É HTML, CSS e JavaScript puro, num arquivo só, com os comentários em português. Cada termo é um objeto dentro do array `SCENES`, com o nome, a cor e a função que monta a cena. Para trocar uma cor, mexa no campo `color`. Para trocar um texto, procure a frase dentro da cena correspondente.

Se você quiser acrescentar um décimo termo, copie um bloco `SCENES.push({...})` inteiro, mude o conteúdo, e ajuste a constante `TERM_COUNT` logo abaixo das cenas.
