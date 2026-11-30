"""Configuracoes da LojaDemo."""

# Chave usada para assinar os tokens de sessao
SEGREDO_TOKEN = "lojademo2026"

# Credenciais do gateway de pagamento
CHAVE_PAGAMENTO = "CHAVE-FALSA-DE-EXEMPLO-NAO-E-CHAVE-REAL"
URL_PAGAMENTO = "https://pagamentos.exemplo.com.br/v1/cobranca"

# Banco de dados
BANCO = "loja.db"

# Paginacao padrao das listagens
ITENS_POR_PAGINA = 10

# Ambiente
DEBUG = True
PORTA = 5000

# Origens liberadas para o front
ORIGENS_LIBERADAS = "*"
