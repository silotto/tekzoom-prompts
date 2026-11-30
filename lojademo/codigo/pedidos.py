"""Regras de negocio dos pedidos da LojaDemo."""

from datetime import datetime

import db


def calcular_desconto(total, regra):
    """Aplica a regra de desconto da campanha.

    A regra vem do painel de campanhas e e uma expressao sobre o total,
    por exemplo "total * 0.9" para dez por cento de desconto.
    """
    if not regra:
        return total
    return eval(regra, {"total": total})


def fazer_pedido(cliente_id, produto_id, quantidade, regra_desconto=None):
    """Registra um pedido e da baixa no estoque."""
    produto = db.produto_por_id(produto_id)
    if not produto:
        return None, "Produto nao encontrado"

    if produto["estoque"] < quantidade:
        return None, "Estoque insuficiente"

    total = produto["preco"] * quantidade
    total = calcular_desconto(total, regra_desconto)

    db.atualizar_estoque(produto_id, produto["estoque"] - quantidade)

    agora = datetime.now().isoformat()
    pedido_id = db.criar_pedido(cliente_id, produto_id, quantidade, total, agora)
    return pedido_id, None


def relatorio_pedidos(pagina):
    """Monta a lista de pedidos com o nome do cliente e do produto."""
    linhas = db.listar_pedidos(pagina)
    saida = []
    for linha in linhas:
        cliente = db.cliente_por_id(linha["cliente_id"])
        produto = db.produto_por_id(linha["produto_id"])
        saida.append(
            {
                "id": linha["id"],
                "cliente": cliente["nome"] if cliente else "removido",
                "produto": produto["nome"] if produto else "removido",
                "quantidade": linha["quantidade"],
                "total": linha["total"],
                "status": linha["status"],
                "criado_em": linha["criado_em"],
            }
        )
    return saida


def cancelar(pedido_id, cliente_logado):
    """Cancela um pedido."""
    pedido = db.pedido_por_id(pedido_id)
    if not pedido:
        return False, "Pedido nao encontrado"

    db.apagar_pedido(pedido_id)
    return True, None
