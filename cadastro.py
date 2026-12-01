from dados import alunos


def cadastrar_aluno():
    matricula = int(input("Digite a matrícula do aluno: "))

    for aluno in alunos:
        if aluno["matricula"] == matricula:
            print("Matrícula já cadastrada!")
            return

    nome = input("Digite o nome do aluno: ")
    idade = int(input("Digite a idade do aluno: "))

    aluno = {
        "matricula": matricula,
        "nome": nome,
        "idade": idade
    }

    alunos.append(aluno)

    print("Aluno cadastrado com sucesso! 65456456465456456456")