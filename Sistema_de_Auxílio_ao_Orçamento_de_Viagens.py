def converte_brl():
    
    "calcular o balanço financeiro de uma viagem (para Europa) e verifique se o orçamento \
    é suficiente para cobrir os custos previstos."

    #armazena as informações
    dic={}

    #recebe as informações necessárias
    valor_disponivel=float(input("Informe o valor disponível para viagem em Real\n"))
    pais=input("Informe o país de destino\n")
    custo_da_passagem=float(input("Informe o custo da passagem em Real\n"))
    custo_diario=float(input("Informe o custo da hospedagem por dia em Euro\n"))
    quantidade_de_dias=int(input("Informe quantos dias irá durar sua viagem\n"))

    #faz os cálculos de hospedagem, custo da viagem e o valor que sobra
    euro = 6.1
    custo_hospedagem = (custo_diario*euro)*quantidade_de_dias
    custo_total = custo_hospedagem + custo_da_passagem
    valor_restante = valor_disponivel - custo_total
    
    #adiciona os valores no dicionário
    dic["Custo Hospedagem"]=custo_hospedagem
    dic["Custo Total"]=custo_total
    
    #confere se tem orçamento suficiente
    if valor_disponivel >= custo_total:
        dic["Status do orçamento"] = "Orçamento possível"
        #confere se os dias são maiores que 0
        if quantidade_de_dias > 0:
            dic["Valor restante"] = valor_restante
            dic["Viagem será marcada"] = "Viável"
            print(dic)
        else:
            dic["Valor restante"] = valor_restante
            dic["Viagem será marcada"] = "Não Viável"
            print(dic)
    #confere se tem orçamento suficiente            
    else:
        dic["Status do orçamento"]="Orçamento não possível"
        dic["Valor que falta"] = valor_restante
        print(dic)

#inicia quando clica em iniciar
converte_brl()
