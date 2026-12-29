import pickle
from flask import Flask, request

app = Flask(__name__)

@app.route("/restore", methods=["POST"])
def restore():
    blob = request.get_data()
    session = pickle.loads(blob)
    return str(session)
