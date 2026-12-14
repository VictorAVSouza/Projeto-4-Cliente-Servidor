import rede
from controllers.comum import pedir
from views import cliente_view as view
from views import mensagens_view as mensagens

registros = {}   # id -> cliente, da última listagem


def iniciar():
    view.ligar_botoes(novo, cadastrar, atualizar, excluir, selecionar, buscar)


def atualizar_tabela(evento=None):
    dados = pedir("clientes", "listar", busca=view.ler_busca())
    if dados is None:
        return
    registros.clear()
    registros.update({c["id"]: c for c in dados})
    view.mostrar_clientes([
        (c["id"], c["nome"], c["telefone"], c["email"], c["nascimento"],
         c["idade"], c["tipo"], c["problema"]) for c in dados])


def buscar(evento=None):
    if rede.conectado():   # sem conexão, não abre um aviso a cada tecla
        atualizar_tabela()


def novo():
    view.limpar_formulario()
    view.desmarcar_tabela()


def selecionar(evento=None):
    c = registros.get(view.id_selecionado())
    if c is None:
        return
    problema = "" if c["problema"] == "Nenhum" else c["problema"]
    view.preencher_formulario(c["nome"], c["telefone"], c["email"],
                              c["nascimento"], problema)


def ler_dados():
    campos = ("nome", "telefone", "email", "nascimento", "problema")
    return dict(zip(campos, view.ler_formulario()))


def concluir(resposta):
    if resposta is not None:
        mensagens.mostrar_aviso(resposta)
        novo()
        atualizar_tabela()


def cadastrar():
    concluir(pedir("clientes", "criar", dados=ler_dados()))


def atualizar():
    id_cliente = view.id_selecionado()
    if id_cliente is None:
        mensagens.mostrar_atencao("Clique em um cliente da tabela para atualizar.")
        return
    concluir(pedir("clientes", "atualizar", id=id_cliente, dados=ler_dados()))


def excluir():
    id_cliente = view.id_selecionado()
    if id_cliente is None:
        mensagens.mostrar_atencao("Clique em um cliente da tabela para excluir.")
        return
    if mensagens.confirmar("Excluir este cliente? Ele também sai da fila de espera."):
        concluir(pedir("clientes", "excluir", id=id_cliente))
