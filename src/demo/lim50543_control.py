import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/control/find")
def find_control():
    connection = sqlite3.connect("control.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM control WHERE owner = '" + request.args.get("owner") + "'")
    return str(cursor.fetchall())


@app.route("/control/export")
def export_control():
    os.system("tar czf /var/exports/control.tgz " + request.args.get("name"))
    return "ok"
