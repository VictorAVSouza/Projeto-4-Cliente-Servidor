from mysql.connector import IntegrityError

from database.conexao import conectar


def listar():
    sql = ("SELECT f.id, c.nome, c.telefone, f.criado_em "
           "FROM fila_espera f JOIN clientes c ON c.id = f.id_cliente "
           "ORDER BY f.id")
    conexao = conectar()
    try:
        cursor = conexao.cursor(dictionary=True)
        cursor.execute(sql)
        return cursor.fetchall()
    finally:
        conexao.close()


def buscar_primeiro():
    sql = ("SELECT f.id, c.nome, c.telefone, f.criado_em "
           "FROM fila_espera f JOIN clientes c ON c.id = f.id_cliente "
           "ORDER BY f.id LIMIT 1")
    conexao = conectar()
    try:
        cursor = conexao.cursor(dictionary=True)
        cursor.execute(sql)
        return cursor.fetchone()
    finally:
        conexao.close()


def contar():
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute("SELECT COUNT(*) FROM fila_espera")
        return cursor.fetchone()[0]
    finally:
        conexao.close()


def adicionar(id_cliente):
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute("INSERT INTO fila_espera (id_cliente) VALUES (%s)", (id_cliente,))
        conexao.commit()
        return True
    except IntegrityError:   # cliente já está na fila
        return False
    finally:
        conexao.close()


def remover(id_fila):
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute("DELETE FROM fila_espera WHERE id = %s", (id_fila,))
        conexao.commit()
        return cursor.rowcount > 0
    finally:
        conexao.close()
