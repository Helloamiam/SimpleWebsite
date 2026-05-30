from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

@app.route("/users", methods=["GET"])
def get_users():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")

    data = cursor.fetchall()

    conn.close()

    return jsonify(data)

@app.route("/users", methods=["POST"])
def add_user():

    data = request.json

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO users(username) VALUES (?)",
        (data["username"],)
    )

    conn.commit()
    conn.close()

    return jsonify({"message":"User added"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)