from database import (
    criar_tabelas,
    adicionar_categoria,
    adicionar_gasto,
    listar_gastos,
    total_por_categoria,
    listar_categorias,
)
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
    criar_tabelas(caminho_banco=caminho)
    id_categoria = adicionar_categoria(caminho, "Mercado")

    assert id_categoria == 1


def test_adicionar_categoria_duplicada(tmp_path):
    caminho = tmp_path / "teste.db"
    criar_tabelas(caminho_banco=caminho)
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


def test_listar_categorias(tmp_path):
    caminho = tmp_path / "teste.db"
    criar_tabelas(caminho_banco=caminho)
    adicionar_categoria(caminho, "Transporte")
    adicionar_categoria(caminho, "Mercado")
    lista_categorias = listar_categorias(caminho_banco=caminho)

    assert lista_categorias == [(2, "Mercado"), (1, "Transporte")]


def test_listar_gastos(tmp_path):
    caminho = tmp_path / "teste.db"
    criar_tabelas(caminho_banco=caminho)
    adicionar_categoria(caminho, "Transporte")
    adicionar_categoria(caminho, "Mercado")
    adicionar_gasto(caminho, "Gasolina", 25000, "2026-12-16", 1)
    adicionar_gasto(caminho, "Alimentação", 15000, "2026-11-16", 2)
    lista_gastos = listar_gastos(caminho_banco=caminho)

    assert lista_gastos == [
        (2, "Alimentação", 15000, "2026-11-16", "Mercado"),
        (1, "Gasolina", 25000, "2026-12-16", "Transporte"),
    ]


def test_total_por_categoria(tmp_path):
    caminho = tmp_path / "teste.db"
    criar_tabelas(caminho_banco=caminho)
    adicionar_categoria(caminho, "Transporte")
    adicionar_categoria(caminho, "Mercado")
    adicionar_categoria(caminho, "Lazer")
    adicionar_gasto(caminho, "Gasolina", 25000, "2026-12-16", 1)
    adicionar_gasto(caminho, "Uber", 3000, "2026-12-14", 1)
    adicionar_gasto(caminho, "Alimentação", 15000, "2026-11-16", 2)
    adicionar_gasto(caminho, "Mercado", 40000, "2026-11-30", 2)
    lista_total = total_por_categoria(caminho)

    assert lista_total == [("Mercado", 55000), ("Transporte", 28000), ("Lazer", 0)]
