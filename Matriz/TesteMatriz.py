
def Soma_Matriz(Matriz1: list[list[int]], Matriz2: list[list[int]] ) -> list[int]:
    resultado = []
    Matriz3 = []
    for linha in range(len(Matriz1)):
        for coluna in range(len(Matriz2[linha])):
            resultado.append(Matriz1[linha][coluna] + Matriz2[linha][coluna])
            Matriz3.append(resultado)
    return Matriz3

print(Soma_Matriz([[10, 10, 30]], [[10, 10, 30]]))