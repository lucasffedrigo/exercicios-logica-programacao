'''O governo federal aumentou o valor da pensão do INSS em 5% e agora precisa atualizar a pensão de todos os
pensionistas. Ajude o governo e projete uma função que calcule o novo valor de uma dada pensão.'''

def aumento(salario: float) -> float:
    ''' 
        A função aumento recebe o salario do funcionário e devolve o valor aumentado em 5%
        Exemplos:
        >>> aumento(1500)
        1575.0
        >>> aumento(200)
        210.0
        >>> aumento(0)
        0.0
    '''
    valor_aumento = ((salario / 100)*5)
    Ajuste = salario + valor_aumento
    return Ajuste
                                               
print (aumento(0)) 
   
   

