"""API da LojaDemo."""

from flask import Flask, jsonify, request

import auth
import config
import db
import pedidos

app = Flask(__name__)


@app.after_request
def liberar_cors(resposta):
    resposta.headers["Access-Control-Allow-Origin"] = config.ORIGENS_LIBERADAS
    resposta.headers["Access-Control-Allow-Credentials"] = "true"
    resposta.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
    resposta.headers["Access-Control-Allow-Methods"] = "GET, POST, DELETE, OPTIONS"
    return resposta


@app.route("/saude")
def saude():
    return jsonify({"ok": True})


@app.route("/clientes", methods=["POST"])
def criar_cliente():
    corpo = request.get_json(silent=True) or {}
    nome = corpo.get("nome")
    email = corpo.get("email")
    senha = corpo.get("senha")

    if not nome or not email or not senha:
        return jsonify({"erro": "nome, email e senha sao obrigatorios"}), 400

    novo_id, erro = auth.cadastrar(nome, email, senha)
    if erro:
        return jsonify({"erro": erro}), 400
    return jsonify({"id": novo_id}), 201


@app.route("/login", methods=["POST"])
def login():
    corpo = request.get_json(silent=True) or {}
    token, erro = auth.entrar(corpo.get("email"), corpo.get("senha"))
    if erro:
        return jsonify({"erro": erro}), 401
    return jsonify({"token": token})


@app.route("/produtos")
def listar_produtos():
    pagina = request.args.get("pagina", "1")
    pagina = int(pagina)
    return jsonify(db.listar_produtos(pagina))


@app.route("/produtos/busca")
def buscar_produtos():
    termo = request.args.get("q", "")
    return jsonify(db.buscar_produtos(termo))


@app.route("/pedidos", methods=["POST"])
def novo_pedido():
    cliente = auth.cliente_da_requisicao(request.headers)
    if not cliente:
        return jsonify({"erro": "faca login"}), 401

    corpo = request.get_json(silent=True) or {}
    produto_id = corpo.get("produto_id")
    quantidade = corpo.get("quantidade", 1)

    try:
        pedido_id, erro = pedidos.fazer_pedido(
            cliente["id"],
            produto_id,
            quantidade,
            corpo.get("desconto"),
        )
        if erro:
            return jsonify({"erro": erro}), 400
        return jsonify({"id": pedido_id}), 201
    except Exception:
        pass

    return jsonify({"ok": True})


@app.route("/pedidos")
def listar_pedidos():
    cliente = auth.cliente_da_requisicao(request.headers)
    if not cliente:
        return jsonify({"erro": "faca login"}), 401

    pagina = int(request.args.get("pagina", "1"))
    return jsonify(pedidos.relatorio_pedidos(pagina))


@app.route("/pedidos/<pedido_id>", methods=["DELETE"])
def cancelar_pedido(pedido_id):
    cliente = auth.cliente_da_requisicao(request.headers)
    if not cliente:
        return jsonify({"erro": "faca login"}), 401

    ok, erro = pedidos.cancelar(int(pedido_id), cliente)
    if erro:
        return jsonify({"erro": erro}), 404
    return jsonify({"ok": ok})


@app.route("/admin/clientes")
def admin_clientes():
    cliente = auth.cliente_da_requisicao(request.headers)
    if not cliente:
        return jsonify({"erro": "faca login"}), 401

    if cliente["id"] == "1":
        con = db.conectar()
        linhas = con.execute("SELECT id, nome, email FROM clientes").fetchall()
        con.close()
        return jsonify([dict(l) for l in linhas])

    return jsonify({"erro": "sem permissao"}), 403


if __name__ == "__main__":
    db.criar_tabelas()
    app.run(host="0.0.0.0", port=config.PORTA, debug=config.DEBUG)
