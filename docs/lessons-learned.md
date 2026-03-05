# Lessons Learned

## What worked well

### Building lessons incrementally
Starting from Hello World and adding **one concept per lesson** made the
learning curve gentle. By lesson 5, the CRUD app feels like a natural extension
of lesson 4 (forms) plus database queries — not a leap.

### Always running on port 8080
Sticking to `0.0.0.0:8080` across all lessons meant the same browser URL
worked for every lesson. Less mental overhead.

### Using `debug=True` in development
Auto-reload on file save is a huge productivity win. The stack trace in the
browser is also far more helpful than the default 500 page.

### Jinja inheritance from lesson 2 onward
Even though lesson 2's templates are simple, structuring them with
`base.html` from the start meant lessons 3-5 didn't have to refactor.

---

## What didn't work the first time

### `TemplateNotFound`
First time I called `render_template("index.html")`, Flask threw an error.
I had created `index.html` next to `app.py`, but Flask looks in `./templates/`
specifically.

**Fix:** Move all HTML files into a `templates/` subfolder. Flask finds them automatically.

### SQL injection scare
My first version of lesson 5 used f-strings to build SQL:
```python
query = f"SELECT * FROM emails WHERE name = '{user_input}'"  # BAD
```
A search for `' OR '1'='1` would have dumped the whole table.

**Fix:** Parameterized queries with `?` placeholders. The DB driver handles escaping safely:
```python
conn.execute("SELECT * FROM emails WHERE name = ?", (user_input,))
```

### Multiple SQLite connections clashing
With `debug=True`, Flask reloads on file save and opens a new DB connection.
Combined with my code that opened a connection at module load time, I ended
up with `database is locked` errors.

**Fix:** Open the connection **inside each request handler**, close it before returning.

### POST form data appearing in URL
First form submission showed `?name=Anna&email=...` in the URL. I had the form
as `method="GET"`.

**Fix:** Changed to `method="POST"` — data goes in request body, not URL.

### Forgot `debug=False` for "demo"
When showing the app to someone, an error page exposed my full file paths
and code. The Werkzeug debug console can also execute arbitrary Python.

**Fix:** Production = `debug=False` + use `gunicorn` instead of `app.run()`.

---

## What I'd do differently

### Use Flask-WTF for forms (lesson 4+)
Plain HTML forms work, but **Flask-WTF** adds:
- CSRF protection (huge for security)
- Server-side field validation
- Automatic re-rendering with errors

The trade-off is a learning curve. For these lessons, plain forms keep the
focus on Flask itself.

### Use SQLAlchemy for lesson 5
Raw `sqlite3` is great for learning, but **SQLAlchemy** (with Flask-SQLAlchemy):
- Maps tables to Python classes
- Generates safe SQL automatically
- Works with PostgreSQL/MySQL with a connection-string change

For the lesson I picked stdlib `sqlite3` to keep dependencies zero.

### Add tests
Even simple `pytest` tests with the Flask test client would have caught the
"POST returns 405" bug I hit when I forgot to add `methods=["POST"]`.

```python
def test_index_get(client):
    response = client.get("/")
    assert response.status_code == 200
```

### Add type hints
Modern Flask projects benefit from `from flask import Response, Request` type
hints. Improves IDE autocomplete and catches bugs early.

---

## Surprises

### Flask doesn't auto-create the `templates/` folder
Convention over configuration — but the convention is only useful if you know
about it. The folder must exist before `render_template` will find your files.

### Jinja is *not* Python
Inside templates, `{{ x.upper() }}` works for strings, but `{{ x + 1 }}` only
works if `x` is already a number — Jinja doesn't do type coercion the way
Python does. Surprisingly easy to forget.

### `url_for()` saves more time than expected
Hardcoding URLs like `<a href="/user/Anna">` works until you rename the route.
`url_for("show_user", name="Anna")` survives refactors.

### Flask is small enough to read
The Flask source code is small (~10k lines). Reading the `flask/app.py` file
demystifies the framework completely.

---

## Skills practiced

- [x] Flask application setup
- [x] Route definition with decorators
- [x] URL parameters (string, int, etc.)
- [x] Jinja template inheritance
- [x] Template loops and conditionals
- [x] HTTP GET vs POST
- [x] Form data handling
- [x] sqlite3 module
- [x] Parameterized SQL queries
- [x] CRUD operations (Create, Read, Update, Delete)
- [x] `redirect()` and `url_for()`
- [x] Debug mode vs production mode
- [x] `host="0.0.0.0"` for external access
