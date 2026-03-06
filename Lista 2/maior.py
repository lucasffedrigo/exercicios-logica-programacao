'''
Faça uma função que recebe dois nomes e duas idades e informa quem é mais velho
'''
from TreinandoImport import Pessoa
import TreinandoImport
@dataclass

class Pessoa:
    nome: str
    idade: str
    
def maior_idade(p1: Pessoa, p2: Pessoa):
    
    
    if p1.idade > p2.idade:
        print(p1.nome, 'é mais velho')
    print(p2.nome, 'é mais velho')

p1 = Pessoa('Lucas', 18)
p2 = Pessoa('Flavio', 25)
maior_idade(p1, p2)


