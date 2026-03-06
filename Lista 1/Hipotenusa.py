

import math

def Hipotenusa(cateto1, cateto2: int) -> float:
    '''
Recebe dois valores, potencializa em 2, os soma e extraia a raiz para obter a hipotenusa

>>> Hipotenusa(3,4)
 5

'''
    cateto: int = cateto1**2 + cateto2**2
    
    Hipotenusa = math.sqrt(cateto)
    return Hipotenusa

print(Hipotenusa(3,4))

