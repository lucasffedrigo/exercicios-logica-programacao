'''4. Escreva um algoritmo recursivo que recebe uma lista de inteiros e um numero x e devolve o índice de x nessa lista
ou o valor None (indicando que x não aparece na lista).'''

#[50, 20, x10, 60, 60]
def Encontra_X(lista: list[int], n: int, x: int) -> None:
    if n == 0:
        return None
    else:
        indice = -1
        if lista[n - 1] == x: 
            return n - indice - 1
        return Encontra_X(lista, n - 1, x)
    
print(Encontra_X([50, 20, 10, 550], 4, 50))