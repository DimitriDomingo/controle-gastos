import pytest
from app import app
from database import criar_tabelas, adicionar_categoria, adicionar_gasto

@pytest.fixture
def client(tmp_path):
    caminho = tmp_path / "teste.db"
    app.config["CAMINHO_BANCO"] = caminho
    criar_tabelas(caminho)
    return app.test_client()

def test_home(client):
    resposta = client.get("/")

    assert resposta.status_code == 200
    assert resposta.text == "Pagina inicial da API de controle de gastos"


def test_gastos_vazio(client):
    resposta = client.get("/gastos")

    assert resposta.status_code == 200
    assert resposta.json == []

def test_gastos_com_um_gasto(client):
    caminho = app.config["CAMINHO_BANCO"]
    adicionar_categoria(caminho,"Mercado")
    adicionar_gasto(caminho, "compras", 4500, "2027-01-01", 1)

    resposta = client.get("/gastos")

    assert resposta.status_code == 200
    assert resposta.json == [
        {"id": 1, "descricao": "compras", "valor": 4500, "data": "2027-01-01", "categoria": "Mercado"}
    ]