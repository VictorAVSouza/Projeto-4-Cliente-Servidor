from controllers.comum import pedir
from views import mensagens_view as mensagens
from views import servico_view as view

registros = {}


def texto_preco(preco):
    return f"{preco:.2f}".replace(".", ",")


def iniciar():
    view.ligar_botoes(novo, cadastrar, atualizar, excluir, selecionar, atualizar_tabela)


def atualizar_tabela():
    dados = pedir("servicos", "listar")
    if dados is None:
        return
    registros.clear()
    registros.update({s["id"]: s for s in dados})
    view.mostrar_servicos([(s["id"], s["nome"], "R$ " + texto_preco(s["preco"]))
                           for s in dados])


def novo():
    view.limpar_formulario()
    view.desmarcar_tabela()


def selecionar(evento=None):
    s = registros.get(view.id_selecionado())
    if s is not None:
        view.preencher_formulario(s["nome"], texto_preco(s["preco"]))


def ler_dados():
    nome, preco = view.ler_formulario()
    return {"nome": nome, "preco": preco}


def concluir(resposta):
    if resposta is not None:
        mensagens.mostrar_aviso(resposta)
        novo()
        atualizar_tabela()


def cadastrar():
    concluir(pedir("servicos", "criar", dados=ler_dados()))


def atualizar():
    id_servico = view.id_selecionado()
    if id_servico is None:
        mensagens.mostrar_atencao("Clique em um serviço da tabela para atualizar.")
        return
    concluir(pedir("servicos", "atualizar", id=id_servico, dados=ler_dados()))


def excluir():
    id_servico = view.id_selecionado()
    if id_servico is None:
        mensagens.mostrar_atencao("Clique em um serviço da tabela para excluir.")
        return
    if mensagens.confirmar("Excluir este serviço?"):
        concluir(pedir("servicos", "excluir", id=id_servico))
