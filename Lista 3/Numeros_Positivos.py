
def Valores_Corretos(lista_Valores: list[int]) -> list:
    lista_Verdadeira = []
    lista_errada = []
    for i in lista_Valores:
        if i > 0:
            lista_Verdadeira.append(i)
        else:
            lista_errada.append(i)  
    return lista_Verdadeira
    
print(Valores_Corretos([50, 20, 30, -50, -10]))
    