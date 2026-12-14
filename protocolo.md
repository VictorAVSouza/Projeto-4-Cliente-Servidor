# Protocolo

TCP, porta 5000. Cada mensagem é um JSON em uma linha, terminado em `\n`. Todo pedido recebe uma resposta.

    {"status": "ok", "dados": ...}
    {"status": "erro", "mensagem": "Cliente 7 não encontrado"}

`entidade` pode ser `clientes` (padrão, se omitida), `servicos` ou `fila`.

| Operação | Pedido |
|---|---|
| Listar | `{"acao": "listar"}` (clientes aceitam `"busca": "ana"`) |
| Cadastrar | `{"acao": "criar", "dados": {...}}` |
| Atualizar | `{"acao": "atualizar", "id": 1, "dados": {...}}` |
| Excluir | `{"acao": "excluir", "id": 1}` |
| Atender o próximo | `{"entidade": "fila", "acao": "atender"}` |
| Sair | `{"acao": "sair"}` |

Campos de `dados`:

- clientes: `nome`, `telefone`, `email`, `nascimento` (dd/mm/aaaa), `problema` (opcional)
- servicos (com `"entidade": "servicos"`): `nome`, `preco`
- fila (com `"entidade": "fila"`, só criar): `telefone` de um cliente já cadastrado

A fila não tem atualizar. Nas listagens, `dados` é uma lista de objetos com `id`. Nas outras ações, é um texto.

Exemplo:

    {"acao": "criar", "dados": {"nome": "João", "telefone": "74999990009", "email": "joao@exemplo.com", "nascimento": "10/05/2000"}}
