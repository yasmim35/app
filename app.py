from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    mensagem = ""

    if request.method == "POST":
        nome = request.form["nome"]
        departamento = request.form["departamento"]
        tipo = request.form["tipo"]
        descricao = request.form["descricao"]

        mensagem = "Solicitação enviada com sucesso!"

        return render_template(
            "index.html",
            mensagem=mensagem,
            nome=nome,
            departamento=departamento,
            tipo=tipo,
            descricao=descricao
        )

    return render_template("index.html", mensagem=mensagem)


if __name__ == "__main__":
  app.run(host="0.0.0.0", port=5000)
