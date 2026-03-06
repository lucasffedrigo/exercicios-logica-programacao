
'''EXERCICIO
Leia o salário do funcionário e calcule e mostre o novo salário, bem como o valor de reajuste ganho e o índice
reajustado, em percentual.
'''
'''ANALISE
Recebe o quanto o funcionário ganha e utiliza as quantidades de aumento delimitadas pela impresa para aplicar o reajuste de salario
>>>  


'''
'''TIPOS DE DADOS
FUNÇÃO:
Reajusta(Salario: float) -> float
DADOS:
Será o *Salario e o porcentual de aumento
'''
from enum import Enum

class Porcentual(Enum):
    Primeiro_porcentual = 0.15
    Segundo_porcentual = 0.12
    Terceiro_porcentual = 0.10
    Quarto_porcentual = 0.07
    Quinto_porcentual = 0.04

def Reajusta(Salario: int) -> None:
    
    
    if Salario <= 400:
        Aumento = Salario * Porcentual.Primeiro_porcentual.value
        print("A sua porcentagem de aumento sera:", Porcentual.Primeiro_porcentual)
    elif Salario > 400 and Salario <= 800:
        Aumento = Salario * Porcentual.Segundo_porcentual.value
        print("A sua porcentagem de aumento sera:", Porcentual.Segundo_porcentual)
    elif Salario > 800 and Salario <= 1200:
         Aumento = Salario * Porcentual.Terceiro_porcentual.value
         print("A sua porcentagem de aumento sera:", Porcentual.Terceiro_porcentual)  
    elif Salario > 1200 and Salario <= 2000:
         Aumento = Salario * Porcentual.Quarto_porcentual.value
         print("A sua porcentagem de aumento sera multiplicado por: ", Porcentual.Quarto_porcentual.value)
    else:
          Aumento = Salario * Porcentual.Quinto_porcentual
          print("A sua porcentagem de aumento sera:", Porcentual.Quinto_porcentual)
    
    print("Salario Atual:", Salario)
    print("O seu aumento sera de:", Aumento)
    Salario = Salario + Aumento
    print("Salario pós aumento:", Salario)
    
Reajusta(2000)