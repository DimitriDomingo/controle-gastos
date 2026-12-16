from database import criar_tabelas, adicionar_categoria, adicionar_gasto
import sqlite3
import pytest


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


def test_adicionar_categoria(tmp_path):
    caminho = tmp_path / "teste.db"
    criar_tabelas(caminho)
    id_categoria = adicionar_categoria(caminho, "Mercado")

    assert id_categoria == 1


def test_adicionar_categoria_duplicada(tmp_path):
    caminho = tmp_path / "teste.db"
    criar_tabelas(caminho)
    adicionar_categoria(caminho, "Mercado")

    with pytest.raises(sqlite3.IntegrityError):
        adicionar_categoria(caminho, "Mercado")


def test_adicionar_gasto(tmp_path):
    caminho = tmp_path / "teste.db"
    criar_tabelas(caminho_banco=caminho)
    adicionar_categoria(caminho, "Transporte")
    novo_id = adicionar_gasto(caminho, "Gasolina", 25000, "2026-12-16", 1)
    conn = sqlite3.connect(caminho)
    cursor = conn.cursor()
    linhas = cursor.execute("SELECT descricao FROM gastos").fetchall()
    conn.close()

    assert novo_id == 1
    assert ("Gasolina",) in linhas


def test_adicionar_gasto_categoria_inexistente(tmp_path):
    caminho = tmp_path / "teste.db"
    criar_tabelas(caminho_banco=caminho)

    with pytest.raises(sqlite3.IntegrityError):
        adicionar_gasto(caminho, "Gasolina", 25000, "2026-12-16", 1)
