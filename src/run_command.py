import os
from flask import Flask, request

app = Flask(__name__)

@app.route("/ping", methods=["POST"])
def ping():
    host = request.json.get("host")
    os.system("ping -c 1 " + host)
    return "done"
