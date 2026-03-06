'''EXERCICIO 13
Projete uma função que recebe como entrada um arranjo dinâmico de números e uma posição e devolve um novo
arranjo sem o elemento da posição especificada.
'''

'''Analise
Será construido uma função na qual os parametros serão: 1. Uma lista 2. Indice que deseja excluir


def Exclui_Posição(Arranjo: list[int], Indice_excluir: int) -> list:


    Lista_correta = []

    for i in Arranjo:
        if i != Indice_excluir:
            Lista_correta += [i]
       

    return Lista_correta
            

print(Exclui_Posição([50, 20, 30, 10], 1))
'''
def Exclui_Posição(Arranjo: list[int], Indice_excluir: int) -> list:

    Lista_correta = []

    for i in range(len(Arranjo)): #itera sobre os índices da lista usando a função range
        if i != Indice_excluir: #verifica se o índice do elemento é diferente do índice a ser excluído
            Lista_correta.append(Arranjo[i]) #adiciona o elemento à lista correta usando o índice
    print(Arranjo[0])
    return Lista_correta
            

print(Exclui_Posição([50, 20, 30, 10], 2)) #imprime [50, 20, 10]
