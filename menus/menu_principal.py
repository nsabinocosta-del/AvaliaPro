from avaliacoes.nova_avaliacao import iniciar_avaliacao
from avaliacoes.historico import listar_avaliacoes
from avaliacoes.gerenciar import gerenciar_avaliacoes
from configurações.preferencias import configurar_preferencias
from utils.encerramento import encerrar_sistema

def menu_principal():
    while True:
        print('\n================================')
        print('MENU PRINCIPAL')
        print('================================')
        print()
        print('1 - iniciar nova avaliação')
        print("2 - avaliações anteriores")
        print('3 - buscar imóveis')
        print('4 - configurações')
        print('5 - sair')
    
            
        opcao = int(input('selecione uma opção: '))
        if opcao == 0:
            break

        print(f'\nVocê seleciounou a opção {opcao}.')

        if opcao == 1:
            iniciar_avaliacao()
        elif opcao == 2:
            listar_avaliacoes()
        elif opcao == 3:
            gerenciar_avaliacoes()
        elif opcao == 4:
            configurar_preferencias()
        elif opcao == 5:
            encerrar_sistema()
            return
        else:
            print('opção invalida. Por favor tente novamente.')

        