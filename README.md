# Projeto-4-Cliente-Servidor
Projeto rede Cliente/Servidor

SEQUÊNCIA CORRETA DE RODAR COMPLETO!!

    1 - RODAR BANCO.SQL E DEPOIS SEED.SQL, UMA ÚNICA VEZ

NO CMD (SERVIDOR):
    2 - COLOCA CD (LOCAL DO SERVIDOR)
    3 - py -m pip install -r requirements.txt
copy .env.example .env
notepad .env
    4 - NO BLOCO DE NOTAS COLOCA NA SENHA A SUA DO MYSQL
    5 - py servidor.py (NO CMD PÓS SENHA)

NO CMD (CLIENTE)
    6 - COLOCAR CD (LOCAL DO CLIENTE)
    7 - py -m pip install -r requirements.txt
py main.py
    8 - RODAR SERVIDOR CASO NÃO ABRA SOZINHO
    9 - CLICAR EM CONECTAR NA INTERFACE PRA VINCULAR NO NOSSO BANCO

    10 - CONFERIR ALTERAÇÕES NO BANCO: SELECT * FROM barbearia_abobrinha.clientes;

