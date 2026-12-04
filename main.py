from menus.menu_principal import menu_principal
from avaliador.cadastro import inicializar_cadastro

def iniciar_sistema():
    print('iniciando sitema...')
    inicializar_cadastro()
    menu_principal()

if __name__ == '__main__':
    iniciar_sistema()
