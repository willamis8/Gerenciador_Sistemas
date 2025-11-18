from db import conectar

def inserir_cliente(nome, email, telefone):
    con = conectar()
    cur = con.cursor()

    cur.execute(
        "INSERT INTO clientes (nome, email, telefone) VALUES (?, ?, ?)",
        (nome, email, telefone)
    )

    con.commit()
    con.close()

def listar_clientes():
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT * FROM clientes")
    dados = cur.fetchall()
    con.close()
    return dados

def atualizar_cliente(idc, nome, email, telefone):
    con = conectar()
    cur = con.cursor()

    cur.execute("""
        UPDATE clientes SET nome=?, email=?, telefone=? WHERE id=?
    """, (nome, email, telefone, idc))

    con.commit()
    con.close()

def deletar_cliente(idc):
    con = conectar()
    cur = con.cursor()
    cur.execute("DELETE FROM clientes WHERE id=?", (idc,))
    con.commit()
    con.close()
