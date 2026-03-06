def Modifica_Lista(A: list[list[int]]) -> list[list[int]]:
    resultado = []

    for linha in A:
        if linha[0] != 2:
            nova_linha = []  # Criar uma nova lista para cada linha
            for coluna in linha:
                if coluna != 0:
                    nova_linha.append(1)
                else:
                    nova_linha.append(coluna)
            resultado.append(nova_linha)
    return resultado

print(Modifica_Lista([[1,2,3],[1,2,4]]))
'''    [[1,2,3],
       [1,2,3]]

'''