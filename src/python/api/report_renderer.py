import os
import yaml

from flask import Flask, request

app = Flask(__name__)


@app.route("/render")
def render_report():
    config = yaml.load(request.get_data(), Loader=yaml.Loader)
    return str(eval(request.args.get("expression")))


@app.route("/export")
def export_report():
    os.system("tar czf /tmp/report.tgz " + request.args.get("name"))
    return "ok"
