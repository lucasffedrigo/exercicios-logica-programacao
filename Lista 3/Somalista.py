'''Exercicio
Projete uma função que soma todos os valores de um arranjo de 7 números.
'''

'''Analise
Some os numeros de uma lista contendo 7 numeros

Exemplos:

Soma_lista([1, 2, 3, 4, 5 , 6, 7])
>>> 28
'''
'''Definição tipo de dados
Construa uma lista com 7 elementos
Percorra o elemento e acrescente em *soma_itens
'''

def Soma_Lista(lista: list[int])-> int:

    soma = 0

    for i in lista:
        soma = soma + i

    return soma

print(Soma_Lista([1, 2, 3, 4, 5, 6, 7]))


