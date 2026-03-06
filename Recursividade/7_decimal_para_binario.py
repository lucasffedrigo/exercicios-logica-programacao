'''7. Escreva uma função que recebe um número positivo em decimal e devolve uma string representando o número em
binário.'''

def Transforma_binario(numero: int) -> str: 

    acumula_binario = " "

    if numero == 0:
        return acumula_binario
    elif (numero % 2) == 0:
        acumula_binario = "0" + acumula_binario
        return (Transforma_binario(numero // 2)) + acumula_binario
    elif (numero % 2) == 1:
        acumula_binario = "1" + acumula_binario
        return (Transforma_binario(numero // 2)) + acumula_binario


        
            
print(Transforma_binario(10))