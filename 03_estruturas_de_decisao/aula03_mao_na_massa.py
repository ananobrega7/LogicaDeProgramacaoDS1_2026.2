opcao = int(input("Digite a opção desejada (1, 2 ou 3): "))

match opcao:
    case 1:
        print("consultar livro.")

    case 2:
        print("realizar empréstimo.")

    case 3:
        print("devolver livro.")

    case _:
        print("opção inválida.")

              