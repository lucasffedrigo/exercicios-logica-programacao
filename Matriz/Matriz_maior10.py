'''1. Leia uma matriz 4 x 4, conte e escreva quantos valores maiores que 10 ela possui.'''

def conta_maiordez(matriz: list[list[int]]):
    resultado = []
    contador = 0
    for i in range(len(matriz)):
        lista = []
        for x in range(len(matriz[i])):
            if matriz[i][x] > 10:
                lista.append(matriz[i][x])
                contador += 1
            
        resultado.extend(lista)

    return print(f"Existem", contador,"valores maiores do que 10, que são respectivamente:", resultado)

print(conta_maiordez([[1, 2, 3, 4], [10, 15, 20, 30], [0, 0, 0, 0], [50, 0, 0, 0]]))    