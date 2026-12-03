import json

def verficar_cadastro():
    with open('avaliador/cadastro.json', "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)

    if not dados:
        return False
    else:
        return True

if verficar_cadastro():
    print('cadastro encontrado!')
else:
    print('cadastro não encontrado! Iniciando registro...')

def registrar_avaliador():
    print('\n==== CADASTRO DO AVALIADOR ====')
    nome = input('Nome completo: ')
    creci = input('CRECI: ')
    cnai = input('CNAI: ')
    endereco = input('endereço do profissional: ')

    dados = {
        'nome': nome,
        'creci': creci,
        'cnai': cnai,
        'endereco': endereco,
    }

    with open('avaliador/cadastro.json', 'w', encoding='utf-8') as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)

if not verficar_cadastro():
    registrar_avaliador()
else:
    print('cadastro encontrado')
