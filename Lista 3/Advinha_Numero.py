
from enum import IntEnum
import random


class Numeros(IntEnum):
    Numero_Aleatorio = random.randint(1,100)
    Numero_Chances = 5

    Chute: int

Contador_chutes = 0
try:
    Numeros.Chute = int(input('Coloque seu primeiro chute para começar o jogo: '))
    
except ValueError:
    print("Entrada invalida, digite um numero valido")


print(Numeros.Numero_Aleatorio)
while(Numeros.Numero_Aleatorio != Numeros.Chute) and (Contador_chutes < Numeros.Numero_Chances):

    if Numeros.Chute > Numeros.Numero_Aleatorio:
        print("-----------------------------")
        print("Coloque um numero menor")
        

    else:
        print("-----------------------------")
        print("Coloque um numero maior")   
        
    Contador_chutes += 1

    if Contador_chutes >= Numeros.Numero_Chances:
            break
    
    Numeros.Chute = int(input('Tente novamente: '))
    print("Voce esta na seu" , Contador_chutes, "° chute")
    

if Numeros.Chute == Numeros.Numero_Aleatorio:
    print("-----------------------------")
    print("Parabéns! Você acertou o número.")
    print("-----------------------------")
else:
    print("-----------------------------")
    print ("Suas chances acabaram. O numero era: ", Numeros.Numero_Aleatorio)       
    print("-----------------------------")
    




