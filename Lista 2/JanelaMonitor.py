from dataclasses import dataclass

@dataclass



class Ponto:
    x: int
    y: int



def Janela(Ponto1: Ponto, Ponto2: Ponto, Click: Ponto) -> bool:

    if (Click.x > Ponto1.x and Click.x < Ponto2.x) and (Click.y > Ponto1.y and Click.y < Ponto2.y):
        return True
    return False

Ponto1 =  Ponto(30, 20)
Ponto2 =  Ponto(50, 60)
Click = Ponto(10, 10)

print(Janela(Ponto1, Ponto2, Click))


        