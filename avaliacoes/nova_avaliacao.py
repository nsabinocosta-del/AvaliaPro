def iniciar_avaliacao():
    print("\n================================")
    print('INICIANDO NOVA AVALIAÇÃO')
    print("\n================================")

    print('\nàrea de criação de uma nova avaliação.')

def cadastrar_imovel():
    endereco = input('endereço: ')
    bairro = input('bairro: ')
    municipio = input('municipio: ')
    estado =  input('estado: ')

    while True:

        try:
            area = float(input('area do imóvel em m²: '))
            break      
        except ValueError:
            print('escreva um numero, por favor!')

    imovel = {
        'endereco': endereco,
        'bairro': bairro,
        'municipio': municipio,
        'estadi': estado,
        'area': area,
    }   