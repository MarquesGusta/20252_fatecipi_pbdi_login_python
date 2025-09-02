import psycopg
print(psycopg)

class Usuario:
    def __init__(self, login, senha):
        self.login = login
        self.senha = senha

def existe(usuario):
    with psycopg.connect(
        host='localhost',
        port=5432,
        dbname='20252_fatecipi_pbdi_gustavo_marques',
        user='postgres',
        password='123456'
    ) as conexao:
        with conexao.cursor() as cursor:
            cursor.execute(
                'SELECT * FROM tb_usuario WHERE login=%s AND senha=%s',
                (f'{usuario.login}', f'{usuario.senha}')
            )
            result = cursor.fetchone()
            return result != None

def adicionar(usuario):
    with psycopg.connect(
        host="localhost",
        port=5432,
        dbname="20252_fatecipi_pbdi_gustavo_marques",
        user="postgres",
        password="123456"
    ) as conexao:
        with conexao.cursor() as cursor:
            cursor.execute('INSERT INTO tb_usuario(login, senha) VALUES (%s, %s)', (f'{usuario.login}', f'{usuario.senha}'))
            result = cursor.fetchone()
            return result != None
        
def menu():
    texto = '0-Sair\n1-Login\n2-Logoff\n'

    usuario = None

    op = int(input(texto))

    while op !=0:
        if op == 1:
            login = input("Digite seu login")
            senha = input("Digite sua senha")
            usuario = Usuario(login, senha)

            print("Usuário ok" if existe(usuario) else "Usuário nok")
        elif op == 2:
            usuario = None
            print("Logoff feito com sucesso")
        elif op == 3:
            login = input("Digite o login do novo usuário\n")
            senha = input("Digite a senha do novo usuário\n")
            novo_usuario = Usuario(login, senha)
            adicionar(novo_usuario)
        op = int(input(texto))
    else:
        print("Até mais")

menu()