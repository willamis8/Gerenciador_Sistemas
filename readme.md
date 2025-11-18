# Sistema de Cadastro de Clientes e Pedidos (Python + SQLite)

Este projeto implementa um sistema simples de gerenciamento de **clientes** e **pedidos**, usando:

- Python 3
- Banco SQLite
- Menu de interação via terminal
- CRUD completo das tabelas

---

## 📌 Estrutura do Banco de Dados

### Tabela: clientes
- id (PRIMARY KEY)
- nome
- email
- telefone

### Tabela: pedidos
- id (PRIMARY KEY)
- cliente_id (FOREIGN KEY → clientes.id)
- produto
- valor
- data (gerada automaticamente)

---

## 🚀 Como usar

1. Instale o Python 3.
2. Coloque o arquivo `main.py` na pasta desejada.
3. Execute no terminal:

