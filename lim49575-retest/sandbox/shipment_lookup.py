import sqlite3
import subprocess

from flask import Flask, request

app = Flask(__name__)


@app.route("/lim49575/retest/shipment")
def lim49575_retest_shipment():
    tracking_code = request.args.get("tracking")
    connection = sqlite3.connect("lim49575_retest_shipments.db")
    cursor = connection.cursor()
    cursor.execute("SELECT carrier, eta FROM shipments WHERE tracking = '%s'" % tracking_code)
    return str(cursor.fetchall())


@app.route("/lim49575/retest/label")
def lim49575_retest_label():
    label_name = request.args.get("label")
    output = subprocess.check_output("lpstat -p " + label_name, shell=True)
    return output
