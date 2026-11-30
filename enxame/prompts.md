# Enxame — um jogo com um prompt só

O desafio do vídeo: **um prompt, um enter, zero linhas de código escritas à mão.** Sem `/init`, sem `AGENTS.md`, sem modo plan. Pasta vazia e um texto.

> Correção de digitação: no prompt original estava "invencerível". Aqui está "invencível". Não muda o resultado, mas num repositório público não faz sentido manter o erro.

---

## O prompt

Deixe isto num arquivo de texto antes de ligar a câmera. Na gravação você só cola e aperta enter.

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

Três partes fazem a diferença entre um resultado sem graça e um que impressiona.

**A seção do capricho é a mais importante e é a que quase ninguém escreve.** Partícula, tela tremendo e piscada branca no impacto são o que fazem um jogo simples parecer caro. Sem pedir isso, sai um jogo funcional e morto.

**"Não me faça perguntas"** evita que ele pare no meio esperando resposta, que é o que mais atrapalha uma gravação de um prompt só.

**Arquivo único sem servidor** é o que permite abrir com dois cliques na frente da câmera, sem explicar terminal nenhum.

---

## O plano B, que também é um prompt só

Se o jogo vier sem graça, o conserto quase sempre é o mesmo. Use **uma vez só**, porque o formato do vídeo depende disso.

```text
O jogo funciona, mas está sem graça de jogar. Sem mudar as regras, capricha na sensação: deixa a tela tremer de verdade nas explosões, bota mais partículas e mais rápidas, faz o inimigo piscar branco e ser empurrado quando leva tiro, e ajusta a primeira onda para ser fácil e a dificuldade subir devagar. Me diga o que você mudou.
```

---

## O que costuma sair capenga

| Problema comum | Como aparece no jogo |
| --- | --- |
| Capricho pela metade | Tem partícula, mas a tela não treme, ou o inimigo não pisca ao levar tiro |
| Dificuldade errada | Ou é fácil demais nas primeiras ondas, ou vira impossível na terceira |
| Som estridente | O som gerado por código sai alto e áspero. Teste com fone antes de gravar |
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

## Conselho de produção

Rode o prompt uma vez **antes** de ligar a câmera, só para saber o que vem. Depois apague tudo e rode de novo gravando. Você não está enganando ninguém, é o mesmo prompt, mas chega na gravação sabendo onde olhar e onde reagir. Isso economiza mais tempo de edição do que qualquer outra coisa.
