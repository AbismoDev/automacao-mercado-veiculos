import os
import sqlite3

def obter_conexao ():
    caminho_banco = os.path.join("data", "concessionaria.db")
    pasta_dados = "data"
    os.makedirs(pasta_dados, exist_ok=True)

    return sqlite3.connect(caminho_banco)

def iniciar_banco ():
    conexao = obter_conexao()
    cursor = conexao.cursor()
    cursor.execute('DROP TABLE IF EXISTS veiculos_seminovos')

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS veiculos_seminovos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            modelo TEXT NOT NULL,
            preco REAL NOT NULL,
            km INTEGER NOT NULL
        )    
    """)

    conexao.close()

def salvar_veiculos (lista_veiculos):
    conexao = obter_conexao()
    cursor = conexao.cursor()

    # Aqui vamos fazer o salvamento da lista
    cursor.executemany("INSERT INTO veiculos_seminovos(modelo, preco, km) VALUES (?, ?, ?)", lista_veiculos)
    conexao.commit()
    conexao.close()


def filtrar_oportunidades (km_maximo=40000, ordem="ASC"):
    conexao = obter_conexao()
    cursor = conexao.cursor()
    direcao = "DESC" if ordem.upper() == "DESC" else "ASC"

    query = f"""
            SELECT modelo, preco, km
            FROM veiculos_seminovos
            WHERE km <= ?
            ORDER BY preco {direcao}
        """   

    cursor.execute(query, (km_maximo,))

    oportunidades = cursor.fetchall()    
    conexao.close()
    return oportunidades