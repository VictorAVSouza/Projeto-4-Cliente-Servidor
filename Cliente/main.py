import rede
from controllers import cliente_controller, fila_controller, servico_controller
from views import janela_view
from views import mensagens_view as mensagens


def conectar():
    ip, porta = janela_view.ler_conexao()
    if ip == "" or not porta.isdecimal() or not 0 < int(porta) <= 65535:
        mensagens.mostrar_atencao("Digite o IP do servidor e uma porta válida (ex.: 5000).")
        return
    try:
        rede.conectar(ip, int(porta))
    except rede.ErroRede as erro:
        janela_view.mostrar_status(str(erro), conectado=False)
        mensagens.mostrar_erro(str(erro))
        return
    cliente_controller.atualizar_tabela()
    if rede.conectado():   # se a conexão caiu no primeiro pedido, não repete o aviso
        servico_controller.atualizar_tabela()
        fila_controller.atualizar_tabela()


def fechar():
    if rede.conectado():
        try:
            rede.pedir({"acao": "sair"})
        except rede.ErroRede:
            pass
        rede.desconectar()
    janela_view.janela.destroy()


cliente_controller.iniciar()
fila_controller.iniciar()
servico_controller.iniciar()
janela_view.ligar_conectar(conectar)
janela_view.janela.protocol("WM_DELETE_WINDOW", fechar)
janela_view.janela.mainloop()

