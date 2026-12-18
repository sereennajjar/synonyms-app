import os
from flask import Flask, request, render_template, jsonify
import mysql.connector

app = Flask(__name__)


def get_db():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        user=os.environ.get("DB_USER", "appuser"),
        password=os.environ.get("DB_PASSWORD", "App@1234"),
        database=os.environ.get("DB_NAME", "synonyms_db"),
    )


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/search", methods=["POST"])
def search():
    data = request.get_json() or {}
    word = data.get("word", "").strip().lower()

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT s.synonym FROM synonyms s JOIN words w ON s.word_id = w.id WHERE w.word = %s",
        (word,),
    )
    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    if not rows:
        return jsonify({"error": "Word not found"}), 404
    return jsonify({"word": word, "synonyms": [row[0] for row in rows]})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

  