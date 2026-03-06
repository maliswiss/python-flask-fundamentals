# 🐍 Python Flask Fundamentals

> **Five progressive hands-on lessons learning Flask from scratch — from Hello World to a full CRUD application with SQLite.**

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=flat-square&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=flat-square&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Jinja2](https://img.shields.io/badge/Jinja2-Templates-B41717?style=flat-square&logo=jinja&logoColor=white)](https://jinja.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

---

## 📖 Engineering Notes — MALI GIBB Informatik HF

This repository collects my **five Flask fundamentals lessons** into a single, organized learning resource. Each lesson is a standalone runnable Flask application that introduces one or two new concepts, building on the previous lesson.

I built these as part of my **Python + AWS workshop** during DevOps training. Rather than leaving them scattered across multiple half-finished repos, I consolidated them here with clean code, proper Jinja inheritance, and meaningful examples — the kind of starting point I wish I'd had when I began.

### 🎯 Learning Goals

By the end of these lessons you should be comfortable with:

- Creating a Flask application from a single `app.py` file
- Returning JSON, HTML, or plain text from routes
- Using **Jinja templates** with inheritance, loops, conditionals
- Handling **GET vs POST** requests and form data
- **Routing** with URL parameters (`/user/<name>`) and type converters
- Connecting to **SQLite** and running parameterized queries
- Building a complete **CRUD** application (Create, Read, Update, Delete)

### 🧠 Key Technical Learnings

- **Route → function** — every Flask URL is just a Python function with a decorator
- **`render_template`** loads HTML from `templates/` automatically — no path needed
- **`request.form` vs `request.args`** — POST data vs URL query parameters
- **`{% extends "base.html" %}`** — template inheritance prevents duplication
- **Parameterized SQL `(?, ?)`** — always use this, never string-format SQL (SQL injection)
- **Debug mode (`debug=True`)** — auto-reloads on code change, but never use in production
- **`host="0.0.0.0"`** — listen on all interfaces (needed for Docker/VM access; default is localhost only)

---

## 🗂️ Repository Structure

```
python-flask-fundamentals/
│
├── 📁 lesson-01-hello-world/         ← Minimal Flask app, single route
│   └── app.py
│
├── 📁 lesson-02-jinja-templates/     ← Template inheritance, loops
│   ├── app.py
│   └── templates/
│       ├── base.html
│       ├── index.html
│       └── about.html
│
├── 📁 lesson-03-routing/             ← Dynamic URLs, conditionals
│   ├── app.py
│   └── templates/
│       ├── home.html
│       └── user.html
│
├── 📁 lesson-04-forms-methods/       ← GET vs POST, form handling
│   ├── app.py
│   └── templates/
│       └── search.html
│
├── 📁 lesson-05-sqlite-crud/         ← Full CRUD with SQLite
│   ├── app.py
│   └── templates/
│       ├── emails.html
│       └── add-email.html
│
├── 📁 architecture/                  ← Diagrams and design notes
│   └── request-response-flow.md
│
├── 📁 docs/
│   └── lessons-learned.md
│
├── 📁 screenshots/
│   └── README.md
│
├── 📄 .gitignore
├── 📄 LICENSE
└── 📄 README.md                      ← You are here
```

---

## ⚡ Quick Start

### Prerequisites

- **Python 3.10+** — check with `python --version`
- **pip** — usually bundled with Python

### Install Flask

Each lesson is self-contained. Pick one, then:

```bash
cd lesson-01-hello-world
pip install flask
python app.py
```

Visit **http://localhost:8080** in your browser.

For lessons 2 onward, all you need is `flask` — no extra dependencies until lesson 5 (SQLite is in Python's stdlib).

### Why port 8080 (not the default 5000)?

Port 5000 is taken by macOS AirPlay on recent versions. Using 8080 avoids the conflict and works the same on Linux/Windows.

---

## 🏗️ Flask Request-Response Cycle

```mermaid
sequenceDiagram
    participant U as Browser
    participant F as Flask App
    participant V as Route Function
    participant T as Jinja Template

    U->>F: HTTP GET /user/Anna
    F->>F: Match URL against @app.route patterns
    F->>V: Call show_user(name="Anna")
    V->>V: Process logic (set is_admin=True)
    V->>T: render_template("user.html", name=..., is_admin=...)
    T->>T: Substitute variables, run loops
    T->>V: Rendered HTML string
    V->>F: Return HTML response
    F->>U: HTTP 200 + HTML body
    Note over U: Browser renders the page
```

See [`architecture/request-response-flow.md`](./architecture/request-response-flow.md) for the full explanation.

---

## 📚 Lesson Overview

| Lesson | New Concept | Files |
|--------|------------|-------|
| **01** Hello World | `@app.route`, basic Flask app | `app.py` |
| **02** Jinja Templates | `render_template`, template inheritance, `{% for %}` | `app.py` + 3 templates |
| **03** Routing | URL parameters (`<name>`, `<int:id>`), `{% if %}` | `app.py` + 2 templates |
| **04** Forms & Methods | `methods=["GET", "POST"]`, `request.form` | `app.py` + 1 template |
| **05** SQLite CRUD | `sqlite3`, parameterized queries, redirect/url_for | `app.py` + 2 templates |

---

## 🧩 Problems I Solved

| Problem | Root Cause | Solution |
|---------|-----------|----------|
| `TemplateNotFound: index.html` | Flask looks in `./templates/`, not next to `app.py` | Created `templates/` subfolder |
| Form submission shows form data in URL | Used `method="GET"` instead of POST | Changed form `method="POST"` |
| SQLite "database is locked" error | Connection not closed properly | Used `try/finally` to always close |
| Same email could be inserted twice | No UNIQUE constraint | Added `UNIQUE` on `email` column + try/except `IntegrityError` |
| `localhost:8080` works but `<vm-ip>:8080` doesn't | Default binding is 127.0.0.1 only | Changed to `host="0.0.0.0"` |

---

## 🛠️ requirements.txt (lesson 5)

```txt
flask>=3.0,<4.0
```

(SQLite is part of Python's standard library, so no separate package needed.)

---

## 📜 Course Context

- **Topic:** Python web development with Flask
- **Programme:** HF Informatik (Plattformentwicklung) @ GIBB Bern
- **Built as:** practical foundation before progressing to AWS-deployed Flask projects (see other repos)

---

## 👤 Author

**MALI GIBB Informatik HF**
HF Informatik (Plattformentwicklung) @ GIBB Bern

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](./LICENSE) file for details.
