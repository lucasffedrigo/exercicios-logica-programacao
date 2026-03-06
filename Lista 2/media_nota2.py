from enum import Enum, auto
''' A nota final em um disciplina é calculada pela média simples de 4 avaliações que valem de 0 a 10. A partir da nota final os alunos ficam em um de três situações: Aprovado, alunos com nota final maior ou igual a 7. Reprovado, alunos com nota menor que 4. Exame, alunos com nota maior igual a 4 e menores que 7. Projete uma função que indique a situação de um aluno dado as 4 notas das suas avaliações.
'''
'''
Calcula média de quatro notas de um aluno, indicando aprovação ou reprovação

>>> Aprova_aluno(pessoa.nota)
'''

class Situação(Enum):
    Aprovado = auto()
    Reprovado = auto()
    Exame = auto()




def Notas(media: float) -> Situação:
    notas: int = input("Coloque suas quatro notas em sequencia separadas por um espaço: ")
    # Dividindo a entrada em várias partes usando o espaço como delimitador
    notas = notas.split()

    #Media recebe cada vetor de notas em inteiro, para conseguir fazer o calculo
    media = int(notas[0] + notas[1] + notas[2] + notas[3]) / 4 
    
    if media >= 7:
        return Situação.Aprovado
    elif media <= 4:
        return Situação.Reprovado
    else: 
        return Situação.Exame

Aluno = Notas(Notas)
print(Aluno.name)
