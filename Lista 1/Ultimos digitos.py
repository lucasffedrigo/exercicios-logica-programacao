
'''
Recebe um **numero** positivo e a sequencia '00', então verifica se a sequencia esta dentro do numero 
Exemplos:
>>> Verifica(150)
False
>>> Verifica(100)
True
'''
def Verifica(numero: str) -> bool:
    
    sequencia = '00'
    esta_presente = sequencia in str(numero)
    
    return esta_presente

print(Verifica(150))