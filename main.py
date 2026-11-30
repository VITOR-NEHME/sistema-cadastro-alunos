from cadastro import cadastrar_aluno
from consultas import listar_alunos, consultar_aluno
from remocao import remover_aluno


while True:
    print("\n===== SISTEMA DE CADASTRO =====")
    print("1- Cadastrar aluno")
    print("2- Listar alunos")
    print("3- Consultar aluno")
    print("4- Remover aluno")
    print("5- Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_aluno()

    elif opcao == "2":
        listar_alunos()

    elif opcao == "3":
        consultar_aluno()

    elif opcao == "4":
        remover_aluno()

    elif opcao == "5":
        print("Sistema encerrado!")
        break

    else:
        print("Opção inválida! Tente novamente.")