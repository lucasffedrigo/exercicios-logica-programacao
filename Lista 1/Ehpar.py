

def Eh_par(numero: int) -> bool:
  '''
Recebe um numero inteiro e verifica se eh par com o resto da divisao por 2

Exemplos:
>>> Eh_par(10)
True
>>> Eh_par (15)
False
'''
  return numero % 2 == 0

print(Eh_par(15))

''' Outro Exemplo:
 numero = numero % 2 
   if numero == 0:
    return True
   else: 
     return False

'''
