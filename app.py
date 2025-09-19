from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return "Olá, Mundo! Projeto DevOps no Ubuntu funcionando!"

if __name__ == "__main__":
    # A porta é lida da variável de ambiente PORT, ou 5000 como padrão
    port = int(os.environ.get("PORT", 5000))
    # O host 0.0.0.0 faz a aplicação ser acessível de fora do container
    app.run(debug=True, host='0.0.0.0', port=port)
