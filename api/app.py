import os
import socket

import psycopg
from flask import Flask, jsonify, request

app = Flask(__name__)

# Settings come from the ConfigMap and the Secret. A missing one stops the app.
DB = dict(
    host=os.environ["DB_HOST"],
    dbname=os.environ["DB_NAME"],
    user=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    connect_timeout=3,
)


def query(sql, args=()):
    with psycopg.connect(**DB) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS todos (id serial PRIMARY KEY, title text NOT NULL)")
        cur = conn.execute(sql, args)
        return cur.fetchall() if cur.description else []


@app.get("/api/healthz")  # liveness: is the process alive?
def healthz():
    return "ok"


@app.get("/api/readyz")  # readiness: can I reach the database?
def readyz():
    try:
        query("SELECT 1")
    except psycopg.Error as error:
        app.logger.error("database not reachable: %s", error)
        return "database down", 503
    return "ready"


@app.get("/api/todos")
def list_todos():
    rows = query("SELECT id, title FROM todos ORDER BY id")
    return jsonify(pod=socket.gethostname(), todos=[{"id": i, "title": t} for i, t in rows])


@app.post("/api/todos")
def add_todo():
    title = (request.get_json(silent=True) or {}).get("title", "").strip()
    if not title:
        return "title needed", 400
    query("INSERT INTO todos (title) VALUES (%s)", (title,))
    return "", 201
