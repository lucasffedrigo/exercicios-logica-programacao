
''''
Escreva um numero maior que três
'''
def MaximoTres(numero1: int, numero2: int, numero3: int) -> int:
    '''
    Encontra o valor maior entre os três numeros recebeidos

    Exemplo:
    >>> MaximoTres(50, 20, 40)
    50
    >>> MaximoTres(-1, 5, 0)
    5
    '''
    if numero1 > numero2:
        if numero1 > numero3:
            return numero1
        else: 
            return numero3
    else:
        if numero2 > numero3:
             return numero2
        else: 
            return numero3

print(MaximoTres(50, 20, 40))