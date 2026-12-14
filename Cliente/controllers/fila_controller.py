from controllers.comum import pedir
from views import fila_view as view
from views import mensagens_view as mensagens


def iniciar():
    view.ligar_botoes(entrar, atender, remover, atualizar_tabela)


def atualizar_tabela():
    dados = pedir("fila", "listar")
    if dados is None:
        return
    view.mostrar_fila([
        (p["id"], (f"{posicao}º", p["nome"], p["telefone"], p["entrada"]))
        for posicao, p in enumerate(dados, start=1)])


def concluir(resposta):
    if resposta is not None:
        mensagens.mostrar_aviso(resposta)
        atualizar_tabela()


def entrar():
    resposta = pedir("fila", "criar", dados={"telefone": view.ler_telefone()})
    if resposta is not None:
        view.limpar_telefone()
    concluir(resposta)


def atender():
    concluir(pedir("fila", "atender"))


def remover():
    id_fila = view.id_selecionado()
    if id_fila is None:
        mensagens.mostrar_atencao("Clique em alguém da fila para remover.")
        return
    if mensagens.confirmar("Remover esta pessoa da fila?"):
        concluir(pedir("fila", "excluir", id=id_fila))
