
def indica_combustivel(preco_alcool: float, preco_gasolina: float) -> str:
    '''
    Indica qual o a vantagem em escolher o combustivel; Produz 'alcool' se for menor ou igual a 70% do preço da gasolina

    >>> indica_combustivel(4.000, 6.000)
    'alcool'
    >>> indica_combustivel(4.200, 6.000)
    'alcool'
    >>> indica_combustivel(4.000, 5.000)
    'gasolina'
    '''

    if preco_alcool <= preco_gasolina * 0.7:
        return 'alcool'
    return 'gasolina'

print(indica_combustivel(4.000, 6.000))