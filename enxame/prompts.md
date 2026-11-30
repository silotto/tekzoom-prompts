# Enxame — um jogo completo, com um prompt só

Um jogo de arena que roda no navegador: você no centro, inimigos chegando em ondas, tiro no mouse. Visual neon sobre fundo preto, com rastro, partículas e a tela tremendo nas explosões.

O desafio é o formato: **um prompt, um enter, zero linhas de código escritas à mão.** Sem `/init`, sem `AGENTS.md`, sem modo plan. Pasta vazia e um texto.

> Correção: no prompt original estava "invencerível". Aqui está "invencível". Não muda o resultado, mas não faz sentido manter o erro.

---

## O prompt

```text
Crie um jogo completo chamado Enxame, em um único arquivo jogo.html que eu possa abrir com dois cliques, sem servidor e sem internet.

Não me faça perguntas. Tome todas as decisões e construa.

O JOGO
Jogo de arena visto de cima. O jogador fica no meio da tela, anda com WASD e com as setas, mira com o mouse e atira segurando o botão. Inimigos entram pelas bordas e vêm atrás do jogador.

Quatro tipos de inimigo, cada um com cor e formato próprios:
- comum: anda devagar e direto
- veloz: fraco, mas rápido e em zigue-zague
- tanque: grande, lento, aguenta vários tiros
- divisor: ao morrer vira dois inimigos pequenos

Ondas: a cada onda entram mais inimigos e mais rápidos. Mostre o número da onda na tela quando ela começa.

O jogador tem 3 vidas e fica invencível por 1 segundo depois de tomar dano, piscando.

De vez em quando cai um item: tiro triplo, tiro rápido ou câmera lenta, cada um durando alguns segundos.

Pontuação com multiplicador: matar sem tomar dano aumenta o multiplicador, tomar dano zera. Guarde o recorde no navegador.

O VISUAL
Estilo vetorial neon sobre fundo preto. Formas desenhadas com traço brilhante, usando shadowBlur, sem nenhuma imagem.
Uma cor forte por tipo de inimigo e uma cor para o jogador.
Fundo com uma grade bem discreta.
Rastro: em vez de limpar a tela, pinte um preto semitransparente por cima a cada quadro, para tudo deixar rastro.

O CAPRICHO, que é a parte mais importante
Isso aqui é o que separa um jogo sem graça de um jogo gostoso de jogar:
- partículas quando o tiro acerta, quando o inimigo morre e quando o jogador toma dano
- a tela treme nas explosões, mais forte nas maiores
- o inimigo pisca branco por dois quadros quando leva tiro e é empurrado para trás
- clarão curto na ponta da arma a cada tiro
- câmera lenta por meio segundo quando o jogador morre
- o número da pontuação dá um pulinho quando sobe

O SOM
Todo som gerado por código com Web Audio, sem nenhum arquivo. Tiro, explosão, dano e item. Um botão de mudo no canto.

AS TELAS
Tela inicial com o nome do jogo, os controles e "clique para começar".
Tela de fim com a pontuação, o recorde e "clique para jogar de novo".
Pausa com Esc ou P.

O TÉCNICO
- HTML, CSS e JavaScript puro num arquivo só. Nenhuma biblioteca, nenhum arquivo externo, nenhuma chamada de rede.
- Canvas 2D ocupando a janela inteira, funcionando quando eu redimensiono.
- Movimento baseado no tempo entre quadros, para ficar igual em qualquer monitor.
- Tem que rodar liso com mais de 150 coisas na tela ao mesmo tempo.
- Código organizado em funções curtas, com comentários em português.

O QUE NÃO FAZER
- Não copie nenhum jogo existente. Isso é um jogo original de inspiração retrô.
- Não use nome, personagem, música ou arte de nenhuma marca ou jogo conhecido.
- Nada de pulo nem plataforma.

Quando terminar, me diga em uma linha como abrir e quais são os controles.
```

---

## Por que o prompt é assim

Essa é a parte que dá para levar para os seus próprios prompts.

**A seção do capricho é a mais importante, e é a que quase ninguém escreve.** Partícula no impacto, tela tremendo, inimigo piscando branco ao levar tiro: é isso que faz um jogo simples parecer caro. Se você não pedir, sai um jogo que funciona perfeitamente e é completamente sem graça. O mesmo vale fora de jogo — a diferença entre uma interface morta e uma gostosa de usar costuma estar em detalhes que ninguém pede.

**"Não me faça perguntas"** evita que ele pare no meio esperando você responder qual biblioteca usar. Para um prompt único, isso é essencial.

**Arquivo único sem servidor** é o que permite abrir com dois cliques. Nada de instalar, nada de terminal.

**A seção do que não fazer** é curta e específica. "Jogo original de inspiração retrô" é instrução clara; "seja criativo" não é.

---

## O que costuma sair capenga

| Problema | Como aparece no jogo |
| --- | --- |
| Capricho pela metade | Tem partícula, mas a tela não treme, ou o inimigo não pisca ao levar tiro |
| Dificuldade errada | Ou é fácil demais nas primeiras ondas, ou vira impossível na terceira |
| Som estridente | Som gerado por código sai alto e áspero. Teste com fone e ajuste o volume |
| Rastro exagerado | O preto semitransparente fica fraco demais e a tela vira um borrão |
| O divisor | O inimigo que se divide é o que mais quebra, às vezes dividindo infinitamente |

---

## Confira nesta ordem, com o jogo aberto

1. Abre com dois cliques, sem terminal?
2. Anda, mira e atira?
3. A tela treme quando algo explode?
4. Dá para perder?
5. O recorde fica salvo quando você recarrega?
6. Roda liso quando a tela enche de inimigo?

---

## Se vier sem graça, um prompt conserta

Use este, e use **uma vez só**:

```text
O jogo funciona, mas está sem graça de jogar. Sem mudar as regras, capricha na sensação: deixa a tela tremer de verdade nas explosões, bota mais partículas e mais rápidas, faz o inimigo piscar branco e ser empurrado quando leva tiro, e ajusta a primeira onda para ser fácil e a dificuldade subir devagar. Me diga o que você mudou.
```

Repare que ele diz **o que não mexer** ("sem mudar as regras"). Sem isso, o pedido de "melhorar" costuma virar reescrita, e aí você perde o que já estava bom.

---

## Uma expectativa honesta

O resultado varia bastante conforme o modelo que você estiver usando. A base — movimento, tiro, colisão, ondas, pontuação, telas de início e fim — quase sempre sai funcionando. O capricho é que sai pela metade com frequência.

Se o seu ficar diferente do que você viu no vídeo, está normal. O prompt leva ao mesmo lugar, não ao mesmo arquivo.
