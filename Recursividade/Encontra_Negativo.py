def Encontra_Negativo(A: list[int], n)-> list:
    lista = []
    if n == 0:
        return []
    if A[n-1] < 0:  
        lista.append(A[n-1])
    return Encontra_Negativo(A, n-1) + lista
    

print(Encontra_Negativo([0,3,-3,5,-6,-9],6))