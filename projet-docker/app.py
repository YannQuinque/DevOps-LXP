import os

import pymysql
from flask import Flask, redirect, request
from markupsafe import escape

app = Flask(__name__)


def get_connection():
    return pymysql.connect(
        host=os.environ.get("DB_HOST", "mysql-db"),
        user="root",
        password=os.environ.get("DB_PASSWORD", "root"),
        database="projet",
        autocommit=True,
    )


def init_db():
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(
            "CREATE TABLE IF NOT EXISTS customer ("
            "id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(50))"
        )


@app.route("/")
def index():
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute("SELECT id, name FROM customer")
        rows = cur.fetchall()
    items = "".join(f"<li>{id} - {escape(name)}</li>" for id, name in rows)
    return f"""
        <h1>Clients</h1>
        <ul>{items}</ul>
        <form method="post" action="/add">
            <input name="name" placeholder="Nom du client" required>
            <button>Ajouter</button>
        </form>
    """


@app.route("/add", methods=["POST"])
def add():
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute("INSERT INTO customer (name) VALUES (%s)", (request.form["name"],))
    return redirect("/")


if __name__ == "__main__":
    init_db()
    app.run("0.0.0.0", port=8080)