'''
Recebe uma string **nome** e verifica se a cadeia de caracter é esta contida na string Paula, retornando verdadeiro ou falso

Exemplo:
>>> Eh_Paula(Luisa)
False
>>> Eh_Paula(Carol)
False
>>> Eh_Paula(Paula)
True
'''
def Eh_Paula(nome: str) -> bool:

    EPaula = "Paula "
    return EPaula[5:] in str(nome)

print(Eh_Paula("Paula Latejano"))