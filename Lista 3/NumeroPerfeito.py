'''
Um número inteiro positivo n é perfeito se a soma dos seus divisores, exceto ele mesmo, é igual a n. Por exemplo,
6 é perfeito pois os divisores de 6 (exceto ele mesmo) são 1, 2 e 3 e a soma é igual a 6. O número 28 também é
perfeito, verifique você mesmo! Projete uma função que verifica se um número inteiro positivo é perfeito. Use as
mesmas dicas do exercício anterior.
'''

def Soma_Lista(lista: list[int])-> int:

    soma = 0

    for i in lista:
        soma = soma + i

    return soma


def NumeroPerfeito(Numero: int) -> None:

    Numeros_Divisao: int = []

    for i in range(1, (Numero//2) + 1):
        if Numero % i == 0:
            Numeros_Divisao.append(i)

    if (Soma_Lista(Numeros_Divisao)) == Numero:
        print('O numero {} é perfeito'.format(Numero))
    else:
        print('O numero {} não é perfeito'.format(Numero))

(NumeroPerfeito(2))
        