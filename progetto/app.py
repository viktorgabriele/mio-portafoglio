from flask import Flask, render_template
app=Flask(__name__)
@app.route("/")
def index():
    return render_template("index.html")
@app.route("/gioco")
def gioco():
    return render_template("gioco.html")
@app.route("/classifiche")
def classifiche():
    return render_template("classifiche.html")
@app.route("/regole")
def regole():
    return render_template("regole.html")
if __name__=="__main__":
    app.run(debug=True)