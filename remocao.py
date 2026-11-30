from dados import alunos


def remover_aluno():
    matricula = int(input("Digite a matrícula do aluno que deseja remover: "))

    for aluno in alunos:
        if aluno["matricula"] == matricula:
            alunos.remove(aluno)
            print("Aluno removido com sucesso!")
            return

    print("Aluno não encontrado!")