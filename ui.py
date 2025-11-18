import tkinter as tk
from tkinter import ttk, messagebox
import clientes
import pedidos

class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Sistema de Clientes e Pedidos")
        self.geometry("650x400")

        notebook = ttk.Notebook(self)
        notebook.pack(expand=True, fill="both")

        self.frame_clientes = ttk.Frame(notebook)
        self.frame_pedidos = ttk.Frame(notebook)

        notebook.add(self.frame_clientes, text="Clientes")
        notebook.add(self.frame_pedidos, text="Pedidos")

        self.tela_clientes()
        self.tela_pedidos()

    # ------------------------------
    # TELA CLIENTES
    # ------------------------------
    def tela_clientes(self):
        frm = self.frame_clientes

        tk.Label(frm, text="Nome:").grid(row=0, column=0, sticky="w")
        self.nome = tk.Entry(frm)
        self.nome.grid(row=0, column=1)

        tk.Label(frm, text="Email:").grid(row=1, column=0, sticky="w")
        self.email = tk.Entry(frm)
        self.email.grid(row=1, column=1)

        tk.Label(frm, text="Telefone:").grid(row=2, column=0, sticky="w")
        self.telefone = tk.Entry(frm)
        self.telefone.grid(row=2, column=1)

        tk.Button(frm, text="Cadastrar", command=self.add_cliente).grid(row=3, column=0, columnspan=2, pady=5)

        self.lista_clientes = ttk.Treeview(frm, columns=("id", "nome", "email", "telefone"), show="headings")
        self.lista_clientes.grid(row=4, column=0, columnspan=2, sticky="nsew")

        for col in ("id", "nome", "email", "telefone"):
            self.lista_clientes.heading(col, text=col)

        frm.grid_rowconfigure(4, weight=1)
        frm.grid_columnconfigure(1, weight=1)

        self.listar_clientes()

    def add_cliente(self):
        nome = self.nome.get()
        email = self.email.get()
        telefone = self.telefone.get()

        clientes.inserir_cliente(nome, email, telefone)
        self.listar_clientes()

    def listar_clientes(self):
        for i in self.lista_clientes.get_children():
            self.lista_clientes.delete(i)

        dados = clientes.listar_clientes()
        for c in dados:
            self.lista_clientes.insert("", tk.END, values=c)

    # ------------------------------
    # TELA PEDIDOS
    # ------------------------------
    def tela_pedidos(self):
        frm = self.frame_pedidos

        tk.Label(frm, text="ID Cliente:").grid(row=0, column=0, sticky="w")
        self.cliente_id = tk.Entry(frm)
        self.cliente_id.grid(row=0, column=1)

        tk.Label(frm, text="Produto:").grid(row=1, column=0, sticky="w")
        self.produto = tk.Entry(frm)
        self.produto.grid(row=1, column=1)

        tk.Label(frm, text="Valor:").grid(row=2, column=0, sticky="w")
        self.valor = tk.Entry(frm)
        self.valor.grid(row=2, column=1)

        tk.Button(frm, text="Registrar Pedido", command=self.add_pedido).grid(row=3, column=0, columnspan=2, pady=5)

        self.lista_pedidos = ttk.Treeview(frm, columns=("id", "cliente", "produto", "valor", "data"), show="headings")
        self.lista_pedidos.grid(row=4, column=0, columnspan=2, sticky="nsew")

        for col in ("id", "cliente", "produto", "valor", "data"):
            self.lista_pedidos.heading(col, text=col)

        frm.grid_rowconfigure(4, weight=1)
        frm.grid_columnconfigure(1, weight=1)

        self.listar_pedidos()

    def add_pedido(self):
        cliente_id = self.cliente_id.get()
        produto = self.produto.get()
        valor = float(self.valor.get())

        pedidos.inserir_pedido(cliente_id, produto, valor)
        self.listar_pedidos()

    def listar_pedidos(self):
        for i in self.lista_pedidos.get_children():
            self.lista_pedidos.delete(i)

        dados = pedidos.listar_pedidos()
        for p in dados:
            self.lista_pedidos.insert("", tk.END, values=p)
