'''5. Escreva um algoritmo recursivo que recebe uma lista de números inteiros e devolve uma lista contendo todos os
números não negativos.'''
#[50, 12, -1, -20, 30]
def Encontra_negativo(lista:list[int], n: int) -> list:
    lista_negativa = []
    
    if n == 1:
        return lista_negativa
    else:
        if lista[n - 1] >= 0:
            return Encontra_negativo(lista, n - 1)
        else:
           return Encontra_negativo(lista, n - 1) + [lista [n - 1]]
        
print(Encontra_negativo([50, -12, -1, -20, 30], 5))