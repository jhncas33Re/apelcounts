from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    if request.method == "POST":
        texto = request.form["texto"]
        resultado = len(texto)
    return render_template("index.html", resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)
