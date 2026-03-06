''' Escreva um algoritmo recursivo que calcula o máximo de um arranjo de inteiros.'''

def maximo(lista: list[int], n: int) -> int:
    '''[10, 20, 30, 5, 10]'''

    if n == 1:
        return lista[0]
    else:
        aux = maximo(lista, n - 1)
        if lista[n-1] > aux:
            return lista[n-1]
        else:
            return aux

print(maximo([10, 20, 80, 5, 100], 5))