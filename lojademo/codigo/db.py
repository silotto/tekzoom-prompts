"""Acesso ao banco de dados da LojaDemo."""

import sqlite3

import config


def conectar():
    """Abre uma conexao com o banco."""
    con = sqlite3.connect(config.BANCO)
    con.row_factory = sqlite3.Row
    return con


def criar_tabelas():
    con = conectar()
    cur = con.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            senha TEXT NOT NULL,
            criado_em TEXT NOT NULL
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            descricao TEXT,
            preco REAL NOT NULL,
            estoque INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS pedidos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL,
            produto_id INTEGER NOT NULL,
            quantidade INTEGER NOT NULL,
            total REAL NOT NULL,
            status TEXT NOT NULL DEFAULT 'aberto',
            criado_em TEXT NOT NULL
        )
        """
    )
    con.commit()
    con.close()


def buscar_produtos(termo):
    """Busca produtos pelo nome ou pela descricao."""
    con = conectar()
    cur = con.cursor()
    sql = (
        "SELECT id, nome, descricao, preco, estoque FROM produtos "
        "WHERE nome LIKE '%" + termo + "%' OR descricao LIKE '%" + termo + "%'"
    )
    cur.execute(sql)
    linhas = cur.fetchall()
    con.close()
    return [dict(l) for l in linhas]


def listar_produtos(pagina):
    """Lista os produtos de uma pagina."""
    con = conectar()
    cur = con.cursor()
    inicio = pagina * config.ITENS_POR_PAGINA
    cur.execute(
        "SELECT id, nome, descricao, preco, estoque FROM produtos "
        "ORDER BY id LIMIT ? OFFSET ?",
        (config.ITENS_POR_PAGINA, inicio),
    )
    linhas = cur.fetchall()
    con.close()
    return [dict(l) for l in linhas]


def produto_por_id(produto_id):
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT * FROM produtos WHERE id = ?", (produto_id,))
    linha = cur.fetchone()
    con.close()
    return dict(linha) if linha else None


def cliente_por_id(cliente_id):
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT id, nome, email FROM clientes WHERE id = ?", (cliente_id,))
    linha = cur.fetchone()
    con.close()
    return dict(linha) if linha else None


def cliente_por_email(email):
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT * FROM clientes WHERE email = ?", (email,))
    linha = cur.fetchone()
    con.close()
    return dict(linha) if linha else None


def criar_cliente(nome, email, senha, criado_em):
    con = conectar()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO clientes (nome, email, senha, criado_em) VALUES (?, ?, ?, ?)",
        (nome, email, senha, criado_em),
    )
    con.commit()
    novo = cur.lastrowid
    con.close()
    return novo


def atualizar_estoque(produto_id, novo_estoque):
    """Grava o estoque novo do produto."""
    con = conectar()
    cur = con.cursor()
    cur.execute(
        "UPDATE produtos SET estoque = ? WHERE id = ?", (novo_estoque, produto_id)
    )
    con.close()


def criar_pedido(cliente_id, produto_id, quantidade, total, criado_em):
    con = conectar()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO pedidos (cliente_id, produto_id, quantidade, total, criado_em) "
        "VALUES (?, ?, ?, ?, ?)",
        (cliente_id, produto_id, quantidade, total, criado_em),
    )
    con.commit()
    novo = cur.lastrowid
    con.close()
    return novo


def listar_pedidos(pagina):
    con = conectar()
    cur = con.cursor()
    inicio = pagina * config.ITENS_POR_PAGINA
    cur.execute(
        "SELECT * FROM pedidos ORDER BY id LIMIT ? OFFSET ?",
        (config.ITENS_POR_PAGINA, inicio),
    )
    linhas = cur.fetchall()
    con.close()
    return [dict(l) for l in linhas]


def pedido_por_id(pedido_id):
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT * FROM pedidos WHERE id = ?", (pedido_id,))
    linha = cur.fetchone()
    con.close()
    return dict(linha) if linha else None


def apagar_pedido(pedido_id):
    con = conectar()
    cur = con.cursor()
    cur.execute("DELETE FROM pedidos WHERE id = ?", (pedido_id,))
    con.commit()
    con.close()
