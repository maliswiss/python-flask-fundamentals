"""
Lesson 4 — GET vs POST Request Handling

Goal: Build a simple search form that responds to GET (show form) and POST (process input).
Run:  python app.py
Visit: http://localhost:8080
"""
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        query = request.form.get("query", "").strip()
        return render_template("search.html", query=query, submitted=True)
    return render_template("search.html", submitted=False)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
