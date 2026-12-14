#fila de espera
from tkinter import ttk

import customtkinter as ctk

from views.janela_view import aba_fila

entrada_telefone = ctk.CTkEntry(aba_fila, width=300, placeholder_text="Telefone do cliente cadastrado")
entrada_telefone.grid(row=0, column=0, padx=(0, 8), pady=(0, 8), sticky="w")
botao_entrar = ctk.CTkButton(aba_fila, text="Entrar na fila")
botao_entrar.grid(row=0, column=1, pady=(0, 8), sticky="w")
botao_atender = ctk.CTkButton(aba_fila, text="Atender próximo")
botao_atender.grid(row=0, column=2, padx=8, pady=(0, 8), sticky="w")

botao_remover = ctk.CTkButton(aba_fila, text="Remover", fg_color="#c0392b")
botao_remover.grid(row=0, column=3, pady=(0, 8), sticky="w")
botao_listar = ctk.CTkButton(aba_fila, text="Listar")
botao_listar.grid(row=0, column=4, padx=8, pady=(0, 8), sticky="w")

tabela = ttk.Treeview(aba_fila, columns=("posicao", "nome", "telefone", "entrada"), show="headings")
tabela.heading("posicao", text="Posição")
tabela.heading("nome", text="Nome")
tabela.heading("telefone", text="Telefone")
tabela.heading("entrada", text="Entrou em")
tabela.column("posicao", width=70)
tabela.column("nome", width=250)
tabela.grid(row=1, column=0, columnspan=6, sticky="nsew")

aba_fila.grid_columnconfigure(5, weight=1)
aba_fila.grid_rowconfigure(1, weight=1)


# Funcoes
def ligar_botoes(funcao_entrar, funcao_atender, funcao_remover, funcao_listar):
    botao_remover.configure(command=funcao_remover)
    botao_listar.configure(command=funcao_listar)
    botao_entrar.configure(command=funcao_entrar)
    botao_atender.configure(command=funcao_atender)


def ler_telefone():
    return entrada_telefone.get().strip()


def limpar_telefone():
    entrada_telefone.delete(0, "end")


def mostrar_fila(linhas):
    for item in tabela.get_children():
        tabela.delete(item)
    for id_fila, valores in linhas:
        tabela.insert("", "end", iid=str(id_fila), values=valores)


def id_selecionado():
    selecao = tabela.selection()
    return int(selecao[0]) if selecao else None
