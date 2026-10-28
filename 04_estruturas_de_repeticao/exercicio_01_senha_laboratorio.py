senha_correta = "2002"

while True:
    senha = input("Digite a senha: ")

    if senha == senha_correta:
        print("Acesso Permitido")
        break
    else:
        print("Senha Invalida")