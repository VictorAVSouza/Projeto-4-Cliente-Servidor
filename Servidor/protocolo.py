from models import cliente_model, servico_model
from repositories import cliente_repository, fila_repository, servico_repository


class Erro(Exception):
    """Pedido que não pode ser atendido. A mensagem vai para o cliente."""


def texto(dados, campo):
    valor = dados.get(campo)
    return "" if valor is None else str(valor).strip()


def ler_dados(pedido):
    dados = pedido.get("dados")
    if not isinstance(dados, dict):
        raise Erro('Faltou o campo "dados" no pedido.')
    return dados


def ler_id(pedido):
    valor = pedido.get("id")
    if type(valor) is not int or valor <= 0:
        raise Erro('O campo "id" precisa ser um número inteiro positivo.')
    return valor


# ---------- Clientes ----------
def cliente_para_json(c):
    nascimento = c["data_nascimento"]
    return {"id": c["id"], "nome": c["nome"], "telefone": c["telefone"],
            "email": c["email"],
            "nascimento": nascimento.strftime("%d/%m/%Y"),
            "idade": cliente_model.calcular_idade(nascimento),
            "tipo": cliente_model.tipo_cliente(nascimento),
            "problema": c["problema_quimico"]}


def clientes(acao, pedido):
    if acao == "listar":
        termo = texto(pedido, "busca")
        lista = cliente_repository.buscar(termo) if termo else cliente_repository.listar()
        return [cliente_para_json(c) for c in lista]

    if acao in ("atualizar", "excluir"):
        id_cliente = ler_id(pedido)
        if cliente_repository.buscar_por_id(id_cliente) is None:
            raise Erro(f"Cliente {id_cliente} não encontrado")
        if acao == "excluir":
            cliente_repository.remover(id_cliente)
            return "Cliente excluído."

    if acao not in ("criar", "atualizar"):
        raise Erro(f"Ação desconhecida: {acao}")

    dados = ler_dados(pedido)
    nome, telefone, email, nascimento, problema = (
        texto(dados, campo)
        for campo in ("nome", "telefone", "email", "nascimento", "problema"))
    mensagem = cliente_model.validar_cliente(nome, telefone, email, nascimento, problema)
    if mensagem:
        raise Erro(mensagem)
    valores = (nome, cliente_model.apenas_digitos(telefone), email,
               cliente_model.converter_data(nascimento), problema or "Nenhum")

    if acao == "criar":
        deu_certo = cliente_repository.adicionar(*valores)
    else:
        deu_certo = cliente_repository.atualizar(id_cliente, *valores)
    if not deu_certo:
        raise Erro("Já existe um cliente com esse telefone.")
    return "Cliente salvo."


# ---------- Serviços ----------
def servicos(acao, pedido):
    if acao == "listar":
        return [{"id": s["id"], "nome": s["nome"], "preco": float(s["preco"])}
                for s in servico_repository.listar()]

    if acao in ("atualizar", "excluir"):
        id_servico = ler_id(pedido)
        if servico_repository.buscar_por_id(id_servico) is None:
            raise Erro(f"Serviço {id_servico} não encontrado")
        if acao == "excluir":
            servico_repository.remover(id_servico)
            return "Serviço excluído."

    if acao not in ("criar", "atualizar"):
        raise Erro(f"Ação desconhecida: {acao}")

    dados = ler_dados(pedido)
    nome, preco = texto(dados, "nome"), texto(dados, "preco")
    mensagem = servico_model.validar_servico(nome, preco)
    if mensagem:
        raise Erro(mensagem)
    preco = servico_model.converter_preco(preco)

    if acao == "criar":
        deu_certo = servico_repository.adicionar(nome, preco)
    else:
        deu_certo = servico_repository.atualizar(id_servico, nome, preco)
    if not deu_certo:
        raise Erro("Já existe um serviço com esse nome.")
    return "Serviço salvo."

# ---------- Fila de espera ----------
def fila(acao, pedido):
    if acao == "listar":
        return [{"id": p["id"], "nome": p["nome"], "telefone": p["telefone"],
                 "entrada": p["criado_em"].strftime("%d/%m %H:%M")}
                for p in fila_repository.listar()]

    if acao == "criar":
        telefone = texto(ler_dados(pedido), "telefone")
        mensagem = cliente_model.validar_telefone(telefone)
        if mensagem:
            raise Erro(mensagem)
        cliente = cliente_repository.buscar_por_telefone(
            cliente_model.apenas_digitos(telefone))
        if cliente is None:
            raise Erro("Cliente não cadastrado. Cadastre o cliente primeiro.")
        if not fila_repository.adicionar(cliente["id"]):
            raise Erro(f"{cliente['nome']} já está na fila.")
        return f"{cliente['nome']} entrou na fila na posição {fila_repository.contar()}."

    if acao == "excluir":
        id_fila = ler_id(pedido)
        if not fila_repository.remover(id_fila):
            raise Erro(f"Item {id_fila} não está na fila")
        return "Removido da fila."

    if acao == "atender":
        proximo = fila_repository.buscar_primeiro()
        if proximo is None:
            raise Erro("Ninguém na fila.")
        fila_repository.remover(proximo["id"])
        return f"Chamando: {proximo['nome']}!"

    raise Erro(f"Ação desconhecida: {acao}")


ENTIDADES = {"clientes": clientes, "servicos": servicos, "fila": fila}


def processar(pedido):
    try:
        if not isinstance(pedido, dict):
            raise Erro("O pedido precisa ser um objeto JSON.")
        # Sem "entidade", vale "clientes": assim {"acao": "listar"} já funciona.
        entidade = pedido.get("entidade", "clientes")
        if entidade not in tuple(ENTIDADES):
            raise Erro(f"Entidade desconhecida: {entidade}")
        dados = ENTIDADES[entidade](pedido.get("acao"), pedido)
        return {"status": "ok", "dados": dados}
    except Erro as erro:
        return {"status": "erro", "mensagem": str(erro)}
    except Exception as erro:  # banco desligado, senha errada etc.: responde sem cair
        print("ERRO INTERNO:", erro)
        return {"status": "erro",
                "mensagem": "Erro no servidor ou no banco de dados. Veja o terminal do servidor."}
