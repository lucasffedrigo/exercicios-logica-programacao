'''Faca um programa que preenche uma matriz com o produto do valor da linha e da coluna
de cada elemento. Em seguida, imprima na tela a matriz.'''

'''Exemplo: [[4, 5, 7], ]'''
def produto(matriz: list[list[int]])-> list[list]:
    resultado = [[]]

    for linha in range(len(matriz)):
        lista = []
        for elemento in range(len(matriz[0])):
