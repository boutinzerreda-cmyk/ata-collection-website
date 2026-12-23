
from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def init_db():
    with sqlite3.connect("data.db") as db:
        db.execute("""
        CREATE TABLE IF NOT EXISTS submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            message TEXT
        )
        """)

@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json()

    if not all(data.get(k) for k in
               ("name", "email", "message")):
        return jsonify({"error": "Missing fields"}), 400

    with sqlite3.connect("data.db") as db:
        db.execute(
            "INSERT INTO submissions (name,email,message) VALUES (?,?,?)",
            (data["name"], data["email"], data["message"])
        )

    return jsonify({"status": "success"})

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
