'''
Recebo um numero inteiro e retorno sua dezena

Exemplos:
>>> Resto_divisao(152)
52
>>> Resto_divisao(510)
10
'''
def Resto_divisao(numero: int) -> int:
  

    return numero % 100

print(Resto_divisao(111550))