import sqlite3
from datetime import datetime

# ============================================================
#  BANCO DE DADOS
# ============================================================

def conectar():
    return sqlite3.connect("sistema.db")

def criar_tabelas():
    con = conectar()
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT,
            telefone TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS pedidos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER,
            produto TEXT NOT NULL,
            valor REAL,
            data TEXT,
            FOREIGN KEY(cliente_id) REFERENCES clientes(id)
        )
    """)

    con.commit()
    con.close()

# ============================================================
#  FUNÇÕES CRUD - CLIENTES
# ============================================================

def inserir_cliente():
    nome = input("Nome do cliente: ")
    email = input("Email: ")
    telefone = input("Telefone: ")

    con = conectar()
    cur = con.cursor()

    cur.execute("INSERT INTO clientes (nome, email, telefone) VALUES (?, ?, ?)",
                (nome, email, telefone))

    con.commit()
    con.close()
    print("Cliente cadastrado com sucesso!")

def listar_clientes():
    con = conectar()
    cur = con.cursor()

    cur.execute("SELECT * FROM clientes")
    dados = cur.fetchall()
    con.close()

    print("\n=== LISTA DE CLIENTES ===")
    for c in dados:
        print(f"ID: {c[0]} | Nome: {c[1]} | Email: {c[2]} | Telefone: {c[3]}")
    print()

def atualizar_cliente():
    listar_clientes()
    idc = input("ID do cliente a atualizar: ")

    nome = input("Novo nome: ")
    email = input("Novo email: ")
    telefone = input("Novo telefone: ")

    con = conectar()
    cur = con.cursor()

    cur.execute("""
        UPDATE clientes SET nome=?, email=?, telefone=? WHERE id=?
    """, (nome, email, telefone, idc))

    con.commit()
    con.close()
    print("Cliente atualizado.")

def deletar_cliente():
    listar_clientes()
    idc = input("ID do cliente a excluir: ")

    con = conectar()
    cur = con.cursor()

    cur.execute("DELETE FROM clientes WHERE id=?", (idc,))
    con.commit()
    con.close()

    print("Cliente deletado.")

# ============================================================
#  FUNÇÕES CRUD - PEDIDOS
# ============================================================

def inserir_pedido():
    listar_clientes()
    cliente_id = input("ID do cliente: ")

    produto = input("Produto: ")
    valor = float(input("Valor do pedido: "))
    data = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    con = conectar()
    cur = con.cursor()

    cur.execute("""
        INSERT INTO pedidos (cliente_id, produto, valor, data)
        VALUES (?, ?, ?, ?)
    """, (cliente_id, produto, valor, data))

    con.commit()
    con.close()
    print("Pedido registrado!")

def listar_pedidos():
    con = conectar()
    cur = con.cursor()

    cur.execute("""
        SELECT p.id, c.nome, p.produto, p.valor, p.data
        FROM pedidos p
        JOIN clientes c ON p.cliente_id = c.id
    """)

    dados = cur.fetchall()
    con.close()

    print("\n=== LISTA DE PEDIDOS ===")
    for p in dados:
        print(f"ID: {p[0]} | Cliente: {p[1]} | Produto: {p[2]} | Valor: {p[3]} | Data: {p[4]}")
    print()

def atualizar_pedido():
    listar_pedidos()
    idp = input("ID do pedido a atualizar: ")

    produto = input("Novo produto: ")
    valor = float(input("Novo valor: "))

    con = conectar()
    cur = con.cursor()

    cur.execute("""
        UPDATE pedidos SET produto=?, valor=? WHERE id=?
    """, (produto, valor, idp))

    con.commit()
    con.close()
    print("Pedido atualizado.")

def deletar_pedido():
    listar_pedidos()
    idp = input("ID do pedido a deletar: ")

    con = conectar()
    cur = con.cursor()

    cur.execute("DELETE FROM pedidos WHERE id=?", (idp,))
    con.commit()
    con.close()

    print("Pedido deletado.")

# ============================================================
#  MENU INTERATIVO
# ============================================================

def menu():
    criar_tabelas()

    while True:
        print("""
==============================
     SISTEMA DE CADASTRO
==============================
1 - Cadastrar cliente
2 - Listar clientes
3 - Atualizar cliente
4 - Deletar cliente
------------------------------
5 - Registrar pedido
6 - Listar pedidos
7 - Atualizar pedido
8 - Deletar pedido
------------------------------
0 - Sair
""")

        op = input("Escolha uma opção: ")

        if op == "1": inserir_cliente()
        elif op == "2": listar_clientes()
        elif op == "3": atualizar_cliente()
        elif op == "4": deletar_cliente()
        elif op == "5": inserir_pedido()
        elif op == "6": listar_pedidos()
        elif op == "7": atualizar_pedido()
        elif op == "8": deletar_pedido()
        elif op == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida!")

# ============================================================
#  INÍCIO DO PROGRAMA
# ============================================================

if __name__ == "__main__":
    menu()
