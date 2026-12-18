from flask import Flask, render_template, request
app=Flask(__name__)
menu = [("index", "Home"), ("gioco", "Il gioco"),
        ("classifiche", "Classifiche"), ("regole", "Regole")]

@app.route("/")
def index():
    return render_template("index.html", menu=menu)
@app.route("/gioco", methods=["GET", "POST"])
def gioco():
    nome = request.form.get("nome", "").strip()
    return render_template("gioco.html", menu=menu, nome=nome)
@app.route("/classifiche")
def classifiche():
    return render_template("classifiche.html", menu=menu)
@app.route("/regole")
def regole():
    return render_template("regole.html", menu=menu)
@app.route("/nik")
def nik():
    if request.method == "POST":
        return render_template("nik.html")
    return render_template("form.html")
if __name__=="__main__":
    app.run(debug=True)

