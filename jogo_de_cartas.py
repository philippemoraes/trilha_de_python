def card_game():
    dic = {}
    dic["monstro_1"]=input("Insira o nome do monstro\n")
    dic["hp_1"]=int(input("Insira o HP\n"))
    dic["ataque_1"]=int(input("Insira o ataque\n"))

    dic["monstro_2"]=input("Insira o nome do monstro\n")
    dic["hp_2"]=int(input("Insira o HP\n"))
    dic["ataque_2"]=int(input("Insira o ataque\n"))

    while True:
        dano = dic["ataque_1"]
        vida_total_2 = dic["hp_2"]
        dic["hp_2"]= vida_total_2 - dano
        print(f"{dic["monstro_1"]} atacou {dic["monstro_2"]} ")
        if dic["hp_2"] <= 0:
            print(f"Parabens vencedor {dic['monstro_1']}")
            break
        dano_2 = dic["ataque_2"]
        vida_total_1 = dic["hp_1"]
        dic["hp_1"]= vida_total_1 - dano_2
        print(f"{dic["monstro_2"]} atacou {dic["monstro_1"]} ")
        if dic["hp_1"] <= 0:
            print(f"Parabens vencedor {dic["monstro_2"]}")
            break

card_game()

