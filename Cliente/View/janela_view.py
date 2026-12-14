#janela principal e as abas
from tkinter import ttk

import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

janela = ctk.CTk()
janela.title("Barbearia Abobrinha")
janela.geometry("1150x700")
janela.minsize(950, 660)

estilo = ttk.Style()
estilo.theme_use("default")
estilo.configure("Treeview", background="#2b2b2b", foreground="#ffffff",
                 fieldbackground="#2b2b2b", rowheight=28, borderwidth=0)
estilo.configure("Treeview.Heading", background="#1f6aa5", foreground="white",
                 relief="flat", font=("Arial", 10, "bold"))
estilo.map("Treeview", background=[("selected", "#1f6aa5")])

titulo = ctk.CTkLabel(janela, text="Barbearia Abobrinha",
                      font=ctk.CTkFont(size=22, weight="bold"))
titulo.pack(padx=20, pady=(16, 0), anchor="w")

barra = ctk.CTkFrame(janela)
barra.pack(padx=12, pady=(8, 0), fill="x")
ctk.CTkLabel(barra, text="IP do servidor:").pack(side="left", padx=(12, 6), pady=8)
entrada_ip = ctk.CTkEntry(barra, width=160)
entrada_ip.insert(0, "127.0.0.1")
entrada_ip.pack(side="left")
ctk.CTkLabel(barra, text="Porta:").pack(side="left", padx=(12, 6))
entrada_porta = ctk.CTkEntry(barra, width=70)
entrada_porta.insert(0, "5000")
entrada_porta.pack(side="left")
botao_conectar = ctk.CTkButton(barra, text="Conectar")
botao_conectar.pack(side="left", padx=12)

status = ctk.CTkLabel(janela, text="Desconectado.", anchor="w")
status.pack(side="bottom", fill="x", padx=20, pady=(0, 8))

abas = ctk.CTkTabview(janela)
abas.pack(padx=12, pady=(4, 12), fill="both", expand=True)
aba_clientes = abas.add("Clientes")         # add() devolve o frame da aba
aba_fila = abas.add("Fila de espera")
aba_servicos = abas.add("Serviços")


def ler_conexao():
    return entrada_ip.get().strip(), entrada_porta.get().strip()


def ligar_conectar(funcao):
    botao_conectar.configure(command=funcao)


def mostrar_status(mensagem, conectado):
    estado = "Conectado" if conectado else "Desconectado"
    status.configure(text=f"{estado} — {mensagem.splitlines()[0]}")