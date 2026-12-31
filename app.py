from flask import Flask
from database import listar_gastos, criar_tabelas

CAMINHO_BANCO = "gastos.db"

criar_tabelas(CAMINHO_BANCO)

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return "Pagina inicial da API de controle de gastos"


@app.route("/gastos", methods=["GET"])
def gastos():
    lista_gastos = listar_gastos(caminho_banco=CAMINHO_BANCO)

    resultado = []

    for  id_gasto, descricao, valor, data, categoria in lista_gastos:
        resultado.append({"id": id_gasto, "descricao": descricao, "valor": valor, "data": data, "categoria": categoria})
    return resultado
