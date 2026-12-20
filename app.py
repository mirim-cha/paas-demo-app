import os
import socket

from flask import Flask, jsonify

app = Flask(__name__)

VERSION = os.environ.get("APP_VERSION", "dev")


#Commit directly to the main branch


@app.get("/")
def index():
    return jsonify(app="paas-demo-app", version=VERSION, host=socket.gethostname())

@app.get("/healthz")
def healthz():
    return "ok", 200, {"Content-Type": "text/plain"}
