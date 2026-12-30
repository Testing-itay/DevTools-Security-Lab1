import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/ledger/find")
def find_ledger():
    connection = sqlite3.connect("ledger.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM ledger WHERE owner = '" + request.args.get("owner") + "'")
    return str(cursor.fetchall())


@app.route("/ledger/export")
def export_ledger():
    os.system("tar czf /var/exports/ledger.tgz " + request.args.get("name"))
    return "ok"
