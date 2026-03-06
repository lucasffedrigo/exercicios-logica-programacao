from dataclasses import dataclass

''' EXERCICIO 3
João deseja fazer bolos para seus amigos, usando uma receita que indica que devem ser usadas 2 xícaras de farinha
de trigo, 3 ovos e 5 colheres de sopa de leite. Em casa ele tem A xícaras de farinha de trigo, B ovos e C colheres
de sopa de leite. João não tem muita prática com a cozinha, e portanto ele só se arriscará a fazer medidas exatas
da receita de bolo (por exemplo, se ele tiver material suficiente para fazer mais do que 2 e menos do que 3 bolos,
ele fará somente 2 bolos). Sabendo disto, ajude João escrevendo um programa que determine qual a quantidade
máxima de bolos que ele consegue fazer.'''

'''ANALISE
Receber a quantidade de ingredientes que João tem em casa e assim, comparar com base na receita, quantos bolos aqueles insumos são capazes de confeccionar

>>> Quantidade_Bolo(4, 3, 10)
1 bolo
>>> Quantidade_Bolos(8, 6, 10)
2 Bolos
>>> Quantidade_Bolos(1, 0, 5)
0 Bolos

'''

'''TIPOS DE DADOS
Variaveis constantes RECEITA: Farinha, ovos e leite 
Variaveis mutáveis: QUANTIDADE DE CADA INGREDIENTE QUE JOÃO TEM EM CASA
FUNÇÃO:
  
'''

@dataclass
class Ingredientes:
    Farinha: int
    Ovos: int
    Leite: int

Receita = Ingredientes(2, 3, 5)
Armazenados = Ingredientes(1, 6, 10)
Max_ingredientes = Ingredientes(0, 0, 0)

def Quantidade_Bolos(Receita: Ingredientes, Armazenados: Ingredientes) -> int:

    Max_ingredientes.Farinha = Armazenados.Farinha // Receita.Farinha
    Max_ingredientes.Ovos = Armazenados.Ovos // Receita.Ovos
    Max_ingredientes.Leite = Armazenados.Leite // Receita.Leite

    return min(Max_ingredientes.Ovos, Max_ingredientes.Farinha, Max_ingredientes.Leite)

Bolos = Quantidade_Bolos(Receita=Receita, Armazenados=Armazenados)
print("A quantidade de bolos que dá para fazer eh: ", Bolos)