'''3. Escreva um algoritmo recursivo que recebe uma lista de inteiros e verifica se todos os números são pares.'''
'''[2, 4, 6, 8]'''
def verifica(lista: list[int], n: int) -> bool:
    if n == 0:
        return True
    else:
        if (lista[n - 1] % 2) != 0:
            return False
        return verifica(lista, n - 1)

print(verifica([4, 1, 4, 8], 4))
    