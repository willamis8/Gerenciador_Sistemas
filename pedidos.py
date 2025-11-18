from db import conectar
from datetime import datetime

def inserir_pedido(cliente_id, produto, valor):
    data = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    con = conectar()
    cur = con.cursor()
    cur.execute("""
        INSERT INTO pedidos (cliente_id, produto, valor, data)
        VALUES (?, ?, ?, ?)
    """, (cliente_id, produto, valor, data))
    con.commit()
    con.close()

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
    return dados

def atualizar_pedido(idp, produto, valor):
    con = conectar()
    cur = con.cursor()
    cur.execute("""
        UPDATE pedidos SET produto=?, valor=? WHERE id=?
    """, (produto, valor, idp))
    con.commit()
    con.close()

def deletar_pedido(idp):
    con = conectar()
    cur = con.cursor()
    cur.execute("DELETE FROM pedidos WHERE id=?", (idp,))
    con.commit()
    con.close()
