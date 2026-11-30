"""Popula o banco da LojaDemo com dados de exemplo."""

from datetime import datetime

import db

PRODUTOS = [
    ("Teclado mecanico TK1", "Switch marrom, layout ABNT2", 349.90, 12),
    ("Mouse sem fio M200", "Seis botoes, bateria recarregavel", 189.90, 30),
    ("Monitor 27 polegadas", "Resolucao 2560x1440, 144 Hz", 1899.00, 5),
    ("Headset HS7", "Com microfone destacavel", 429.00, 18),
    ("Webcam Full HD", "1080p com foco automatico", 299.00, 22),
    ("Microfone de mesa", "Condensador USB com tripe", 549.00, 7),
    ("Mesa digitalizadora", "Area ativa 6 por 4 polegadas", 799.00, 4),
    ("Cadeira de escritorio", "Encosto de tela e apoio lombar", 1299.00, 3),
    ("Luminaria de mesa", "LED com tres temperaturas", 159.00, 40),
    ("Hub USB-C", "Sete portas com entrega de energia", 249.00, 25),
    ("SSD 1 TB", "Leitura de 3500 MB por segundo", 489.00, 15),
    ("Suporte de monitor", "Braco articulado ate 9 kg", 379.00, 9),
]

CLIENTES = [
    ("Ana Souza", "ana@exemplo.com.br", "ana123"),
    ("Bruno Lima", "bruno@exemplo.com.br", "bruno123"),
    ("Carla Dias", "carla@exemplo.com.br", "carla123"),
]


def rodar():
    db.criar_tabelas()
    con = db.conectar()
    cur = con.cursor()

    cur.execute("DELETE FROM produtos")
    cur.execute("DELETE FROM clientes")
    cur.execute("DELETE FROM pedidos")

    cur.executemany(
        "INSERT INTO produtos (nome, descricao, preco, estoque) VALUES (?, ?, ?, ?)",
        PRODUTOS,
    )

    agora = datetime.now().isoformat()
    cur.executemany(
        "INSERT INTO clientes (nome, email, senha, criado_em) VALUES (?, ?, ?, ?)",
        [(n, e, s, agora) for n, e, s in CLIENTES],
    )

    con.commit()
    con.close()
    print(f"Banco populado: {len(PRODUTOS)} produtos e {len(CLIENTES)} clientes.")


if __name__ == "__main__":
    rodar()
