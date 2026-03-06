'''
 Coleta o nome, conta a quantidade de letras e compara para ver se encaixa no padrao mediano ou não

 >>> mediano(lucas)
 Seu nome eh mediano
 >>> mediano(Gonçalves)
 Seu nome não se encaixa no parametro
'''

def mediano():

    nome = (input("Digite o seu nome: "))
    quantidade_letras = len(nome)
   
    if quantidade_letras > 3 and quantidade_letras < 8:
          print("Seu nome eh mediano")
    else:
          print("Seu nome nao se encaixa no parametro")
mediano()
   




    
    


    
