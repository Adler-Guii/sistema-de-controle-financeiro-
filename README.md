💰 Sistema de Controle Financeiro (Python)

Projeto desenvolvido com foco em Programação Orientada a Objetos (POO) utilizando Python puro, com o objetivo de reforçar conceitos fundamentais de arquitetura, organização de código e boas práticas.

📌 Objetivo do Projeto

Criar um sistema simples de controle financeiro que permita:

Cadastro de categorias

Registro de transações financeiras

Cálculo do saldo total

Organização do código com boas práticas

Uso de dataclasses

Separação de responsabilidades

Este projeto faz parte do meu processo de evolução como desenvolvedor, visando futuramente aplicações maiores como um SaaS de controle financeiro.

🧠 Conceitos aplicados

✅ Programação Orientada a Objetos (POO)

✅ @dataclass

✅ Organização por módulos

✅ Boas práticas de importação

✅ Estrutura limpa de projeto

✅ Separação de responsabilidades

✅ Simulação de regra de negócio real


🗂️ Estrutura do Projeto
MINHAS-FINANCAS/
│
├── categoria.py        # Classe Categoria
├── transacao.py        # Classe Transacao
├── controle.py         # Regras de negócio
├── main.py             # Arquivo principal
└── README.md



⚙️ Tecnologias Utilizadas

Python 3.10+

Programação Orientada a Objetos

Dataclasses

Git & GitHub

🚀 Como executar o projeto

Clone o repositório:

git clone https://github.com/Adler-Guii/sistema-de-controle-financeiro-.git


Acesse a pasta:

cd sistema-de-controle-financeiro-


Execute o projeto:

python main.py

🧪 Exemplo de uso
from controle import criar_categoria, cadastrar_transacao, saldo_total

categoria = criar_categoria("Receitas")
cadastrar_transacao("Salário", 5000, categoria)

print(saldo_total())

📈 Próximos passos

 Interface gráfica (Tkinter ou Web)

 Persistência em banco de dados

 CRUD completo

 Versão Web (Django)

 Autenticação de usuários

 Dashboard financeiro

👨‍💻 Autor

Adler Franco
Estudante de Engenharia de Software
Foco em Python | Backend | Django | Arquitetura de Software
