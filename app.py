from flask import Flask, render_template, request, redirect
from model.livro import Livro

app = Flask(__name__)

livros = []

@app.route("/")
def index():
    return render_template("index.html", livros=livros)

@app.route("/adicionar", methods=["POST"])
def adicionar():
    titulo = request.form["titulo"]
    autor = request.form["autor"]
    novo_livro = Livro(titulo, autor)
    livros.append(novo_livro)

    return redirect("/")

@app.route("/reservar/<int:id>")
def reservar(id):
    if 0 <= id < len(livros):
        livros[id].reservado = True
        livros[id].disponibilidade = "Reservado"
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)