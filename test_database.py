from database import criar_tabelas
import sqlite3


def test_criar_tabelas(tmp_path):
    caminho = tmp_path / "teste.db"
    criar_tabelas(caminho)

    conn = sqlite3.connect(caminho)
    linhas = conn.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table'"
    ).fetchall()
    conn.close()

    assert ("categorias",) in linhas
    assert ("gastos",) in linhas
