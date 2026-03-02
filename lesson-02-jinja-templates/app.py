"""
Lesson 2 — Jinja Templates

Goal: Render an HTML template with variables, loops, and inheritance.
Run:  python app.py
Visit: http://localhost:8080
"""
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    skills = ["Python", "Flask", "AWS", "Docker", "Kubernetes"]
    return render_template("index.html", title="My Skills", skills=skills)


@app.route("/about")
def about():
    return render_template("about.html", title="About")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
