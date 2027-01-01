from flask import Flask
from database import listar_gastos, criar_tabelas


app = Flask(__name__)

app.config["CAMINHO_BANCO"] = "gastos.db"

caminho_banco = app.config["CAMINHO_BANCO"]

criar_tabelas(caminho_banco)

@app.route("/", methods=["GET"])
def home():
    return "Pagina inicial da API de controle de gastos"


@app.route("/gastos", methods=["GET"])
def gastos():
    caminho_banco = app.config["CAMINHO_BANCO"]
    lista_gastos = listar_gastos(caminho_banco)

    resultado = []

    for id_gasto, descricao, valor, data, categoria in lista_gastos:
        resultado.append({"id": id_gasto, "descricao": descricao, "valor": valor, "data": data, "categoria": categoria})
    return resultado
