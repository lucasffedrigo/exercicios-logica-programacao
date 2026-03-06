'''6. Escreva uma função recursiva que encontra a soma de uma progressão aritmética. São informados o termo inicial,
o número de termos da série e a diferença entre dois termos consecutivos. Por exemplo, a série

1 + 5 + 9 + 13 + 17 + 21 + 25 + 29 + 33 + 37 = 190'''

def progressão(Inicial: int, Serie: int, diferença: int) -> int:
    
    if Serie == 0:
        return Inicial
    else:
        return progressão(Inicial, Serie - 1, diferença)

print(progressão(0, 10, 4))