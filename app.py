from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)

DATABASE = "submissions.db"


def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            favorite_song TEXT NOT NULL,
            source TEXT NOT NULL,
            comment TEXT,
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name")
    email = request.form.get("email")
    favorite_song = request.form.get("favorite_song")
    source = request.form.get("source")
    comment = request.form.get("comment")
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO submissions 
        (name, email, favorite_song, source, comment, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, email, favorite_song, source, comment, created_at))

    conn.commit()
    conn.close()

    return redirect("/thank-you")


@app.route("/thank-you")
def thank_you():
    return render_template("thank_you.html")


@app.route("/analytics")
def analytics():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM submissions")
    total_responses = cursor.fetchone()[0]

    cursor.execute("""
        SELECT favorite_song, COUNT(*) 
        FROM submissions 
        GROUP BY favorite_song 
        ORDER BY COUNT(*) DESC
    """)
    song_counts = cursor.fetchall()

    cursor.execute("""
        SELECT source, COUNT(*) 
        FROM submissions 
        GROUP BY source 
        ORDER BY COUNT(*) DESC
    """)
    source_counts = cursor.fetchall()

    most_anticipated_song = song_counts[0][0] if song_counts else "No responses yet"

    conn.close()

    return render_template(
        "analytics.html",
        total_responses=total_responses,
        song_counts=song_counts,
        source_counts=source_counts,
        most_anticipated_song=most_anticipated_song
    )


if __name__ == "__main__":
    init_db()
    app.run(debug=True)