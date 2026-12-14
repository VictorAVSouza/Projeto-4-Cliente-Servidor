#mensagem de aviso e erro
from tkinter import messagebox


def mostrar_atencao(mensagem):
    """Dado digitado errado ou pedido que não dá para fazer."""
    messagebox.showwarning("Atenção", mensagem)


def mostrar_erro(mensagem):
    messagebox.showerror("Erro", mensagem)


def mostrar_aviso(mensagem):
    """Deu tudo certo."""
    messagebox.showinfo("Sucesso", mensagem)


def confirmar(pergunta):
    """Pergunta Sim/Não. Devolve True se o usuário clicar em Sim."""
    return messagebox.askyesno("Confirmar", pergunta)
