'''
14. Projete uma função que verifica se um arranjo de valores está em ordem não decrescente
'''

def Descubra_Crescente(lista: list[int]) -> bool:

    iterador = iter(lista)
    for i in range(len(lista)):

        contador = next(iterador)

        if contador < lista[i]:
            True
        else: 
            return False
    

print(Descubra_Crescente([120, 30, 1011110]))

