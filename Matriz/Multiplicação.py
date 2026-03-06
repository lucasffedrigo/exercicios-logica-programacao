'''
Projete uma função que faz a multiplicação de uma matriz por um valor real (multiplicação por escalar – todos
os elementos da matriz serão multiplicados pelo valor).
'''

def Multiplicação(Matriz: list[list[int]], elemento: float) -> list:
    resultado = []
    for i in range(len(Matriz)):
        for x in range (len(Matriz[i])):
            resultado.append(Matriz[i][x]* elemento)
    return resultado

print(Multiplicação([[10, 10, 10]], 2))







        
