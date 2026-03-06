'''
A Láurea Acadêmica é uma homenagem prestada a alunos que tiveram elevado nível de aproveitamento no curso
de graduação. Na UEM, todos os alunos que tiveram mais do que 2/3 das notas finais das disciplinas maiores do
que 9,0 recebem esta homenagem. Projete um programa que receba as notas finais de um aluno e determine se
ele receberá a Láurea Acadêmica.'''

#Analise: Obter notas finais do aluno e calcular se 2/3 dessas notazs são maior que 9.0

#Tipos de dados: Lista de notas finais, Lista de notas maiores que 9,0 e lista de notas menores que 9,0


def Defina_NotaGeral(lista_notas_finais: list)-> bool:
    
    lista_notas_maiores = []
    lista_notas_menores = []

    for i in lista_notas_finais:
        if i >= 9.0:
            lista_notas_maiores.append(i)
        else:
            lista_notas_menores.append(i)

    if len(lista_notas_menores) > len(lista_notas_maiores):
        return False
    elif len(lista_notas_maiores) >= 2 * len(lista_notas_menores):
        return True
    else:
        return False
    
print(Defina_NotaGeral([7.0, 8.0, 9.5, 9.0, 10.0, 9.0]))
