"""
Lesson 5 — SQLite CRUD with Flask

Goal: Demonstrate full CRUD (Create, Read, Update, Delete) backed by SQLite.
Run:  python app.py
Visit: http://localhost:8080

This lesson teaches:
- sqlite3 module integration with Flask
- HTML forms posting to Flask routes
- Parameterized SQL queries (avoiding injection)
"""
import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_PATH = "emails.db"


def get_db():
    """Open a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the emails table if it doesn't exist."""
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS emails (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            name    TEXT    NOT NULL,
            email   TEXT    NOT NULL UNIQUE
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def index():
    """List all emails."""
    conn = get_db()
    rows = conn.execute("SELECT * FROM emails ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("emails.html", emails=rows)


@app.route("/add", methods=["GET", "POST"])
def add_email():
    """Add a new email entry."""
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip().lower()

        if not name or not email:
            return render_template("add-email.html", error="Both fields are required.")

        conn = get_db()
        try:
            conn.execute("INSERT INTO emails (name, email) VALUES (?, ?)", (name, email))
            conn.commit()
        except sqlite3.IntegrityError:
            return render_template("add-email.html", error=f"Email {email} already exists.")
        finally:
            conn.close()
        return redirect(url_for("index"))

    return render_template("add-email.html")


@app.route("/delete/<int:email_id>")
def delete_email(email_id):
    """Delete an email by id."""
    conn = get_db()
    conn.execute("DELETE FROM emails WHERE id = ?", (email_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8080, debug=True)
