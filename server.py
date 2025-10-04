import database # Py > Retorna dados necesidados da ./database/phones.JSON
import json
from flask import Flask, request,jsonify # Server api

app = Flask(__name__)

@app.route("/api/search/model")
def search_model():
    modelo = request.args.get("modelo")
    tipo = request.args.get("tipo")
    match tipo:
        case "list":
            return jsonify(database.pesquisar_model(modelo))
        
        case "unic":
            return jsonify(database.pesquisar_modelo_unic(modelo))

        case _:
            return jsonify(database.pesquisar_modelo_unic(modelo))


@app.route("/api/search/marca")
def search_marca():
    marca = request.args.get("marca")
    return jsonify(database.pesquisar_marca(marca))


if __name__ == "__main__":
    app.run(debug=True)