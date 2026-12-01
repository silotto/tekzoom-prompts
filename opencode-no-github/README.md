# OpenCode morando no seu GitHub

Dá para instalar um agente dentro do seu repositório. Depois disso você escreve um comentário numa issue começando com `/oc`, e ele tria, revisa, conserta e abre Pull Request. Sem você na frente.

A instalação é um comando. O que ninguém conta é o que vem depois.

---

## Instalando

Na pasta do projeto, com o repositório já no GitHub:

```bash
opencode github install
```

Um assistente instala o GitHub App `opencode-agent` no repositório, cria o workflow e configura o segredo com a sua chave de API.

Depois disso, qualquer comentário em issue ou em revisão de PR que contenha `/oc` ou `/opencode` aciona o agente.

---

## O problema do exemplo oficial

O workflow que a documentação entrega aciona o agente com esta condição, e só com ela:

```yaml
if: contains(github.event.comment.body, '/oc') || contains(github.event.comment.body, '/opencode')
```

Essa linha verifica o **texto** do comentário. Ela não verifica **quem** comentou.

Se o seu repositório é público, isso quer dizer que qualquer pessoa na internet escreve `/oc` numa issue sua e dispara um agente que roda na **sua** chave de API, gastando o **seu** dinheiro.

Não é bug nem pegadinha. Exemplo de documentação é feito para ser curto, não para ser seguro. O problema é que todo mundo copia e cola sem olhar.

---

## A correção, que é uma linha

O arquivo [`opencode-com-trava.yml`](./opencode-com-trava.yml) já vem com ela:

```yaml
if: >-
  (contains(github.event.comment.body, '/oc') || contains(github.event.comment.body, '/opencode'))
  && contains(fromJSON('["OWNER","MEMBER","COLLABORATOR"]'), github.event.comment.author_association)
```

Agora as duas condições precisam ser verdadeiras: o comentário tem o gatilho **e** quem comentou tem vínculo com o repositório. Qualquer outra pessoa escreve `/oc` e o workflow simplesmente não roda.

Os valores de `author_association` que importam:

| Valor | Quem é | Entra? |
| --- | --- | --- |
| `OWNER` | Dono do repositório | Sim |
| `MEMBER` | Membro da organização dona do repositório | Sim |
| `COLLABORATOR` | Quem você deu acesso | Sim |
| `CONTRIBUTOR` | Já teve PR aceito, mas não tem acesso | Não |
| `NONE` | Qualquer pessoa | Não |

`CONTRIBUTOR` fica fora de propósito. Quem teve um PR aceito ano passado não precisa poder gastar a sua chave hoje.

Isso não é paranoia: a [Apache Doris](https://github.com/apache/doris) faz exatamente essa trava no workflow de revisão deles, que roda em produção num repositório enorme.

---

## Antes de ligar isso num repositório público

**Configure limite de gasto na conta do provedor da chave.** Faça isso primeiro, não depois. A trava acima resolve o acionamento por estranho, mas um agente seu num projeto grande também consegue gastar bem mais do que você espera.

**Entenda que você está dando permissão de escrita.** O agente abre Pull Request, e isso é bom: ele não dá merge sozinho. Mas revisar o PR continua sendo trabalho seu. Se você fizer merge de código que ninguém leu, o problema não foi a IA.

---

## Os inputs que valem conhecer

| Input | Para que serve |
| --- | --- |
| `model` | Obrigatório, no formato `provedor/modelo` |
| `agent` | Usa um agente primário seu em vez do padrão |
| `prompt` | Prompt fixo, para gatilhos como `schedule`, que não têm comentário |
| `mentions` | Troca as palavras de acionamento. O padrão é `/opencode,/oc` |
| `variant` | Nível de raciocínio, como `high`, `max` ou `minimal` |
| `use_github_token` | Dispensa o App e usa o `GITHUB_TOKEN` |

O `mentions` vale como camada extra: trocar o gatilho para algo só seu já tira o seu repositório do padrão que todo mundo conhece.

E o `prompt` combinado com o gatilho `schedule` permite uma revisão automática periódica, sem ninguém pedir.

---

## Exemplo de pedido numa issue

```
/oc Revise a pasta lojademo/codigo e liste os problemas de segurança que
encontrar, separados por gravidade, com arquivo e função em cada um.
```

E depois, no mesmo thread:

```
/oc Conserte os três problemas mais graves que você listou e abra um Pull
Request. Um commit por problema.
```

A pasta [`lojademo`](../lojademo/) deste repositório é um bom alvo de teste: ela tem 15 problemas plantados de propósito, com [gabarito](../lojademo/GABARITO.md) para você conferir o que o agente achou e o que deixou passar.

---

## Fontes

- [Documentação da integração com GitHub](https://opencode.ai/docs/github/)
- [Workflow de revisão da Apache Doris](https://github.com/apache/doris/blob/master/.github/workflows/opencode-review.yml)
- [author_association na API do GitHub](https://docs.github.com/en/graphql/reference/enums#commentauthorassociation)
