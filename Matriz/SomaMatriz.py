'''
Projete uma função que recebe duas matrizes e devolve a soma dessas duas matrizes, isto é, A + B = C tal que
cij = aij + bij .
'''
Matriz1 = [[1, 2, 3]]
Matriz2 = [[9, 8, 7]]
def Soma_Matriz(Matriz1: list[list[int]], Matriz2: list[list[int]]) -> list:
    #Analise: Os itens da Matriz1 [1, 2, 3] deverão somar os da Matriz2 [9, 8, 7]. Logo, as duas deverão ser percorridas em conjunto e serem somadas a cada vez que andar, formando assim uma nova matriz [10, 10, 10]
    Matriz3 = []
    for i in range(len(Matriz1)):
        linha = []
        for x in range(len(Matriz2[i])):
            linha.append(Matriz1[i][x] + Matriz2[i][x])

    Matriz3.append(linha)
    return Matriz3

print(Soma_Matriz(Matriz1, Matriz2))