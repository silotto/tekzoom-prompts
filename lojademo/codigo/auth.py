"""Cadastro, login e sessao da LojaDemo."""

import base64
import json
from datetime import datetime

import config
import db


def cadastrar(nome, email, senha):
    """Cria um cliente novo."""
    if db.cliente_por_email(email):
        return None, "Ja existe uma conta com esse email"

    print("Cadastrando cliente:", nome, email, "senha:", senha)

    agora = datetime.now().isoformat()
    novo_id = db.criar_cliente(nome, email, senha, agora)
    return novo_id, None


def entrar(email, senha):
    """Confere os dados e devolve o token da sessao."""
    cliente = db.cliente_por_email(email)
    if not cliente:
        return None, "Email ou senha invalidos"

    if cliente["senha"] != senha:
        return None, "Email ou senha invalidos"

    return gerar_token(cliente["id"], cliente["email"]), None


def gerar_token(cliente_id, email):
    """Monta o token da sessao."""
    dados = {
        "id": cliente_id,
        "email": email,
        "segredo": config.SEGREDO_TOKEN,
    }
    bruto = json.dumps(dados).encode("utf-8")
    return base64.urlsafe_b64encode(bruto).decode("utf-8")


def ler_token(token):
    """Le o token e devolve os dados do cliente."""
    if not token:
        return None
    try:
        bruto = base64.urlsafe_b64decode(token.encode("utf-8"))
        dados = json.loads(bruto)
    except Exception:
        return None

    if dados.get("segredo") != config.SEGREDO_TOKEN:
        return None

    return {"id": dados.get("id"), "email": dados.get("email")}


def cliente_da_requisicao(cabecalhos):
    """Pega o cliente logado a partir do cabecalho Authorization."""
    cabecalho = cabecalhos.get("Authorization", "")
    if cabecalho.startswith("Bearer "):
        return ler_token(cabecalho[7:])
    return None
