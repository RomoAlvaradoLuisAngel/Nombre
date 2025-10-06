from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    arr = ["Luis", "Paco", "Rosita", "Martin", "Messi"]
    autor = "Luis Angel Romo Alvarado"
    return render_template("index.html", nombre = autor, amigos = arr)

@app.route("/p1")
def futbol():
    jugadores = ["Messi", "Cristiano", "Neymar", "Mbappe"]
    autor = "FIFA"
    return render_template("index.html", Juga = jugadores, dueno = autor)

@app.route("/p2")
def gumball():
    pers = ["Gumball", "Darwin", "Anais", "Richard", "Watterson"]
    autor = "Ben Bocquelet"
    return render_template("index.html", creador = autor, personajes = pers)

@app.route("/p3")
def liga():
    equipos = ["Cruz azul", "America", "Chivas", "Toluca"]
    dueno = "Federacion Mexicana de Futbol"
    return render_template("index.html", grandes = equipos, duenos = dueno)

if __name__ == "__main__":
    app.run(debug=True)
    