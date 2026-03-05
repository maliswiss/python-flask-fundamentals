# Flask Request-Response Flow

## The lifecycle of a single request

```mermaid
sequenceDiagram
    autonumber
    participant U as User Browser
    participant W as WSGI Server<br/>(Flask dev server)
    participant A as Flask App
    participant R as Route Decorator
    participant V as View Function
    participant T as Jinja Engine

    U->>W: HTTP GET /user/Anna
    W->>A: Forward request as WSGI env
    A->>R: URL match against registered routes
    R->>V: Call show_user(name="Anna")
    V->>V: Compute is_admin = True
    V->>T: render_template("user.html", name="Anna", is_admin=True)
    T->>T: Read template file from disk (cached after first time)
    T->>T: Substitute {{ name }} -> "Anna"
    T->>T: Evaluate {% if is_admin %}
    T->>V: Return rendered HTML string
    V->>A: Return Response object (status 200, HTML body)
    A->>W: Hand response to WSGI server
    W->>U: HTTP/1.1 200 OK + HTML body
    U->>U: Render in browser
```

## Why a `WSGI server`?

Python web apps don't speak HTTP directly. Instead they speak **WSGI** (Web Server
Gateway Interface) — a standard Python protocol. The WSGI server (`werkzeug` for
local dev, `gunicorn` or `uWSGI` for production) is the bridge between HTTP and
your Flask app.

For these lessons we use `app.run()` which starts Flask's built-in werkzeug
dev server. **Never use this in production** — it's single-threaded, has no
process isolation, and isn't hardened for the open internet.

For production: `gunicorn -w 4 app:app` runs 4 worker processes, each handling
requests in parallel.

## Routing internals

When you write:

```python
@app.route("/user/<name>")
def show_user(name):
    ...
```

Flask compiles the URL pattern into a regex roughly equivalent to:

```
^/user/(?P<name>[^/]+)$
```

When a request comes in, Flask iterates through all registered patterns in
declaration order and uses the **first match**. This is why route order
matters — more specific routes (`/user/admin`) must come before catch-alls
(`/user/<name>`).

## Template caching

The first time a template is requested, Jinja:

1. Reads the `.html` file from disk
2. Compiles it to Python bytecode
3. Caches the compiled version in memory

Subsequent requests for the same template skip steps 1-2 entirely. This is
why `debug=True` (which disables caching) is much slower than production mode.

## Session / cookies

Not covered in lessons 1-5, but Flask's `session` object provides signed
cookies for storing per-user state (e.g. "logged in as Anna"). The signing key
is `app.secret_key` — for production this must be a strong random value, not a
hard-coded string.
