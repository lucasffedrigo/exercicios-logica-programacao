def cria_matriz(A: list[int], m: int, n: int) -> list[list[int]]:
    if m == 0:
        return []
    mat = cria_matriz(A, m-1, n)
    mat.append(A[(m-1)*n : m*n])
    return mat

print(cria_matriz([1,2,3,4,5,6], 6, 6))