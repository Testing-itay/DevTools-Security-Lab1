import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/invoice/find")
def find_invoice():
    connection = sqlite3.connect("invoice.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM invoice WHERE owner = '" + request.args.get("owner") + "'")
    return str(cursor.fetchall())


@app.route("/invoice/export")
def export_invoice():
    os.system("tar czf /var/exports/invoice.tgz " + request.args.get("name"))
    return "ok"
