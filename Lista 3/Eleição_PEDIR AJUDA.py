from enum import Enum

class Alternativa_Votos(Enum):
    Candidato1 = [50, 20, 30, 50]
    Candidato2 = [30, 10, 10, 10]
    Branco = [0, 0, 0, 0]

def SomaVotos(lista: list[int]) -> int:
    soma = 0
    for item in lista:
        soma += item
    return soma

def Computa_Votos(Candidato1: list[int], Candidato2: list[int], Branco: list[int]) -> None:
    while True:
        Votos_Validos = [Candidato1, Candidato2, Branco]
        
        
        total_votos_brancos = SomaVotos(Branco)
        total_votos_validos = SomaVotos(Votos_Validos)
            
        if total_votos_brancos > (total_votos_validos / 2):
            print("Será necessário fazer uma nova eleição")
        else:
            if SomaVotos(Candidato1) > SomaVotos(Candidato2):
                soma = SomaVotos(Candidato1)
                print("O vencedor da eleição é o Primeiro candidato, com:", soma, "votos")
            else:
                soma = SomaVotos(Candidato2)
                print("O vencedor da eleição é o segundo candidato, com:", soma, "votos")
        break

Computa_Votos(Alternativa_Votos.Candidato1.value, Alternativa_Votos.Candidato2.value, Alternativa_Votos.Branco.value)
