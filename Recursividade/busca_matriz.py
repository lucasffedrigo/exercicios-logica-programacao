def busca(A: list[int], esq:int, dir: int, chave:int) -> int:
    if esq > dir:
        return -1
    
    meio = (esq + dir) // 2
    if A[meio] == chave:
        return meio
    elif A[meio] < chave:
        return busca(A, meio + 1, dir, chave)
    else:
        return busca(A, esq, meio - 1, chave)
    
#print(busca([1, 5, 6, 8, 10, 14], 0, 5, 10))

def busca_matriz(M: list[list[int]], chave: int) -> bool:
    for linha in M:
        if busca(linha, 0, len(linha)-1, chave) != 0:
            return True
    return False

print(busca_matriz([[5,7,12], [17, 19, 21], [40, 43, 45]], 3))