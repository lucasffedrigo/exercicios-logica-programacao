'''9. Escreva um algoritmo recursivo que determina se uma string é um palíndromo.'''

def descobre_palindromo(string: str) -> bool:
    
    if len(string) == 0:
        return True
    else:
        if string[0] == string[-1]:
            return descobre_palindromo(string[0: len(string)-1] and string[len(string)-1:0])
        else:
            return False
'''
string = "Lucas"
print(string[0: len(string)-1] and string[len(string)-1:0])'''
print(descobre_palindromo("rennerr"))