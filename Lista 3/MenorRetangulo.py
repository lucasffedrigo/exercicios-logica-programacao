'''Analise
Fazer um RETANGULO DELIMITADOR, com a menor altura e largura, ou seja, grudado nos pontos
com lados paralelos a x e y

Tipos de dados:
- Classe para os pontos X e Y 
- Definição de um retangulo Lado_Lateral Lado_Cima
- Criar função para achar maior X e Y
- Criar função para achar menor X e Y
- Traçar uma linha 
'''
from dataclasses import dataclass

@dataclass

class Cordenadas:
    x: int 
    y: int
  
Ponto1 =  Cordenadas(5, 10)
Ponto2 =  Cordenadas(10, 5)
Retangulo = Cordenadas(0, 0)  


def Maior_X(Lista_X: list[int]) -> int:
    max = 0
    for i in Lista_X:
        if i > max:
            max = i 
    return max       

def Maior_Y(Lista_Y: list[int]) -> int:
    maxi = 0
    for i in Lista_Y:
        if i > maxi:
            maxi = i 
    return maxi  

def Faz_Retangulo(Primeiro_Ponto: Cordenadas, Segundo_Ponto: Cordenadas) -> Retangulo:

    Lista_X = [Ponto1.x, Ponto2.x]
    Lista_Y = [Ponto1.y, Ponto2.y]

    Retangulo.x = Maior_X(Lista_X)
    Retangulo.y = Maior_Y(Lista_Y)

    print(f"O lado do tringulo terá o valor: {Retangulo.y} ")
    print(f"Cima do tringulo terá o valor: {Retangulo.x} ")

Faz_Retangulo(Ponto1, Ponto2)