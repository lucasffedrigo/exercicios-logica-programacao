'''1. Escreva um algoritmo recursivo que soma todos os elementos de um arranjo de inteiros.'''

def soma_lista(lista: list, n: int) -> int:
    if n == 0:
        return 0
    return lista[n - 1] + soma_lista(lista, n - 1)

print(soma_lista([4, 3, 2, 1], 4))