from dataclasses import dataclass
from app.categoria import Categoria

@dataclass
class Transacao:
    descricao: str
    valor: float
    categoria: Categoria

    def exibir(self):
        print(
            f"DESCRIÇÃO: {self.descricao} | "
            f"VALOR: {self.valor} | "
            f"CATEGORIA: {self.categoria.nome}"
        )
