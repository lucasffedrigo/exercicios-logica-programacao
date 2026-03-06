from dataclasses import dataclass
''' A nota final em um disciplina é calculada pela média simples de 4 avaliações que valem de 0 a 10. A partir da nota final os alunos ficam em um de três situações: Aprovado, alunos com nota final maior ou igual a 7. Reprovado, alunos com nota menor que 4. Exame, alunos com nota maior igual a 4 e menores que 7. Projete uma função que indique a situação de um aluno dado as 4 notas das suas avaliações.
'''
'''
Calcula média de quatro notas de um aluno, indicando aprovação ou reprovação

>>> Aprova_aluno(pessoa.nota)
'''
@dataclass
class pessoa:
        nome: str
        nota1: float
        nota2: float
        nota3: float
        nota4: float
    
aluno1 = pessoa('Lucas', 1.0, 1.0, 1.0, 1.0)
aluno2 = pessoa('Flavio', 50.0, 45.0, 55.0, 100.0 )

aluno1 = aluno2

def Aprova_alunos(aluno1: pessoa):
    notas = (aluno1.nota1 + aluno1.nota2 + aluno1.nota3 + aluno1.nota4) / 4

    if notas >= 70:
        print(aluno1.nome, 'Foi Aprovado com a nota: ', notas)
    elif notas <= 40:
        print(aluno1.nome, 'Foi reprovado com a nota:', notas)
    else:
         print("Teste")
Aprova_alunos(aluno1)








