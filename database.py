import sqlite3


def conectar(caminho_banco):
    conn = sqlite3.connect(caminho_banco)
    conn.execute("PRAGMA foreign_keys = ON")

    return conn


def criar_tabelas(caminho_banco):
    conn = conectar(caminho_banco)
    try:
        with conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS categorias(
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            nome TEXT UNIQUE NOT NULL
                            )""")

            conn.execute("""CREATE TABLE IF NOT EXISTS gastos(
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            descricao TEXT NOT NULL,
                            valor INTEGER NOT NULL,
                            data TEXT NOT NULL,
                            categoria_id INTEGER NOT NULL,
                            FOREIGN KEY (categoria_id) REFERENCES categorias(id)
            )""")

    finally:
        conn.close()


def adicionar_categoria(caminho_banco, nome):
    conn = conectar(caminho_banco)
    try:
        with conn:
            cursor = conn.execute("INSERT INTO categorias (nome) VALUES (?)", (nome,))
            novo_id = cursor.lastrowid

    finally:
        conn.close()

    return novo_id


def adicionar_gasto(caminho_banco, descricao, valor, data, categoria_id):
    conn = conectar(caminho_banco)
    try:
        with conn:
            cursor = conn.execute(
                "INSERT INTO gastos (descricao, valor, data, categoria_id) VALUES (?, ?, ?, ?)",
                (descricao, valor, data, categoria_id),
            )
            novo_id = cursor.lastrowid

    finally:
        conn.close()

    return novo_id


def listar_categorias(caminho_banco):
    conn = conectar(caminho_banco)
    try:
        cursor = conn.execute("""SELECT categorias.id,
                            categorias.nome
                            FROM categorias
                            ORDER BY categorias.nome""")
        lista_categorias = cursor.fetchall()
    finally:
        conn.close()

    return lista_categorias


def listar_gastos(caminho_banco):
    conn = conectar(caminho_banco)
    try:
        cursor = conn.execute("""SELECT gastos.id,
                        gastos.descricao,
                        gastos.valor,
                        gastos.data,
                        categorias.nome
                        FROM gastos
                        JOIN categorias ON gastos.categoria_id = categorias.id
                        ORDER BY gastos.data""")
        lista_gastos = cursor.fetchall()
    finally:
        conn.close()

    return lista_gastos


def total_por_categoria(caminho_banco):
    conn = conectar(caminho_banco)
    try:
        cursor = conn.execute("""SELECT categorias.nome, COALESCE(SUM(gastos.valor), 0)
                        FROM categorias
                        LEFT JOIN gastos
                        ON gastos.categoria_id = categorias.id
                        GROUP BY categorias.nome
                        ORDER BY COALESCE(SUM(gastos.valor), 0) DESC
                        """)
        lista_total = cursor.fetchall()
    finally:
        conn.close()

    return lista_total
