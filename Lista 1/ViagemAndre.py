'''
O André viaja muito. Sempre antes de fazer uma viagem ele calcula o quanto ele irá gastar com combustível. Ele
determina a distância que ele irá percorrer na viagem, o preço do litro do combustível e consulta as suas anotações
para ver o consumo do carro, isto é, a quantidade de quilômetros que o carro anda com um litro de combustível e
então faz o cálculo do custo. O André acha um pouco chato fazer os cálculos na mão, então ele pediu para você
escrever um programa que faça os cálculos para ele. 

Distancia | Preço Litro | Consumo p/ litro | Consumo 
'''

def Calculo(Distancia, consumo, preco: float) -> float:
    '''
    A função recebe a **distancia** e divide pelo **consumo** do carro, entao multiplica pelo preco do **litro**, para saber quanto ira gastar numa viagem
    '''

    return (Distancia/consumo)*preco

print(Calculo(400, 5, 4))