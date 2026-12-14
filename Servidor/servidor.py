import json
import socket

from protocolo import processar

HOST = "0.0.0.0"  
PORTA = 5000


def enviar(conn, mensagem):
    conn.sendall((json.dumps(mensagem) + "\n").encode("utf-8"))


def atender(conn):
    """Conversa com um cliente até ele sair ou a conexão cair."""
    leitor = conn.makefile("r", encoding="utf-8", errors="replace")
    while True:
        linha = leitor.readline()
        if linha == "":            
            return
        print("Pedido:", linha.strip())
        try:
            pedido = json.loads(linha)
        except (json.JSONDecodeError, RecursionError):
            enviar(conn, {"status": "erro", "mensagem": "JSON inválido."})
            continue
        if isinstance(pedido, dict) and pedido.get("acao") == "sair":
            enviar(conn, {"status": "ok", "dados": "Até logo!"})
            return
        resposta = processar(pedido)
        print("Resposta:", resposta["status"], resposta.get("mensagem", ""))
        enviar(conn, resposta)


def iniciar():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind((HOST, PORTA))
        servidor.listen()
        print(f"Servidor ouvindo na porta {PORTA}...")
        while True:
            conn, endereco = servidor.accept()
            print("Cliente conectado:", endereco[0])
            with conn:
                try:
                    atender(conn)
                except OSError as erro:
                    print("Conexão perdida:", erro)
            print("Cliente desconectado. Esperando nova conexão...")


if __name__ == "__main__":
    try:
        iniciar()
    except KeyboardInterrupt:
        print("\nServidor encerrado.")
