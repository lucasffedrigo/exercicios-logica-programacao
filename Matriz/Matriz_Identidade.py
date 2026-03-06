'''
Uma matriz identidade é a matriz quadrada em que os elementos da diagonal principal são iguais a 1 e os demais
elementos são iguais a 0.
(a) Projete uma função que verifica se uma matriz é identidade.

(b) Projete uma função que recebe a dimensão de uma matriz quadrada n × n e devolve uma matriz identidade
de dimensão n × n.
'''

def Verifica_identidade(Matriz: list[list[int]])-> bool:
    
    Matriz2 = [[]]
    for i in range(len(Matriz)):
        for j in range(len(Matriz[i])):
            while ((i == j and Matriz[i][j] != 1) or (i != j and [i][j] != 0)):
                return False
    return True

#print(Verifica_identidade([[1, 0, 0], [0, 1, 0], [0, 0, 1]]))


def cria_identidade(n: int) -> list[list[int]]:
#Analise: A função receberá a dimensão e devolver a mesma dimensão porem com identidade
    '''Especificação: cria_identidade(n: int) -> list[list[int]]

    cria_identidade(4):
    [1, 0, 0, 0]
    [0, 1, 0, 0]
    [0, 0, 1, 0]
    [0, 0, 0, 1]
    n recebe o tamanho da matriz, multiplica por 2
    '''
    resultado = []
    for linha in range(n):
        lista = []
        for coluna in range(n):
            if linha == coluna:
                lista.append(1)
            else: 
                lista.append(0)
        resultado.append(lista)

    return resultado


matriz_identidade = cria_identidade(10,)
for linha in matriz_identidade:
    print(linha)