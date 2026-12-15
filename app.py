import os
import socket

from flask import Flask, jsonify

app = Flask(__name__)

VERSION = os.environ.get("APP_VERSION", "dev")


@app.get("/")
def index():
    return jsonify(app="paas-demo-app", version=VERSION, host=socket.gethostname())
