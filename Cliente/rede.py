"""Único arquivo do cliente que usa o socket."""
import json
import socket

_conn = None
_leitor = None


class ErroRede(Exception):
    pass


def conectado():
    return _conn is not None


def conectar(ip, porta):
    global _conn, _leitor
    desconectar()
    try:
        _conn = socket.create_connection((ip, porta), timeout=8)
        _leitor = _conn.makefile("r", encoding="utf-8")
    except OSError as erro:
        desconectar()
        raise ErroRede(f"Não foi possível conectar em {ip}:{porta}.\n{erro}")


def desconectar():
    global _conn, _leitor
    if _leitor is not None:
        _leitor.close()
    if _conn is not None:
        _conn.close()
    _conn = _leitor = None


def pedir(pedido):
    """Envia um pedido e devolve a resposta do servidor."""
    if _conn is None:
        raise ErroRede("Conecte ao servidor primeiro.")
    try:
        _conn.sendall((json.dumps(pedido) + "\n").encode("utf-8"))
        linha = _leitor.readline()
        if linha == "":
            raise ErroRede("O servidor fechou a conexão.")
        return json.loads(linha)
    except (OSError, ValueError) as erro:
        desconectar()
        raise ErroRede(f"Conexão perdida com o servidor.\n{erro}")
    except ErroRede:
        desconectar()
        raise
