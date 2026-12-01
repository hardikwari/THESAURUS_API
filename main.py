from flask import Flask
from flask import render_template

app = Flask("__name__")

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/api/v1/<word>/")
def about(word):
    result = word.upper()
    return {"word":word, "Definition":result}


if __name__ == "__main__":
    app.run(debug=True, port = 5000)