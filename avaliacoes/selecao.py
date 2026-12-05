from avaliacoes.terreno import terreno
from avaliacoes.terreno_imovel import terreno_imovel
from avaliacoes.apartamento import apartamento


def selecionar_dados():


    while True:
    
        print('\n===============================')
        print('SELECIONE O TIPO DE IMÓVEL')
        print('===============================')
        print('')
        print('[1] terreno limpo \n[2] terreno com imóvel \n[3] apartamento')

        selecionar = input('Selecione o tipo da avaliação:')
        
        if selecionar == "1":
            print('Terreno limpo.')
            terreno()
            break
        elif selecionar == '2':
            print('terreno com imóvel.')
            terreno_imovel()
            break
        elif selecionar == '3':
            print('Apartamento.')
            apartamento()
            break
        else:
            print('opção inválida>')
            continue
