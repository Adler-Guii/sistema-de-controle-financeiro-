from .categoria import Categoria
from .transacao import Transacao

LISTA_CATEGORIAS = []
LISTA_TRANSACOES = []


def cadastrar_categoria(nome: str):
    categoria = Categoria(nome)
    LISTA_CATEGORIAS.append(categoria)
    return categoria


def cadastrar_transacao(descricao: str, valor: float, categoria: Categoria):
    transacao = Transacao(descricao, valor, categoria)
    LISTA_TRANSACOES.append(transacao)
    return transacao


def saldo_total():
    total = 0
    for t in LISTA_TRANSACOES:
        total += t.valor
    return total

