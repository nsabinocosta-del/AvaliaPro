def terreno():
    print('Voce escolheu o terreno limpo!')
    print('')
    while True:
        try:
            valor = float(input('Valor: '))
            if valor <= 0:
                 print('o valor precisa ser maior que zero')
                 continue
            break

        except ValueError:
             print('Você só pode digitar numeros!')
    while True:
        try:            
            area = float(input('Área total em m²: '))
            if area <=0:
                print('a área precisa ser maior que zero!')
                continue
            break

        except ValueError:
            print('Digite uma area valiada')
    bairro = input('Bairro: ')
    while True:
        try: 
            profundidade = float(input('Profundidade: '))
            if profundidade <= 0:
                print('Digite uma profundidade valida!')
                continue
            break
        except ValueError:
            print('digite uma profundidade valida!')

    caracteristicas = input('Características do terreno: ')
    topografia = input('Topografia: ')
    observacoes = input('Observações: ')

    media_m2 = valor / area

    return {
        'valor': valor,
        'bairro': bairro,
        'area': area,
        'profundidade': profundidade,
        'caracteristicas': caracteristicas,
        'topografia': topografia,
        'observacoes': observacoes,
        'media_m2': media_m2
    }