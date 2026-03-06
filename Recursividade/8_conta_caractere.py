'''8. Escreva um algoritmo recursivo que recebe uma string e um caracter e devolve o número de vezes que o caracter
aparece na string.'''

def conta_letra(string: str, caracter: str) -> int:
    
    contador = 0
    if len(string) == 0:
        return contador
    else:
        if caracter in string[0]:
            contador = contador + 1
            return conta_letra(string[1:], caracter) + contador
        else:
            return conta_letra(string[1:], caracter) + contador 
    

print(conta_letra("To nem ai cara", "c"))