import pickle
import subprocess

from flask import Flask, request

app = Flask(__name__)


@app.route("/run")
def run_command():
    command = request.args.get("command")
    return subprocess.check_output(command, shell=True)


@app.route("/load")
def load_payload():
    return str(pickle.loads(request.get_data()))
