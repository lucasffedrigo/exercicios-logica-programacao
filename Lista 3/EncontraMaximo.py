'''
Projete uma função que encontra o valor máximo de um arranjo com 5 números.
'''
'''

'''
'''Definição tipos de dados
Lista com 5 numeros

'''

def Maximo_Lista(lista: list)-> int:

    Maximo = lista[0]
    aux = 0
    for i in lista:
        if i > Maximo:
            Maximo = i 
        aux = aux + 1
    return aux 
    
print(Maximo_Lista([3, 5, 10, 10, 22, 50]))

        