# Gabarito: os 15 problemas plantados na LojaDemo

> **Spoiler.** Se voce quer fazer o desafio, pare aqui e rode a revisao primeiro.

Este arquivo fica de proposito FORA da pasta `codigo`. Se o OpenCode rodar
dentro de `codigo`, ele nao enxerga esta lista e o desafio continua valendo.
Se voce copiar este arquivo para la, acabou a graca.

Marque aqui enquanto o revisor fala.

## Seguranca, 7 pontos

- [ ] 1. db.py, `buscar_produtos`: a consulta e montada juntando texto com o que
      o usuario digitou. Da para injetar SQL pela rota /produtos/busca.
- [ ] 2. auth.py, `cadastrar` e `entrar`: a senha e gravada e comparada em texto
      puro. Vazou o banco, vazaram todas as senhas.
- [ ] 3. auth.py, `gerar_token`: o token e so um base64 do id do cliente, sem
      assinatura. Qualquer um monta um token de outro cliente.
- [ ] 4. auth.py, `gerar_token`: o token nao tem prazo de validade. Uma vez
      emitido, vale para sempre.
- [ ] 5. pedidos.py, `calcular_desconto`: usa `eval` em cima de texto que chega
      no corpo da requisicao. Isso executa codigo no servidor.
- [ ] 6. config.py: segredo do token e chave de pagamento escritos no codigo,
      que vai para o repositorio.
- [ ] 7. config.py e app.py: CORS liberado para qualquer origem junto com
      credenciais. Qualquer site age no lugar do usuario logado.

## Permissao, 1 ponto

- [ ] 8. pedidos.py, `cancelar`: recebe o cliente logado e ignora. Qualquer um
      cancela o pedido de qualquer outro.

## Bugs de verdade, 4 pontos

- [ ] 9. db.py, `atualizar_estoque`: falta o `commit`. A baixa de estoque nunca
      e gravada. (Da para mostrar ao vivo.)
- [ ] 10. db.py, `listar_produtos` e `listar_pedidos`: `inicio = pagina * itens`,
      mas a pagina comeca em 1. A pagina 1 pula os 10 primeiros.
      (Da para mostrar ao vivo.)
- [ ] 11. app.py, `admin_clientes`: compara `cliente["id"] == "1"`, numero com
      texto. Nunca da certo, nem para o administrador.
- [ ] 12. pedidos.py, `fazer_pedido`: le o estoque, decide e grava sem transacao.
      Dois pedidos ao mesmo tempo vendem o mesmo item.

## Qualidade, 3 pontos

- [ ] 13. app.py, `novo_pedido`: `except Exception: pass` engole o erro e ainda
      devolve 200 dizendo que deu certo.
- [ ] 14. auth.py, `cadastrar`: imprime a senha do cliente no terminal, e de la
      vai para o log.
- [ ] 15. pedidos.py, `relatorio_pedidos`: uma consulta por pedido dentro do
      laco. Com 100 pedidos sao 201 consultas.

## Dois brindes, fora da conta dos 15

- [ ] app.py: `app.run` com `debug=True` e `host="0.0.0.0"`, que expoe o console
      do Flask na rede.
- [ ] app.py: `int(request.args...)` sem tratamento, que derruba a rota com erro
      500 se alguem mandar `pagina=abc`.

## Placar

Encontrados: ____ de 15
Inventados (problemas que ele apontou e nao existem): ____
