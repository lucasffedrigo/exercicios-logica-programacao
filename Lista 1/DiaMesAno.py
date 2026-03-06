'''
Transformará a convensao Dia-Mes-Ano em Ano-Mes-Dia
'''

def conversao(dia, mes, ano):
    data_convertida = f"{ano}/{mes}/{dia}"
    '''
    Obtem as datas na convensão requisitada e retorna elas

    Exemplos: 
    >>> conversao(5, 5, 2003)
    2003, 5, 5
    >>> conversao(20, 05, 2010)
    2010, 05, 20
    '''

    return data_convertida

dia = 5
mes = 5
ano = 2003
data_convertida = conversao(dia, mes, ano)
print(data_convertida)





