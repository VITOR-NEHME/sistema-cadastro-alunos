from dados import alunos

def listar_alunos():
    if len(alunos) == 0:
        print("Nenhum aluno cadastrado!")
    else:
        print("\n===== LISTA DE ALUNOS =====")

        for aluno in alunos:
            print(f"Matrícula: {aluno['matricula']}")
            print(f"Nome: {aluno['nome']}")
            print(f"Idade: {aluno['idade']}")
            print("--------------------------")


def consultar_aluno():
    matricula = int(input("Digite a matrícula do aluno: "))

    for aluno in alunos:
        if aluno["matricula"] == matricula:
            print("\n===== ALUNO ENCONTRADO =====")
            print(f"Matrícula: {aluno['matricula']}")
            print(f"Nome: {aluno['nome']}")
            print(f"Idade: {aluno['idade']}")
            return

    print("Aluno não encontrado!")