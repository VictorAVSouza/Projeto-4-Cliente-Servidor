import rede
from views import janela_view as janela
from views import mensagens_view as mensagens


def pedir(entidade, acao, **extras):
    """Manda o pedido. Devolve os dados, ou None se deu erro (já avisando na tela)."""
    try:
        resposta = rede.pedir({"entidade": entidade, "acao": acao, **extras})
    except rede.ErroRede as erro:
        janela.mostrar_status(str(erro), conectado=rede.conectado())
        mensagens.mostrar_erro(str(erro))
        return None
    if resposta.get("status") != "ok":
        janela.mostrar_status(resposta.get("mensagem", "Erro."), conectado=True)
        mensagens.mostrar_atencao(resposta.get("mensagem", "Erro."))
        return None
    dados = resposta.get("dados")
    if isinstance(dados, str):
        janela.mostrar_status(dados, conectado=True)
    else:
        janela.mostrar_status(f"{len(dados)} registro(s) recebido(s).", conectado=True)
    return dados
