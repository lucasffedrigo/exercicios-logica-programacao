#Projete uma função que junta todas as string de um arranjo de 5 strings.

'''Definição tipo de dados

'''

def Junta_String(lista: list[str])->str:

    Conjunto: str = ' ' 
    for i in lista:
        Conjunto = Conjunto + i

    return(Conjunto)

print(Junta_String(['x','x','y','20']))