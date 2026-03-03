"""
Lesson 3 — Routes, URL Parameters, and Conditionals

Goal: Practice multiple routes, dynamic URL segments, and Jinja conditionals.
Run:  python app.py
Visit: http://localhost:8080
"""
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    users = [
        {"name": "Anna", "role": "admin"},
        {"name": "Ben", "role": "user"},
        {"name": "Clara", "role": "user"},
    ]
    return render_template("home.html", users=users)


@app.route("/user/<name>")
def show_user(name):
    is_admin = name.lower() == "anna"
    return render_template("user.html", name=name, is_admin=is_admin)


@app.route("/calc/<int:a>/<int:b>")
def calc(a, b):
    return f"{a} + {b} = {a + b}"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
