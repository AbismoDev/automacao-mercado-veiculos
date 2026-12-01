import os
import sqlite3

def obter_conexao ():
    caminho_banco = os.path.join("data", "concessionaria.db")
    pasta_dados = "data"
    os.makedirs(pasta_dados, exist_ok=True)

    return sqlite3.connect(caminho_banco)

def iniciar_banco ():
    try:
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
        return True
    except sqlite3.Error as e:
        print(f"[!] Erro ao inicializar SQLite: {e}")
        return False

def salvar_veiculos (lista_veiculos):
    conexao = None
    try:
        conexao = obter_conexao()
        cursor = conexao.cursor()
    
        cursor.executemany("INSERT INTO veiculos_seminovos(modelo, preco, km) VALUES (?, ?, ?)", lista_veiculos)
        conexao.commit()
        return True
    except sqlite3.Error as e:
        print(f"[!] Erro ao salvar lote no banco: {e}")
        if conexao:
            conexao.rollback()
    finally:
        if conexao:
            conexao.close()


def filtrar_oportunidades (km_maximo, ordem="ASC"):
    conexao = obter_conexao()
    cursor = conexao.cursor()
    direcao = "DESC" if ordem.upper() == "DESC" else "ASC"

    if km_maximo is not None:
        query = f"""
                SELECT modelo, preco, km
                FROM veiculos_seminovos
                WHERE km <= ?
                ORDER BY preco {direcao}
            """   
        cursor.execute(query, (km_maximo,))
    else:
        query = f"""
                SELECT modelo, preco, km
                FROM veiculos_seminovos
                ORDER BY preco {direcao}
            """   
        cursor.execute(query)

    oportunidades = cursor.fetchall()    
    conexao.close()
    return oportunidades