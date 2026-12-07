import sqlite3


def criar_tabelas(caminho_banco):
    conn = sqlite3.connect(caminho_banco)
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON")
    cursor.execute("""CREATE TABLE IF NOT EXISTS categorias(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT UNIQUE NOT NULL
                    )""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS gastos(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    descricao TEXT NOT NULL,
                    valor INTEGER NOT NULL,
                    data TEXT NOT NULL,
                    categoria_id INTEGER NOT NULL,
                    FOREIGN KEY (categoria_id) REFERENCES categorias(id)
    )""")

    conn.commit()
    conn.close()
