# Contador de tokens e custo — extensão do Chrome

Você seleciona um texto em qualquer página, clica no ícone da extensão, e ela diz quantos tokens aquilo tem e quanto custaria em cada modelo. Sem IA e sem internet: a conta é feita no seu navegador.

O `AGENTS.md` está [aqui](./AGENTS.md).

---

## O que ela faz, e o que ela não faz

Ela estima tokens a partir da contagem de caracteres, calcula o custo em dólar e em real, e mostra quanto da janela de contexto aquele texto ocupa.

**A contagem é uma estimativa, e isso não é um detalhe.** Tokenização de verdade depende do tokenizador de cada modelo, que não roda offline. A regra de dividir caracteres por 3,5 chega perto para português, mas erra. Por isso a palavra "estimativa" fica na tela ao lado do número: uma ferramenta que mente sobre a própria precisão é pior que não ter ferramenta.

Também não faz nenhuma chamada de rede. O texto que você seleciona não sai do seu navegador, o que importa quando você está medindo um documento que não é público.

---

## Passo 1: `/init` e o AGENTS.md

Crie a pasta, abra o OpenCode nela, rode `/init` e substitua o conteúdo pelo [`AGENTS.md`](./AGENTS.md) desta pasta.

---

## Passo 2: modo plan

Aperte `Tab` para entrar no **plan** e cole:

```text
Quero criar uma extensão para o Chrome (Manifest V3) que estima tokens e custo de um texto selecionado na página, sem usar IA e sem chamadas de rede.

Fluxo: eu seleciono um texto em qualquer página, clico no ícone da extensão e o popup mostra o resultado na hora.

Popup:
- Ao abrir, lê o texto selecionado da aba ativa (chrome.scripting.executeScript com activeTab).
- Mostra caracteres, palavras e tokens estimados, com a palavra "estimativa".
- Tabela com uma linha por modelo: nome, custo de entrada em USD e em BRL, e uma barra com a porcentagem da janela de contexto usada (verde até 50%, amarelo até 80%, vermelho acima).
- Se não houver texto selecionado, mostra uma mensagem simples pedindo para selecionar um texto.

Página de opções:
- Editar caracteres por token (padrão 3.5), cotação do dólar (padrão 5.50) e a lista de modelos (nome, preço de entrada por milhão em USD, janela de contexto em tokens), com botões para adicionar, remover e restaurar os padrões.

Siga o AGENTS.md. Não escreva código ainda. Entregue um plano com a lista de arquivos, a responsabilidade de cada um e a ordem de implementação.
```

Leia o plano antes de aprovar.

---

## Passo 3: modo build

`Tab` de novo para voltar ao **build**:

```text
Execute o plano. Crie todos os arquivos. Crie também uma página de teste chamada teste.html com um parágrafo de exatamente 3500 caracteres, gerado por um script que repete uma frase até chegar nesse tamanho. No final, me diga como carregar a extensão no Chrome.
```

A página de teste com tamanho exato é o detalhe que faz a diferença: com 3.500 caracteres e 3,5 caracteres por token, você espera 1.000 tokens. Se a extensão mostrar outro número, tem erro de conta — e você descobre isso em dois segundos, não depois.

---

## Passo 4: carregar e conferir

1. Abra `chrome://extensions`
2. Ligue o **modo desenvolvedor**
3. **Carregar sem compactação**, apontando para a pasta do projeto

Abra o `teste.html`, selecione o parágrafo inteiro e clique no ícone. Deve dar perto de 1.000 tokens.

> A extensão não funciona em páginas `chrome://`. Isso é limitação do próprio Chrome, não bug do código: nenhuma extensão tem permissão de rodar ali.

---

## Passo 5: comando personalizado

Comando personalizado é um atalho seu, que vira um `/comando` dentro do OpenCode. Peça:

```text
Crie um comando customizado chamado /novomodelo, em um arquivo markdown dentro da pasta de comandos do opencode neste projeto. Ele recebe três argumentos: nome do modelo, preço de entrada por milhão em USD e janela de contexto em tokens. Deve adicionar o modelo à lista padrão da extensão e mostrar um resumo do que mudou.
```

Confira o arquivo gerado em `.opencode/command/` e depois use:

```
/novomodelo "Modelo X" 3 500000
```

Vale para qualquer tarefa repetitiva do seu projeto: rodar a suíte de testes, gerar um changelog, subir uma migração.

---

## Passo 6: quando a IA faz besteira

Peça uma mudança ruim de propósito, só para ver o mecanismo funcionando:

```text
Simplifique o cálculo do custo: use o preço direto por token, sem dividir por 1 milhão.
```

Os custos vão ficar absurdos. Abra o `teste.html`, veja o número errado na tela, e desfaça:

```
/undo
```

Depois peça o conserto com a conferência junto:

```text
Volte o cálculo do custo para tokens dividido por 1.000.000 e multiplicado pelo preço por milhão. Confira com o teste.html: 1.000 tokens no Sonnet 5.5 devem custar US$ 0,002.
```

Repare no formato desse último prompt: ele não pede só a correção, pede **o número que tem que aparecer**. Prompt com critério de aceite verificável é o que evita a resposta "pronto, corrigido" sem nada ter sido corrigido.

---

## Preços e cotação ficam desatualizados

Os preços no `AGENTS.md` eram os da época do vídeo, e a cotação do dólar muda todo dia. Por isso os dois são editáveis na página de opções. Antes de confiar num número, confira o preço atual na página oficial do modelo que você usa.
