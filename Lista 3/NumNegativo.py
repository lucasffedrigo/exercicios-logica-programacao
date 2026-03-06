
'''
Projete uma função que verifica se um arranjo com 5 números inteiros tem mais números positivos ou negativos.
'''

'''Analise
Função deve contar numeros positivos e negativos, então verificar qual existe mais
'''
'''TIPOS DE DADOS
list (numeros positivos e negativos)
Variavel de numeros positivos
Variavel de numeros negativos
'''
'''Especificação
Será feito uma função na qual coleta a quantidade de numeros positivos e negativos, assim comparando para chegar em qual sinal existe em maior abundancia

Encontra_abundancia([-20, 50, 60, 30, -1])
>>> "Mais numeros positivos"

Encontra_abundancia([-20, -50, -60, -30, -1])
>>> "Mais numeros negativos"

Encontra_abundancia([-0, 0, 0, 0, -0])
>>> "Mais numeros 

'''

def Encontra_abundancia(lista: list) -> int:

    lista_positiva = []
    lista_negativa = []

    for i in lista:
        if i < 0:
            lista_negativa.append(i)   
        elif i > 0:
            lista_positiva.append(i)  
        else:
            return("Voce inseriu elementos invalidos")
        
    tamanho_listaPos = len(lista_positiva)
    tamanho_listaNeg = len(lista_negativa)

    if tamanho_listaNeg > tamanho_listaPos:
        return("Existem mais elementos negativos na lista")
    return("Existem mais elementos positivos na lista")

print(Encontra_abundancia([-20, -50, -60, 30, -1]))


    