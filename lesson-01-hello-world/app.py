"""
Lesson 1 — First Flask Application

Goal: Create the minimum Flask app and return plain text from the root route.
Run:  python app.py
Visit: http://localhost:8080
"""
from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello_world():
    return "Hello, World! — My first Flask application."


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
