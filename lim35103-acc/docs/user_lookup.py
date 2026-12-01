import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/lim35103/docs_code_case")
def lim35103_docs_code_case():
    user_id = request.args.get("id")
    connection = sqlite3.connect("lim35103_docs_code_case.db")
    cursor = connection.cursor()
    cursor.execute("SELECT name FROM users WHERE id = '%s'" % user_id)
    return str(cursor.fetchall())
