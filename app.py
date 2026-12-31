from flask import Flask

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return "Pagina inicial da API de controle de gastos"
