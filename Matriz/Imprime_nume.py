def imprime_numero(n: int)->list[list[int]]:
    matriz = []
    if n == 1:
        return [1]
    matriz.append([n*[n]])
    return imprime_numero(n-1) + matriz

#print(imprime_numero(4))
    

def imprime_numero_soma(n: int)-> list[list[int]]:
    matriz = []
    if n == 1:
        return [1]
    matriz.append(n[n-1], n*(n[+1]))
    return imprime_numero(n-1) + matriz

print(imprime_numero_soma(4))