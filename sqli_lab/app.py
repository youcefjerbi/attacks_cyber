import os
import sqlite3

from flask import Flask, g, redirect, render_template, request, url_for

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "lab.db")


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_exception):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = sqlite3.connect(DB_PATH)
    cur = db.cursor()
    cur.execute("DROP TABLE IF EXISTS users")
    cur.execute(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
        """
    )
    cur.executemany(
        "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
        [
            ("alice", "alice123", "user"),
            ("bob", "bob123", "analyst"),
            ("admin", "supersecret", "admin"),
        ],
    )
    db.commit()
    db.close()


def rows_to_dicts(rows):
    return [dict(row) for row in rows]


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/reset")
def reset():
    init_db()
    return redirect(url_for("home"))


@app.route("/login/vulnerable", methods=["GET", "POST"])
def login_vulnerable():
    message = None
    query = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        query = (
            "SELECT username, role FROM users "
            f"WHERE username = '{username}' AND password = '{password}'"
        )
        row = get_db().execute(query).fetchone()
        if row:
            message = f"Logged in as {row['username']} (role: {row['role']})"
        else:
            message = "Login failed"
    return render_template("login_vulnerable.html", message=message, query=query)


@app.route("/login/safe", methods=["GET", "POST"])
def login_safe():
    message = None
    query = "SELECT username, role FROM users WHERE username = ? AND password = ?"
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        row = get_db().execute(query, (username, password)).fetchone()
        if row:
            message = f"Logged in as {row['username']} (role: {row['role']})"
        else:
            message = "Login failed"
    return render_template("login_safe.html", message=message, query=query)


@app.get("/search/vulnerable")
def search_vulnerable():
    term = request.args.get("q", "")
    query = f"SELECT id, username, role FROM users WHERE username LIKE '%{term}%'"
    rows = get_db().execute(query).fetchall()
    return render_template(
        "search_vulnerable.html",
        term=term,
        query=query,
        results=rows_to_dicts(rows),
    )


@app.get("/search/safe")
def search_safe():
    term = request.args.get("q", "")
    query = "SELECT id, username, role FROM users WHERE username LIKE ?"
    rows = get_db().execute(query, (f"%{term}%",)).fetchall()
    return render_template(
        "search_safe.html",
        term=term,
        query=query,
        results=rows_to_dicts(rows),
    )


if __name__ == "__main__":
    init_db()
    # Local-only training app; do not expose publicly.
    app.run(host="127.0.0.1", port=5001, debug=True)
