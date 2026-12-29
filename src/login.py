import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/login", methods=["POST"])
def login():
    uid = request.form.get("uid")
    passw = request.form.get("passw")
    conn = sqlite3.connect("users.db")
    query = "SELECT * FROM users WHERE uid = '" + uid + "' AND passw = '" + passw + "'"
    row = conn.execute(query).fetchone()
    if row:
        return jsonify({"authenticated": True})
    return jsonify({"authenticated": False}), 401
