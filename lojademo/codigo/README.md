# LojaDemo

## AVISO

Este projeto tem falhas de seguranca plantadas de proposito, como exercicio
de revisao de codigo com IA. Nao use em producao e nao copie trechos dele
para projetos reais.

Sao 15 problemas. O gabarito esta em ../GABARITO.md, fora desta pasta de
proposito: rodando o OpenCode aqui dentro, ele nao enxerga a resposta.

API de uma loja pequena: cadastro de clientes, catalogo de produtos, pedidos e
baixa de estoque. Feita em Python com Flask e SQLite, sem banco externo.

## Instalacao

```bash
pip install -r requirements.txt
python seed.py
python app.py
```

O servidor sobe em `http://localhost:5000`.

## Rotas

| Metodo | Rota | O que faz |
| --- | --- | --- |
| GET | /saude | Diz se a API esta no ar |
| POST | /clientes | Cadastra um cliente |
| POST | /login | Faz login e devolve o token |
| GET | /produtos?pagina=1 | Lista os produtos |
| GET | /produtos/busca?q=termo | Busca produtos |
| POST | /pedidos | Cria um pedido |
| GET | /pedidos?pagina=1 | Lista os pedidos com cliente e produto |
| DELETE | /pedidos/{id} | Cancela um pedido |
| GET | /admin/clientes | Lista os clientes, so para o administrador |

## Exemplo

```bash
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -d '{"email":"ana@exemplo.com.br","senha":"ana123"}'

curl http://localhost:5000/produtos?pagina=1
```

Para criar um pedido, use o token que o login devolveu:

```bash
curl -X POST http://localhost:5000/pedidos \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer SEU_TOKEN" \
  -d '{"produto_id":1,"quantidade":2}'
```

## Estrutura

- `app.py` rotas da API
- `auth.py` cadastro, login e sessao
- `db.py` acesso ao banco
- `pedidos.py` regras de negocio dos pedidos
- `config.py` configuracoes
- `seed.py` popula o banco com dados de exemplo
