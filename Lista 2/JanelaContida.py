from dataclasses import dataclass

@dataclass



class Ponto:
    x: int
    y: int

class Janela:
    Ponto_superior_esquerdo: Ponto
    Ponto_inferior_direito: Ponto

Janela1 = Janela.Ponto_inferior_direito(Ponto(50, 20))
Janela1 = Janela.Ponto_superior_esquerdo(Ponto(20, 80))

Janela2 = Janela.Ponto_inferior_direito(Ponto(50, 30))
Janela2 = Janela.Ponto_superior_esquerdo(Ponto(-20, -80))

def Verifica_Janela(Janela1:Janela, Janela2:Janela ) -> bool:

    if ((Janela1.Ponto_inferior_direito >= Janela2.Ponto_superior_esquerdo) and (Janela1.Ponto_superior_esquerdo < Janela2.Ponto_superior_esquerdo)) or ((Janela1.Ponto_superior_esquerdo < Janela2.Ponto_inferior_direito) and (Janela1.Ponto_superior_esquerdo > Janela2.Ponto_inferior_direito)):
        return True


Verifica_Janela(Janela1, Janela2)
    