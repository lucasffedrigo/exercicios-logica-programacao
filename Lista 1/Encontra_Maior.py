'''
(Desafio) Projete uma função que encontre o maior valor entre dois números dados.
'''

def Encontra_maior(numero1: float , numero2: float) -> float:
    '''1
    Recebe dois numeros divergentes, faz a comparação e exibe o maior.

    Exemplo:
    >>> Encontra_maior(30,40)
    40
    >>> Encontra_maior(50,40)
    50
    '''


    if numero1 > numero2:
        return numero1
    else:
        return numero2

print(Encontra_maior(40, 40))