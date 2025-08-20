from flask import Flask

app = Flask(__name__)

@app.route("/")
def principal():
    return "Hola profe esta es mi pagina web!!!!!!!! "

if __name__ == '__main__':
    app.run(debug=True, port=3500)