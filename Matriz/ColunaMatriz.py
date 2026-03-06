'''Projete uma função que recebe uma matriz e um índice indicando a coluna da matriz. Sua função deverá devolver
uma lista contendo todos os elementos que estão na coluna indicada.'''
#Será necessário criar um indice dentro de cada lista da matriz

def Imprime_Coluna(matriz: list[list], indice: int):
    
    for i in range(len(matriz)):
        for x in range(len(matriz[i])):
            if x == indice:
                print(matriz[i][x])

print(Imprime_Coluna([[1,2,3], [4, 5, 6], [7, 8, 9]], 1))

def coluna(m: list[list[int]], coluna: int) -> list[int]:
    resultado = []
    for i in range(len(m)):
        resultado.append(m[i][coluna])
    return resultado

    