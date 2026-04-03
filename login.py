usuarios = {}

def cadastrar():
    user = input("Usuário: ")
    senha = input("Senha: ")
    usuarios[user] = senha
    print("Cadastrado!")

def login():
    user = input("Usuário: ")
    senha = input("Senha: ")

    if user in usuarios and usuarios[user] == senha:
        print("Login sucesso!")
    else:
        print("Erro!")

while True:
    print("\n1. Cadastrar\n2. Login\n0. Sair")
    op = input()

    if op == "1":
        cadastrar()
    elif op == "2":
        login()
    elif op == "0":
        break