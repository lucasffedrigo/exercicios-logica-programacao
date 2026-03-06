'''Exercicio
Em um determinado jogo os jogadores são classificados em níveis de 0 a 25 e este nível é atualizado semanalmente
baseado na quantidade de horas que o jogador jogou o jogo. Os jogadores que jogaram entre 4 e 5 horas permanecem
no mesmo nível. Os jogadores que jogaram menos que 4 horas diminuem um nível a cada 1 hora que faltou para
alcançar as 4 horas. Os jogadores que jogaram mais de 5 horas aumentam um nível a cada hora jogada além das
5 horas respeitando o limite máximo de 7 níveis. Desenvolva uma função que recebe o nível atual do jogador e a
quantidade de horas jogadas em uma semana e calcula o novo nível do jogador.
'''
'''ANALISE


'''

def SistemaNivel(Nivel_Atual: int, HorasJogadas: int) -> None:

    Nivel_Max = 7
    if Nivel_Atual < 25:
         if HorasJogadas < 4:
            Nivel_Novo = Nivel_Atual - (4 - HorasJogadas)
            print ("O seu novo nivel é:", Nivel_Novo)
         elif HorasJogadas >= 4 and HorasJogadas <= 5:
            Nivel_Novo = Nivel_Atual
            print ("O seu nivel continua o mesmo:", Nivel_Novo)

         elif HorasJogadas > 5 and  HorasJogadas < 12:
            Nivel_Novo = Nivel_Atual + (HorasJogadas - 5)
            print ("O seu novo nivel é:", Nivel_Novo)
            if Nivel_Atual > Nivel_Max:
               Nivel_Novo = Nivel_Max
         else: 
             print("Lembre que só pode upar 7 niveis em uma semana")
    else:
        print("Voce esta no nivel maximo")
            
    return Nivel_Novo   

         

SistemaNivel(10, 13)