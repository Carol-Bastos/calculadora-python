from flask import Flask, request, jsonify
from flask_cors import CORS
app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "API da Calculadora está funcionando 🚀"


def soma(num1, num2):
    return num1 + num2

def subtracao(num1, num2):
    return num1 - num2

def multiplicacao(num1, num2):
    return num1 * num2

def divisao(num1, num2):
    if num2 == 0:
        return "Erro: divisão por zero"
    return num1 / num2  # melhor que // para calculadora comum

@app.route("/calcular", methods=["POST"])
def calcular():
    dados = request.json
    num1 = float(dados["num1"])
    num2 = float(dados["num2"])
    operador = dados["operador"]

    if operador == "+":
        resultado = soma(num1, num2)
    elif operador == "-":
        resultado = subtracao(num1, num2)
    elif operador == "*":
        resultado = multiplicacao(num1, num2)
    elif operador == "/":
        resultado = divisao(num1, num2)
    else:
        return jsonify({"resultado": "Operação inválida"})

    return jsonify({"resultado": resultado})

if __name__ == "__main__":
    app.run(debug=True)
app.run (debug=True, port=5001 )
