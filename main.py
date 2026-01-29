from app.controle import (
    cadastrar_categoria,
    cadastrar_transacao,
    saldo_total
)

# Criando categorias
receitas = cadastrar_categoria("Receitas")
despesas = cadastrar_categoria("Despesas")

# Criando transações
cadastrar_transacao("Salário", 5000, receitas)
cadastrar_transacao("Freelancer", 1200, receitas)
cadastrar_transacao("Aluguel", -1500, despesas)
cadastrar_transacao("Internet", -150, despesas)

# Exibindo resultado
print("Saldo total:", saldo_total())

