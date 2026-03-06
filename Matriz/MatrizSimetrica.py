'''
5. Uma matriz é chamada simétrica quando, para qualquer elemento da matriz A, a igualdade aij = aji é verdadeira.
Construa uma função que determina se uma matriz é simétrica.'''

def transposta(matriz)-> bool:

    for linha in range(len(matriz)):

        for coluna in range (len(matriz[0])):
            if matriz[linha][coluna] != [coluna][linha]:
                return False
    return True        

# Exemplo de uso:
matriz_simetrica = [[1, 2, 3],
                   [2, 4, 5],
                   [3, 5, 6]]
print(transposta(matriz_simetrica))

