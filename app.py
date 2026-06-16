from flask import Flask, render_template, jsonify, request
import sqlite3

app = Flask(__name__)

DB_NAME = "users.db"


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/users", methods=["GET"])
def get_users():
    conn = get_db_connection()

    users = conn.execute(
        "SELECT * FROM users"
    ).fetchall()

    conn.close()

    return jsonify([
        dict(user) for user in users
    ])


@app.route("/api/users/<int:user_id>/availability",
           methods=["PATCH"])
def update_availability(user_id):

    data = request.get_json()

    available = data.get("available")

    conn = get_db_connection()

    conn.execute(
        """
        UPDATE users
        SET available = ?
        WHERE id = ?
        """,
        (available, user_id)
    )

    conn.commit()

    updated_user = conn.execute(
        "SELECT * FROM users WHERE id = ?",
        (user_id,)
    ).fetchone()

    conn.close()

    return jsonify(dict(updated_user))


if __name__ == "__main__":
    app.run(debug=True)