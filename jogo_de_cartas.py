def card_game():
    
    '''Um duelo entre duas cartas de monstros, gerenciando os turnos,/
    calculando os danos e declarando o vencedor.'''
    
    dic = {}

    #recebe as informações do usuario
    dic["monstro_1"] = input("Insira o nome do primeiro monstro\n")
    dic["hp_1"] = ler_valor_positivo("Insira o HP\n")
    dic["ataque_1"]=ler_valor_positivo("Insira o ataque\n")

    dic["monstro_2"] = input("Insira o nome do segundo monstro\n")
    dic["hp_2"] = ler_valor_positivo("Insira o HP\n")
    dic["ataque_2"] = ler_valor_positivo("Insira o ataque\n")

    #mostra a informação de quem vai batalhar e a vida
    print("..............  A BATALHA VAI COMEÇAR  ..............")
    print(f"\n {dic["monstro_1"]} com {dic["hp_1"]} de vida contra {dic["monstro_2"]} com {dic["hp_2"]} vida\n")

    #conta quantas rodadas tiveram
    rodada = 1
    
    #codigo principal do jogo
    while True:

        #mostra a informação de quantas batalhas tiveram

        print(f"\n..............   BATALHA {rodada}  ..............\n")

        #faz o calculo de dano que o primeiro monstro causou
        dano = dic["ataque_1"]
        vida_total_2 = dic["hp_2"]
        dic["hp_2"] = max(0, vida_total_2 - dano)

        #mostra o dano que o atacante causou e a vida do defensor
        print(f"\n{dic["monstro_1"]} causou {dic["ataque_1"]} de dano")
        print(f"{dic["monstro_2"]} ficou com {dic["hp_2"]} de vida restante \n ")

        #mostra se o primeiro vencer
        if dic["hp_2"] <= 0:
            print(f" ... Parabéns, vencedor {dic['monstro_1']} ... ")
            break

        #faz o calculo de dano que o segundo monstro causou
        dano_2 = dic["ataque_2"]
        vida_total_1 = dic["hp_1"]
        dic["hp_1"] = max(0, vida_total_1 - dano_2)

        #mostra o dano que o atacante causou e a vida do defensor
        print(f"{dic["monstro_2"]} causou {dic["ataque_2"]} de dano")
        print(f"{dic["monstro_1"]} ficou com {dic["hp_1"]} de vida restante \n ")

        #mostra se o segundo vencer
        if dic["hp_1"] <= 0:
            print(f" ... Parabéns, vencedor {dic["monstro_2"]} ... ")
            break
        
        #conta as rodadas
        rodada += 1

#protege de dar erro, se colocarem vida menor ou igual a zero, números fracionados e se digitarem letras
def ler_valor_positivo(mensagem):
    while True:
        try:
            valor=int(input(mensagem))
            if valor <= 0:
                print("Valor inválido!")
            else:
                return valor
        except ValueError:
            print("Valor inválido!, por valor digite um número inteiro")

#inicia o jogo
card_game()

