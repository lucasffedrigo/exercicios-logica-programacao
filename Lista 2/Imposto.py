'''
Cada cidadão de um país, cuja moeda chama dinheiro, tem que pagar imposto sobre a sua renda. Cidadãos que
recebem até 1000 dinheiros pagam 5% de imposto. Cidadãos que recebem entre 1000 e 5000 dinheiros pagam 5%
de imposto sobre 1000 dinheiros e 10% sobre o que passar de 1000. Cidadãos que recebem mais do 5000 dinheiros
pagam 5% de imposto sobre 1000 dinheiros, 10% de imposto sobre 4000 dinheiros e 20% sobre o que passar de
5000. Projete uma função que calcule o imposto que um cidadão deve pagar dado a sua renda.
'''


from dataclasses import dataclass
'''
Definir qual a margem de imposto o cidadão, em relação a quanto ganha, pagará de imposto.
 Sendo: até 1000 -> 5%;
de 1000 a 5000 -> 5% de 1000 + 10% do que passar
5000+ -> 5% de 1000 + 10% de 4000 + 20% do que passar de 5k

'''
@dataclass


class Dinheiro:
    valor: int
 
 


def Imposto(Menor_imposto: Dinheiro, Medio_imposto: Dinheiro, Maior_imposto: Dinheiro) -> Dinheiro:
    Menor_imposto = Menor_imposto * 0.5
    Medio_imposto = Medio_imposto * 0.10
    Maior_imposto = Maior_imposto * 0.20

def Tributação(valor: int) -> Dinheiro.Maior_imposto:

    Quanto_pagar: int
    
    if valor <= 1000:
        Quanto_pagar = Dinheiro.Menor_imposto
        valor = valor + Quanto_pagar
        return valor

    elif valor > 1000 <= 5000:
        Quanto_pagar = (Dinheiro.Menor_imposto * 1000) + (Dinheiro.Medio_imposto * (valor - 1000))
        valor = valor + Quanto_pagar
        return valor

    elif valor > 5000:
        Quanto_pagar = (Dinheiro.Menor_imposto * 1000) + (Dinheiro.Medio_imposto * (valor - 1000)) + (Dinheiro.Maior_imposto * (valor - 5000))
        valor = valor + Quanto_pagar
        return valor

print(Tributação(8000))
