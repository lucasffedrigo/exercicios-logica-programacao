'''ANALISE
O programa será uma calculadora na qual realiza quatro operações: Soma, Subtração, Divisao, Multiplicação
Deverá ser encerrado quando o Usuário quiser

DEFINIÇÃO TIPOS DE DADOS:

Operador: string (+, -, /, *) 
Operando: int (n2, n1)

ESPECIFICAÇÃO:


'''

def CalculaSoma(x: float, y) -> float:
    return x+y
    

def CalculaSubtração(x: float, y) -> float:
    return x-y


def CalculaDivisão(x: float, y) -> float:
    return x/y
  

def CalculaMultiplicacao(x: float, y) -> float:
    return  x*y
   

def Calculadora() -> None:

    
    while True:
         Operando = str(input("Coloque a operação que deseja: (+ - / *) ou NADA para sair: "))

         if Operando == 'NADA':
             print("Obrigado por utilizar a calculadora mágica :)")
             break
         if Operando != '+' or '-' or '/' or '*':
            print("Parametros errados, reinicie a calculadora mágica.")
            break

         x = float(input("Coloque o primeiro operando: "))
         y = float(input("Coloque o segundo operando: "))


         if Operando == "+":
              print("Resultado: ", CalculaSoma(x, y))
       
         elif Operando == "-":
               print("Resultado: ", CalculaSubtração(x, y))

         elif Operando == "/":
              print("Resultado: ", CalculaDivisão(x, y))

         elif Operando == "*":
            print("Resultado: ", CalculaMultiplicacao(x, y))

         else:
             print("Informações inválidas. ")
         print("_______________________________________________________")
   



Calculadora()

    
