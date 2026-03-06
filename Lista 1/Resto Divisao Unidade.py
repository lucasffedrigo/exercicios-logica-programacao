'''
Recebera um numero inteiro e devolverá apenas a unidade dele

>>> resto_unidade(152)
2
>>> resto_unidade(12)
2
'''
def resto_unidade(numero: int) -> int:
    '''
    O numero tipo inteiro irá retornar o resto da divisão por 10
    '''
    return numero % 10
 
print(resto_unidade(12))