import sqlite3

def conectar():

    conexao = sqlite3.connect('banco/avaliapro.db')

    return conexao

def criar_tabela():
    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS avaliacoes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo_imovel TEXT,
            endereco TEXT,
            area REAL,
            bairro TEXT
        )
    """)
    conexao.commit()
    conexao.close()