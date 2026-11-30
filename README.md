# Prompts do TekZoom

Os prompts que eu uso nos vídeos do canal, do jeito que eu uso. Nada de prompt genérico de "aja como um especialista": são os textos reais que foram para o OpenCode e viraram projeto funcionando na tela.

Cada pasta tem o `AGENTS.md` do projeto e os prompts na ordem em que foram usados, com o motivo de cada parte estar ali.

Canal: [youtube.com/@tekzoom](https://www.youtube.com/@tekzoom) · [tekzoom.com.br](https://tekzoom.com.br)

---

## Os projetos

| Projeto | O que é | O que o vídeo ensina |
| --- | --- | --- |
| [matine](./matine/) | Catálogo de filmes gratuitos e legais do YouTube | `/init`, AGENTS.md, modo plan e build, comando personalizado, `/undo` |
| [mesalivre](./mesalivre/) | Tablet Android virando mesa digitalizadora no Windows | Quebrar o trabalho em etapas e testar a parte arriscada primeiro |
| [pauta](./pauta/) | Curadoria diária: RSS dos jornais vira vídeo do YouTube | **Subagentes**: três especialistas trabalhando em paralelo |
| [enxame](./enxame/) | Um jogo de arena completo, num prompt só | O que escrever no prompt para o resultado não sair sem graça |
| [lojademo](./lojademo/) | Projeto com 15 falhas plantadas de propósito | Revisão de código com IA, e quantos problemas ela inventa |
| [encarte](./encarte/) | Curadoria de ofertas de Black Friday | Direção visual forte e bot do Telegram com GitHub Actions |
| [quantas-horas](./quantas-horas/) | Extensão do Chrome: preço em horas de trabalho | Extensão MV3, shadow DOM e a regra de nunca chamar a rede |

---

## Como usar

Cada pasta funciona sozinha. O caminho é sempre o mesmo:

1. Crie uma pasta vazia para o projeto e abra o OpenCode nela.
2. Rode `/init` e substitua o que ele gerar pelo `AGENTS.md` da pasta aqui.
3. Siga o `prompts.md` na ordem, colando um prompt por vez.

O `AGENTS.md` é o que mais muda o resultado. Ele não é documentação: é a regra que o agente lê antes de cada tarefa. É onde ficam as coisas que você não quer ter que repetir em todo prompt, e é onde ficam os limites que não podem ser quebrados.

---

## Três coisas que aprendi escrevendo estes prompts

**Peça a sensação, não só a regra.** No [enxame](./enxame/), a seção do capricho (partícula, tela tremendo, piscada branca no impacto) é o que separa um jogo que funciona de um jogo gostoso de jogar. Sem pedir, sai funcional e morto.

**Faça primeiro a parte que pode não funcionar.** No [mesalivre](./mesalivre/), a primeira etapa é só a injeção de caneta no Windows, com um script de teste. Se aquilo não funcionasse, nada do resto importava.

**Diga o que não fazer.** Quase todo `AGENTS.md` aqui tem uma seção de proibições, e ela costuma ser mais útil que a de requisitos. "Nunca copie código de outro app", "nunca faça chamada de rede", "não diga que funciona sem ter rodado".

---

## Licença

[MIT](./LICENSE). Pode usar, mudar e publicar à vontade, inclusive comercialmente. Se ajudar, me marca que eu gosto de ver.

Um aviso sobre a [lojademo](./lojademo/): aquele projeto tem falhas de segurança plantadas de propósito. Não use em produção e não copie trechos dele para projetos reais.
